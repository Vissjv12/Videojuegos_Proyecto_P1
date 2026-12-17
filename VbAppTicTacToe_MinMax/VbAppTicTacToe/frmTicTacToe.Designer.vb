<Global.Microsoft.VisualBasic.CompilerServices.DesignerGenerated()>
Partial Class frmTicTacToe
    Inherits System.Windows.Forms.Form

    'Form reemplaza a Dispose para limpiar la lista de componentes.
    <System.Diagnostics.DebuggerNonUserCode()>
    Protected Overrides Sub Dispose(ByVal disposing As Boolean)
        Try
            If disposing AndAlso components IsNot Nothing Then
                components.Dispose()
            End If
        Finally
            MyBase.Dispose(disposing)
        End Try
    End Sub

    'Requerido por el Diseñador de Windows Forms
    Private components As System.ComponentModel.IContainer

    'NOTA: el Diseñador de Windows Forms necesita el siguiente procedimiento.
    'Se puede modificar usando el Diseñador de Windows Forms.
    'No lo modifique con el editor de código.
    <System.Diagnostics.DebuggerStepThrough()>
    Private Sub InitializeComponent()
        Me.components = New System.ComponentModel.Container()
        Dim resources As System.ComponentModel.ComponentResourceManager = New System.ComponentModel.ComponentResourceManager(GetType(frmTicTacToe))
        Me.btnNew = New System.Windows.Forms.Button()
        Me.grbOptions = New System.Windows.Forms.GroupBox()
        Me.btnExit = New System.Windows.Forms.Button()
        Me.btnTicTacToe9 = New System.Windows.Forms.Button()
        Me.btnTicTacToe8 = New System.Windows.Forms.Button()
        Me.btnTicTacToe7 = New System.Windows.Forms.Button()
        Me.btnTicTacToe6 = New System.Windows.Forms.Button()
        Me.btnTicTacToe5 = New System.Windows.Forms.Button()
        Me.btnTicTacToe4 = New System.Windows.Forms.Button()
        Me.btnTicTacToe3 = New System.Windows.Forms.Button()
        Me.btnTicTacToe2 = New System.Windows.Forms.Button()
        Me.btnTicTacToe1 = New System.Windows.Forms.Button()
        Me.grbTicTacToe = New System.Windows.Forms.GroupBox()
        Me.mnuTicTacToe = New System.Windows.Forms.MenuStrip()
        Me.mnuFile = New System.Windows.Forms.ToolStripMenuItem()
        Me.mnuFileNew = New System.Windows.Forms.ToolStripMenuItem()
        Me.mnuFileSeparator1 = New System.Windows.Forms.ToolStripSeparator()
        Me.mnuFileExit = New System.Windows.Forms.ToolStripMenuItem()
        Me.mnuHelp = New System.Windows.Forms.ToolStripMenuItem()
        Me.mnuHelpAbout = New System.Windows.Forms.ToolStripMenuItem()
        Me.mnuHelpSeparator1 = New System.Windows.Forms.ToolStripSeparator()
        Me.mnuHelpContent = New System.Windows.Forms.ToolStripMenuItem()
        Me.mnuView = New System.Windows.Forms.ToolStripMenuItem()
        Me.mnuViewScores = New System.Windows.Forms.ToolStripMenuItem()
        Me.mnuViewSeparator1 = New System.Windows.Forms.ToolStripSeparator()
        Me.mnuViewResetScores = New System.Windows.Forms.ToolStripMenuItem()
        Me.grbInformation = New System.Windows.Forms.GroupBox()
        Me.lblInformation = New System.Windows.Forms.Label()
        Me.picCharacter = New System.Windows.Forms.PictureBox()
        Me.tmrAIMove = New System.Windows.Forms.Timer(Me.components)
        Me.grbOptions.SuspendLayout()
        Me.grbTicTacToe.SuspendLayout()
        Me.mnuTicTacToe.SuspendLayout()
        Me.grbInformation.SuspendLayout()
        CType(Me.picCharacter, System.ComponentModel.ISupportInitialize).BeginInit()
        Me.SuspendLayout()
        '
        'btnNew
        '
        Me.btnNew.Location = New System.Drawing.Point(30, 19)
        Me.btnNew.Name = "btnNew"
        Me.btnNew.Size = New System.Drawing.Size(88, 23)
        Me.btnNew.TabIndex = 0
        Me.btnNew.Text = "Nuevo"
        Me.btnNew.UseVisualStyleBackColor = True
        '
        'grbOptions
        '
        Me.grbOptions.Controls.Add(Me.btnExit)
        Me.grbOptions.Controls.Add(Me.btnNew)
        Me.grbOptions.Location = New System.Drawing.Point(10, 363)
        Me.grbOptions.Name = "grbOptions"
        Me.grbOptions.Size = New System.Drawing.Size(259, 52)
        Me.grbOptions.TabIndex = 9
        Me.grbOptions.TabStop = False
        '
        'btnExit
        '
        Me.btnExit.Location = New System.Drawing.Point(135, 19)
        Me.btnExit.Name = "btnExit"
        Me.btnExit.Size = New System.Drawing.Size(87, 23)
        Me.btnExit.TabIndex = 1
        Me.btnExit.Text = "Salir"
        Me.btnExit.UseVisualStyleBackColor = True
        '
        'btnTicTacToe9
        '
        Me.btnTicTacToe9.Font = New System.Drawing.Font("Ravie", 20.25!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.btnTicTacToe9.Location = New System.Drawing.Point(162, 151)
        Me.btnTicTacToe9.Name = "btnTicTacToe9"
        Me.btnTicTacToe9.Size = New System.Drawing.Size(60, 60)
        Me.btnTicTacToe9.TabIndex = 8
        Me.btnTicTacToe9.Text = "0"
        Me.btnTicTacToe9.UseVisualStyleBackColor = True
        '
        'btnTicTacToe8
        '
        Me.btnTicTacToe8.Font = New System.Drawing.Font("Ravie", 20.25!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.btnTicTacToe8.Location = New System.Drawing.Point(96, 151)
        Me.btnTicTacToe8.Name = "btnTicTacToe8"
        Me.btnTicTacToe8.Size = New System.Drawing.Size(60, 60)
        Me.btnTicTacToe8.TabIndex = 7
        Me.btnTicTacToe8.UseVisualStyleBackColor = True
        '
        'btnTicTacToe7
        '
        Me.btnTicTacToe7.Font = New System.Drawing.Font("Ravie", 20.25!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.btnTicTacToe7.Location = New System.Drawing.Point(30, 151)
        Me.btnTicTacToe7.Name = "btnTicTacToe7"
        Me.btnTicTacToe7.Size = New System.Drawing.Size(60, 60)
        Me.btnTicTacToe7.TabIndex = 6
        Me.btnTicTacToe7.Text = "X"
        Me.btnTicTacToe7.UseVisualStyleBackColor = True
        '
        'btnTicTacToe6
        '
        Me.btnTicTacToe6.Font = New System.Drawing.Font("Ravie", 20.25!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.btnTicTacToe6.Location = New System.Drawing.Point(162, 85)
        Me.btnTicTacToe6.Name = "btnTicTacToe6"
        Me.btnTicTacToe6.Size = New System.Drawing.Size(60, 60)
        Me.btnTicTacToe6.TabIndex = 5
        Me.btnTicTacToe6.Text = "0"
        Me.btnTicTacToe6.UseVisualStyleBackColor = True
        '
        'btnTicTacToe5
        '
        Me.btnTicTacToe5.Font = New System.Drawing.Font("Ravie", 20.25!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.btnTicTacToe5.Location = New System.Drawing.Point(96, 85)
        Me.btnTicTacToe5.Name = "btnTicTacToe5"
        Me.btnTicTacToe5.Size = New System.Drawing.Size(60, 60)
        Me.btnTicTacToe5.TabIndex = 4
        Me.btnTicTacToe5.Text = "X"
        Me.btnTicTacToe5.UseVisualStyleBackColor = True
        '
        'btnTicTacToe4
        '
        Me.btnTicTacToe4.Font = New System.Drawing.Font("Ravie", 20.25!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.btnTicTacToe4.Location = New System.Drawing.Point(30, 85)
        Me.btnTicTacToe4.Name = "btnTicTacToe4"
        Me.btnTicTacToe4.Size = New System.Drawing.Size(60, 60)
        Me.btnTicTacToe4.TabIndex = 3
        Me.btnTicTacToe4.UseVisualStyleBackColor = True
        '
        'btnTicTacToe3
        '
        Me.btnTicTacToe3.Font = New System.Drawing.Font("Ravie", 20.25!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.btnTicTacToe3.Location = New System.Drawing.Point(162, 19)
        Me.btnTicTacToe3.Name = "btnTicTacToe3"
        Me.btnTicTacToe3.Size = New System.Drawing.Size(60, 60)
        Me.btnTicTacToe3.TabIndex = 2
        Me.btnTicTacToe3.Text = "0"
        Me.btnTicTacToe3.UseVisualStyleBackColor = True
        '
        'btnTicTacToe2
        '
        Me.btnTicTacToe2.Font = New System.Drawing.Font("Ravie", 20.25!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.btnTicTacToe2.Location = New System.Drawing.Point(96, 19)
        Me.btnTicTacToe2.Name = "btnTicTacToe2"
        Me.btnTicTacToe2.Size = New System.Drawing.Size(60, 60)
        Me.btnTicTacToe2.TabIndex = 1
        Me.btnTicTacToe2.UseVisualStyleBackColor = True
        '
        'btnTicTacToe1
        '
        Me.btnTicTacToe1.Font = New System.Drawing.Font("Ravie", 19.8!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.btnTicTacToe1.Location = New System.Drawing.Point(30, 19)
        Me.btnTicTacToe1.Name = "btnTicTacToe1"
        Me.btnTicTacToe1.Size = New System.Drawing.Size(60, 60)
        Me.btnTicTacToe1.TabIndex = 0
        Me.btnTicTacToe1.Text = "X"
        Me.btnTicTacToe1.UseVisualStyleBackColor = True
        '
        'grbTicTacToe
        '
        Me.grbTicTacToe.Controls.Add(Me.btnTicTacToe9)
        Me.grbTicTacToe.Controls.Add(Me.btnTicTacToe8)
        Me.grbTicTacToe.Controls.Add(Me.btnTicTacToe7)
        Me.grbTicTacToe.Controls.Add(Me.btnTicTacToe6)
        Me.grbTicTacToe.Controls.Add(Me.btnTicTacToe5)
        Me.grbTicTacToe.Controls.Add(Me.btnTicTacToe4)
        Me.grbTicTacToe.Controls.Add(Me.btnTicTacToe3)
        Me.grbTicTacToe.Controls.Add(Me.btnTicTacToe2)
        Me.grbTicTacToe.Controls.Add(Me.btnTicTacToe1)
        Me.grbTicTacToe.Location = New System.Drawing.Point(9, 132)
        Me.grbTicTacToe.Name = "grbTicTacToe"
        Me.grbTicTacToe.Size = New System.Drawing.Size(259, 225)
        Me.grbTicTacToe.TabIndex = 8
        Me.grbTicTacToe.TabStop = False
        '
        'mnuTicTacToe
        '
        Me.mnuTicTacToe.ImageScalingSize = New System.Drawing.Size(20, 20)
        Me.mnuTicTacToe.Items.AddRange(New System.Windows.Forms.ToolStripItem() {Me.mnuFile, Me.mnuHelp, Me.mnuView})
        Me.mnuTicTacToe.Location = New System.Drawing.Point(0, 0)
        Me.mnuTicTacToe.Name = "mnuTicTacToe"
        Me.mnuTicTacToe.Padding = New System.Windows.Forms.Padding(4, 2, 0, 2)
        Me.mnuTicTacToe.Size = New System.Drawing.Size(279, 24)
        Me.mnuTicTacToe.TabIndex = 5
        Me.mnuTicTacToe.Text = "menuStrip1"
        '
        'mnuFile
        '
        Me.mnuFile.DropDownItems.AddRange(New System.Windows.Forms.ToolStripItem() {Me.mnuFileNew, Me.mnuFileSeparator1, Me.mnuFileExit})
        Me.mnuFile.Name = "mnuFile"
        Me.mnuFile.Size = New System.Drawing.Size(60, 20)
        Me.mnuFile.Text = "Archivo"
        '
        'mnuFileNew
        '
        Me.mnuFileNew.Name = "mnuFileNew"
        Me.mnuFileNew.ShortcutKeys = CType((System.Windows.Forms.Keys.Control Or System.Windows.Forms.Keys.N), System.Windows.Forms.Keys)
        Me.mnuFileNew.Size = New System.Drawing.Size(152, 22)
        Me.mnuFileNew.Text = "Nuevo"
        '
        'mnuFileSeparator1
        '
        Me.mnuFileSeparator1.Name = "mnuFileSeparator1"
        Me.mnuFileSeparator1.Size = New System.Drawing.Size(149, 6)
        '
        'mnuFileExit
        '
        Me.mnuFileExit.Name = "mnuFileExit"
        Me.mnuFileExit.Size = New System.Drawing.Size(152, 22)
        Me.mnuFileExit.Text = "Salir"
        '
        'mnuHelp
        '
        Me.mnuHelp.DropDownItems.AddRange(New System.Windows.Forms.ToolStripItem() {Me.mnuHelpAbout, Me.mnuHelpSeparator1, Me.mnuHelpContent})
        Me.mnuHelp.Name = "mnuHelp"
        Me.mnuHelp.Size = New System.Drawing.Size(53, 20)
        Me.mnuHelp.Text = "Ayuda"
        '
        'mnuHelpAbout
        '
        Me.mnuHelpAbout.Name = "mnuHelpAbout"
        Me.mnuHelpAbout.Size = New System.Drawing.Size(135, 22)
        Me.mnuHelpAbout.Text = "Acerca de..."
        '
        'mnuHelpSeparator1
        '
        Me.mnuHelpSeparator1.Name = "mnuHelpSeparator1"
        Me.mnuHelpSeparator1.Size = New System.Drawing.Size(132, 6)
        '
        'mnuHelpContent
        '
        Me.mnuHelpContent.Name = "mnuHelpContent"
        Me.mnuHelpContent.Size = New System.Drawing.Size(135, 22)
        Me.mnuHelpContent.Text = "Contenido"
        '
        'mnuView
        '
        Me.mnuView.DropDownItems.AddRange(New System.Windows.Forms.ToolStripItem() {Me.mnuViewScores, Me.mnuViewSeparator1, Me.mnuViewResetScores})
        Me.mnuView.Name = "mnuView"
        Me.mnuView.Size = New System.Drawing.Size(35, 20)
        Me.mnuView.Text = "Ver"
        '
        'mnuViewScores
        '
        Me.mnuViewScores.Name = "mnuViewScores"
        Me.mnuViewScores.Size = New System.Drawing.Size(166, 22)
        Me.mnuViewScores.Text = "Puntajes"
        '
        'mnuViewSeparator1
        '
        Me.mnuViewSeparator1.Name = "mnuViewSeparator1"
        Me.mnuViewSeparator1.Size = New System.Drawing.Size(163, 6)
        '
        'mnuViewResetScores
        '
        Me.mnuViewResetScores.Name = "mnuViewResetScores"
        Me.mnuViewResetScores.Size = New System.Drawing.Size(166, 22)
        Me.mnuViewResetScores.Text = "Resetear puntajes"
        '
        'grbInformation
        '
        Me.grbInformation.Controls.Add(Me.lblInformation)
        Me.grbInformation.Controls.Add(Me.picCharacter)
        Me.grbInformation.Location = New System.Drawing.Point(9, 30)
        Me.grbInformation.Name = "grbInformation"
        Me.grbInformation.Size = New System.Drawing.Size(259, 95)
        Me.grbInformation.TabIndex = 6
        Me.grbInformation.TabStop = False
        '
        'lblInformation
        '
        Me.lblInformation.AutoSize = True
        Me.lblInformation.Font = New System.Drawing.Font("Microsoft Sans Serif", 12.0!, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, CType(0, Byte))
        Me.lblInformation.Location = New System.Drawing.Point(76, 45)
        Me.lblInformation.Name = "lblInformation"
        Me.lblInformation.Size = New System.Drawing.Size(158, 20)
        Me.lblInformation.TabIndex = 1
        Me.lblInformation.Text = "Horas de diversión"
        '
        'picCharacter
        '
        Me.picCharacter.Image = CType(resources.GetObject("picCharacter.Image"), System.Drawing.Image)
        Me.picCharacter.Location = New System.Drawing.Point(6, 19)
        Me.picCharacter.Name = "picCharacter"
        Me.picCharacter.Size = New System.Drawing.Size(64, 64)
        Me.picCharacter.TabIndex = 0
        Me.picCharacter.TabStop = False
        '
        'tmrAIMove
        '
        Me.tmrAIMove.Interval = 180
        '
        'frmTicTacToe
        '
        Me.AutoScaleDimensions = New System.Drawing.SizeF(6.0!, 13.0!)
        Me.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font
        Me.ClientSize = New System.Drawing.Size(279, 420)
        Me.Controls.Add(Me.grbOptions)
        Me.Controls.Add(Me.grbTicTacToe)
        Me.Controls.Add(Me.mnuTicTacToe)
        Me.Controls.Add(Me.grbInformation)
        Me.Icon = CType(resources.GetObject("$this.Icon"), System.Drawing.Icon)
        Me.MainMenuStrip = Me.mnuTicTacToe
        Me.Margin = New System.Windows.Forms.Padding(2)
        Me.Name = "frmTicTacToe"
        Me.Text = "Tic-Tac-Toe"
        Me.grbOptions.ResumeLayout(False)
        Me.grbTicTacToe.ResumeLayout(False)
        Me.mnuTicTacToe.ResumeLayout(False)
        Me.mnuTicTacToe.PerformLayout()
        Me.grbInformation.ResumeLayout(False)
        Me.grbInformation.PerformLayout()
        CType(Me.picCharacter, System.ComponentModel.ISupportInitialize).EndInit()
        Me.ResumeLayout(False)
        Me.PerformLayout()

    End Sub

    Friend WithEvents btnNew As System.Windows.Forms.Button
    Friend WithEvents grbOptions As System.Windows.Forms.GroupBox
    Friend WithEvents btnExit As System.Windows.Forms.Button
    Friend WithEvents btnTicTacToe9 As System.Windows.Forms.Button
    Friend WithEvents btnTicTacToe8 As System.Windows.Forms.Button
    Friend WithEvents btnTicTacToe7 As System.Windows.Forms.Button
    Friend WithEvents btnTicTacToe6 As System.Windows.Forms.Button
    Friend WithEvents btnTicTacToe5 As System.Windows.Forms.Button
    Friend WithEvents btnTicTacToe4 As System.Windows.Forms.Button
    Friend WithEvents btnTicTacToe3 As System.Windows.Forms.Button
    Friend WithEvents btnTicTacToe2 As System.Windows.Forms.Button
    Friend WithEvents btnTicTacToe1 As System.Windows.Forms.Button
    Friend WithEvents grbTicTacToe As System.Windows.Forms.GroupBox
    Friend WithEvents mnuTicTacToe As System.Windows.Forms.MenuStrip
    Friend WithEvents mnuFile As System.Windows.Forms.ToolStripMenuItem
    Friend WithEvents mnuFileNew As System.Windows.Forms.ToolStripMenuItem
    Friend WithEvents mnuFileSeparator1 As System.Windows.Forms.ToolStripSeparator
    Friend WithEvents mnuFileExit As System.Windows.Forms.ToolStripMenuItem
    Friend WithEvents mnuHelp As System.Windows.Forms.ToolStripMenuItem
    Friend WithEvents mnuHelpAbout As System.Windows.Forms.ToolStripMenuItem
    Friend WithEvents mnuHelpSeparator1 As System.Windows.Forms.ToolStripSeparator
    Friend WithEvents mnuHelpContent As System.Windows.Forms.ToolStripMenuItem
    Friend WithEvents mnuView As System.Windows.Forms.ToolStripMenuItem
    Friend WithEvents mnuViewScores As System.Windows.Forms.ToolStripMenuItem
    Friend WithEvents mnuViewSeparator1 As System.Windows.Forms.ToolStripSeparator
    Friend WithEvents mnuViewResetScores As System.Windows.Forms.ToolStripMenuItem
    Friend WithEvents grbInformation As System.Windows.Forms.GroupBox
    Friend WithEvents lblInformation As System.Windows.Forms.Label
    Friend WithEvents picCharacter As System.Windows.Forms.PictureBox
    Friend WithEvents tmrAIMove As System.Windows.Forms.Timer
End Class
