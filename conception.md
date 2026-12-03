# Conception technique - TechStock

## Architecture en couches
- `config.py` : constantes (chemins, separateur, colonnes attendues, valeurs par defaut, categories)
- `csv_service.py` : lecture et ecriture des fichiers CSV (aucune regle metier)
- `validation.py` : nettoyage et validation des champs bruts (aucun acces disque ni base)
- `schema.sql` : creation des tables SQLite et contraintes
- `database.py` : connexion SQLite et requetes SQL parametrees (jamais de commit ici)
- `metier.py` : regles de gestion RG1 a RG10, orchestration et transactions (`commit` / `rollback`)
- `main.py` : menu CLI, saisies utilisateur et affichage
- `tests/` : tests pytest sur une base en memoire

## Regles de gestion -> fonctions

| Regle | Description | Fonction(s) | Fichier(s) |
|---|---|---|---|
| RG1 | Reference produit unique | `importer_produits` (set) + `UNIQUE` | `metier.py`, `schema.sql` |
| RG2 | Prix >= 0 et quantite entiere >= 0 | `convertir_prix`, `convertir_entier` + `CHECK` | `validation.py`, `schema.sql` |
| RG3 | Seuil defaut = 5, fournisseur defaut = Inconnu | `valider_produit` + `DEFAULT` | `validation.py`, `schema.sql` |
| RG4 | Quantite de vente > 0 et <= stock | `enregistrer_vente` + `CHECK` | `metier.py`, `schema.sql` |
| RG5 | Une vente diminue le stock | `enregistrer_vente` + `modifier_quantite` | `metier.py`, `database.py` |
| RG6 | Alerte si quantite <= seuil_alerte | `produits_en_alerte`, `enregistrer_vente` | `database.py`, `metier.py` |
| RG7 | Pas de suppression d'un produit vendu (bonus) | `supprimer_produit`, `compter_ventes_produit` | `metier.py`, `database.py` |
| RG8 | Lignes CSV invalides ecrites en rejets avec raison | `importer_produits` + `ecrire_csv` | `metier.py`, `csv_service.py` |
| RG9 | Historique ventes CSV ne modifie pas le stock (bonus) | `importer_ventes` | `metier.py` |
| RG10 | Prix fige dans la vente au moment de la vente | `enregistrer_vente` + `inserer_vente` | `metier.py`, `database.py` |

## Parcours d'une donnee

```text
data/produits.csv
  -> csv_service.lire_csv()        (liste de dict bruts)
  -> validation.valider_produit()  (dict propre et type)
       |-- si valide   -> database.inserer_produit() -> techstock.db (table produits)
       |-- si invalide -> ErreurValidation -> exports/rejets_produits.csv
```

## Schema de la base (brouillon)

Table `produits` :
- `id` : INTEGER PRIMARY KEY AUTOINCREMENT
- `reference` : TEXT NOT NULL UNIQUE
- `nom` : TEXT NOT NULL
- `categorie` : TEXT NOT NULL
- `prix` : REAL NOT NULL CHECK (prix >= 0)
- `quantite` : INTEGER NOT NULL CHECK (quantite >= 0)
- `seuil_alerte` : INTEGER NOT NULL DEFAULT 5 CHECK (seuil_alerte >= 0)
- `fournisseur` : TEXT NOT NULL DEFAULT 'Inconnu'

Table `ventes` :
- `id` : INTEGER PRIMARY KEY AUTOINCREMENT
- `produit_id` : INTEGER NOT NULL REFERENCES produits(id)
- `date_vente` : TEXT NOT NULL
- `quantite` : INTEGER NOT NULL CHECK (quantite > 0)
- `prix_unitaire` : REAL NOT NULL CHECK (prix_unitaire >= 0)

Relation : 1 produit -> 0..N ventes (`PRAGMA foreign_keys = ON`).
