import os

import pandas as pd

CHEMIN_MENUS = "data/menus_sauvegardes.csv"
COLONNES_CLE = ["utilisateur", "annee_iso", "semaine", "position"]


# %% Lecture du fichier complet (None s'il n'existe pas encore)
def _lire_tout(chemin):
    if not os.path.exists(chemin):
        return None
    return pd.read_csv(chemin)


def _masque_menu(tout, utilisateur, annee_iso, semaine):
    return (
        (tout["utilisateur"] == utilisateur)
        & (tout["annee_iso"] == annee_iso)
        & (tout["semaine"] == semaine)
    )


# %% Charger un menu sauvegardé
def charger_menu(utilisateur, annee_iso, semaine, chemin=CHEMIN_MENUS):
    """Renvoie le menu sauvegardé (DataFrame dans l'ordre des jours), ou None s'il n'y en a pas."""
    tout = _lire_tout(chemin)
    if tout is None:
        return None
    menu = tout[_masque_menu(tout, utilisateur, annee_iso, semaine)]
    if menu.empty:
        return None
    return menu.sort_values("position").drop(columns=COLONNES_CLE).reset_index(drop=True)


# %% Sauvegarder un menu
def sauvegarder_menu(utilisateur, annee_iso, semaine, menu, chemin=CHEMIN_MENUS):
    """Enregistre une copie figée du menu (une ligne par jour).
    Remplace l'ancien menu de la même personne et de la même semaine."""
    nouveau = menu.reset_index(drop=True).copy()
    nouveau.insert(0, "position", range(len(nouveau)))
    nouveau.insert(0, "semaine", semaine)
    nouveau.insert(0, "annee_iso", annee_iso)
    nouveau.insert(0, "utilisateur", utilisateur)

    tout = _lire_tout(chemin)
    if tout is not None:
        autres = tout[~_masque_menu(tout, utilisateur, annee_iso, semaine)]
        nouveau = pd.concat([autres, nouveau], ignore_index=True)
    nouveau.to_csv(chemin, index=False)

# %% Lister les menus sauvegardés d'un utilisateur
def lister_menus(utilisateur, chemin=CHEMIN_MENUS):
    """Renvoie un DataFrame (annee_iso, semaine), de la semaine la plus récente à la plus ancienne."""
    tout = _lire_tout(chemin)
    if tout is None:
        return pd.DataFrame(columns=["annee_iso", "semaine"])
    a_moi = tout[tout["utilisateur"] == utilisateur]
    return (
        a_moi[["annee_iso", "semaine"]]
        .drop_duplicates()
        .sort_values(["annee_iso", "semaine"], ascending=False)
        .reset_index(drop=True)
    )