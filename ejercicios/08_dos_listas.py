# EJERCICIO 8: Trabajar con dos listas.
#
# a) combinar(claves, valores): recibe dos listas del mismo largo y devuelve
#    un diccionario emparejándolas por posición.
#    Ej.: combinar(["a", "b"], [1, 2]) → {"a": 1, "b": 2}
# b) comunes(lista_a, lista_b): devuelve los elementos que están en AMBAS
#    listas, sin repetidos y ordenados de menor a mayor.
#    Ej.: comunes([1, 2, 3, 4], [3, 4, 5]) → [3, 4]
#
# Pistas: para (a) puedes recorrer con range(len(claves)) — o mirar zip() si
# quieres el truco pro. Para (b), los sets y sorted() lo hacen corto.
#
# Ejecuta:  python 08_dos_listas.py

def combinar(claves, valores):
    pass  # tu código aquí


def comunes(lista_a, lista_b):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert combinar(["a", "b", "c"], [1, 2, 3]) == {"a": 1, "b": 2, "c": 3}, \
    f"devolvió: {combinar(['a', 'b', 'c'], [1, 2, 3])}"
assert combinar([], []) == {}
assert comunes([1, 2, 3, 4], [3, 4, 5]) == [3, 4], f"devolvió: {comunes([1, 2, 3, 4], [3, 4, 5])}"
assert comunes([1, 2], [3, 4]) == []
assert comunes([5, 1, 5], [5, 5, 1]) == [1, 5]   # sin repetidos y ordenado
print("✅ 08_dos_listas: todas las pruebas pasan")
