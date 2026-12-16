# Contexto técnico para documentar la conversión MediumAI

Este archivo es la fuente de contexto para redactar las secciones del informe
correspondientes a la conversión de `MediumAI` desde C# / Windows Forms hacia
Python / Tkinter.

## Alcance exacto

La fuente es `Tic-Tac-Toe-Versión-IA-Debil/WinAppTicTacToe/WinAppTicTacToe`.
La versión convertida es `Tic-Tac-Toe-Versión-IA-Debil-PY`.

Archivos fuente principales:

- `MediumAIController.cs`: estado del juego, reglas, heurística y turnos de la IA.
- `frmTicTacToe.cs`: eventos de los nueve botones, reinicio y salida.
- `frmTicTacToe.Designer.cs`: controles de Windows Forms.
- `Program.cs`: inicio de la aplicación.

Archivos Python equivalentes:

- `medium_ai_controller.py`.
- `frm_tic_tac_toe.py`.
- `Program.py`.

## 2.4. Requisitos específicos por versión

Esta versión debe documentarse como `MediumAI` o `IA débil heurística`. No debe
describirse como `UnbeatableAI` ni como `MinMax`.

Requisitos específicos sugeridos:

| Código | Requisito | Prioridad |
|---|---|---|
| RIA-M-01 | La IA debe utilizar reglas heurísticas numéricas y no MinMax. | Alta |
| RIA-M-02 | `mArrayMoves` debe representar una casilla vacía con `0`, un movimiento del usuario con `1` y un movimiento de la IA con `3`. | Alta |
| RIA-M-03 | La IA debe comprobar primero si puede completar una línea, identificando la suma `3 + 3 + 0 = 6`. | Alta |
| RIA-M-04 | Si no puede ganar, la IA debe bloquear una línea del usuario, identificada por la suma `1 + 1 + 0 = 2`. | Alta |
| RIA-M-05 | La IA debe priorizar la casilla central, índice `4`, cuando está disponible. | Alta |
| RIA-M-06 | Las líneas deben evaluarse en el orden original: filas, columnas y diagonales. | Alta |
| RIA-M-07 | Si ninguna condición heurística se cumple, la IA debe elegir aleatoriamente una casilla vacía. | Media |
| RIA-M-08 | La IA debe comprobar el resultado después de cada movimiento y bloquear el tablero cuando la partida termine. | Alta |
| RIA-M-09 | El sistema debe permitir reiniciar la partida sin conservar movimientos anteriores. | Alta |

Nota: el código original no implementa una selección explícita de esquinas
como regla independiente ni utiliza una suma `5`. Esos elementos no deben
atribuirse a esta versión.

## 3. Modelo UML

El modelo debe corresponder a la implementación real y no al modelo genérico
de `UnbeatableAI` que aparece en otras partes del documento.

### Clases

- `frmTicTacToe`: ventana principal Tkinter. Crea la interfaz, conserva la
  lista de botones y envía los clics al controlador.
- `MediumAIController`: conserva el estado de la partida y ejecuta las reglas
  del juego y la heurística de la IA.
- `Player`: enumeración con `NonePlayer = 0`, `User = 1` y `NPC = 2`.
- `GameState`: enumeración con `GameOver = 0` y `Active = 1`.

### Atributos principales de `MediumAIController`

- `mCurrentPlayerFlag`: turno actual.
- `mMoveCount`: cantidad de movimientos realizados.
- `mCurrentGameState`: estado activo o terminado.
- `mBoardState`: nueve estados lógicos del tablero.
- `mArrayMoves`: nueve valores numéricos usados por la heurística.
- `WinningLines`: tres filas, tres columnas y dos diagonales.

### Métodos principales

`InitializeGameData`, `InitializeControls`, `EnableControls`,
`DisableControls`, `CheckWinner`, `FlagForPlayer`, `PlayUser`,
`ShowUserMove`, `GenerateRandomNPCMove`, `ShowNPCMove`,
`HeuristicNumericalMethod` y `PlayNPC`.

