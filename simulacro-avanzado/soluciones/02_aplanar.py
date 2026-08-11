# SOLUCIÓN 2: Aplanar

def aplanar(lista_de_listas):
    resultado = []
    for sublista in lista_de_listas:
        for elemento in sublista:
            resultado.append(elemento)
    return resultado

# En una línea (comprehension anidada, para mencionar como alternativa):
# def aplanar(lista_de_listas):
#     return [elemento for sublista in lista_de_listas for elemento in sublista]


# --- pruebas (no tocar) ---
assert aplanar([[1, 2], [3], [], [4, 5, 6]]) == [1, 2, 3, 4, 5, 6]
assert aplanar([]) == []
assert aplanar([[], []]) == []
print("✅ 02_aplanar: todas las pruebas pasan")
