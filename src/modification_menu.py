import pandas as pd

# %% Éléments modifiables : nom -> (colonne d'origine, colonne du remplacement)
# Pour étendre (protéine, légume...), il suffira d'ajouter une ligne ici.
# %% Éléments modifiables : nom -> (colonne d'origine, colonne du remplacement)
ELEMENTS = {
    "proteine": ("proteine_principale", "proteine_choisie"),
    "feculent": ("feculent_principal", "feculent_choisi"),
    "legume_principal": ("legume_principal", "legume_principal_choisi"),
    "legume_secondaire": ("legume_secondaire", "legume_secondaire_choisi"),
}

# %% Nettoyer la saisie : espaces en trop et minuscules
def _nettoyer(valeur):
    return " ".join(str(valeur).split()).lower()


# %% Changer un élément d'un jour (renvoie un nouveau menu, l'original ne bouge pas)
def changer_element(menu, position, element, valeur):
    if element not in ELEMENTS:
        raise ValueError(f"Élément inconnu : {element}")
    if not 0 <= position < len(menu):
        raise ValueError(f"Position invalide : {position}")
    valeur = _nettoyer(valeur)
    if not valeur:
        raise ValueError("La nouvelle valeur est vide.")

    _, colonne_choisie = ELEMENTS[element]
    nouveau = menu.copy()
    # La colonne doit pouvoir contenir du texte, même si elle est vide dans le CSV
    if colonne_choisie not in nouveau.columns:  # menu sauvegardé avant cette fonction
        nouveau[colonne_choisie] = None
    nouveau[colonne_choisie] = nouveau[colonne_choisie].astype(object)
    nouveau.iloc[position, nouveau.columns.get_loc(colonne_choisie)] = valeur
    return nouveau


# %% Revenir à l'original pour un jour
def retablir_element(menu, position, element):
    _, colonne_choisie = ELEMENTS[element]
    nouveau = menu.copy()
    if colonne_choisie in nouveau.columns:
        nouveau.iloc[position, nouveau.columns.get_loc(colonne_choisie)] = None
    return nouveau


# %% Valeur à afficher ou à compter : le remplacement s'il existe, sinon l'original
def element_du_jour(jour, element):
    origine, choisie = ELEMENTS[element]
    choix = jour.get(choisie)
    if pd.notna(choix) and str(choix).strip():
        return str(choix)
    return jour.get(origine)