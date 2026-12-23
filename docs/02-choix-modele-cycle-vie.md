# 2. Comparaison et choix du modèle de cycle de vie

## 2.1. Présentation des modèles

Pour réaliser le logiciel SOCODIS, trois modèles de cycle de vie ont été étudiés : le modèle en cascade, le modèle en V et le modèle itératif et incrémental.

Ces modèles permettent d'organiser les différentes étapes de développement d'un logiciel. Cependant, ils ne fonctionnent pas de la même manière.
## 2.2. Comparaison des trois modèles

| Critères | Modèle en cascade | Modèle en V | Modèle itératif et incrémental |
|---|---|---|---|
| Stabilité des besoins | Adapté aux besoins stables. | Adapté aux besoins stables. | Accepte les changements. |
| Présence du client | Principalement au début et à la fin. | Au début et lors de la validation. | Régulièrement pendant le projet. |
| Taille de l'équipe | Adapté aux petites et grandes équipes. | Adapté aux petites et grandes équipes. | Adapté aux petites équipes. |
| Gestion des risques | Les problèmes peuvent être détectés tardivement. | Les tests permettent de détecter les erreurs. | Les erreurs sont détectées progressivement. |
| Facilité des modifications | Modifications difficiles. | Modifications assez difficiles. | Modifications plus faciles. |

Chaque modèle possède des avantages et des limites. Le choix dépend des besoins du projet, de l'équipe et de la possibilité de modifier le logiciel pendant son développement.
## 2.3. Choix du modèle pour SOCODIS

Le modèle choisi pour le projet SOCODIS est le modèle itératif et incrémental.

Ce choix est justifié par plusieurs raisons :

- Le projet est réalisé individuellement.
- Le développement se fera progressivement.
- Chaque fonctionnalité pourra être testée avant de passer à la suivante.
- Les remarques de l'enseignant, qui joue le rôle du client, pourront être prises en compte.
- Les erreurs pourront être corrigées au fur et à mesure du développement.

Ce modèle permettra donc de mieux organiser le travail et de livrer le logiciel en plusieurs versions successives.
## 2.4. Les trois incréments du projet

Le logiciel SOCODIS sera développé en trois incréments.

**Incrément 1 : Gestion des produits et des magasins**

- Enregistrement des produits.
- Modification des informations des produits.
- Consultation des produits.
- Gestion des stocks dans les trois magasins.

**Démonstration 1 :** présenter l'enregistrement d'un produit et la consultation de la liste des produits.

**Incrément 2 : Gestion des commandes et des ventes**

- Enregistrement des ventes.
- Vérification des quantités disponibles.
- Mise à jour automatique des stocks.
- Refus des ventes lorsque le stock est insuffisant.

**Démonstration 2 :** présenter une vente et vérifier la mise à jour du stock.

**Incrément 3 : Suivi des stocks et rapports**

- Alertes lorsque le stock atteint le seuil minimum.
- Consultation des commandes.
- Récapitulatif journalier des ventes.
- Vérification générale du logiciel.

**Démonstration 3 :** présenter les alertes de stock et le récapitulatif des ventes.

## 2.5. Conclusion

Le modèle itératif et incrémental est le plus adapté au projet SOCODIS. Il permettra de développer le logiciel progressivement, de tester chaque fonctionnalité et de prendre en compte les remarques du client avant la livraison finale.
