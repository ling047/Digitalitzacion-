capital_pais = {"Espanya": "Madrid", "França": "París", "Itàlia": "Roma"}
pais = input("Introdueix un país: ").strip().title()

# (a) amb in
if pais in capital_pais:
    print("La capital és", capital_pais[pais])
else:
    print("No tinc aquest país")

# (b) amb get() i un valor per defecte
capital = capital_pais.get(pais, "No tinc aquest país")
if capital == "No tinc aquest país":
    print(capital)
else:
    print("La capital és", capital)