''' <summary>
''' Pruebas unitarias del algoritmo Minimax (prácticas XP - pruebas frecuentes).
''' Equivalente a test_minimax.py de la versión Python.
''' Se ejecuta como aplicación de consola: devuelve código 0 si todas las pruebas pasan.
''' </summary>
Module TestMinimax

    Private ReadOnly ai As New UnbeatableAIController()
    Private passed As Integer = 0
    Private failed As Integer = 0

    Function Main() As Integer
        Console.OutputEncoding = Text.Encoding.UTF8
        Console.WriteLine("Pruebas del algoritmo Minimax (VbAppTicTacToe)")
        Console.WriteLine(New String("-"c, 50))

        RunTest("Gana de inmediato en fila horizontal", AddressOf TestImmediateWinningMoveHorizontal)
        RunTest("Gana de inmediato en columna vertical", AddressOf TestImmediateWinningMoveVertical)
        RunTest("Gana de inmediato en diagonal", AddressOf TestImmediateWinningMoveDiagonal)
        RunTest("Bloquea victoria horizontal del humano", AddressOf TestBlockHumanWinHorizontal)
        RunTest("Bloquea victoria diagonal del humano", AddressOf TestBlockHumanWinDiagonal)
        RunTest("La IA es invencible (prueba exhaustiva)", AddressOf TestAIIsUnbeatableExhaustive)

        Console.WriteLine(New String("-"c, 50))
        Console.WriteLine($"Resultado: {passed} pasaron, {failed} fallaron")
        Return If(failed = 0, 0, 1)
    End Function

    ' =========================================================================
    ' Infraestructura mínima de pruebas
    ' =========================================================================

    Private Sub RunTest(name As String, test As Action)
        Try
            test()
            passed += 1
            Console.WriteLine($"[OK]    {name}")
        Catch ex As Exception
            failed += 1
            Console.WriteLine($"[FALLA] {name}: {ex.Message}")
        End Try
    End Sub

    Private Sub AssertEqual(expected As Integer, actual As Integer, message As String)
        If expected <> actual Then
            Throw New Exception($"{message} (esperado {expected}, obtenido {actual})")
        End If
    End Sub

    Private Sub AssertTrue(condition As Boolean, message As String)
        If Not condition Then Throw New Exception(message)
    End Sub

    ''' <summary>Crea un tablero 3x3 a partir de tres filas de texto, p. ej. "OO ".</summary>
    Private Function MakeBoard(row0 As String, row1 As String, row2 As String) As Char(,)
        Dim rows() As String = {row0, row1, row2}
        Dim board(2, 2) As Char
        For i As Integer = 0 To 2
            For j As Integer = 0 To 2
                board(i, j) = rows(i)(j)
            Next
        Next
        Return board
    End Function

    ' =========================================================================
    ' Casos de prueba
    ' =========================================================================

    Private Sub TestImmediateWinningMoveHorizontal()
        ' O | O | .
        ' X | X | .
        ' . | . | .
        Dim board = MakeBoard("OO ", "XX ", "   ")
        AssertEqual(2, ai.GetBestMove(board), "La IA debió completar la fila 0 en la casilla 2.")
    End Sub

    Private Sub TestImmediateWinningMoveVertical()
        ' O | X | .
        ' O | X | .
        ' . | . | .
        Dim board = MakeBoard("OX ", "OX ", "   ")
        AssertEqual(6, ai.GetBestMove(board), "La IA debió completar la columna 0 en la casilla 6.")
    End Sub

    Private Sub TestImmediateWinningMoveDiagonal()
        ' O | X | .
        ' X | O | .
        ' . | . | .
        Dim board = MakeBoard("OX ", "XO ", "   ")
        AssertEqual(8, ai.GetBestMove(board), "La IA debió ganar en la casilla 8.")
    End Sub

    Private Sub TestBlockHumanWinHorizontal()
        ' X | X | .
        ' O | . | .
        ' . | . | .
        Dim board = MakeBoard("XX ", "O  ", "   ")
        AssertEqual(2, ai.GetBestMove(board), "La IA debió bloquear al humano en la casilla 2.")
    End Sub

    Private Sub TestBlockHumanWinDiagonal()
        ' X | . | .
        ' O | X | .
        ' . | . | .
        Dim board = MakeBoard("X  ", "OX ", "   ")
        AssertEqual(8, ai.GetBestMove(board), "La IA debió bloquear al humano en la casilla 8.")
    End Sub

    ''' <summary>
    ''' Prueba exhaustiva: se simulan todas las respuestas posibles del humano
    ''' (que empieza, como en frmTicTacToe) y la IA nunca debe perder.
    ''' </summary>
    Private Sub TestAIIsUnbeatableExhaustive()
        Dim board = MakeBoard("   ", "   ", "   ")
        AssertTrue(SimulateGame(board, True),
                   "El algoritmo Minimax jamás debe permitir una derrota de la IA.")
    End Sub

    ''' <summary>Devuelve False si existe alguna línea de juego en la que la IA pierde.</summary>
    Private Function SimulateGame(board As Char(,), isHumanTurn As Boolean) As Boolean
        Dim evalScore As Integer = ai.EvaluateBoard(board)
        If evalScore = 10 Then Return True       ' Victoria de la IA
        If evalScore = -10 Then Return False     ' Derrota de la IA: la prueba falla
        If Not ai.IsMovesLeft(board) Then Return True  ' Empate aceptable

        If isHumanTurn Then
            ' El humano prueba todas las casillas vacías
            For i As Integer = 0 To 8
                Dim r As Integer = i \ 3, c As Integer = i Mod 3
                If board(r, c) = UnbeatableAIController.EMPTY Then
                    board(r, c) = UnbeatableAIController.HUMAN_PLAYER
                    Dim result As Boolean = SimulateGame(board, False)
                    board(r, c) = UnbeatableAIController.EMPTY
                    If Not result Then Return False
                End If
            Next
            Return True
        Else
            ' La IA elige su mejor jugada según Minimax
            Dim move As Integer = ai.GetBestMove(board)
            Dim r As Integer = move \ 3, c As Integer = move Mod 3
            board(r, c) = UnbeatableAIController.AI_PLAYER
            Dim result As Boolean = SimulateGame(board, True)
            board(r, c) = UnbeatableAIController.EMPTY
            Return result
        End If
    End Function

End Module
