''' <summary>
''' Punto de entrada de la aplicación.
''' Equivalente a Program.cs (C#) y a main.py (Python).
''' </summary>
Module Program

    <STAThread>
    Sub Main()
        Application.EnableVisualStyles()
        Application.SetCompatibleTextRenderingDefault(False)
        Application.Run(New frmTicTacToe())
    End Sub

End Module
