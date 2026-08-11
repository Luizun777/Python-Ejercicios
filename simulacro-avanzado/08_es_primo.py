# SIMULACRO AVANZADO 8: Comprobar si un número es primo
#
# es_primo(n): devuelve True si 'n' es un número primo (mayor que 1, y solo
# divisible entre 1 y él mismo).
#
#   es_primo(2)  → True    (el 2 es primo, el único primo par)
#   es_primo(17) → True
#   es_primo(1)  → False   (1 NO se considera primo)
#   es_primo(0)  → False
#   es_primo(-5) → False   (los negativos nunca son primos)
#   es_primo(18) → False
#
# Pista: solo hace falta comprobar divisores hasta la raíz cuadrada de n
# (range(2, int(n**0.5) + 1)), pero un bucle simple hasta n también es
# válido para este ejercicio.

def es_primo(n):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert es_primo(2) == True
assert es_primo(17) == True
assert es_primo(1) == False
assert es_primo(0) == False
assert es_primo(-5) == False
assert es_primo(18) == False
print("✅ 08_es_primo: todas las pruebas pasan")
