# 06 – SUIVI DES ANOMALIES

## 1. Présentation

Ce document présente les anomalies rencontrées pendant les tests du logiciel SOCODIS, leurs conséquences et les solutions appliquées.

## 2. Tableau de suivi des anomalies

| ID | Anomalie | Gravité | Solution appliquée | Statut |
|---|---|---|---|---|
| BUG-001 | Blocage de la base de données pendant la modification d'un produit (`database is locked`). | Moyenne | Arrêter les programmes utilisant la base de données, puis relancer la modification. | Résolue |
| BUG-002 | Message technique SQLite affiché lors de l'ajout d'une référence de produit déjà existante. | Faible | Le logiciel refuse correctement le doublon. Un message plus simple devra être ajouté. | À améliorer |

## 3. Analyse des anomalies

### BUG-001 : Blocage de la base de données

- **Description :** La modification du produit PROD002 a échoué avec le message `database is locked`.
- **Cause constatée :** La base de données était utilisée ou verrouillée par un autre processus.
- **Conséquence :** La modification du produit ne pouvait pas être enregistrée.
- **Solution appliquée :** Arrêt du programme SOCODIS et fermeture des autres applications pouvant utiliser la base de données.
- **Résultat :** La modification a ensuite réussi.

### BUG-002 : Message d'erreur peu compréhensible

- **Description :** Lorsqu'une référence de produit existe déjà, SQLite affiche un message technique.
- **Conséquence :** Un utilisateur débutant peut avoir du mal à comprendre le problème.
- **Amélioration prévue :** Afficher un message simple : « Cette référence existe déjà. Veuillez en choisir une autre. »

## 4. Bilan

Deux anomalies ont été identifiées pendant les tests.

- Une anomalie a été résolue.
- Une amélioration de l'affichage des messages reste à réaliser.

Le suivi des anomalies permet d'améliorer progressivement la fiabilité et la facilité d'utilisation de SOCODIS.

## 5. Conclusion

Les anomalies rencontrées ont été analysées et documentées. Leur suivi permettra d'améliorer le logiciel avant sa livraison.