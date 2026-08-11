# SOLUCIÓN 6: Ordenar por dos criterios

def ordenar_personas(personas):
    ordenadas = sorted(personas, key=lambda p: (-p["edad"], p["nombre"]))
    return [p["nombre"] for p in ordenadas]

# key=(-p["edad"], p["nombre"]): al ordenar tuplas, Python compara primero
# el primer valor y solo mira el segundo en caso de empate. Poner "-edad"
# invierte el orden de esa columna (mayor a menor) sin tener que ordenar
# dos veces ni usar reverse=True (que invertiría también el nombre).


# --- pruebas (no tocar) ---
personas = [
    {"nombre": "Ana", "edad": 30},
    {"nombre": "Pablo", "edad": 25},
    {"nombre": "Beto", "edad": 30},
]
assert ordenar_personas(personas) == ["Ana", "Beto", "Pablo"]
assert ordenar_personas([]) == []
print("✅ 06_ordenar_dos_criterios: todas las pruebas pasan")
