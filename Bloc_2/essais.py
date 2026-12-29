#Bloc 2 · La notion · Conditions
#1.Demande un nombre et dis s’il est pair ou impair, avec %. Essaie 0, 7 et -4.
#2.Reprends le premier exemple avec 17, 18 et 19. Prévois la réponse avant de lancer.
a = int(input("Saisir un entier :"))
if a == 0 :
    print("Zero")
elif a % 2 == 0 :
    print("Pair")
else:
    print("Impair")

#3.Écris le test note >= 10 avant le test note >= 14. Que donne 16 ? Pourquoi ?
note = int(input("Saisir une note :"))
if note >= 10:
    print("Assez Bien")
elif note >= 14:
    print("Très Bien")
#4.Écris la condition « la note est entre 0 et 20 », puis la condition contraire.
note2 = int(input("Saisir une note :"))
if note > 0 and note > 20 :
    print("Hello!")
else :
    print("Bye!")
