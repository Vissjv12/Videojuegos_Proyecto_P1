Imports System
Imports System.Collections.Generic
Imports System.Windows.Forms

Public Enum Player
    None = 0
    User = 1
    NPC = 2
End Enum

Public Enum GameState
    GameOver = 0
    Active = 1
End Enum

Public Class MediumAIController
    Private mCurrentPlayerFlag As Player
    Private mMoveCount As Integer
    Private mCurrentGameState As GameState
    Private mBoardState() As Player
    Private mArrayMoves() As Integer

    Private Const CENTER_INDEX As Integer = 4

    Private Shared ReadOnly WinningLines As Integer(,) = {
        {0, 1, 2}, {3, 4, 5}, {6, 7, 8},
        {0, 3, 6}, {1, 4, 7}, {2, 5, 8},
        {0, 4, 8}, {2, 4, 6}
    }

    Public Property Flag As String
        Get
            If mCurrentPlayerFlag = Player.User Then Return "X" Else Return "O"
        End Get
        Set(value As String)
            If value = "X" Then mCurrentPlayerFlag = Player.User Else mCurrentPlayerFlag = Player.NPC
        End Set
    End Property

    Public Property MoveNumber As Integer
        Get
            Return mMoveCount
        End Get
        Set(value As Integer)
            mMoveCount = value
        End Set
    End Property

    Public Property GameControl As GameState
        Get
            Return mCurrentGameState
        End Get
        Set(value As GameState)
            mCurrentGameState = value
        End Set
    End Property

    Public Property ArrayMoves As Player()
        Get
            Return mBoardState
        End Get
        Set(value As Player())
            mBoardState = value
        End Set
    End Property

    Public Sub New()
        InitializeGameData()
    End Sub

    Public Sub InitializeGameData()
        ReDim mArrayMoves(8)
        For i As Integer = 0 To mArrayMoves.Length - 1
            mArrayMoves(i) = 0
        Next
        ReDim mBoardState(8)
        mCurrentPlayerFlag = Player.User
        mMoveCount = 0
        mCurrentGameState = GameState.Active
    End Sub

    Public Sub InitializeControls(listButtons As List(Of Button), grbTicTacToe As GroupBox)
        For Each button As Button In listButtons
            button.Text = String.Empty
        Next
        EnableControls(grbTicTacToe)
    End Sub

    Public Sub DisableControls(grbTicTacToe As GroupBox)
        grbTicTacToe.Enabled = False
    End Sub

    Public Sub EnableControls(grbTicTacToe As GroupBox)
        grbTicTacToe.Enabled = True
    End Sub

    Public Function CheckWinner(listButtons As List(Of Button), grbTicTacToe As GroupBox) As GameState
        For line As Integer = 0 To WinningLines.GetLength(0) - 1
            Dim cell1 As Player = mBoardState(WinningLines(line, 0))
            Dim cell2 As Player = mBoardState(WinningLines(line, 1))
            Dim cell3 As Player = mBoardState(WinningLines(line, 2))

            If cell1 <> Player.None AndAlso cell1 = cell2 AndAlso cell2 = cell3 Then
                MessageBox.Show("¡Ganó " & FlagForPlayer(cell1) & "!", "Resultado")
                DisableControls(grbTicTacToe)
                Return GameState.GameOver
            End If
        Next

        If mMoveCount = 9 Then
            MessageBox.Show("¡Empate!", "Resultado")
            DisableControls(grbTicTacToe)
            Return GameState.GameOver
        End If

        Return GameState.Active
    End Function

    Private Function FlagForPlayer(player As Player) As String
        If player = Player.User Then Return "X" Else Return "O"
    End Function

    Private Sub ShowUserMove(objectButton As Button)
        objectButton.Text = FlagForPlayer(Player.User)
        mBoardState(objectButton.TabIndex) = Player.User
        mMoveCount += 1
        mCurrentPlayerFlag = Player.NPC
        mArrayMoves(objectButton.TabIndex) = 1
    End Sub

    Public Function PlayUser(objectButton As Button, listButtons As List(Of Button), grbTicTacToe As GroupBox) As Boolean
        If objectButton.Text = String.Empty AndAlso mCurrentGameState = GameState.Active Then
            If mCurrentPlayerFlag = Player.User Then
                ShowUserMove(objectButton)
                mCurrentGameState = CheckWinner(listButtons, grbTicTacToe)
                Return True
            End If
        End If
        Return False
    End Function

    Private Function GenerateRandomNPCMove(ListButtons As List(Of Button)) As Integer
        Dim index As Integer = 0
        Dim RandomNumber As New Random()
        Do
            index = RandomNumber.Next(0, 9)
            If mArrayMoves(index) = 0 AndAlso index < mArrayMoves.Length Then Return index
        Loop
    End Function

    Private Sub ShowNPCMove(listButtons As List(Of Button), index As Integer)
        listButtons(index).Text = FlagForPlayer(Player.NPC)
        mBoardState(index) = Player.NPC
        mMoveCount += 1
        mCurrentPlayerFlag = Player.User
        mArrayMoves(index) = 3
    End Sub

    Private Function HeuristicNumericalMethod(ListButtons As List(Of Button)) As Integer
        Dim index As Integer = 0
        Dim lines()() As Integer = {
            New Integer() {0, 1, 2}, New Integer() {3, 4, 5}, New Integer() {6, 7, 8},
            New Integer() {0, 3, 6}, New Integer() {1, 4, 7}, New Integer() {2, 5, 8},
            New Integer() {0, 4, 8}, New Integer() {2, 4, 6}
        }

        For Each target As Integer In New Integer() {6, 2}
            For Each line() As Integer In lines
                If mArrayMoves(line(0)) + mArrayMoves(line(1)) + mArrayMoves(line(2)) = target Then
                    If mArrayMoves(line(0)) = 0 Then Return line(0)
                    If mArrayMoves(line(1)) = 0 Then Return line(1)
                    If mArrayMoves(line(2)) = 0 Then Return line(2)
                End If
            Next
        Next

        index = GenerateRandomNPCMove(ListButtons)
        Return index
    End Function

    Public Sub PlayNPC(ListButtons As List(Of Button), grbTicTacToe As GroupBox)
        If mCurrentGameState = GameState.Active Then
            Dim index As Integer
            If mArrayMoves(4) = 0 Then
                index = CENTER_INDEX
            Else
                index = HeuristicNumericalMethod(ListButtons)
            End If
            ShowNPCMove(ListButtons, index)
            mCurrentGameState = CheckWinner(ListButtons, grbTicTacToe)
        End If
    End Sub
End Class
