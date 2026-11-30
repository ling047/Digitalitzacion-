notes = {'Anna': [8, 9, 7], 'Pau': [5, 6, 6]}

mitjanes = {}
for alumne, llista in notes.items():
    mitjanes[alumne] = round(sum(llista) / len(llista), 2)

for alumne, mitjana in mitjanes.items():
    print(alumne, "→", mitjana)

print("Millor mitjana:", max(mitjanes, key=mitjanes.get))