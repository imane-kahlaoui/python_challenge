#Bonus : Valeurs par défaut
def calcul_total(prix, remise=0, frais=5):
    return prix -(prix * remise/100) + frais

prix = float(input("Saisir le prix de la commande :"))
print(calcul_total(prix))
print(calcul_total(prix, 10))
print(calcul_total(prix, frais = 0))