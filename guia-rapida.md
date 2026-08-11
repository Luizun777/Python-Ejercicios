# Guía rápida de Python — para quien ya programa en otro lenguaje

> Cada bloque de código es ejecutable: pégalo en un archivo `.py` y córrelo con
> `python archivo.py`, o abre el intérprete interactivo escribiendo `python` en
> la terminal y prueba línea a línea (sales con `exit()`).

## 1. La indentación ES la sintaxis (el error #1 viniendo de llaves `{}`)

En Python no hay `{ }` ni `;`. Los bloques se marcan con `:` y **4 espacios** de
indentación. Si la indentación está mal, el programa no corre.

```python
edad = 20
if edad >= 18:
    print("adulto")      # dentro del if (indentado)
print("esto va siempre") # fuera del if (sin indentar)
```

## 2. Variables y tipos — sin declaración

```python
edad = 30            # int  (no escribes "int edad = 30")
precio = 19.99       # float
nombre = "Ana"      # str  (comillas simples o dobles, da igual)
activo = True        # bool — ¡con mayúscula inicial! (True / False)
nada = None          # el "null" de Python
```

Conversiones: `int("5")`, `str(42)`, `float("3.14")`.

## 3. print y f-strings (interpolación)

```python
nombre = "Ana"
edad = 30
print(f"Hola {nombre}, el año que viene tendrás {edad + 1}")
```

La `f` antes de las comillas permite meter variables y expresiones con `{}`.
Es el equivalente a los template literals de JS o a `string interpolation` de C#.

## 4. Strings — lo que más cae en entrevistas

```python
s = "Hola mundo"
len(s)           # 10 — longitud (función, no propiedad .length)
s.lower()        # "hola mundo"
s.upper()        # "HOLA MUNDO"
s[0]             # "H" — se indexa como un array
s[-1]            # "o" — índices negativos cuentan desde el final
s[0:4]           # "Hola" — slicing: desde 0 hasta 4 SIN incluir el 4
s[::-1]          # "odnum aloH" — TRUCO: invierte el string
"mundo" in s     # True — buscar subcadena
s.split(" ")     # ["Hola", "mundo"] — string → lista
"-".join(["a", "b"])   # "a-b" — lista → string
"  hola  ".strip()     # "hola" — quita espacios de los bordes
s.replace("Hola", "Adiós")  # "Adiós mundo"
```

Los strings son **inmutables**: `s[0] = "X"` da error; siempre creas uno nuevo.

## 5. Listas (el "array" de Python)

```python
numeros = [3, 1, 4, 1, 5]
numeros.append(9)     # añade al final → [3, 1, 4, 1, 5, 9]
numeros[0]            # 3
numeros[-1]           # 9 — el último
len(numeros)          # 6
numeros[1:3]          # [1, 4] — slicing, igual que en strings
5 in numeros          # True
sorted(numeros)       # devuelve una NUEVA lista ordenada
numeros.sort()        # ordena la lista EN el sitio (no devuelve nada)
sum(numeros)          # suma
max(numeros)          # máximo
min(numeros)          # mínimo
```

## 6. Diccionarios (el "objeto"/"hashmap" de Python)

```python
persona = {"nombre": "Ana", "edad": 30}
persona["nombre"]            # "Ana"
persona["ciudad"] = "CDMX"   # añadir o modificar
persona.get("email")         # None si la clave no existe (NO da error)
persona.get("email", "n/a")  # "n/a" como valor por defecto
"edad" in persona            # True — busca en las CLAVES

for clave, valor in persona.items():
    print(clave, valor)
```

`.get(clave, defecto)` es oro en entrevistas: sirve para contar cosas sin
comprobar antes si la clave existe (lo verás en los ejercicios 3 y 7).

## 7. Tuplas y sets — en 4 líneas

```python
punto = (3, 5)          # tupla: como una lista pero INMUTABLE
unicos = {1, 2, 2, 3}   # set: sin duplicados → queda {1, 2, 3}
set([1, 2, 2, 3])       # convertir lista a set = quitar duplicados
3 in unicos             # True — búsqueda muy rápida
```

