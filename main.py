from menu import afficher_menu
from etudiants import ajouter_etudiant, afficher_etudiants, rechercher_etudiant
from notes import saisir_notes, calculer_moyenne, generer_bulletin
from statistiques import statistiques_classe

filieres = ("GELO", "SRT", "DevWeb")

Etudiants = []
while True :
    afficher_menu()
    choix = int(input("Votre choix : \n"))

    if choix == 1 :

        nb_etudiants = int(input("\nCombien d'étudiants voulez-vous ajouter ? \n"))
       
        i = 0 

        while i < nb_etudiants:
            print("\n--- Étudiant", i + 1, "---")
            matricule = input("Saisir le matricule : \n")
            nom = input("Saisir le nom : \n")
            prenom = input("Saisir le prénom : \n")
            age = int(input("Saisir l'âge : \n"))
            print("Filières disponibles :", filieres)
            print("Nombre de filières :", len(filieres))
            filiere = input("Saisir la filière : \n")
            if filiere in filieres:
                print("Filière valide.")
            else:
                print("Filière invalide.")
                
            matricule_existe = False
            for e in Etudiants:
                if e["matricule"] == matricule:
                    matricule_existe = True
                    break
            
            if age >= 16 and not matricule_existe and filiere in filieres:
                etudiant = ajouter_etudiant(Etudiants, matricule, nom, prenom, age, filiere)
 
                i = i + 1

                print("Enregistrement réussi \n")
                print("======================")
                print("RESUME DE L'ETUDIANT")
                print("======================")
                print("Matricule :", etudiant["matricule"])
                print("Nom :", etudiant["nom"])
                print("Prénom :", etudiant["prenom"])
                print("Age :", etudiant["age"])
                print("Filière :", etudiant["filiere"])
            else:
                print("Enregistrement non pris en compte ! \nVérifier que l'âge est supérieur ou égal à 16, que le matricule n'existe pas déjà et que la filière choisie existe")

    elif choix == 2 :
        print("\nListe complète des étudiants : \n")
        afficher_etudiants(Etudiants)

        print("\nNombre total d'étudiants :", len(Etudiants))
    
    elif choix == 3 :
        recherche_mat = input("\nEntrez le matricule à rechercher : \n")
        trouve = rechercher_etudiant(Etudiants, recherche_mat)

        rechercher_etudiant(Etudiants, recherche_mat)

        if trouve is not None:
            print("\nÉtudiant trouvé : \n", trouve)
        else:
            print("\nAucun étudiant trouvé avec ce matricule. \n")

    elif choix == 4 :
        matricule = input("\nSaisir le matricule de l'étudiant : \n")
        etudiant = rechercher_etudiant(Etudiants, matricule)

        if etudiant is None:
            print("Aucun étudiant trouvé avec ce matricule.")
        else :    
            note_python = float(input("\nSaisir la note en Python : \n"))
            note_maths = float(input("\nSaisir la note en Mathématiques : \n"))
            note_anglais = float(input("\nSaisir la note en Anglais : \n"))

            if 0 <= note_python <= 20 and 0 <= note_maths <= 20 and 0 <= note_anglais <= 20:
                saisir_notes(etudiant, note_python, note_maths, note_anglais)
                
                moyenne = calculer_moyenne(etudiant)                
                
                print("\nNotes :", etudiant["notes"])
                print("\nMoyenne :", round(moyenne, 2))
            else:
                print("Erreur : chaque note doit être comprise entre 0 et 20.")

    elif choix == 5 :
        matricule = input("\nEntrez le matricule de l'étudiant : \n")
        etudiant = rechercher_etudiant(Etudiants, matricule)

        if etudiant is None :
            print("\nAucun étudiant trouvé avec ce matricule.\n")
        else :    
            generer_bulletin(etudiant)

    elif choix == 6 :
        statistiques_classe(Etudiants)

    elif choix == 7 :
        print("Fermeture du programme")
        break

    else :
        print("\n Choix incorrect ! \nVeuillez réessayer \n")
