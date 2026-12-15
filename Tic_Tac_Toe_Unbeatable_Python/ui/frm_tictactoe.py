"""Adaptación de frmTicTacToe a Python/Tkinter.

La clase conserva la organización del formulario original. La lógica de la
partida se mantiene en el controlador que será adaptado posteriormente.
"""

from __future__ import annotations

import tkinter as tk
from core.unbeatable_ai_controller import UnbeatableAIController
from .frm_tictactoe_designer import frmTicTacToeDesigner


class frmTicTacToe(tk.Tk, frmTicTacToeDesigner):
    """Formulario principal equivalente a frmTicTacToe de Windows Forms."""

    def __init__(self, UnbeatableAI=None) -> None:
        super().__init__()

        self.ListButtons: list[tk.Button] = []
        self.UnbeatableAI = (
            UnbeatableAI
            if UnbeatableAI is not None
            else UnbeatableAIController()
        )
        self.ControlPlayer = False
        self._character_image: tk.PhotoImage | None = None

        self.InitializeComponent()
        self.InsertDataList()
        self.InitializeGame()

    def InsertDataList(self) -> None:
        # Lista enlazada con 9 nodos (array dinámico de objetos).
        self.ListButtons.append(self.btnTicTacToe1)  # nodo 0
        self.ListButtons.append(self.btnTicTacToe2)  # nodo 1
        self.ListButtons.append(self.btnTicTacToe3)  # nodo 2
        self.ListButtons.append(self.btnTicTacToe4)  # nodo 3
        self.ListButtons.append(self.btnTicTacToe5)  # nodo 4
        self.ListButtons.append(self.btnTicTacToe6)  # nodo 5
        self.ListButtons.append(self.btnTicTacToe7)  # nodo 6
        self.ListButtons.append(self.btnTicTacToe8)  # nodo 7
        self.ListButtons.append(self.btnTicTacToe9)  # nodo 8

    def InitializeGame(self) -> None:
        self.UnbeatableAI.InitializeGameData()
        self.UnbeatableAI.InitializeControls(
            self.ListButtons,
            self.grbTicTacToe,
        )

    def btnTicTacToe1_Click(self) -> None:
        self.ControlPlayer = self.UnbeatableAI.PlayUser(
            self.btnTicTacToe1,
            self.ListButtons,
            self.grbTicTacToe,
        )
        if self.ControlPlayer is True:
            self.UnbeatableAI.PlayNPC(self.ListButtons, self.grbTicTacToe)

    def btnTicTacToe2_Click(self) -> None:
        self.ControlPlayer = self.UnbeatableAI.PlayUser(
            self.btnTicTacToe2,
            self.ListButtons,
            self.grbTicTacToe,
        )
        if self.ControlPlayer is True:
            self.UnbeatableAI.PlayNPC(self.ListButtons, self.grbTicTacToe)

    def btnTicTacToe3_Click(self) -> None:
        self.ControlPlayer = self.UnbeatableAI.PlayUser(
            self.btnTicTacToe3,
            self.ListButtons,
            self.grbTicTacToe,
        )
        if self.ControlPlayer is True:
            self.UnbeatableAI.PlayNPC(self.ListButtons, self.grbTicTacToe)

    def btnTicTacToe4_Click(self) -> None:
        self.ControlPlayer = self.UnbeatableAI.PlayUser(
            self.btnTicTacToe4,
            self.ListButtons,
            self.grbTicTacToe,
        )
        if self.ControlPlayer is True:
            self.UnbeatableAI.PlayNPC(self.ListButtons, self.grbTicTacToe)

    def btnTicTacToe5_Click(self) -> None:
        self.ControlPlayer = self.UnbeatableAI.PlayUser(
            self.btnTicTacToe5,
            self.ListButtons,
            self.grbTicTacToe,
        )
        if self.ControlPlayer is True:
            self.UnbeatableAI.PlayNPC(self.ListButtons, self.grbTicTacToe)

    def btnTicTacToe6_Click(self) -> None:
        self.ControlPlayer = self.UnbeatableAI.PlayUser(
            self.btnTicTacToe6,
            self.ListButtons,
            self.grbTicTacToe,
        )
        if self.ControlPlayer is True:
            self.UnbeatableAI.PlayNPC(self.ListButtons, self.grbTicTacToe)

    def btnTicTacToe7_Click(self) -> None:
        self.ControlPlayer = self.UnbeatableAI.PlayUser(
            self.btnTicTacToe7,
            self.ListButtons,
            self.grbTicTacToe,
        )
        if self.ControlPlayer is True:
            self.UnbeatableAI.PlayNPC(self.ListButtons, self.grbTicTacToe)

    def btnTicTacToe8_Click(self) -> None:
        self.ControlPlayer = self.UnbeatableAI.PlayUser(
            self.btnTicTacToe8,
            self.ListButtons,
            self.grbTicTacToe,
        )
        if self.ControlPlayer is True:
            self.UnbeatableAI.PlayNPC(self.ListButtons, self.grbTicTacToe)

    def btnTicTacToe9_Click(self) -> None:
        self.ControlPlayer = self.UnbeatableAI.PlayUser(
            self.btnTicTacToe9,
            self.ListButtons,
            self.grbTicTacToe,
        )
        if self.ControlPlayer is True:
            self.UnbeatableAI.PlayNPC(self.ListButtons, self.grbTicTacToe)

    def btnNew_Click(self) -> None:
        self.InitializeGame()

    def btnExit_Click(self) -> None:
        self.destroy()
