# EJERCICIO 2: Invertir un string y detectar palíndromos.
#
# a) invertir(texto): devuelve el texto al revés.
# b) es_palindromo(texto): devuelve True si el texto se lee igual al derecho
#    y al revés, IGNORANDO mayúsculas y espacios. ("Anita lava la tina" → True)
#
# Pistas: s[::-1] invierte; .lower() pasa a minúsculas; .replace(" ", "") quita espacios.
#
# Ejecuta:  python 02_invertir_palindromo.py

def invertir(texto):
    pass  # tu código aquí


def es_palindromo(texto):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert invertir("hola") == "aloh", f"invertir('hola') devolvió: {invertir('hola')}"
assert invertir("") == ""
assert es_palindromo("oso") == True
assert es_palindromo("Anita lava la tina") == True
assert es_palindromo("python") == False
print("✅ 02_invertir_palindromo: todas las pruebas pasan")
