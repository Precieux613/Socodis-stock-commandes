# 3. Identification des parties prenantes et recueil des besoins

## 3.1. Identification des parties prenantes

Les parties prenantes sont les personnes qui utilisent le logiciel SOCODIS, participent à son fonctionnement ou sont concernées par ses résultats.

Les principales parties prenantes du projet sont :

| Parties prenantes | Rôles et responsabilités |
|---|---|
| Directeur général | Supervise l'entreprise et consulte les résultats. |
| Responsable du magasin de Brazzaville | Suit les produits, les stocks et les ventes de son magasin. |
| Responsable du magasin de Dolisie | Suit les produits, les stocks et les ventes de son magasin. |
| Responsable du magasin de Pointe-Noire | Suit les produits, les stocks et les ventes de son magasin. |
| Gestionnaire de stock | Contrôle les quantités disponibles et les alertes de stock. |
| Vendeur | Enregistre les ventes et les commandes. |
| Administrateur informatique | Installe le logiciel et assure son suivi technique. |

Ces parties prenantes permettront de mieux comprendre les besoins de l'entreprise et de définir les fonctionnalités du logiciel.

## 3.2. Première séance de recueil des besoins : entretien

La première séance de recueil des besoins a été réalisée sous forme d'un entretien avec le client, représenté par l'enseignant.

**Objectif :** comprendre les difficultés rencontrées par SOCODIS et connaître les attentes du client.

**Technique utilisée :** entretien semi-directif.

**Questions et réponses recueillies :**

**1. Comment les produits sont-ils actuellement enregistrés ?**

Les produits sont enregistrés manuellement dans des cahiers ou des feuilles. On note leur nom, leur référence, leur prix et leur quantité disponible.

**2. Comment les stocks sont-ils suivis dans les trois magasins ?**

Chaque magasin suit ses stocks de son côté. Les responsables vérifient les quantités disponibles à l'aide de documents papier.

**3. Comment les ventes et les commandes sont-elles enregistrées ?**

Les ventes et les commandes sont notées manuellement dans des cahiers afin de garder une trace des opérations réalisées.

**4. Comment détectez-vous les ruptures de stock ?**

Les ruptures sont généralement détectées lorsque les employés constatent qu'un produit est presque épuisé ou qu'il n'est plus disponible.

**5. Quelles sont les difficultés les plus fréquentes ?**

Les principales difficultés sont les erreurs de saisie, les pertes de documents, le manque de suivi des stocks et les retards dans la détection des ruptures.

**6. Quelles informations souhaitez-vous consulter dans le logiciel ?**

Le client souhaite consulter les informations sur les produits, les quantités disponibles dans chaque magasin, les commandes, les ventes et les alertes de stock.

**7. Quelles fonctionnalités sont les plus importantes pour vous ?**

Les fonctionnalités les plus importantes sont la gestion des produits, le suivi des stocks dans les trois magasins, l'enregistrement des commandes et des ventes, la mise à jour automatique des stocks, les alertes de stock et le récapitulatif journalier des ventes.

**Résultat de l'entretien :**

L'entretien a permis de mieux comprendre les difficultés de SOCODIS et de confirmer les principales fonctionnalités attendues pour le futur logiciel.

## 3.3. Deuxième séance de recueil des besoins : observation

La deuxième séance de recueil des besoins est consacrée à l'observation du fonctionnement de la gestion des stocks et des ventes chez SOCODIS.

**Objectif :** comprendre les méthodes utilisées pour gérer les produits, les commandes, les ventes et les stocks dans les trois magasins.

**Technique utilisée :** observation directe.

**Éléments observés :**

1. **Enregistrement des produits :** les informations des produits sont notées manuellement dans des cahiers ou des feuilles.
2. **Suivi des stocks :** les quantités disponibles sont suivies séparément dans chaque magasin.
3. **Enregistrement des ventes :** les ventes sont notées manuellement afin de garder une trace des opérations.
4. **Mise à jour des stocks :** les quantités sont vérifiées et mises à jour à partir des ventes réalisées.
5. **Détection des ruptures :** les employés vérifient les quantités restantes pour repérer les produits presque épuisés.
6. **Bilan journalier :** les ventes de la journée sont regroupées à partir des informations enregistrées.

