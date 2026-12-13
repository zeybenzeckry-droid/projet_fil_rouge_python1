print("======================")
print("GESTION DES ETUDIANTS")
print("======================")
print("1. Ajouter un étudiant")
print("2. Afficher les étudiants")
print("3. Rechercher un étudiant")
print("4. Enregistrer les notes")
print("5. Afficher le bulletin d'un étudiant")
print("6. Afficher les statistiques")
print("7. Quitter")
print("====================== \n")
choix = int(input("Votre choix : \n"))

Etudiants = []
while choix != 7 :
    if choix == 1 :
        matricule = input("Saisir le matricule : \n")
        nom = input("Saisir le nom : \n")
        prenom = input("Saisir le prénom : \n")
        age = int(input("Saisir l'âge : \n"))
        filiere = input("Saisir la filière : \n")

        if age >= 16 and matricule not in Etudiants :
            Etudiants.append(matricule)
            print("Enregistrement réussi \n")
            print("======================")
            print("RESUME DE L'ETUDIANT")
            print("======================")
            print("Matricule :", matricule)
            print("Nom :", nom)
            print("Prénom :", prenom)
            print("Age :", age)
            print("Filière :", filiere)
        else :
            print("Enregistrement non pris en compte ! \n Vérifer que l'âge est supérieur à  16 et que le matricule n'est pas existant")


    elif choix == 2 :
        # A compléter
        pass
    
    elif choix == 3 :
        # A compléte
        pass

    elif choix == 4 :
        # A compléter
        pass

    elif choix == 5 :
        # A compléter
        pass

    elif choix == 6 :
        # A compléter
        pass
    else :
        print("\nChoix incorrect ! \nVeuillez réessayer \n")

    print("\n======================")
    print("GESTION DES ETUDIANTS")
    print("======================")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("====================== \n")
    choix = int(input("Votre choix : \n"))

etudiant = {
    "matricule" : "ETU001",
    "nom" : "DIOP",
    "prenom" : "Ali",
    "age" : 20,
    "filiere" : "GELO"
}

