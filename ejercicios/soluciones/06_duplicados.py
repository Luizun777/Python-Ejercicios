# SOLUCIÓN 6: Duplicados

def duplicados(lista):
    vistos = set()       # lo que ya pasó por el bucle
    repetidos = []       # los duplicados, en orden de detección
    for x in lista:
        if x in vistos and x not in repetidos:
            repetidos.append(x)      # segunda aparición → es duplicado
        vistos.add(x)
    return repetidos

# ¿Por qué un set para "vistos"? Porque "x in set" es prácticamente
# instantáneo, mientras que "x in lista" recorre toda la lista cada vez.
# Mencionar esto en la entrevista suma puntos aunque no te lo pregunten.


# --- pruebas (no tocar) ---
assert duplicados([1, 2, 3, 2, 4, 1, 5]) == [2, 1], f"devolvió: {duplicados([1, 2, 3, 2, 4, 1, 5])}"
assert duplicados([1, 2, 3]) == []
assert duplicados(["a", "b", "a", "a"]) == ["a"]
assert duplicados([]) == []
print("✅ 06_duplicados: todas las pruebas pasan")
