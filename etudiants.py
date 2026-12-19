def ajouter_etudiant(Etudiants, matricule, nom, prenom, age, filiere):
    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere,
        "notes": {},
        "moyenne": None
    }
    Etudiants.append(etudiant)
    return etudiant


def afficher_etudiants(Etudiants):
    for e in Etudiants:
        print("======================")
        print("RESUME DE L'ETUDIANT")
        print("======================")
        print("Matricule :", e["matricule"])
        print("Nom :", e["nom"])
        print("Prénom :", e["prenom"])
        print("Age :", e["age"])
        print("Filière :", e["filiere"])

def rechercher_etudiant(Etudiants, recherche_mat):
    for e in Etudiants:
        if e["matricule"] == recherche_mat:
            return e
    return None