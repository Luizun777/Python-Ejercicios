# EJERCICIO 3: Contar vocales y frecuencia de letras.
#
# a) contar_vocales(texto): devuelve cuántas vocales (a, e, i, o, u) hay,
#    contando también las mayúsculas.
# b) frecuencia_letras(texto): devuelve un DICCIONARIO letra → cuántas veces
#    aparece, en minúsculas y sin contar los espacios.
#    Ej.: frecuencia_letras("casa") → {"c": 1, "a": 2, "s": 1}
#
# Pista clave: dic.get(letra, 0) devuelve 0 si la letra aún no está en el
# diccionario — perfecto para sumar sin comprobar antes.
#
# Ejecuta:  python 03_contar_vocales.py

def contar_vocales(texto):
    pass  # tu código aquí


def frecuencia_letras(texto):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert contar_vocales("murcielago") == 5, f"devolvió: {contar_vocales('murcielago')}"
assert contar_vocales("Python") == 1
assert contar_vocales("AEiou") == 5
assert frecuencia_letras("casa") == {"c": 1, "a": 2, "s": 1}, f"devolvió: {frecuencia_letras('casa')}"
assert frecuencia_letras("Oso") == {"o": 2, "s": 1}
assert frecuencia_letras("a b a") == {"a": 2, "b": 1}   # los espacios no cuentan
print("✅ 03_contar_vocales: todas las pruebas pasan")
