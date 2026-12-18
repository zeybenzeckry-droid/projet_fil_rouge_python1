def ajouter_etudiant(etudiants, matricule, nom, prenom, age, filiere):
    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere,
        "notes": {},
        "moyenne": None
    }
    etudiants.append(etudiant)
    return etudiant


def afficher_etudiants(etudiants):
    for e in etudiants:
        print("======================")
        print("RESUME DE L'ETUDIANT")
        print("======================")
        print("Matricule :", e["matricule"])
        print("Nom :", e["nom"])
        print("Prénom :", e["prenom"])
        print("Age :", e["age"])
        print("Filière :", e["filiere"])

def rechercher_etudiant(etudiants, recherche_mat):
    for e in etudiants:
        if e["matricule"] == recherche_mat:
            return e
    return None


def saisir_notes(etudiant, note_python, note_maths, note_anglais):
    etudiant["notes"] = {
        "Python": note_python,
        "Mathématiques": note_maths,
        "Anglais": note_anglais
    }

moyenne_trois_notes = lambda n1, n2, n3: (n1 + n2 + n3) / 3

def calculer_moyenne(etudiant):
    notes = etudiant["notes"]
    moyenne = moyenne_trois_notes(
        notes["Python"],
        notes["Mathématiques"],
        notes["Anglais"]
    )
    etudiant["moyenne"] = moyenne
    return moyenne


def generer_bulletin(etudiant):
    notes = etudiant["notes"]
    moy = calculer_moyenne(etudiant)
    decision = "ADMIS" if moy >= 10 else "AJOURNÉ"

    print("==================================")
    print("BULLETIN DE NOTES")
    print("==================================")
    print("Matricule:", etudiant["matricule"])
    print("Nom :", etudiant["nom"])
    print("Prénom:", etudiant["prenom"])
    print("Matières | Notes")
    print("Python |", notes["Python"])
    print("Mathématiques |", notes["Mathématiques"])
    print("Anglais |", notes["Anglais"])
    print("Moyenne générale |", round(moy, 2))
    print("Décision:", decision)
    print("==================================")


def statistiques_classe(etudiants):
    nombre_etudiants = len(etudiants)
    moyennes = []
    admis = 0
    ajournes = 0
    excellents = []

    for etu in etudiants:
        moy = etu.get("moyenne")
        if moy is not None:
            moyennes.append(moy)
            if moy >= 10:
                admis = admis + 1
            else:
                ajournes = ajournes + 1
            if moy >= 15:
                excellents.append((etu["prenom"] + " " + etu["nom"], moy))

    evalués = len(moyennes)

    print("\n==================================")
    print("STATISTIQUES DE LA CLASSE")
    print("==================================")
    print("\nNombre d'étudiants :", nombre_etudiants)
    print("Étudiants évalués :", evalués)
    print("Étudiants admis :", admis)
    print("Étudiants ajournés :", ajournes)

    if evalués > 0:
        moyenne_classe = sum(moyennes) / evalués
        meilleure = max(moyennes)
        plus_faible = min(moyennes)
        print("\nMoyenne de la classe :", round(moyenne_classe, 2))
        print("Meilleure moyenne :", round(meilleure, 2))
        print("Plus faible moyenne :", round(plus_faible, 2))
    else:
        print("\nMoyenne de la classe : Non disponible")
        print("Meilleure moyenne : Non disponible")
        print("Plus faible moyenne : Non disponible")

    print("\nÉtudiants ayant une moyenne >= 15 :")
    for nom_complet, moy in excellents:
        print("-", nom_complet + ":", round(moy, 2))
    print("\n==================================\n")


def afficher_menu():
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


print("Test lambda :", round(moyenne_trois_notes(15, 12, 16), 2))