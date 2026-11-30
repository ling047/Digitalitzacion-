alumnes = {
    'Marta': {'edat': 18, 'nota_final': 8.5},
    'Joan': {'edat': 19, 'nota_final': 6.7},
}
#Mostra l’alumne amb millor nota i la nota mitjana de la classe. Afegeix després "Laia" (edat 18, nota 9.1) i torna a calcular-ho.

alumne_max = max(alumnes, key=lambda x: alumnes[x]['nota_final'])
print(f"L'alumne amb la millor nota és {alumne_max} amb una nota de {alumnes[alumne_max]['nota_final']}")

nota_mitjana = sum(alumne['nota_final'] for alumne in alumnes.values()) / len(alumnes)
print(f"La nota mitjana de la classe és {nota_mitjana}")