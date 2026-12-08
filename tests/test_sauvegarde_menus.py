import pandas as pd
import pytest

from src.sauvegarde_menus import charger_menu, sauvegarder_menu, lister_menus


# %% Outils de test
@pytest.fixture
def chemin(tmp_path):
    """Fichier CSV temporaire : pytest le crée et le supprime tout seul.
    Les tests ne touchent donc jamais à data/menus_sauvegardes.csv."""
    return tmp_path / "menus_test.csv"


def _faire_menu(*noms):
    """Menu fictif : une ligne par nom, avec quelques colonnes comme plats.csv."""
    return pd.DataFrame(
        {
            "id": range(1, len(noms) + 1),
            "nom": list(noms),
            "type_proteine": "volaille",
            "temps_prep_min": 10,
        }
    )


MENU_A = _faire_menu("a1", "a2", "a3", "a4", "a5")
MENU_B = _faire_menu("b1", "b2", "b3", "b4", "b5")


# %% Chargement
def test_charger_sans_fichier_renvoie_none(chemin):
    assert charger_menu("alice", 2026, 50, chemin=chemin) is None


def test_charger_menu_inexistant_renvoie_none(chemin):
    sauvegarder_menu("alice", 2026, 50, MENU_A, chemin=chemin)
    assert charger_menu("alice", 2026, 51, chemin=chemin) is None  # autre semaine
    assert charger_menu("alice", 2025, 50, chemin=chemin) is None  # autre année
    assert charger_menu("bob", 2026, 50, chemin=chemin) is None    # autre utilisateur


# %% Aller-retour
def test_sauvegarder_puis_charger_redonne_le_meme_menu(chemin):
    sauvegarder_menu("alice", 2026, 50, MENU_A, chemin=chemin)
    charge = charger_menu("alice", 2026, 50, chemin=chemin)
    pd.testing.assert_frame_equal(charge, MENU_A, check_dtype=False)


def test_l_ordre_des_jours_est_conserve(chemin):
    # Un menu échangé n'est pas trié par id : l'ordre sauvegardé doit être l'ordre des jours
    melange = MENU_A.iloc[[3, 0, 4, 1, 2]].reset_index(drop=True)
    sauvegarder_menu("alice", 2026, 50, melange, chemin=chemin)
    charge = charger_menu("alice", 2026, 50, chemin=chemin)
    assert list(charge["nom"]) == ["a4", "a1", "a5", "a2", "a3"]


def test_les_colonnes_techniques_ne_sont_pas_renvoyees(chemin):
    sauvegarder_menu("alice", 2026, 50, MENU_A, chemin=chemin)
    charge = charger_menu("alice", 2026, 50, chemin=chemin)
    for colonne in ["utilisateur", "annee_iso", "semaine", "position"]:
        assert colonne not in charge.columns


# %% Écrasement et séparation des menus
def test_sauvegarder_deux_fois_la_meme_semaine_ecrase(chemin):
    sauvegarder_menu("alice", 2026, 50, MENU_A, chemin=chemin)
    sauvegarder_menu("alice", 2026, 50, MENU_B, chemin=chemin)
    charge = charger_menu("alice", 2026, 50, chemin=chemin)
    assert list(charge["nom"]) == ["b1", "b2", "b3", "b4", "b5"]
    assert len(pd.read_csv(chemin)) == 5  # pas de lignes en double dans le fichier


def test_semaines_differentes_sont_toutes_conservees(chemin):
    sauvegarder_menu("alice", 2026, 50, MENU_A, chemin=chemin)
    sauvegarder_menu("alice", 2026, 51, MENU_B, chemin=chemin)
    assert list(charger_menu("alice", 2026, 50, chemin=chemin)["nom"])[0] == "a1"
    assert list(charger_menu("alice", 2026, 51, chemin=chemin)["nom"])[0] == "b1"
    assert len(pd.read_csv(chemin)) == 10


def test_utilisateurs_differents_ne_se_melangent_pas(chemin):
    sauvegarder_menu("alice", 2026, 50, MENU_A, chemin=chemin)
    sauvegarder_menu("bob", 2026, 50, MENU_B, chemin=chemin)
    assert list(charger_menu("alice", 2026, 50, chemin=chemin)["nom"])[0] == "a1"
    assert list(charger_menu("bob", 2026, 50, chemin=chemin)["nom"])[0] == "b1"


def test_ecraser_le_menu_d_alice_ne_touche_pas_celui_de_bob(chemin):
    sauvegarder_menu("alice", 2026, 50, MENU_A, chemin=chemin)
    sauvegarder_menu("bob", 2026, 50, MENU_A, chemin=chemin)
    sauvegarder_menu("alice", 2026, 50, MENU_B, chemin=chemin)
    assert list(charger_menu("bob", 2026, 50, chemin=chemin)["nom"])[0] == "a1"

# %% Liste des menus
def test_lister_sans_fichier_renvoie_un_tableau_vide(chemin):
    assert lister_menus("alice", chemin=chemin).empty


def test_lister_trie_du_plus_recent_au_plus_ancien(chemin):
    sauvegarder_menu("alice", 2026, 49, MENU_A, chemin=chemin)
    sauvegarder_menu("alice", 2026, 51, MENU_A, chemin=chemin)
    sauvegarder_menu("alice", 2025, 52, MENU_A, chemin=chemin)
    liste = lister_menus("alice", chemin=chemin)
    assert list(zip(liste["annee_iso"], liste["semaine"])) == [(2026, 51), (2026, 49), (2025, 52)]


def test_lister_ne_montre_que_les_menus_de_l_utilisateur(chemin):
    sauvegarder_menu("alice", 2026, 50, MENU_A, chemin=chemin)
    sauvegarder_menu("bob", 2026, 51, MENU_B, chemin=chemin)
    assert len(lister_menus("alice", chemin=chemin)) == 1