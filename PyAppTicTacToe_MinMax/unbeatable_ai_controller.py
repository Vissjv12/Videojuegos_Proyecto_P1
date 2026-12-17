"""
Módulo: unbeatable_ai_controller.py
----------------------------------
Implementación del controlador de Inteligencia Artificial Invencible basado
en el algoritmo Minimax para el juego Tic-Tac-Toe (Tres en raya).

Corresponde a la adaptación directa a Python de UnbeatableAIController.cs (.NET).
"""

from typing import List


class UnbeatableAIController:
    """
    Controlador de IA que calcula la jugada óptima explorando el árbol
    de estados de juego mediante el algoritmo Minimax.
    """

    AI_PLAYER: str = 'O'
    HUMAN_PLAYER: str = 'X'
    EMPTY: str = ' '

    def __init__(self) -> None:
        pass

    def get_best_move(self, board: List[List[str]]) -> int:
        """
        Determina la mejor casilla (0 a 8) para el turno de la IA.
        Recorre todas las posiciones disponibles, simula la jugada y
        aplica Minimax para encontrar la puntuación más alta.

        :param board: Matriz 3x3 que representa el estado actual del tablero.
        :return: Índice unidimensional (0-8) del movimiento óptimo.
        """
        best_score = float('-inf')
        best_move = -1

        for i in range(9):
            row = i // 3
            col = i % 3

            if board[row][col] == self.EMPTY:

                board[row][col] = self.AI_PLAYER

                score = self.minimax(board, 0, False)
     
                board[row][col] = self.EMPTY

                if score > best_score:
                    best_score = score
                    best_move = i

        return best_move

    def minimax(self, board: List[List[str]], depth: int, is_maximizing: bool) -> int:
        """
        Algoritmo de búsqueda adversarial Minimax con ponderación de profundidad.
        
        Ponderación:
          - Victoria IA: +10 - depth  (prefiere victorias más rápidas)
          - Derrota IA:  -10 + depth  (prefiere demorar la derrota)
          - Empate:      0

        :param board: Matriz 3x3 del tablero.
        :param depth: Nivel actual del árbol de recursión.
        :param is_maximizing: True si es el turno de la IA (maximizar),
                              False si es el turno del oponente (minimizar).
        :return: Puntuación heurística de la posición evaluada.
        """
        score = self.evaluate_board(board)

        if score == 10:
            return score - depth
        if score == -10:
            return score + depth
        if not self.is_moves_left(board):
            return 0

        if is_maximizing:
            best = float('-inf')
            for i in range(3):
                for j in range(3):
                    if board[i][j] == self.EMPTY:
                        board[i][j] = self.AI_PLAYER
                        best = max(best, self.minimax(board, depth + 1, False))
                        board[i][j] = self.EMPTY
            return int(best)
        else:
            best = float('inf')
            for i in range(3):
                for j in range(3):
                    if board[i][j] == self.EMPTY:
                        board[i][j] = self.HUMAN_PLAYER
                        best = min(best, self.minimax(board, depth + 1, True))
                        board[i][j] = self.EMPTY
            return int(best)

    def evaluate_board(self, board: List[List[str]]) -> int:
        """
        Evalúa si alguno de los jugadores ha completado una línea de 3 símbolos.

        :param board: Matriz 3x3 del tablero.
        :return: +10 si gana la IA, -10 si gana el humano, 0 si nadie ha ganado.
        """
    
        for row in range(3):
            if board[row][0] == board[row][1] == board[row][2]:
                if board[row][0] == self.AI_PLAYER:
                    return 10
                if board[row][0] == self.HUMAN_PLAYER:
                    return -10

    
        for col in range(3):
            if board[0][col] == board[1][col] == board[2][col]:
                if board[0][col] == self.AI_PLAYER:
                    return 10
                if board[0][col] == self.HUMAN_PLAYER:
                    return -10

     
        if board[0][0] == board[1][1] == board[2][2]:
            if board[0][0] == self.AI_PLAYER:
                return 10
            if board[0][0] == self.HUMAN_PLAYER:
                return -10

        if board[0][2] == board[1][1] == board[2][0]:
            if board[0][2] == self.AI_PLAYER:
                return 10
            if board[0][2] == self.HUMAN_PLAYER:
                return -10

        return 0

    def is_moves_left(self, board: List[List[str]]) -> bool:
        """
        Determina si existen casillas vacías disponibles para jugar.

        :param board: Matriz 3x3 del tablero.
        :return: True si hay al menos una casilla libre, False de lo contrario.
        """
        for i in range(3):
            for j in range(3):
                if board[i][j] == self.EMPTY:
                    return True
        return False

   
    GetBestMove = get_best_move
    Minimax = minimax
    EvaluateBoard = evaluate_board
    IsMovesLeft = is_moves_left

