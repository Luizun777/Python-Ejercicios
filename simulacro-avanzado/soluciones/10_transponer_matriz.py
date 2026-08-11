# SOLUCIÓN 10: Transponer matriz

def transponer(matriz):
    if not matriz:                    # matriz vacía → transpuesta vacía
        return []
    return [list(fila) for fila in zip(*matriz)]

# zip(*matriz) "desempaqueta" cada sublista como un argumento separado y
# las combina posición a posición: zip([1,2,3],[4,5,6]) da (1,4),(2,5),(3,6).
# Cada tupla resultante es una columna de la matriz original — por eso hay
# que convertirla a list(), porque el enunciado pide listas, no tuplas.


# --- pruebas (no tocar) ---
assert transponer([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
assert transponer([[1]]) == [[1]]
assert transponer([]) == []
print("✅ 10_transponer_matriz: todas las pruebas pasan")
