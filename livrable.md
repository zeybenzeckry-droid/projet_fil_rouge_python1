## Partie 1 – Types de base, variables, opérateurs, Entrées et sorties, structures conditionnelles

### Ce qui a été fait

* Création du dossier racine `gestion_etudiants` et du point d'entrée `main.py`.
- Saisie des informations d'un étudiant (`matricule`, `nom`, `prénom`, `âge`, `filière`) avec conversions de types appropriées.
- Contrôles de validité (âge $\ge$ 16 ans et unicité du matricule), message de confirmation ou d'erreur, puis affichage d'un résumé formaté.

### Captures d'écran d'exécution

* **Saisie valide et résumé affiché** : 
![alt text](<Partie 1 - 1.png>)

- Saisie invalide et message de contrôle :
![alt text](<Partie 1 - 2.png>)

### Tests effectués

* Enregistrement d'un étudiant conforme.
- Rejet d'un âge inférieur à 16 ans et d'un matricule déjà existant.

### Messages de commit associés

* `Partie 1 : Types de base, variables, opérateurs, Entrées et sorties, structures conditionnelles`


## Partie 2 – [Structures de contrôle]

### Ce qui a été fait

- Mise en place du menu interactif 
- Maintien de l'application active dans une boucle jusqu'au choix `7` (Quitter).

### Captures d'écran d'exécution

- **Exécution normale** :
![alt text](<Partie 2 - 1.png>)
![alt text](<Partie 2 - 2.png>)
![alt text](<Partie 2 - 3.png>)
![alt text](<Partie 2 - 4.png>)

- **Cas particulier ou erreur** : 
![alt text](<Partie 2 - 5.png>)

### Tests effectués

- Vérification du comportement avec des données conformes.
- Test d'un cas limite ou d'une valeur inattendue pour s'assurer de la bonne réaction du programme.

### Message de commit associé

- `Partie 2 : Structures de contrôle `

## Partie 3 – [Dictionnaires]

### Ce qui a été fait

- Structuration des informations de chaque étudiant dans un dictionnaire (`matricule`, `nom`, `prenom`, `age`, `filiere`).

### Message de commit associé

- `Partie 3 : Dictionnaires`

## Partie 4 – [Tuples]

### Ce qui a été fait

- Création du tuple des filières existantes (`"GELO"`, `"SRT"`, `"DevWeb"`).
- Affichage des filières et de leur nombre.
- Contrôle d'appartenance de la filière saisie à ce tuple.

### Captures d'écran d'exécution

- **Validation des résultats** :
![alt text](<Partie 4 - 1.png>)
![alt text](<Partie 4 - 2.png>)

### Tests effectués

- Test avec une filière existante et avec une filière absente du tuple.

### Message de commit associé

- `Partie 4 : Tuples`

## Partie 5 – Listes 

### Ce qui a été fait

- Stockage des étudiants dans une liste alimentée à chaque ajout.
- Implémentation de l'ajout multiple, de l'affichage complet, du nombre total d'étudiants, de la recherche par matricule, de l'accès par indice, du test d'appartenance et du tri selon un critère choisi.

### Captures d'écran d'exécution

- **Saisie et validation** (ajout valide + cas refusé) :
![alt text](<Partie 5 - 1.png>)   
![alt text](<Partie 5 - 2.png>) 

- **Affichage, recherche et indice** :
![alt text](<Partie 5 - 3.png>)

- **Vérification d'appartenance (`in`)** :
![alt text](<Partie 5 - 4.png>)

- **Tri par nom ou par âge** :
![alt text](<Partie 5 - 5.png>)

### Tests effectués

- Ajout d'étudiants valides et test d'un âge inférieur à 16 ans ou d'un matricule déjà existant.    
- Recherche d'un matricule présent et d'un matricule absent.
- Consultation d'un indice valide et d'un indice hors limites.
- Vérification d'un étudiant présent et d'un étudiant absent dans `Etudiants`.
- Tri par `"nom"`, tri par `"age"`, et saisie d'un critère non reconnu.
    

### Message de commit associé

- `Partie 5 - Listes`

