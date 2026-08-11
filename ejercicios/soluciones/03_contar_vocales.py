# SOLUCIÓN 3: Vocales y frecuencias

def contar_vocales(texto):
    contador = 0
    for letra in texto.lower():      # .lower() para contar también mayúsculas
        if letra in "aeiou":         # "in" sobre un string busca el carácter
            contador += 1
    return contador


def frecuencia_letras(texto):
    frecuencias = {}
    for letra in texto.lower():
        if letra == " ":
            continue                 # saltar espacios
        frecuencias[letra] = frecuencias.get(letra, 0) + 1
    return frecuencias

# frecuencias.get(letra, 0) + 1 es EL patrón de contar con diccionarios:
# si la letra no existe aún, .get devuelve 0 y arrancas desde ahí.
# Este mismo patrón resuelve el ejercicio 7 con palabras.


# --- pruebas (no tocar) ---
assert contar_vocales("murcielago") == 5, f"devolvió: {contar_vocales('murcielago')}"
assert contar_vocales("Python") == 1
assert contar_vocales("AEiou") == 5
assert frecuencia_letras("casa") == {"c": 1, "a": 2, "s": 1}, f"devolvió: {frecuencia_letras('casa')}"
assert frecuencia_letras("Oso") == {"o": 2, "s": 1}
assert frecuencia_letras("a b a") == {"a": 2, "b": 1}   # los espacios no cuentan
print("✅ 03_contar_vocales: todas las pruebas pasan")
