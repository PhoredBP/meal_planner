import streamlit as st
from streamlit_option_menu import option_menu

from src.access_securite import exiger_connexion, barre_utilisateur
from src.page_semaine import afficher_menu_semaine
from src.page_apercu_mensuel import afficher_apercu_mensuel
from src.page_explorer import afficher_explorer
from src.page_favoris import afficher_favoris
from src.saisons import saison_du_jour, AFFICHAGE_SAISON
from src.page_historique import afficher_historique

# %% Connexion: tout ce qui suit n'est visible que si l'utilisateur est connecté
exiger_connexion()

# %% Barre latérale: message de bienvenue et bouton de déconnexion.
barre_utilisateur()

# %% Barre latérale: menu de navigation.
PAGES = ["Accueil", "Menu de la semaine", "Aperçu mensuel", "Historique", "Explorer", "Favoris"]

with st.sidebar:
    # Page demandée par un lien (ex. un favori), utilisée une seule fois
    destination = st.session_state.pop("aller_a_page", None)
    page_choisie = option_menu(
        menu_title="Menu principal",
        options=PAGES,
        icons=["house", "calendar", "bar-chart", "clock-history", "search", "heart"],
        default_index=0,
        manual_select=PAGES.index(destination) if destination else None,
        key="menu_principal",
    )

# %% Affichage de la page choisie
if page_choisie == "Accueil":
    st.title("Page d'accueil réservée")
    st.write("Ce contenu est uniquement accessible aux utilisateurs authentifiés")
elif page_choisie == "Menu de la semaine":
    afficher_menu_semaine()
elif page_choisie == "Historique":
    afficher_historique()
elif page_choisie == "Aperçu mensuel":
    afficher_apercu_mensuel()
elif page_choisie == "Explorer":
    afficher_explorer()
elif page_choisie == "Favoris":
    afficher_favoris()