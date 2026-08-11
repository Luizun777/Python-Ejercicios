# EJERCICIO 6: Encontrar duplicados en una lista.
#
# duplicados(lista): devuelve una lista con los elementos que aparecen MÁS DE
# UNA VEZ (cada uno una sola vez), en el orden en que detectas la repetición.
#   Ej.: duplicados([1, 2, 3, 2, 4, 1, 5]) → [2, 1]
#        (el 2 se repite antes de que se repita el 1)
#
# Pista: ve guardando lo ya visto en un set() y comprueba con "in".
#
# Ejecuta:  python 06_duplicados.py

def duplicados(lista):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert duplicados([1, 2, 3, 2, 4, 1, 5]) == [2, 1], f"devolvió: {duplicados([1, 2, 3, 2, 4, 1, 5])}"
assert duplicados([1, 2, 3]) == []
assert duplicados(["a", "b", "a", "a"]) == ["a"]   # aunque salga 3 veces, se lista una vez
assert duplicados([]) == []
print("✅ 06_duplicados: todas las pruebas pasan")
