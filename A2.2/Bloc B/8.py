preus = {'motxilla': 45, 'llapis': 1, 'calculadora': 25}

#crea un diccionari nou només amb els productes que costen més de 20 €. Fes-ho amb un bucle i després amb una comprensió.
d={}
for producte, preu in preus.items():
    if preu > 20:
        d[producte] = preu
print(d)