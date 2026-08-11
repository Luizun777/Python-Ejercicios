# Chuleta de preguntas verbales — respuestas de entrevista

Respuestas cortas y honestas para las preguntas teóricas más comunes. No las
memorices palabra por palabra: entiende la idea y dila con tus palabras.

## Las 10 preguntas más probables

**¿Qué diferencia hay entre una lista y una tupla?**
La lista `[1, 2, 3]` es mutable: puedo añadir, quitar y modificar elementos.
La tupla `(1, 2, 3)` es inmutable: una vez creada no cambia. Uso tuplas para
datos fijos, como unas coordenadas.

**¿Qué es un diccionario?**
Una estructura de pares clave → valor, como un hashmap u objeto en otros
lenguajes: `{"nombre": "Ana", "edad": 30}`. El acceso por clave es muy rápido.

**¿Qué es `None`?**
La ausencia de valor — el equivalente a `null`. Idiomáticamente se comprueba
con `if x is None:`.

**¿Qué significa mutable e inmutable?**
Mutable = se puede modificar después de crearse (listas, diccionarios, sets).
Inmutable = no (strings, números, tuplas). Por eso `"hola".upper()` no cambia
el string original: devuelve uno nuevo.

**¿Qué es una list comprehension?**
Una forma compacta de crear una lista a partir de otra:
`[n * 2 for n in numeros if n > 0]`. Es equivalente a un bucle con `append`,
pero en una línea y más idiomático.

**¿Cómo manejas errores en Python?**
Con `try` / `except`, capturando la excepción específica:
`try: int(texto)` ... `except ValueError: ...`. Es el equivalente a try/catch.

**¿Qué diferencia hay entre `==` e `is`?**
`==` compara valores; `is` compara si son exactamente el mismo objeto en
memoria. En la práctica uso `==` casi siempre, e `is` solo para `None`.

**¿Qué es PEP 8?**
La guía de estilo oficial de Python: nombres en `snake_case`, indentación de
4 espacios, líneas no muy largas. Es la convención que sigue casi todo el mundo.

**¿Qué versión de Python usas?**
Python 3 (la 3.11 en mi máquina). Python 2 está descontinuado desde 2020.

**¿Python es de tipado estático o dinámico?**
Dinámico: no declaro tipos y una variable puede cambiar de tipo. Pero es de
tipado fuerte: `"1" + 1` da error, no concatena en silencio. Existen los type
hints (`def f(x: int) -> str:`) como anotación opcional.

## Si te preguntan algo que no sabes

No inventes. El entrevistador ya sabe que estás verde en Python — lo que evalúa
es cómo reaccionas. Frases que funcionan:

- "No lo he usado todavía en Python, pero en [tu lenguaje] se hace con X, así
  que imagino que el concepto es parecido."
- "Eso no lo sé de memoria — en el día a día lo consultaría en la
  documentación. ¿Te muestro cómo lo resolvería con lo que sí sé?"

## Durante el ejercicio práctico: los 4 hábitos que más puntúan

1. **Repite el enunciado** con tus palabras antes de escribir código y pregunta
   las dudas ("¿puede venir la lista vacía?", "¿importan las mayúsculas?").
2. **Piensa en voz alta.** Un entrevistador prefiere ver tu razonamiento
   imperfecto que un silencio de cinco minutos.
3. **Primero que funcione, luego bonito.** Resuelve con un bucle simple y al
   final comenta "esto se podría compactar con una comprehension".
4. **Prueba tu código a mano** con un ejemplo pequeño antes de dar por
   terminado ("si entra [1, 2, 2], vistos sería... y devolvería [2], correcto").
