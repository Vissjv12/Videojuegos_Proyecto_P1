# Tic-Tac-Toe Game (Versión Minimax) - Visual Basic .NET (Windows Forms)

Este proyecto es la adaptación a **Visual Basic .NET con Windows Forms** de la aplicación de escritorio **Tic-Tac-Toe (.NET Windows Forms - Versión Minimax)** desarrollada en C# para la asignatura de *Desarrollo de Videojuegos* en la **Universidad de las Fuerzas Armadas - ESPE**.

Usa el mismo framework que el original (**.NET Framework 4.7.2**) y la misma interfaz. El archivo de recursos `frmTicTacToe.resx` (icono y animación de Pocoyó) se copió sin cambios del proyecto C#.

---

## 1. Estructura del Proyecto y Equivalencia C# ↔ Python ↔ Visual Basic

```
VbAppTicTacToe_MinMax/
├── VbAppTicTacToe_MinMax.sln          Solución de Visual Studio (2 proyectos)
├── VbAppTicTacToe/                    Juego (aplicación Windows Forms)
│   ├── Program.vb
│   ├── frmTicTacToe.vb
│   ├── frmTicTacToe.Designer.vb
│   ├── frmTicTacToe.resx
│   ├── UnbeatableAIController.vb
│   ├── My Project/AssemblyInfo.vb
│   ├── Resources/Tic-Tac-Toe-Game.ico
│   └── VbAppTicTacToe.vbproj
└── VbAppTicTacToe.Tests/              Pruebas unitarias (aplicación de consola)
    ├── TestMinimax.vb
    └── VbAppTicTacToe.Tests.vbproj
```

