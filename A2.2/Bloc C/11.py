
inventari = {
    'poma': {'preu': 0.5, 'estoc': 40},
    'pera': {'preu': 0.75, 'estoc': 25},
    'kiwi': {'preu': 1.0, 'estoc': 0},
}

def vendre(inventari, producte, quantitat):
    if producte in inventari and inventari[producte]['estoc'] >= quantitat:
        inventari[producte]['estoc'] -= quantitat
        return True
    else:
        return False

def valor_total(inventari):
    total = 0
    for p in inventari.values():
        total += p['preu'] * p['estoc']
    return total

def sense_estoc(inventari):
    productes = []
    for nom, p in inventari.items():
        if p['estoc'] == 0:
            productes.append(nom)
    return productes

print(vendre(inventari, 'poma', 10))
print(vendre(inventari, 'kiwi', 1))
print(vendre(inventari, 'pinya', 1))
print(valor_total(inventari))
print(sense_estoc(inventari))
