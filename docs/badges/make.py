"""Generate the README badge showcase: ribbon shields + pixel-art cards.

Each badge stands for a real, linkable milestone. Add one by appending to
SHIELDS or CARDS, then run: python docs/badges/make.py
"""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = "font-family=\"'Segoe UI', Ubuntu, Arial, sans-serif\""

# ---- emblem icons for shields: 32x32 grids, '#' = filled -------------------
ICONS = {
    "merge": [
        "................................",
        "......####......................",
        ".....######.....................",
        ".....######.............####....",
        ".....######............######...",
        "......####.............######...",
        ".......##..............######...",
        ".......##...............####....",
        ".......##................##.....",
        ".......##................##.....",
        ".......##................##.....",
        ".......##...............##......",
        ".......##..............##.......",
        ".......##............###........",
        ".......##.........####..........",
        ".......##......####.............",
        ".......##...###.................",
        ".......##.##....................",
        ".......####.....................",
        ".......##.......................",
        ".......##.......................",
        ".......##.......................",
        ".......##.......................",
        "......####......................",
        ".....######.....................",
        ".....######.....................",
        ".....######.....................",
        "......####......................",
    ],
    "bug": [
        "...........#........#...........",
        "............#......#............",
        ".............#....#.............",
        "............########............",
        "...........##########...........",
        "...........##########...........",
        "....#.......########.......#....",
        ".....#....############....#.....",
        "......#..##############..#......",
        ".......####....##....####.......",
        "..........#....##....#..........",
        "...#######.....##.....#######...",
        "..........#....##....#..........",
        ".........##....##....##.........",
        ".......####....##....####.......",
        "......#..##....##....##..#......",
        ".....#...#.....##.....#...#.....",
        "....#....##....##....##....#....",
        "..........##...##...##..........",
        "...........############.........",
        ".............########...........",
    ],
    "chat": [
        "..######################........",
        ".########################.......",
        "##########################......",
        "###......................##.....",
        "###..##################..##.....",
        "###......................##.....",
        "###..##############......##.....",
        "###......................##.....",
        "###..################....##.....",
        "###......................##.....",
        "##########################......",
        ".########################.......",
        "......####......................",
        ".....###........................",
        "....##..........................",
        "...#............................",
    ],
}

SHIELDS = [
    # file, title lines, ribbon text, icon, main colour, light colour
    ("keploy-contributor", ["Keploy", "Contributor"], "OPEN SOURCE", "merge", "#5b3cc4", "#8f74ff"),
    ("bug-hunter", ["Bug", "Hunter"], "KEPLOY", "bug", "#b03a48", "#ff7a87"),
    ("community-helper", ["Community", "Helper"], "DISCUSSIONS", "chat", "#1f7a8c", "#5fd1e3"),
]

# ---- pixel cards: 16x16 art, palette per card ------------------------------
CARDS = [
    ("pull-shark", "Pull Shark", "#2b6cb0", "#90cdf4", {"b": "#4a90d9", "w": "#e8f4ff", "k": "#10243f"}, [
        "................",
        ".......b........",
        "......bb........",
        ".....bbb........",
        "....bbbbb......b",
        "..bbbbbbbbb...bb",
        ".bbkbbbbbbbbbbb.",
        "bbbbbbbbbbbbbbb.",
        "wwwwwwwbbbbb.bb.",
        ".wwwwwwwwbb...bb",
        "..wwwwww........",
        "....ww..........",
        "................",
    ]),
    ("yolo", "YOLO", "#9c4221", "#fbd38d", {"o": "#f6ad55", "r": "#e53e3e", "y": "#faf089", "k": "#2d1a0e"}, [
        "......kkkk......",
        ".....kooook.....",
        "....koooooook...",
        "....kokkkkok....",
        "....kokyykok....",
        "....kokkkkok....",
        "....koooooook...",
        "...kkoooooookk..",
        "..koko.oo.okok..",
        "..kk..koook.kk..",
        "......krrrk.....",
        ".....kryyyrk....",
        "......kyyyk.....",
        ".......kyk......",
        "........k.......",
    ]),
    ("quickdraw", "Quickdraw", "#6b46c1", "#f6e05e", {"y": "#f6e05e", "o": "#ed8936", "k": "#2a1a4a"}, [
        "..........kkkk..",
        ".........kyyyk..",
        "........kyyyk...",
        ".......kyyyk....",
        "......kyyyk.....",
        ".....kyyykkkkk..",
        "....kyyyyyyyyk..",
        "...kkkkkyyyyk...",
        ".......kyyyk....",
        "......kyyok.....",
        ".....kyook......",
        "....kyok........",
        "...kook.........",
        "...kk...........",
    ]),
]


