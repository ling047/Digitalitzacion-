#Demana una paraula i crea un diccionari amb les vegades que apareix cada lletra. Les majúscules i les minúscules compten igual.
a=input("Introdueix una paraula: ")
d={}
for i in a:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)