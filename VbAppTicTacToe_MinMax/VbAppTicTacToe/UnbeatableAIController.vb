''' <summary>
''' Motor de IA: algoritmo adversarial Minimax con penalización por profundidad.
''' Equivalente a UnbeatableAIController.cs (C#) y unbeatable_ai_controller.py (Python).
''' </summary>
''' <remarks>
''' La IA ('O') es el jugador maximizador y el humano ('X') el minimizador.
''' Puntajes: victoria IA = +10 - profundidad, victoria humano = -10 + profundidad, empate = 0.
''' </remarks>
Friend Class UnbeatableAIController

    Public Const AI_PLAYER As Char = "O"c
    Public Const HUMAN_PLAYER As Char = "X"c
    Public Const EMPTY As Char = " "c

    ''' <summary>
    ''' Evalúa todas las casillas libres y devuelve el índice (0-8) de la jugada
    ''' con mayor puntaje Minimax, o -1 si el tablero está lleno.
    ''' </summary>
    Public Function GetBestMove(board As Char(,)) As Integer
        Dim bestScore As Integer = Integer.MinValue
        Dim bestMove As Integer = -1

        For i As Integer = 0 To 8
            Dim row As Integer = i \ 3
            Dim col As Integer = i Mod 3

            If board(row, col) = EMPTY Then
                board(row, col) = AI_PLAYER
                Dim score As Integer = Minimax(board, 0, False)
                board(row, col) = EMPTY

                If score > bestScore Then
                    bestScore = score
                    bestMove = i
                End If
            End If
        Next

        Return bestMove
    End Function

    ''' <summary>
    ''' Búsqueda exhaustiva del árbol de estados del juego.
    ''' </summary>
    Private Function Minimax(board As Char(,), depth As Integer, isMaximizing As Boolean) As Integer
        Dim score As Integer = EvaluateBoard(board)

        If score = 10 Then Return score - depth
        If score = -10 Then Return score + depth
        If Not IsMovesLeft(board) Then Return 0

        If isMaximizing Then
            Dim best As Integer = Integer.MinValue
            For i As Integer = 0 To 2
                For j As Integer = 0 To 2
                    If board(i, j) = EMPTY Then
                        board(i, j) = AI_PLAYER
                        best = Math.Max(best, Minimax(board, depth + 1, False))
                        board(i, j) = EMPTY
                    End If
                Next
            Next
            Return best
        Else
            Dim best As Integer = Integer.MaxValue
            For i As Integer = 0 To 2
                For j As Integer = 0 To 2
                    If board(i, j) = EMPTY Then
                        board(i, j) = HUMAN_PLAYER
                        best = Math.Min(best, Minimax(board, depth + 1, True))
                        board(i, j) = EMPTY
                    End If
                Next
            Next
            Return best
        End If
    End Function

    ''' <summary>
    ''' Comprueba las 3 filas, 3 columnas y 2 diagonales.
    ''' Devuelve +10 si gana la IA, -10 si gana el humano y 0 en otro caso.
    ''' (Public para poder usarlo desde las pruebas unitarias.)
    ''' </summary>
    Public Function EvaluateBoard(board As Char(,)) As Integer
        ' Filas
        For row As Integer = 0 To 2
            If board(row, 0) = board(row, 1) AndAlso board(row, 1) = board(row, 2) Then
                If board(row, 0) = AI_PLAYER Then Return 10
                If board(row, 0) = HUMAN_PLAYER Then Return -10
            End If
        Next

        ' Columnas
        For col As Integer = 0 To 2
            If board(0, col) = board(1, col) AndAlso board(1, col) = board(2, col) Then
                If board(0, col) = AI_PLAYER Then Return 10
                If board(0, col) = HUMAN_PLAYER Then Return -10
            End If
        Next

        ' Diagonales
        If board(0, 0) = board(1, 1) AndAlso board(1, 1) = board(2, 2) Then
            If board(0, 0) = AI_PLAYER Then Return 10
            If board(0, 0) = HUMAN_PLAYER Then Return -10
        End If

        If board(0, 2) = board(1, 1) AndAlso board(1, 1) = board(2, 0) Then
            If board(0, 2) = AI_PLAYER Then Return 10
            If board(0, 2) = HUMAN_PLAYER Then Return -10
        End If

        Return 0
    End Function

    ''' <summary>
    ''' Indica si queda al menos una casilla vacía en la matriz 3x3.
    ''' (Public para poder usarlo desde las pruebas unitarias.)
    ''' </summary>
    Public Function IsMovesLeft(board As Char(,)) As Boolean
        For i As Integer = 0 To 2
            For j As Integer = 0 To 2
                If board(i, j) = EMPTY Then Return True
            Next
        Next
        Return False
    End Function

End Class
