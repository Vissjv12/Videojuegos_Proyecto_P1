using System.Diagnostics;
using System.Reflection;
using System.Windows.Forms;
using WinAppTicTacToe;

internal static class Program
{
    private const int Repetitions = 50_000;
    private delegate int HeuristicDelegate(List<Button> buttons);

    [STAThread]
    private static void Main()
    {
        var controller = new UnbeatableAIController();
        var method = typeof(UnbeatableAIController).GetMethod(
            "HeuristicNumericalMethod",
            BindingFlags.Instance | BindingFlags.NonPublic);
        var movesField = typeof(UnbeatableAIController).GetField(
            "mArrayMoves",
            BindingFlags.Instance | BindingFlags.NonPublic);

        if (method is null || movesField is null)
            throw new InvalidOperationException("No se encontraron los miembros privados esperados.");

        var heuristic = (HeuristicDelegate)method.CreateDelegate(
            typeof(HeuristicDelegate),
            controller);

        var scenarios = new Dictionary<string, int[]>
        {
            ["NPC gana en fila"] = new[] { 3, 3, 0, 0, 0, 0, 0, 0, 0 },
            ["NPC bloquea al usuario"] = new[] { 1, 1, 0, 0, 0, 0, 0, 0, 0 },
            ["Decision con respaldo aleatorio"] = new[] { 1, 0, 0, 0, 3, 0, 0, 0, 0 },
        };

        var output = new List<string>
        {
            "language,scenario,average_ns,repetitions",
        };
        foreach (var scenario in scenarios)
        {
            movesField.SetValue(controller, scenario.Value.ToArray());
            var buttons = new List<Button>();

            for (var i = 0; i < 1_000; i++)
                heuristic(buttons);

            var stopwatch = Stopwatch.StartNew();
            for (var i = 0; i < Repetitions; i++)
                heuristic(buttons);
            stopwatch.Stop();

            var averageNanoseconds = stopwatch.Elapsed.TotalNanoseconds / Repetitions;
            output.Add($"C#,\"{scenario.Key}\",{averageNanoseconds:R},{Repetitions}");
        }

        var outputPath = Path.GetFullPath(
            Path.Combine(AppContext.BaseDirectory, "../../../../dynamic_csharp.csv"));
        File.WriteAllLines(outputPath, output);
        Console.WriteLine($"Resultados guardados en: {outputPath}");
    }
}
