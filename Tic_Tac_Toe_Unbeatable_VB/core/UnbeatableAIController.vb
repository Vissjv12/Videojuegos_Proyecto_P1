' Adaptación 1:1 de UnbeatableAIController desde Python a VB.NET / Windows Forms.
'
' Conserva exactamente las mismas regiones, enumeraciones, variables,
' propiedades, métodos, orden, indentación y modelo matemático heurístico.

Imports System
Imports System.Collections.Generic
Imports System.Windows.Forms

#Region "Project Enumerations"

Public Enum Player
    ' Enumeration representing the gamer and the NPC.
    None = 0  ' Represents an empty cell.
    User = 1  ' Represents the user's move (X)
    NPC = 2   ' Represents the NPC's move (O)
End Enum

Public Enum GameState
    ' Enumeration representing the state of the game.
    GameOver = 0  ' Represents the end of the game
    Active = 1    ' Represents the continuity of the game
End Enum

#End Region

Public Class UnbeatableAIController

#Region "Class Members"

    ' Member Data (Class Attributes).
    Private mCurrentPlayerFlag As Player
    Private mMoveCount As Integer
    Private mCurrentGameState As GameState
    Private mBoardState As Player()
    Private mHeuristicSum As Integer
    Private mArrayMoves As Integer()

    ' Define constants for cell indices for better readability (used in PlayNPC)
    Private Const CENTER_INDEX As Integer = 4
    Private Shared ReadOnly CORNER_INDICES As Integer() = {0, 2, 6, 8}
    Private Shared ReadOnly SIDE_INDICES As Integer() = {1, 3, 5, 7}

    ' Define all possible winning lines
    Private Shared ReadOnly WinningLines As Integer()() = {
        New Integer() {0, 1, 2}, ' Rows
        New Integer() {3, 4, 5},
        New Integer() {6, 7, 8},
        New Integer() {0, 3, 6}, ' Columns
        New Integer() {1, 4, 7},
        New Integer() {2, 5, 8},
        New Integer() {0, 4, 8}, ' Diagonals
        New Integer() {2, 4, 6}
    }

#End Region

#Region "Properties"

    Public Property Flag As String
        Get
            ' Convert enum to string for UI
            Return If(Me.mCurrentPlayerFlag = Player.User, "X", "O")
        End Get
        Set(value As String)
            Me.mCurrentPlayerFlag = If(value = "X", Player.User, Player.NPC)
        End Set
    End Property

    Public Property MoveNumber As Integer
        Get
            Return Me.mMoveCount
        End Get
        Set(value As Integer)
            Me.mMoveCount = value
        End Set
    End Property

    Public Property GameControl As GameState
        Get
            Return Me.mCurrentGameState
        End Get
        Set(value As GameState)
            Me.mCurrentGameState = value
        End Set
    End Property

    Public Property ArrayMoves As Player()
        Get
            ' Expose as Player() instead of Integer()
            Return Me.mBoardState
        End Get
        Set(value As Player())
            Me.mBoardState = value
        End Set
    End Property

#End Region

#Region "Constructors of the class"

    Public Sub New()
        ' Parameterless constructor.
        Me.InitializeGameData()  ' Use a single initialization method
    End Sub

#End Region

