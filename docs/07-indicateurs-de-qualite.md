# 07 – INDICATEURS DE QUALITÉ DE SOCODIS

## 1. Présentation

Les indicateurs de qualité permettent de mesurer le fonctionnement du logiciel SOCODIS et de vérifier s'il répond aux besoins des utilisateurs.

## 2. Les quatre indicateurs

### Indicateur 1 : Taux de réussite des tests

- **Objectif :** Mesurer le nombre de tests réussis.
- **Résultat :** 24 tests réussis sur 24 tests exécutés.
- **Calcul :** (24 / 24) × 100 = 100 %.
- **Interprétation :** Tous les tests prévus ont été réussis.

### Indicateur 2 : Taux de résolution des anomalies

- **Objectif :** Mesurer le nombre d'anomalies résolues.
- **Résultat :** 1 anomalie résolue sur 2 anomalies identifiées.
- **Calcul :** (1 / 2) × 100 = 50 %.
- **Interprétation :** Une anomalie est résolue. Une amélioration reste à réaliser.

### Indicateur 3 : Taux de réussite de la conservation des données

- **Objectif :** Vérifier que les données restent disponibles après le redémarrage du logiciel.
- **Résultat :** Le test de redémarrage T24 a réussi.
- **Calcul :** (1 / 1) × 100 = 100 %.
- **Interprétation :** Les données enregistrées ont été conservées après le redémarrage.

### Indicateur 4 : Taux de réussite du contrôle des stocks lors des ventes

- **Objectif :** Vérifier que le logiciel contrôle correctement les quantités disponibles.
- **Résultat :** Les deux scénarios testés ont réussi : une vente avec stock suffisant et un refus de vente avec stock insuffisant.
- **Calcul :** (2 / 2) × 100 = 100 %.
- **Interprétation :** Le contrôle des stocks fonctionne correctement dans les scénarios testés.

## 3. Tableau récapitulatif

| Indicateur | Résultat |
|---|---:|
| Réussite des tests | 100 % |
| Résolution des anomalies | 50 % |
| Conservation des données | 100 % |
| Contrôle des stocks | 100 % |

## 4. Conclusion

Les résultats montrent que les principales fonctionnalités de SOCODIS fonctionnent correctement pendant les tests réalisés. Cependant, certaines améliorations restent nécessaires, notamment pour rendre les messages d'erreur plus faciles à comprendre.