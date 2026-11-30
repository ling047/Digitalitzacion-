preus1 = {'pa': 1.2, 'llet': 0.9}
preus2 = {'formatge': 2.5, 'pa': 1.1}

#(a) Fusiona’ls en un de sol; si una clau es repeteix, guanya el valor del segon.
preus1.update(preus2)
print(preus1)


#(b) Repte: amb stock1 = {'pa': 10, 'llet': 5} i stock2 = {'formatge': 3, 'pa': 4}, fusiona’ls sumant les quantitats de les claus repetides.
stock1 = {'pa': 10, 'llet': 5}
stock2 = {'formatge': 3, 'pa': 4}
stock_junt = {stock1,stock2}
print(stock_junt)