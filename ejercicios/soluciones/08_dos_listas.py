# SOLUCIÓN 8: Dos listas

def combinar(claves, valores):
    resultado = {}
    for i in range(len(claves)):
        resultado[claves[i]] = valores[i]
    return resultado

# El truco pro en una línea:
# def combinar(claves, valores):
#     return dict(zip(claves, valores))
# zip() empareja las dos listas posición a posición.


def comunes(lista_a, lista_b):
    return sorted(set(lista_a) & set(lista_b))
    # set(a) & set(b) = intersección (elementos en ambos, sin repetidos)
    # sorted() lo devuelve como lista ordenada

# Versión con bucle, por si te piden no usar sets:
# def comunes(lista_a, lista_b):
#     resultado = []
#     for x in lista_a:
#         if x in lista_b and x not in resultado:
#             resultado.append(x)
#     return sorted(resultado)


# --- pruebas (no tocar) ---
assert combinar(["a", "b", "c"], [1, 2, 3]) == {"a": 1, "b": 2, "c": 3}, \
    f"devolvió: {combinar(['a', 'b', 'c'], [1, 2, 3])}"
assert combinar([], []) == {}
assert comunes([1, 2, 3, 4], [3, 4, 5]) == [3, 4], f"devolvió: {comunes([1, 2, 3, 4], [3, 4, 5])}"
assert comunes([1, 2], [3, 4]) == []
assert comunes([5, 1, 5], [5, 5, 1]) == [1, 5]
print("✅ 08_dos_listas: todas las pruebas pasan")
