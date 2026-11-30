capital_pais = {"Espanya": "Madrid", "França": "París", "Itàlia": "Roma"}

for pais, capital in capital_pais.items():
    print(f"La capital de {pais} és {capital}.")

# Extra: només els països, ordenats alfabèticament
for pais in sorted(capital_pais.keys()):
    print(pais)