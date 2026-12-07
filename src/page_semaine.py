import datetime
import pandas as pd
import streamlit as st

from src.generateur_semaine import charger_recettes, generer_semaine
from src.saisons import saison_du_jour
from src.sauvegarde_menus import charger_menu, sauvegarder_menu

JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi"]


# %% Page: Menu de la semaine
def afficher_menu_semaine():
        
    aujourdhui = datetime.date.today()
    saison = saison_du_jour(aujourdhui)
    recettes = charger_recettes()
    annee_iso, numero_semaine, _ = aujourdhui.isocalendar()
    cle_semaine = (annee_iso, numero_semaine)
    st.title(f"Menu pour la semaine {numero_semaine}")
    st.subheader(aujourdhui.strftime("%d/%m/%Y"))

    # On garde le menu en mémoire: sinon il serait régénéré à chaque clic dans l'app.
    utilisateur = st.session_state["nom"]
    bouton = st.button("Générer un nouveau menu")
    menu_en_memoire = (
        "menu_semaine" in st.session_state
        and st.session_state.get("semaine_du_menu") == cle_semaine
    )

    try:
        if bouton:
            # Tirage libre : un menu vraiment nouveau
            st.session_state["menu_semaine"] = generer_semaine(
                recettes, nb_jours=len(JOURS), saison=saison
            )
            st.session_state["semaine_du_menu"] = cle_semaine
        elif not menu_en_memoire:
            # Premier affichage : menu sauvegardé s'il existe, sinon graine de la semaine
            menu_sauvegarde = charger_menu(utilisateur, annee_iso, numero_semaine)
            if menu_sauvegarde is not None:
                st.session_state["menu_semaine"] = menu_sauvegarde
            else:
                st.session_state["menu_semaine"] = generer_semaine(
                    recettes,
                    nb_jours=len(JOURS),
                    saison=saison,
                    graine=annee_iso * 100 + numero_semaine,
                )
            st.session_state["semaine_du_menu"] = cle_semaine
    except ValueError as erreur:
        st.error(str(erreur))
        st.stop()

    menu = st.session_state["menu_semaine"]
        
    if st.button("Sauvegarder ce menu"):
        sauvegarder_menu(utilisateur, annee_iso, numero_semaine, menu)
        st.success("Menu sauvegardé.")

# %% Échange de deux jours
    with st.expander("Échanger deux jours"):
        col_a, col_b, col_bouton = st.columns([2, 2, 1])
        jour_a = col_a.selectbox("Jour A", JOURS, index=0, key="echange_jour_a")
        jour_b = col_b.selectbox("Jour B", JOURS, index=1, key="echange_jour_b")
        # Le bouton est aligné avec les deux listes grâce à ce petit espace vide
        col_bouton.write("")
        if col_bouton.button("Échanger"):
            if jour_a == jour_b:
                st.warning("Choisis deux jours différents.")
            else:
                ordre = list(range(len(menu)))
                i, j = JOURS.index(jour_a), JOURS.index(jour_b)
                ordre[i], ordre[j] = ordre[j], ordre[i]
                menu = menu.iloc[ordre].reset_index(drop=True)
                st.session_state["menu_semaine"] = menu

    # %% Affichage: une ligne par jour
    for jour, (_, recette) in zip(JOURS, menu.iterrows()):
        with st.container(border=True):
            col_jour, col_plat, col_details = st.columns([1, 3, 3])
            col_jour.markdown(f"**{jour}**")
            col_plat.write(recette["nom"])
            # On ignore les cases vides (ex: la carbonara n'a pas de légume séparé)
            composants = [
                recette[colonne]
                for colonne in ["proteine_principale", "feculent_principal", "legume_principal"]
                if pd.notna(recette[colonne]) and recette[colonne] != "aucun"            ]
            col_details.caption(" + ".join(composants))