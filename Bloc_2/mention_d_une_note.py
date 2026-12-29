#Mention d’une note
note = float(input("Saisir une note :"))
if note > 20 or note < 0 :
    print("Note invalide")
elif note >= 16:
    print("Très bien")
elif note >= 14:
    print("Bien")
elif note >= 12:
    print("Assez bien")
elif note >= 10:
    print("Passable")
elif note < 10:
    print("Non admis")