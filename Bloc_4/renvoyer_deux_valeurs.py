#Renvoyer deux valeurs
def calculation(a, b):
    somme = a + b
    difference = a - b
    return somme, difference

a = int(input("Saisir a :"))
b = int(input("Saisir b :"))
print(calculation(a, b))