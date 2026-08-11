# SOLUCIÓN 3: Paréntesis balanceados

def parentesis_balanceados(s):
    contador = 0
    for letra in s:
        if letra == "(":
            contador += 1
        elif letra == ")":
            contador -= 1
            if contador < 0:          # se cerró algo que nunca se abrió
                return False
    return contador == 0              # al final, todo lo abierto debe haberse cerrado

# El chequeo "contador < 0" dentro del bucle es la parte que más se olvida:
# sin él, ")a(" daría contador == 0 al final y parecería balanceado,
# cuando en realidad cerró antes de abrir.


# --- pruebas (no tocar) ---
assert parentesis_balanceados("(a(b)c)") == True
assert parentesis_balanceados("(a(b)c") == False
assert parentesis_balanceados(")a(") == False
assert parentesis_balanceados("") == True
assert parentesis_balanceados("sin parentesis") == True
print("✅ 03_balanceados: todas las pruebas pasan")
