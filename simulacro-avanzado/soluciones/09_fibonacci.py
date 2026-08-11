# SOLUCIÓN 9: Fibonacci

def fibonacci(n):
    secuencia = []
    a, b = 0, 1
    for _ in range(n):
        secuencia.append(a)
        a, b = b, a + b     # asignación simultánea: no hace falta variable auxiliar
    return secuencia

# "a, b = b, a + b" es un truco muy Python: calcula ambos lados ANTES de
# asignar, así que no hay riesgo de sobrescribir 'a' antes de usarlo para 'b'.


# --- pruebas (no tocar) ---
assert fibonacci(8) == [0, 1, 1, 2, 3, 5, 8, 13]
assert fibonacci(2) == [0, 1]
assert fibonacci(1) == [0]
assert fibonacci(0) == []
print("✅ 09_fibonacci: todas las pruebas pasan")
