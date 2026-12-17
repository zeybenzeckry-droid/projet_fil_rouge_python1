etudiant = {
    "matricule": "ETU001",
    "nom": "DIOP",
    "prenom": "Ali"}

notes = {
    "Python": 15,
    "Mathématiques": 12,
    "Anglais": 16
}

matricule = input("Entrez le matricule de l'étudiant : \n")

if matricule == etudiant["matricule"]:
    moyenne = (notes["Python"] + notes["Mathématiques"] + notes["Anglais"]) / 3
    if moyenne >= 10:
        decision = "ADMIS"
    else:
        decision = "AJOURNÉ"

    print("\n==================================")
    print("BULLETIN DE NOTES")
    print("==================================")
    print("Matricule:", etudiant["matricule"])
    print("Nom :", etudiant["nom"])
    print("Prénom:", etudiant["prenom"])
    print("Matières | Notes")
    print("Python |", notes["Python"])
    print("Mathématiques |", notes["Mathématiques"])
    print("Anglais |", notes["Anglais"])
    print("Moyenne générale |", round(moyenne, 2))
    print("Décision:", decision)
    print("==================================\n")
else:
    print("\nAucun étudiant trouvé avec ce matricule.\n")