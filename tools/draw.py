#!/usr/bin/env python3
"""Draw every card.svg and the overview in assets/. The red mark is always the slug note."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPER, INK, PALE, RED, WHITE = "#eef2ec", "#1f3a2d", "#c3cfc2", "#d9402b", "#fbfcfa"


def box(x, y, w, h, fill=WHITE, stroke=INK, r=2, sw=1.6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def note(x, y, red=False, w=34, h=24):
    fill, line = (RED, WHITE) if red else (WHITE, PALE)
    return (box(x, y, w, h, fill, RED if red else INK) +
            "".join(f'<path d="M{x+6} {y+k}h{w-12}" stroke="{line}" stroke-width="2"/>' for k in range(8, h - 4, 6)))


def line(d, color=INK, w=1.6, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{extra}/>'


def label(x, y, text, size=13, anchor="start", color=INK, weight="normal"):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{weight}">{text}</text>'


# Each picture is drawn in a 260 by 150 space.
def luhmann():
    cards = [(16, 20, "1", True), (86, 20, "1a", False), (16, 92, "2", False), (86, 92, "2a", False), (156, 92, "2b", False)]
    wires = line("M58 34H86M58 106H86M128 106H156") + line("M107 48C107 72 180 66 176 92", INK, 1.4, "4 3") + line("M37 48C37 74 92 66 100 92", RED, 1.8, "4 3")
    return wires + "".join(box(x, y, 42, 28, RED if red else WHITE, RED if red else INK) +
                           label(x + 21, y + 19, t, 14, "middle", WHITE if red else INK) for x, y, t, red in cards)


def darwin():
    out = ""
    for i, (count, red) in enumerate(((2, 1), (4, 0), (1, 0))):
        x = 18 + i * 78
        out += "".join(note(x + 9 + (k % 2) * 6, 74 - k * 13, bool(red and k == 1), 40, 24) for k in reversed(range(count)))
        out += box(x, 82, 66, 48, PALE) + line(f"M{x+16} 106h34")
    return out


def da_vinci():
    return (box(44, 8, 172, 134) + line("M62 56h70M62 56v52M62 108h70", INK, 2) +
            line("M84 56c-6-18 8-26 14-12c10-12 20 2 10 12", INK, 1.8) +
            line("M84 108c-6-14 6-20 12-8", INK, 1.8) + line("M106 106c10-12 22-8 30 0c4-10 10-8 10-14", RED, 3) +
            f'<circle cx="184" cy="36" r="13" fill="none" stroke="{INK}" stroke-width="1.8"/>' +
            line("M184 16v-4M184 60v-4M160 36h4M204 36h4") + line("M160 78h42M160 88h34M160 98h42M160 108h26", PALE, 2.4) +
            line("M62 126h120", PALE, 2.4))


def locke():
    out = ""
    for c, vowel in enumerate("aeiou"):
        out += label(66 + c * 38, 22, vowel, 14, "middle")
    for r, letter in enumerate("BSTV"):
        y = 32 + r * 28
        out += label(30, y + 19, letter, 15, "middle", weight="bold")
        for c in range(5):
            red = (r, c) == (1, 4)
            mark = (r, c) in ((0, 0), (1, 2), (2, 3))
            out += box(48 + c * 38, y, 36, 26, RED if red else PALE if mark else WHITE, RED if red else INK, 0, 1.2)
            if red:
                out += label(66 + c * 38, y + 18, "slug", 12, "middle", WHITE)
    return out


def franklin():
    out = "".join(label(94 + c * 24, 24, d, 13, "middle") for c, d in enumerate("MTWTFSS"))
    dots = {(0, 0), (0, 2), (1, 2), (2, 0), (2, 1), (2, 2), (2, 4)}
    for r, name in enumerate(("Notice", "Ask", "Finish")):
        y = 34 + r * 36
        out += label(74, y + 23, name, 14, "end")
        for c in range(7):
            out += box(82 + c * 24, y, 24, 36, WHITE, INK, 0, 1)
            if (r, c) in dots:
                out += f'<circle cx="{94+c*24}" cy="{y+18}" r="5" fill="{RED if (r, c) == (0, 0) else INK}"/>'
    return out


def aurelius():
    out = ""
    for k, (width, alpha) in enumerate(((120, .25), (150, .5), (180, 1))):
        y = 18 + k * 44
        out += f'<g opacity="{alpha}">' + line(f"M{130-width/2} {y}h{width}M{130-width/2} {y+12}h{width*.7}", RED, 5) + "</g>"
    return out + line("M40 140h180", INK, 1.6)


def llm_wiki():
    out = "".join(note(14, 10 + k * 34, k == 0) for k in range(4))
    out += line("M52 22L104 44M52 56L104 48M52 90L104 102M52 124L104 106", INK, 1.4)
    out += box(106, 28, 56, 38) + box(106, 86, 56, 38) + line("M134 66v20", RED, 2.4)
    out += line("M114 40h26", RED, 4) + line("M114 52h36M114 100h36M114 112h24", PALE, 3)
    return out + line("M162 47L198 70M162 105L198 80") + box(198, 52, 46, 46, PALE) + label(221, 80, "you", 14, "middle")


def folders(names, red_at):
    out = ""
    for i, name in enumerate(names):
        y = 8 + i * 35
        out += line(f"M16 {y+28}V{y}h22l6 6h58v22z", INK, 1.6).replace('fill="none"', f'fill="{PALE}"')
        out += label(114, y + 21, name, 14)
        if i == red_at:
            out += note(42, y + 1, True, 34, 22)
    return out


def para():
    return folders(("Projects", "Areas", "Resources", "Archive"), 1)


def gtd():
    out = note(10, 60, True) + line("M46 72h26") + line("M96 48L120 72L96 96L72 72Z", INK, 1.6).replace('fill="none"', f'fill="{PALE}"')
    out += label(96, 77, "do?", 13, "middle") + line("M120 72h22M142 24v96M142 24h12M142 72h12M142 120h12")
    for y, name, red in ((24, "Next action", True), (72, "Project", False), (120, "Reference", False)):
        out += box(154, y - 14, 98, 28, RED if red else WHITE, RED if red else INK) + label(203, y + 5, name, 14, "middle", WHITE if red else INK)
    return out


def evergreen():
    out = line("M70 36L130 82L196 34M130 82L78 122M70 36L78 122")
    for x, y, r, red in ((70, 36, 20, True), (196, 34, 16, False), (130, 82, 26, False), (78, 122, 13, False)):
        out += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED if red else WHITE}" stroke="{RED if red else INK}" stroke-width="1.8"/>'
    return out


def johnny_decimal():
    out = label(14, 18, "10-19", 16, weight="bold") + label(70, 18, "Home", 14)
    rows = ((46, "11", "Balcony", 28, 0), (70, "11.11", "Light", 56, 0), (94, "11.12", "Slug damage", 56, 1),
            (118, "12", "Plants", 28, 0), (142, "12.11", "Tomatoes", 56, 0))
    for y, number, title, x, red in rows:
        if red:
            out += box(x - 6, y - 16, 170, 22, RED, RED)
        out += label(x, y, number, 14, color=WHITE if red else INK, weight="bold") + label(x + (52 if "." in number else 28), y, title, 14, color=WHITE if red else INK)
    return out


def cornell():
    out = box(54, 6, 152, 138) + line("M104 6V108M54 108H206")
    out += label(79, 36, "Why?", 14, "middle", RED) + line("M114 26h78M114 36h60", RED, 4)
    out += label(79, 68, "What?", 14, "middle") + line("M114 60h78M114 70h48M114 86h70", PALE, 4)
    return out + line("M64 122h130M64 132h90", PALE, 4)


ORDER = [("luhmann", luhmann, "Luhmann"), ("darwin", darwin, "Darwin"), ("da-vinci", da_vinci, "Da Vinci"),
         ("locke", locke, "Locke"), ("franklin", franklin, "Franklin"), ("aurelius", aurelius, "Marcus Aurelius"),
         ("llm-wiki", llm_wiki, "LLM Wiki"), ("para", para, "PARA"), ("gtd", gtd, "GTD"),
         ("evergreen", evergreen, "Evergreen"), ("johnny-decimal", johnny_decimal, "Johnny.Decimal"), ("cornell", cornell, "Cornell")]
STYLE = "<style>text{font-family:Georgia,'Times New Roman',serif}</style>"


def svg(width, height, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{title}">{STYLE}'
            f'<rect width="{width}" height="{height}" rx="14" fill="{PAPER}"/>{body}</svg>\n')


def main():
    for slug, draw, title in ORDER:
        body = f'<g transform="translate(100 30) scale(2)">{draw()}</g>'
        (ROOT / "brains" / slug / "card.svg").write_text(
            svg(720, 360, f"The slug note, in red, filed the {title} way", body), encoding="utf-8")
    cells = ""
    for i, (_, draw, title) in enumerate(ORDER):
        x, y = 40 + i % 4 * 290, 130 + i // 4 * 226
        cells += f'<g transform="translate({x} {y})">{label(4, 0, title, 20, weight="bold")}<g transform="translate(0 16)">{draw()}</g></g>'
    head = label(44, 68, "The same five notes in twelve second brains.", 34) + label(1156, 68, "Follow the red one.", 24, "end", RED)
    (ROOT / "assets").mkdir(exist_ok=True)
    (ROOT / "assets" / "overview.svg").write_text(svg(1200, 790, "The same five notes filed in twelve second brains, with one note in red", head + cells), encoding="utf-8")


if __name__ == "__main__":
    main()
