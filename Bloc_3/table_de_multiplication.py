#Table de multiplication
Nombre = int(input("Saisir un nombre :"))

print("Table de :", Nombre)

for x in range(1, 11):
    print(Nombre, "x", x, "=", Nombre * x)
