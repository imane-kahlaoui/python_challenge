#Course en taxi
prix = float(input("Saisir le prix au compteur : "))
heure = int(input("Saisir l'heure (0 à 23) : "))
if (heure < 0 or heure > 23) or prix < 0:
    print("erreur")
elif (heure >= 20 or heure < 6):
    print(f"À payer : {prix * 1.5: .2f} DH")
else:
    print(f"À payer : {prix: .2f} DH")