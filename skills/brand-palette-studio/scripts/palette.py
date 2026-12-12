"""Create a self-contained sRGB proof from a small anonymous palette list."""
import argparse
import json
from pathlib import Path
import re
import sys
from xml.sax.saxutils import escape

ROLES = ("paper", "ink", "accent", "on_accent")
PAIRS = (("ink", "paper"), ("on_accent", "accent"), ("accent", "paper"))


def unique(pairs):
    row = dict(pairs)
    if len(row) != len(pairs):
        raise ValueError
    return row


def read_routes(path):
    if not path.is_file() or path.is_symlink() or path.stat().st_size > 16384:
        raise ValueError
    rows = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    if not isinstance(rows, list) or not 1 <= len(rows) <= 6:
        raise ValueError
    names = set()
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"name", *ROLES}:
            raise ValueError
        name = row["name"]
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 &-]{0,14}", name):
            raise ValueError
        if name.strip().casefold() in names:
            raise ValueError
        names.add(name.strip().casefold())
        for role in ROLES:
            if not re.fullmatch("#[0-9A-Fa-f]{6}", row[role]):
                raise ValueError
    return rows


def luminance(value):
    rgb = [int(value[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in rgb]
    return sum(c * w for c, w in zip(linear, (.2126, .7152, .0722)))


def measure(row, target):
    pairs = []
    for fg, bg in PAIRS:
        lo, hi = sorted((luminance(row[fg]), luminance(row[bg])))
        ratio = (hi + .05) / (lo + .05)
        status = "measure"
        if target is not None and fg != "accent":
            status = "met" if ratio >= target else "below"
        pairs.append(dict(pair=f"{fg}/{bg}", ratio=ratio, result=status))
    return pairs


def board(rows, reports, target):
    height = 114 + 254 * len(rows)
    note = "ratios only" if target is None else f"text target {target:g}:1"
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="{height}" '
             f'viewBox="0 0 1120 {height}" font-family="Arial, sans-serif">',
             '<rect width="100%" height="100%" fill="#ffffff"/>',
             '<text x="36" y="52" font-size="30" font-weight="700">Colour studies</text>',
             f'<text x="1084" y="50" text-anchor="end" font-size="15">sRGB / {note}</text>']
    for i, (row, pairs) in enumerate(zip(rows, reports)):
        parts.append(f'<g transform="translate(36,{88 + i * 254})">')
        parts.append(f'<rect width="426" height="210" fill="{row["paper"]}"/>')
        parts.append(f'<text x="22" y="50" fill="{row["ink"]}" font-size="22" '
                     f'font-weight="700">{i+1:02} / {escape(row["name"])}</text>')
        parts.append(f'<rect x="22" y="84" width="144" height="98" fill="{row["accent"]}"/>')
        parts.append(f'<text x="94" y="150" text-anchor="middle" font-size="50" '
                     f'fill="{row["on_accent"]}">Aa</text>')
        for j, p in enumerate(pairs):
            label = ("Type", "On accent", "Accent")[j]
            label_ratio = f'{p["ratio"]:.2f}'
            if p["result"] == "below" and float(label_ratio) >= target:
                label_ratio = f"<{target:g}"
            parts.append(f'<text x="184" y="{109 + 29*j}" font-size="13" fill="{row["ink"]}">'
                         f'{label}  {escape(label_ratio)}:1  /  {p["result"]}</text>')
        for j, role in enumerate(ROLES):
            x = 452 + 153 * j
            parts.extend([f'<rect x="{x}" width="137" height="137" fill="{row[role]}" '
                          'stroke="#888888" stroke-width=".5"/>',
                          f'<text x="{x}" y="166" font-size="15">{role.replace("_", " ").title()}</text>',
                          f'<text x="{x}" y="192" font-size="18" font-family="monospace">{row[role]}</text>'])
        parts.append("</g>")
    return "\n".join(parts + ["</svg>"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--target", type=float)
    parser.add_argument("--svg", type=Path)
    args = parser.parse_args()
    try:
        if args.target is not None and not 1 <= args.target <= 21:
            raise ValueError
        rows = read_routes(args.input)
        reports = [measure(r, args.target) for r in rows]
        if args.svg:
            if args.svg.suffix.lower() != ".svg" or ":" in args.svg.name:
                raise ValueError
            with args.svg.open("x", encoding="utf-8") as out:
                out.write(board(rows, reports, args.target))
    except (ValueError, TypeError, OSError, RecursionError):
        print(json.dumps({"error": "Check routes, target and unused SVG destination."}))
        return 2
    print(json.dumps({"target": args.target, "routes_in_input_order": reports}))
    return int(any(p["result"] == "below" for pairs in reports for p in pairs))


if __name__ == "__main__":
    sys.exit(main())
