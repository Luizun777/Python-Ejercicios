# SOLUCIÓN 1: Anagramas

def son_anagramas(a, b):
    limpio_a = a.lower().replace(" ", "")
    limpio_b = b.lower().replace(" ", "")
    return sorted(limpio_a) == sorted(limpio_b)

# sorted("listen") == sorted("silent") porque ambos dan la misma lista de
# letras ordenadas: ['e','i','l','n','s','t']. Si tienen distinta longitud
# tras limpiar, sorted() ya los hace desiguales sin necesidad de comprobarlo aparte.


# --- pruebas (no tocar) ---
assert son_anagramas("listen", "silent") == True
assert son_anagramas("Astronomer", "Moon starer") == True
assert son_anagramas("hola", "adios") == False
assert son_anagramas("", "") == True
print("✅ 01_anagrama: todas las pruebas pasan")