## Partie 6 – [Enregistrer les notes et calculer les moyennes]

### Ce qui a été fait

- Saisie des trois notes par étudiant (`Python`, `Mathématiques`, `Anglais`) avec vérification que chaque note est comprise entre 0 et 20.
- Stockage des notes dans un dictionnaire dédié et calcul de la moyenne de l'étudiant.

### Captures d'écran d'exécution

- **Exécution normale** :
![alt text](<Partie 6 - 1.png>)

- **Cas particulier ou contrôle d'erreur** :
![alt text](<Partie 6 - 2.png>)

### Tests effectués

- Saisie de notes valides (0 à 20) et rejet d'une note négative ou supérieure à 20.

### Message de commit associé

- `Partie 6 : Enregistrer les notes et calculer les moyennes`

## Partie 7 – [Générer le bulletin de notes]

### Ce qui a été fait

- Recherche de l'étudiant par matricule pour afficher son bulletin formaté (`Matricule`, `Nom`, `Prénom`, tableau `Matières | Notes`, `Moyenne générale` et décision `ADMIS` / ajourné).

### Captures d'écran d'exécution

- **Résultat principal** :
![alt text](<Partie 7 - 1.png>)

- **Cas particulier ou contrôle d'erreur** :
![alt text](<Partie 7 - 2.png>)

### Tests effectués

- Génération du bulletin pour un matricule existant et gestion du cas matricule introuvable.

### Message de commit associé

- `Partie 7 : Générer le bulletin de notes`

## Partie 8 – [Produire les statistiques de la classe]

### Ce qui a été fait

- Calcul et affichage des indicateurs de classe : nombre d'étudiants, étudiants évalués, admis, ajournés, moyenne de la classe, meilleure et plus faible moyenne, ainsi que la liste des étudiants ayant une moyenne $\ge$ 15.

### Captures d'écran d'exécution

- **Exécution normale** :
![alt text](<Partie 8.png>)

### Tests effectués

Exécution sur un jeu de données d'exemple incluant des étudiants évalués, admis, ajournés et >=15.

### Message de commit associé

- `Partie 8 : Produire les statistiques de la classe`

## Partie 9 – [Fonctions]

### Ce qui a été fait

- Refactorisation en fonctions : `ajouter_etudiant()`, `afficher_etudiants()`, `rechercher_etudiant()`, `saisir_notes()`, `calculer_moyenne()`, `generer_bulletin()`, `statistiques_classe()` et `afficher_menu()`.
    
- Création et test d'une fonction `lambda` pour calculer la moyenne de trois notes.
 

### Captures d'écran d'exécution

- **Exécution normale** :
![alt text](<Partie 9.png>)

### Tests effectués

- Vérification du comportement de chaque fonction et validation du résultat de la `lambda`.

### Message de commit associé

- `Partie 9 : Fonctions`

## Partie 10 – [Modules]
### Ce qui a été fait

- Répartition du code dans cinq modules distincts pour faciliter la maintenance : `main.py`, `menu.py`, `etudiants.py`, `notes.py` et `statistiques.py`.
- Centralisation de la boucle principale dans `main.py`.
- Isolation de l'affichage du menu et de la saisie du choix dans `menu.py`.
- Séparation des opérations entre `etudiants.py` (ajout, rechercher aaffichage, `notes.py` (ajout, consultation et moyenne) et `statistiques.py` .

### Captures d'écran d'exécution

- **Exécution du menu et d'un parcours complet** :
![alt text](<Partie 10 - 1.png>) 
![alt text](<Partie 10 - 2.png>) 
![alt text](<Partie 10 - 3.png>) 
![alt text](<Partie 10 - 4.png>) 
![alt text](<Partie 10 - 5.png>) 
![alt text](<Partie 10 - 6.png>) 
![alt text](<Partie 10 - 7.png>)
![alt text](<Partie 10 - 8.png>) 

### Tests effectués

- Vérification des imports entre modules sans erreur circulaire.
- Test de chaque option du menu principal (ajout, affichage, modification, suppression, notes, statistiques et sortie).

### Message de commit associé

- `Partie 10 : Modules`