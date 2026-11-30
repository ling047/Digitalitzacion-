cotxe = {"marca": "Seat", "model": "Ibiza", "any": 2019}

cotxe["color"] = "vermell"   # afegir
cotxe["any"] = 2020          # modificar
model = cotxe.pop("model")   # eliminar i retornar el valor

print(model)
print(cotxe)