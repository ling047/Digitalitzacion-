notes = {'Anna': [8, 9, 7], 'Pau': [5, 6, 6]}

#calcula la mitjana de cada alumne arrodonida a 2 decimals i mostra-les. Després mostra l’alumne amb la mitjana més alta.

mitjanes = {}
for alumne, llista in notes.items():
    mitjanes[alumne] = round(sum(llista) / len(llista), 2)

print(mitjanes)

alumne_max = max(mitjanes, key=mitjanes.get)
print(f"L'alumne amb la mitjana més alta és {alumne_max}")