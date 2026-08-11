# EJERCICIO 5: Filtrar y sumar pares — con bucle y con comprehension.
#
# a) sumar_pares(lista): suma solo los números pares. Hazlo con un bucle for.
# b) solo_pares(lista): devuelve una lista solo con los pares. Intenta hacerlo
#    con una list comprehension de una línea (sección 11 de la guía).
#
# Recuerda: un número es par si  n % 2 == 0
#
# Ejecuta:  python 05_pares_impares.py

def sumar_pares(lista):
    pass  # tu código aquí


def solo_pares(lista):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert sumar_pares([1, 2, 3, 4, 5, 6]) == 12, f"devolvió: {sumar_pares([1, 2, 3, 4, 5, 6])}"
assert sumar_pares([]) == 0
assert sumar_pares([1, 3, 5]) == 0
assert solo_pares([1, 2, 3, 4, 5, 6]) == [2, 4, 6], f"devolvió: {solo_pares([1, 2, 3, 4, 5, 6])}"
assert solo_pares([7]) == []
print("✅ 05_pares_impares: todas las pruebas pasan")
