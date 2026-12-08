import datetime

MOIS = [
    "janvier", "février", "mars", "avril", "mai", "juin",
    "juillet", "août", "septembre", "octobre", "novembre", "décembre",
]


# %% Mois d'une semaine ISO (celui de son jeudi)
def mois_de_la_semaine(annee_iso, semaine):
    return datetime.date.fromisocalendar(int(annee_iso), int(semaine), 4).month


# %% Lundi et vendredi d'une semaine ISO
def dates_de_la_semaine(annee_iso, semaine):
    lundi = datetime.date.fromisocalendar(int(annee_iso), int(semaine), 1)
    vendredi = datetime.date.fromisocalendar(int(annee_iso), int(semaine), 5)
    return lundi, vendredi


# %% Regroupement année -> mois -> semaines, du plus récent au plus ancien
def grouper_par_annee_et_mois(liste):
    """`liste` : DataFrame (annee_iso, semaine), comme renvoyé par lister_menus().
    Renvoie {annee: {mois: [semaines]}}."""
    groupes = {}
    for annee, semaine in zip(liste["annee_iso"], liste["semaine"]):
        mois = mois_de_la_semaine(annee, semaine)
        groupes.setdefault(int(annee), {}).setdefault(mois, []).append(int(semaine))
    return {
        annee: {mois: sorted(semaines, reverse=True) for mois, semaines in sorted(par_mois.items(), reverse=True)}
        for annee, par_mois in sorted(groupes.items(), reverse=True)
    }