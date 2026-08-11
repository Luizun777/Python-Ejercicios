# SIMULACRO AVANZADO 2: Aplanar una lista de listas
#
# aplanar(lista_de_listas): recibe una lista cuyos elementos son a su vez
# listas, y devuelve UNA sola lista con todos los elementos, en orden.
#
#   aplanar([[1, 2], [3], [], [4, 5, 6]]) → [1, 2, 3, 4, 5, 6]
#   aplanar([]) → []
#   aplanar([[], []]) → []          (sublistas vacías no aportan nada)

def aplanar(lista_de_listas):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert aplanar([[1, 2], [3], [], [4, 5, 6]]) == [1, 2, 3, 4, 5, 6]
assert aplanar([]) == []
assert aplanar([[], []]) == []
print("✅ 02_aplanar: todas las pruebas pasan")
