import datetime
import pandas as pd
import streamlit as st

from src.generateur_semaine import charger_recettes, generer_semaine
from src.saisons import saison_du_jour
from src.sauvegarde_menus import charger_menu, sauvegarder_menu
from src.salades import (ajouter_salade_au_jour, charger_salades, retirer_salade_au_jour, salades_de_saison,)
from src.affichage_menu import JOURS, afficher_menu
from src.modification_menu import changer_element, retablir_element
from src.produits import categories, produits_de_categorie

# %% Chargement : menu en mémoire, sinon sauvegardé, sinon graine (sauvegardée aussitôt)
def _tirer_menu(recettes, saison, graine=None):
    """Plats de la semaine, avec une colonne 'salade' vide (on l'ajoute à la main)."""
    menu = generer_semaine(recettes, nb_jours=len(JOURS), saison=saison, graine=graine)
    menu["salade"] = None
    return menu



# %% Page: Menu de la semaine
def afficher_menu_semaine():
    aujourdhui = datetime.date.today()
    saison = saison_du_jour(aujourdhui)
    recettes = charger_recettes()
    annee_iso, numero_semaine, _ = aujourdhui.isocalendar()
    cle_semaine = (annee_iso, numero_semaine)
    utilisateur = st.session_state["nom"]
    st.title(f"Menu pour la semaine {numero_semaine}")
    st.subheader(aujourdhui.strftime("%d/%m/%Y"))

    # %% Chargement: menu en mémoire, sinon menu sauvegardé, sinon graine de la semaine
    menu_en_memoire = (
        "menu_semaine" in st.session_state
        and st.session_state.get("semaine_du_menu") == cle_semaine
    )
    if not menu_en_memoire:
        try:
            menu_sauvegarde = charger_menu(utilisateur, annee_iso, numero_semaine)
            if menu_sauvegarde is not None:
                st.session_state["menu_semaine"] = menu_sauvegarde
            else:
                nouveau_menu = _tirer_menu(
                    recettes, saison, graine=annee_iso * 100 + numero_semaine
                )
                # Menu de base gardé dès sa création : il apparaît dans l'historique
                sauvegarder_menu(utilisateur, annee_iso, numero_semaine, nouveau_menu)
                st.session_state["menu_semaine"] = nouveau_menu
            # Mémoriser la semaine : sans cette ligne, le brouillon est écrasé à chaque clic
            st.session_state["semaine_du_menu"] = cle_semaine
        except ValueError as erreur:
            st.error(str(erreur))
            st.stop()

    menu = st.session_state["menu_semaine"]
    if "salade" not in menu.columns:  # menu sauvegardé avant l'ajout des salades
        menu["salade"] = None


    # %% Affichage: une ligne par jour
    afficher_menu(menu)

    # %% Modifier le menu
    st.divider()
    st.subheader("Modifier le menu")

    if st.button("Générer un nouveau menu"):
        try:
            st.session_state["menu_semaine"] = _tirer_menu(recettes, saison)
        except ValueError as erreur:
            st.error(str(erreur))
            st.stop()
        st.rerun()

    with st.expander("Échanger deux jours"):
        col_a, col_b, col_bouton = st.columns([2, 2, 1])
        jour_a = col_a.selectbox("Jour A", JOURS, index=0, key="echange_jour_a")
        jour_b = col_b.selectbox("Jour B", JOURS, index=1, key="echange_jour_b")
        col_bouton.write("")
        if col_bouton.button("Échanger"):
            if jour_a == jour_b:
                st.warning("Choisis deux jours différents.")
            else:
                ordre = list(range(len(menu)))
                i, j = JOURS.index(jour_a), JOURS.index(jour_b)
                ordre[i], ordre[j] = ordre[j], ordre[i]
                st.session_state["menu_semaine"] = menu.iloc[ordre].reset_index(drop=True)
                st.rerun()

    with st.expander("Ajouter une salade"):
        col_jour_salade, col_ajout, col_retrait = st.columns([2, 1, 1])
        jour_salade = col_jour_salade.selectbox("Jour", JOURS, key="salade_jour")
        position = JOURS.index(jour_salade)
        col_ajout.write("")
        col_retrait.write("")
        if col_ajout.button("Ajouter / changer"):
            try:
                salades = salades_de_saison(charger_salades(), saison)
                st.session_state["menu_semaine"] = ajouter_salade_au_jour(menu, position, salades)
                st.rerun()
            except ValueError as erreur:
                st.warning(str(erreur))
        if col_retrait.button("Retirer"):
            st.session_state["menu_semaine"] = retirer_salade_au_jour(menu, position)
            st.rerun()


        # %% Éléments qu'on peut changer : nom affiché -> (élément, types de produits proposés)
    ELEMENTS_CHANGEABLES = {
        "Protéine": ("proteine", ["proteine"]),
        "Féculent": ("feculent", ["feculent"]),
        "Légume principal": ("legume_principal", ["legume", "fruit"]),
        "Légume secondaire": ("legume_secondaire", ["legume", "fruit"]),
    }

    # %% Changer un élément d'un jour
    with st.expander("Changer un élément"):
        col_jour, col_element = st.columns(2)
        jour_change = col_jour.selectbox("Jour", JOURS, key="changer_jour")
        nom_element = col_element.selectbox("Élément", list(ELEMENTS_CHANGEABLES), key="changer_element")
        element, types_produits = ELEMENTS_CHANGEABLES[nom_element]

        col_categorie, col_produit = st.columns(2)
        # Les clés contiennent l'élément et la catégorie : les listes se remettent à zéro quand ils changent
        categorie = col_categorie.selectbox(
            "Catégorie", categories(types_produits), key=f"changer_categorie_{element}"
        )
        produit = col_produit.selectbox(
            "Produit", produits_de_categorie(types_produits, categorie),
            key=f"changer_produit_{element}_{categorie}",
        )
        position_jour = JOURS.index(jour_change)

        col_appliquer, col_retablir = st.columns(2)
        if col_appliquer.button("Appliquer"):
            st.session_state["menu_semaine"] = changer_element(menu, position_jour, element, produit)
            st.rerun()
        if col_retablir.button("Revenir à l'original"):
            st.session_state["menu_semaine"] = retablir_element(menu, position_jour, element)
            st.rerun()

    st.divider()
    if st.button("Sauvegarder ce menu"):
        sauvegarder_menu(utilisateur, annee_iso, numero_semaine, menu)
        st.success("Menu sauvegardé.")