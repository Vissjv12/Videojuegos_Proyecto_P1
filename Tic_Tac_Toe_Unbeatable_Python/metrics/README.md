# Repetición de las métricas

Estas mediciones comparan únicamente el controlador `UnbeatableAIController`, porque es la unidad equivalente entre C# y Python. El archivo C# original se enlaza desde el arnés; no se copia ni se modifica.

## 1. Métricas estáticas y Python

Desde la carpeta `Tic_Tac_Toe_Unbeatable_Python`:

```powershell
& ".\.venv\Scripts\python.exe" "metrics\measure_metrics.py"
```

El comando actualiza:

- `static_metrics.csv` y `static_metrics.svg`.
- `dynamic_python.csv`.
- `dynamic_metrics.svg`.
- `metrics_report.md`.

## 2. Medición C# original

El arnés auxiliar está en `metrics\csharp_benchmark`. Ejecutarlo desde Visual Studio:

1. Abrir `csharp_benchmark.csproj`.
2. Seleccionar la configuración `Release`.
3. Establecer el proyecto como proyecto de inicio.
4. Ejecutar sin depuración (`Ctrl+F5`).

También puede ejecutarse desde la terminal:

```powershell
dotnet run --project ".\metrics\csharp_benchmark\csharp_benchmark.csproj" -c Release
```

El proyecto enlaza el archivo original `WinAppTicTacToe\WinAppTicToe\UnbeatableAIController.cs` y guarda automáticamente `metrics\dynamic_csharp.csv`.

Después de obtener el CSV C#, volver a ejecutar `measure_metrics.py` para actualizar `dynamic_metrics.svg` y `metrics_report.md`.

## 3. Interpretación

No se deben presentar los microsegundos como una propiedad universal de Python o C#. Son resultados de este equipo, versión del runtime y configuración `Release`. El valor principal para documentar la adaptación es la conservación de los métodos lógicos, las decisiones y los escenarios funcionales; el tiempo es una comparación experimental complementaria.
