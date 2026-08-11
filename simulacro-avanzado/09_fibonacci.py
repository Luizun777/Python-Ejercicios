# SIMULACRO AVANZADO 9: Los primeros N números de Fibonacci
#
# fibonacci(n): devuelve una lista con los primeros 'n' números de la
# secuencia de Fibonacci, empezando en 0, 1, 1, 2, 3, 5, 8...
#   (cada número es la suma de los dos anteriores)
#
#   fibonacci(8) → [0, 1, 1, 2, 3, 5, 8, 13]
#   fibonacci(2) → [0, 1]
#   fibonacci(1) → [0]
#   fibonacci(0) → []       (cero elementos pedidos → lista vacía)
#
# Pista: no hace falta recursión — un bucle que va guardando los dos
# últimos valores es más simple y más eficiente.

def fibonacci(n):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert fibonacci(8) == [0, 1, 1, 2, 3, 5, 8, 13]
assert fibonacci(2) == [0, 1]
assert fibonacci(1) == [0]
assert fibonacci(0) == []
print("✅ 09_fibonacci: todas las pruebas pasan")
