"""
Módulo: frm_tic_tac_toe.py
--------------------------
Interfaz gráfica de usuario desarrollada con Tkinter para el juego Tic-Tac-Toe.
Equivalente a frmTicTacToe.cs y frmTicTacToe.Designer.cs en C# Windows Forms.
"""

import os
import sys
import tkinter as tk
from tkinter import messagebox, ttk
from typing import List, Optional

from unbeatable_ai_controller import UnbeatableAIController


class FrmTicTacToe(tk.Tk):
    """
    Formulario principal de la aplicación Tic-Tac-Toe.
    Maneja la presentación gráfica, el control de turnos y eventos de usuario.
    """

    def __init__(self) -> None:
        super().__init__()

        # --- Variables de estado del juego (equivalentes a frmTicTacToe.cs) ---
        self.buttons: List[Optional[tk.Button]] = [None] * 9
        self.board: List[List[str]] = [[UnbeatableAIController.EMPTY for _ in range(3)] for _ in range(3)]
        self.ai_controller: UnbeatableAIController = UnbeatableAIController()
        self.is_human_turn: bool = True
        self.is_game_over: bool = False

        # Marcador de puntajes (soporte para el menú Ver -> Puntajes)
        self.scores = {"player": 0, "ai": 0, "draws": 0}

        # Animación de personaje (pocoyo-bailando.gif)
        self.gif_frames: List[tk.PhotoImage] = []
        self.gif_frame_index: int = 0
        self.gif_animation_job = None

        # Configuración de rutas de recursos
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.images_dir = os.path.join(self.base_dir, "resources", "images")

        # Configuración e inicialización
        self.initialize_component()
        self.initialize_game()

    # =========================================================================
    # Inicialización de la Interfaz (frmTicTacToe.Designer.cs)
    # =========================================================================

    def initialize_component(self) -> None:
        """Construye todos los elementos visuales de la ventana (GUI)."""
        self.title("Tic-Tac-Toe")
        self.geometry("285x450")
        self.resizable(False, False)
        self.configure(bg="#F0F0F0")

        # Cargar icono de la aplicación si existe
        ico_path = os.path.join(self.images_dir, "Tic-Tac-Toe-Game.ico")
        if os.path.exists(ico_path):
            try:
                self.iconbitmap(ico_path)
            except Exception:
                pass

        # ---------------------------------------------------------------------
        # 1. Menú superior (mnuTicTacToe)
        # ---------------------------------------------------------------------
        menu_bar = tk.Menu(self)

        # Menú Archivo (mnuFile)
        mnu_file = tk.Menu(menu_bar, tearoff=0)
        mnu_file.add_command(label="Nuevo", command=self.reset_board, accelerator="Ctrl+N")
        mnu_file.add_separator()
        mnu_file.add_command(label="Salir", command=self.btn_exit_click)
        menu_bar.add_cascade(label="Archivo", menu=mnu_file)

        # Menú Ayuda (mnuHelp)
        mnu_help = tk.Menu(menu_bar, tearoff=0)
        mnu_help.add_command(label="Acerca de...", command=self.show_about)
        mnu_help.add_separator()
        mnu_help.add_command(label="Contenido", command=self.show_content)
        menu_bar.add_cascade(label="Ayuda", menu=mnu_help)

        # Menú Ver (mnuView)
        mnu_view = tk.Menu(menu_bar, tearoff=0)
        mnu_view.add_command(label="Puntajes", command=self.show_scores)
        mnu_view.add_separator()
        mnu_view.add_command(label="Resetear puntajes", command=self.reset_scores)
        menu_bar.add_cascade(label="Ver", menu=mnu_view)

        self.config(menu=menu_bar)
        self.bind_all("<Control-n>", lambda e: self.reset_board())

        # ---------------------------------------------------------------------
        # 2. Grupo de Información Superior (grbInformation)
        # ---------------------------------------------------------------------
        grb_information = tk.LabelFrame(
            self, text="", bg="#F0F0F0", relief=tk.GROOVE, bd=2
        )
        grb_information.place(x=10, y=10, width=265, height=95)

        # Imagen de Personaje (picCharacter)
        self.pic_character = tk.Label(grb_information, bg="#F0F0F0")
        self.pic_character.place(x=10, y=12, width=64, height=64)
        self.load_character_image()

        # Etiqueta de Información (lblInformation)
        lbl_information = tk.Label(
            grb_information,
            text="Horas de diversión",
            font=("Microsoft Sans Serif", 12, "bold"),
            bg="#F0F0F0",
            fg="#222222",
        )
        lbl_information.place(x=82, y=32)

        # ---------------------------------------------------------------------
        # 3. Grupo de Tablero 3x3 (grbTicTacToe)
        # ---------------------------------------------------------------------
        grb_tic_tac_toe = tk.LabelFrame(
            self, text="", bg="#F0F0F0", relief=tk.GROOVE, bd=2
        )
        grb_tic_tac_toe.place(x=10, y=115, width=265, height=245)

        # Crear los 9 botones btnTicTacToe1 a btnTicTacToe9
        for i in range(9):
            row = i // 3
            col = i % 3
            # Ubicaciones exactas calculadas para coincidir con la cuadrícula de Windows Forms
            btn_x = 25 + col * 70
            btn_y = 18 + row * 70

            btn = tk.Button(
                grb_tic_tac_toe,
                text="",
                font=("Arial", 20, "bold"),
                width=3,
                height=1,
                relief=tk.RAISED,
                bd=3,
                bg="#FFFFFF",
                activebackground="#E0E0E0",
                cursor="hand2",
            )
            btn.place(x=btn_x, y=btn_y, width=65, height=65)
            self.buttons[i] = btn

        # ---------------------------------------------------------------------
        # 4. Grupo de Opciones Inferior (grbOptions)
        # ---------------------------------------------------------------------
        grb_options = tk.LabelFrame(
            self, text="", bg="#F0F0F0", relief=tk.GROOVE, bd=2
        )
        grb_options.place(x=10, y=370, width=265, height=55)

        btn_new = tk.Button(
            grb_options,
            text="Nuevo",
            font=("Microsoft Sans Serif", 9),
            relief=tk.RAISED,
            bg="#EFEFEF",
            cursor="hand2",
            command=self.btn_new_click,
        )
        btn_new.place(x=25, y=12, width=95, height=26)

        btn_exit = tk.Button(
            grb_options,
            text="Salir",
            font=("Microsoft Sans Serif", 9),
            relief=tk.RAISED,
            bg="#EFEFEF",
            cursor="hand2",
            command=self.btn_exit_click,
        )
        btn_exit.place(x=145, y=12, width=95, height=26)

    def load_character_image(self) -> None:
        """Carga y anima el GIF de pocoyo si está disponible o usa un avatar por defecto."""
        gif_path = os.path.join(self.images_dir, "pocoyo-bailando.gif")
        if os.path.exists(gif_path):
            try:
                # Cargar todos los frames del gif para animación continua
                frame_idx = 0
                while True:
                    try:
                        frame = tk.PhotoImage(file=gif_path, format=f"gif -index {frame_idx}")
                        self.gif_frames.append(frame)
                        frame_idx += 1
                    except tk.TclError:
                        break

                if self.gif_frames:
                    self.animate_character()
                    return
            except Exception:
                pass

        # Fallback si no hay imagen o hubo error
        self.pic_character.config(text="🎮", font=("Arial", 28))

    def animate_character(self) -> None:
        """Cicla los fotogramas del GIF animado."""
        if self.gif_frames:
            frame = self.gif_frames[self.gif_frame_index]
            self.pic_character.config(image=frame)
            self.gif_frame_index = (self.gif_frame_index + 1) % len(self.gif_frames)
            self.gif_animation_job = self.after(100, self.animate_character)

    # =========================================================================
    # Lógica del Juego (frmTicTacToe.cs)
    # =========================================================================

    def initialize_game(self) -> None:
        """
        Asocia los eventos click a cada botón de la cuadrícula y
        reinicia el tablero para iniciar la partida.
        Equivalente a InitializeGame() en C#.
        """
        for i in range(9):
            idx = i
            self.buttons[i].config(command=lambda current_idx=idx: self.on_button_click(current_idx))

        self.reset_board()

    def reset_board(self) -> None:
        """
        Limpia la matriz de juego y habilita los 9 botones de la interfaz.
        Equivalente a ResetBoard() en C#.
        """
        for i in range(3):
            for j in range(3):
                self.board[i][j] = UnbeatableAIController.EMPTY

        for btn in self.buttons:
            if btn is not None:
                btn.config(
                    text="",
                    state=tk.NORMAL,
                    bg="#FFFFFF",
                    fg="#000000",
                    relief=tk.RAISED,
                )

        self.is_human_turn = True
        self.is_game_over = False

    def on_button_click(self, index: int) -> None:
        """
        Maneja el clic del usuario humano sobre una casilla del tablero.
        Equivalente a OnButtonClick(int index) en C#.
        """
        if self.is_game_over or not self.is_human_turn:
            return

        row = index // 3
        col = index % 3

        if self.board[row][col] == UnbeatableAIController.EMPTY:
            # Movimiento del Jugador ('X')
            self.make_move(index, UnbeatableAIController.HUMAN_PLAYER)

            if self.check_game_end():
                return

            self.is_human_turn = False
            # Pequeña pausa de 180ms para una sensación visual natural antes del turno de la IA
            self.after(180, self.ai_move)

    def ai_move(self) -> None:
        """
        Calcula y efectúa la jugada óptima de la IA usando Minimax.
        Equivalente a AIMove() en C#.
        """
        if self.is_game_over:
            return

        best_move = self.ai_controller.get_best_move(self.board)
        if best_move != -1:
            self.make_move(best_move, UnbeatableAIController.AI_PLAYER)
            self.check_game_end()

        self.is_human_turn = True

    def make_move(self, index: int, player: str) -> None:
        """
        Actualiza el estado interno de la matriz y el aspecto del botón.
        Equivalente a MakeMove(int index, char player) en C#.
        """
        row = index // 3
        col = index % 3

        self.board[row][col] = player

        # Color distintivo: Azul para 'X' (Humano), Rojo para 'O' (IA)
        color = "#0055A5" if player == UnbeatableAIController.HUMAN_PLAYER else "#C00000"

        btn = self.buttons[index]
        btn.config(
            text=player,
            state=tk.DISABLED,
            disabledforeground=color,
            bg="#F9F9F9",
            relief=tk.SUNKEN,
        )

    def check_game_end(self) -> bool:
        """
        Evalúa si la partida terminó por victoria de X, de O o empate.
        Equivalente a CheckGameEnd() en C#.
        """
        if self.check_win(UnbeatableAIController.HUMAN_PLAYER):
            self.scores["player"] += 1
            self.is_game_over = True
            self.disable_all_buttons()
            messagebox.showinfo("Tic Tac Toe", "You Win!")
            return True

        if self.check_win(UnbeatableAIController.AI_PLAYER):
            self.scores["ai"] += 1
            self.is_game_over = True
            self.disable_all_buttons()
            messagebox.showinfo("Tic Tac Toe", "AI Wins!")
            return True

        if self.is_board_full():
            self.scores["draws"] += 1
            self.is_game_over = True
            self.disable_all_buttons()
            messagebox.showinfo("Tic Tac Toe", "It's a Draw!")
            return True

        return False

    def check_win(self, player: str) -> bool:
        """
        Verifica si el jugador especificado completó una línea de 3 casillas.
        Equivalente a CheckWin(char player) en C#.
        """
        # Filas y columnas
        for i in range(3):
            if (
                self.board[i][0] == player
                and self.board[i][1] == player
                and self.board[i][2] == player
            ):
                return True
            if (
                self.board[0][i] == player
                and self.board[1][i] == player
                and self.board[2][i] == player
            ):
                return True

        # Diagonales
        if (
            self.board[0][0] == player
            and self.board[1][1] == player
            and self.board[2][2] == player
        ):
            return True
        if (
            self.board[0][2] == player
            and self.board[1][1] == player
            and self.board[2][0] == player
        ):
            return True

        return False

    def is_board_full(self) -> bool:
        """
        Comprueba si todas las casillas del tablero están ocupadas.
        Equivalente a IsBoardFull() en C#.
        """
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == UnbeatableAIController.EMPTY:
                    return False
        return True

    def disable_all_buttons(self) -> None:
        """Inhabilita todos los botones al finalizar la partida."""
        for btn in self.buttons:
            if btn is not None:
                btn.config(state=tk.DISABLED)

    # =========================================================================
    # Eventos de Botones y Menú
    # =========================================================================

    def btn_new_click(self) -> None:
        """Evento del botón 'Nuevo'."""
        self.reset_board()

    def btn_exit_click(self) -> None:
        """Evento del botón 'Salir'."""
        if self.gif_animation_job:
            self.after_cancel(self.gif_animation_job)
        self.destroy()

    def show_about(self) -> None:
        """Muestra el cuadro de diálogo Acerca de..."""
        messagebox.showinfo(
            "Acerca de Tic-Tac-Toe",
            "Tic-Tac-Toe Game (Versión Minimax)\n\n"
            "Desarrollo de Videojuegos - ESPE\n"
            "Algoritmo: Búsqueda Adversarial Minimax\n"
            "Adaptación completa a Python (Tkinter)\n"
            "Noviembre 2026",
        )

    def show_content(self) -> None:
        """Muestra las instrucciones del juego."""
        messagebox.showinfo(
            "Contenido / Instrucciones",
            "Reglas del Juego:\n\n"
            "1. El jugador humano juega con 'X'.\n"
            "2. La inteligencia artificial juega con 'O'.\n"
            "3. El objetivo es alinear 3 fichas en línea recta\n"
            "   (horizontal, vertical o diagonal).\n"
            "4. La IA evalúa todas las jugadas posibles mediante\n"
            "   el algoritmo Minimax, por lo que es invencible.",
        )

    def show_scores(self) -> None:
        """Muestra el acumulado de partidas ganadas, perdidas y empatadas."""
        messagebox.showinfo(
            "Puntajes Acumulados",
            f"Resultados de la sesión:\n\n"
            f"👤 Jugador (X): {self.scores['player']} victorias\n"
            f"🤖 IA Minimax (O): {self.scores['ai']} victorias\n"
            f"🤝 Empates: {self.scores['draws']} partidas",
        )

    def reset_scores(self) -> None:
        """Reinicia el marcador de puntajes a cero."""
        self.scores = {"player": 0, "ai": 0, "draws": 0}
        messagebox.showinfo("Puntajes", "El marcador de puntajes ha sido reseteado a cero.")

    # Alias en PascalCase para compatibilidad 1:1 con nombres C# (.NET)
    InitializeGame = initialize_game
    ResetBoard = reset_board
    OnButtonClick = on_button_click
    AIMove = ai_move
    MakeMove = make_move
    CheckGameEnd = check_game_end
    CheckWin = check_win
    IsBoardFull = is_board_full

