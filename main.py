Etudiants = []
matricule = (input("Saisir le matricule : \n"))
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
