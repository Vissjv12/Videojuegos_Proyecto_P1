Imports System.Collections.Generic
Imports System.Drawing
Imports System.Windows.Forms

Public Class frmTicTacToe
    Inherits Form

    Private ListButtons As New List(Of Button)()
    Private MediumAI As New MediumAIController()
    Private ControlPlayer As Boolean
    Private grbTicTacToe As New GroupBox()
    Private btnNew As New Button()
    Private btnExit As New Button()

    Public Sub New()
        InitializeComponent()
        InsertDataList()
        InitializeGame()
    End Sub

    Private Sub InitializeComponent()
        Me.Text = "Tic-Tac-Toe"
        Me.ClientSize = New Size(285, 430)
        Me.FormBorderStyle = FormBorderStyle.FixedSingle
        Me.MaximizeBox = False
        Me.StartPosition = FormStartPosition.CenterScreen

        grbTicTacToe.Text = ""
        grbTicTacToe.Location = New Point(10, 20)
        grbTicTacToe.Size = New Size(265, 270)

        For i As Integer = 0 To 8
            Dim button As New Button()
            button.Name = "btnTicTacToe" & (i + 1).ToString()
            button.TabIndex = i
            button.Font = New Font("Arial", 20.0F, FontStyle.Bold)
            button.Size = New Size(70, 70)
            button.Location = New Point(25 + (i Mod 3) * 78, 20 + (i \ 3) * 78)
            AddHandler button.Click, AddressOf BoardButton_Click
            grbTicTacToe.Controls.Add(button)
        Next

        btnNew.Text = "New"
        btnNew.Location = New Point(30, 315)
        btnNew.Size = New Size(90, 30)
        AddHandler btnNew.Click, AddressOf btnNew_Click

        btnExit.Text = "Exit"
        btnExit.Location = New Point(145, 315)
        btnExit.Size = New Size(90, 30)
        AddHandler btnExit.Click, AddressOf btnExit_Click

        Me.Controls.Add(grbTicTacToe)
        Me.Controls.Add(btnNew)
        Me.Controls.Add(btnExit)
    End Sub

    Private Sub InsertDataList()
        For i As Integer = 0 To 8
            ListButtons.Add(DirectCast(grbTicTacToe.Controls(i), Button))
        Next
        ListButtons.Sort(Function(first, second) first.TabIndex.CompareTo(second.TabIndex))
    End Sub

    Private Sub InitializeGame()
        MediumAI.InitializeGameData()
        MediumAI.InitializeControls(ListButtons, grbTicTacToe)
    End Sub

    Private Sub BoardButton_Click(sender As Object, e As EventArgs)
        Dim clickedButton As Button = DirectCast(sender, Button)
        ControlPlayer = MediumAI.PlayUser(clickedButton, ListButtons, grbTicTacToe)
        If ControlPlayer = True Then MediumAI.PlayNPC(ListButtons, grbTicTacToe)
    End Sub

    Private Sub btnNew_Click(sender As Object, e As EventArgs)
        InitializeGame()
    End Sub

    Private Sub btnExit_Click(sender As Object, e As EventArgs)
        Me.Close()
    End Sub
End Class
