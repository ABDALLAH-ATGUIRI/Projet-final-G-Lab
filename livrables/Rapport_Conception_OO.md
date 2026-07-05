# Rapport sur la Conception Orientée Objet
## Projet G-Lab — Gestion du parc de laboratoire technologique

**Auteur :** [Votre nom]  
**Date :** Juillet 2026  
**Module :** Programmation Orientée Objet / Java  

---

## 1. Introduction

### 1.1 Contexte

Le laboratoire technologique universitaire G-Lab dispose d'un parc hétérogène de matériel : automates industriels, drones embarqués et documentation technique. La gestion manuelle de ce stock s'avère fastidieuse et source d'erreurs.

L'application **G-Lab** répond à ce besoin en proposant une solution de gestion centralisée, persistante et ergonomique, développée en **Java 17** selon les principes de la **programmation orientée objet (POO)** et l'architecture **MVC** (Modèle-Vue-Contrôleur).

### 1.2 Objectifs du projet

- Modéliser les différents types de ressources du laboratoire par une hiérarchie de classes cohérente.
- Appliquer les quatre piliers de la POO : **abstraction**, **encapsulation**, **héritage** et **polymorphisme**.
- Séparer clairement les responsabilités entre interface graphique, logique métier et persistance des données.
- Garantir la validation des saisies et la persistance fiable via JDBC/SQLite.

---

## 2. Analyse du domaine

### 2.1 Identification des entités

| Entité | Description | Attributs communs | Attributs spécifiques |
|--------|-------------|-------------------|----------------------|
| **Ressource** | Entité abstraite représentant tout élément du stock | id, désignation, emplacement, quantité | — |
| **EquipementAutomate** | Automate industriel (Modbus, Profinet…) | (hérités) | marque, nombre E/S, protocole réseau |
| **EquipementDrone** | Drone avec capteurs embarqués | (hérités) | masse, autonomie de vol, type de capteur |
| **DocumentationTechnique** | Manuels et guides constructeur | (hérités) | auteur/constructeur, nombre de pages, lien PDF |

### 2.2 Relations entre entités

Toutes les ressources partagent une **relation d'héritage** avec la classe abstraite `Ressource`. Chaque sous-classe **spécialise** le comportement en redéfinissant les méthodes abstraites `getType()` et `getDiagnostic()`.

---

## 3. Diagramme de classes UML

```
┌─────────────────────────────────────────┐
│         <<abstract>> Ressource          │
├─────────────────────────────────────────┤
│ - id : int                              │
│ - designation : String                  │
│ - emplacement : String                  │
│ - quantite : int                        │
├─────────────────────────────────────────┤
│ + getType() : String        {abstract}  │
│ + getDiagnostic() : String  {abstract}  │
│ + getId() / setId()                     │
│ + getDesignation() / setDesignation()   │
│ + getEmplacement() / setEmplacement()   │
│ + getQuantite() / setQuantite()         │
│ + toString() : String                   │
└──────────────────┬──────────────────────┘
                   │
       ┌───────────┼───────────┐
       │           │           │
       ▼           ▼           ▼
┌─────────────┐ ┌─────────────┐ ┌──────────────────────┐
│ Equipement  │ │ Equipement  │ │ Documentation        │
│ Automate    │ │ Drone       │ │ Technique            │
├─────────────┤ ├─────────────┤ ├──────────────────────┤
│ - marque    │ │ - masse     │ │ - auteurConstructeur │
│ - nbES      │ │ - autonomie │ │ - nombrePages        │
│ - protocole │ │ - capteur   │ │ - lienManuelPdf      │
└─────────────┘ └─────────────┘ └──────────────────────┘
```

### 3.1 Architecture globale MVC

```
┌──────────────┐     appelle      ┌────────────────────┐     utilise     ┌──────────────┐
│   VUE        │ ───────────────► │   CONTRÔLEUR       │ ──────────────► │   MODÈLE     │
│ Fenetre      │                  │ RessourceController│               │ Ressource +  │
│ Principale   │ ◄─────────────── │                    │ ◄───────────── │ sous-classes │
│ (Swing)      │   retour données │                    │   objets métier │              │
└──────────────┘                  └─────────┬──────────┘               └──────────────┘
                                            │
                                            │ délègue la persistance
                                            ▼
                                  ┌────────────────────┐
                                  │   ACCÈS DONNÉES    │
                                  │ RessourceDAO       │
                                  │ DatabaseManager    │
                                  │ (JDBC / SQLite)    │
                                  └────────────────────┘
```

---

## 4. Application des principes POO

### 4.1 Abstraction

La classe `Ressource` est déclarée **abstraite** : elle ne peut pas être instanciée directement. Elle définit le **contrat** que toute ressource du laboratoire doit respecter via deux méthodes abstraites :

