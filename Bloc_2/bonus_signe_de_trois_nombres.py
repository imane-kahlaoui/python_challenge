#Bonus : Signe de trois nombres
a = int(input("Saisir le nombre a : "))
b = int(input("Saisir le nombre b : "))
c = int(input("Saisir le nombre c : "))

if (a == 0 or b == 0 or c == 0):
    print("Nul")
elif (a < 0 and b < 0 and c > 0) or (a > 0 and b > 0 and c > 0):
    print("Positif")
else :
    print("Négatif")