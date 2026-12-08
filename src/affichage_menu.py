import pandas as pd
import streamlit as st

JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi"]


# %% Affichage: une ligne par jour
def afficher_menu(menu):
    for jour, (_, recette) in zip(JOURS, menu.iterrows()):
        with st.container(border=True):
            col_jour, col_plat, col_details = st.columns([1, 3, 3])
            col_jour.markdown(f"**{jour}**")
            col_plat.write(recette["nom"])
            composants = [
                recette[colonne]
                for colonne in ["proteine_principale", "feculent_principal", "legume_principal"]
                if pd.notna(recette[colonne]) and recette[colonne] != "aucun"
            ]
            # .get : un ancien menu sauvegardé peut ne pas avoir la colonne salade
            if pd.notna(recette.get("salade")):
                composants.append(f"salade : {recette['salade']}")
            col_details.caption(" + ".join(composants))