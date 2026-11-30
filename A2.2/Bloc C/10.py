alumnes = {
    'Marta': {'edat': 18, 'nota_final': 8.5},
    'Joan': {'edat': 19, 'nota_final': 6.7},
}

for moment in ["Inicial", "Amb Laia"]:
    if moment == "Amb Laia":
        alumnes['Laia'] = {'edat': 18, 'nota_final': 9.1}
    millor = ""
    maxim = 0
    suma = 0
    for nom, dades in alumnes.items():
        suma += dades['nota_final']
        if dades['nota_final'] > maxim:
            maxim = dades['nota_final']
            millor = nom
    print(moment, "→ Millor nota:", millor, "| Mitjana:", round(suma / len(alumnes), 2))