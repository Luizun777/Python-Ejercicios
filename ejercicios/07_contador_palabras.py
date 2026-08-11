# EJERCICIO 7: Contador de palabras — MUY típico en entrevistas.
#
# contar_palabras(frase): devuelve un diccionario palabra (en minúsculas) →
# cuántas veces aparece, sin distinguir mayúsculas de minúsculas.
#   Ej.: contar_palabras("hola mundo hola") → {"hola": 2, "mundo": 1}
#
# Pistas: frase.lower().split() te da la lista de palabras en minúsculas;
# después es el mismo patrón dic.get(clave, 0) del ejercicio 3.
#
# Ejecuta:  python 07_contador_palabras.py

def contar_palabras(frase):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert contar_palabras("hola mundo hola") == {"hola": 2, "mundo": 1}, \
    f"devolvió: {contar_palabras('hola mundo hola')}"
assert contar_palabras("Hola hola HOLA") == {"hola": 3}
assert contar_palabras("") == {}
print("✅ 07_contador_palabras: todas las pruebas pasan")
