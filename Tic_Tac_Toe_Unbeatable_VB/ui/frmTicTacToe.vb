' Adaptación 1:1 de frmTicTacToe desde Python/Tkinter a VB.NET / Windows Forms.
'
' La clase conserva la organización exacta del formulario original y delega
' la lógica de la partida a UnbeatableAIController.

Imports System
Imports System.Collections.Generic
Imports System.Drawing
Imports System.Windows.Forms

Public Partial Class frmTicTacToe
    ' Formulario principal equivalente a frmTicTacToe de Windows Forms.

    Private ListButtons As List(Of Button)
    Private UnbeatableAI As UnbeatableAIController
    Private ControlPlayer As Boolean
    Private _character_image As Image

    Public Sub New(Optional UnbeatableAI As UnbeatableAIController = Nothing)
        MyBase.New()

        Me.ListButtons = New List(Of Button)()
        Me.UnbeatableAI = If(
            UnbeatableAI IsNot Nothing,
            UnbeatableAI,
            New UnbeatableAIController()
        )
        Me.ControlPlayer = False
        Me._character_image = Nothing

        Me.InitializeComponent()
        Me.InsertDataList()
        Me.InitializeGame()
    End Sub

    Public Sub InsertDataList()
        ' Lista enlazada con 9 nodos (array dinámico de objetos).
        Me.ListButtons.Add(Me.btnTicTacToe1)  ' nodo 0
        Me.ListButtons.Add(Me.btnTicTacToe2)  ' nodo 1
        Me.ListButtons.Add(Me.btnTicTacToe3)  ' nodo 2
        Me.ListButtons.Add(Me.btnTicTacToe4)  ' nodo 3
        Me.ListButtons.Add(Me.btnTicTacToe5)  ' nodo 4
        Me.ListButtons.Add(Me.btnTicTacToe6)  ' nodo 5
        Me.ListButtons.Add(Me.btnTicTacToe7)  ' nodo 6
        Me.ListButtons.Add(Me.btnTicTacToe8)  ' nodo 7
        Me.ListButtons.Add(Me.btnTicTacToe9)  ' nodo 8
    End Sub

    Public Sub InitializeGame()
        Me.UnbeatableAI.InitializeGameData()
        Me.UnbeatableAI.InitializeControls(
            Me.ListButtons,
            Me.grbTicTacToe
        )
    End Sub

    Private Sub btnTicTacToe1_Click(sender As Object, e As EventArgs)
        Me.ControlPlayer = Me.UnbeatableAI.PlayUser(
            Me.btnTicTacToe1,
            Me.ListButtons,
            Me.grbTicTacToe
        )
        If Me.ControlPlayer = True Then
            Me.UnbeatableAI.PlayNPC(Me.ListButtons, Me.grbTicTacToe)
        End If
    End Sub

    Private Sub btnTicTacToe2_Click(sender As Object, e As EventArgs)
        Me.ControlPlayer = Me.UnbeatableAI.PlayUser(
            Me.btnTicTacToe2,
            Me.ListButtons,
            Me.grbTicTacToe
        )
        If Me.ControlPlayer = True Then
            Me.UnbeatableAI.PlayNPC(Me.ListButtons, Me.grbTicTacToe)
        End If
    End Sub

    Private Sub btnTicTacToe3_Click(sender As Object, e As EventArgs)
        Me.ControlPlayer = Me.UnbeatableAI.PlayUser(
            Me.btnTicTacToe3,
            Me.ListButtons,
            Me.grbTicTacToe
        )
        If Me.ControlPlayer = True Then
            Me.UnbeatableAI.PlayNPC(Me.ListButtons, Me.grbTicTacToe)
        End If
    End Sub

    Private Sub btnTicTacToe4_Click(sender As Object, e As EventArgs)
        Me.ControlPlayer = Me.UnbeatableAI.PlayUser(
            Me.btnTicTacToe4,
            Me.ListButtons,
            Me.grbTicTacToe
        )
        If Me.ControlPlayer = True Then
            Me.UnbeatableAI.PlayNPC(Me.ListButtons, Me.grbTicTacToe)
        End If
    End Sub

    Private Sub btnTicTacToe5_Click(sender As Object, e As EventArgs)
        Me.ControlPlayer = Me.UnbeatableAI.PlayUser(
            Me.btnTicTacToe5,
            Me.ListButtons,
            Me.grbTicTacToe
        )
        If Me.ControlPlayer = True Then
            Me.UnbeatableAI.PlayNPC(Me.ListButtons, Me.grbTicTacToe)
        End If
    End Sub

    Private Sub btnTicTacToe6_Click(sender As Object, e As EventArgs)
        Me.ControlPlayer = Me.UnbeatableAI.PlayUser(
            Me.btnTicTacToe6,
            Me.ListButtons,
            Me.grbTicTacToe
        )
        If Me.ControlPlayer = True Then
            Me.UnbeatableAI.PlayNPC(Me.ListButtons, Me.grbTicTacToe)
        End If
    End Sub

    Private Sub btnTicTacToe7_Click(sender As Object, e As EventArgs)
        Me.ControlPlayer = Me.UnbeatableAI.PlayUser(
            Me.btnTicTacToe7,
            Me.ListButtons,
            Me.grbTicTacToe
        )
        If Me.ControlPlayer = True Then
            Me.UnbeatableAI.PlayNPC(Me.ListButtons, Me.grbTicTacToe)
        End If
    End Sub

    Private Sub btnTicTacToe8_Click(sender As Object, e As EventArgs)
        Me.ControlPlayer = Me.UnbeatableAI.PlayUser(
            Me.btnTicTacToe8,
            Me.ListButtons,
            Me.grbTicTacToe
        )
        If Me.ControlPlayer = True Then
            Me.UnbeatableAI.PlayNPC(Me.ListButtons, Me.grbTicTacToe)
        End If
    End Sub

    Private Sub btnTicTacToe9_Click(sender As Object, e As EventArgs)
        Me.ControlPlayer = Me.UnbeatableAI.PlayUser(
            Me.btnTicTacToe9,
            Me.ListButtons,
            Me.grbTicTacToe
        )
        If Me.ControlPlayer = True Then
            Me.UnbeatableAI.PlayNPC(Me.ListButtons, Me.grbTicTacToe)
        End If
    End Sub

    Private Sub btnNew_Click(sender As Object, e As EventArgs)
        Me.InitializeGame()
    End Sub

    Private Sub btnExit_Click(sender As Object, e As EventArgs)
        Me.Close()
    End Sub

End Class
