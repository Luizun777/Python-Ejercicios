# SOLUCIÓN 7: Agrupar por rango de edad

def agrupar_por_rango(personas):
    grupos = {"menor": [], "adulto": [], "mayor": []}   # las 3 claves SIEMPRE existen
    for persona in personas:
        edad = persona["edad"]
        if edad < 18:
            grupos["menor"].append(persona["nombre"])
        elif edad < 65:
            grupos["adulto"].append(persona["nombre"])
        else:
            grupos["mayor"].append(persona["nombre"])
    return grupos

# Inicializar el diccionario con las 3 claves vacías DE ENTRADA es lo que
# garantiza que, aunque 'personas' venga vacía, el resultado siga teniendo
# la forma esperada {"menor": [], "adulto": [], "mayor": []} en vez de {}.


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
