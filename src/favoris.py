from datetime import datetime
from pathlib import Path

import pandas as pd

CHEMIN_FAVORIS = Path("data/menus_favoris.csv")
COLONNES = ["utilisateur", "annee_iso", "semaine", "date_ajout"]


def charger_favoris(chemin=CHEMIN_FAVORIS):
    # Pas encore de fichier = pas encore de favoris
    if not Path(chemin).exists():
        return pd.DataFrame(columns=COLONNES)
    return pd.read_csv(chemin, dtype={"utilisateur": str})


def _masque(favoris, utilisateur, annee_iso, semaine):
    # True pour la ligne qui correspond à ce menu
    return (
        (favoris["utilisateur"] == utilisateur)
        & (favoris["annee_iso"] == annee_iso)
        & (favoris["semaine"] == semaine)
    )


def est_favori(utilisateur, annee_iso, semaine, chemin=CHEMIN_FAVORIS):
    favoris = charger_favoris(chemin)
    return bool(_masque(favoris, utilisateur, annee_iso, semaine).any())


def ajouter_favori(utilisateur, annee_iso, semaine, chemin=CHEMIN_FAVORIS, maintenant=None):
    if est_favori(utilisateur, annee_iso, semaine, chemin):
        return  # pas de doublon, on garde la première date
    maintenant = maintenant or datetime.now()
    nouveau = pd.DataFrame(
        [[utilisateur, annee_iso, semaine, maintenant.isoformat(sep=" ", timespec="seconds")]],
        columns=COLONNES,
    )
    favoris = charger_favoris(chemin)
    if not favoris.empty:
        nouveau = pd.concat([favoris, nouveau], ignore_index=True)
    nouveau.to_csv(chemin, index=False)


def retirer_favori(utilisateur, annee_iso, semaine, chemin=CHEMIN_FAVORIS):
    favoris = charger_favoris(chemin)
    masque = _masque(favoris, utilisateur, annee_iso, semaine)
    if masque.any():
        favoris[~masque].to_csv(chemin, index=False)


def lister_favoris(utilisateur, chemin=CHEMIN_FAVORIS):
    # Les ajouts les plus récents en premier
    favoris = charger_favoris(chemin)
    favoris = favoris[favoris["utilisateur"] == utilisateur]
    return favoris.sort_values("date_ajout", ascending=False).reset_index(drop=True)