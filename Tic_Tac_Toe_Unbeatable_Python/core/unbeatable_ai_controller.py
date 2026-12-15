"""Adaptación de UnbeatableAIController a Python/Tkinter.

Esta primera etapa contiene el estado del juego, los controles y el manejo de
la jugada del usuario. La estrategia de movimiento de la IA se incorporará
posteriormente conservando el bloque PlayNPC original.
"""

from __future__ import annotations

from enum import IntEnum
import random
import tkinter as tk
from tkinter import messagebox


# region Project Enumerations

class Player(IntEnum):
    """Enumeration representing the gamer and the NPC."""

    None_ = 0  # Represents an empty cell. Python reserves the word None.
    User = 1  # Represents the user's move (X)
    NPC = 2   # Represents the NPC's move (O)


class GameState(IntEnum):
    """Enumeration representing the state of the game."""

    GameOver = 0  # Represents the end of the game
    Active = 1    # Represents the continuity of the game


# endregion


class UnbeatableAIController:
    # region Class Members

    # Member Data (Class Attributes).
    mCurrentPlayerFlag: Player
    mMoveCount: int
    mCurrentGameState: GameState
    mBoardState: list[Player]
    mHeuristicSum: int
    mArrayMoves: list[int]

    # Define constants for cell indices for better readability (used in PlayNPC)
    CENTER_INDEX = 4
    CORNER_INDICES = [0, 2, 6, 8]
    SIDE_INDICES = [1, 3, 5, 7]

    # Define all possible winning lines
    WinningLines = [
        # Rows
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        # Columns
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        # Diagonals
        [0, 4, 8],
        [2, 4, 6],
    ]

    # endregion

    # region Properties

    @property
    def Flag(self) -> str:
        # Convert enum to string for UI
        return "X" if self.mCurrentPlayerFlag == Player.User else "O"

    @Flag.setter
    def Flag(self, value: str) -> None:
        self.mCurrentPlayerFlag = Player.User if value == "X" else Player.NPC

    @property
    def MoveNumber(self) -> int:
        return self.mMoveCount

    @MoveNumber.setter
    def MoveNumber(self, value: int) -> None:
        self.mMoveCount = value

    @property
    def GameControl(self) -> GameState:
        return self.mCurrentGameState

    @GameControl.setter
    def GameControl(self, value: GameState) -> None:
        self.mCurrentGameState = value

    @property
    def ArrayMoves(self) -> list[Player]:
        # Expose as Player[] instead of int[]
        return self.mBoardState

    @ArrayMoves.setter
    def ArrayMoves(self, value: list[Player]) -> None:
        self.mBoardState = value

    # endregion

    # region Constructors of the class

    def __init__(self) -> None:
        # Parameterless constructor.
        self.InitializeGameData()  # Use a single initialization method

    # endregion

    # region Game Control Methods

    def InitializeGameData(self) -> None:
        """Initializes/resets all game data to a starting state."""
        self.mArrayMoves = [0 for _ in range(9)]
        self.mBoardState = [Player.None_ for _ in range(9)]
        self.mCurrentPlayerFlag = Player.User  # User (X) starts first
        self.mMoveCount = 0
        self.mCurrentGameState = GameState.Active
        self.mHeuristicSum = 0

    def InitializeControls(
        self,
        listButtons: list[tk.Button],
        grbTicTacToe: tk.LabelFrame,
    ) -> None:
        """Clears the board text and enables the game board controls."""
        for button in listButtons:
            button.config(text="")
        self.EnableControls(grbTicTacToe)

    def DisableControls(self, grbTicTacToe: tk.LabelFrame) -> None:
        """Disables the game board controls."""
        for button in grbTicTacToe.winfo_children():
            button.config(state=tk.DISABLED)

    def EnableControls(self, grbTicTacToe: tk.LabelFrame) -> None:
        """Enables the game board controls."""
        for button in grbTicTacToe.winfo_children():
            button.config(state=tk.NORMAL)

    def CheckWinner(
        self,
        listButtons: list[tk.Button],
        grbTicTacToe: tk.LabelFrame,
    ) -> GameState:
        """Checks if there is a winner or a draw and updates game state."""
        for line in self.WinningLines:
            # Get the states of the three cells in the current line
            cell1 = self.mBoardState[line[0]]
            cell2 = self.mBoardState[line[1]]
            cell3 = self.mBoardState[line[2]]

            # If all three cells in the line are the same AND not empty
            if (
                cell1 != Player.None_
                and cell1 == cell2
                and cell2 == cell3
            ):
                messagebox.showinfo(
                    "Resultado",
                    f"¡Ganó {self.FlagForPlayer(cell1)}!",
                )
                self.DisableControls(grbTicTacToe)
                return GameState.GameOver

        # Check for Draw (if all cells are filled and no winner)
        if self.mMoveCount == 9:  # If 9 moves have been made, the board is full
            messagebox.showinfo("Resultado", "¡Empate!")
            self.DisableControls(grbTicTacToe)
            return GameState.GameOver

        # Game is still active
        return GameState.Active

    def FlagForPlayer(self, player: Player) -> str:
        """Helper to convert Player enum to the corresponding string."""
        return "X" if player == Player.User else "O"

    # endregion

    # region Move Handling Methods

    def ShowUserMove(self, objectButton: tk.Button) -> None:
        """Displays the user's move and updates the game state."""
        objectButton.config(text=self.FlagForPlayer(Player.User))
        self.mBoardState[objectButton.TabIndex] = Player.User
        self.mMoveCount += 1
        self.mCurrentPlayerFlag = Player.NPC
        self.mArrayMoves[objectButton.TabIndex] = 1

    def PlayUser(
        self,
        objectButton: tk.Button,
        listButtons: list[tk.Button],
        grbTicTacToe: tk.LabelFrame,
    ) -> bool:
        """Allows the user to make a move."""
        # Only allow move if the button is empty and game is active
        if (
            objectButton.cget("text") == ""
            and self.mCurrentGameState == GameState.Active
        ):
            if self.mCurrentPlayerFlag == Player.User:
                self.ShowUserMove(objectButton)
                self.mCurrentGameState = self.CheckWinner(
                    listButtons,
                    grbTicTacToe,
                )
                return True
        return False

    def GenerateRandomNPCMove(self, ListButtons: list[tk.Button]) -> int:
        """Generates a random move from all available empty cells."""
        index = 0
        RandomNumber = random.Random()

        while True:
            index = RandomNumber.randrange(0, 9)
            if self.mArrayMoves[index] == 0 and index < len(self.mArrayMoves):
                return index

    def ShowNPCMove(self, listButtons: list[tk.Button], index: int) -> None:
        """Displays the NPC's move on the UI and updates the game state."""
        listButtons[index].config(text=self.FlagForPlayer(Player.NPC))
        self.mBoardState[index] = Player.NPC
        self.mMoveCount += 1
        self.mCurrentPlayerFlag = Player.User
        self.mArrayMoves[index] = 3

    def HeuristicNumericalMethod(self, ListButtons: list[tk.Button]) -> int:
        """Implements the original heuristic numerical method."""
        index = 0
        if self.mArrayMoves[0] + self.mArrayMoves[1] + self.mArrayMoves[2] == 6:
            if self.mArrayMoves[0] == 0:
                index = 0
            elif self.mArrayMoves[1] == 0:
                index = 1
            elif self.mArrayMoves[2] == 0:
                index = 2
            self.mHeuristicSum = (
                self.mArrayMoves[0]
                + self.mArrayMoves[1]
                + self.mArrayMoves[2]
            )
            return index
        elif self.mArrayMoves[3] + self.mArrayMoves[4] + self.mArrayMoves[5] == 6:
            if self.mArrayMoves[3] == 0:
                index = 3
            elif self.mArrayMoves[4] == 0:
                index = 4
            elif self.mArrayMoves[5] == 0:
                index = 5
            self.mHeuristicSum = (
                self.mArrayMoves[3]
                + self.mArrayMoves[4]
                + self.mArrayMoves[5]
            )
            return index
        elif self.mArrayMoves[6] + self.mArrayMoves[7] + self.mArrayMoves[8] == 6:
            if self.mArrayMoves[6] == 0:
                index = 6
            elif self.mArrayMoves[7] == 0:
                index = 7
            elif self.mArrayMoves[8] == 0:
                index = 8
            self.mHeuristicSum = (
                self.mArrayMoves[6]
                + self.mArrayMoves[7]
                + self.mArrayMoves[8]
            )
            return index
        elif self.mArrayMoves[0] + self.mArrayMoves[3] + self.mArrayMoves[6] == 6:
            if self.mArrayMoves[0] == 0:
                index = 0
            elif self.mArrayMoves[3] == 0:
                index = 3
            elif self.mArrayMoves[6] == 0:
                index = 6
            self.mHeuristicSum = (
                self.mArrayMoves[0]
                + self.mArrayMoves[3]
                + self.mArrayMoves[6]
            )
            return index
        elif self.mArrayMoves[1] + self.mArrayMoves[4] + self.mArrayMoves[7] == 6:
            if self.mArrayMoves[1] == 0:
                index = 1
            elif self.mArrayMoves[4] == 0:
                index = 4
            elif self.mArrayMoves[7] == 0:
                index = 7
            self.mHeuristicSum = (
                self.mArrayMoves[1]
                + self.mArrayMoves[4]
                + self.mArrayMoves[7]
            )
            return index
        elif self.mArrayMoves[2] + self.mArrayMoves[5] + self.mArrayMoves[8] == 6:
            if self.mArrayMoves[2] == 0:
                index = 2
            elif self.mArrayMoves[5] == 0:
                index = 5
            elif self.mArrayMoves[8] == 0:
                index = 8
            self.mHeuristicSum = (
                self.mArrayMoves[2]
                + self.mArrayMoves[5]
                + self.mArrayMoves[8]
            )
            return index
        elif self.mArrayMoves[0] + self.mArrayMoves[4] + self.mArrayMoves[8] == 6:
            if self.mArrayMoves[0] == 0:
                index = 0
            elif self.mArrayMoves[4] == 0:
                index = 4
            elif self.mArrayMoves[8] == 0:
                index = 8
            self.mHeuristicSum = (
                self.mArrayMoves[0]
                + self.mArrayMoves[4]
                + self.mArrayMoves[8]
            )
            return index
        elif self.mArrayMoves[2] + self.mArrayMoves[4] + self.mArrayMoves[6] == 6:
            if self.mArrayMoves[2] == 0:
                index = 2
            elif self.mArrayMoves[4] == 0:
                index = 4
            elif self.mArrayMoves[6] == 0:
                index = 6
            self.mHeuristicSum = (
                self.mArrayMoves[2]
                + self.mArrayMoves[4]
                + self.mArrayMoves[6]
            )
            return index
        elif self.mArrayMoves[0] + self.mArrayMoves[1] + self.mArrayMoves[2] == 2:
            if self.mArrayMoves[0] == 0:
                index = 0
            elif self.mArrayMoves[1] == 0:
                index = 1
            elif self.mArrayMoves[2] == 0:
                index = 2
            self.mHeuristicSum = (
                self.mArrayMoves[0]
                + self.mArrayMoves[1]
                + self.mArrayMoves[2]
            )
            return index
        elif self.mArrayMoves[3] + self.mArrayMoves[4] + self.mArrayMoves[5] == 2:
            if self.mArrayMoves[3] == 0:
                index = 3
            elif self.mArrayMoves[4] == 0:
                index = 4
            elif self.mArrayMoves[5] == 0:
                index = 5
            self.mHeuristicSum = (
                self.mArrayMoves[3]
                + self.mArrayMoves[4]
                + self.mArrayMoves[5]
            )
            return index
        elif self.mArrayMoves[6] + self.mArrayMoves[7] + self.mArrayMoves[8] == 2:
            if self.mArrayMoves[6] == 0:
                index = 6
            elif self.mArrayMoves[7] == 0:
                index = 7
            elif self.mArrayMoves[8] == 0:
                index = 8
            self.mHeuristicSum = (
                self.mArrayMoves[6]
                + self.mArrayMoves[7]
                + self.mArrayMoves[8]
            )
            return index
        elif self.mArrayMoves[0] + self.mArrayMoves[3] + self.mArrayMoves[6] == 2:
            if self.mArrayMoves[0] == 0:
                index = 0
            elif self.mArrayMoves[3] == 0:
                index = 3
            elif self.mArrayMoves[6] == 0:
                index = 6
            self.mHeuristicSum = (
                self.mArrayMoves[0]
                + self.mArrayMoves[3]
                + self.mArrayMoves[6]
            )
            return index
        elif self.mArrayMoves[1] + self.mArrayMoves[4] + self.mArrayMoves[7] == 2:
            if self.mArrayMoves[1] == 0:
                index = 1
            elif self.mArrayMoves[4] == 0:
                index = 4
            elif self.mArrayMoves[7] == 0:
                index = 7
            self.mHeuristicSum = (
                self.mArrayMoves[1]
                + self.mArrayMoves[4]
                + self.mArrayMoves[7]
            )
            return index
        elif self.mArrayMoves[2] + self.mArrayMoves[5] + self.mArrayMoves[8] == 2:
            if self.mArrayMoves[2] == 0:
                index = 2
            elif self.mArrayMoves[5] == 0:
                index = 5
            elif self.mArrayMoves[8] == 0:
                index = 8
            self.mHeuristicSum = (
                self.mArrayMoves[2]
                + self.mArrayMoves[5]
                + self.mArrayMoves[8]
            )
            return index
        elif self.mArrayMoves[0] + self.mArrayMoves[4] + self.mArrayMoves[8] == 2:
            if self.mArrayMoves[0] == 0:
                index = 0
            elif self.mArrayMoves[4] == 0:
                index = 4
            elif self.mArrayMoves[8] == 0:
                index = 8
            self.mHeuristicSum = (
                self.mArrayMoves[0]
                + self.mArrayMoves[4]
                + self.mArrayMoves[8]
            )
            return index
        elif self.mArrayMoves[2] + self.mArrayMoves[4] + self.mArrayMoves[6] == 2:
            if self.mArrayMoves[2] == 0:
                index = 2
            elif self.mArrayMoves[4] == 0:
                index = 4
            elif self.mArrayMoves[6] == 0:
                index = 6
            self.mHeuristicSum = (
                self.mArrayMoves[2]
                + self.mArrayMoves[4]
                + self.mArrayMoves[6]
            )
            return index
        elif self.mArrayMoves[0] + self.mArrayMoves[4] + self.mArrayMoves[8] == 5:
            if self.mArrayMoves[2] == 0:
                index = 2
            elif self.mArrayMoves[6] == 0:
                index = 6
            else:
                index = self.GenerateRandomNPCMove(ListButtons)
            self.mHeuristicSum = 5
            return index
        elif self.mArrayMoves[2] + self.mArrayMoves[4] + self.mArrayMoves[6] == 5:
            if self.mArrayMoves[0] == 0:
                index = 0
            elif self.mArrayMoves[8] == 0:
                index = 8
            else:
                index = self.GenerateRandomNPCMove(ListButtons)
            self.mHeuristicSum = 5
            return index
        elif (
            self.mArrayMoves[1] + self.mArrayMoves[3] == 2
            and self.mArrayMoves[0] == 0
        ):
            self.mHeuristicSum = 2
            index = self.CORNER_INDICES[0]
            return index
        elif (
            self.mArrayMoves[1] + self.mArrayMoves[5] == 2
            and self.mArrayMoves[2] == 0
        ):
            self.mHeuristicSum = 2
            index = self.CORNER_INDICES[1]
            return index
        elif (
            self.mArrayMoves[3] + self.mArrayMoves[7] == 2
            and self.mArrayMoves[6] == 0
        ):
            self.mHeuristicSum = 2
            index = self.CORNER_INDICES[2]
            return index
        elif (
            self.mArrayMoves[5] + self.mArrayMoves[7] == 2
            and self.mArrayMoves[8] == 0
        ):
            self.mHeuristicSum = 2
            index = self.CORNER_INDICES[3]
            return index
        else:
            index = self.GenerateRandomNPCMove(ListButtons)
            return index

    def PlayNPC(
        self,
        ListButtons: list[tk.Button],
        grbTicTacToe: tk.LabelFrame,
    ) -> None:
        """Orchestrates the NPC's turn using the original heuristic rules."""
        index = 0
        RandomNumber = random.Random()

        if self.mCurrentGameState == GameState.Active:
            if self.MoveNumber == 1:
                if self.mArrayMoves[4] == 0:
                    index = self.CENTER_INDEX
                    self.ShowNPCMove(ListButtons, index)
                    self.mCurrentGameState = self.CheckWinner(
                        ListButtons,
                        grbTicTacToe,
                    )
                    return

                while True:
                    index = RandomNumber.randrange(0, 9)
                    if (
                        self.mArrayMoves[index] == 0
                        and (
                            index == self.CORNER_INDICES[0]
                            or index == self.CORNER_INDICES[1]
                            or index == self.CORNER_INDICES[2]
                            or index == self.CORNER_INDICES[3]
                        )
                    ):
                        self.ShowNPCMove(ListButtons, index)
                        self.mCurrentGameState = self.CheckWinner(
                            ListButtons,
                            grbTicTacToe,
                        )
                        return
            else:  # (MoveNumber != 1)
                if self.mArrayMoves[4] == 0:
                    index = self.CENTER_INDEX
                    self.ShowNPCMove(ListButtons, index)
                    self.mCurrentGameState = self.CheckWinner(
                        ListButtons,
                        grbTicTacToe,
                    )
                    return
                else:
                    index = self.HeuristicNumericalMethod(ListButtons)
                    if self.mArrayMoves[4] == 3 and self.mHeuristicSum == 5:
                        while True:
                            index = RandomNumber.randrange(0, 9)
                            if (
                                self.mArrayMoves[index] == 0
                                and (
                                    index == self.SIDE_INDICES[0]
                                    or index == self.SIDE_INDICES[0]
                                    or index == self.SIDE_INDICES[2]
                                    or index == self.SIDE_INDICES[3]
                                )
                            ):
                                self.ShowNPCMove(ListButtons, index)
                                self.mCurrentGameState = self.CheckWinner(
                                    ListButtons,
                                    grbTicTacToe,
                                )
                                return

                    self.ShowNPCMove(ListButtons, index)
                    self.mCurrentGameState = self.CheckWinner(
                        ListButtons,
                        grbTicTacToe,
                    )
                    return
        else:
            return

    # endregion
