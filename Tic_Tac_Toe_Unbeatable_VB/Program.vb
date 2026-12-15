' Punto de entrada equivalente a main.py / Program.cs.

Imports System
Imports System.Windows.Forms

Friend Module Program

    <STAThread()>
    Friend Sub Main()
        Application.EnableVisualStyles()
        Application.SetCompatibleTextRenderingDefault(False)
        Dim applicationForm As New frmTicTacToe()
        Application.Run(applicationForm)
    End Sub

End Module
