#Bonus : Durée
duree = int(input("Donner une durée en secondes : "))
heure = duree // 3600
minutes = (duree % 3600)//60
secondes = duree % 60

print(f"{heure} h {minutes:02d} min {secondes:02d} s")