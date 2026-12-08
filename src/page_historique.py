import streamlit as st

from src.affichage_menu import afficher_menu
from src.historique import MOIS, dates_de_la_semaine, grouper_par_annee_et_mois
from src.sauvegarde_menus import charger_menu, lister_menus


# %% Page: Historique des menus
def afficher_historique():
    st.title("Historique des menus")
    utilisateur = st.session_state["nom"]

    groupes = grouper_par_annee_et_mois(lister_menus(utilisateur))
    if not groupes:
        st.info("Aucun menu sauvegardé pour l'instant. Utilise « Sauvegarder ce menu » dans le menu de la semaine.")
        return

    annee = st.selectbox("Année", list(groupes))
    for mois, semaines in groupes[annee].items():
        with st.expander(MOIS[mois - 1].capitalize(), expanded=True):
            colonnes = st.columns(len(semaines))
            for colonne, semaine in zip(colonnes, semaines):
                lundi, vendredi = dates_de_la_semaine(annee, semaine)
                clic = colonne.button(
                    f"Semaine {semaine}",
                    key=f"historique_{annee}_{semaine}",
                    help=f"{lundi:%d/%m} au {vendredi:%d/%m}",
                )
                if clic:
                    st.session_state["semaine_historique"] = (annee, semaine)

    choix = st.session_state.get("semaine_historique")
    if choix is None:
        return
    annee_choisie, semaine_choisie = choix
    menu = charger_menu(utilisateur, annee_choisie, semaine_choisie)
    st.divider()
    if menu is None:
        st.warning("Ce menu n'existe plus.")
        return
    lundi, vendredi = dates_de_la_semaine(annee_choisie, semaine_choisie)
    st.subheader(f"Semaine {semaine_choisie} ({lundi:%d/%m/%Y} au {vendredi:%d/%m/%Y})")
    afficher_menu(menu)