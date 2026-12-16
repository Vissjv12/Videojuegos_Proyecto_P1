import random
from enum import IntEnum
from tkinter import messagebox


class Player(IntEnum):
    NonePlayer = 0
    User = 1
    NPC = 2


class GameState(IntEnum):
    GameOver = 0
    Active = 1


class MediumAIController:
    CENTER_INDEX = 4

    WinningLines = (
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    )

    def __init__(self):
        self.InitializeGameData()

    @property
    def Flag(self):
        return "X" if self.mCurrentPlayerFlag == Player.User else "O"

    @Flag.setter
    def Flag(self, value):
        self.mCurrentPlayerFlag = Player.User if value == "X" else Player.NPC

    @property
    def MoveNumber(self):
        return self.mMoveCount

    @MoveNumber.setter
    def MoveNumber(self, value):
        self.mMoveCount = value

    @property
    def GameControl(self):
        return self.mCurrentGameState

    @GameControl.setter
    def GameControl(self, value):
        self.mCurrentGameState = value

    @property
    def ArrayMoves(self):
        return self.mBoardState

    @ArrayMoves.setter
    def ArrayMoves(self, value):
        self.mBoardState = value

    def InitializeGameData(self):
        self.mArrayMoves = [0 for _ in range(9)]
        self.mBoardState = [Player.NonePlayer for _ in range(9)]
        self.mCurrentPlayerFlag = Player.User
        self.mMoveCount = 0
        self.mCurrentGameState = GameState.Active

    def InitializeControls(self, listButtons, grbTicTacToe):
        for button in listButtons:
            button.configure(text="")
        self.EnableControls(grbTicTacToe)

    def DisableControls(self, grbTicTacToe):
        for button in grbTicTacToe.winfo_children():
            button.configure(state="disabled")

    def EnableControls(self, grbTicTacToe):
        for button in grbTicTacToe.winfo_children():
            button.configure(state="normal")

    def CheckWinner(self, listButtons, grbTicTacToe):
        for line in self.WinningLines:
            cell1 = self.mBoardState[line[0]]
            cell2 = self.mBoardState[line[1]]
            cell3 = self.mBoardState[line[2]]

            if (cell1 != Player.NonePlayer and cell1 == cell2
                    and cell2 == cell3):
                messagebox.showinfo("Resultado", f"¡Ganó {self.FlagForPlayer(cell1)}!")
                self.DisableControls(grbTicTacToe)
                return GameState.GameOver

        if self.mMoveCount == 9:
            messagebox.showinfo("Resultado", "¡Empate!")
            self.DisableControls(grbTicTacToe)
            return GameState.GameOver

        return GameState.Active

    def FlagForPlayer(self, player):
        return "X" if player == Player.User else "O"

    def ShowUserMove(self, objectButton):
        objectButton.configure(text=self.FlagForPlayer(Player.User))
        index = objectButton._tictactoe_index
        self.mBoardState[index] = Player.User
        self.mMoveCount += 1
        self.mCurrentPlayerFlag = Player.NPC
        self.mArrayMoves[index] = 1

    def PlayUser(self, objectButton, listButtons, grbTicTacToe):
        if (objectButton.cget("text") == ""
                and self.mCurrentGameState == GameState.Active):
            if self.mCurrentPlayerFlag == Player.User:
                self.ShowUserMove(objectButton)
                self.mCurrentGameState = self.CheckWinner(listButtons, grbTicTacToe)
                return True
        return False

    def GenerateRandomNPCMove(self, ListButtons):
        index = 0
        while True:
            index = random.randrange(0, 9)
            if self.mArrayMoves[index] == 0 and index < len(self.mArrayMoves):
                return index

    def ShowNPCMove(self, listButtons, index):
        listButtons[index].configure(text=self.FlagForPlayer(Player.NPC))
        self.mBoardState[index] = Player.NPC
        self.mMoveCount += 1
        self.mCurrentPlayerFlag = Player.User
        self.mArrayMoves[index] = 3

    def HeuristicNumericalMethod(self, ListButtons):
        index = 0
        if self.mArrayMoves[0] + self.mArrayMoves[1] + self.mArrayMoves[2] == 6:
            if self.mArrayMoves[0] == 0: index = 0
            elif self.mArrayMoves[1] == 0: index = 1
            elif self.mArrayMoves[2] == 0: index = 2
            return index
        elif self.mArrayMoves[3] + self.mArrayMoves[4] + self.mArrayMoves[5] == 6:
            if self.mArrayMoves[3] == 0: index = 3
            elif self.mArrayMoves[4] == 0: index = 4
            elif self.mArrayMoves[5] == 0: index = 5
            return index
        elif self.mArrayMoves[6] + self.mArrayMoves[7] + self.mArrayMoves[8] == 6:
            if self.mArrayMoves[6] == 0: index = 6
            elif self.mArrayMoves[7] == 0: index = 7
            elif self.mArrayMoves[8] == 0: index = 8
            return index
        elif self.mArrayMoves[0] + self.mArrayMoves[3] + self.mArrayMoves[6] == 6:
            if self.mArrayMoves[0] == 0: index = 0
            elif self.mArrayMoves[3] == 0: index = 3
            elif self.mArrayMoves[6] == 0: index = 6
            return index
        elif self.mArrayMoves[1] + self.mArrayMoves[4] + self.mArrayMoves[7] == 6:
            if self.mArrayMoves[1] == 0: index = 1
            elif self.mArrayMoves[4] == 0: index = 4
            elif self.mArrayMoves[7] == 0: index = 7
            return index
        elif self.mArrayMoves[2] + self.mArrayMoves[5] + self.mArrayMoves[8] == 6:
            if self.mArrayMoves[2] == 0: index = 2
            elif self.mArrayMoves[5] == 0: index = 5
            elif self.mArrayMoves[8] == 0: index = 8
            return index
        elif self.mArrayMoves[0] + self.mArrayMoves[4] + self.mArrayMoves[8] == 6:
            if self.mArrayMoves[0] == 0: index = 0
            elif self.mArrayMoves[4] == 0: index = 4
            elif self.mArrayMoves[8] == 0: index = 8
            return index
        elif self.mArrayMoves[2] + self.mArrayMoves[4] + self.mArrayMoves[6] == 6:
            if self.mArrayMoves[2] == 0: index = 2
            elif self.mArrayMoves[4] == 0: index = 4
            elif self.mArrayMoves[6] == 0: index = 6
            return index
        elif self.mArrayMoves[0] + self.mArrayMoves[1] + self.mArrayMoves[2] == 2:
            if self.mArrayMoves[0] == 0: index = 0
            elif self.mArrayMoves[1] == 0: index = 1
            elif self.mArrayMoves[2] == 0: index = 2
            return index
        elif self.mArrayMoves[3] + self.mArrayMoves[4] + self.mArrayMoves[5] == 2:
            if self.mArrayMoves[3] == 0: index = 3
            elif self.mArrayMoves[4] == 0: index = 4
            elif self.mArrayMoves[5] == 0: index = 5
            return index
        elif self.mArrayMoves[6] + self.mArrayMoves[7] + self.mArrayMoves[8] == 2:
            if self.mArrayMoves[6] == 0: index = 6
            elif self.mArrayMoves[7] == 0: index = 7
            elif self.mArrayMoves[8] == 0: index = 8
            return index
        elif self.mArrayMoves[0] + self.mArrayMoves[3] + self.mArrayMoves[6] == 2:
            if self.mArrayMoves[0] == 0: index = 0
            elif self.mArrayMoves[3] == 0: index = 3
            elif self.mArrayMoves[6] == 0: index = 6
            return index
        elif self.mArrayMoves[1] + self.mArrayMoves[4] + self.mArrayMoves[7] == 2:
            if self.mArrayMoves[1] == 0: index = 1
            elif self.mArrayMoves[4] == 0: index = 4
            elif self.mArrayMoves[7] == 0: index = 7
            return index
        elif self.mArrayMoves[2] + self.mArrayMoves[5] + self.mArrayMoves[8] == 2:
            if self.mArrayMoves[2] == 0: index = 2
            elif self.mArrayMoves[5] == 0: index = 5
            elif self.mArrayMoves[8] == 0: index = 8
            return index
        elif self.mArrayMoves[0] + self.mArrayMoves[4] + self.mArrayMoves[8] == 2:
            if self.mArrayMoves[0] == 0: index = 0
            elif self.mArrayMoves[4] == 0: index = 4
            elif self.mArrayMoves[8] == 0: index = 8
            return index
        elif self.mArrayMoves[2] + self.mArrayMoves[4] + self.mArrayMoves[6] == 2:
            if self.mArrayMoves[2] == 0: index = 2
            elif self.mArrayMoves[4] == 0: index = 4
            elif self.mArrayMoves[6] == 0: index = 6
            return index
        else:
            index = self.GenerateRandomNPCMove(ListButtons)
            return index

    def PlayNPC(self, ListButtons, grbTicTacToe):
        if self.mCurrentGameState == GameState.Active:
            if self.mArrayMoves[4] == 0:
                index = self.CENTER_INDEX
                self.ShowNPCMove(ListButtons, index)
                self.mCurrentGameState = self.CheckWinner(ListButtons, grbTicTacToe)
                return
            else:
                index = self.HeuristicNumericalMethod(ListButtons)
                self.ShowNPCMove(ListButtons, index)
                self.mCurrentGameState = self.CheckWinner(ListButtons, grbTicTacToe)
                return
        else:
            return
