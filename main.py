note_python = float(input("Saisir la note en Python : \n"))
note_maths = float(input("Saisir la note en Mathématiques : \n"))
note_anglais = float(input("Saisir la note en Anglais : \n"))

if 0 <= note_python <= 20 and 0 <= note_maths <= 20 and 0 <= note_anglais <= 20:
    notes = {
        "Python": note_python,
        "Mathématiques": note_maths,
        "Anglais": note_anglais
    }
    moyenne = (notes["Python"] + notes["Mathématiques"] + notes["Anglais"]) / 3
    print("\nNotes :", notes)
    print("\nMoyenne :", round(moyenne, 2))
else:
    print("Erreur : chaque note doit être comprise entre 0 et 20.")