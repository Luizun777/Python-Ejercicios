# SIMULACRO AVANZADO 1: Anagramas
#
# son_anagramas(a, b): devuelve True si 'a' y 'b' son anagramas entre sí
# (usan exactamente las mismas letras, en cualquier orden), IGNORANDO
# mayúsculas y espacios.
#
#   son_anagramas("listen", "silent") → True
#   son_anagramas("Astronomer", "Moon starer") → True
#   son_anagramas("hola", "adios") → False
#   son_anagramas("", "") → True   (dos strings vacíos son anagramas entre sí)
#
# Pista: si ordenas las letras de ambos strings, dos anagramas quedan idénticos.

def son_anagramas(a, b):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert son_anagramas("listen", "silent") == True
assert son_anagramas("Astronomer", "Moon starer") == True
assert son_anagramas("hola", "adios") == False
assert son_anagramas("", "") == True
print("✅ 01_anagrama: todas las pruebas pasan")