#Region "Game Control Methods"

    Public Sub InitializeGameData()
        ' Initializes/resets all game data to a starting state.
        Me.mArrayMoves = New Integer(8) {}
        Me.mBoardState = New Player(8) {}
        For i As Integer = 0 To 8
            Me.mArrayMoves(i) = 0
            Me.mBoardState(i) = Player.None
        Next
        Me.mCurrentPlayerFlag = Player.User  ' User (X) starts first
        Me.mMoveCount = 0
        Me.mCurrentGameState = GameState.Active
        Me.mHeuristicSum = 0
    End Sub

    Public Sub InitializeControls(
        listButtons As List(Of Button),
        grbTicTacToe As GroupBox
    )
        ' Clears the board text and enables the game board controls.
        For Each button As Button In listButtons
            button.Text = ""
        Next
        Me.EnableControls(grbTicTacToe)
    End Sub

    Public Sub DisableControls(grbTicTacToe As GroupBox)
        ' Disables the game board controls.
        For Each button As Control In grbTicTacToe.Controls
            button.Enabled = False
        Next
    End Sub

    Public Sub EnableControls(grbTicTacToe As GroupBox)
        ' Enables the game board controls.
        For Each button As Control In grbTicTacToe.Controls
            button.Enabled = True
        Next
    End Sub

    Public Function CheckWinner(
        listButtons As List(Of Button),
        grbTicTacToe As GroupBox
    ) As GameState
        ' Checks if there is a winner or a draw and updates game state.
        For Each line As Integer() In WinningLines
            ' Get the states of the three cells in the current line
            Dim cell1 As Player = Me.mBoardState(line(0))
            Dim cell2 As Player = Me.mBoardState(line(1))
            Dim cell3 As Player = Me.mBoardState(line(2))

            ' If all three cells in the line are the same AND not empty
            If (
                cell1 <> Player.None AndAlso
                cell1 = cell2 AndAlso
                cell2 = cell3
            ) Then
                MessageBox.Show(
                    $"¡Ganó {Me.FlagForPlayer(cell1)}!",
                    "Resultado",
                    MessageBoxButtons.OK,
                    MessageBoxIcon.Information
                )
                Me.DisableControls(grbTicTacToe)
                Return GameState.GameOver
            End If
        Next

        ' Check for Draw (if all cells are filled and no winner)
        If Me.mMoveCount = 9 Then  ' If 9 moves have been made, the board is full
            MessageBox.Show(
                "¡Empate!",
                "Resultado",
                MessageBoxButtons.OK,
                MessageBoxIcon.Information
            )
            Me.DisableControls(grbTicTacToe)
            Return GameState.GameOver
        End If

        ' Game is still active
        Return GameState.Active
    End Function

    Public Function FlagForPlayer(player As Player) As String
        ' Helper to convert Player enum to the corresponding string.
        Return If(player = Player.User, "X", "O")
    End Function

#End Region

