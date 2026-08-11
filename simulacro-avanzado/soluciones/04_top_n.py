# SOLUCIÓN 4: Top N frecuentes

def top_n_frecuentes(lista, n):
    conteo = {}
    for elemento in lista:
        conteo[elemento] = conteo.get(elemento, 0) + 1

    # sorted() es ESTABLE: si dos elementos empatan en frecuencia, conserva
    # el orden en que estaban en 'conteo', que a su vez respeta el orden de
    # primera aparición (los dicts en Python mantienen orden de inserción).
    ordenados = sorted(conteo.keys(), key=lambda elem: conteo[elem], reverse=True)
    return ordenados[:n]


# --- pruebas (no tocar) ---
assert top_n_frecuentes(["a", "b", "a", "c", "b", "a"], 2) == ["a", "b"]
assert top_n_frecuentes(["x", "y", "z"], 2) == ["x", "y"]
assert top_n_frecuentes(["a"], 5) == ["a"]
print("✅ 04_top_n: todas las pruebas pasan")