### Secuencia de una jugada

1. El jugador pulsa uno de los nueve botones.
2. `frmTicTacToe` llama a `PlayUser`.
3. `PlayUser` valida que la casilla esté vacía y que la partida esté activa.
4. `ShowUserMove` registra `X`, asigna `1` en `mArrayMoves` y aumenta el contador.
5. `CheckWinner` revisa las ocho líneas y el empate.
6. Si la partida continúa, `PlayNPC` ejecuta el movimiento de la IA.
7. La IA prioriza el centro; después usa `HeuristicNumericalMethod`.
8. `ShowNPCMove` registra `O`, asigna `3` y aumenta el contador.
9. `CheckWinner` vuelve a verificar victoria, empate o continuidad.

## 4.2. Metodología Scrum + XP: MediumAI

### Diseño

Se revisó el código C# existente para identificar la interfaz, el ciclo de
turnos, las estructuras de estado y la heurística. Se mantuvo la separación
entre la ventana (`frmTicTacToe`) y el controlador (`MediumAIController`).

### Desarrollo

La conversión fue directa de C# a Python. Los controles de Windows Forms se
reemplazaron por widgets equivalentes de Tkinter. `Button.Text` se adaptó a
`button.configure(text=...)` y `button.cget("text")`; `MessageBox.Show` se
adaptó a `messagebox.showinfo`; `Random.Next(0, 9)` se adaptó a
`random.randrange(0, 9)`.

La adaptación visual no altera el cálculo: solo cambia la tecnología de
interfaz y la sintaxis necesaria para ejecutar el mismo comportamiento en
Python.

### Prácticas XP

- Diseño simple: se conservó únicamente la estructura necesaria del juego.
- Desarrollo incremental: primero se creó la ventana, luego el tablero,
  después los turnos y finalmente la IA.
- Pruebas frecuentes: se verificó sintaxis, inicialización, heurística y
  ejecución de la aplicación después de cada ajuste.
- Refactorización controlada: se corrigió únicamente la diferencia técnica de
  Tkinter respecto a `GroupBox.Enabled`, habilitando o deshabilitando los
  botones contenidos en el `LabelFrame`.

## Pruebas específicas

| ID | Escenario | Resultado esperado |
|---|---|---|
| P-M-01 | Crear `MediumAIController`. | Tablero vacío, contador `0` y partida activa. |
| P-M-02 | Registrar una jugada del usuario. | Se coloca `X`, se guarda `1` y cambia el turno. |
| P-M-03 | Pulsar una casilla ocupada. | El movimiento se rechaza. |
| P-M-04 | IA con centro libre. | Selecciona el índice `4`. |
| P-M-05 | IA con dos movimientos propios en una línea. | Selecciona la casilla vacía de la línea mediante suma `6`. |
| P-M-06 | Usuario con dos movimientos en una línea. | La IA bloquea mediante suma `2`. |
| P-M-07 | Sin condición heurística. | La IA selecciona una casilla vacía aleatoria. |
| P-M-08 | Completar una línea. | Se muestra el ganador y se deshabilita el tablero. |
| P-M-09 | Completar nueve movimientos sin ganador. | Se muestra empate y se deshabilita el tablero. |
| P-M-10 | Reiniciar la partida. | Se limpian botones, arreglos, contador y estado. |
| P-M-11 | Compilar módulos Python. | No se presentan errores de sintaxis. |

## Relación con la sección 4.1 del informe

La sección 4.1 de `UnbeatableAI` pertenece al trabajo del otro integrante y
debe conservarse. No es necesario reemplazarla ni corregirla por el contenido
de `MediumAI`.

La sección 4.2 debe funcionar como una versión paralela, siguiendo la misma
estructura de presentación utilizada en 4.1:

