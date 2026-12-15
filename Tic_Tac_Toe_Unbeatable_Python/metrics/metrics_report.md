# Métricas comparativas del controlador UnbeatableAI

## Alcance

La comparación se realizó sobre el controlador de IA, no sobre la solución completa. Se comparó el archivo C# original con su adaptación Python equivalente:

- C#: `D:\ESPE\Videojuegos\P1PROYECTO\Tic-Tac-Toe-Game-Windows-Professor\Tic-Tac-Toe-Versión-IA-Fuerte\WinAppTicTacToe\WinAppTicTacToe\UnbeatableAIController.cs`
- Python: `D:\ESPE\Videojuegos\P1PROYECTO\Tic-Tac-Toe-Game-Windows-Professor\Tic-Tac-Toe-Versión-IA-Fuerte\Tic_Tac_Toe_Unbeatable_Python\core\unbeatable_ai_controller.py`

La interfaz, el estado del tablero, los valores 0/1/3, las líneas ganadoras y la cadena de decisiones heurísticas se mantuvieron como elementos equivalentes.

## Análisis 1: métricas estáticas

Se contaron líneas físicas, líneas de código, líneas vacías, líneas de comentario, definiciones de métodos y palabras clave de decisión. Las líneas de comentario son las líneas cuyo primer contenido es un comentario; no se consideraron comentarios en línea ni cadenas de documentación como comentarios.

| Métrica | C# | Python | Variación Python frente a C# |
|---|---:|---:|---:|
| Líneas físicas | 539 | 572 | +6.12% |
| Líneas de código | 417 | 492 | +17.99% |
| Líneas vacías | 39 | 54 | — |
| Líneas de comentario | 83 | 26 | — |
| Definiciones de métodos | 13 | 21 | — |
| Métodos lógicos del controlador | 13 | 13 | 0.00% |
| Decisiones explícitas (`if`, `for`, `while`, etc.) | 97 | 99 | +2.06% |

Interpretación: la adaptación conserva los 13 métodos lógicos del controlador. El aumento de líneas Python se explica principalmente por la traducción de bloques, llamadas equivalentes de Tkinter y formato legible; no representa por sí mismo una modificación del modelo matemático.

## Análisis 2: tiempo de decisión heurística

Se ejecutó `HeuristicNumericalMethod` 50,000 veces por escenario después de 1,000 iteraciones de calentamiento. Se usaron los mismos vectores `mArrayMoves` en ambos lenguajes. La medición no incluye la creación de ventanas, botones ni cuadros de diálogo.

| Escenario | Python (µs) | C# (µs) | Python/C# |
|---|---:|---:|---:|
| NPC gana en fila | 0.608 | 0.594 | 1.02x |
| NPC bloquea al usuario | 1.745 | 0.061 | 28.83x |
| Decision con respaldo aleatorio | 31.095 | 0.486 | 63.95x |

La ejecución C# se realizó con un proyecto auxiliar que enlaza el archivo original y crea un delegado una sola vez; así se evita medir reflexión en cada llamada. El resultado representa el tiempo de la función heurística bajo este equipo y esta versión del runtime, no una propiedad universal del lenguaje.

## Archivos de evidencia

- `static_metrics.csv`: datos tabulares del análisis estático.
- `static_metrics.svg`: gráfica comparativa estática.
- `dynamic_python.csv`: ejecución Python.
- `dynamic_csharp.csv`: ejecución C# del arnés auxiliar.
- `dynamic_metrics.svg`: gráfica comparativa de tiempo.
- `measure_metrics.py`: script reproducible de medición y generación de gráficas.
- `csharp_benchmark/`: proyecto auxiliar que enlaza el C# original sin modificarlo.

Para una comparación del sistema completo deben añadirse posteriormente las métricas de la interfaz, el ejecutable compilado, memoria durante una partida y resultados de pruebas funcionales. Esas métricas no deben mezclarse con el tiempo aislado de la heurística.
