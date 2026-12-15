"""Equivalente Python del archivo frmTicTacToe.Designer.cs."""

from __future__ import annotations

from pathlib import Path
import tkinter as tk


class frmTicTacToeDesigner:
    """Construcción visual del formulario, separada de sus eventos."""

    # region Windows Form Designer generated code

    def InitializeComponent(self) -> None:
        """Construye los controles equivalentes al diseñador original."""
        self.title("Tic-Tac-Toe")
        self.geometry("279x420")
        self.resizable(False, False)

        # MenuStrip equivalente al menú del formulario original.
        self.mnuTicTacToe = tk.Menu(self)

        self.mnuFile = tk.Menu(self.mnuTicTacToe, tearoff=False)
        self.mnuFile.add_command(label="Nuevo")
        self.mnuFile.add_separator()
        self.mnuFile.add_command(label="Salir")
        self.mnuTicTacToe.add_cascade(label="Archivo", menu=self.mnuFile)

        self.mnuHelp = tk.Menu(self.mnuTicTacToe, tearoff=False)
        self.mnuHelp.add_command(label="Acerca de...")
        self.mnuHelp.add_separator()
        self.mnuHelp.add_command(label="Contenido")
        self.mnuTicTacToe.add_cascade(label="Ayuda", menu=self.mnuHelp)

        self.mnuView = tk.Menu(self.mnuTicTacToe, tearoff=False)
        self.mnuView.add_command(label="Puntajes")
        self.mnuView.add_separator()
        self.mnuView.add_command(label="Resetear puntajes")
        self.mnuTicTacToe.add_cascade(label="Ver", menu=self.mnuView)

        self.config(menu=self.mnuTicTacToe)

        # GroupBox de información equivalente al formulario original.
        self.grbInformation = tk.LabelFrame(self, width=259, height=95)
        self.grbInformation.place(x=9, y=30, width=259, height=95)
        self.grbInformation.pack_propagate(False)

        self.picCharacter = self._create_character_image()
        self.picCharacter.place(x=6, y=19, width=64, height=64)

        self.lblInformation = tk.Label(
            self.grbInformation,
            text="Horas de diversión",
            font=("Microsoft Sans Serif", 12, "bold"),
        )
        self.lblInformation.place(x=76, y=45)

        # GroupBox del tablero equivalente a grbTicTacToe.
        self.grbTicTacToe = tk.LabelFrame(self, width=259, height=225)
        self.grbTicTacToe.place(x=9, y=132, width=259, height=225)
        self.grbTicTacToe.pack_propagate(False)

        self.btnTicTacToe1 = self._create_board_button(30, 19, self.btnTicTacToe1_Click, 0)
        self.btnTicTacToe2 = self._create_board_button(96, 19, self.btnTicTacToe2_Click, 1)
        self.btnTicTacToe3 = self._create_board_button(162, 19, self.btnTicTacToe3_Click, 2)
        self.btnTicTacToe4 = self._create_board_button(30, 85, self.btnTicTacToe4_Click, 3)
        self.btnTicTacToe5 = self._create_board_button(96, 85, self.btnTicTacToe5_Click, 4)
        self.btnTicTacToe6 = self._create_board_button(162, 85, self.btnTicTacToe6_Click, 5)
        self.btnTicTacToe7 = self._create_board_button(30, 151, self.btnTicTacToe7_Click, 6)
        self.btnTicTacToe8 = self._create_board_button(96, 151, self.btnTicTacToe8_Click, 7)
        self.btnTicTacToe9 = self._create_board_button(162, 151, self.btnTicTacToe9_Click, 8)

        # GroupBox de opciones equivalente a grbOptions.
        self.grbOptions = tk.LabelFrame(self, width=259, height=52)
        self.grbOptions.place(x=10, y=363, width=259, height=52)
        self.grbOptions.pack_propagate(False)

        self.btnNew = tk.Button(
            self.grbOptions,
            text="Nuevo",
            command=self.btnNew_Click,
        )
        self.btnNew.place(x=30, y=19, width=88, height=23)

        self.btnExit = tk.Button(
            self.grbOptions,
            text="Salir",
            command=self.btnExit_Click,
        )
        self.btnExit.place(x=135, y=19, width=87, height=23)

    def _create_board_button(
        self,
        x: int,
        y: int,
        command,
        TabIndex: int,
    ) -> tk.Button:
        """Crea un botón del tablero con las dimensiones del diseño original."""
        button = tk.Button(
            self.grbTicTacToe,
            font=("Ravie", 20, "bold"),
            command=command,
        )
        button.TabIndex = TabIndex
        button.place(x=x, y=y, width=60, height=60)
        return button

    def _create_character_image(self) -> tk.Label:
        """Carga la imagen existente y conserva el área visual del formulario."""
        image_path = (
            Path(__file__).resolve().parents[1]
            / "resources"
            / "pocoyo-bailando.gif"
        )

        try:
            self._character_image = tk.PhotoImage(file=image_path)
            return tk.Label(self.grbInformation, image=self._character_image)
        except tk.TclError:
            return tk.Label(self.grbInformation, text="")

    # endregion
