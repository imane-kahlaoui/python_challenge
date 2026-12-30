#1.Pour l’exemple du total, écris sur papier la valeur de n et de total à chaque tour, avant de lancer le code.
total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total)
#2.Dans l’exemple du while, enlève n = n + 1. Que va-t-il se passer ? Essaie, puis arrête le programme avec Ctrl+C.
n = 1
while n <= 3:
    n = n + 1 # si on enlève n = n + 1 on va entrer dans une boucle infini parce qu'il n'y a pas une condition d'arrêt.
print("n à la sortie :", n)
#3.De 1 à 10 : saute 4 avec continue et arrête-toi à 8 avec break. Écris ce qui va s’afficher avant de lancer.
for n in range(1, 10):
    if n == 4:
        continue
    if n == 8:
        break
    print(n)

#4.Avec while True, demande un mot encore et encore, jusqu’à ce que l’on tape « stop ». Sors avec break.
while True :
    nom = input("Taper un nom :")
    if nom == "stop":
        break