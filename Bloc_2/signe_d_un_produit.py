#Signe d’un produit
premier_nombre = int(input("Saisir le premier nombre : "))
deuxieme_nombre = int(input("Saisir le deuxième nombre : "))

if (premier_nombre == 0 or deuxieme_nombre == 0):
    print("Produit nul.")
elif (premier_nombre < 0 and deuxieme_nombre < 0) or (premier_nombre > 0 and deuxieme_nombre > 0):
    print("Produit positif.")
else:
    print("Produit négatif.")