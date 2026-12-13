filieres = ("GELO", "SRT", "DevWeb")

print("\nLes filières disponibles sont : \n", *filieres)
print("\nLe nombre de filières est de : ", len(filieres) )

matricule = (input("\nSaisir le matricule : \n"))
nom = input("Saisir le nom : \n")
prenom = input("Saisir le prénom : \n")
age = int(input("Saisir l'âge : \n"))
filiere = input("Saisir la filière : \n")

if filiere in filieres :
    print("\nFilière correcte")
else :
    print("\nFilière non disponible ! \nVeuillez saisir une filière existante ")