# SIMULACRO AVANZADO 3: Paréntesis balanceados
#
# parentesis_balanceados(s): recibe un string que puede contener paréntesis
# "(" y ")" mezclados con cualquier otro texto, y devuelve True si los
# paréntesis están correctamente balanceados (cada "(" tiene su ")" y nunca
# se cierra antes de abrir).
#
#   parentesis_balanceados("(a(b)c)") → True
#   parentesis_balanceados("(a(b)c")  → False   (falta cerrar uno)
#   parentesis_balanceados(")a(")     → False   (cierra antes de abrir)
#   parentesis_balanceados("")        → True    (vacío se considera balanceado)
#   parentesis_balanceados("sin parentesis") → True
#
# Pista: recorre el string llevando un contador; si baja de 0 en algún
# momento, ya sabes que está mal (cerró algo que no se había abierto).

def parentesis_balanceados(s):
    pass  # tu código aquí


# --- pruebas (no tocar) ---
assert parentesis_balanceados("(a(b)c)") == True
assert parentesis_balanceados("(a(b)c") == False
assert parentesis_balanceados(")a(") == False
assert parentesis_balanceados("") == True
assert parentesis_balanceados("sin parentesis") == True
print("✅ 03_balanceados: todas las pruebas pasan")
