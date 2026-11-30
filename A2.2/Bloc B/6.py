frase = input("Introdueix una frase: ")

freq = {}
for paraula in frase.lower().split():
    paraula = paraula.strip(".,;:!?")
    freq[paraula] = freq.get(paraula, 0) + 1

print(freq)

# Extra: paraula més freqüent
print("Paraula més freqüent:", max(freq, key=freq.get))