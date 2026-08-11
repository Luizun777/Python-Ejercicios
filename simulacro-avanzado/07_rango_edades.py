# SIMULACRO AVANZADO 7: Agrupar personas por rango de edad
#
# agrupar_por_rango(personas): recibe una lista de diccionarios con 'nombre'
# y 'edad', y devuelve un diccionario con TRES claves fijas: "menor",
# "adulto" y "mayor", cada una con la lista de NOMBRES que caen en ese rango:
#   - "menor":  edad < 18
#   - "adulto": 18 <= edad < 65
#   - "mayor":  edad >= 65
#
# Las tres claves deben existir SIEMPRE en el resultado, aunque alguna
# quede con lista vacía (incluyendo cuando 'personas' está vacía).
#
#   personas = [
#       {"nombre": "Ana", "edad": 10}, {"nombre": "Pablo", "edad": 30},
#       {"nombre": "Rosa", "edad": 70}, {"nombre": "Tom", "edad": 17},
#       {"nombre": "Beto", "edad": 65},
#   ]
#   agrupar_por_rango(personas) →
#       {"menor": ["Ana", "Tom"], "adulto": ["Pablo"], "mayor": ["Rosa", "Beto"]}

def agrupar_por_rango(personas):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
personas = [
    {"nombre": "Ana", "edad": 10}, {"nombre": "Pablo", "edad": 30},
    {"nombre": "Rosa", "edad": 70}, {"nombre": "Tom", "edad": 17},
    {"nombre": "Beto", "edad": 65},
]
assert agrupar_por_rango(personas) == {
    "menor": ["Ana", "Tom"], "adulto": ["Pablo"], "mayor": ["Rosa", "Beto"]
}
assert agrupar_por_rango([]) == {"menor": [], "adulto": [], "mayor": []}
print("✅ 07_rango_edades: todas las pruebas pasan")
