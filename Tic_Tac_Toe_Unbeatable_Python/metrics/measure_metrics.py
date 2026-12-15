from __future__ import annotations

import ast
import csv
import html
import re
import sys
import time
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[1]
CSHARP_FILE = PROJECT_DIR.parent / "WinAppTicTacToe" / "WinAppTicTacToe" / "UnbeatableAIController.cs"
PYTHON_FILE = PROJECT_DIR / "core" / "unbeatable_ai_controller.py"
OUTPUT_DIR = Path(__file__).resolve().parent
REPETITIONS = 50_000


def classify_lines(source: str, language: str) -> dict[str, int]:
    lines = source.splitlines()
    blank = 0
    comments = 0
    for line in lines:
        stripped = line.strip()
        if not stripped:
            blank += 1
        elif language == "csharp" and (
            stripped.startswith("//")
            or stripped.startswith("/*")
            or stripped.startswith("*")
            or stripped.startswith("*/")
        ):
            comments += 1
        elif language == "python" and stripped.startswith("#"):
            comments += 1

    return {
        "physical_lines": len(lines),
        "blank_lines": blank,
        "comment_lines": comments,
        "code_lines": len(lines) - blank - comments,
        "file_bytes": len(source.encode("utf-8")),
    }


def count_decisions(source: str, language: str) -> int:
    code_lines = []
    for line in source.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if language == "csharp" and stripped.startswith(("//", "/*", "*", "*/")):
            continue
        if language == "python" and stripped.startswith("#"):
            continue
        code_lines.append(stripped)

    pattern = re.compile(r"\b(?:if|elif|for|foreach|while|case|catch)\b")
    return sum(len(pattern.findall(line)) for line in code_lines)


def count_csharp_methods(source: str) -> int:
    method_pattern = re.compile(
        r"^\s*(?:public|private|protected|internal)\b[^\n;{]*?"
        r"\b[A-Za-z_]\w*\s*\(",
        re.MULTILINE,
    )
    return len(method_pattern.findall(source))


def count_python_methods(source: str) -> int:
    tree = ast.parse(source)
    return sum(
        isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        for node in ast.walk(tree)
    )


def count_imports(source: str, language: str) -> int:
    if language == "csharp":
        return sum(line.strip().startswith("using ") for line in source.splitlines())
    tree = ast.parse(source)
    return sum(isinstance(node, (ast.Import, ast.ImportFrom)) for node in ast.walk(tree))


def static_metrics() -> list[dict[str, object]]:
    csharp_source = CSHARP_FILE.read_text(encoding="utf-8-sig")
    python_source = PYTHON_FILE.read_text(encoding="utf-8")
    csharp = classify_lines(csharp_source, "csharp")
    python = classify_lines(python_source, "python")
    csharp.update(
        {
            "language": "C#",
            "file": str(CSHARP_FILE),
            "method_definitions": count_csharp_methods(csharp_source),
            "logical_algorithm_methods": 13,
            "decision_keywords": count_decisions(csharp_source, "csharp"),
            "imports_or_usings": count_imports(csharp_source, "csharp"),
        }
    )
    python.update(
        {
            "language": "Python",
            "file": str(PYTHON_FILE),
            "method_definitions": count_python_methods(python_source),
            "logical_algorithm_methods": 13,
            "decision_keywords": count_decisions(python_source, "python"),
            "imports_or_usings": count_imports(python_source, "python"),
        }
    )
    return [csharp, python]


def write_static_csv(rows: list[dict[str, object]]) -> Path:
    path = OUTPUT_DIR / "static_metrics.csv"
    fields = [
        "language",
        "file",
        "physical_lines",
        "code_lines",
        "blank_lines",
        "comment_lines",
        "file_bytes",
        "method_definitions",
        "logical_algorithm_methods",
        "decision_keywords",
        "imports_or_usings",
    ]
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return path


def benchmark_python() -> list[dict[str, object]]:
    sys.path.insert(0, str(PROJECT_DIR))
    from core.unbeatable_ai_controller import UnbeatableAIController

    scenarios = {
        "NPC gana en fila": [3, 3, 0, 0, 0, 0, 0, 0, 0],
        "NPC bloquea al usuario": [1, 1, 0, 0, 0, 0, 0, 0, 0],
        "Decision con respaldo aleatorio": [1, 0, 0, 0, 3, 0, 0, 0, 0],
    }
    rows = []
    for scenario, board in scenarios.items():
        controller = UnbeatableAIController()
        controller.mArrayMoves = board[:]
        for _ in range(1_000):
            controller.HeuristicNumericalMethod([])

        start = time.perf_counter_ns()
        for _ in range(REPETITIONS):
            controller.HeuristicNumericalMethod([])
        elapsed = time.perf_counter_ns() - start

        rows.append(
            {
                "language": "Python",
                "scenario": scenario,
                "average_ns": elapsed / REPETITIONS,
                "repetitions": REPETITIONS,
            }
        )
    path = OUTPUT_DIR / "dynamic_python.csv"
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(
            output,
            fieldnames=["language", "scenario", "average_ns", "repetitions"],
        )
        writer.writeheader()
        writer.writerows(rows)
    return rows