## 8. Condicionales

```python
edad = 20
if edad >= 18:
    print("adulto")
elif edad >= 13:        # "elif", no "else if"
    print("adolescente")
else:
    print("menor")

# Operadores lógicos: palabras, no símbolos
if edad > 5 and edad < 100:     # and  en vez de  &&
    print("edad razonable")
if not (edad == 30 or edad == 40):  # or / not  en vez de  || / !
    print("ni 30 ni 40")
```

## 9. Bucles

```python
frutas = ["manzana", "pera", "uva"]

for fruta in frutas:        # for-each directo: lo MÁS usado en Python
    print(fruta)

for i in range(5):          # 0 1 2 3 4 — como for(i=0; i<5; i++)
    print(i)

for i, fruta in enumerate(frutas):   # índice y valor a la vez
    print(i, fruta)                  # 0 manzana / 1 pera / 2 uva

n = 3
while n > 0:
    print(n)
    n -= 1                  # NO existe n-- ni n++
```

## 10. Funciones

```python
def saludar(nombre, saludo="Hola"):   # argumento con valor por defecto
    return f"{saludo}, {nombre}"

print(saludar("Ana"))             # "Hola, Ana"
print(saludar("Ana", "Buenas"))   # "Buenas, Ana"
```

Sin tipos, sin `function`, sin llaves: `def`, dos puntos, indentación.

## 11. List comprehensions — el "truco que impresiona"

Forma compacta de crear una lista a partir de otra:

```python
numeros = [1, 2, 3, 4, 5, 6]
dobles = [n * 2 for n in numeros]            # [2, 4, 6, 8, 10, 12]
pares = [n for n in numeros if n % 2 == 0]   # [2, 4, 6]

# La versión con bucle equivalente (100% válida también):
pares = []
for n in numeros:
    if n % 2 == 0:
        pares.append(n)
```

Si en la entrevista escribes primero el bucle y luego dices "esto también se
puede escribir como comprehension", sumas puntos.

## 12. Errores básicos

```python
try:
    x = int("no soy un número")
except ValueError:
    print("eso no era un número")
```

## 13. Trampas típicas viniendo de otro lenguaje

- **Nombres**: `snake_case` para variables y funciones (`mi_variable`, no `miVariable`).
- **`True` / `False` / `None`**: con mayúscula inicial.
- **`==` vs `is`**: `==` compara valores (úsalo casi siempre); `is` compara
  identidad de objeto. Excepción idiomática: `if x is None:`.
- **División**: `7 / 2` → `3.5` (siempre float). Entera: `7 // 2` → `3`.
  Potencia: `2 ** 10` → `1024`. Módulo: `7 % 2` → `1`.
- **No hay `++` ni `--`**: usa `n += 1` / `n -= 1`.
- **Copiar listas**: `b = a` NO copia, apunta a la misma lista. Copia real:
  `b = a[:]` o `b = list(a)`.

## 14. Tabla de equivalencias mentales

| En tu lenguaje (estilo C/JS) | En Python |
|---|---|
| `&&`  `\|\|`  `!` | `and`  `or`  `not` |
| `else if` | `elif` |
| `null` | `None` |
| `true` / `false` | `True` / `False` |
| `arr.length` | `len(lista)` |
| `console.log(x)` / `printf` | `print(x)` |
| `function f() { }` | `def f():` |
| `for (i = 0; i < n; i++)` | `for i in range(n):` |
| `` `hola ${x}` `` | `f"hola {x}"` |
| `x++` | `x += 1` |

---

**Siguiente paso:** abre la carpeta `ejercicios/` y empieza por
`01_fizzbuzz.py`. Cada archivo trae el enunciado y pruebas automáticas: corre
`python ejercicios/01_fizzbuzz.py` y sabrás al instante si tu solución es
correcta. Las soluciones comentadas están en `ejercicios/soluciones/` — míralas
solo después de intentarlo.
