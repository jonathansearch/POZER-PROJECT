import random

def trouve(boites, p, limite=50):
    k = p
    for _ in range(limite):
        if boites[k] == p:
            return True
        k = boites[k]
    return False

def partie(boucle, n=100, limite=50):
    boites = list(range(n))
    random.shuffle(boites)
    if boucle:
        return all(trouve(boites, p, limite) for p in range(n))
    return all(p in random.sample(boites, limite) for p in range(n))

N = 50000
print(f"au hasard : {sum(partie(False) for _ in range(N)) / N * 100:.2f} %")
print(f"la boucle : {sum(partie(True) for _ in range(N)) / N * 100:.2f} %")
