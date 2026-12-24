# 5. Plan de tests et validation de SOCODIS

## 5.1. Objectif des tests

Les tests permettent de vérifier que le logiciel SOCODIS fonctionne correctement et répond aux besoins définis dans le cahier des charges.

Ils permettent également de détecter les erreurs, de vérifier la sécurité des opérations et de contrôler la conservation des données.

## 5.2. Environnement de test

Les tests ont été réalisés dans l'environnement suivant :

- Système d'exploitation : Windows 11.
- Langage de programmation : Python 3.13.
- Base de données : SQLite.
- Éditeur de code : Visual Studio Code.
- Terminal : PowerShell.
- Logiciel testé : SOCODIS.

## 5.3. Liste des cas de test et résultats

Les 24 cas de test suivants ont été exécutés pour vérifier les différentes fonctionnalités de SOCODIS.

| ID | Fonctionnalité testée | Résultat obtenu | Statut |
|---|---|---|---|
| T01 | Ajouter un produit valide | Produit PROD002 ajouté avec succès | Réussi |
| T02 | Ajouter un produit sans référence | Référence vide refusée | Réussi |
| T03 | Ajouter une référence déjà existante | Référence en double refusée | Réussi |
| T04 | Afficher les produits | Liste des produits affichée correctement | Réussi |
| T05 | Modifier un produit | PROD002 modifié et vérifié après correction | Réussi |
| T06 | Modifier un produit inexistant | Produit inexistant signalé | Réussi |
| T07 | Supprimer un produit sans historique | Produit PROD002 supprimé avec succès | Réussi |
| T08 | Supprimer un produit déjà vendu | Suppression refusée pour protéger l'historique | Réussi |
| T09 | Consulter les stocks | Stocks des trois magasins affichés | Réussi |
| T10 | Approvisionner un stock | 20 unités ajoutées à Dolisie | Réussi |
| T11 | Approvisionner avec une quantité nulle | Quantité nulle refusée | Réussi |
| T12 | Utiliser un identifiant de magasin invalide | Magasin invalide signalé | Réussi |
| T13 | Enregistrer une commande valide | Commande de Dolisie enregistrée | Réussi |
| T14 | Enregistrer une commande avec un magasin invalide | Magasin invalide refusé | Réussi |
| T15 | Afficher les commandes | Liste des commandes affichée | Réussi |
| T16 | Enregistrer une vente avec stock suffisant | Vente de 5 unités enregistrée | Réussi |
| T17 | Enregistrer une vente avec stock insuffisant | Vente refusée | Réussi |
| T18 | Enregistrer une vente avec une quantité nulle | Quantité nulle refusée | Réussi |
| T19 | Afficher les ventes | Liste des ventes affichée | Réussi |
| T20 | Consulter le nombre de produits | Nombre de produits affiché | Réussi |
| T21 | Consulter l'état des stocks | Stocks et alertes affichés correctement | Réussi |
| T22 | Consulter le chiffre d'affaires total | 150 000 FCFA affichés | Réussi |
| T23 | Consulter le chiffre d'affaires journalier | 75 000 FCFA affichés | Réussi |
| T24 | Vérifier la conservation des données | Produit retrouvé après redémarrage | Réussi |

## 5.4. Résultats généraux des tests

Les tests ont permis de vérifier les principales fonctionnalités du logiciel SOCODIS.

Les résultats obtenus sont les suivants :

- Gestion des produits : fonctionnement vérifié.
- Gestion des stocks : fonctionnement vérifié.
- Gestion des commandes : fonctionnement vérifié.
- Gestion des ventes : fonctionnement vérifié.
- Gestion des rapports : fonctionnement vérifié.
- Conservation des données : fonctionnement vérifié.

Sur les 24 cas de test exécutés, les 24 ont été réussis après correction de l'anomalie rencontrée pendant le test T05.

## 5.5. Anomalies détectées et corrections

Pendant les tests, une anomalie a été rencontrée lors de la modification d'un produit.

**Anomalie 1 : Verrouillage de la base de données**

- Test concerné : T05.
- Message obtenu : `database is locked`.
- Problème : la base de données SQLite était temporairement verrouillée et empêchait la modification du produit.
- Correction : arrêt du programme et fermeture des éventuels programmes utilisant la base de données.
- Résultat après correction : le produit PROD002 a été modifié avec succès et la modification a été vérifiée dans la liste des produits.

Le test T05 a donc été validé après cette correction.

## 5.6. Critères de réussite

Le logiciel SOCODIS est considéré comme fonctionnel lorsque :

- Il permet d'ajouter, modifier, afficher et supprimer les produits selon les règles définies.
- Il permet de consulter et d'approvisionner les stocks.
- Il empêche les ventes lorsque le stock est insuffisant.
- Il diminue automatiquement le stock après une vente validée.
- Il signale les produits dont le stock atteint le seuil minimum.
- Il permet d'enregistrer et de consulter les commandes.
- Il affiche les rapports de ventes et les chiffres d'affaires.
- Il conserve les données après la fermeture et le redémarrage du logiciel.

Les résultats obtenus montrent que les fonctionnalités testées répondent à ces critères.

## 5.7. Conclusion

Les tests réalisés sur SOCODIS ont permis de vérifier le fonctionnement des principales fonctionnalités du logiciel.

Les 24 cas de test ont été exécutés avec succès après la correction de l'anomalie rencontrée lors de la modification d'un produit.

Le logiciel permet de gérer les produits, les stocks, les commandes et les ventes des trois magasins de SOCODIS.

Cette phase de test constitue une étape importante avant la livraison de la première version du logiciel.