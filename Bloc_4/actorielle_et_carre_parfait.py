#Factorielle et carré parfait
def factorielle(n):
    fact = 1 
    for i in range(1, n+1):
        fact = fact * i
    return fact

def est_carre_parfait(nombre):
    i = 0
    whi