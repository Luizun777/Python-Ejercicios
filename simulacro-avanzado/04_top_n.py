# SIMULACRO AVANZADO 4: Los N elementos más frecuentes
#
# top_n_frecuentes(lista, n): devuelve una lista con los 'n' elementos más
# frecuentes, ordenados de mayor a menor frecuencia. En caso de EMPATE en
# frecuencia, se ordena por orden de PRIMERA APARICIÓN en la lista original.
# Si 'n' es mayor que la cantidad de elementos distintos, devuelve todos.
#
#   top_n_frecuentes(["a","b","a","c","b","a"], 2) → ["a", "b"]
#     (a aparece 3 veces, b 2 veces, c 1 vez)
#   top_n_frecuentes(["x","y","z"], 2) → ["x", "y"]
#     (las 3 tienen frecuencia 1 → empate → gana el orden de aparición)
#   top_n_frecuentes(["a"], 5) → ["a"]   (n mayor que los elementos distintos)

def top_n_frecuentes(lista, n):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert top_n_frecuentes(["a", "b", "a", "c", "b", "a"], 2) == ["a", "b"]
assert top_n_frecuentes(["x", "y", "z"], 2) == ["x", "y"]
assert top_n_frecuentes(["a"], 5) == ["a"]
print("✅ 04_top_n: todas las pruebas pasan")