#Region "Move Handling Methods"

    Public Sub ShowUserMove(objectButton As Button)
        ' Displays the user's move and updates the game state.
        objectButton.Text = Me.FlagForPlayer(Player.User)
        Me.mBoardState(objectButton.TabIndex) = Player.User
        Me.mMoveCount += 1
        Me.mCurrentPlayerFlag = Player.NPC
        Me.mArrayMoves(objectButton.TabIndex) = 1
    End Sub

    Public Function PlayUser(
        objectButton As Button,
        listButtons As List(Of Button),
        grbTicTacToe As GroupBox
    ) As Boolean
        ' Allows the user to make a move.
        ' Only allow move if the button is empty and game is active
        If (
            objectButton.Text = "" AndAlso
            Me.mCurrentGameState = GameState.Active
        ) Then
            If Me.mCurrentPlayerFlag = Player.User Then
                Me.ShowUserMove(objectButton)
                Me.mCurrentGameState = Me.CheckWinner(
                    listButtons,
                    grbTicTacToe
                )
                Return True
            End If
        End If
        Return False
    End Function

    Public Function GenerateRandomNPCMove(ListButtons As List(Of Button)) As Integer
        ' Generates a random move from all available empty cells.
        Dim index As Integer = 0
        Dim RandomNumber As New Random()

        While True
            index = RandomNumber.Next(0, 9)
            If Me.mArrayMoves(index) = 0 AndAlso index < Me.mArrayMoves.Length Then
                Return index
            End If
        End While

        Return index
    End Function

    Public Sub ShowNPCMove(listButtons As List(Of Button), index As Integer)
        ' Displays the NPC's move on the UI and updates the game state.
        listButtons(index).Text = Me.FlagForPlayer(Player.NPC)
        Me.mBoardState(index) = Player.NPC
        Me.mMoveCount += 1
        Me.mCurrentPlayerFlag = Player.User
        Me.mArrayMoves(index) = 3
    End Sub

    Public Function HeuristicNumericalMethod(ListButtons As List(Of Button)) As Integer
        ' Implements the original heuristic numerical method.
        Dim index As Integer = 0
        If Me.mArrayMoves(0) + Me.mArrayMoves(1) + Me.mArrayMoves(2) = 6 Then
            If Me.mArrayMoves(0) = 0 Then
                index = 0
            ElseIf Me.mArrayMoves(1) = 0 Then
                index = 1
            ElseIf Me.mArrayMoves(2) = 0 Then
                index = 2
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(0) +
                Me.mArrayMoves(1) +
                Me.mArrayMoves(2)
            )
            Return index
        ElseIf Me.mArrayMoves(3) + Me.mArrayMoves(4) + Me.mArrayMoves(5) = 6 Then
            If Me.mArrayMoves(3) = 0 Then
                index = 3
            ElseIf Me.mArrayMoves(4) = 0 Then
                index = 4
            ElseIf Me.mArrayMoves(5) = 0 Then
                index = 5
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(3) +
                Me.mArrayMoves(4) +
                Me.mArrayMoves(5)
            )
            Return index
        ElseIf Me.mArrayMoves(6) + Me.mArrayMoves(7) + Me.mArrayMoves(8) = 6 Then
            If Me.mArrayMoves(6) = 0 Then
                index = 6
            ElseIf Me.mArrayMoves(7) = 0 Then
                index = 7
            ElseIf Me.mArrayMoves(8) = 0 Then
                index = 8
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(6) +
                Me.mArrayMoves(7) +
                Me.mArrayMoves(8)
            )
            Return index
        ElseIf Me.mArrayMoves(0) + Me.mArrayMoves(3) + Me.mArrayMoves(6) = 6 Then
            If Me.mArrayMoves(0) = 0 Then
                index = 0
            ElseIf Me.mArrayMoves(3) = 0 Then
                index = 3
            ElseIf Me.mArrayMoves(6) = 0 Then
                index = 6
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(0) +
                Me.mArrayMoves(3) +
                Me.mArrayMoves(6)
            )
            Return index
        ElseIf Me.mArrayMoves(1) + Me.mArrayMoves(4) + Me.mArrayMoves(7) = 6 Then
            If Me.mArrayMoves(1) = 0 Then
                index = 1
            ElseIf Me.mArrayMoves(4) = 0 Then
                index = 4
            ElseIf Me.mArrayMoves(7) = 0 Then
                index = 7
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(1) +
                Me.mArrayMoves(4) +
                Me.mArrayMoves(7)
            )
            Return index
        ElseIf Me.mArrayMoves(2) + Me.mArrayMoves(5) + Me.mArrayMoves(8) = 6 Then
            If Me.mArrayMoves(2) = 0 Then
                index = 2
            ElseIf Me.mArrayMoves(5) = 0 Then
                index = 5
            ElseIf Me.mArrayMoves(8) = 0 Then
                index = 8
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(2) +
                Me.mArrayMoves(5) +
                Me.mArrayMoves(8)
            )
            Return index
        ElseIf Me.mArrayMoves(0) + Me.mArrayMoves(4) + Me.mArrayMoves(8) = 6 Then
            If Me.mArrayMoves(0) = 0 Then
                index = 0
            ElseIf Me.mArrayMoves(4) = 0 Then
                index = 4
            ElseIf Me.mArrayMoves(8) = 0 Then
                index = 8
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(0) +
                Me.mArrayMoves(4) +
                Me.mArrayMoves(8)
            )
            Return index
        ElseIf Me.mArrayMoves(2) + Me.mArrayMoves(4) + Me.mArrayMoves(6) = 6 Then
            If Me.mArrayMoves(2) = 0 Then
                index = 2
            ElseIf Me.mArrayMoves(4) = 0 Then
                index = 4
            ElseIf Me.mArrayMoves(6) = 0 Then
                index = 6
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(2) +
                Me.mArrayMoves(4) +
                Me.mArrayMoves(6)
            )
            Return index
        ElseIf Me.mArrayMoves(0) + Me.mArrayMoves(1) + Me.mArrayMoves(2) = 2 Then
            If Me.mArrayMoves(0) = 0 Then
                index = 0
            ElseIf Me.mArrayMoves(1) = 0 Then
                index = 1
            ElseIf Me.mArrayMoves(2) = 0 Then
                index = 2
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(0) +
                Me.mArrayMoves(1) +
                Me.mArrayMoves(2)
            )
            Return index
        ElseIf Me.mArrayMoves(3) + Me.mArrayMoves(4) + Me.mArrayMoves(5) = 2 Then
            If Me.mArrayMoves(3) = 0 Then
                index = 3
            ElseIf Me.mArrayMoves(4) = 0 Then
                index = 4
            ElseIf Me.mArrayMoves(5) = 0 Then
                index = 5
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(3) +
                Me.mArrayMoves(4) +
                Me.mArrayMoves(5)
            )
            Return index
        ElseIf Me.mArrayMoves(6) + Me.mArrayMoves(7) + Me.mArrayMoves(8) = 2 Then
            If Me.mArrayMoves(6) = 0 Then
                index = 6
            ElseIf Me.mArrayMoves(7) = 0 Then
                index = 7
            ElseIf Me.mArrayMoves(8) = 0 Then
                index = 8
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(6) +
                Me.mArrayMoves(7) +
                Me.mArrayMoves(8)
            )
            Return index
        ElseIf Me.mArrayMoves(0) + Me.mArrayMoves(3) + Me.mArrayMoves(6) = 2 Then
            If Me.mArrayMoves(0) = 0 Then
                index = 0
            ElseIf Me.mArrayMoves(3) = 0 Then
                index = 3
            ElseIf Me.mArrayMoves(6) = 0 Then
                index = 6
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(0) +
                Me.mArrayMoves(3) +
                Me.mArrayMoves(6)
            )
            Return index
        ElseIf Me.mArrayMoves(1) + Me.mArrayMoves(4) + Me.mArrayMoves(7) = 2 Then
            If Me.mArrayMoves(1) = 0 Then
                index = 1
            ElseIf Me.mArrayMoves(4) = 0 Then
                index = 4
            ElseIf Me.mArrayMoves(7) = 0 Then
                index = 7
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(1) +
                Me.mArrayMoves(4) +
                Me.mArrayMoves(7)
            )
            Return index
        ElseIf Me.mArrayMoves(2) + Me.mArrayMoves(5) + Me.mArrayMoves(8) = 2 Then
            If Me.mArrayMoves(2) = 0 Then
                index = 2
            ElseIf Me.mArrayMoves(5) = 0 Then
                index = 5
            ElseIf Me.mArrayMoves(8) = 0 Then
                index = 8
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(2) +
                Me.mArrayMoves(5) +
                Me.mArrayMoves(8)
            )
            Return index
        ElseIf Me.mArrayMoves(0) + Me.mArrayMoves(4) + Me.mArrayMoves(8) = 2 Then
            If Me.mArrayMoves(0) = 0 Then
                index = 0
            ElseIf Me.mArrayMoves(4) = 0 Then
                index = 4
            ElseIf Me.mArrayMoves(8) = 0 Then
                index = 8
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(0) +
                Me.mArrayMoves(4) +
                Me.mArrayMoves(8)
            )
            Return index
        ElseIf Me.mArrayMoves(2) + Me.mArrayMoves(4) + Me.mArrayMoves(6) = 2 Then
            If Me.mArrayMoves(2) = 0 Then
                index = 2
            ElseIf Me.mArrayMoves(4) = 0 Then
                index = 4
            ElseIf Me.mArrayMoves(6) = 0 Then
                index = 6
            End If
            Me.mHeuristicSum = (
                Me.mArrayMoves(2) +
                Me.mArrayMoves(4) +
                Me.mArrayMoves(6)
            )
            Return index
        ElseIf Me.mArrayMoves(0) + Me.mArrayMoves(4) + Me.mArrayMoves(8) = 5 Then
            If Me.mArrayMoves(2) = 0 Then
                index = 2
            ElseIf Me.mArrayMoves(6) = 0 Then
                index = 6
            Else
                index = Me.GenerateRandomNPCMove(ListButtons)
            End If
            Me.mHeuristicSum = 5
            Return index
        ElseIf Me.mArrayMoves(2) + Me.mArrayMoves(4) + Me.mArrayMoves(6) = 5 Then
            If Me.mArrayMoves(0) = 0 Then
                index = 0
            ElseIf Me.mArrayMoves(8) = 0 Then
                index = 8
            Else
                index = Me.GenerateRandomNPCMove(ListButtons)
            End If
            Me.mHeuristicSum = 5
            Return index
        ElseIf (
            Me.mArrayMoves(1) + Me.mArrayMoves(3) = 2 AndAlso
            Me.mArrayMoves(0) = 0
        ) Then
            Me.mHeuristicSum = 2
            index = CORNER_INDICES(0)
            Return index
        ElseIf (
            Me.mArrayMoves(1) + Me.mArrayMoves(5) = 2 AndAlso
            Me.mArrayMoves(2) = 0
        ) Then
            Me.mHeuristicSum = 2
            index = CORNER_INDICES(1)
            Return index
        ElseIf (
            Me.mArrayMoves(3) + Me.mArrayMoves(7) = 2 AndAlso
            Me.mArrayMoves(6) = 0
        ) Then
            Me.mHeuristicSum = 2
            index = CORNER_INDICES(2)
            Return index
        ElseIf (
            Me.mArrayMoves(5) + Me.mArrayMoves(7) = 2 AndAlso
            Me.mArrayMoves(8) = 0
        ) Then
            Me.mHeuristicSum = 2
            index = CORNER_INDICES(3)
            Return index
        Else
            index = Me.GenerateRandomNPCMove(ListButtons)
            Return index
        End If
    End Function

    Public Sub PlayNPC(
        ListButtons As List(Of Button),
        grbTicTacToe As GroupBox
    )
        ' Orchestrates the NPC's turn using the original heuristic rules.
        Dim index As Integer = 0
        Dim RandomNumber As New Random()

        If Me.mCurrentGameState = GameState.Active Then
            If Me.MoveNumber = 1 Then
                If Me.mArrayMoves(4) = 0 Then
                    index = CENTER_INDEX
                    Me.ShowNPCMove(ListButtons, index)
                    Me.mCurrentGameState = Me.CheckWinner(
                        ListButtons,
                        grbTicTacToe
                    )
                    Return
                End If

                While True
                    index = RandomNumber.Next(0, 9)
                    If (
                        Me.mArrayMoves(index) = 0 AndAlso
                        (
                            index = CORNER_INDICES(0) OrElse
                            index = CORNER_INDICES(1) OrElse
                            index = CORNER_INDICES(2) OrElse
                            index = CORNER_INDICES(3)
                        )
                    ) Then
                        Me.ShowNPCMove(ListButtons, index)
                        Me.mCurrentGameState = Me.CheckWinner(
                            ListButtons,
                            grbTicTacToe
                        )
                        Return
                    End If
                End While
            Else  ' (MoveNumber <> 1)
                If Me.mArrayMoves(4) = 0 Then
                    index = CENTER_INDEX
                    Me.ShowNPCMove(ListButtons, index)
                    Me.mCurrentGameState = Me.CheckWinner(
                        ListButtons,
                        grbTicTacToe
                    )
                    Return
                Else
                    index = Me.HeuristicNumericalMethod(ListButtons)
                    If Me.mArrayMoves(4) = 3 AndAlso Me.mHeuristicSum = 5 Then
                        While True
                            index = RandomNumber.Next(0, 9)
                            If (
                                Me.mArrayMoves(index) = 0 AndAlso
                                (
                                    index = SIDE_INDICES(0) OrElse
                                    index = SIDE_INDICES(1) OrElse
                                    index = SIDE_INDICES(2) OrElse
                                    index = SIDE_INDICES(3)
                                )
                            ) Then
                                Me.ShowNPCMove(ListButtons, index)
                                Me.mCurrentGameState = Me.CheckWinner(
                                    ListButtons,
                                    grbTicTacToe
                                )
                                Return
                            End If
                        End While
                    End If

                    Me.ShowNPCMove(ListButtons, index)
                    Me.mCurrentGameState = Me.CheckWinner(
                        ListButtons,
                        grbTicTacToe
                    )
                    Return
                End If
            End If
        Else
            Return
        End If
    End Sub

#End Region

End Class
