# Python Ejercicios — repaso exprés para entrevistas

Kit de estudio para repasar Python rápido antes de una entrevista, pensado
para alguien que **ya programa en otro lenguaje** pero no domina Python —
o que sabe que le pueden poner un ejercicio de lógica básica aunque el
puesto no sea de Python.

## Contenido

| Archivo / carpeta | Qué es |
|---|---|
| [`guia-rapida.md`](guia-rapida.md) | Sintaxis de Python mapeada desde lenguajes estilo C/JS |
| [`chuleta-verbal.md`](chuleta-verbal.md) | Respuestas cortas a las preguntas teóricas más típicas |
| [`ejercicios/`](ejercicios/) | 8 ejercicios clásicos de entrevista (nivel básico) |
| [`simulacro-avanzado/`](simulacro-avanzado/) | 10 ejercicios de nivel intermedio |

Cada ejercicio trae el enunciado en comentarios (con casos borde
explícitos) y pruebas con `assert` al final — ejecuta el archivo y un
✅ te confirma si tu solución es correcta. Las soluciones comentadas
están en la carpeta `soluciones/` de cada bloque.

```bash
python ejercicios/01_fizzbuzz.py
```

## Usar esto con Claude Code

Este repo trae un [`CLAUDE.md`](CLAUDE.md) con contexto pre-cargado.
Clona el repo, abre Claude Code dentro, y puedes pedir directamente cosas
como "genérame 5 ejercicios más de este estilo" o "hazme un simulacro de
entrevista" sin tener que explicar de nuevo para qué es esto.
