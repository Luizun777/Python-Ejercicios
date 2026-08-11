# SOLUCIÓN 7: Contador de palabras

def contar_palabras(frase):
    conteo = {}
    for palabra in frase.lower().split():    # .split() sin argumento parte por
        conteo[palabra] = conteo.get(palabra, 0) + 1   # espacios y salta vacíos
    return conteo

# Es el patrón .get(clave, 0) + 1 del ejercicio 3, aplicado a palabras.
# Detalle fino: "".split() devuelve [] (lista vacía), por eso la frase vacía
# devuelve {} sin necesidad de ningún if especial.


# --- pruebas (no tocar) ---
assert contar_palabras("hola mundo hola") == {"hola": 2, "mundo": 1}, \
    f"devolvió: {contar_palabras('hola mundo hola')}"
assert contar_palabras("Hola hola HOLA") == {"hola": 3}
assert contar_palabras("") == {}
print("✅ 07_contador_palabras: todas las pruebas pasan")
