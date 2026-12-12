import datetime

import streamlit as st

from src.historique import MOIS, grouper_par_annee_et_mois
from src.sauvegarde_menus import lister_menus
from src.statistiques import statistiques_du_mois


# %% Un graphique en barres, ou un message s'il n'y a rien à compter
def _graphique(colonne, serie):
    if serie.empty:
        colonne.caption("Rien à compter.")
    else:
        colonne.bar_chart(serie)


# %% Page: Aperçu mensuel
def afficher_apercu_mensuel():
    st.title("Aperçu mensuel")
    utilisateur = st.session_state["nom"]
    aujourdhui = datetime.date.today()

    groupes = grouper_par_annee_et_mois(lister_menus(utilisateur))
    if not groupes:
        st.info("Aucun menu sauvegardé pour l'instant.")
        return

    # Choix de l'année et du mois (le mois en cours par défaut, s'il a des menus)
    col_annee, col_mois = st.columns(2)
    annee = col_annee.selectbox("Année", list(groupes), key="stats_annee")
    mois_disponibles = sorted(groupes[annee])
    if annee == aujourdhui.year and aujourdhui.month in mois_disponibles:
        defaut = mois_disponibles.index(aujourdhui.month)
    else:
        defaut = len(mois_disponibles) - 1
    mois = col_mois.selectbox(
        "Mois", mois_disponibles, index=defaut,
        format_func=lambda m: MOIS[m - 1].capitalize(),
        key=f"stats_mois_{annee}",  # la clé suit l'année : la liste des mois se remet à zéro
    )

    stats = statistiques_du_mois(utilisateur, annee, mois)
    if stats["nb_jours"] == 0:
        st.info("Aucun menu passé ou en cours pour ce mois.")
        return
    st.caption(f"{stats['nb_semaines']} semaine(s) et {stats['nb_jours']} jours comptés")

    # Protéines et féculents côte à côte
    col_proteines, col_feculents = st.columns(2)
    col_proteines.subheader("Protéines")
    _graphique(col_proteines, stats["proteines"])
    col_feculents.subheader("Féculents")
    _graphique(col_feculents, stats["feculents"])

    # Légumes : part des jours et répartition par catégorie
    st.subheader("Légumes")
    st.metric("Jours avec légume", f"{stats['pct_jours_avec_legume']:.0f} %")
    _graphique(st, stats["legumes"])