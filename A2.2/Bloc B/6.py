#Demana una frase i crea un diccionari paraula → nombre d’aparicions. Ignora majúscules i signes de puntuació.
frase = input("Introdueix una frase: ")
d = {}
for paraula in frase.split():
    paraula = paraula.lower().strip(".,;:!?")
    if paraula in d:
        d[paraula] += 1
    else:
        d[paraula] = 1
print(d)
print("Paraula amb més aparicions:", max(d, key=d.get))