#Le nombre mystère
nbr_secret = 37
essais = 1
Nombre = int(input("Saisir un nombre : "))
while Nombre != nbr_secret:
    if Nombre > nbr_secret:
        print("Trop grand")
    else:
        print("Trop petit")
    
    essais += 1
    Nombre = int(input("Saisir un nombre : "))

print(f"Bravo, trouvé en {essais} essais")