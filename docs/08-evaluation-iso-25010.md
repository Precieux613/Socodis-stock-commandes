# 08 – ÉVALUATION DE SOCODIS SELON ISO/IEC 25010

## 1. Présentation

ISO/IEC 25010 est une norme internationale qui permet d'évaluer la qualité d'un logiciel selon plusieurs caractéristiques.

Nous utilisons cette norme pour examiner la qualité du logiciel SOCODIS.

## 2. Évaluation des caractéristiques

### 2.1 Adéquation fonctionnelle

SOCODIS permet de gérer les produits, les stocks, les commandes, les ventes et les rapports.

**Évaluation :** Satisfaisante pour les fonctionnalités développées et testées.

### 2.2 Efficacité des performances

Le logiciel utilise Python et SQLite pour enregistrer et consulter les données.

**Évaluation :** Non mesurée précisément. Des tests de performance seront nécessaires avec une grande quantité de données.

### 2.3 Compatibilité

Le logiciel fonctionne dans l'environnement Windows 11 avec Python 3.13.

**Évaluation :** Satisfaisante dans l'environnement testé.

### 2.4 Facilité d'utilisation

Le logiciel utilise des menus simples et des choix numérotés.

**Évaluation :** Satisfaisante, mais les messages d'erreur peuvent être améliorés.

### 2.5 Fiabilité

Les données restent enregistrées après le redémarrage du logiciel. Les ventes vérifient également les quantités disponibles avant de diminuer le stock.

**Évaluation :** Satisfaisante pour les scénarios testés. Le blocage de la base de données rencontré pendant les tests reste un point de vigilance.

### 2.6 Sécurité

Le logiciel ne possède pas encore de système complet de connexion et de gestion des droits des utilisateurs.

**Évaluation :** Insuffisante à ce stade. Une protection des accès doit être ajoutée.

### 2.7 Maintenabilité

Le code est organisé en plusieurs fichiers : produits, stocks, commandes, ventes, rapports et base de données. Le projet est suivi avec Git et GitHub.

**Évaluation :** Satisfaisante, avec des possibilités d'amélioration.

### 2.8 Portabilité

Le logiciel fonctionne actuellement dans l'environnement Windows 11 testé. Son fonctionnement sur d'autres systèmes n'a pas encore été vérifié.

**Évaluation :** Partiellement satisfaisante.

## 3. Tableau récapitulatif

| Caractéristique | Évaluation |
|---|---|
| Adéquation fonctionnelle | Satisfaisante |
| Performances | À mesurer |
| Compatibilité | Satisfaisante sur Windows 11 |
| Facilité d'utilisation | Satisfaisante |
| Fiabilité | Satisfaisante pour les tests réalisés |
| Sécurité | À améliorer |
| Maintenabilité | Satisfaisante |
| Portabilité | Partielle |

## 4. Améliorations proposées

Pour améliorer la qualité de SOCODIS, nous proposons :

- Ajouter une connexion avec identifiant et mot de passe.
- Mettre en place des droits selon les utilisateurs.
- Améliorer les messages d'erreur.
- Ajouter un système de sauvegarde automatique.
- Tester le logiciel avec un grand nombre de produits et de ventes.
- Améliorer la gestion des erreurs liées à la base de données.

## 5. Conclusion

L'évaluation montre que SOCODIS possède déjà plusieurs qualités importantes. Cependant, des améliorations sont nécessaires concernant la sécurité, les sauvegardes et les performances avant une utilisation professionnelle complète.