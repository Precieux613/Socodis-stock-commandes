# 1. Présentation du problème

SOCODIS est une entreprise qui distribue des produits dans trois magasins situés à Brazzaville, Dolisie et Pointe-Noire.

Actuellement, la gestion des commandes et des stocks se fait manuellement à l'aide de cahiers et de feuilles séparées. Cette méthode présente plusieurs difficultés :

- Les informations sur les stocks sont difficiles à suivre.
- Des ventes peuvent être effectuées alors que les produits sont épuisés.
- Les ruptures de stock sont parfois détectées tardivement.
- Les responsables ont des difficultés à connaître rapidement les quantités disponibles dans chaque magasin.
- Le suivi des ventes quotidiennes demande beaucoup de temps.

Ces problèmes peuvent provoquer des erreurs, des pertes de temps et une mauvaise organisation des stocks.

Pour résoudre ces difficultés, SOCODIS souhaite mettre en place un logiciel permettant de centraliser et de faciliter la gestion des produits, des commandes et des stocks.
# 2. Solution informatique proposée

La solution proposée est de développer un logiciel de gestion des commandes et des stocks avec Python et SQLite.

Le logiciel permettra de :

- Enregistrer les produits avec leur nom, leur code, leur prix et leur quantité.
- Gérer les produits dans les trois magasins.
- Enregistrer les commandes et les ventes.
- Mettre automatiquement à jour les quantités après chaque vente.
- Refuser une vente lorsque la quantité demandée est supérieure au stock disponible.
- Signaler les produits dont le stock atteint le seuil minimum.
- Consulter les stocks et les commandes de chaque magasin.
- Afficher un récapitulatif journalier des ventes.

Le logiciel sera d'abord développé pour être utilisé sur un ordinateur.

Le choix de Python permettra de développer les fonctionnalités du logiciel. SQLite permettra de stocker les informations dans une base de données.

Cette solution doit faciliter le travail des responsables, réduire les erreurs et améliorer le suivi des stocks.
# 3. Les huit activités du cycle de vie du logiciel

La réalisation du logiciel SOCODIS suivra huit activités principales :

1. **Étude des besoins :** comprendre les difficultés de SOCODIS et identifier les besoins des utilisateurs.
2. **Analyse :** étudier les besoins et définir les fonctionnalités du logiciel.
3. **Conception :** préparer l'organisation du logiciel et la structure de la base de données.
4. **Développement :** programmer les différentes fonctionnalités avec Python et SQLite.
5. **Tests :** vérifier le fonctionnement du logiciel et corriger les erreurs.
6. **Déploiement :** installer et mettre le logiciel à la disposition des utilisateurs.
7. **Documentation et formation :** expliquer le fonctionnement du logiciel et apprendre aux utilisateurs à s'en servir.
8. **Maintenance :** corriger les problèmes et améliorer le logiciel après sa mise en service.
# 4. Les risques du projet et les moyens de prévention

Plusieurs risques peuvent apparaître pendant la réalisation du logiciel SOCODIS.

| Risques | Moyens de prévention |
|---|---|
| Manque de temps pour terminer le projet. | Organiser le travail et respecter un calendrier. |
| Erreurs dans le programme. | Effectuer régulièrement des tests. |
| Perte des données. | Faire des copies de sauvegarde de la base de données. |
| Mauvaise gestion des stocks. | Vérifier les quantités avant chaque vente. |
| Difficultés avec Python ou SQLite. | Consulter la documentation et pratiquer régulièrement. |
| Mauvaise compréhension des besoins. | Vérifier les besoins avec l'enseignant qui joue le rôle du client. |
# 5. Estimation de la charge de travail

Le projet SOCODIS sera réalisé individuellement. Le temps de travail sera réparti entre les différentes activités.

| Activités | Durée estimée |
|---|---:|
| Étude des besoins et analyse | 3 jours |
| Conception du logiciel et de la base de données | 3 jours |
| Développement des fonctionnalités | 8 jours |
| Tests et corrections | 4 jours |
| Documentation | 2 jours |
| Déploiement et vérification finale | 2 jours |
| **Total** | **22 jours** |

Cette estimation peut évoluer selon les difficultés rencontrées pendant le développement.

Le travail sera organisé progressivement afin de terminer le projet dans de bonnes conditions.
Le logiciel sera développé sur mesure, car SOCODIS possède des besoins particuliers liés à la gestion des stocks dans ses trois magasins. Une solution adaptée permettra de répondre précisément à ces besoins.