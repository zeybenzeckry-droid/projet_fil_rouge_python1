def statistiques_classe(Etudiants):
    nombre_etudiants = len(Etudiants)
    moyennes = []
    admis = 0
    ajournes = 0
    excellents = []

    for etu in Etudiants:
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