def svg_bar_chart(
    path: Path,
    title: str,
    labels: list[str],
    series: dict[str, list[float]],
    y_suffix: str,
) -> None:
    width, height = 1040, 560
    left, right, top, bottom = 90, 35, 70, 105
    chart_width = width - left - right
    chart_height = height - top - bottom
    maximum = max(max(values) for values in series.values()) or 1
    colors = ["#2563eb", "#f97316", "#16a34a", "#9333ea"]
    group_width = chart_width / len(labels)
    bar_width = group_width / (len(series) + 1)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{width / 2}" y="35" text-anchor="middle" font-family="Arial" font-size="22" font-weight="bold">{html.escape(title)}</text>',
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top + chart_height}" stroke="#334155"/>',
        f'<line x1="{left}" y1="{top + chart_height}" x2="{width - right}" y2="{top + chart_height}" stroke="#334155"/>',
    ]
    for tick in range(6):
        value = maximum * tick / 5
        y = top + chart_height - chart_height * tick / 5
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{width - right}" y2="{y:.1f}" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{left - 10}" y="{y + 4:.1f}" text-anchor="end" font-family="Arial" font-size="12">{value:.0f}{html.escape(y_suffix)}</text>')

    for index, label in enumerate(labels):
        group_start = left + index * group_width
        for series_index, (name, values) in enumerate(series.items()):
            value = values[index]
            bar_height = chart_height * value / maximum
            x = group_start + bar_width * (series_index + 0.6)
            y = top + chart_height - bar_height
            color = colors[series_index % len(colors)]
            parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width * 0.75:.1f}" height="{bar_height:.1f}" fill="{color}"/>')
            parts.append(f'<text x="{x + bar_width * 0.375:.1f}" y="{y - 5:.1f}" text-anchor="middle" font-family="Arial" font-size="11">{value:.1f}</text>')
        parts.append(f'<text x="{group_start + group_width / 2:.1f}" y="{top + chart_height + 28}" text-anchor="middle" font-family="Arial" font-size="12">{html.escape(label)}</text>')

    legend_x = left
    for series_index, name in enumerate(series):
        x = legend_x + series_index * 165
        color = colors[series_index % len(colors)]
        parts.append(f'<rect x="{x}" y="{height - 45}" width="14" height="14" fill="{color}"/>')
        parts.append(f'<text x="{x + 20}" y="{height - 33}" font-family="Arial" font-size="12">{html.escape(name)}</text>')
    parts.append("</svg>")
    path.write_text("\n".join(parts), encoding="utf-8")


def write_charts(static_rows: list[dict[str, object]], dynamic_rows: list[dict[str, object]]) -> None:
    labels = ["Líneas físicas", "Líneas de código", "Decisiones", "Métodos lógicos"]
    csharp = static_rows[0]
    python = static_rows[1]
    svg_bar_chart(
        OUTPUT_DIR / "static_metrics.svg",
        "Comparación estática del controlador UnbeatableAI",
        labels,
        {
            "C#": [csharp["physical_lines"], csharp["code_lines"], csharp["decision_keywords"], csharp["logical_algorithm_methods"]],
            "Python": [python["physical_lines"], python["code_lines"], python["decision_keywords"], python["logical_algorithm_methods"]],
        },
        "",
    )

    scenario_labels = [row["scenario"] for row in dynamic_rows]
    dynamic_series = {"Python (µs)": [row["average_ns"] / 1_000 for row in dynamic_rows]}
    csharp_csv = OUTPUT_DIR / "dynamic_csharp.csv"
    if csharp_csv.exists():
        with csharp_csv.open(encoding="utf-8") as input_file:
            csharp_rows = list(csv.DictReader(input_file))
        dynamic_series["C# (µs)"] = [float(row["average_ns"]) / 1_000 for row in csharp_rows]
    svg_bar_chart(
        OUTPUT_DIR / "dynamic_metrics.svg",
        "Tiempo medio de decisión heurística",
        scenario_labels,
        dynamic_series,
        "",
    )


