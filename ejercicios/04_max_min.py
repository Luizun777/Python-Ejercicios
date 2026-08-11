# EJERCICIO 4: Máximo y mínimo SIN usar max() ni min().
#
# En entrevista es habitual pedir esto "a mano" para ver si sabes recorrer
# una lista. Escribe:
#   a) maximo(lista): devuelve el valor más grande.
#   b) minimo(lista): devuelve el más pequeño.
# Puedes asumir que la lista nunca está vacía.
#
# Pista: empieza con candidato = lista[0] y recorre comparando.
#
# Ejecuta:  python 04_max_min.py

def maximo(lista):
    pass  # tu código aquí


def minimo(lista):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert maximo([3, 1, 4, 1, 5]) == 5, f"devolvió: {maximo([3, 1, 4, 1, 5])}"
assert minimo([3, 1, 4, 1, 5]) == 1
assert maximo([-7, -2, -9]) == -2   # ¡ojo con los negativos!
assert minimo([-7, -2, -9]) == -9
assert maximo([42]) == 42
print("✅ 04_max_min: todas las pruebas pasan")
