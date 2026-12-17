# Tic-Tac-Toe Game (Versión Minimax) - Python (Tkinter)

Este proyecto es la adaptación completa a **Python con Tkinter** de la aplicación de escritorio **Tic-Tac-Toe (.NET Windows Forms - Versión Minimax)** desarrollada para la asignatura de *Desarrollo de Videojuegos* en la **Universidad de las Fuerzas Armadas - ESPE**.

---

## 1. Estructura del Proyecto y Equivalencia C# (.NET) $\leftrightarrow$ Python

La arquitectura se ha mantenido fiel a la estructura original de C# en Windows Forms, respetando la separación entre la interfaz de usuario y el motor de inteligencia artificial:

| Archivo en C# (.NET Framework 4.7.2) | Archivo equivalente en Python (Tkinter) | Responsabilidad |
| :--- | :--- | :--- |
| `Program.cs` | `main.py` | Punto de entrada (`Main`), inicializa el bucle de eventos (`mainloop`). |
| `frmTicTacToe.cs` y `frmTicTacToe.Designer.cs` | `frm_tic_tac_toe.py` (`FrmTicTacToe`) | Capa de presentación gráfica: ventana, botones, menús, imagen de personaje y control de turnos. |
| `UnbeatableAIController.cs` | `unbeatable_ai_controller.py` (`UnbeatableAIController`) | Motor de IA: Implementación del algoritmo adversarial Minimax con penalización por profundidad. |
| `Resources/Images/*` | `resources/images/*` | Recursos gráficos (icono `.ico`, animación `pocoyo-bailando.gif`, fondos). |
| *(No existía en C#)* | `test_minimax.py` | Suite de pruebas unitarias automatizadas (prácticas XP) que verifican la invencibilidad del algoritmo. |

---

## 2. Equivalencias Métodos y Variables

### A. Controlador de IA (`UnbeatableAIController`)
| Método en C# | Método en Python | Descripción |
| :--- | :--- | :--- |
| `AI_PLAYER = 'O'` | `AI_PLAYER = 'O'` | Constante del jugador máquina (maximizador). |
| `HUMAN_PLAYER = 'X'` | `HUMAN_PLAYER = 'X'` | Constante del jugador humano (minimizador). |
| `EMPTY = ' '` | `EMPTY = ' '` | Constante de casilla desocupada. |
| `GetBestMove(char[,] board)` | `get_best_move(board)` | Evalúa todas las casillas libres y selecciona la de mayor puntaje Minimax. |
| `Minimax(board, depth, isMaximizing)` | `minimax(board, depth, is_maximizing)` | Búsqueda exhaustiva del árbol de estados con casos base ($+10-\text{depth}$, $-10+\text{depth}$, $0$). |
| `EvaluateBoard(board)` | `evaluate_board(board)` | Comprueba las 3 filas, 3 columnas y 2 diagonales del tablero. |
| `IsMovesLeft(board)` | `is_moves_left(board)` | Verifica si quedan casillas vacías en la matriz $3 \times 3$. |

### B. Formulario de Interfaz (`FrmTicTacToe`)
| Elemento / Método en C# | Equivalente en Python (Tkinter) |
| :--- | :--- |
| `Button[] buttons = new Button[9]` | `self.buttons: List[tk.Button]` |
| `char[,] board = new char[3, 3]` | `self.board: List[List[str]]` (matriz $3 \times 3$) |
| `InitializeGame()` | `initialize_game()` |
| `ResetBoard()` | `reset_board()` |
| `OnButtonClick(int index)` | `on_button_click(index)` |
| `MakeMove(int index, char player)` | `make_move(index, player)` |
| `AIMove()` | `ai_move()` |
| `CheckGameEnd()` | `check_game_end()` |
| `CheckWin(char player)` | `check_win(player)` |
| `IsBoardFull()` | `is_board_full()` |
| `btnNew_Click(sender, e)` | `btn_new_click()` |
| `btnExit_Click(sender, e)` | `btn_exit_click()` |
| `MessageBox.Show(...)` | `messagebox.showinfo(...)` |

---

## 3. Fundamento Matemático del Algoritmo Minimax

El algoritmo **Minimax** es una técnica de toma de decisiones en teoría de juegos para juegos bi-personales de suma cero e información perfecta:
1. **Maximizador (IA - 'O'):** Intenta maximizar la puntuación.
2. **Minimizador (Humano - 'X'):** Intenta minimizar la puntuación de la IA.
3. **Ponderación por Profundidad (`depth`):**
   * Cuando la IA gana: $\text{score} = +10 - \text{depth}$ (prefiere ganar en la menor cantidad de movimientos posible).
   * Cuando el humano amenaza ganar: $\text{score} = -10 + \text{depth}$ (la IA busca la jugada que más demore la derrota o la evite por completo).
   * En caso de empate: $\text{score} = 0$.

Gracias a esta ponderación y a la exploración exhaustiva, la IA es **matemáticamente invencible** (el mejor resultado posible que un humano puede obtener jugando perfectamente es el empate).

---

## 4. Requisitos e Instalación

* **Python 3.8 o superior**.
* Módulos estándar utilizados: `tkinter`, `unittest`, `os`, `sys`, `typing` (no requiere librerías externas ni `pip install`).

---

## 5. Ejecución del Proyecto

### Iniciar el Juego:
```bash
python main.py
```

### Ejecutar las Pruebas Unitarias Automatizadas:
```bash
python test_minimax.py
```
Las pruebas simulan todas las ramificaciones posibles de partidas para comprobar que la IA nunca pierde.

