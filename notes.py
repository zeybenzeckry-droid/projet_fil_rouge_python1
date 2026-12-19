moyenne_trois_notes = lambda n1, n2, n3: (n1 + n2 + n3) / 3

def saisir_notes(etudiant, note_python, note_maths, note_anglais):
    etudiant["notes"] = {
        "Python": note_python,
        "Mathématiques": note_maths,
        "Anglais": note_anglais
    }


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
    if moy is None :
        print("Notes incomplètes pour cet étudiant")
    decision = "ADMIS" if moy >= 10 else "AJOURNÉ"

    print("==================================")
    print("BULLETIN DE NOTES")
    print("==================================")
    print("Matricule:", etudiant["matricule"])
    print("Nom:", etudiant["nom"])
    print("Prénom:", etudiant["prenom"])
    print("Matières | Notes")
    print("Python |", notes["Python"])
    print("Mathématiques |", notes["Mathématiques"])
    print("Anglais |", notes["Anglais"])
    print("Moyenne générale |", round(moy, 2))
    print("Décision:", decision)
    print("==================================")
