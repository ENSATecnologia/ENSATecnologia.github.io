"""Desenha a face de cima de uma placa a partir dos arquivos de fabricação (Gerber do P-CAD).

Uso: python source/board.py PASTA_DOS_GERBERS SAIDA.webp
"""
import math
import re
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

DPI = 420
SHEET = 16                      # polegadas: cabe a folha inteira do P-CAD
GREEN, TRACK, SILVER, WHITE = (0, 74, 62), (0, 104, 86), (205, 208, 200), (244, 248, 246)


def outline(shape, n):
    """Contorno da ferramenta em volta de (0, 0), em polegadas."""
    turn = lambda pts, deg: [(x * math.cos(math.radians(deg)) - y * math.sin(math.radians(deg)),
                              x * math.sin(math.radians(deg)) + y * math.cos(math.radians(deg))) for x, y in pts]
    if shape == "REGPOLYNOHOLE" or shape == "REGPOLY":
        return turn([(n[1] / 2 * math.cos(2 * math.pi * k / n[0]), n[1] / 2 * math.sin(2 * math.pi * k / n[0])) for k in range(int(n[0]))], n[2] + n[3])
    w, h = n[0] / 2, (n[1] if len(n) > 1 else n[0]) / 2
    if shape in ("C", "MTHOLE", "ROTOFFROUND"):
        w = h = n[0] / 2
    if shape == "C" or shape == "MTHOLE" or shape == "ROTOFFROUND" or shape == "O" or "OVAL" in shape or "ROUNDRECT" in shape:
        r = n[3] if "ROUNDRECT" in shape and shape != "ROTRECTNOHOLE" else min(w, h)
        r = min(r, w, h)
        pts = [(sx * (w - r) + r * math.cos(math.radians(a)), sy * (h - r) + r * math.sin(math.radians(a)))
               for sx, sy, start in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in range(start, start + 91, 15)]
    else:
        pts = [(-w, -h), (w, -h), (w, h), (-w, h)]
    return turn(pts, n[2] if len(n) > 2 and shape not in ("C", "O", "R", "MTHOLE", "ROTOFFROUND") else 0)


def layer(path):
    """Camada como máscara: 255 onde há cobre, solda ou tinta."""
    text = re.sub(r"G0?4[^*]*\*", "", path.read_text(encoding="latin-1"))
    tools = {int(d): (shape, [float(v) for v in re.findall(r"-?[\d.]+", rest)])
             for d, shape, rest in re.findall(r"%ADD(\d+)([A-Z]+),([^*%]*)\*%", text)}
    mask = Image.new("L", (SHEET * DPI, SHEET * DPI))
    draw = ImageDraw.Draw(mask)
    ink, x, y, op, region, points, tool = 255, 0.0, 0.0, 2, False, [], None
    pixel = lambda a, b: (a * DPI, (SHEET - b) * DPI)
    for special, command in re.findall(r"%([^%]*)%|([^*%]+)\*", text):
        if special:
            if special.startswith("LP"):
                ink = 255 if special[2] == "D" else 0
            continue
        command = command.strip()
        if command.startswith("G36"):
            region, points = True, []
        elif command.startswith("G37"):
            if len(points) > 2:
                draw.polygon(points, fill=ink)
            region = False
        found = re.fullmatch(r"(?:G54)?D(\d\d+)", command)
        if found:
            tool = tools.get(int(found[1]))
            continue
        moves = re.search(r"(?:X(-?\d+))?(?:Y(-?\d+))?(?:D0?([123]))?$", command)
        if not moves or not any(moves.groups()):
            continue
        ax, ay = x, y
        x = int(moves[1]) / 1e4 if moves[1] else x
        y = int(moves[2]) / 1e4 if moves[2] else y
        op = int(moves[3]) if moves[3] else op
        if region:
            if op == 2 and len(points) > 2:
                draw.polygon(points, fill=ink)
            points = [pixel(x, y)] if op == 2 else points + [pixel(x, y)]
        elif tool and op == 1:
            size = tool[1][0] * DPI
            draw.line([pixel(ax, ay), pixel(x, y)], fill=ink, width=max(1, round(size)))
            for px, py in (pixel(ax, ay), pixel(x, y)):
                draw.ellipse((px - size / 2, py - size / 2, px + size / 2, py + size / 2), fill=ink)
        elif tool and op == 3:
            draw.polygon([pixel(x + a, y + b) for a, b in outline(*tool)], fill=ink)
    return mask


def drills(path):
    text, tools, size, x, y, holes = path.read_text(encoding="latin-1"), {}, 0, 0.0, 0.0, []
    number = lambda s: float(s[0] + (s[1:] + "000000")[:6]) / 1e4   # INCH,LZ: faltam os zeros do fim
    for line in text.splitlines():
        if m := re.match(r"T(\d+)C([\d.]+)", line):
            tools[m[1]] = float(m[2])
        elif m := re.fullmatch(r"T(\d+)", line.strip()):
            size = tools.get(m[1], 0)
        elif m := re.match(r"(?:X([+-]\d+))?(?:Y([+-]\d+))?$", line.strip()):
            if m[1] or m[2]:
                x, y = number(m[1]) if m[1] else x, number(m[2]) if m[2] else y
                holes.append((x, y, size))
    return holes


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    top, silk, mask = (layer(next(folder.glob("*." + e))) for e in ("TOP", "TSK", "TMK"))
    holes = drills(next(folder.glob("*.NCD")))
    print("cobre", top.getbbox(), "tinta", silk.getbbox(), "furos", len(holes), min(h[0] for h in holes), max(h[0] for h in holes), min(h[1] for h in holes), max(h[1] for h in holes))
    image = Image.new("RGB", top.size, GREEN)
    image.paste(TRACK, mask=top)
    image.paste(SILVER, mask=ImageChops.multiply(top, mask))
    image.paste(WHITE, mask=ImageChops.subtract(silk, mask))
    draw = ImageDraw.Draw(image)
    for x, y, size in holes:
        r = size / 2 * DPI
        draw.ellipse((x * DPI - r, (SHEET - y) * DPI - r, x * DPI + r, (SHEET - y) * DPI + r), fill=(24, 32, 30))
    box = top.getbbox() if len(sys.argv) < 4 else tuple(int(v) for v in sys.argv[3].split(","))
    image = image.crop(box)
    image.thumbnail((1600, 1600), Image.LANCZOS)
    image.save(sys.argv[2], quality=84)
    print(image.size)
