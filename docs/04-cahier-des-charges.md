# 4. Cahier des charges du logiciel SOCODIS

## 4.1. Présentation du projet

SOCODIS est une entreprise qui distribue des produits dans trois magasins situés à Brazzaville, Dolisie et Pointe-Noire.

Actuellement, la gestion des produits, des commandes, des ventes et des stocks est principalement réalisée manuellement. Cette méthode rend le suivi difficile et peut provoquer des erreurs.

Le projet consiste à développer un logiciel permettant de centraliser et de faciliter la gestion des produits, des commandes et des stocks des trois magasins.

## 4.2. Objectifs du logiciel

Le logiciel SOCODIS doit permettre de :

- Enregistrer et gérer les produits.
- Gérer les stocks de chaque magasin.
- Enregistrer les commandes et les ventes.
- Mettre à jour automatiquement les stocks après une vente.
- Empêcher une vente lorsque le stock est insuffisant.
- Signaler les produits ayant atteint leur seuil minimum.
- Consulter les ventes journalières.

## 4.3. Périmètre du projet

Le logiciel prendra en charge :

- La gestion des produits.
- La gestion des stocks dans les trois magasins.
- La gestion des commandes.
- L'enregistrement des ventes.
- Les alertes de stock minimum.
- La consultation des récapitulatifs journaliers.

Les fonctionnalités suivantes ne sont pas prévues dans cette première version :

- Le paiement en ligne.
- La gestion des salaires.
- La comptabilité.
- Le développement d'une application mobile.
- Le transfert de produits entre les magasins.

## 4.4. Utilisateurs du logiciel

Les principaux utilisateurs du logiciel sont :

- Le directeur général : consulte les rapports et les alertes.
- Les responsables des magasins : suivent les stocks de leurs magasins.
- Le vendeur : enregistre les commandes et les ventes.
- L'administrateur informatique : assure la gestion technique du logiciel.

## 4.5. Spécification détaillée des exigences

### Exigence EF01 : Enregistrer un produit

**Description :** le logiciel doit permettre à l'administrateur d'enregistrer un nouveau produit avec son nom, sa référence, son prix et les informations nécessaires.

**Critères d'acceptation :**

- **Étant donné** que l'administrateur est dans la gestion des produits, **quand** il saisit des informations valides et valide l'enregistrement, **alors** le produit est enregistré dans la base de données.
- **Étant donné** que l'administrateur saisit des informations incomplètes, **quand** il valide l'enregistrement, **alors** le logiciel affiche un message d'erreur.

### Exigence EF08 : Enregistrer une vente

**Description :** le logiciel doit permettre au vendeur d'enregistrer une vente pour un produit disponible dans son magasin.

**Critères d'acceptation :**

- **Étant donné** qu'un produit possède une quantité suffisante, **quand** le vendeur enregistre une vente valide, **alors** la vente est enregistrée et le stock est diminué automatiquement.
- **Étant donné** que la quantité demandée est supérieure au stock disponible, **quand** le vendeur tente d'enregistrer la vente, **alors** le logiciel refuse la vente et affiche un message d'erreur.

### Exigence EF12 : Signaler les produits ayant atteint le seuil minimum

**Description :** le logiciel doit signaler les produits dont la quantité disponible est égale ou inférieure au seuil minimum défini.

**Critères d'acceptation :**

- **Étant donné** qu'un produit atteint son seuil minimum, **quand** l'utilisateur consulte les alertes, **alors** le logiciel affiche ce produit.
- **Étant donné** qu'aucun produit n'a atteint son seuil minimum, **quand** l'utilisateur consulte les alertes, **alors** le logiciel indique qu'aucune alerte n'est disponible.

### Exigence EF15 : Consulter le récapitulatif journalier des ventes

**Description :** le logiciel doit permettre au directeur de consulter le récapitulatif des ventes réalisées pendant une journée.

**Critères d'acceptation :**

- **Étant donné** que des ventes ont été enregistrées pendant la journée, **quand** le directeur consulte le récapitulatif, **alors** le logiciel affiche les ventes de cette journée.
- **Étant donné** qu'aucune vente n'a été enregistrée pendant la journée, **quand** le directeur consulte le récapitulatif, **alors** le logiciel indique qu'aucune vente n'est disponible.

## 4.6. Contraintes techniques et exigences de qualité

### 4.6.1. Contraintes techniques

Le développement du logiciel SOCODIS respectera les contraintes suivantes :

- **Langage de programmation :** Python 3.13.
- **Base de données :** SQLite pour enregistrer les informations.
- **Environnement de développement :** Visual Studio Code.
- **Système d'exploitation :** Windows 11.
- **Gestion du code source :** Git et GitHub.

### 4.6.2. Exigences de qualité

Le logiciel devra respecter les exigences suivantes :

- **ENF01 – Facilité d'utilisation :** les menus et les fonctionnalités doivent être simples à comprendre.
- **ENF02 – Conservation des données :** les données enregistrées doivent être conservées correctement dans la base de données SQLite.
- **ENF03 – Vérification des données :** les informations saisies doivent être vérifiées afin de limiter les erreurs.
- **ENF04 – Compatibilité :** le logiciel doit fonctionner sur Windows 11.
- **ENF05 – Sécurité :** les informations doivent être protégées contre les accès non autorisés.
- **ENF06 – Sauvegarde :** le logiciel doit permettre de sauvegarder les données afin d'éviter leur perte.
- **Performance :** les opérations courantes doivent s'exécuter dans un délai raisonnable.

## 4.7. Règles de gestion

Le logiciel SOCODIS devra respecter les règles suivantes :

1. Chaque produit doit posséder une référence unique.
2. Chaque produit doit être associé à un magasin.
3. Une vente doit être liée à un produit et à un magasin.
4. Le logiciel doit vérifier la quantité disponible avant chaque vente.
5. Une vente ne doit pas être autorisée si le stock est insuffisant.
6. Après chaque vente validée, le stock doit être diminué automatiquement.
7. Un produit doit être signalé lorsque sa quantité disponible est égale ou inférieure à son seuil minimum.
8. Chaque commande enregistrée doit être conservée dans la base de données.
9. Le récapitulatif journalier doit présenter les ventes réalisées pendant la journée.
10. Les stocks doivent être suivis séparément pour chacun des trois magasins.
11. Chaque vente doit être enregistrée avec sa date afin de permettre la consultation des ventes journalières.

## 4.8. Validation du cahier des charges

Le présent cahier des charges décrit les besoins et les fonctionnalités attendues du logiciel SOCODIS.

Avant le début du développement, il doit être relu afin de vérifier :

- Que les besoins de SOCODIS sont bien présentés.
- Que les fonctionnalités prévues sont compréhensibles.
- Que les contraintes techniques sont clairement définies.
- Que les critères d'acceptation permettent de vérifier le bon fonctionnement du logiciel.

Une validation sera demandée à l'enseignant, qui joue le rôle du client. Les remarques et les modifications demandées seront prises en compte avant ou pendant le développement.