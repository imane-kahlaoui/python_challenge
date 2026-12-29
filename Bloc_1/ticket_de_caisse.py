#Ticket de caisse
article = input("Saisir l'article : ")
prix = float(input("Saisir le prix : "))
quantite = int(input("Saisir la quantité : "))
remise = int(input("Saisir la  la remise en % : "))

print(f"{quantite: } x {article:}")
print(f"Total : {quantite * prix: .2f} DH")
print(f"Remise : {(quantite * prix) * (remise / 100) : .2f} DH")
print(f"À payer : {(quantite * prix) - ((quantite * prix) * (remise / 100)): .2f} DH")
