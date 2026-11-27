#!/usr/bin/env python3
"""news-image-20261127: draw "The World Today, Friday 27 November 2026".

A Broadcast News Package poster (Lemo-Opuscar style: ink / lemon / gold /
paper, brand plate, numbered rundown rows, paper strap, mono datelines,
one stamp on the lead story only) summing up 30 world-news stories of
Friday 27 November 2026.

Standard library only. No network, no clock, no randomness: both runs
write identical bytes. Writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR).
"""

import os
import struct
import zlib
from math import sqrt

W, H = 1024, 1024

# ---- Lemo news-package palette (STYLE.md section 4) ----
INK = (0x12, 0x14, 0x17)
INK2 = (0x1B, 0x1E, 0x23)
INK3 = (0x22, 0x26, 0x2C)
LEMON = (0xF2, 0xCF, 0x1D)
LEMON_LT = (0xF8, 0xDE, 0x4A)
LEMON_DK = (0xD8, 0xB3, 0x0C)
GOLD = (0xD4, 0xB0, 0x64)
PAPER = (0xF4, 0xF1, 0xE8)
OLIVE = (0x6E, 0x5A, 0x1E)   # secondary text on paper (gold is too weak there)

# ---- Hand-built condensed bitmap font: 5x7 cells ----
# Each glyph is 7 rows of 5 characters ('#' = set, '.' = clear).
FONT = {
    'A': (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'B': ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    'C': (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    'D': ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    'E': ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    'F': ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    'G': (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    'H': ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'I': ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"),
    'J': ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    'K': ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    'L': ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    'M': ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    'N': ("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"),
    'O': (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'P': ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    'Q': (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    'R': ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    'S': (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    'T': ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    'U': ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'V': ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    'W': ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    'X': ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    'Y': ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    'Z': ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    '0': (".###.", "#..##", "#.#.#", "##..#", "#...#", "#...#", ".###."),
    '1': ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    '2': (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    '3': ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    '4': ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    '5': ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    '6': (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    '7': ("#####", "....#", "...#.", "...#.", "..#..", "..#..", "..#.."),
    '8': (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    '9': (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    '.': (".....", ".....", ".....", ".....", ".....", ".....", "..#.."),
    ',': (".....", ".....", ".....", ".....", ".....", "..##.", ".#..."),
    ':': (".....", "..#..", ".....", ".....", ".....", "..#..", "....."),
    ';': (".....", "..#..", ".....", ".....", ".....", "..##.", ".#..."),
    '!': ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    '?': (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    '-': (".....", ".....", ".....", "#####", ".....", ".....", "....."),
    '/': ("....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."),
    '(': ("...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."),
    ')': (".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."),
    '%': ("##..#", "##.#.", "...#.", "..#..", ".#...", "#.##.", "#.##."),
    '$': ("..#..", ".####", "#.#..", ".###.", "..#.#", "####.", "..#.."),
    '&': (".##..", "#..#.", "#..#.", ".#...", "#.#.#", "#..#.", ".##.#"),
    '+': (".....", ".....", "..#..", "#####", "..#..", ".....", "....."),
    '=': (".....", ".....", "#####", ".....", "#####", ".....", "....."),
    '*': (".....", "#.#.#", ".###.", "#####", ".###.", "#.#.#", "....."),
    '#': (".#.#.", ".#.#.", "#####", ".#.#.", "#####", ".#.#.", ".#.#."),
    '@': (".###.", "#...#", "#.###", "#.#.#", "#.##.", "#....", ".###."),
    '"': (".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."),
    "'": ("..#..", "..#..", ".....", ".....", ".....", ".....", "....."),
    chr(8226): (".....", ".....", ".....", ".###.", ".###.", ".....", "....."),
    chr(183): (".....", ".....", ".....", "..#..", ".....", ".....", "....."),
    ' ': (".....", ".....", ".....", ".....", ".....", ".....", "....."),
}
ALIASES = {'\u2013': '-', '\u2014': '-', '\u2019': "'", '\u2018': "'",
           '\u201c': '"', '\u201d': '"', '\u2026': '.'}


def glyph(ch):
    ch = ALIASES.get(ch, ch)
    return FONT.get(ch, FONT[' '])


def text_width(s, scale):
    return len(s) * 6 * scale - scale


# ---- Canvas ----
class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(w * h * 3)
        self.rect(0, 0, w, h, bg)

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = c

    def rect(self, x, y, w, h, c):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.px[i], self.px[i + 1], self.px[i + 2] = c

    def hline(self, x, y, w, c):
        self.rect(x, y, w, 1, c)

    def vline(self, x, y, h, c):
        self.rect(x, y, 1, h, c)

    def line(self, x0, y0, x1, y1, c, thick=1):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err, x, y = dx - dy, x0, y0
        while True:
            self.rect(x - thick // 2, y - thick // 2, thick, thick, c)
            if x == x1 and y == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x += sx
            if e2 < dx:
                err += dx
                y += sy

    def poly(self, pts, c):
        """Scanline fill of a simple polygon."""
        ys = [p[1] for p in pts]
        for y in range(min(ys), max(ys) + 1):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for j in range(0, len(xs) - 1, 2):
                self.rect(int(round(xs[j])), y,
                          max(1, int(round(xs[j + 1])) - int(round(xs[j]))), 1, c)

    def circle(self, cx, cy, r, c):
        for dy in range(-r, r + 1):
            dx = int(sqrt(r * r - dy * dy))
            self.rect(cx - dx, cy + dy, dx * 2 + 1, 1, c)

    def ring(self, cx, cy, r, c, thick=2):
        for dy in range(-r - thick, r + thick + 1):
            for dx in range(-r - thick, r + thick + 1):
                d = sqrt(dx * dx + dy * dy)
                if r - thick < d <= r:
                    self.set(cx + dx, cy + dy, c)

    def text(self, x, y, s, scale, c):
        cx = x
        for ch in s:
            g = glyph(ch)
            for r, row in enumerate(g):
                for col, bit in enumerate(row):
                    if bit == '#':
                        self.rect(cx + col * scale, y + r * scale,
                                  scale, scale, c)
            cx += 6 * scale
        return cx

    def text_centred(self, x, y, w, s, scale, c):
        tw = text_width(s, scale)
        self.text(x + (w - tw) // 2, y, s, scale, c)


def wrap(text, max_chars):
    """Greedy word wrap; returns a list of lines, each <= max_chars."""
    words = text.split(' ')
    lines, cur = [], ''
    for wd in words:
        trial = (cur + ' ' + wd) if cur else wd
        if len(trial) <= max_chars:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


# ---- The day's news: 30 stories, Friday 27 November 2026 ----
LEAD_HEAD = ["DRONE STRIKE ON KUWAIT", "KILLS TWO ITALIANS"]
LEAD_SUB = "TEHRAN DENIES ROLE - 2 RHEINMETALL TECHNICIANS DEAD"

TOP = [
    ("2", "HAMAS WEIGHS RESPONSE AFTER ISRAEL KILLS 10 IN GAZA", "pin"),
    ("3", "UK NET MIGRATION FALLS TO LOWEST SINCE 1997", "bars"),
    ("4", "BANGKOK REFINERY BLAST INJURES NINE, PLANT SHUT", "flame"),
]

SECTIONS = [
    ("WORLD", [
        ("5", "DEPARDIEU TO STAND TRIAL FOR RAPE"),
        ("6", "TRUMP URGES PUTIN TO END EUROPE WAR"),
        ("7", "KIM VOWS MORE NUCLEAR WEAPONS"),
        ("8", "RAMAPHOSA WINS IMPEACHMENT COURT BID"),
        ("9", "HOUTHIS THREATEN SAUDI RED SEA PORTS"),
        ("10", "US ARMY DESTROYS EXPLOSIVES STOCKPILE"),
        ("11", 'INDIA-CHINA BORDER "GENERALLY STABLE"'),
        ("12", "INDONESIA MINE RESCUE RACE UNDER WAY"),
        ("13", "CAIRO TANKER FIRE KILLS AT LEAST 31"),
        ("14", "TURKIYE AND SAUDI SIGN MILITARY PACT"),
        ("15", "NZ COALITION HOLDS 67-OF-131 MAJORITY"),
        ("16", "CHINA DRONES RESHAPE ASIA'S ARMIES"),
    ]),
    ("MARKETS & BUSINESS", [
        ("17", "BLACK FRIDAY: 182.7M SHOPPERS"),
        ("18", "US Q3 GDP REVISED UP TO 4.3%"),
        ("19", 'TRUMP SEEKS PROBE OF "FAKE" GDP DATA'),
        ("20", "EU DEBATES 1.6 TRILLION EURO BUDGET"),
        ("21", "MUSK: SPACEX SHARES FOR US CHILDREN"),
        ("22", "ASIA MARKETS RIDE NVIDIA AI BET"),
    ]),
    ("SPORT", [
        ("23", "GUKESH, SINDAROV DRAW MARATHON GAME 3"),
        ("24", "SINNER OUT OF AUSTRALIAN OPEN 2027"),
    ]),
    ("CULTURE & MORE", [
        ("25", "PAKISTAN ASTRONAUT HEADS FOR TIANGONG"),
        ("26", "SRI LANKA MASS GRAVE REOPENS WOUNDS"),
        ("27", "AUSTRALIA ONLINE SAFETY FINES LOOM"),
        ("28", "SERBIA SETS PRESIDENTIAL VOTE 27 DEC"),
        ("29", "BANGLADESH GARMENT WAGE RISES 36%"),
        ("30", "INDIA SC: JUDGE ON PMLA BENCH NEEDED"),
    ]),
]

MX = 24          # outer margin
CW = 976         # content width
COLW = 484       # rundown column width
GAP = 8


def draw_pictogram(cv, kind, x, y, s=40):
    """Small schematic pictograms, drawn in code (ILLUSTRATION)."""
    if kind == "bars":  # tariff / markets chart: rising bars + gold trend
        for i, hgt in enumerate((13, 23, 33)):
            cv.rect(x + 3 + i * 13, y + s - 3 - hgt, 9, hgt, LEMON)
        cv.line(x + 2, y + s - 18, x + 38, y + 3, GOLD, 3)
    elif kind == "pin":  # map pin over Gaza
        cv.circle(x + 20, y + 14, 11, LEMON)
        cv.circle(x + 20, y + 14, 4, INK2)
        cv.poly([(x + 11, y + 21), (x + 29, y + 21), (x + 20, y + 36)], LEMON)
        cv.line(x + 5, y + 38, x + 35, y + 38, GOLD, 2)
    elif kind == "flame":  # refinery flame
        cv.rect(x + 16, y + 24, 8, 12, LEMON)
        cv.poly([(x + 11, y + 24), (x + 29, y + 24), (x + 20, y + 6)], GOLD)
        cv.rect(x + 8, y + 36, 24, 3, LEMON_DK)


def draw_stamp(cv, x, y, w, h, label):
    """One stamp: lemon fill, double frame, slanted (parallelogram) sides."""
    slant = 8
    cv.poly([(x + slant, y), (x + w, y), (x + w - slant, y + h), (x, y + h)],
            LEMON_DK)
    cv.poly([(x + slant + 3, y + 3), (x + w - 3, y + 3),
             (x + w - slant - 3, y + h - 3), (x + 3, y + h - 3)], LEMON)
    cv.text_centred(x, y + (h - 14) // 2, w, label, 2, INK)


def draw_masthead(cv):
    # brand plate: lemon parallelogram, ink + gold bars at the left
    cv.poly([(42, 16), (620, 16), (602, 100), (24, 100)], LEMON)
    cv.rect(52, 30, 6, 56, GOLD)
    cv.rect(62, 30, 6, 56, INK)
    cv.text(80, 40, "THE WORLD TODAY", 5, INK)
    # date block, right
    cv.text(660, 22, "FRIDAY", 2, GOLD)
    cv.text(660, 50, "27 NOVEMBER 2026", 3, PAPER)
    cv.hline(660, 92, 340, GOLD)
    cv.text(660, 98, "THE DAY IN ONE PAGE - ILLUSTRATION / SCHEMATIC", 1, GOLD)
    # gold rule under the masthead
    cv.rect(MX, 112, CW, 3, GOLD)


def draw_lead(cv):
    y, th = 124, 96
    x = MX
    cv.rect(x, y, CW, th, INK2)
    cv.rect(x, y, CW, 6, LEMON)              # accent top edge
    # number block
    cv.rect(x + 10, y + 30, 36, 36, LEMON)
    cv.text_centred(x + 10, y + 30 + (36 - 21) // 2, 36, "1", 3, INK)
    # headline, scale 3, two lines
    ty = y + 14
    for ln in LEAD_HEAD:
        cv.text(x + 56, ty, ln, 3, PAPER)
        ty += 24
    cv.text(x + 56, y + 70, LEAD_SUB, 2, GOLD)
    # the poster's ONLY stamp, on the lead story
    draw_stamp(cv, x + CW - 180, y + 30, 170, 36, "TEHRAN DENIES")


def draw_top(cv):
    y, th, tw = 228, 80, 320
    for idx, (num, headline, kind) in enumerate(TOP):
        x = MX + idx * (tw + GAP)
        cv.rect(x, y, tw, th, INK2)
        cv.rect(x, y, tw, 6, LEMON)          # accent top edge
        cv.rect(x + 8, y + 25, 30, 30, LEMON)
        cv.text_centred(x + 8, y + 25 + (30 - 14) // 2, 30, num, 2, INK)
        draw_pictogram(cv, kind, x + tw - 48, y + 20)
        lines = wrap(headline, 18)
        ty = y + (th - len(lines) * 16) // 2
        for ln in lines:
            cv.text(x + 46, ty, ln, 2, PAPER)
            ty += 16


def draw_sections(cv):
    y = 316
    for name, stories in SECTIONS:
        tab_w = text_width(name, 2) + 22
        cv.rect(MX, y, tab_w, 30, LEMON)     # category tab
        cv.text(MX + 11, y + 8, name, 2, INK)
        if name == "MARKETS & BUSINESS":
            # proportion-bar strip for the Black Friday item (NRF estimate):
            # 182.7M shoppers against a 200M scale, one scale, one bar.
            cv.text(600, y + 10, "NRF: 182.7M SHOPPERS", 1, GOLD)
            cv.rect(760, y + 10, 110, 10, INK3)
            cv.rect(760, y + 10, 100, 10, LEMON)
            cv.text(880, y + 10, "OF 200M", 1, GOLD)
        y += 36
        rows = (len(stories) + 1) // 2
        for r in range(rows):
            for c in range(2):
                i = r * 2 + c
                if i >= len(stories):
                    continue
                num, headline = stories[i]
                x = MX + c * (COLW + GAP)
                ry = y + r * 36
                cv.rect(x, ry + 4, 28, 28, LEMON)
                cv.text_centred(x, ry + 4 + (28 - 14) // 2, 28, num, 2, INK)
                cv.text(x + 36, ry + 11, headline, 2, PAPER)
                cv.hline(x, ry + 34, COLW, INK3)
        y += rows * 36 + 8


def draw_footer(cv):
    cv.rect(MX, 976, CW, 40, PAPER)
    cv.text(MX + 12, 982,
            "FRIDAY 27 NOVEMBER 2026 - THE DAY'S WORLD NEWS", 2, INK)
    cv.text(MX + 12, 1001,
            "SOURCES: REUTERS, BBC, NYT, AP - ALL PICTURES DRAWN IN CODE",
            1, OLIVE)


def build():
    cv = Canvas(W, H, INK)
    draw_masthead(cv)
    draw_lead(cv)
    draw_top(cv)
    draw_sections(cv)
    draw_footer(cv)
    return cv


# ---- PNG encoder (stdlib only: zlib + struct) ----
def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def encode_png(cv):
    raw = bytearray()
    for yy in range(cv.h):
        raw.append(0)  # filter: None
        base = yy * cv.w * 3
        raw += cv.px[base:base + cv.w * 3]
    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n"
            + _chunk(b"IHDR", ihdr)
            + _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + _chunk(b"IEND", b""))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = encode_png(build())
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
