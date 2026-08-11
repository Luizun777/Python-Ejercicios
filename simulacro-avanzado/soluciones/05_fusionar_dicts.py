# SOLUCIÓN 5: Fusionar diccionarios sumando

def fusionar_sumando(d1, d2):
    resultado = dict(d1)              # copia de d1, para no modificar el original
    for clave, valor in d2.items():
        resultado[clave] = resultado.get(clave, 0) + valor
    return resultado

# dict(d1) crea una copia — igual que la lección de la ronda 4 del
# simulacro anterior: evita mutar lo que te pasan como argumento.


# --- pruebas (no tocar) ---
assert fusionar_sumando({"a": 1, "b": 2}, {"b": 3, "c": 4}) == {"a": 1, "b": 5, "c": 4}
assert fusionar_sumando({}, {"a": 1}) == {"a": 1}
assert fusionar_sumando({"a": 1}, {}) == {"a": 1}
print("✅ 05_fusionar_dicts: todas las pruebas pasan")
