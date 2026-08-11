# SOLUCIÓN 2: Invertir y palíndromo

def invertir(texto):
    return texto[::-1]               # slicing con paso -1: recorre al revés

# Versión con bucle, por si te piden hacerlo "a mano":
# def invertir(texto):
#     alreves = ""
#     for letra in texto:
#         alreves = letra + alreves  # va poniendo cada letra delante
#     return alreves


def es_palindromo(texto):
    limpio = texto.lower().replace(" ", "")   # normaliza: minúsculas, sin espacios
    return limpio == limpio[::-1]             # compara con su propio reverso


# --- pruebas (no tocar) ---
assert invertir("hola") == "aloh", f"invertir('hola') devolvió: {invertir('hola')}"
assert invertir("") == ""
assert es_palindromo("oso") == True
assert es_palindromo("Anita lava la tina") == True
assert es_palindromo("python") == False
print("✅ 02_invertir_palindromo: todas las pruebas pasan")
