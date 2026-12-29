#Bonus : Rendre la monnaie
monnaie = int(input("Saisir le montant à rendre : "))

print(f"Billets de 50 : {monnaie//50}")
print(f"Billets de 20 : {(monnaie%50)//20}")
print(f"Pièces de 10 :{(monnaie%50%20)//10}")
print(f"Pièces de 5 :{(monnaie%50%20%10)//5}")
print(f"Pièces de 2 :{(monnaie%50%20%10%5)//2}")
print(f"Pièces de 1 :{(monnaie%50%20%10%5%2)//1}")