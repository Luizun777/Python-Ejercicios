# SOLUCIÓN 1: FizzBuzz

def fizzbuzz(n):
    resultado = []
    for i in range(1, n + 1):        # range(1, n+1) porque el tope se excluye
        if i % 15 == 0:              # múltiplo de 3 Y de 5 — SIEMPRE primero
            resultado.append("FizzBuzz")
        elif i % 3 == 0:
            resultado.append("Fizz")
        elif i % 5 == 0:
            resultado.append("Buzz")
        else:
            resultado.append(i)
    return resultado

# El error clásico es comprobar % 3 antes que % 15: el 15 entraría en "Fizz"
# y nunca llegaría a "FizzBuzz". Si te lo preguntan, menciona ese detalle.
# También vale escribir la primera condición como: i % 3 == 0 and i % 5 == 0


# --- pruebas (no tocar) ---
resultado = fizzbuzz(15)
esperado = [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz"]
assert resultado == esperado, f"fizzbuzz(15) devolvió: {resultado}"
assert fizzbuzz(1) == [1], f"fizzbuzz(1) devolvió: {fizzbuzz(1)}"
print("✅ 01_fizzbuzz: todas las pruebas pasan")
