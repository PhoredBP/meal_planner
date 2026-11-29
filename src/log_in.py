import pandas as pd 
import streamlit as st
from streamlit_option_menu import option_menu

# %% Initialisation de la session
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "nom" not in st.session_state:
    st.session_state["nom"] = ""

#%% Vérification des identifiants
@st.cache_data
def load_accounts():
    return pd.read_csv("data/accounts.csv")

def authenticate(nom_input, mot_de_passe_input):
    df_accounts = load_accounts()
    utilisateur_valide = df_accounts[(df_accounts["nom"] == nom_input) & (df_accounts["mot_de_passe"].astype(str)  == mot_de_passe_input)]
    return not utilisateur_valide.empty

#%% Gestion de l'affichage conditionel
if not st.session_state["logged_in"]:
    st.title("Connexion à l'application")
    st.subheader("Veuillez vous identifier pour accéder")

    nom_input = st.text_input("Nom d'utilisateur")
    mot_de_passe_input = st.text_input("Mot de passe", type="password")

    if st.button("Se connecter"):
        if authenticate(nom_input, mot_de_passe_input):
            st.session_state["logged_in"] = True
            st.session_state["nom"] = nom_input
            st.success(f"Bienvenue: {nom_input}")
            st.rerun()
        else:
            st.error("Nom d'utilisateur ou mot de passe incorret.")
    st.stop()

#%% Bar latérale: Message de bienvenue et bouton de déconnexion.
with st.sidebar:
    st.write(f"Bienvenue, **{st.session_state["nom"]}**!")
    if st.button("Se déconnecter"):
        st.session_state["logged_in"] = False
        st.session_state["nom"] = ""
        st.rerun()
    st.divider()

#%% Bar latérale: Menu de navigation.
with st.sidebar:
    selected_page = option_menu(
        menu_title="Menu principal",
        options=["Accueil", "Weekly menu"],
        icons=["house", "calendar"],
        default_index=0
    )

if selected_page == "Accueil":
    st.title("Page d'Accueil Réservée")
    st.write("Ce contenu est uniquement accessible aux utilisateurs authentifiés")
elif selected_page == "Weekly menu":
    st.title(f"Menu pour la semaine '*ajouter fonction semaine de l'annee*'")
    st.write("Voici votre menu pour la semaine '*fonciton semaine de l'annee*'")
