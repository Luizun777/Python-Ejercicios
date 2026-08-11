# SOLUCIÓN 4: Máximo y mínimo a mano

def maximo(lista):
    candidato = lista[0]         # empezar con el PRIMER elemento, no con 0:
    for n in lista:              # con 0 fallaría en listas de solo negativos
        if n > candidato:
            candidato = n
    return candidato


def minimo(lista):
    candidato = lista[0]
    for n in lista:
        if n < candidato:
            candidato = n
    return candidato

# Punto extra en entrevista: mencionar qué pasaría con una lista vacía
# (lista[0] daría IndexError) y preguntar si hace falta contemplarlo.


# --- pruebas (no tocar) ---
assert maximo([3, 1, 4, 1, 5]) == 5, f"devolvió: {maximo([3, 1, 4, 1, 5])}"
assert minimo([3, 1, 4, 1, 5]) == 1
assert maximo([-7, -2, -9]) == -2
assert minimo([-7, -2, -9]) == -9
assert maximo([42]) == 42
print("✅ 04_max_min: todas las pruebas pasan")
