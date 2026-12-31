#1.Dans le deuxième exemple, pourquoi a vaut None ? Explique-le avec tes mots.
# a vaut None parce que la fonction double_affiche() n'a pas de return.
def double_affiche(x):
    print(x * 2)
    #return x * 2

def double(x):
    return x * 2

a = double_affiche(4)
b = double(4)
print("a =", a)
print("b =", b, "et b + 1 =", b + 1)

#Change un assert pour qu’il soit faux, lance le programme et lis le message en partant de la dernière ligne.
def double(x):
    return x * 2

assert double(0) == 3 #AssertionError
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")
#Transforme ton challenge « Mention d’une note » en fonction mention(note) qui renvoie un texte.
def mention(note):
    if note > 20 or note < 0 :
        return "Note invalide"
    elif note >= 16:
        return "Très bien"
    elif note >= 14:
        return "Bien"
    elif note >= 12:
        return "Assez bien"
    elif note >= 10:
        return "Passable"
    elif note < 10:
        return "Non admis"

note = float(input("Saisir une note :"))
print(mention(note))