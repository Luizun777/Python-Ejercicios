# SIMULACRO AVANZADO 10: Transponer una matriz
#
# transponer(matriz): recibe una matriz (lista de listas, todas las filas
# del mismo largo) y devuelve su transpuesta: las filas se convierten en
# columnas.
#
#   transponer([[1, 2, 3],
#               [4, 5, 6]])
#   →  [[1, 4],
#       [2, 5],
#       [3, 6]]
#
#   transponer([[1]]) → [[1]]
#   transponer([]) → []        (matriz vacía → transpuesta vacía)
#
# Pista: zip(*matriz) empareja los elementos "columna a columna" de todas
# las filas a la vez — es el truco pro para este ejercicio. También es
# válido resolverlo con bucles anidados normales.

def transponer(matriz):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert transponer([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
assert transponer([[1]]) == [[1]]
assert transponer([]) == []
print("✅ 10_transponer_matriz: todas las pruebas pasan")
