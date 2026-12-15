' Equivalente VB.NET de ui/frm_tictactoe_designer.py (frmTicTacToe.Designer).

Imports System
Imports System.Drawing
Imports System.IO
Imports System.Windows.Forms

<Global.Microsoft.VisualBasic.CompilerServices.DesignerGenerated()>
Partial Class frmTicTacToe
    Inherits System.Windows.Forms.Form

#Region "Windows Form Designer generated code"

    ' Controles del formulario equivalentes al diseñador original.
    Friend mnuTicTacToe As MenuStrip
    Friend mnuFile As ToolStripMenuItem
    Friend mnuHelp As ToolStripMenuItem
    Friend mnuView As ToolStripMenuItem

    Friend grbInformation As GroupBox
    Friend picCharacter As PictureBox
    Friend lblInformation As Label

    Friend grbTicTacToe As GroupBox
    Friend btnTicTacToe1 As Button
    Friend btnTicTacToe2 As Button
    Friend btnTicTacToe3 As Button
    Friend btnTicTacToe4 As Button
    Friend btnTicTacToe5 As Button
    Friend btnTicTacToe6 As Button
    Friend btnTicTacToe7 As Button
    Friend btnTicTacToe8 As Button
    Friend btnTicTacToe9 As Button

    Friend grbOptions As GroupBox
    Friend btnNew As Button
    Friend btnExit As Button

    Private Sub InitializeComponent()
        ' Construye los controles equivalentes al diseñador original.
        Me.Text = "Tic-Tac-Toe"
        Me.ClientSize = New Size(279, 420)
        Me.FormBorderStyle = FormBorderStyle.FixedSingle
        Me.MaximizeBox = False
        Me.StartPosition = FormStartPosition.CenterScreen

        ' MenuStrip equivalente al menú del formulario original.
        Me.mnuTicTacToe = New MenuStrip()

        Me.mnuFile = New ToolStripMenuItem("Archivo")
        Me.mnuFile.DropDownItems.Add(New ToolStripMenuItem("Nuevo"))
        Me.mnuFile.DropDownItems.Add(New ToolStripSeparator())
        Me.mnuFile.DropDownItems.Add(New ToolStripMenuItem("Salir"))
        Me.mnuTicTacToe.Items.Add(Me.mnuFile)

        Me.mnuHelp = New ToolStripMenuItem("Ayuda")
        Me.mnuHelp.DropDownItems.Add(New ToolStripMenuItem("Acerca de..."))
        Me.mnuHelp.DropDownItems.Add(New ToolStripSeparator())
        Me.mnuHelp.DropDownItems.Add(New ToolStripMenuItem("Contenido"))
        Me.mnuTicTacToe.Items.Add(Me.mnuHelp)

        Me.mnuView = New ToolStripMenuItem("Ver")
        Me.mnuView.DropDownItems.Add(New ToolStripMenuItem("Puntajes"))
        Me.mnuView.DropDownItems.Add(New ToolStripSeparator())
        Me.mnuView.DropDownItems.Add(New ToolStripMenuItem("Resetear puntajes"))
        Me.mnuTicTacToe.Items.Add(Me.mnuView)

        Me.MainMenuStrip = Me.mnuTicTacToe
        Me.Controls.Add(Me.mnuTicTacToe)

        ' GroupBox de información equivalente al formulario original.
        Me.grbInformation = New GroupBox()
        Me.grbInformation.Location = New Point(9, 30)
        Me.grbInformation.Size = New Size(259, 95)
        Me.Controls.Add(Me.grbInformation)

        Me.picCharacter = Me._create_character_image()
        Me.picCharacter.Location = New Point(6, 19)
        Me.picCharacter.Size = New Size(64, 64)
        Me.grbInformation.Controls.Add(Me.picCharacter)

        Me.lblInformation = New Label()
        Me.lblInformation.Text = "Horas de diversión"
        Me.lblInformation.Font = New Font("Microsoft Sans Serif", 12.0F, FontStyle.Bold)
        Me.lblInformation.AutoSize = True
        Me.lblInformation.Location = New Point(76, 45)
        Me.grbInformation.Controls.Add(Me.lblInformation)

        ' GroupBox del tablero equivalente a grbTicTacToe.
        Me.grbTicTacToe = New GroupBox()
        Me.grbTicTacToe.Location = New Point(9, 132)
        Me.grbTicTacToe.Size = New Size(259, 225)
        Me.Controls.Add(Me.grbTicTacToe)

        Me.btnTicTacToe1 = Me._create_board_button(30, 19, AddressOf Me.btnTicTacToe1_Click, 0)
        Me.btnTicTacToe2 = Me._create_board_button(96, 19, AddressOf Me.btnTicTacToe2_Click, 1)
        Me.btnTicTacToe3 = Me._create_board_button(162, 19, AddressOf Me.btnTicTacToe3_Click, 2)
        Me.btnTicTacToe4 = Me._create_board_button(30, 85, AddressOf Me.btnTicTacToe4_Click, 3)
        Me.btnTicTacToe5 = Me._create_board_button(96, 85, AddressOf Me.btnTicTacToe5_Click, 4)
        Me.btnTicTacToe6 = Me._create_board_button(162, 85, AddressOf Me.btnTicTacToe6_Click, 5)
        Me.btnTicTacToe7 = Me._create_board_button(30, 151, AddressOf Me.btnTicTacToe7_Click, 6)
        Me.btnTicTacToe8 = Me._create_board_button(96, 151, AddressOf Me.btnTicTacToe8_Click, 7)
        Me.btnTicTacToe9 = Me._create_board_button(162, 151, AddressOf Me.btnTicTacToe9_Click, 8)

        ' GroupBox de opciones equivalente a grbOptions.
        Me.grbOptions = New GroupBox()
        Me.grbOptions.Location = New Point(10, 363)
        Me.grbOptions.Size = New Size(259, 52)
        Me.Controls.Add(Me.grbOptions)

        Me.btnNew = New Button()
        Me.btnNew.Text = "Nuevo"
        Me.btnNew.Location = New Point(30, 19)
        Me.btnNew.Size = New Size(88, 23)
        AddHandler Me.btnNew.Click, AddressOf Me.btnNew_Click
        Me.grbOptions.Controls.Add(Me.btnNew)

        Me.btnExit = New Button()
        Me.btnExit.Text = "Salir"
        Me.btnExit.Location = New Point(135, 19)
        Me.btnExit.Size = New Size(87, 23)
        AddHandler Me.btnExit.Click, AddressOf Me.btnExit_Click
        Me.grbOptions.Controls.Add(Me.btnExit)
    End Sub

    Private Function _create_board_button(
        x As Integer,
        y As Integer,
        command As EventHandler,
        TabIndex As Integer
    ) As Button
        ' Crea un botón del tablero con las dimensiones del diseño original.
        Dim button As New Button()
        button.Font = New Font("Ravie", 20.0F, FontStyle.Bold)
        button.TabIndex = TabIndex
        button.Location = New Point(x, y)
        button.Size = New Size(60, 60)
        AddHandler button.Click, command
        Me.grbTicTacToe.Controls.Add(button)
        Return button
    End Function

    Private Function _create_character_image() As PictureBox
        ' Carga la imagen existente y conserva el área visual del formulario.
        Dim pictureBox As New PictureBox()
        pictureBox.SizeMode = PictureBoxSizeMode.StretchImage
        Dim image_path As String = Path.Combine(
            AppContext.BaseDirectory,
            "resources",
            "pocoyo-bailando.gif"
        )

        Try
            If File.Exists(image_path) Then
                Me._character_image = Image.FromFile(image_path)
                pictureBox.Image = Me._character_image
            End If
        Catch
            pictureBox.Image = Nothing
        End Try

        Return pictureBox
    End Function

#End Region

End Class
