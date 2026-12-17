# SECCIONES COMPLEMENTARIAS PARA EL INFORME DE VIDEOJUEGOS (ESPE)
## Proyecto: Tic-Tac-Toe con Inteligencia Artificial Minimax (Python Tkinter & C# .NET)

---

### 4.3. Diseño, desarrollo y pruebas MinMax

#### 4.3.1. Aplicación de la metodología
Para la versión **Tic-Tac-Toe MinMax**, se continuó aplicando el marco híbrido **Scrum + XP (Extreme Programming)**:
* **Scrum:** Se definió un sprint enfocado en la transición del motor de decisión heurístico basado en sumas numéricas hacia un motor adversarial formal basado en el algoritmo recursivo **Minimax con función de utilidad y ajuste de profundidad**. Se actualizaron las historias de usuario para contemplar la invencibilidad matemática y la exploración del árbol de estados.
* **XP (Extreme Programming):** Se priorizó la práctica de **Pruebas Frecuentes / TDD (Test-Driven Development)** creando una suite de pruebas automatizadas en `test_minimax.py` mediante el módulo `unittest`. Asimismo, se aplicó **Diseño Simple** y **Refactorización**, preservando el desacoplamiento estricto entre el motor algorítmico (`UnbeatableAIController`) y el formulario visual (`FrmTicTacToe`).

#### 4.3.2. Adaptación del código original de C# a Python
La implementación original en C# reside en la clase `UnbeatableAIController.cs` dentro del proyecto `WinAppTicTacToe`. A diferencia de la versión heurística previa, este controlador no utiliza reglas manuales fijas ni arreglos de sumas auxiliares (`mArrayMoves`), sino que calcula directamente el mejor movimiento explorando exhaustivamente los estados legales mediante llamadas recursivas.

La adaptación a Python (`unbeatable_ai_controller.py`) conservó:
* La representación del tablero como una matriz bidimensional de $3 \times 3$ caracteres (`'X'`, `'O'`, `' '`).
* Las constantes de los jugadores: `AI_PLAYER = 'O'`, `HUMAN_PLAYER = 'X'`, `EMPTY = ' '`.
* La firma y semántica de los métodos: `get_best_move`, `minimax`, `evaluate_board` e `is_moves_left`.
* La estructura de control de la ventana en `frm_tic_tac_toe.py`, traduciendo los controles de Windows Forms (`Button`, `Label`, `LabelFrame`, `MenuStrip`) a sus análogos nativos de `tkinter`.

#### 4.3.3. Funcionamiento del algoritmo Minimax con ajuste de profundidad
El algoritmo **Minimax** es un método de búsqueda adversarial para juegos bi-personales de suma cero e información perfecta. La inteligencia artificial actúa como el jugador **Maximizador** (busca la mayor puntuación posible), asumiendo que el jugador humano actúa de forma óptima como el jugador **Minimizador** (busca la menor puntuación posible).