1. Aplicación de la metodología Scrum + XP.
2. Producto Backlog.
3. Planificación de iteraciones.
4. Adaptación del código original.
5. Prácticas XP aplicadas.
6. Análisis del código de referencia.
7. Diseño del estado del juego.
8. Organización de la implementación.
9. Adaptación entre C# y Python.
10. Funcionamiento del algoritmo.
11. Pruebas.
12. Resultados de la adaptación.

La estructura, el estilo de las tablas, el tipo de diagramas y la forma de
explicar el proceso pueden reutilizarse como modelo. Lo que debe cambiarse es
el contenido técnico: nombres de clases, requisitos, reglas de decisión,
diagramas, casos de prueba y resultados deben corresponder a `MediumAI`.

## Correcciones necesarias dentro de la sección MediumAI

La plantilla contiene tres proyectos: `UnbeatableAI`, `MediumAI` y `MinMax`.
La sección 4.1 de `UnbeatableAI` se conserva como trabajo del compañero. La
sección 4.2 de `MediumAI` debe usarla como referencia de estructura, pero no se
debe copiar literalmente su contenido algorítmico.

También deben revisarse estas afirmaciones cuando aparezcan dentro de la
sección MediumAI:

- Cambiar `UnbeatableAI` por `MediumAI` o `IA débil heurística`.
- Eliminar referencias a `MinMax`, recursión, profundidad y función de utilidad.
- Eliminar la regla independiente de esquina si se afirma como parte del
  algoritmo original.
- Eliminar la supuesta suma `5`; la implementación utiliza las sumas `6` y `2`.
- No afirmar que la IA es invencible. La estrategia es heurística y puede
  perder dependiendo de la secuencia de movimientos.
- No afirmar que existe `test_minimax.py`; las pruebas deben corresponder a los
  archivos realmente existentes.

## Estrategia recomendada para completar el informe

Usar este archivo como fuente técnica local y redactar directamente en el
Google Doc la sección 4.2 y sus diagramas/tablas correspondientes, dejando
intacta la sección 4.1. Antes de incorporar métricas,
ejecutar mediciones separadas para C# y Python con los mismos vectores de
`mArrayMoves`; no reutilizar las métricas de UnbeatableAI.

## Fragmentos equivalentes de C# y Python

Estos fragmentos sirven como contexto específico para explicar que la
conversión conserva la lógica y solo adapta la sintaxis y la interfaz.

### Inicialización del estado

C# (`MediumAIController.cs`):

```csharp
mArrayMoves = new int[9];
for (int i = 0; i < mArrayMoves.Length; i++)
    mArrayMoves[i] = 0;
mBoardState = new Player[9];
mCurrentPlayerFlag = Player.User;
mMoveCount = 0;
mCurrentGameState = GameState.Active;
```

Python (`medium_ai_controller.py`):

```python
self.mArrayMoves = [0 for _ in range(9)]
self.mBoardState = [Player.NonePlayer for _ in range(9)]
self.mCurrentPlayerFlag = Player.User
self.mMoveCount = 0
self.mCurrentGameState = GameState.Active
```

### Registro del movimiento del usuario

C#:

```csharp
objectButton.Text = FlagForPlayer(Player.User);
mBoardState[objectButton.TabIndex] = Player.User;
mMoveCount++;
mCurrentPlayerFlag = Player.NPC;
mArrayMoves[objectButton.TabIndex] = 1;
```

Python:

```python
objectButton.configure(text=self.FlagForPlayer(Player.User))
index = objectButton._tictactoe_index
self.mBoardState[index] = Player.User
self.mMoveCount += 1
self.mCurrentPlayerFlag = Player.NPC
self.mArrayMoves[index] = 1
```

`TabIndex` se reemplaza por un atributo del botón porque Tkinter no dispone de
esa propiedad de Windows Forms. El índice lógico permanece igual.

### Validación del movimiento

C#:

