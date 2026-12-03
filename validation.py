"""Couche DONNÉES – nettoyage et validation des lignes lues dans les CSV.

Règle : aucune lecture de fichier, aucun accès à la base ici.
Chaque fonction reçoit des chaînes de caractères brutes et retourne une valeur propre,
ou lève ErreurValidation avec un message compréhensible par le gérant.
"""
import config
import math

class ErreurValidation(Exception):
    """Levée quand une donnée ne respecte pas les règles de gestion."""


def nettoyer_texte(valeur):
    """Retourne la chaîne sans espaces superflus. None devient "" (chaîne vide)."""
    if valeur is None:
        return ""
    return valeur.strip()


def convertir_prix(valeur):                                   
    """Convertit un prix texte en float arrondi au centime (RG2)."""
    texte = nettoyer_texte(valeur).replace(",", ".")          
    if texte == "":                                           
        raise ErreurValidation("prix manquant")
    try:
        prix = float(texte)
    except ValueError:
        raise ErreurValidation(f"prix non numérique : '{texte}'")   
    if not math.isfinite(prix):                               
        raise ErreurValidation(f"prix non numérique : '{texte}'")
    if prix < 0:
        raise ErreurValidation(f"prix négatif : {prix}")     
    return round(prix, 2)                                     

def convertir_entier(valeur, champ, defaut=None, minimum=0):
    """Convertit un texte en entier >= minimum.

    champ  : nom du champ, utilisé dans les messages d'erreur ("quantite", "seuil_alerte"…)
    defaut : valeur retournée si le texte est vide ; si defaut est None, une valeur vide est une erreur.
    """
    # TODO (étape 4)
    raise NotImplementedError


def normaliser_categorie(valeur):
    """Retourne la forme officielle de la catégorie grâce à config.CATEGORIES.

    "  ecran " -> "Écran". Catégorie inconnue -> ErreurValidation.
    """
    # TODO (étape 4)
    raise NotImplementedError


def valider_produit(ligne):
    """Transforme une ligne brute de produits.csv en NOUVEAU dictionnaire propre et typé.

    Clés retournées : reference (majuscules), nom, categorie, prix (float), quantite (int),
    seuil_alerte (int, défaut RG3), fournisseur (défaut RG3).
    Lève ErreurValidation au premier problème rencontré.
    Attention : une ligne incomplète contient des valeurs None (voir cours 2.4).
    """
    # TODO (étape 4)
    raise NotImplementedError


# ---------------------------------------------------------------- BONUS (étape 6)
def valider_date(valeur):
    """BONUS – Vérifie le format AAAA-MM-JJ (datetime.strptime). Retourne la date (str)."""
    # TODO (étape 6, bonus)
    raise NotImplementedError


def valider_vente(ligne):
    """BONUS – Valide une ligne de ventes.csv -> {"date", "reference", "quantite" (int >= 1)}."""
    # TODO (étape 6, bonus)
    raise NotImplementedError
