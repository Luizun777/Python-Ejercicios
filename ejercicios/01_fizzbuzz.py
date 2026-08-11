# EJERCICIO 1: FizzBuzz — EL clásico de entrevista.
#
# Escribe la función fizzbuzz(n) que devuelva una LISTA con los valores
# del 1 al n, donde:
#   - múltiplos de 3       → "Fizz"
#   - múltiplos de 5       → "Buzz"
#   - múltiplos de ambos   → "FizzBuzz"
#   - el resto             → el número tal cual (como int)
#
# Pista: el módulo es % (igual que en tu lenguaje). Ojo con el orden de los if:
# comprueba primero "múltiplo de ambos".
#
# Ejecuta:  python 01_fizzbuzz.py
# Cuando tu solución sea correcta verás el mensaje de éxito.

def fizzbuzz(n):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
resultado = fizzbuzz(15)
esperado = [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz"]
assert resultado == esperado, f"fizzbuzz(15) devolvió: {resultado}"
assert fizzbuzz(1) == [1], f"fizzbuzz(1) devolvió: {fizzbuzz(1)}"
print("✅ 01_fizzbuzz: todas las pruebas pasan")
