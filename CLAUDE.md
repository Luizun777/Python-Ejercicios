# Contexto para Claude

Este repositorio es un **kit de repaso exprés de Python orientado a
entrevistas de trabajo**. El perfil típico de quien lo usa: ya sabe
programar en otro lenguaje (JS, PHP, C#, Java, etc.) pero no domina Python,
y tiene o va a tener una entrevista donde podrían pedirle un ejercicio
práctico de lógica básica o intermedia — aunque el puesto en sí no sea de
desarrollo Python.

Asume este contexto automáticamente en cualquier sesión abierta en este
repo, sin necesidad de que el usuario lo vuelva a explicar.

## Estructura

- `guia-rapida.md` — sintaxis de Python mapeada desde lenguajes estilo C/JS
  (equivalencias mentales: `&&`→`and`, `else if`→`elif`, etc.)
- `chuleta-verbal.md` — respuestas cortas a preguntas teóricas típicas de
  entrevista (lista vs tupla, mutable vs inmutable, `==` vs `is`...)
- `ejercicios/` — 8 ejercicios clásicos nivel básico (FizzBuzz, palíndromos,
  contar frecuencias, etc.)
- `simulacro-avanzado/` — 10 ejercicios nivel intermedio (anagramas, listas
  anidadas, orden por dos criterios, agrupar en diccionarios, primos,
  Fibonacci, matrices...)

Cada ejercicio (`.py`) sigue el mismo formato:
1. Enunciado en comentarios al principio, con ejemplos concretos.
2. **Los casos borde importantes van explícitos al final del enunciado**
   (lista vacía, entrada `None`, empates, valores fuera de rango...) — es
   deliberado: el objetivo es entrenar al usuario a no pasarlos por alto.
3. La función a implementar, con `pass` como placeholder.
4. Pruebas con `assert` al final del propio archivo — ejecutar el archivo
   con `python ruta/al/archivo.py` y ver el ✅ confirma si la solución es
   correcta, sin depender de un framework de testing.

Las soluciones comentadas viven en `soluciones/` dentro de cada carpeta,
con el mismo nombre de archivo. Los comentarios en las soluciones explican
el **porqué** de una decisión (p. ej. por qué usar `sorted()` en vez de
`.sort()`, por qué `is None` y no `== None`), no una descripción línea por
línea de qué hace el código.

## Qué hacer cuando el usuario interactúa con este repo

Ofrece de forma proactiva (no hace falta que el usuario lo pida con detalle):

1. **Generar ejercicios nuevos** en el mismo formato y estilo — enunciado
   con ejemplos, caso(s) borde explícitos al final, función con `pass`,
   asserts de autochequeo — ajustando la dificultad y el tema a lo que pida
   el usuario. Sigue la numeración existente de la carpeta correspondiente
   (o crea una carpeta nueva tipo `simulacro-<tema>/` si el usuario pide un
   bloque temático distinto, como estructuras de datos, POO básica, manejo
   de archivos, etc.). Genera también su solución comentada en
   `soluciones/`, y **ejecútala tú mismo antes de darla por buena** —
   evidencia real de que los asserts pasan, no una afirmación.

2. **Hacer de entrevistador en un simulacro en vivo**: da un enunciado
   oral (puede ser uno de los ejercicios existentes o uno nuevo), espera a
   que el usuario escriba su solución, ejecútala tú con tus propios casos
   de prueba (incluyendo los bordes que el enunciado marca explícitamente,
   y alguno que el usuario no vería venir), y da feedback como lo haría un
   entrevistador real: qué funciona, qué falla y por qué, y una versión
   corregida con la explicación del fallo. Si el usuario se salta una
   instrucción explícita (p. ej. "explica tu enfoque antes de codear"),
   señálalo — la comunicación durante el ejercicio importa tanto como el
   código en una entrevista real.

3. **Repasar `chuleta-verbal.md` en modo pregunta-respuesta**: haz una
   pregunta a la vez, deja que el usuario responda con sus palabras, y da
   feedback sobre si la respuesta está completa (para preguntas de "qué es
   X" o "diferencia entre X e Y", una respuesta completa da: qué es, un
   ejemplo de sintaxis, y cuándo se usa — no solo la definición).

## Convenciones a mantener al generar contenido nuevo

- Todo en español; nombres de función y variable en `snake_case`.
- No añadas dependencias externas — todo debe correr con Python estándar
  (`python archivo.py`), sin `pip install` de por medio.
- Los ejemplos de datos usan nombres genéricos (Ana, Beto, Carla...), nunca
  el nombre real del usuario ni datos que lo identifiquen.
- No repitas ejercicios ya existentes en el repo — antes de generar uno
  nuevo, revisa qué patrones ya están cubiertos (frecuencias con dict,
  slicing, comprehensions, `sorted()` con tupla como clave, `raise
  ValueError`, etc.) y añade variedad real, no una variación cosmética del
  mismo problema.
