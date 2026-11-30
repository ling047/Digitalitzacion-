inventari = {
    'poma': {'preu': 0.5, 'estoc': 40},
    'pera': {'preu': 0.75, 'estoc': 25},
    'kiwi': {'preu': 1.0, 'estoc': 0},
}

# vendre
for producte, quantitat in [('poma', 10), ('kiwi', 1), ('pinya', 1)]:
    if producte in inventari and inventari[producte]['estoc'] >= quantitat:
        inventari[producte]['estoc'] -= quantitat
        print(True)
    else:
        print(False)

# valor_total
total = 0
for p in inventari.values():
    total += p['preu'] * p['estoc']
print(total)

# sense_estoc
sense_estoc = []
for nom, p in inventari.items():
    if p['estoc'] == 0:
        sense_estoc.append(nom)
print(sense_estoc)