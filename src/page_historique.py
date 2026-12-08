import streamlit as st
import datetime

from src.affichage_menu import afficher_menu
from src.historique import MOIS, dates_de_la_semaine, grouper_par_annee_et_mois
from src.sauvegarde_menus import charger_menu, lister_menus, sauvegarder_menu
from src.favoris import ajouter_favori, est_favori, retirer_favori

# %% Favoris : ajouter ou retirer le cœur d'un menu
def _basculer_favori(utilisateur, annee, semaine):
    # Un clic ajoute le favori, un deuxième clic le retire
    if est_favori(utilisateur, annee, semaine):
        retirer_favori(utilisateur, annee, semaine)
    else:
        ajouter_favori(utilisateur, annee, semaine)

# %% Réutilisation : copier un ancien menu sur la semaine actuelle
def _utiliser_menu(utilisateur, annee, semaine, menu):
    sauvegarder_menu(utilisateur, annee, semaine, menu)  # écrase le menu de la semaine actuelle
    # Remplace aussi le menu en mémoire, sinon l'ancien resterait affiché
    st.session_state["menu_semaine"] = menu.copy()
    st.session_state["semaine_du_menu"] = (annee, semaine)
    st.session_state["menu_reutilise"] = True  # pour le message de confirmation
    
# %% Page: Historique des menus
def afficher_historique():
    st.title("Historique des menus")
    utilisateur = st.session_state["nom"]

    # Menus sauvegardés, rangés par année puis par mois (à créer avant de les utiliser)
    groupes = grouper_par_annee_et_mois(lister_menus(utilisateur))
    if not groupes:
        st.info("Aucun menu sauvegardé pour l'instant. Utilise « Sauvegarder ce menu » dans le menu de la semaine.")
        return

    annee = st.selectbox("Année", list(groupes), key="annee_historique")  # clé utilisée par les favoris
    for mois, semaines in groupes[annee].items():
        with st.expander(MOIS[mois - 1].capitalize(), expanded=True):
            colonnes = st.columns(len(semaines))
            for colonne, semaine in zip(colonnes, semaines):
                lundi, vendredi = dates_de_la_semaine(annee, semaine)
                
                # Cœur rouge sur le bouton de la semaine si elle est en favori
                coeur = " ❤️" if est_favori(utilisateur, annee, semaine) else ""
                clic = colonne.button(
                    f"Semaine {semaine}{coeur}",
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

    # Titre de la semaine, avec le cœur cliquable à droite
    col_titre, col_coeur = st.columns([8, 1], vertical_alignment="center")
    col_titre.subheader(f"Semaine {semaine_choisie} ({lundi:%d/%m/%Y} au {vendredi:%d/%m/%Y})")
    favori = est_favori(utilisateur, annee_choisie, semaine_choisie)
    col_coeur.button(
        "❤️" if favori else "🤍",
        key="bouton_favori",
        help="Retirer des favoris" if favori else "Ajouter aux favoris",
        on_click=_basculer_favori,
        args=(utilisateur, annee_choisie, semaine_choisie),
    )    
    afficher_menu(menu)

    # Bouton de réutilisation, masqué pour la semaine actuelle
    annee_actuelle, semaine_actuelle, _ = datetime.date.today().isocalendar()
    if (annee_choisie, semaine_choisie) == (annee_actuelle, semaine_actuelle):
        return

    # Confirmation avant d'écraser
    with st.popover("Utiliser ce menu pour la semaine actuelle"):
        st.write(f"Le menu de la semaine {semaine_actuelle} sera remplacé et sauvegardé.")
        if est_favori(utilisateur, annee_actuelle, semaine_actuelle):
            st.warning("La semaine actuelle est en favori : le cœur désignera le nouveau menu.")
        st.button(
            "Confirmer",
            on_click=_utiliser_menu,
            args=(utilisateur, annee_actuelle, semaine_actuelle, menu),
        )

    if st.session_state.pop("menu_reutilise", False):
        st.success("Menu copié sur la semaine actuelle.")