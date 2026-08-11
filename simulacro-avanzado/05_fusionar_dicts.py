# SIMULACRO AVANZADO 5: Fusionar dos diccionarios sumando valores
#
# fusionar_sumando(d1, d2): combina dos diccionarios de números. Si una
# clave existe en ambos, el valor final es la SUMA de los dos. Si solo
# existe en uno, se queda con ese valor tal cual.
#
#   fusionar_sumando({"a": 1, "b": 2}, {"b": 3, "c": 4}) → {"a": 1, "b": 5, "c": 4}
#   fusionar_sumando({}, {"a": 1}) → {"a": 1}
#   fusionar_sumando({"a": 1}, {}) → {"a": 1}

def fusionar_sumando(d1, d2):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert fusionar_sumando({"a": 1, "b": 2}, {"b": 3, "c": 4}) == {"a": 1, "b": 5, "c": 4}
assert fusionar_sumando({}, {"a": 1}) == {"a": 1}
assert fusionar_sumando({"a": 1}, {}) == {"a": 1}
print("✅ 05_fusionar_dicts: todas las pruebas pasan")
