#Le taxi en fonction

def prix_course(compteur, heure):
    if (heure < 0 or heure > 23) or compteur  < 0:
        return "erreur"
    elif (heure >= 20 or heure < 6):
        return compteur* 1.5
    else:
        return compteur


assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15.00
assert prix_course(10, 5) == 15.00
assert prix_course(-1, 8) == "erreur"
print("Tout va bien")
