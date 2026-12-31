#Bonus : Nombres premiers
def est_premier(n):
    i = 2
    while i < n:
        if n % i == 0:
            return False
        i += 1
    return True


def compter_premiers(limite):
    compteur = 0
    for i in range(2, limite+1):
        if est