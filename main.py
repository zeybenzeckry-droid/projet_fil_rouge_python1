Etudiants = []

nb_etudiants = int(input("\nCombien d'étudiants voulez-vous ajouter ? "))

i = 0 

while i < nb_etudiants:
    print("\n--- Étudiant", i + 1, "---")
    matricule = input("Saisir le matricule : \n")
    nom = input("Saisir le nom : \n")
    prenom = input("Saisir le prénom : \n")
    age = int(input("Saisir l'âge : \n"))
    filiere = input("Saisir la filière : \n")

    matricule_existe = False
    for e in Etudiants:
        if e["matricule"] == matricule:
            matricule_existe = True
            break

    if age >= 16 and not matricule_existe:
        etudiant = {
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "age": age,
            "filiere": filiere,
        }
        Etudiants.append(etudiant)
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
        print("Enregistrement non pris en compte ! \nVérifier que l'âge est supérieur ou égal à 16 et que le matricule n'existe pas déjà")
   

print("\nListe complète des étudiants : \n")
for e in Etudiants:
    print("Matricule :", e["matricule"])
    print("Nom :", e["nom"])
    print("Prénom :", e["prenom"])
    print("Âge :", e["age"])
    print("Filière :", e["filiere"])
    print("-------------------")


print("\nNombre total d'étudiants :", len(Etudiants))


recherche_mat = input("\nEntrez le matricule à rechercher : \n")
trouve = None
for e in Etudiants:
    if e["matricule"] == recherche_mat:
        trouve = e
        break
if trouve is not None:
    print("\nÉtudiant trouvé : \n", trouve)
else:
    print("\nAucun étudiant trouvé avec ce matricule. \n")


indice = int(input("\nEntrez l'indice de l'étudiant (0, 1, 2...) : "))
if 0 <= indice < len(Etudiants):
    e = Etudiants[indice]
    print("\nÉtudiant à l'indice", indice, ": \n")
    print("Matricule :", e["matricule"])
    print("Nom :", e["nom"])
    print("Prénom :", e["prenom"])
    print("Âge :", e["age"])
    print("Filière :", e["filiere"])
else:
    print("Indice invalide.")


print("\n--- Vérification d'appartenance ---")
matricule = input("Saisir le matricule : ")
nom = input("Saisir le nom : ")
prenom = input("Saisir le prénom : ")
age = int(input("Saisir l'âge : "))
filiere = input("Saisir la filière : ")

etudiant_verif = {
    "matricule": matricule,
    "nom": nom,
    "prenom": prenom,
    "age": age,
    "filiere": filiere,
}

if etudiant_verif in Etudiants:
    print("\nCet étudiant est bien dans la liste Etudiants.")
else:
    print("\nCet étudiant n'est pas dans la liste Etudiants.")


critere = input("\nTrier par 'nom' ou 'age' : ")
if critere == "nom":
    n = len(Etudiants)
    i = 0

    while i < n:
        j = i + 1
        while j < n:
            if Etudiants[i]["nom"] > Etudiants[j]["nom"]:
                x = Etudiants[i]
                Etudiants[i] = Etudiants[j]
                Etudiants[j] = x
            j = j + 1
        i = i + 1

    print("\nListe des étudiants triée par nom : \n")
    for e in Etudiants:
        print("Matricule :", e["matricule"])
        print("Nom :", e["nom"])
        print("Prénom :", e["prenom"])
        print("Âge :", e["age"])
        print("Filière :", e["filiere"])
        print("\n-------------------\n")

elif critere == "age":
    n = len(Etudiants)
    i = 0

    while i < n:
        j = i + 1
        while j < n:
            if Etudiants[i]["age"] > Etudiants[j]["age"]:
                x = Etudiants[i]
                Etudiants[i] = Etudiants[j]
                Etudiants[j] = x
            j = j + 1
        i = i + 1

    print("\nListe des étudiants triée par âge : \n")
    for e in Etudiants:
        print("Matricule :", e["matricule"])
        print("Nom :", e["nom"])
        print("Prénom :", e["prenom"])
        print("Âge :", e["age"])
        print("Filière :", e["filiere"])
        print("\n-------------------\n")
else:
    print("\nCritère de tri non reconnu.\n")
