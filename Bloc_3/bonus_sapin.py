#bonus_sapin.py

n = int(input("Saisir l'hauteur :"))

for i in range(1, n+1):
    print(" " * (n-i) + "*" * (2*i-1))
