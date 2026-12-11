import pandas as pd
import streamlit as st

from src.modification_menu import element_du_jour

JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi"]


# %% Affichage: une ligne par jour
def afficher_menu(menu):
    for jour, (_, recette) in zip(JOURS, menu.iterrows()):
        with st.container(border=True):
            col_jour, col_plat, col_details = st.columns([1, 3, 3])
            col_jour.markdown(f"**{jour}**")
            col_plat.write(recette["nom"])
            
            # Le féculent affiché est celui choisi pour ce jour, sinon celui du plat
            composants = [
                recette["proteine_principale"],
                element_du_jour(recette, "feculent"),
                recette["legume_principal"],
            ]
            composants = [c for c in composants if pd.notna(c) and c != "aucun"]
            
            # .get : un ancien menu sauvegardé peut ne pas avoir la colonne salade
            if pd.notna(recette.get("salade")):
                composants.append(f"salade : {recette['salade']}")
            col_details.caption(" + ".join(composants))