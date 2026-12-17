"""
Módulo de Pruebas Unitarias: test_minimax.py
-------------------------------------------
Pruebas para verificar la corrección del algoritmo Minimax y la lógica de juego.
Alineado con las prácticas de Extreme Programming (XP - Pruebas Frecuentes / TDD).
"""

import unittest
from unbeatable_ai_controller import UnbeatableAIController


class TestMinimaxAI(unittest.TestCase):
    def setUp(self):
        self.ai = UnbeatableAIController()

    def test_immediate_winning_move_horizontal(self):
        """La IA debe ganar de inmediato si tiene 2 en fila horizontal."""
        # Tablero:
        # O | O | .
        # X | X | .
        # . | . | .
        board = [
            ['O', 'O', ' '],
            ['X', 'X', ' '],
            [' ', ' ', ' ']
        ]
        best_move = self.ai.get_best_move(board)
        self.assertEqual(best_move, 2, "La IA debió completar la fila 0 en la casilla 2.")

    def test_immediate_winning_move_vertical(self):
        """La IA debe ganar de inmediato si tiene 2 en columna vertical."""
        # Tablero:
        # O | X | .
        # O | X | .
        # . | . | .
        board = [
            ['O', 'X', ' '],
            ['O', 'X', ' '],
            [' ', ' ', ' ']
        ]
        best_move = self.ai.get_best_move(board)
        self.assertEqual(best_move, 6, "La IA debió completar la columna 0 en la casilla 6.")

    def test_immediate_winning_move_diagonal(self):
        """La IA debe ganar de inmediato completando la diagonal."""
        # Tablero:
        # O | X | .
        # X | O | .
        # . | . | .
        board = [
            ['O', 'X', ' '],
            ['X', 'O', ' '],
            [' ', ' ', ' ']
        ]
        best_move = self.ai.get_best_move(board)
        self.assertEqual(best_move, 8, "La IA debió ganar en la casilla 8.")

    def test_block_human_win_horizontal(self):
        """Si la IA no tiene victoria inmediata, debe bloquear al jugador humano."""
        # Tablero:
        # X | X | .
        # O | . | .
        # . | . | .
        board = [
            ['X', 'X', ' '],
            ['O', ' ', ' '],
            [' ', ' ', ' ']
        ]
        best_move = self.ai.get_best_move(board)
        self.assertEqual(best_move, 2, "La IA debió bloquear al humano en la casilla 2.")

    def test_block_human_win_diagonal(self):
        """La IA debe bloquear una victoria diagonal del humano."""
        # Tablero:
        # X | . | .
        # O | X | .
        # . | . | .
        board = [
            ['X', ' ', ' '],
            ['O', 'X', ' '],
            [' ', ' ', ' ']
        ]
        best_move = self.ai.get_best_move(board)
        self.assertEqual(best_move, 8, "La IA debió bloquear al humano en la casilla 8.")

    def test_ai_is_unbeatable_exhaustive(self):
        """
        Prueba exhaustiva: la IA nunca debe perder una partida simulando
        todas las respuestas posibles del jugador humano.
        """
        def simulate_game(board, is_human_turn):
            # Verificar ganador
            eval_score = self.ai.evaluate_board(board)
            if eval_score == 10:
                return True   # Victoria IA
            if eval_score == -10:
                return False  # DERROTA IA (Fallo del test si ocurre)
            if not self.ai.is_moves_left(board):
                return True   # Empate aceptable

            if is_human_turn:
                # El humano prueba todas las casillas vacías posibles
                for i in range(9):
                    r, c = i // 3, i % 3
                    if board[r][c] == ' ':
                        board[r][c] = 'X'
                        result = simulate_game(board, False)
                        board[r][c] = ' '
                        if not result:
                            return False
                return True
            else:
                # La IA escoge su mejor jugada según Minimax
                move = self.ai.get_best_move(board)
                r, c = move // 3, move % 3
                board[r][c] = 'O'
                result = simulate_game(board, True)
                board[r][c] = ' '
                return result

        initial_board = [[' ' for _ in range(3)] for _ in range(3)]
        # Simulamos que el humano empieza (como en frmTicTacToe)
        self.assertTrue(
            simulate_game(initial_board, True),
            "El algoritmo Minimax jamás debe permitir una derrota de la IA."
        )


if __name__ == "__main__":
    unittest.main()

