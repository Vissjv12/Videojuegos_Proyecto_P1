"""
Módulo: main.py
---------------
Punto de entrada principal de la aplicación Tic-Tac-Toe en Python.
Equivalente a Program.cs en C# (.NET).
"""

import sys
from frm_tic_tac_toe import FrmTicTacToe


def main() -> None:
    """Instancia y ejecuta el bucle de eventos de la ventana principal."""
    app = FrmTicTacToe()
    app.mainloop()


if __name__ == "__main__":
    main()

