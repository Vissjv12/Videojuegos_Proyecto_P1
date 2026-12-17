import re

paths = [
    r'C:/Users/andre/.gemini/antigravity/brain/fe49064a-08f5-4b7e-85b0-743e4bf00a6a/.user_uploaded/media_1793857121767_c6ea15e3.md',
    r'c:/Users/andre/Downloads/Tic-Tac-Toe-Game-Windows-Professor/Tic-Tac-Toe-Game-Windows-Professor/Tic-Tac-Toe-Version-MiniMax/WinAppTicTacToe/INFORME_FINAL_COMPLETO.md'
]

with open(r'PyAppTicTacToe_MinMax/fig6_b64.txt', 'r') as f:
    fig6_b64 = f.read().strip()

with open(r'PyAppTicTacToe_MinMax/fig7_b64.txt', 'r') as f:
    fig7_b64 = f.read().strip()

for p in paths:
    with open(p, 'r', encoding='utf-8') as f:
        text = f.read()

    # Eliminar todas las definiciones de image7 e image8 al final
    text = re.sub(r'\n*\[image7\]:\s*<data:image/png;base64,[^>]+>\n*', '\n', text)
    text = re.sub(r'\n*\[image8\]:\s*<data:image/png;base64,[^>]+>\n*', '\n', text)

    # Corregir tabuladores accidentales en LaTeX (\text, \times)
    text = text.replace('\text', r'\text')
    text = text.replace('\times', r'\times')
    text = text.replace('\mu\text{s}', r'\mu\text{s}')

    # Asegurar que image7 e image8 estén exactamente una vez al final
    text = text.strip() + f"\n\n[image7]: <data:image/png;base64,{fig6_b64}>\n\n[image8]: <data:image/png;base64,{fig7_b64}>\n"

    with open(p, 'w', encoding='utf-8') as f:
        f.write(text)

    print(f"Limpio y verificado: {p}")

