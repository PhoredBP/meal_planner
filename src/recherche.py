import datetime
import unicodedata
import pandas as pd

from src.sauvegarde_menus import CHEMIN_MENUS, charger_menu, lister_menus

COLONNES_RECHERCHE = ["nom", "proteine_principale", "type_proteine", "feculent_principal",
                      "legume_principal", "legume_secondaire", "salade"]


# %% Texte comparable : sans majuscules ni accents
def normaliser(texte):
    texte = str(texte).lower().replace("œ", "oe")
    decompose = unicodedata.normalize("NFKD", texte)
    return "".join(c for c in decompose if not unicodedata.combining(c)).strip()


# %% Est-ce qu'un jour du menu correspond au terme ?
def _correspond(plat, terme):
    if terme == "vegetarien":
        return str(plat.get("est_vegetarien")).lower() in ("true", "1", "1.0", "oui")
        # Ignorer les cases vides
    return any(terme in normaliser(plat[colonne])
               for colonne in COLONNES_RECHERCHE
               if pd.notna(plat.get(colonne)))


# %% Recherche dans les menus passés et celui de la semaine
def derniere_fois(utilisateur, terme, chemin=CHEMIN_MENUS, aujourdhui=None):
    """Liste des semaines trouvées, de la plus récente à la plus ancienne."""
    terme = normaliser(terme)
    if not terme:
        return []
    aujourdhui = aujourdhui or datetime.date.today()
    lundi_actuel = aujourdhui - datetime.timedelta(days=aujourdhui.weekday())

    resultats = []
    for ligne in lister_menus(utilisateur, chemin).itertuples():
        annee, semaine = int(ligne.annee_iso), int(ligne.semaine)
        il_y_a = (lundi_actuel - datetime.date.fromisocalendar(annee, semaine, 1)).days // 7
        if il_y_a < 0:  # semaine future : pas encore mangée
            continue
        menu = charger_menu(utilisateur, annee, semaine, chemin)
        plats = [p["nom"] for p in menu.to_dict("records") if _correspond(p, terme)]
        if plats:
            resultats.append({"annee": annee, "semaine": semaine, "il_y_a": il_y_a, "plats": plats})
    return resultats