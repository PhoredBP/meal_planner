import pandas as pd
import streamlit as st

from src.favoris import lister_favoris
from src.historique import dates_de_la_semaine


# %% Lien : préparer l'ouverture d'un menu dans l'historique
def _ouvrir_dans_historique(annee, semaine):
    st.session_state["semaine_historique"] = (annee, semaine)  # menu à afficher
    st.session_state["annee_historique"] = annee  # année du menu déroulant
    st.session_state["aller_a_page"] = "Historique"  # lu par app.py


# %% Page: Favoris
def afficher_favoris():
    st.title("Favoris")

    st.subheader("Menus favoris")
    favoris = lister_favoris(st.session_state["nom"])  # plus récents en premier
    if favoris.empty:
        st.info("Aucun menu favori. Ajoute un cœur depuis l'historique.")

    for favori in favoris.itertuples():
        annee, semaine = int(favori.annee_iso), int(favori.semaine)
        lundi, vendredi = dates_de_la_semaine(annee, semaine)
        ajoute_le = pd.to_datetime(favori.date_ajout)
        st.button(
            f"❤️ Semaine {semaine} ({lundi:%d/%m/%Y} au {vendredi:%d/%m/%Y})",
            key=f"favori_{annee}_{semaine}",
            on_click=_ouvrir_dans_historique,
            args=(annee, semaine),
        )
        st.caption(f"Ajouté le {ajoute_le:%d/%m/%Y}")

    st.subheader("Recettes favorites")
    st.caption("À venir.")