**Résultat de l'observation :**

L'observation permet de relever les limites de la gestion manuelle, notamment les risques d'erreurs, les difficultés de suivi et les retards dans la détection des ruptures de stock. Elle confirme l'intérêt de mettre en place un logiciel centralisé pour faciliter la gestion des trois magasins.

## 3.4. Les exigences fonctionnelles

Les exigences fonctionnelles décrivent les actions que le logiciel SOCODIS doit permettre de réaliser.

| Identifiant | Exigence fonctionnelle |
|---|---|
| EF01 | Le logiciel doit permettre d'enregistrer un produit. |
| EF02 | Le logiciel doit permettre de modifier les informations d'un produit. |
| EF03 | Le logiciel doit permettre de supprimer un produit. |
| EF04 | Le logiciel doit permettre de consulter la liste des produits. |
| EF05 | Le logiciel doit permettre d'associer un produit à un magasin. |
| EF06 | Le logiciel doit enregistrer les quantités disponibles. |
| EF07 | Le logiciel doit permettre d'enregistrer une commande. |
| EF08 | Le logiciel doit permettre d'enregistrer une vente. |
| EF09 | Le logiciel doit vérifier le stock disponible avant une vente. |
| EF10 | Le logiciel doit refuser une vente si le stock est insuffisant. |
| EF11 | Le logiciel doit diminuer automatiquement le stock après une vente validée. |
| EF12 | Le logiciel doit signaler les produits ayant atteint leur seuil minimum. |
| EF13 | Le logiciel doit permettre de consulter les stocks par magasin. |
| EF14 | Le logiciel doit permettre de consulter les commandes enregistrées. |
| EF15 | Le logiciel doit afficher un récapitulatif journalier des ventes. |

## 3.5. Les exigences non fonctionnelles

Les exigences non fonctionnelles décrivent les qualités et les conditions de fonctionnement du logiciel.

| Identifiant | Exigence non fonctionnelle |
|---|---|
| ENF01 | Le logiciel doit être simple à utiliser et facile à comprendre. |
| ENF02 | Les informations enregistrées doivent être conservées dans une base de données SQLite. |
| ENF03 | Le logiciel doit vérifier les données saisies afin de limiter les erreurs. |
| ENF04 | Le logiciel doit fonctionner sur un ordinateur équipé d'un système Windows. |

Ces exigences serviront de référence pendant la conception, le développement et les tests du logiciel.
## 3.6. Les cas d'utilisation

Les cas d'utilisation permettent de présenter les principales actions que les utilisateurs peuvent réaliser avec le logiciel SOCODIS.

### UC01 : Enregistrer une vente

**Acteur principal :** Vendeur.

**Objectif :** enregistrer la vente d'un produit et mettre à jour le stock.

**Précondition :** le produit doit être enregistré dans le logiciel.

**Scénario principal :**

1. Le vendeur ouvre le logiciel.
2. Il sélectionne son magasin.
3. Il choisit le produit à vendre.
4. Il indique la quantité demandée.
5. Le logiciel vérifie le stock disponible.
6. Le logiciel enregistre la vente.
7. Le stock est automatiquement diminué.

**Scénario alternatif :**

Si la quantité demandée est supérieure au stock disponible, le logiciel refuse la vente et affiche un message d'avertissement.

### UC02 : Gérer les produits

**Acteur principal :** Gestionnaire de stock.

**Objectif :** enregistrer, modifier, supprimer et consulter les produits.

**Précondition :** le gestionnaire doit avoir accès au logiciel.

**Scénario principal :**

1. Le gestionnaire ouvre le logiciel.
2. Il accède à la gestion des produits.
3. Il choisit une action : ajouter, modifier, supprimer ou consulter.
4. Il saisit ou sélectionne les informations nécessaires.
5. Le logiciel vérifie les informations.
6. Le logiciel enregistre les modifications et affiche le résultat.

**Scénario alternatif :**

