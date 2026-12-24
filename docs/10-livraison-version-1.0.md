# DOCUMENT DE LIVRAISON – SOCODIS VERSION 1.0

## 1. Présentation

SOCODIS est un logiciel de gestion destiné à faciliter les activités d'une entreprise de distribution possédant plusieurs magasins.

La version 1.0 est une première version fonctionnelle développée avec Python et SQLite.

## 2. Fonctionnalités disponibles

Le logiciel permet de :

- Ajouter, afficher, modifier et supprimer des produits.
- Consulter les stocks par magasin.
- Ajouter des quantités aux stocks.
- Enregistrer et consulter les commandes.
- Enregistrer les ventes.
- Vérifier les quantités disponibles avant une vente.
- Refuser une vente lorsque le stock est insuffisant.
- Diminuer automatiquement le stock après une vente.
- Consulter les rapports et les recettes.
- Afficher les alertes de stock minimum.

## 3. Technologies utilisées

- Langage : Python 3.13.
- Base de données : SQLite.
- Outil de développement : Visual Studio Code.
- Gestion du code : Git et GitHub.

## 4. Résultats des tests

Le logiciel a fait l'objet de 24 tests.

Résultat : 24 tests réussis sur 24, soit 100 % de réussite.

Les principales fonctionnalités ont été vérifiées, notamment la gestion des produits, des stocks, des commandes, des ventes et des rapports.

## 5. Limites connues

La version 1.0 présente encore certaines limites :

- Absence de connexion avec identifiant et mot de passe.
- Absence de gestion des rôles des utilisateurs.
- Absence de sauvegarde automatique de la base de données.
- Gestion des commandes encore limitée.
- Absence d'application Android.
- Absence de synchronisation entre plusieurs appareils.

## 6. Installation et lancement

Prérequis :
- Installer Python.
- Télécharger ou cloner le projet SOCODIS.
- Ouvrir le dossier du projet dans PowerShell.

Commande de lancement :

```powershell
python .\src\main.py
```

La base de données SQLite est utilisée pour conserver les informations du logiciel.

## 7. Améliorations prévues

Les prochaines versions pourront intégrer :

- La connexion des utilisateurs.
- La gestion des rôles et des autorisations.
- La sauvegarde automatique des données.
- L'amélioration de la gestion des commandes.
- Une application Windows et Android.
- Le partage des données et leur synchronisation entre appareils.

## 8. Conclusion

La version 1.0 de SOCODIS constitue une première solution fonctionnelle pour la gestion des produits, des stocks, des commandes et des ventes.

Les tests réalisés ont permis de vérifier le fonctionnement des principales fonctionnalités. Des améliorations restent nécessaires pour rendre le logiciel plus complet et plus adapté aux besoins de l'entreprise.