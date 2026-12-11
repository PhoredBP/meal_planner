import pandas as pd
import streamlit as st


# %% Initialisation de la session
def initialiser_session():
    if "connecte" not in st.session_state:
        st.session_state["connecte"] = False
    if "nom" not in st.session_state:
        st.session_state["nom"] = ""


# %% Vérification des identifiants
def charger_comptes(chemin="data/accounts.csv"):
    return pd.read_csv(chemin, dtype=str)


def authentifier(nom_saisi, mdp_saisi, chemin="data/accounts.csv"):
    """Renvoie le nom du compte (tel qu'écrit dans le fichier) ou None.
    Comparaison exacte : majuscules et espaces comptent."""
    comptes = charger_comptes(chemin)
    valide = comptes[
        (comptes["nom"] == nom_saisi) & (comptes["mot_de_passe"] == mdp_saisi)
    ]
    if valide.empty:
        return None
    return valide.iloc[0]["nom"]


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
        nom_compte = authentifier(nom_saisi, mdp_saisi)  # None si identifiants faux
        if not mot_de_passe_valide(mdp_saisi):
            st.error("Le mot de passe ne peut pas contenir d'espaces.")
        elif nom_compte is not None:
            st.session_state["connecte"] = True
            st.session_state["nom"] = nom_compte  # le nom du fichier, pas celui tapé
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