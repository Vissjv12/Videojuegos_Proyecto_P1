"""
Script para generar gráficos PNG de alta calidad (Figura 6 y Figura 7)
para el informe de Videojuegos (MinMax C# vs Python)
Utiliza únicamente la biblioteca estándar de Python (struct, zlib, base64).
"""

import struct
import zlib
import base64
import os

# Fuente de mapa de bits 5x7 compacta para caracteres ASCII básicos
# Cada carácter es una tupla de 7 enteros (cada entero representa una fila de 5 bits)
FONT_5X7 = {
    ' ': (0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00),
    '0': (0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E),
    '1': (0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
    '2': (0x0E, 0x11, 0x01, 0x06, 0x08, 0x10, 0x1F),
    '3': (0x1F, 0x02, 0x04, 0x0E, 0x01, 0x11, 0x0E),
    '4': (0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
    '5': (0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
    '6': (0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E),
    '7': (0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
    '8': (0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
    '9': (0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C),
    'A': (0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    'B': (0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E),
    'C': (0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E),
    'D': (0x1C, 0x12, 0x11, 0x11, 0x11, 0x12, 0x1C),
    'E': (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F),
    'F': (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10),
    'G': (0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F),
    'H': (0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    'I': (0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    'J': (0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C),
    'K': (0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11),
    'L': (0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F),
    'M': (0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11),
    'N': (0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11),
    'O': (0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    'P': (0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10),
    'Q': (0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D),
    'R': (0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11),
    'S': (0x0E, 0x11, 0x10, 0x0E, 0x01, 0x11, 0x0E),
    'T': (0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
    'U': (0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    'V': (0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04),
    'W': (0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11),
    'X': (0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11),
    'Y': (0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04),
    'Z': (0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F),
    'a': (0x00, 0x00, 0x0E, 0x01, 0x0F, 0x11, 0x0F),
    'b': (0x10, 0x10, 0x16, 0x19, 0x11, 0x11, 0x1E),
    'c': (0x00, 0x00, 0x0E, 0x10, 0x10, 0x11, 0x0E),
    'd': (0x01, 0x01, 0x0D, 0x13, 0x11, 0x11, 0x0F),
    'e': (0x00, 0x00, 0x0E, 0x11, 0x1F, 0x10, 0x0E),
    'f': (0x06, 0x09, 0x08, 0x1C, 0x08, 0x08, 0x08),
    'g': (0x00, 0x00, 0x0F, 0x11, 0x11, 0x0F, 0x01),
    'h': (0x10, 0x10, 0x16, 0x19, 0x11, 0x11, 0x11),
    'i': (0x04, 0x00, 0x0C, 0x04, 0x04, 0x04, 0x0E),
    'j': (0x02, 0x00, 0x06, 0x02, 0x02, 0x12, 0x0C),
    'k': (0x10, 0x10, 0x12, 0x14, 0x18, 0x14, 0x12),
    'l': (0x0C, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    'm': (0x00, 0x00, 0x1A, 0x15, 0x15, 0x11, 0x11),
    'n': (0x00, 0x00, 0x16, 0x19, 0x11, 0x11, 0x11),
    'o': (0x00, 0x00, 0x0E, 0x11, 0x11, 0x11, 0x0E),
    'p': (0x00, 0x00, 0x1E, 0x11, 0x1E, 0x10, 0x10),
    'q': (0x00, 0x00, 0x0D, 0x13, 0x0F, 0x01, 0x01),
    'r': (0x00, 0x00, 0x16, 0x19, 0x10, 0x10, 0x10),
    's': (0x00, 0x00, 0x0E, 0x10, 0x0E, 0x01, 0x1E),
    't': (0x08, 0x08, 0x1C, 0x08, 0x08, 0x09, 0x06),
    'u': (0x00, 0x00, 0x11, 0x11, 0x11, 0x13, 0x0D),
    'v': (0x00, 0x00, 0x11, 0x11, 0x11, 0x0A, 0x04),
    'w': (0x00, 0x00, 0x11, 0x11, 0x15, 0x15, 0x0A),
    'x': (0x00, 0x00, 0x11, 0x0A, 0x04, 0x0A, 0x11),
    'y': (0x00, 0x00, 0x11, 0x11, 0x0F, 0x01, 0x0E),
    'z': (0x00, 0x00, 0x1F, 0x02, 0x04, 0x08, 0x1F),
    '.': (0x00, 0x00, 0x00, 0x00, 0x00, 0x0C, 0x0C),
    ',': (0x00, 0x00, 0x00, 0x00, 0x00, 0x0C, 0x08),
    ':': (0x00, 0x0C, 0x0C, 0x00, 0x0C, 0x0C, 0x00),
    '-': (0x00, 0x00, 0x00, 0x1F, 0x00, 0x00, 0x00),
    '+': (0x00, 0x04, 0x04, 0x1F, 0x04, 0x04, 0x00),
    '%': (0x19, 0x1A, 0x04, 0x08, 0x10, 0x0B, 0x13),
    '/': (0x01, 0x02, 0x04, 0x08, 0x10, 0x00, 0x00),
    '(': (0x02, 0x04, 0x08, 0x08, 0x08, 0x04, 0x02),
    ')': (0x08, 0x04, 0x02, 0x02, 0x02, 0x04, 0x08),
    '#': (0x0A, 0x0A, 0x1F, 0x0A, 0x1F, 0x0A, 0x0A),
    'u': (0x00, 0x00, 0x11, 0x11, 0x11, 0x13, 0x0D),
    'm': (0x00, 0x00, 0x1A, 0x15, 0x15, 0x11, 0x11),
    's': (0x00, 0x00, 0x0E, 0x10, 0x0E, 0x01, 0x1E),
    'x': (0x00, 0x00, 0x11, 0x0A, 0x04, 0x0A, 0x11),
}


class Canvas:
    def __init__(self, width, height, bg_color=(255, 255, 255)):
        self.width = width
        self.height = height
        self.bg_color = bg_color
        self.pixels = bytearray(list(bg_color) * (width * height))

    def set_pixel(self, x, y, color):
        if 0 <= x < self.width and 0 <= y < self.height:
            idx = (y * self.width + x) * 3
            self.pixels[idx] = color[0]
            self.pixels[idx + 1] = color[1]
            self.pixels[idx + 2] = color[2]

    def fill_rect(self, x1, y1, x2, y2, color):
        x_min, x_max = max(0, min(x1, x2)), min(self.width, max(x1, x2))
        y_min, y_max = max(0, min(y1, y2)), min(self.height, max(y1, y2))
        for y in range(y_min, y_max):
            row_start = (y * self.width + x_min) * 3
            row_end = (y * self.width + x_max) * 3
            self.pixels[row_start:row_end] = bytes(list(color) * (x_max - x_min))

    def draw_rect(self, x1, y1, x2, y2, color):
        self.draw_h_line(x1, x2, y1, color)
        self.draw_h_line(x1, x2, y2, color)
        self.draw_v_line(x1, y1, y2, color)
        self.draw_v_line(x2, y1, y2, color)

    def draw_h_line(self, x1, x2, y, color):
        if 0 <= y < self.height:
            x_min, x_max = max(0, min(x1, x2)), min(self.width, max(x1, x2))
            start = (y * self.width + x_min) * 3
            end = (y * self.width + x_max) * 3
            self.pixels[start:end] = bytes(list(color) * (x_max - x_min))

    def draw_v_line(self, x, y1, y2, color):
        if 0 <= x < self.width:
            y_min, y_max = max(0, min(y1, y2)), min(self.height, max(y1, y2))
            for y in range(y_min, y_max):
                self.set_pixel(x, y, color)

    def draw_text(self, text, x, y, color=(0, 0, 0), scale=1):
        cur_x = x
        for char in text:
            glyph = FONT_5X7.get(char, FONT_5X7.get(' '))
            for row_idx, row_val in enumerate(glyph):
                for col_idx in range(5):
                    if (row_val >> (4 - col_idx)) & 1:
                        if scale == 1:
                            self.set_pixel(cur_x + col_idx, y + row_idx, color)
                        else:
                            self.fill_rect(
                                cur_x + col_idx * scale,
                                y + row_idx * scale,
                                cur_x + (col_idx + 1) * scale,
                                y + (row_idx + 1) * scale,
                                color
                            )
            cur_x += (5 + 1) * scale

    def to_png_bytes(self):
        raw_lines = bytearray()
        stride = self.width * 3
        for y in range(self.height):
            raw_lines.append(0)  # Filter type 0: None
            raw_lines.extend(self.pixels[y * stride : (y + 1) * stride])
        compressed = zlib.compress(bytes(raw_lines), 9)

        png = bytearray(b'\x89PNG\r\n\x1a\n')

        # IHDR chunk
        ihdr_data = struct.pack('>IIBBBBB', self.width, self.height, 8, 2, 0, 0, 0)
        png.extend(struct.pack('>I', 13))
        png.extend(b'IHDR')
        png.extend(ihdr_data)
        png.extend(struct.pack('>I', zlib.crc32(b'IHDR' + ihdr_data)))

        # IDAT chunk
        png.extend(struct.pack('>I', len(compressed)))
        png.extend(b'IDAT')
        png.extend(compressed)
        png.extend(struct.pack('>I', zlib.crc32(b'IDAT' + compressed)))

        # IEND chunk
        png.extend(struct.pack('>I', 0))
        png.extend(b'IEND')
        png.extend(struct.pack('>I', zlib.crc32(b'IEND')))

        return bytes(png)


def generate_figure_6():
    """Figura 6: Métricas estáticas MinMax (C# vs Python)"""
    w, h = 580, 320
    c = Canvas(w, h, (255, 255, 255))

    # Colores coincidentes con la figura original (Tailwind blue y orange)
    c_blue = (37, 99, 235)    # C# (.NET)
    c_orange = (249, 115, 22) # Python (Tkinter)
    c_grid = (235, 240, 245)
    c_axis = (100, 116, 139)
    c_text = (30, 41, 59)
    c_muted = (100, 116, 139)

    # Título y Subtítulo
    c.draw_text("Metricas Estaticas de Codigo - MinMax", 35, 16, c_text, scale=2)
    c.draw_text("Comparativa de Lineas y Complejidad: C# (.NET) vs Python (Tkinter)", 35, 38, c_muted, scale=1)

    # Leyenda en la esquina superior derecha
    c.fill_rect(360, 16, 375, 26, c_blue)
    c.draw_text("C# (.NET)", 382, 17, c_text, scale=1)
    c.fill_rect(470, 16, 485, 26, c_orange)
    c.draw_text("Python", 492, 17, c_text, scale=1)

    # Área del gráfico
    x_origin = 45
    y_baseline = 265
    chart_h = 195
    max_val = 700

    # Cuadrícula horizontal y etiquetas de eje Y
    for v in [0, 100, 200, 300, 400, 500, 600, 700]:
        y = y_baseline - int(v * (chart_h / max_val))
        c.draw_h_line(x_origin, 550, y, c_grid)
        val_str = str(v)
        c.draw_text(val_str, x_origin - 6 * (len(val_str) + 1), y - 3, c_muted, scale=1)

    # Eje X
    c.draw_h_line(x_origin, 550, y_baseline, c_axis)
    # Eje Y
    c.draw_v_line(x_origin, y_baseline - chart_h, y_baseline, c_axis)

    # Datos
    categories = [
        ("Fisicas", 395, 629),
        ("SLOC", 315, 479),
        ("Vacias", 66, 100),
        ("Coment.", 14, 50),
        ("Decis.", 50, 66),
        ("Metodos", 11, 11)
    ]

    col_width = (550 - x_origin) // len(categories)
    bar_w = 26

    for i, (cat, cs_val, py_val) in enumerate(categories):
        group_x = x_origin + i * col_width + 14

        # Barra C# (Azul)
        cs_h = int(cs_val * (chart_h / max_val))
        cs_x = group_x
        cs_y = y_baseline - cs_h
        c.fill_rect(cs_x, cs_y, cs_x + bar_w, y_baseline, c_blue)
        # Etiqueta valor C#
        c.draw_text(str(cs_val), cs_x + (bar_w - len(str(cs_val)) * 6) // 2, cs_y - 10, c_blue, scale=1)

        # Barra Python (Naranja)
        py_h = int(py_val * (chart_h / max_val))
        py_x = group_x + bar_w + 4
        py_y = y_baseline - py_h
        c.fill_rect(py_x, py_y, py_x + bar_w, y_baseline, c_orange)
        # Etiqueta valor Python
        c.draw_text(str(py_val), py_x + (bar_w - len(str(py_val)) * 6) // 2, py_y - 10, c_orange, scale=1)

        # Etiqueta categoría en Eje X
        lbl_x = group_x + (bar_w * 2 + 4 - len(cat) * 6) // 2
        c.draw_text(cat, lbl_x, y_baseline + 8, c_text, scale=1)

    # Nota al pie
    c.draw_text("Preservacion de 11 metodos logicos (0.0% variacion). SLOC aumenta +52.1% en Python por Tkinter y docstrings.", 20, 298, c_muted, scale=1)

    return c.to_png_bytes()


def generate_figure_7():
    """Figura 7: Tiempos de decisión MinMax (C# vs Python)"""
    w, h = 580, 320
    c = Canvas(w, h, (255, 255, 255))

    c_blue = (37, 99, 235)    # C# (.NET JIT)
    c_orange = (249, 115, 22) # Python (Tkinter)
    c_grid = (235, 240, 245)
    c_axis = (100, 116, 139)
    c_text = (30, 41, 59)
    c_muted = (100, 116, 139)

    # Título y Subtítulo
    c.draw_text("Tiempo de Decision MinMax (Escala Logaritmica)", 35, 16, c_text, scale=2)
    c.draw_text("Tiempo de ejecucion promedio por escenario (microsegundos us): C# vs Python", 35, 38, c_muted, scale=1)

    # Leyenda
    c.fill_rect(360, 16, 375, 26, c_blue)
    c.draw_text("C# (us)", 382, 17, c_text, scale=1)
    c.fill_rect(470, 16, 485, 26, c_orange)
    c.draw_text("Python (us)", 492, 17, c_text, scale=1)

    x_origin = 55
    y_baseline = 265
    chart_h = 195

    # Escala logarítmica de 1 a 10^7 microsegundos (log10 de 0 a 7)
    # y = y_baseline - int(log10(val) * (chart_h / 7))
    import math

    log_min = 0.0 # 1 us
    log_max = 6.5 # ~3,000,000 us

    grid_levels = [
        (1, "1 us"),
        (10, "10 us"),
        (100, "100 us"),
        (1000, "1 ms"),
        (10000, "10 ms"),
        (100000, "100 ms"),
        (1000000, "1 s")
    ]

    for val, lbl in grid_levels:
        log_v = math.log10(val)
        y = y_baseline - int(log_v * (chart_h / log_max))
        c.draw_h_line(x_origin, 550, y, c_grid)
        c.draw_text(lbl, x_origin - 6 * (len(lbl) + 1), y - 3, c_muted, scale=1)

    c.draw_h_line(x_origin, 550, y_baseline, c_axis)
    c.draw_v_line(x_origin, y_baseline - chart_h, y_baseline, c_axis)

    # Datos (en microsegundos para precisión comparativa)
    # 1 ms = 1000 us
    data = [
        ("Tab. 9 lib", 14820, 2207086, "14.8ms", "2.21s", "148.9x"),
        ("Resp. 8 lib", 1950, 239855, "1.95ms", "240ms", "123.0x"),
        ("Bloq. 6 lib", 42, 4888, "42 us", "4.89ms", "122.2x"),
        ("Vict. 6 lib", 12, 744, "12 us", "744 us", "74.5x"),
        ("Medio 5 lib", 5, 355, "5 us", "355 us", "71.0x"),
    ]

    col_width = (550 - x_origin) // len(data)
    bar_w = 28

    for i, (cat, cs_us, py_us, cs_lbl, py_lbl, ratio) in enumerate(data):
        group_x = x_origin + i * col_width + 16

        # Barra C# (Azul)
        cs_log = math.log10(max(1, cs_us))
        cs_h = int(cs_log * (chart_h / log_max))
        cs_x = group_x
        cs_y = y_baseline - cs_h
        c.fill_rect(cs_x, cs_y, cs_x + bar_w, y_baseline, c_blue)
        c.draw_text(cs_lbl, cs_x + (bar_w - len(cs_lbl) * 6) // 2, cs_y - 10, c_blue, scale=1)

        # Barra Python (Naranja)
        py_log = math.log10(max(1, py_us))
        py_h = int(py_log * (chart_h / log_max))
        py_x = group_x + bar_w + 4
        py_y = y_baseline - py_h
        c.fill_rect(py_x, py_y, py_x + bar_w, y_baseline, c_orange)
        c.draw_text(py_lbl, py_x + (bar_w - len(py_lbl) * 6) // 2, py_y - 10, c_orange, scale=1)

        # Ratio encima de las barras
        top_y = min(cs_y, py_y) - 22
        c.draw_text(ratio, group_x + (bar_w * 2 + 4 - len(ratio) * 6) // 2, top_y, (220, 38, 38), scale=1)

        # Etiqueta categoría
        lbl_x = group_x + (bar_w * 2 + 4 - len(cat) * 6) // 2
        c.draw_text(cat, lbl_x, y_baseline + 8, c_text, scale=1)

    # Nota al pie
    c.draw_text("Ratio Python/C#: C# JIT compila a codigo maquina; en juego real (8 casillas libres), Python tarda <250 ms.", 15, 298, c_muted, scale=1)

    return c.to_png_bytes()


if __name__ == '__main__':
    out_dir = r'PyAppTicTacToe_MinMax/resources'
    os.makedirs(out_dir, exist_ok=True)

    png6 = generate_figure_6()
    path6 = os.path.join(out_dir, 'figura6_metricas_estaticas_minmax.png')
    with open(path6, 'wb') as f:
        f.write(png6)
    print(f'Figura 6 generada: {path6} ({len(png6)} bytes)')

    png7 = generate_figure_7()
    path7 = os.path.join(out_dir, 'figura7_tiempo_decision_minmax.png')
    with open(path7, 'wb') as f:
        f.write(png7)
    print(f'Figura 7 generada: {path7} ({len(png7)} bytes)')

