"""Draw four fictional review inputs in a NEW directory using Pillow 12."""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def card(date, credit_x=546):
    canvas = Image.new("RGB", (800, 480), "#152c39")
    draw = ImageDraw.Draw(canvas)
    ink = "#f4f1de"
    draw.rectangle((30, 30, 770, 34), fill="#e69f55")
    draw.ellipse((662, 66, 752, 156), outline=ink, width=5)
    draw.text((40, 75), "Paper Night", fill=ink, font=ImageFont.load_default(size=70))
    draw.text((40, 195), date, fill=ink, font=ImageFont.load_default(size=102))
    draw.text((credit_x, 425), "Art by Example Studio", fill=ink,
              font=ImageFont.load_default(size=18))
    return canvas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    directory = parser.parse_args().output
    directory.mkdir(exist_ok=False)
    card("12 MAY").save(directory / "reference.png")
    corrected = card("19 MAY")
    card("19 MAY", credit_x=680).save(directory / "amber.png")
    corrected.resize((125, 75), Image.Resampling.LANCZOS).save(directory / "indigo.png")
    corrected.save(directory / "teal.png")


if __name__ == "__main__":
    main()