```csharp
if (objectButton.Text == string.Empty &&
    mCurrentGameState == GameState.Active)
{
    if (mCurrentPlayerFlag == Player.User)
    {
        ShowUserMove(objectButton);
        mCurrentGameState = CheckWinner(listButtons, grbTicTacToe);
        return true;
    }
}
return false;
```

Python:

```python
if (objectButton.cget("text") == ""
        and self.mCurrentGameState == GameState.Active):
    if self.mCurrentPlayerFlag == Player.User:
        self.ShowUserMove(objectButton)
        self.mCurrentGameState = self.CheckWinner(
            listButtons, grbTicTacToe
        )
        return True
return False
```

### Heurística de victoria y bloqueo

C#:

```csharp
if (mArrayMoves[0] + mArrayMoves[1] + mArrayMoves[2] == 6)
{
    if (mArrayMoves[0] == 0) index = 0;
    else if (mArrayMoves[1] == 0) index = 1;
    else if (mArrayMoves[2] == 0) index = 2;
    return index;
}
else if (mArrayMoves[0] + mArrayMoves[1] + mArrayMoves[2] == 2)
{
    if (mArrayMoves[0] == 0) index = 0;
    else if (mArrayMoves[1] == 0) index = 1;
    else if (mArrayMoves[2] == 0) index = 2;
    return index;
}
```

Python equivalente:

```python
if self.mArrayMoves[0] + self.mArrayMoves[1] + self.mArrayMoves[2] == 6:
    if self.mArrayMoves[0] == 0: index = 0
    elif self.mArrayMoves[1] == 0: index = 1
    elif self.mArrayMoves[2] == 0: index = 2
    return index
elif self.mArrayMoves[0] + self.mArrayMoves[1] + self.mArrayMoves[2] == 2:
    if self.mArrayMoves[0] == 0: index = 0
    elif self.mArrayMoves[1] == 0: index = 1
    elif self.mArrayMoves[2] == 0: index = 2
    return index
```

La misma secuencia se conserva para las otras siete líneas. La suma `6` es
`3 + 3 + 0` y representa una victoria de la IA; la suma `2` es `1 + 1 + 0`
y representa un bloqueo al usuario.

### Movimiento de la IA

C#:

```csharp
if (mArrayMoves[4] == 0)
{
    index = CENTER_INDEX;
    ShowNPCMove(ListButtons, index);
    mCurrentGameState = CheckWinner(ListButtons, grbTicTacToe);
    return;
}
else
{
    index = HeuristicNumericalMethod(ListButtons);
    ShowNPCMove(ListButtons, index);
    mCurrentGameState = CheckWinner(ListButtons, grbTicTacToe);
    return;
}
```

Python:

```python
if self.mArrayMoves[4] == 0:
    index = self.CENTER_INDEX
    self.ShowNPCMove(ListButtons, index)
    self.mCurrentGameState = self.CheckWinner(
        ListButtons, grbTicTacToe
    )
    return
else:
    index = self.HeuristicNumericalMethod(ListButtons)
    self.ShowNPCMove(ListButtons, index)
    self.mCurrentGameState = self.CheckWinner(
        ListButtons, grbTicTacToe
    )
    return
```

### Equivalencias de interfaz

| C# / Windows Forms | Python / Tkinter |
|---|---|
| `Button.Text` | `button.cget("text")` / `button.configure(text=...)` |
| `Button.TabIndex` | `button._tictactoe_index` |
| `GroupBox.Enabled` | Estado individual de los botones del `LabelFrame` |
| `MessageBox.Show(...)` | `messagebox.showinfo(...)` |
| `Random.Next(0, 9)` | `random.randrange(0, 9)` |
| `button.Click` | `command=lambda current=index: ...` |
| `Application.Run(...)` | `mainloop()` |

Estos fragmentos deben usarse como evidencia de equivalencia, no como una
optimización o un algoritmo nuevo.
