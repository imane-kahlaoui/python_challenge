#Bonus : Suite de Syracuse
nbr_depart = int(input("Saisir le nombre de départ :"))
etapes = 0
max = nbr_depart
while nbr_depart > 1:
    if nbr_depart % 2 == 0:
        nbr_depart = nbr_depart//2
    else:
        nbr_depart = nbr_depart * 3 + 1
    etapes += 1
    if nbr_depart > max:
        max = nbr_depart
    
print(f"{etapes} étapes, maximum {max}")