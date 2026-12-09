import streamlit as st
import datetime

from src.affichage_menu import afficher_menu
from src.historique import MOIS, dates_de_la_semaine, grouper_par_annee_et_mois
from src.sauvegarde_menus import charger_menu, lister_menus, sauvegarder_menu
from src.favoris import ajouter_favori, est_favori, retirer_favori
from src.recherche import derniere_fois

# %% Favoris : ajouter ou retirer le cœur d'un menu
def _basculer_favori(utilisateur, annee, semaine):
    # Un clic ajoute le favori, un deuxième clic le retire
    if est_favori(utilisateur, annee, semaine):
        retirer_favori(utilisateur, annee, semaine)
    else:
        ajouter_favori(utilisateur, annee, semaine)

# %% Confirmation : ouvrir ou fermer la demande
def _demander_confirmation(choix):
    st.session_state["a_confirmer"] = choix  # None = fermée


# %% Réutilisation : copier un ancien menu sur la semaine actuelle
def _utiliser_menu(utilisateur, annee, semaine, menu):
    sauvegarder_menu(utilisateur, annee, semaine, menu)  # écrase le menu de la semaine actuelle
    # Remplace aussi le menu en mémoire, sinon l'ancien resterait affiché
    st.session_state["menu_semaine"] = menu.copy()
    st.session_state["semaine_du_menu"] = (annee, semaine)
    st.session_state["menu_reutilise"] = True  # pour le message vert
    _demander_confirmation(None)  # referme la confirmation

# %% Recherche : ouvrir un menu trouvé
def _ouvrir_semaine(annee, semaine):
    st.session_state["semaine_historique"] = (annee, semaine)
    st.session_state["annee_historique"] = annee

# %% Recherche : une ligne de résultat
def _afficher_resultat(r):
    # Bouton à gauche, plats trouvés à droite
    col_bouton, col_plats = st.columns([1, 3], vertical_alignment="center")
    col_bouton.button(f"Semaine {r['semaine']} ({r['annee']})",
                      key=f"resultat_{r['annee']}_{r['semaine']}",
                      on_click=_ouvrir_semaine, args=(r["annee"], r["semaine"]))
    col_plats.caption(", ".join(r["plats"]))

# %% Recherche : barre avec loupe et résultats
def _afficher_recherche(utilisateur):
    terme = st.text_input("Rechercher", placeholder="saumon, carbonara, végétarien...",
                          icon=":material/search:", key="recherche")
    if not terme.strip():
        return

    resultats = derniere_fois(utilisateur, terme)
    if not resultats:
        st.info("Aucun menu trouvé.")
        return

    # Le premier résultat est le plus récent
    il_y_a = resultats[0]["il_y_a"]
    quand = {0: "cette semaine", 1: "la semaine dernière"}.get(il_y_a, f"il y a {il_y_a} semaines")
    st.success(f"Dernière fois : {quand}.")

    # Le plus récent reste visible, les autres sont repliés
    _afficher_resultat(resultats[0])
    anciens = resultats[1:]
    if anciens:
        with st.expander(f"Autres résultats ({len(anciens)})"):
            for r in anciens:
                _afficher_resultat(r)

# %% Page: Historique des menus
def afficher_historique():
    st.title("Historique des menus")
    utilisateur = st.session_state["nom"]

    # Menus sauvegardés, rangés par année puis par mois (à créer avant de les utiliser)
    groupes = grouper_par_annee_et_mois(lister_menus(utilisateur))
    if not groupes:
        st.info("Aucun menu sauvegardé pour l'instant. Utilise « Sauvegarder ce menu » dans le menu de la semaine.")
        return
    
    # Barre de recherche en haut de la page
    _afficher_recherche(utilisateur)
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

    # Confirmation avant d'écraser, visible seulement après le premier clic
    choix_affiche = (annee_choisie, semaine_choisie)
    if st.session_state.get("a_confirmer") != choix_affiche:
        st.button(
            "Utiliser ce menu pour la semaine actuelle",
            on_click=_demander_confirmation,
            args=(choix_affiche,),
        )
    else:
        st.write(f"Le menu de la semaine {semaine_actuelle} sera remplacé et sauvegardé.")
        if est_favori(utilisateur, annee_actuelle, semaine_actuelle):
            # Prévenir : le favori ne garde pas de copie de l'ancien menu
            st.warning("Le menu actuel est dans tes favoris. En le remplaçant, tu perds sa version actuelle.")
        st.button(
            "Confirmer",
            on_click=_utiliser_menu,
            args=(utilisateur, annee_actuelle, semaine_actuelle, menu),
        )
        st.button("Annuler", on_click=_demander_confirmation, args=(None,))

    if st.session_state.pop("menu_reutilise", False):
        st.success("Menu copié sur la semaine actuelle.")