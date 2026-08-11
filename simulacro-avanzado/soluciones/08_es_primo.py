# SOLUCIÓN 8: Es primo

def es_primo(n):
    if n <= 1:                        # cubre negativos, 0 y 1 de una vez
        return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True

# range(2, int(n**0.5)+1): no hace falta probar divisores más allá de la
# raíz cuadrada — si n tuviera un divisor mayor, tendría también uno menor
# que la raíz que ya lo habría detectado. Para n=2, ese range queda vacío
# (int(2**0.5)+1 = 2, range(2,2) no itera) y cae directo en el True final.


# --- pruebas (no tocar) ---
assert es_primo(2) == True
assert es_primo(17) == True
assert es_primo(1) == False
assert es_primo(0) == False
assert es_primo(-5) == False
assert es_primo(18) == False
print("✅ 08_es_primo: todas las pruebas pasan")