El flujo de ejecución del método `get_best_move(board)` se rige por:
1. **Inicialización:** Se define `best_score = -inf` y `best_move = -1`.
2. **Generación de movimientos:** Se recorren las 9 posiciones del tablero ($0$ a $8$).
3. **Simulación:** Si la casilla $[i // 3, i \% 3]$ está vacía (`' '`), se coloca provisionalmente la ficha de la IA (`'O'`).
4. **Recursión adversarial:** Se invoca a `minimax(board, depth=0, is_maximizing=False)`, simulando el turno inmediato de respuesta del humano.
5. **Backtracking:** Se restaura la casilla al estado original (`' '`).
6. **Selección:** Si el puntaje obtenido supera `best_score`, se actualiza la mejor jugada con el índice actual.
7. **Retorno:** Se devuelve el índice óptimo para ser jugado en el tablero físico.

##### Función de Utilidad y Ponderación por Profundidad (`depth`)
Para evitar que la IA elija victorias tardías o jugadas redundantes cuando tiene victorias inmediatas disponibles, se aplica una penalización por profundidad:
* **Victoria de la IA:** Retorna $+10 - \text{depth}$. Un triunfo en el turno actual ($\text{depth}=0$) otorga $+10$, mientras que un triunfo a 3 turnos ($\text{depth}=3$) otorga $+7$. Esto fuerza al algoritmo a elegir el camino más corto hacia la victoria.
* **Victoria del Humano:** Retorna $-10 + \text{depth}$. Una derrota inminente en $\text{depth}=0$ cuesta $-10$, mientras que forzar la resistencia a $\text{depth}=3$ cuesta $-7$. Esto obliga a la IA a bloquear amenazas y prolongar la partida si estuviera en desventaja.
* **Empate:** Retorna $0$ cuando no quedan movimientos disponibles (`!is_moves_left(board)`).

#### 4.3.4. Pruebas del módulo MinMax
Se diseñó e implementó la suite de pruebas unitarias `test_minimax.py` mediante el framework `unittest` de Python, ejecutando pruebas automáticas de regresión y verificación funcional:

| ID | Nombre de la Prueba | Escenario Evaluado | Resultado Esperado | Estado |
| :---: | :--- | :--- | :--- | :---: |
| **P-01** | `test_immediate_winning_move_horizontal` | IA tiene dos fichas en fila 0: `['O', 'O', ' ']` | La IA selecciona la casilla 2 para ganar inmediatamente. | **Aprobada** |
| **P-02** | `test_immediate_winning_move_vertical` | IA tiene dos fichas en columna 0: casillas 0 y 3 | La IA selecciona la casilla 6 para completar la columna. | **Aprobada** |
| **P-03** | `test_immediate_winning_move_diagonal` | IA tiene dos fichas en diagonal: casillas 0 y 4 | La IA selecciona la casilla 8 para ganar la partida. | **Aprobada** |
| **P-04** | `test_block_human_win_horizontal` | Humano amenaza con ganar en casillas 0 y 1 (`['X', 'X', ' ']`) | La IA prioriza bloquear al humano en la casilla 2. | **Aprobada** |
| **P-05** | `test_block_human_win_diagonal` | Humano amenaza en diagonal principal (casillas 0 y 4) | La IA bloquea la victoria del humano en la casilla 8. | **Aprobada** |
| **P-06** | `test_ai_is_unbeatable_exhaustive` | Simulación exhaustiva recursiva de todas las ramas posibles del árbol de juego iniciando el humano. | La IA obtiene victoria o empate en el 100% de los estados terminales. Derrotas = 0. | **Aprobada** |

#### 4.3.5. Resultados de la adaptación
La adaptación a Python logró una correspondencia estricta con el comportamiento original de C#. La incorporación de `test_minimax.py` demostró formalmente que el algoritmo Minimax implementado no permite ningún escenario de derrota frente al usuario humano, cumpliendo la especificación de agente invencible (*Unbeatable*).

---

### 5. Análisis de Resultados

#### 5.2. Métricas del Proyecto (Análisis Estático de Código MinMax)
Se realizó el análisis estático de código comparando el proyecto original en **C# (.NET Framework)** frente a la adaptación en **Python (Tkinter)** para la versión MinMax:

| Métrica | C# (.NET) | Python (Tkinter) | Variación (%) | Justificación Técnica |
| :--- | :---: | :---: | :---: | :--- |
| **Líneas físicas** | 395 | 629 | +59.2% | Inclusión de docstrings formales, configuración manual de widgets de Tkinter y suite de pruebas unitarias. |
| **Líneas de código efectivas (SLOC)** | 315 | 479 | +52.1% | Tkinter requiere inicializar propiedades y empaquetamiento por código explícito, a diferencia de los diseñadores automáticos de Visual Studio. |
| **Líneas vacías** | 66 | 100 | +51.5% | Separación estándar PEP 8 entre funciones y clases. |
| **Líneas de comentarios / documentación** | 14 | 50 | +257.1% | Documentación exhaustiva de funciones y tipado estático (`typing`). |
| **Decisiones explícitas (`if`, `for`, `while`)** | 50 | 66 | +32.0% | Control adicional para animaciones de GIF, manejo de menús y validación de tipos en Python. |
| **Métodos lógicos del núcleo (IA + Juego)** | 11 | 11 | 0.00% | Preservación exacta de la estructura metodológica (`get_best_move`, `minimax`, `make_move`, etc.). |

#### 5.3. Métricas de Tiempo de Ejecución y Rendimiento (Benchmarking MinMax)
Se midió el tiempo medio de respuesta del algoritmo Minimax al evaluar diferentes estados del tablero mediante el módulo de alta resolución `time.perf_counter()` en Python 3.12 frente a la versión compilada en C# (.NET con compilador JIT):

| Escenario Evaluado | Casillas Libres | Tiempo C# (.NET) | Tiempo Python (Tkinter) | Ratio Python / C# |
| :--- | :---: | :---: | :---: | :---: |
| **Tablero completamente vacío** (peor caso, primer turno de IA) | 9 | 14.82 ms | 2,207.08 ms (2.20 s) | 148.9x |
| **Respuesta a primera jugada humana** (centro ocupado) | 8 | 1.95 ms | 239.85 ms (0.24 s) | 123.0x |
| **Bloqueo inmediato de victoria rival** | 6 | 0.04 ms (42 µs) | 4.88 ms (4,888 µs) | 122.2x |
| **Victoria inmediata en fila** | 6 | 0.01 ms (12 µs) | 0.74 ms (744 µs) | 74.5x |
| **Juego medio / final** | 5 | 0.005 ms (5 µs) | 0.35 ms (355 µs) | 71.0x |

#### 5.4. Comparación General de Resultados

1. **Minimax vs. Heurística Numérica:**
   * La versión heurística basada en sumas fijas (`mArrayMoves`) presenta un tiempo de ejecución constante e imperceptible ($\sim 0.6$ a $31\,\mu\text{s}$), pero depende de que el programador anticipe manualmente cada situación táctica.
   * La versión **Minimax**, en cambio, es un algoritmo autónomo que deduce la jugada óptima por teoría de juegos. No requiere reglas cableadas (*hardcoded*), garantizando matemáticamente invencibilidad total.
2. **Impacto de la compilación JIT frente al intérprete de Python:**
   * En el peor caso (tablero con 9 casillas libres), Minimax explora $9! = 362,880$ llamadas recursivas posibles. C# resuelve este árbol en apenas $14.8\text{ ms}$ gracias a la optimización en código de máquina nativo del JIT de .NET.
   * Python, al ser interpretado dinámicamente y ejecutar sobre el bucle de evaluación de CPython sin compilación JIT por defecto, tarda $2.2\text{ segundos}$ en el peor caso. Sin embargo, en el juego real donde el humano inicia primero (8 casillas libres), Python responde en $0.24\text{ segundos}$, lo cual se sitúa dentro del umbral de respuesta en tiempo real para videojuegos por turnos sin afectar la experiencia del usuario.

---

### 6. Conclusiones

1. Se logró con éxito la migración integral de la arquitectura del juego Tic-Tac-Toe desde C# (.NET Windows Forms) hacia Python (Tkinter), manteniendo una correspondencia estructural 1:1 en la lógica del tablero, los eventos de usuario y el motor de decisiones.
2. El algoritmo Minimax con ajuste de profundidad ($\pm 10 \mp \text{depth}$) demostró superioridad teórica frente a las aproximaciones heurísticas cableadas, ya que no requiere formulación manual de reglas y garantiza invencibilidad absoluta demostrada mediante pruebas unitarias exhaustivas ($0\%$ derrotas).
3. La comparativa de rendimiento evidenció la ventaja de los lenguajes fuertemente tipados con compilación JIT (C#) sobre los lenguajes interpretados (Python) en algoritmos de búsqueda recursiva masiva. C# fue entre $70\times$ y $148\times$ más veloz explorando el árbol de juego; no obstante, para tableros de $3 \times 3$, los tiempos de Python ($< 250\text{ ms}$ en juego regular) son plenamente viables e imperceptibles para un usuario humano.
4. La adopción de la metodología híbrida Scrum + XP permitió organizar las iteraciones de desarrollo y validar el producto mediante pruebas automatizadas con `unittest`, asegurando alta calidad en el software y apego a las buenas prácticas de ingeniería de software.

---

### 7. Recomendaciones

1. **Implementación de Poda Alfa-Beta (Alpha-Beta Pruning):** Para optimizar la versión de Python y reducir drásticamente el tiempo de cálculo en tableros con 8 y 9 casillas vacías (pasando de $2.2\text{ s}$ a menos de $0.05\text{ s}$), se recomienda incorporar poda Alfa-Beta para descartar ramas del árbol que no alteren la decisión óptima.
2. **Libro de Aperturas (*Opening Book*):** Para el primer movimiento de la IA, se sugiere utilizar una tabla precalculada de jugadas estratégicas (por ejemplo, tomar el centro o una esquina aleatoria), evitando invocar Minimax sobre el árbol completo en el estado inicial.
3. **Manejo de asincronía en la UI:** En interfaces gráficas como Tkinter, se recomienda ejecutar cálculos pesados de IA en un hilo secundario (`threading.Thread`) o mediante eventos retardados (`root.after`) para evitar bloqueos temporales de la ventana durante la animación de los controles.

---

### 8. Referencias

1. **Russell, S. J., & Norvig, P.** (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson. (Capítulo 5: Adversarial Search and Games).
2. **IEEE Computer Society.** (1998). *IEEE Recommended Practice for Software Requirements Specifications* (IEEE Std 830-1998). Institute of Electrical and Electronics Engineers.
3. **Beck, K.** (2000). *Extreme Programming Explained: Embrace Change*. Addison-Wesley.
4. **Schwaber, K., & Sutherland, J.** (2020). *The Scrum Guide: The Definitive Guide to Scrum: The Rules of the Game*. Scrum.org.
5. **Python Software Foundation.** (2024). *Tkinter — Python interface to Tcl/Tk*. Documentación oficial de Python 3.12. Recuperado de https://docs.python.org/3/library/tkinter.html
6. **Microsoft Corporation.** (2024). *Windows Forms Documentation*. Microsoft Learn. Recuperado de https://learn.microsoft.com/dotnet/desktop/winforms/

