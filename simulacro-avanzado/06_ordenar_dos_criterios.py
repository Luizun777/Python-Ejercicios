# SIMULACRO AVANZADO 6: Ordenar por dos criterios
#
# ordenar_personas(personas): recibe una lista de diccionarios con 'nombre'
# y 'edad', y devuelve una lista con solo los NOMBRES, ordenados así:
#   1) por edad, de MAYOR a MENOR
#   2) en caso de empate en edad, por nombre alfabético ascendente
#
#   personas = [
#       {"nombre": "Ana", "edad": 30},
#       {"nombre": "Pablo", "edad": 25},
#       {"nombre": "Beto", "edad": 30},
#   ]
#   ordenar_personas(personas) → ["Ana", "Beto", "Pablo"]
#     (Ana y Beto empatan en 30 → van por nombre: Ana antes que Beto;
#      Pablo con 25 va al final)
#
#   ordenar_personas([]) → []
#
# Pista: sorted(..., key=lambda p: (-p["edad"], p["nombre"])) resuelve los
# dos criterios en una sola llamada.

def ordenar_personas(personas):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
personas = [
    {"nombre": "Ana", "edad": 30},
    {"nombre": "Pablo", "edad": 25},
    {"nombre": "Beto", "edad": 30},
]
assert ordenar_personas(personas) == ["Ana", "Beto", "Pablo"]
assert ordenar_personas([]) == []
print("✅ 06_ordenar_dos_criterios: todas las pruebas pasan")