- `getType()` : retourne le type métier (`AUTOMATE`, `DRONE`, `DOCUMENTATION`).
- `getDiagnostic()` : produit un résumé technique contextualisé selon le type.

Cette abstraction permet de manipuler toutes les ressources de manière **uniforme** dans le tableau, le contrôleur et la couche DAO, sans connaître le type concret.

### 4.2 Encapsulation

Chaque classe encapsule ses attributs en les déclarant **privés** (`private`) et expose un accès contrôlé via des **accesseurs** (`getXxx`) et **mutateurs** (`setXxx`). Exemple dans `Ressource` :

```java
private int quantite;

public int getQuantite() { return quantite; }
public void setQuantite(int quantite) { this.quantite = quantite; }
```

La validation des données saisies est centralisée dans le **contrôleur** (`RessourceController`), et non dans la vue, respectant ainsi le principe de responsabilité unique.

### 4.3 Héritage

Les trois sous-classes héritent des attributs et comportements communs de `Ressource` :

| Classe fille | Hérite de | Ajoute |
|--------------|-----------|--------|
| `EquipementAutomate` | `Ressource` | marque, nombreEntreesSorties, protocoleReseau |
| `EquipementDrone` | `Ressource` | masse, autonomieVol, typeCapteurEmbarque |
| `DocumentationTechnique` | `Ressource` | auteurConstructeur, nombrePages, lienManuelPdf |

Chaque sous-classe appelle `super(...)` dans ses constructeurs pour initialiser la partie commune, évitant la duplication de code.

### 4.4 Polymorphisme

Le polymorphisme est exploité à trois niveaux :

**1. Polymorphisme d'héritage** — Le tableau affiche `ressource.getDiagnostic()` sans connaître le type réel :

```java
for (Ressource ressource : ressources) {
    modeleTableau.addRow(new Object[]{
        ressource.getId(),
        ressource.getType(),
        ressource.getDesignation(),
        ressource.getEmplacement(),
        ressource.getQuantite(),
        ressource.getDiagnostic()  // comportement polymorphe
    });
}
```

**2. Polymorphisme dans la DAO** — `RessourceDAO.ajouter(Ressource ressource)` accepte n'importe quelle sous-classe et utilise `instanceof` pour sérialiser les attributs spécifiques :

```java
if (ressource instanceof EquipementAutomate automate) { ... }
else if (ressource instanceof EquipementDrone drone) { ... }
else if (ressource instanceof DocumentationTechnique doc) { ... }
```

**3. Polymorphisme de reconstruction** — À la lecture en base, un `switch` sur le champ `type` instancie la bonne sous-classe :

```java
return switch (type) {
    case "DRONE" -> new EquipementDrone(...);
    case "AUTOMATE" -> new EquipementAutomate(...);
    case "DOCUMENTATION" -> new DocumentationTechnique(...);
    default -> throw new SQLException("Type inconnu");
};
```

---

## 5. Architecture MVC détaillée

### 5.1 Modèle (`com.glab.model`)

Contient la représentation objet des données métier. Aucune dépendance vers Swing ou JDBC : le modèle reste **purement métier**.

| Classe | Rôle |
|--------|------|
| `Ressource` | Classe abstraite, socle commun |
| `EquipementAutomate` | Spécialisation automate |
| `EquipementDrone` | Spécialisation drone |
| `DocumentationTechnique` | Spécialisation documentation |

### 5.2 Vue (`com.glab.view`)

`FenetrePrincipale` gère exclusivement l'**affichage** et les **interactions utilisateur** :

- Tableau `JTable` avec tri et filtrage en temps réel (`TableRowSorter` + `RowFilter`).
- Formulaire **adaptatif** : les champs spécifiques sont activés/désactivés selon le type sélectionné.
- Dialogues `JOptionPane` pour les messages de succès, d'erreur et de confirmation.

La vue **ne contient aucune logique métier** : elle délègue toutes les opérations au contrôleur.

### 5.3 Contrôleur (`com.glab.controller`)

`RessourceController` fait le lien entre la vue et la persistance :

- Chargement et filtrage des ressources en mémoire.
- Méthodes d'ajout typées (`ajouterAutomate`, `ajouterDrone`, `ajouterDocumentation`).
- Validation centralisée avec `ValidationException` (classe interne).
- Suppression avec synchronisation mémoire/base.

### 5.4 Couche d'accès aux données (`com.glab.database`)

| Classe | Rôle |
|--------|------|
| `DatabaseManager` | Connexion SQLite, création de la table `ressources` |
| `RessourceDAO` | CRUD JDBC avec `PreparedStatement` et try-with-resources |