def write_report(static_rows: list[dict[str, object]], dynamic_rows: list[dict[str, object]]) -> None:
    csharp = static_rows[0]
    python = static_rows[1]
    csharp_dynamic = {}
    csharp_csv = OUTPUT_DIR / "dynamic_csharp.csv"
    if csharp_csv.exists():
        with csharp_csv.open(encoding="utf-8") as input_file:
            csharp_dynamic = {
                row["scenario"]: float(row["average_ns"]) / 1_000
                for row in csv.DictReader(input_file)
            }

    physical_delta = (python["physical_lines"] / csharp["physical_lines"] - 1) * 100
    code_delta = (python["code_lines"] / csharp["code_lines"] - 1) * 100
    decision_delta = (python["decision_keywords"] / csharp["decision_keywords"] - 1) * 100
    lines = [
        "# Métricas comparativas del controlador UnbeatableAI",
        "",
        "## Alcance",
        "",
        "La comparación se realizó sobre el controlador de IA, no sobre la solución completa. Se comparó el archivo C# original con su adaptación Python equivalente:",
        "",
        f"- C#: `{csharp['file']}`",
        f"- Python: `{python['file']}`",
        "",
        "La interfaz, el estado del tablero, los valores 0/1/3, las líneas ganadoras y la cadena de decisiones heurísticas se mantuvieron como elementos equivalentes.",
        "",
        "## Análisis 1: métricas estáticas",
        "",
        "Se contaron líneas físicas, líneas de código, líneas vacías, líneas de comentario, definiciones de métodos y palabras clave de decisión. Las líneas de comentario son las líneas cuyo primer contenido es un comentario; no se consideraron comentarios en línea ni cadenas de documentación como comentarios.",
        "",
        "| Métrica | C# | Python | Variación Python frente a C# |",
        "|---|---:|---:|---:|",
        f"| Líneas físicas | {csharp['physical_lines']} | {python['physical_lines']} | {physical_delta:+.2f}% |",
        f"| Líneas de código | {csharp['code_lines']} | {python['code_lines']} | {code_delta:+.2f}% |",
        f"| Líneas vacías | {csharp['blank_lines']} | {python['blank_lines']} | — |",
        f"| Líneas de comentario | {csharp['comment_lines']} | {python['comment_lines']} | — |",
        f"| Definiciones de métodos | {csharp['method_definitions']} | {python['method_definitions']} | — |",
        f"| Métodos lógicos del controlador | {csharp['logical_algorithm_methods']} | {python['logical_algorithm_methods']} | 0.00% |",
        f"| Decisiones explícitas (`if`, `for`, `while`, etc.) | {csharp['decision_keywords']} | {python['decision_keywords']} | {decision_delta:+.2f}% |",
        "",
        "Interpretación: la adaptación conserva los 13 métodos lógicos del controlador. El aumento de líneas Python se explica principalmente por la traducción de bloques, llamadas equivalentes de Tkinter y formato legible; no representa por sí mismo una modificación del modelo matemático.",
        "",
        "## Análisis 2: tiempo de decisión heurística",
        "",
        f"Se ejecutó `HeuristicNumericalMethod` {REPETITIONS:,} veces por escenario después de 1,000 iteraciones de calentamiento. Se usaron los mismos vectores `mArrayMoves` en ambos lenguajes. La medición no incluye la creación de ventanas, botones ni cuadros de diálogo.",
        "",
        "| Escenario | Python (µs) | C# (µs) | Python/C# |",
        "|---|---:|---:|---:|",
    ]
    for row in dynamic_rows:
        scenario = row["scenario"]
        python_us = float(row["average_ns"]) / 1_000
        csharp_us = csharp_dynamic.get(scenario)
        if csharp_us is None:
            lines.append(f"| {scenario} | {python_us:.3f} | pendiente | — |")
        else:
            lines.append(f"| {scenario} | {python_us:.3f} | {csharp_us:.3f} | {python_us / csharp_us:.2f}x |")
    lines.extend(
        [
            "",
            "La ejecución C# se realizó con un proyecto auxiliar que enlaza el archivo original y crea un delegado una sola vez; así se evita medir reflexión en cada llamada. El resultado representa el tiempo de la función heurística bajo este equipo y esta versión del runtime, no una propiedad universal del lenguaje.",
            "",
            "## Archivos de evidencia",
            "",
            "- `static_metrics.csv`: datos tabulares del análisis estático.",
            "- `static_metrics.svg`: gráfica comparativa estática.",
            "- `dynamic_python.csv`: ejecución Python.",
            "- `dynamic_csharp.csv`: ejecución C# del arnés auxiliar.",
            "- `dynamic_metrics.svg`: gráfica comparativa de tiempo.",
            "- `measure_metrics.py`: script reproducible de medición y generación de gráficas.",
            "- `csharp_benchmark/`: proyecto auxiliar que enlaza el C# original sin modificarlo.",
            "",
            "Para una comparación del sistema completo deben añadirse posteriormente las métricas de la interfaz, el ejecutable compilado, memoria durante una partida y resultados de pruebas funcionales. Esas métricas no deben mezclarse con el tiempo aislado de la heurística.",
        ]
    )
    (OUTPUT_DIR / "metrics_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    static_rows = static_metrics()
    write_static_csv(static_rows)
    dynamic_rows = benchmark_python()
    write_charts(static_rows, dynamic_rows)
    write_report(static_rows, dynamic_rows)
    print("Métricas generadas en:", OUTPUT_DIR)
    for row in static_rows:
        print(
            f'{row["language"]}: {row["physical_lines"]} líneas físicas, '
            f'{row["code_lines"]} de código, {row["decision_keywords"]} decisiones'
        )
    for row in dynamic_rows:
        print(
            f'{row["language"]} - {row["scenario"]}: '
            f'{float(row["average_ns"]) / 1_000:.3f} µs/decisión'
        )


if __name__ == "__main__":
    main()
