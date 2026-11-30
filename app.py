import streamlit as st
from streamlit_option_menu import option_menu

from src.access_securite import exiger_connexion, barre_utilisateur
from src.page_semaine import afficher_menu_semaine

# %% Connexion: tout ce qui suit n'est visible que si l'utilisateur est connecté
exiger_connexion()

# %% Barre latérale: message de bienvenue et bouton de déconnexion.
barre_utilisateur()

# %% Barre latérale: menu de navigation.
with st.sidebar:
    page_choisie = option_menu(
        menu_title="Menu principal",
        options=["Accueil", "Menu de la semaine"],
        icons=["house", "calendar"],
        default_index=0
    )

# %% Affichage de la page choisie
if page_choisie == "Accueil":
    st.title("Page d'accueil réservée")
    st.write("Ce contenu est uniquement accessible aux utilisateurs authentifiés")
elif page_choisie == "Menu de la semaine":
    afficher_menu_semaine()