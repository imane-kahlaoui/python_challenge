# Bloc 3 : les boucles
#Somme de 1 à N
Nombre = int(input("Saisir le nombre de jours :"))
somme = 0
n = 1
while n <= Nombre :
    somme = somme + n
    n = n + 1
print("Somme : ", somme)