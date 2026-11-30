# (a)
preus1 = {'pa': 1.2, 'llet': 0.9}
preus2 = {'formatge': 2.5, 'pa': 1.1}

preus1.update(preus2)
print(preus1)

# (b)
stock1 = {'pa': 10, 'llet': 5}
stock2 = {'formatge': 3, 'pa': 4}

for producte, quantitat in stock2.items():
    stock1[producte] = stock1.get(producte, 0) + quantitat
print(stock1)