''' <summary>
''' Capa de presentación: ventana, tablero de 9 botones, menús y control de turnos.
''' Equivalente a frmTicTacToe.cs (C#) y a FrmTicTacToe en frm_tic_tac_toe.py (Python).
''' </summary>
Public Class frmTicTacToe

    ' --- Estado del juego (igual que en frmTicTacToe.cs) ---
    Private ReadOnly buttons(8) As Button          ' 9 botones: índices 0 a 8
    Private ReadOnly board(2, 2) As Char           ' Matriz 3x3: índices 0 a 2
    Private ReadOnly aiController As UnbeatableAIController
    Private isHumanTurn As Boolean = True
    Private isGameOver As Boolean = False

    ' --- Marcador de la sesión (menú Ver -> Puntajes, igual que en Python) ---
    Private scorePlayer As Integer = 0
    Private scoreAI As Integer = 0
    Private scoreDraws As Integer = 0

    ' Colores de las fichas: azul para 'X' (humano) y rojo para 'O' (IA)
    Private ReadOnly humanColor As Color = Color.FromArgb(&H0, &H55, &HA5)
    Private ReadOnly aiColor As Color = Color.FromArgb(&HC0, &H0, &H0)

    Public Sub New()
        InitializeComponent()
        aiController = New UnbeatableAIController()
        InitializeGame()
    End Sub

    ' =========================================================================
    ' Lógica del juego
    ' =========================================================================

    Private Sub InitializeGame()
        ' Asigna los 9 botones del diseñador al arreglo
        buttons(0) = btnTicTacToe1
        buttons(1) = btnTicTacToe2
        buttons(2) = btnTicTacToe3
        buttons(3) = btnTicTacToe4
        buttons(4) = btnTicTacToe5
        buttons(5) = btnTicTacToe6
        buttons(6) = btnTicTacToe7
        buttons(7) = btnTicTacToe8
        buttons(8) = btnTicTacToe9

        For i As Integer = 0 To 8
            Dim index As Integer = i   ' copia local para que la lambda capture el valor correcto
            AddHandler buttons(i).Click, Sub(sender As Object, e As EventArgs) OnButtonClick(index)
        Next

        ResetBoard()
    End Sub

    Private Sub ResetBoard()
        tmrAIMove.Stop()

        For i As Integer = 0 To 2
            For j As Integer = 0 To 2
                board(i, j) = UnbeatableAIController.EMPTY
            Next
        Next

        For Each btn As Button In buttons
            If btn IsNot Nothing Then
                btn.Text = ""
                btn.Enabled = True
                btn.ForeColor = SystemColors.ControlText
                btn.BackColor = SystemColors.Control
                btn.UseVisualStyleBackColor = True
            End If
        Next

        isHumanTurn = True
        isGameOver = False
    End Sub

    Private Sub OnButtonClick(index As Integer)
        If isGameOver OrElse Not isHumanTurn Then Return

        Dim row As Integer = index \ 3
        Dim col As Integer = index Mod 3

        If board(row, col) = UnbeatableAIController.EMPTY Then
            MakeMove(index, UnbeatableAIController.HUMAN_PLAYER)

            If CheckGameEnd() Then Return

            isHumanTurn = False
            ' Pausa breve (180 ms) antes de que juegue la IA, como en la versión Python
            tmrAIMove.Start()
        End If
    End Sub

    Private Sub tmrAIMove_Tick(sender As Object, e As EventArgs) Handles tmrAIMove.Tick
        tmrAIMove.Stop()
        AIMove()
    End Sub

    Private Sub AIMove()
        If isGameOver Then Return

        Dim bestMove As Integer = aiController.GetBestMove(board)
        If bestMove <> -1 Then
            MakeMove(bestMove, UnbeatableAIController.AI_PLAYER)
            CheckGameEnd()
        End If

        isHumanTurn = True
    End Sub

    Private Sub MakeMove(index As Integer, player As Char)
        Dim row As Integer = index \ 3
        Dim col As Integer = index Mod 3

        board(row, col) = player

        ' El botón se deja habilitado para que se vea el color de la ficha
        ' (un botón deshabilitado siempre pinta el texto en gris). Las casillas
        ' ocupadas ya no responden porque OnButtonClick comprueba el tablero.
        Dim btn As Button = buttons(index)
        btn.Text = player.ToString()
        btn.ForeColor = If(player = UnbeatableAIController.HUMAN_PLAYER, humanColor, aiColor)
        btn.BackColor = Color.FromArgb(&HF9, &HF9, &HF9)
    End Sub

    Private Function CheckGameEnd() As Boolean
        If CheckWin(UnbeatableAIController.HUMAN_PLAYER) Then
            scorePlayer += 1
            isGameOver = True
            MessageBox.Show("You Win!", "Tic Tac Toe")
            Return True
        End If

        If CheckWin(UnbeatableAIController.AI_PLAYER) Then
            scoreAI += 1
            isGameOver = True
            MessageBox.Show("AI Wins!", "Tic Tac Toe")
            Return True
        End If

        If IsBoardFull() Then
            scoreDraws += 1
            isGameOver = True
            MessageBox.Show("It's a Draw!", "Tic Tac Toe")
            Return True
        End If

        Return False
    End Function

    Private Function CheckWin(player As Char) As Boolean
        For i As Integer = 0 To 2
            If board(i, 0) = player AndAlso board(i, 1) = player AndAlso board(i, 2) = player Then Return True
            If board(0, i) = player AndAlso board(1, i) = player AndAlso board(2, i) = player Then Return True
        Next

        If board(0, 0) = player AndAlso board(1, 1) = player AndAlso board(2, 2) = player Then Return True
        If board(0, 2) = player AndAlso board(1, 1) = player AndAlso board(2, 0) = player Then Return True

        Return False
    End Function

    Private Function IsBoardFull() As Boolean
        For i As Integer = 0 To 2
            For j As Integer = 0 To 2
                If board(i, j) = UnbeatableAIController.EMPTY Then Return False
            Next
        Next
        Return True
    End Function

    ' =========================================================================
    ' Eventos de botones y menús
    ' =========================================================================

    Private Sub btnNew_Click(sender As Object, e As EventArgs) Handles btnNew.Click, mnuFileNew.Click
        ResetBoard()
    End Sub

    Private Sub btnExit_Click(sender As Object, e As EventArgs) Handles btnExit.Click, mnuFileExit.Click
        Close()
    End Sub

    Private Sub mnuHelpAbout_Click(sender As Object, e As EventArgs) Handles mnuHelpAbout.Click
        MessageBox.Show(
            "Tic-Tac-Toe Game (Versión Minimax)" & vbCrLf & vbCrLf &
            "Desarrollo de Videojuegos - ESPE" & vbCrLf &
            "Algoritmo: Búsqueda Adversarial Minimax" & vbCrLf &
            "Adaptación a Visual Basic .NET (Windows Forms)",
            "Acerca de Tic-Tac-Toe", MessageBoxButtons.OK, MessageBoxIcon.Information)
    End Sub

    Private Sub mnuHelpContent_Click(sender As Object, e As EventArgs) Handles mnuHelpContent.Click
        MessageBox.Show(
            "Reglas del Juego:" & vbCrLf & vbCrLf &
            "1. El jugador humano juega con 'X'." & vbCrLf &
            "2. La inteligencia artificial juega con 'O'." & vbCrLf &
            "3. El objetivo es alinear 3 fichas en línea recta" & vbCrLf &
            "   (horizontal, vertical o diagonal)." & vbCrLf &
            "4. La IA evalúa todas las jugadas posibles mediante" & vbCrLf &
            "   el algoritmo Minimax, por lo que es invencible.",
            "Contenido / Instrucciones", MessageBoxButtons.OK, MessageBoxIcon.Information)
    End Sub

    Private Sub mnuViewScores_Click(sender As Object, e As EventArgs) Handles mnuViewScores.Click
        MessageBox.Show(
            "Resultados de la sesión:" & vbCrLf & vbCrLf &
            $"Jugador (X): {scorePlayer} victorias" & vbCrLf &
            $"IA Minimax (O): {scoreAI} victorias" & vbCrLf &
            $"Empates: {scoreDraws} partidas",
            "Puntajes Acumulados", MessageBoxButtons.OK, MessageBoxIcon.Information)
    End Sub

    Private Sub mnuViewResetScores_Click(sender As Object, e As EventArgs) Handles mnuViewResetScores.Click
        scorePlayer = 0
        scoreAI = 0
        scoreDraws = 0
        MessageBox.Show("El marcador de puntajes ha sido reseteado a cero.", "Puntajes",
                        MessageBoxButtons.OK, MessageBoxIcon.Information)
    End Sub

End Class
