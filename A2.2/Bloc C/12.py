paraules = ['sol', 'lluna', 'mar', 'cel', 'estel']
grups = {}
for p in paraules:
    grups.setdefault(len(p), []).append(p)
print(grups)

d = {'a': 1, 'b': 2, 'c': 1}
invertit = {}
for clau, valor in d.items():
    invertit.setdefault(valor, []).append(clau)
print(invertit)