**Schéma de la table `ressources` :**

| Colonne | Type | Description |
|---------|------|-------------|
| id | INTEGER PK AUTOINCREMENT | Identifiant unique |
| type | TEXT | AUTOMATE / DRONE / DOCUMENTATION |
| designation | TEXT | Nom de la ressource |
| emplacement | TEXT | Localisation dans le labo |
| quantite | INTEGER | Nombre d'unités |
| attribut_specifique1 | TEXT | Attribut spécifique n°1 |
| attribut_specifique2 | TEXT | Attribut spécifique n°2 |
| attribut_specifique3 | TEXT | Attribut spécifique n°3 |

Le choix d'une table unique avec colonnes génériques pour les attributs spécifiques est un compromis pragmatique : il simplifie le schéma tout en conservant le polymorphisme côté objet.

---

## 6. Patrons et bonnes pratiques

| Patron / Pratique | Implémentation dans G-Lab |
|-------------------|---------------------------|
| **MVC** | Séparation model / view / controller en packages distincts |
| **DAO** | `RessourceDAO` isole l'accès JDBC du reste de l'application |
| **Factory implicite** | `construireRessource()` recrée l'objet selon le type en base |
| **Template Method** | `Ressource` définit la structure, les sous-classes implémentent `getType()` et `getDiagnostic()` |
| **Exception métier** | `ValidationException` pour les erreurs de saisie utilisateur |
| **Try-with-resources** | Fermeture automatique des `Connection`, `PreparedStatement`, `ResultSet` |
| **Constructeur privé** | `DatabaseManager` : classe utilitaire non instanciable |

---

## 7. Flux fonctionnels

### 7.1 Ajout d'une ressource

1. L'utilisateur remplit le formulaire et clique sur **Ajouter**.
2. La vue appelle `controller.validerChampsCommuns(...)` puis les validateurs spécifiques.
3. Le contrôleur instancie la sous-classe appropriée et appelle `dao.ajouter()`.
4. La DAO sérialise l'objet polymorphe en base et récupère l'ID généré.
5. La vue rafraîchit le tableau et affiche un message de succès.

### 7.2 Filtrage en temps réel

1. L'utilisateur saisit un critère dans le champ de recherche.
2. Un `DocumentListener` déclenche `appliquerFiltre()`.
3. `TableRowSorter` applique un `RowFilter` regex sur les colonnes Type, Désignation et Emplacement.

### 7.3 Suppression

1. L'utilisateur sélectionne une ligne et clique sur **Supprimer**.
2. La vue demande confirmation via `JOptionPane.showConfirmDialog`.
3. Le contrôleur appelle `dao.supprimer(id)` et retire l'objet de la liste en mémoire.

---

## 8. Technologies utilisées

| Technologie | Version | Rôle |
|-------------|---------|------|
| Java | 17 | Langage, records, switch expressions, pattern matching |
| Swing | JDK intégré | Interface graphique desktop |
| JDBC | JDK intégré | Accès base de données |
| SQLite | 3.45 | Base de données embarquée locale |
| Maven | 3.6+ | Gestion des dépendances et build |
| SLF4J | 2.0.12 | Journalisation (dépendance SQLite JDBC) |

---

## 9. Structure des packages

```
com.glab
├── GLabApp.java                 → Point d'entrée, initialisation
├── model/
│   ├── Ressource.java           → Classe abstraite
│   ├── EquipementAutomate.java  → Sous-classe automate
│   ├── EquipementDrone.java     → Sous-classe drone
│   └── DocumentationTechnique.java → Sous-classe documentation
├── controller/
│   └── RessourceController.java → Logique métier + validation
├── database/
│   ├── DatabaseManager.java     → Connexion et schéma SQLite
│   └── RessourceDAO.java        → Persistance CRUD
└── view/
    └── FenetrePrincipale.java   → Interface Swing (MVC)
```

---

## 10. Conclusion

Le projet G-Lab démontre une application concrète des principes fondamentaux de la programmation orientée objet :

- **L'abstraction** via la classe `Ressource` unifie des entités hétérogènes.
- **L'héritage** évite la duplication et structure la hiérarchie métier.
- **Le polymorphisme** permet un traitement uniforme dans l'interface, le contrôleur et la persistance.
- **L'encapsulation** protège l'intégrité des données et isole les responsabilités.
- **L'architecture MVC** garantit la maintenabilité et l'évolutivité du code.

Cette conception facilite l'ajout futur de nouveaux types de ressources (capteurs IoT, imprimantes 3D, etc.) en créant simplement une nouvelle sous-classe de `Ressource` et en étendant le `switch` de la DAO et le formulaire adaptatif de la vue.

---

*Fin du rapport*
