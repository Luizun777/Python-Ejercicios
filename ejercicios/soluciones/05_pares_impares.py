# SOLUCIÓN 5: Pares con bucle y con comprehension

def sumar_pares(lista):
    total = 0
    for n in lista:
        if n % 2 == 0:
            total += n
    return total

# En una línea (di esto como remate, no como única respuesta):
# def sumar_pares(lista):
#     return sum(n for n in lista if n % 2 == 0)


def solo_pares(lista):
    return [n for n in lista if n % 2 == 0]

# Versión con bucle equivalente:
# def solo_pares(lista):
#     pares = []
#     for n in lista:
#         if n % 2 == 0:
#             pares.append(n)
#     return pares


# --- pruebas (no tocar) ---
assert sumar_pares([1, 2, 3, 4, 5, 6]) == 12, f"devolvió: {sumar_pares([1, 2, 3, 4, 5, 6])}"
assert sumar_pares([]) == 0
assert sumar_pares([1, 3, 5]) == 0
assert solo_pares([1, 2, 3, 4, 5, 6]) == [2, 4, 6], f"devolvió: {solo_pares([1, 2, 3, 4, 5, 6])}"
assert solo_pares([7]) == []
print("✅ 05_pares_impares: todas las pruebas pasan")