| C# (.NET Framework 4.7.2) | Python (Tkinter) | Visual Basic .NET | Responsabilidad |
| :--- | :--- | :--- | :--- |
| `Program.cs` | `main.py` | `Program.vb` (`Module Program`) | Punto de entrada (`Sub Main`), inicia `Application.Run`. |
| `frmTicTacToe.cs` + `frmTicTacToe.Designer.cs` | `frm_tic_tac_toe.py` | `frmTicTacToe.vb` + `frmTicTacToe.Designer.vb` | Interfaz: ventana, botones, menús, imagen del personaje y control de turnos. |
| `UnbeatableAIController.cs` | `unbeatable_ai_controller.py` | `UnbeatableAIController.vb` | Motor de IA: algoritmo Minimax con penalización por profundidad. |
| `frmTicTacToe.resx` | `resources/images/*` | `frmTicTacToe.resx` (el mismo archivo) | Icono de la ventana y GIF animado `pocoyo-bailando.gif`. |
| `Properties/AssemblyInfo.cs` | — | `My Project/AssemblyInfo.vb` | Metadatos del ensamblado. |
| *(No existía en C#)* | `test_minimax.py` | `VbAppTicTacToe.Tests/TestMinimax.vb` | Pruebas unitarias (prácticas XP) que verifican que la IA es invencible. |

---

## 2. Equivalencias de Métodos y Variables

### A. Controlador de IA (`UnbeatableAIController`)
| C# | Python | Visual Basic | Descripción |
| :--- | :--- | :--- | :--- |
| `const char AI_PLAYER = 'O'` | `AI_PLAYER = 'O'` | `Const AI_PLAYER As Char = "O"c` | Jugador máquina (maximizador). |
| `const char HUMAN_PLAYER = 'X'` | `HUMAN_PLAYER = 'X'` | `Const HUMAN_PLAYER As Char = "X"c` | Jugador humano (minimizador). |
| `const char EMPTY = ' '` | `EMPTY = ' '` | `Const EMPTY As Char = " "c` | Casilla vacía. |
| `GetBestMove(char[,] board)` | `get_best_move(board)` | `GetBestMove(board As Char(,)) As Integer` | Elige la casilla con mayor puntaje Minimax. |
| `Minimax(board, depth, isMaximizing)` | `minimax(board, depth, is_maximizing)` | `Minimax(board, depth, isMaximizing) As Integer` | Búsqueda exhaustiva del árbol de jugadas. |
| `EvaluateBoard(board)` | `evaluate_board(board)` | `EvaluateBoard(board) As Integer` | Revisa 3 filas, 3 columnas y 2 diagonales. |
| `IsMovesLeft(board)` | `is_moves_left(board)` | `IsMovesLeft(board) As Boolean` | Indica si quedan casillas vacías. |

> `EvaluateBoard` e `IsMovesLeft` son `Private` en C#. En VB son `Public` para que las pruebas puedan usarlos, igual que en Python.

### B. Formulario (`frmTicTacToe`)
| C# | Python | Visual Basic |
| :--- | :--- | :--- |
| `Button[] buttons = new Button[9]` | `self.buttons` | `Private ReadOnly buttons(8) As Button` |
| `char[,] board = new char[3, 3]` | `self.board` | `Private ReadOnly board(2, 2) As Char` |
| `InitializeGame()` | `initialize_game()` | `InitializeGame()` |
| `ResetBoard()` | `reset_board()` | `ResetBoard()` |
| `OnButtonClick(int index)` | `on_button_click(index)` | `OnButtonClick(index As Integer)` |
| `MakeMove(int index, char player)` | `make_move(index, player)` | `MakeMove(index As Integer, player As Char)` |
| `AIMove()` | `ai_move()` | `AIMove()` |
| `CheckGameEnd()` | `check_game_end()` | `CheckGameEnd() As Boolean` |
| `CheckWin(char player)` | `check_win(player)` | `CheckWin(player As Char) As Boolean` |
| `IsBoardFull()` | `is_board_full()` | `IsBoardFull() As Boolean` |
| `btnNew_Click` / `btnExit_Click` | `btn_new_click()` / `btn_exit_click()` | `btnNew_Click` / `btnExit_Click` (con `Handles`) |
| `MessageBox.Show(...)` | `messagebox.showinfo(...)` | `MessageBox.Show(...)` |

### C. Diferencias de sintaxis entre C# y VB
| Concepto | C# | Visual Basic |
| :--- | :--- | :--- |
| Tamaño de arreglos | `new char[3, 3]` (cantidad de elementos) | `board(2, 2)` (**índice superior**) |
| División entera | `i / 3` | `i \ 3` |
| Módulo | `i % 3` | `i Mod 3` |
| Literal de carácter | `'X'` | `"X"c` |
| Conectar eventos | `btn.Click += new EventHandler(...)` | `Friend WithEvents btn` + `Handles btn.Click` |
| Evento con lambda | `buttons[i].Click += (s, e) => OnButtonClick(index);` | `AddHandler buttons(i).Click, Sub(s, e) OnButtonClick(index)` |
| Operadores lógicos | `&&`, `\|\|`, `!` | `AndAlso`, `OrElse`, `Not` |

---

## 3. Funcionalidades añadidas (igual que en la versión Python)

El proyecto C# original tenía los menús dibujados pero sin programar. Igual que en Python, en esta versión funcionan:

* **Archivo → Nuevo** (también con `Ctrl+N`) y **Archivo → Salir**.
* **Ayuda → Acerca de...** y **Ayuda → Contenido** (reglas del juego).
* **Ver → Puntajes**: victorias del jugador, victorias de la IA y empates de la sesión.
* **Ver → Resetear puntajes**.
* **Colores de las fichas**: azul para `X` (humano) y rojo para `O` (IA). Para que se vea el color, los botones ocupados no se deshabilitan, porque Windows Forms pinta en gris el texto de un botón deshabilitado. Una casilla ocupada no responde a los clics porque `OnButtonClick` revisa el tablero primero.
* **Pausa de 180 ms** antes de que juegue la IA (con un `Timer`, `tmrAIMove`), para que la jugada se sienta más natural.

---

## 4. Fundamento del Algoritmo Minimax

1. **Maximizador (IA - 'O'):** intenta obtener el puntaje más alto.
2. **Minimizador (Humano - 'X'):** intenta que la IA obtenga el puntaje más bajo.
3. **Ponderación por profundidad (`depth`):**
   * La IA gana: `score = +10 - depth` (prefiere ganar en menos jugadas).
   * El humano gana: `score = -10 + depth` (la IA prefiere retrasar la derrota o evitarla).
   * Empate: `score = 0`.

Como recorre todo el árbol de jugadas, la IA es **invencible**: lo mejor que puede conseguir un humano que juega perfecto es empatar.

---

## 5. Requisitos

* **Windows** con **.NET Framework 4.7.2** o superior.
* **Visual Studio 2017 o posterior** con la carga de trabajo *Desarrollo de escritorio de .NET* (incluye Visual Basic).

---

## 6. Ejecución del Proyecto

### Desde Visual Studio
1. Abrir `VbAppTicTacToe_MinMax.sln`.
2. Clic derecho en **VbAppTicTacToe** → *Establecer como proyecto de inicio*.
3. Pulsar **F5**.

### Desde la línea de comandos (PowerShell)
```powershell
& "C:\Program Files\Microsoft Visual Studio\18\Community\MSBuild\Current\Bin\MSBuild.exe" VbAppTicTacToe_MinMax.sln -p:Configuration=Debug
```
```powershell
.\VbAppTicTacToe\bin\Debug\VbAppTicTacToe.exe
```

### Ejecutar las pruebas unitarias
```powershell
.\VbAppTicTacToe.Tests\bin\Debug\VbAppTicTacToe.Tests.exe
```
La prueba exhaustiva simula todas las partidas posibles y comprueba que la IA nunca pierde. Si todas las pruebas pasan, el programa termina con código 0.
