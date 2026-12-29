#Bloc 1
# 1.Quel est le type de 12, de "12" et de 12.5 ? Réponds d’abord, puis vérifie avec type().
#Le type de 12 est int, le type de "12" est string, le type de 12.5 est float.
print (type(12))
print (type("12"))
print (type(12.5))

#2.Demande un nombre et affiche son double. Fais-le d’abord sans int(). Que se passe-t-il ?
number = int(input("Entrez un nombre :"))
print("Le double du nombre est :", number * 2)#

#3.a vaut 1 et b vaut 2. Échange leurs valeurs. Explique d’abord à voix haute, puis écris le code.
a = 1
b = 2
c = a
a = b
b = c
print(a, b)

