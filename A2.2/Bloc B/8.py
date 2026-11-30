preus = {'motxilla': 45, 'llapis': 1, 'calculadora': 25}

# Amb un bucle
cars = {}
for producte, preu in preus.items():
    if preu > 20:
        cars[producte] = preu
print(cars)

# Amb una comprensió
cars2 = {k: v for k, v in preus.items() if v > 20}
print(cars2)