Si les informations saisies sont incorrectes ou incomplètes, le logiciel affiche un message d'erreur et demande une correction.

### UC03 : Gérer les commandes

**Acteur principal :** Vendeur.

**Objectif :** enregistrer et consulter les commandes.

**Précondition :** le vendeur doit avoir accès au logiciel.

**Scénario principal :**

1. Le vendeur ouvre le logiciel.
2. Il accède à la gestion des commandes.
3. Il saisit les informations de la commande.
4. Il vérifie les informations saisies.
5. Le logiciel enregistre la commande.
6. Le vendeur peut consulter la commande enregistrée.

**Scénario alternatif :**

Si les informations sont incomplètes ou incorrectes, le logiciel affiche un message d'erreur.

### UC04 : Consulter les alertes et les rapports

**Acteur principal :** Directeur général.

**Objectif :** consulter les alertes de stock et le récapitulatif journalier des ventes.

**Précondition :** le directeur doit avoir accès au logiciel.

**Scénario principal :**

1. Le directeur ouvre le logiciel.
2. Il accède à la consultation des rapports.
3. Il sélectionne le magasin concerné.
4. Le logiciel affiche les produits ayant atteint leur seuil minimum.
5. Le logiciel affiche le récapitulatif journalier des ventes.

**Scénario alternatif :**

Si aucune alerte ou vente n'est enregistrée, le logiciel affiche un message indiquant qu'aucune donnée n'est disponible.

**US06 – Gestion des commandes**

En tant que vendeur, je veux enregistrer et consulter les commandes afin de suivre les demandes des clients.

## 3.7. Les récits utilisateurs (User Stories)

Les récits utilisateurs permettent de décrire les besoins du logiciel du point de vue de ses utilisateurs.

**US01 – Gestion des produits**

En tant que gestionnaire de stock, je veux enregistrer et modifier les produits afin de maintenir une liste de produits à jour.

**US02 – Consultation des stocks**

En tant que responsable de magasin, je veux consulter les quantités disponibles afin de connaître l'état du stock de mon magasin.

**US03 – Enregistrement des ventes**

En tant que vendeur, je veux enregistrer les ventes afin de suivre les produits vendus.

**US04 – Vérification du stock**

En tant que vendeur, je veux que le logiciel vérifie les quantités disponibles avant chaque vente afin d'éviter les ventes sur des produits épuisés.

**US05 – Alertes et récapitulatif**

En tant que directeur, je veux consulter les alertes de stock et le récapitulatif journalier des ventes afin de mieux suivre les activités de l'entreprise.
## 3.8. Matrice de traçabilité

La matrice de traçabilité permet de relier les exigences aux cas d'utilisation, aux récits utilisateurs et aux tests prévus.

| Exigences | Cas d'utilisation | User Stories | Tests prévus |
|---|---|---|---|
| EF01 à EF04 | UC02 | US01 | T01 à T04 |
| EF05 à EF06 | UC02 | US01, US02 | T05 à T06 |
| EF07 | UC03 | US06 | T07 |
| EF08 à EF11 | UC01 | US03, US04 | T08 à T11 |
| EF12 | UC04 | US05 | T12 |
| EF13 | UC02 | US02 | T13 |
| EF14 | UC03 | US06 | T14 |
| EF15 | UC04 | US05 | T15 |
| ENF01 | UC01 à UC04 | US01 à US06 | T16 |
| ENF02 | UC01 à UC04 | US01 à US06 | T17 |
| ENF03 | UC01 à UC04 | US01 à US06 | T18 |
| ENF04 | UC01 à UC04 | US01 à US06 | T19 |

Les tests indiqués sont prévus pour la phase de vérification du logiciel. Ils seront réalisés pendant l'étape des tests.

## 3.9. Conclusion

Cette étape a permis d'identifier les principales parties prenantes, de préparer le recueil des besoins et de définir les exigences fonctionnelles et non fonctionnelles du logiciel SOCODIS.

Les cas d'utilisation, les récits utilisateurs et la matrice de traçabilité serviront de base pour la rédaction du cahier des charges.