import pandas as pd
import streamlit as st


# %% Initialisation de la session
def initialiser_session():
    if "connecte" not in st.session_state:
        st.session_state["connecte"] = False
    if "nom" not in st.session_state:
        st.session_state["nom"] = ""


# %% Vérification des identifiants
def charger_comptes():
    return pd.read_csv("data/accounts.csv", dtype=str)


def authentifier(nom_saisi, mdp_saisi):
    comptes = charger_comptes()
    utilisateur_valide = comptes[
        (comptes["nom"].str.strip() == nom_saisi.strip())
        & (comptes["mot_de_passe"] == mdp_saisi)
    ]
    return not utilisateur_valide.empty


def mot_de_passe_valide(mot_de_passe):
    """Le mot de passe ne doit contenir aucun espace (ni tabulation)."""
    return not any(c.isspace() for c in mot_de_passe)


# %% Gestion de l'affichage conditionnel
def exiger_connexion():
    """Affiche le formulaire de connexion et arrête l'app tant que l'utilisateur n'est pas connecté."""
    initialiser_session()
    if st.session_state["connecte"]:
        return

    st.title("Connexion à l'application")
    st.subheader("Veuillez vous identifier pour accéder")

    nom_saisi = st.text_input("Nom d'utilisateur")
    mdp_saisi = st.text_input("Mot de passe", type="password")

    if st.button("Se connecter"):
        if not mot_de_passe_valide(mdp_saisi):
            st.error("Le mot de passe ne peut pas contenir d'espaces.")
        elif authentifier(nom_saisi, mdp_saisi):
            st.session_state["connecte"] = True
            st.session_state["nom"] = nom_saisi
            st.rerun()
        else:
            st.error("Nom d'utilisateur ou mot de passe incorrect.")

    st.stop()


# %% Barre latérale: message de bienvenue et bouton de déconnexion.
def barre_utilisateur():
    with st.sidebar:
        st.write(f"Bienvenue, **{st.session_state['nom']}**!")
        if st.button("Se déconnecter"):
            st.session_state["connecte"] = False
            st.session_state["nom"] = ""
            st.session_state.pop("menu_semaine", None)
            st.session_state.pop("semaine_du_menu", None)
            st.rerun()
        st.divider()