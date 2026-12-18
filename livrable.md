## Partie 1 – Types de base, variables, opérateurs, Entrées et sorties, structures conditionnelles

### Ce qui a été fait

* Mise en place de la saisie des informations d'un étudiant (`matricule`, `nom`, `prenom`, `age`, `filiere`).
* Vérification des règles de validation des données (notamment l'âge minimal requis et le format/unicité du matricule).
* Affichage d'un résumé clair des informations enregistrées ou d'un message d'erreur explicite lorsque la saisie est invalide.

### Captures d'écran d'exécution

* **Saisie valide et résumé affiché** : 
![alt text](<Partie 1 - 1.png>)

- Saisie invalide et message de contrôle :
![alt text](<Partie 1 - 2.png>)

### Tests effectués

* Saisie complète d'un étudiant avec des valeurs conformes aux règles.
* Test d'un âge inférieur au seuil autorisé ou d'une saisie non conforme pour vérifier le blocage et le message d'erreur.

### Messages de commit associés

* `Partie 1 : Types de base, variables, opérateurs, Entrées et sorties, structures conditionnelles`


## Partie 2 – [Structures de contrôle]

### Ce qui a été fait

- Mise en place de la logique principale prévue pour la Partie 2.
- Ajout des contrôles nécessaires pour gérer les entrées utilisateur ou les conditions attendues.
- Affichage des résultats correspondants à l'exécution.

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

- Implémentation du traitement des données demandé dans la Partie 3.
- Prise en compte des cas limites afin d'éviter les erreurs d'exécution.
- Vérification de la cohérence des résultats affichés.

### Message de commit associé

- `Partie 3 : Dictionnaires`

## Partie 4 – [Tuples]

### Ce qui a été fait

- Structuration des opérations et enchaînement des étapes de la Partie 4.
- Contrôle et validation des résultats produits par le programme.
- Amélioration de la clarté de l'affichage lors de l'exécution.

### Captures d'écran d'exécution

- **Validation des résultats** :
![alt text](<Partie 4 - 1.png>)
![alt text](<Partie 4 - 2.png>)

### Tests effectués

- Test complet des étapes de cette partie avec des entrées valides.
- Contrôle des sorties obtenues face aux résultats attendus.

### Message de commit associé

- `Partie 4 : Tuples`

## Partie 5 – Listes 

### Ce qui a été fait

- Stockage des étudiants sous forme de dictionnaires (`matricule`, `nom`, `prenom`, `age`, `filiere`) dans la liste `Etudiants`.
- Saisie contrôlée avec vérification de l'âge ($\ge$ 16 ans) et de l'unicité du matricule, avec affichage d'un résumé après chaque ajout valide.
- Affichage de la liste complète et du nombre total d'étudiants (`len(Etudiants)`).
- Recherche d'un étudiant par matricule et accès direct à un élément par son indice (avec contrôle des bornes).
- Vérification d'appartenance (`in`) à partir d'une nouvelle saisie.
- Tri personnalisé par `nom` ou par `age` à l'aide de boucles `while` imbriquées et d'une variable d'échange `x`.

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

- Mise en place des fonctionnalités prévues pour la Partie 6.
- Gestion des conditions, contrôles de validité ou traitements associés.
- Affichage clair des résultats à l'écran lors de l'exécution.
    

### Captures d'écran d'exécution

- **Exécution normale** :
![alt text](<Partie 6 - 1.png>)

- **Cas particulier ou contrôle d'erreur** :
![alt text](<Partie 6 - 2.png>)

### Tests effectués

- Vérification du fonctionnement avec des données conformes aux attentes.
- Test d'un cas limite ou d'une entrée invalide pour vérifier le comportement du programme.

### Message de commit associé

- `Partie 6 : Enregistrer les notes et calculer les moyennes`

## Partie 7 – [Générer le bulletin de notes]

### Ce qui a été fait

- Finalisation des opérations ou du parcours demandé dans la Partie 7.
- Contrôle de la cohérence des résultats et des messages affichés à l'utilisateur.
- Vérification de l'enchaînement complet sans erreur.

### Captures d'écran d'exécution

- **Résultat principal** :
![alt text](<Partie 7 - 1.png>)

- **Cas particulier ou contrôle d'erreur** :
![alt text](<Partie 7 - 2.png>)

### Tests effectués

- Exécution avec des cas standards pour valider le résultat attendu.
- Test sur des cas limites ou des valeurs inattendues.

### Message de commit associé

- `Partie 7 : Générer le bulletin de notes`

## Partie 8 – [Produire les statistiques de la classe]

### Ce qui a été fait

- Mise en place des opérations demandées pour la Partie 8.
- Vérification des conditions d'exécution et des entrées attendues.
- Affichage des résultats correspondants à l'écran.

### Captures d'écran d'exécution

- **Exécution normale** :
![alt text](<Partie 8.png>)

### Tests effectués

- Exécution avec des valeurs conformes à l'énoncé.

### Message de commit associé

- `Partie 8 : Produire les statistiques de la classe`

## Partie 9 – [Fonctions]

### Ce qui a été fait

- Finalisation des traitements et vérifications prévus pour la Partie 9.
- Validation de l'exécution complète sans erreur.
    

### Captures d'écran d'exécution

- **Exécution normale** :
![alt text](<Partie 9.png>)

### Tests effectués

- Test sur les cas standards attendus par la consigne.
- Contrôle sur un cas limite ou une valeur inattendue.

### Message de commit associé

- `Partie 9 : Fonctions`