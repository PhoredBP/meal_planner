import datetime
import pandas as pd
import streamlit as st

from src.generateur_semaine import charger_recettes, generer_semaine

JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi"]


# %% Page: Menu de la semaine
def afficher_menu_semaine():
    numero_semaine = datetime.date.today().isocalendar().week
    st.title(f"Menu pour la semaine {numero_semaine}")

    recettes = charger_recettes()

    # On garde le menu en mémoire: sinon il serait régénéré à chaque clic dans l'app.
    if st.button("Générer un nouveau menu") or "menu_semaine" not in st.session_state:
        try:
            st.session_state["menu_semaine"] = generer_semaine(recettes, nb_jours=len(JOURS))
        except ValueError as erreur:
            st.error(str(erreur))
            st.stop()

    menu = st.session_state["menu_semaine"]

    # %% Affichage: une ligne par jour
    for jour, (_, recette) in zip(JOURS, menu.iterrows()):
        with st.container(border=True):
            col_jour, col_plat, col_details = st.columns([1, 3, 3])
            col_jour.markdown(f"**{jour}**")
            col_plat.write(recette["nom"])
            # On ignore les cases vides (ex: la carbonara n'a pas de légume séparé)
            composants = [
                recette[colonne]
                for colonne in ["proteine_principale", "feculent_principal", "legume_principal"]
                if pd.notna(recette[colonne])
            ]
            col_details.caption(" + ".join(composants))