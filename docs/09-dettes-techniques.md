# 09 – DETTES TECHNIQUES DE SOCODIS

## 1. Présentation

Une dette technique représente un problème ou une amélioration reportée dans un logiciel. Elle peut rendre les futures modifications plus difficiles si elle n'est pas traitée.

Ce document présente trois dettes techniques identifiées dans SOCODIS.

## 2. Les trois dettes techniques

### Dette technique 1 : Absence de système de connexion

- **Description :** SOCODIS ne possède pas encore de système d'identification des utilisateurs.
- **Conséquence :** Il est difficile de contrôler les personnes qui utilisent le logiciel.
- **Amélioration prévue :** Ajouter une connexion avec identifiant et mot de passe.
- **Priorité :** Élevée.

### Dette technique 2 : Messages d'erreur peu compréhensibles

- **Description :** Certaines erreurs affichent directement des messages techniques provenant de SQLite.
- **Conséquence :** Les utilisateurs peuvent avoir du mal à comprendre les problèmes.
- **Amélioration prévue :** Afficher des messages simples et compréhensibles.
- **Priorité :** Moyenne.

### Dette technique 3 : Absence de sauvegarde automatique

- **Description :** Le logiciel ne possède pas encore de système automatique de sauvegarde de la base de données.
- **Conséquence :** Une panne ou une mauvaise manipulation pourrait entraîner une perte de données.
- **Amélioration prévue :** Ajouter un système de sauvegarde automatique et de restauration.
- **Priorité :** Élevée.

## 3. Tableau récapitulatif

| Dette technique | Priorité | Amélioration |
|---|---|---|
| Absence de connexion | Élevée | Ajouter une authentification |
| Messages techniques | Moyenne | Améliorer les messages d'erreur |
| Absence de sauvegarde | Élevée | Ajouter les sauvegardes automatiques |

## 4. Plan de traitement

Les dettes techniques seront traitées progressivement.

La sécurité et la sauvegarde des données seront prioritaires. L'amélioration des messages d'erreur sera également réalisée pour faciliter l'utilisation du logiciel.

## 5. Conclusion

L'identification des dettes techniques permet de connaître les limites actuelles de SOCODIS et de préparer les améliorations nécessaires pour les prochaines versions.