import pandas as pd
import pytest

from src.generateur_semaine import charger_recettes, generer_semaine
from src.saisons import charger_saisons

NB_TIRAGES = 200  # le tirage est aléatoire : un seul menu ne prouve rien, on en tire beaucoup


# %% Outils de test
def _faire_plats(extra=()):
    """Petit catalogue fictif. Chaque ligne = (nom, type_proteine, temps_prep_min, legume_principal).
    Assez de plats pour remplir tous les quotas, avec du choix dans chaque catégorie."""
    base = [
        ("lentilles", "legumineuse", 10, "aucun"),
        ("omelette", "oeuf", 5, "aucun"),
        ("gratin_fromage", "fromage", 10, "aucun"),
        ("poulet_rapide", "volaille", 10, "aucun"),
        ("dinde_rapide", "volaille", 12, "aucun"),
        ("saumon", "poisson", 10, "aucun"),
        ("gambas", "crustace", 10, "aucun"),
        ("boeuf", "viande_rouge", 10, "aucun"),
        ("porc", "viande_rouge", 10, "aucun"),
    ]
    lignes = base + list(extra)
    return pd.DataFrame(
        {
            "id": range(1, len(lignes) + 1),
            "nom": [l[0] for l in lignes],
            "type_proteine": [l[1] for l in lignes],
            "temps_prep_min": [l[2] for l in lignes],
            "legume_principal": [l[3] for l in lignes],
            "legume_secondaire": "aucun",
        }
    )


def _tirer_menus(recettes, **options):
    return [generer_semaine(recettes, **options) for _ in range(NB_TIRAGES)]


# %% Composition d'un menu
def test_menu_respecte_les_quotas_et_ne_repete_aucun_plat():
    for menu in _tirer_menus(_faire_plats()):
        types = menu["type_proteine"]
        assert len(menu) == 5
        assert types.isin(["legumineuse", "oeuf", "fromage"]).sum() == 2
        assert (types == "volaille").sum() == 1
        assert types.isin(["poisson", "crustace"]).sum() == 1
        assert (types == "viande_rouge").sum() == 1
        assert menu["id"].is_unique


def test_index_du_menu_remis_a_zero():
    # page_semaine.py utilise iloc, mais un index propre évite des surprises
    menu = generer_semaine(_faire_plats())
    assert list(menu.index) == [0, 1, 2, 3, 4]


# %% Règle du temps de préparation
def test_plat_trop_long_n_est_jamais_tire():
    recettes = _faire_plats(extra=[("poulet_lent", "volaille", 25, "aucun")])
    for menu in _tirer_menus(recettes):
        assert "poulet_lent" not in list(menu["nom"])


def test_plat_a_exactement_le_temps_max_est_retenu():
    # Frontière : la règle est "<=", donc 15 minutes pile passe
    recettes = _faire_plats()
    recettes.loc[recettes["type_proteine"] == "viande_rouge", "temps_prep_min"] = [15, 30]
    for menu in _tirer_menus(recettes):
        assert "boeuf" in list(menu["nom"])


def test_temps_prep_max_modifiable():
    recettes = _faire_plats()
    recettes["temps_prep_min"] = 20
    with pytest.raises(ValueError):
        generer_semaine(recettes)  # 20 > 15 : plus aucun plat rapide
    assert len(generer_semaine(recettes, temps_prep_max=20)) == 5


# %% Filtre de saison
def test_plat_hors_saison_n_est_jamais_tire():
    # On choisit dans la vraie table un légume qui n'est pas de saison en hiver
    table = charger_saisons()
    hors_saison = table.index[table["hiver"] == False][0]  # noqa: E712
    recettes = _faire_plats(extra=[("poulet_hors_saison", "volaille", 10, hors_saison)])
    for menu in _tirer_menus(recettes, saison="hiver"):
        assert "poulet_hors_saison" not in list(menu["nom"])


# %% Erreurs
def test_type_proteine_vide_leve_une_erreur_avec_le_nom_du_plat():
    recettes = _faire_plats()
    recettes.loc[0, "type_proteine"] = None
    with pytest.raises(ValueError, match="type_proteine vide.*lentilles"):
        generer_semaine(recettes)


def test_type_proteine_inconnu_leve_une_erreur():
    recettes = _faire_plats(extra=[("plat_bizarre", "licorne", 10, "aucun")])
    with pytest.raises(ValueError, match="inconnus.*licorne"):
        generer_semaine(recettes)


@pytest.mark.parametrize(
    "types_retires, message",
    [
        (["legumineuse", "oeuf"], "au moins 2 plats végétariens"),  # il ne reste que le fromage
        (["volaille"], "plat de volaille"),
        (["poisson", "crustace"], "poisson ou crustacé"),
        (["viande_rouge"], "viande rouge"),
    ],
)
def test_quota_manquant_leve_une_erreur_claire(types_retires, message):
    recettes = _faire_plats()
    recettes = recettes[~recettes["type_proteine"].isin(types_retires)]
    with pytest.raises(ValueError, match=message):
        generer_semaine(recettes)


# %% Vraies données
def test_vrai_csv_permet_de_generer_un_menu():
    # Détecte une faute de frappe ou un quota cassé dans data/plats.csv
    menu = generer_semaine(charger_recettes())
    assert len(menu) == 5
    assert menu["id"].is_unique

def test_meme_graine_donne_le_meme_menu():
    recettes = _faire_plats()
    a = generer_semaine(recettes, graine=202650)
    b = generer_semaine(recettes, graine=202650)
    assert list(a["id"]) == list(b["id"])


def test_graines_differentes_donnent_des_menus_differents():
    recettes = _faire_plats()
    menus = {tuple(generer_semaine(recettes, graine=g)["id"]) for g in range(20)}
    assert len(menus) > 1