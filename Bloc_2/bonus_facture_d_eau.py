#Bonus : Facture d’eau
volume =float(input("Saisir le volume en m³ : "))
if volume < 0 :
    print("Entrer un nombre positif!")
elif volume <= 6 :
    print(f"À payer :{volume * 2:.2f} DH")
elif volume <= 20 :
    print(f"À payer :{12 + (volume - 6) * 5:.2f} DH")
else :
    print(f"À payer :{12 + 70 + (volume - 20) * 8:.2f} DH")