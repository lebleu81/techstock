# Backlog produit - TechStock

## Utilisateurs
- Gérant : import des CSV, suivi du CA et de la valeur du stock
- Vendeur : consultation du catalogue, recherche produit et saisie des ventes
- Responsable des achats : suivi des produits sous le seuil d'alerte

## User Stories

### US1 - Importer les produits (Must)
En tant que gérant, je veux importer le fichier `produits.csv` en mettant de côté les lignes invalides afin d'avoir une base propre.
Critères d'acceptation :
- Étant donné `produits.csv` (32 lignes), quand je lance l'import, alors 24 produits valides sont enregistrés en base et 8 lignes invalides sont écrites dans `exports/rejets_produits.csv` avec la raison.
- Étant donné une ligne avec le prix `7,50` et la catégorie `cable`, quand j'importe, alors le produit est accepté avec le prix `7.5` et la catégorie `Câble`.
- Étant donné une ligne sans prix ou avec un prix `abc`, quand j'importe, alors la ligne est rejetée.

### US2 - Lister les produits (Must)
En tant que vendeur, je veux afficher la liste des produits afin de voir rapidement le catalogue et les stocks.

### US3 - Rechercher un produit (Must)
En tant que vendeur, je veux rechercher un produit par nom ou catégorie (sans tenir compte de la casse ni des accents) afin de renseigner rapidement un client.

### US4 - Enregistrer une vente (Must)
En tant que vendeur, je veux enregistrer une vente afin de mettre le stock à jour immédiatement.
Critères d'acceptation :
- Étant donné `REF001` avec 45 en stock (19,90 €), quand je vends 5 unités, alors le stock passe à 40 et une vente de 99,50 € est enregistrée.
- Étant donné `REF011` avec 0 en stock, quand je vends 1 unité, alors la vente est refusée (stock insuffisant) et la base n'est pas modifiée.
- Étant donné une quantité <= 0, quand je valide la vente, alors la vente est refusée.

### US5 - Voir les alertes de stock (Must)
En tant que responsable des achats, je veux lister les produits dont la quantité est inférieure ou égale au seuil d'alerte afin de savoir quoi recommander.

### US6 - Consulter les statistiques (Must)
En tant que gérant, je veux voir le nombre de produits, la valeur du stock et le CA total afin de suivre l'activité de la boutique.

### US7 - Importer l'historique des ventes (Should)
En tant que gérant, je veux importer `ventes.csv` sans modifier le stock actuel afin de récupérer l'historique du CA.

### US8 - Gérer le catalogue manuellement (Could)
En tant que gérant, je veux ajouter un produit, modifier un prix ou supprimer un produit jamais vendu afin de tenir le catalogue à jour.
