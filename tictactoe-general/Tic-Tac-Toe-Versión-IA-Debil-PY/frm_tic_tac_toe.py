import tkinter as tk

from medium_ai_controller import MediumAIController


class frmTicTacToe(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tic-Tac-Toe")
        self.resizable(False, False)

        self.ListButtons = []
        self.MediumAI = MediumAIController()
        self.ControlPlayer = False

        self._create_menu()
        self._create_information()
        self._create_board()
        self._create_options()
        self.InitializeGame()

    def _create_menu(self):
        menu = tk.Menu(self)
        file_menu = tk.Menu(menu, tearoff=False)
        file_menu.add_command(label="New", command=self.InitializeGame)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.destroy)
        menu.add_cascade(label="File", menu=file_menu)

        help_menu = tk.Menu(menu, tearoff=False)
        help_menu.add_command(label="About...")
        help_menu.add_separator()
        help_menu.add_command(label="Content")
        menu.add_cascade(label="Help", menu=help_menu)

        view_menu = tk.Menu(menu, tearoff=False)
        view_menu.add_command(label="Scores")
        view_menu.add_separator()
        view_menu.add_command(label="Reset Scores")
        menu.add_cascade(label="View", menu=view_menu)
        self.config(menu=menu)

    def _create_information(self):
        self.grbInformation = tk.LabelFrame(self, text="")
        self.grbInformation.grid(row=0, column=0, padx=10, pady=(8, 4), sticky="ew")
        self.lblInformation = tk.Label(self.grbInformation, text="Hours of fun", font=("Arial", 12, "bold"))
        self.lblInformation.pack(padx=45, pady=18)

    def _create_board(self):
        self.grbTicTacToe = tk.LabelFrame(self)
        self.grbTicTacToe.grid(row=1, column=0, padx=10, pady=4)

        for index in range(9):
            button = tk.Button(
                self.grbTicTacToe,
                text="",
                width=4,
                height=2,
                font=("Arial", 20, "bold"),
                command=lambda current=index: self._button_click(current),
            )
            button._tictactoe_index = index
            button.grid(row=index // 3, column=index % 3, padx=3, pady=3)
            self.ListButtons.append(button)

    def _create_options(self):
        self.grbOptions = tk.LabelFrame(self)
        self.grbOptions.grid(row=2, column=0, padx=10, pady=(4, 10), sticky="ew")
        tk.Button(self.grbOptions, text="New", width=10, command=self.InitializeGame).grid(row=0, column=0, padx=12, pady=8)
        tk.Button(self.grbOptions, text="Exit", width=10, command=self.destroy).grid(row=0, column=1, padx=12, pady=8)

    def InitializeGame(self):
        self.MediumAI.InitializeGameData()
        self.MediumAI.InitializeControls(self.ListButtons, self.grbTicTacToe)

    def _button_click(self, index):
        self.ControlPlayer = self.MediumAI.PlayUser(
            self.ListButtons[index], self.ListButtons, self.grbTicTacToe
        )
        if self.ControlPlayer is True:
            self.MediumAI.PlayNPC(self.ListButtons, self.grbTicTacToe)


if __name__ == "__main__":
    frmTicTacToe().mainloop()