def shield(fname, title, ribbon, icon, main, light):
    rows = ICONS[icon]
    px = 3
    ox, oy = 110 - 16 * px, 62 - len(rows) * px // 2
    icon_svg = "".join(
        f'<rect x="{ox + i * px}" y="{oy + j * px}" width="{px}" height="{px}"/>'
        for j, r in enumerate(rows) for i, ch in enumerate(r) if ch == "#")
    t1, t2 = (title + [""])[:2]
    ty = 158 if t2 else 172
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="220" height="270" viewBox="0 0 220 270" role="img" aria-label="{' '.join(title)} badge">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{light}"/><stop offset="1" stop-color="{main}"/></linearGradient>
<linearGradient id="s" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="c"><path d="M40 70 H180 V215 L110 262 L40 215 Z"/></clipPath></defs>
<path d="M40 70 H180 V215 L110 262 L40 215 Z" fill="url(#g)"/>
<g clip-path="url(#c)"><rect x="-120" y="60" width="80" height="210" fill="url(#s)" transform="skewX(-20)"><animate attributeName="x" values="-120;300" dur="3.5s" repeatCount="indefinite"/></rect></g>
<circle cx="110" cy="62" r="56" fill="#fff"/><circle cx="110" cy="62" r="49" fill="#16141f"/>
<g fill="{light}">{icon_svg}</g>
<text x="110" y="{ty}" text-anchor="middle" fill="#fff" font-size="21" font-weight="700" {FONT}>{t1}</text>
<text x="110" y="{ty + 25}" text-anchor="middle" fill="#fff" font-size="21" font-weight="700" {FONT}>{t2}</text>
<path d="M4 196 L28 196 L22 210 L28 224 L4 224 Z M216 196 L192 196 L198 210 L192 224 L216 224 Z" fill="#3a3a44"/>
<rect x="22" y="192" width="176" height="34" fill="#16141f"/>
<text x="110" y="215" text-anchor="middle" fill="#fff" font-size="14" font-weight="800" letter-spacing="2" {FONT}>{ribbon}</text>
</svg>
'''


def card(fname, label, frame, glow, pal, rows):
    px = 10
    w = max(len(r) for r in rows)
    ox, oy = 130 - w * px // 2, 150 - len(rows) * px // 2
    art = "".join(
        f'<rect x="{ox + i * px}" y="{oy + j * px}" width="{px}" height="{px}" fill="{pal[ch]}"/>'
        for j, r in enumerate(rows) for i, ch in enumerate(r) if ch in pal)
    stars = "".join(f'<rect x="{x}" y="{y}" width="4" height="4" fill="#fff" opacity=".7"><animate attributeName="opacity" values=".2;1;.2" dur="{d}s" repeatCount="indefinite"/></rect>'
                    for x, y, d in [(52, 60, 2), (205, 78, 3), (70, 228, 2.5), (196, 214, 1.8), (120, 52, 2.2)])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="260" height="310" viewBox="0 0 260 310" role="img" aria-label="{label} card" shape-rendering="crispEdges">
<rect x="4" y="4" width="252" height="302" rx="14" fill="{frame}"/>
<rect x="12" y="12" width="236" height="286" rx="9" fill="{glow}" opacity=".35"/>
<rect x="24" y="24" width="212" height="226" fill="#0e0c1a"/>
{stars}
<g>{art}<animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="2.4s" repeatCount="indefinite"/></g>
<rect x="24" y="256" width="212" height="38" fill="#0e0c1a"/>
<text x="130" y="282" text-anchor="middle" fill="{glow}" font-size="20" font-weight="800" font-family="ui-monospace, Consolas, monospace">{label}</text>
</svg>
'''


if __name__ == "__main__":
    for s in SHIELDS:
        open(os.path.join(OUT, s[0] + ".svg"), "w", encoding="utf-8").write(shield(*s))
    for c in CARDS:
        assert all(ch in c[4] or ch == "." for r in c[5] for ch in r), c[0]
        open(os.path.join(OUT, c[0] + ".svg"), "w", encoding="utf-8").write(card(*c))
    print("ok", len(SHIELDS) + len(CARDS), "badges")
