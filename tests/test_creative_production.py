"""Fictional local CLI examples. No account, external assets or network required."""
import importlib.util
import json
from pathlib import Path
import secrets
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree

SKILLS = Path(__file__).resolve().parents[1] / "skills"
COLOUR = SKILLS / "brand-palette-studio"
PALETTE = COLOUR / "scripts/palette.py"
PDF = SKILLS / "pdf-visual-preflight/scripts/preflight.py"


class LocalTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def cli(self, script, code, *args):
        p = subprocess.run([sys.executable, "-B", script, *args], cwd=self.root,
                           capture_output=True, timeout=30)
        self.assertEqual(p.returncode, code, (p.stdout, p.stderr))
        self.assertEqual(p.stderr, b"")
        self.assertNotIn(b"withheld", p.stdout)
        return json.loads(p.stdout)


class VisualRevisionTests(LocalTest):
    def test_event_card_evidence_and_existing_destination(self):
        from PIL import Image, ImageChops
        maker = SKILLS.parent / "docs/examples/make_event_card_fixture.py"
        output = self.root / "cards"
        command = [sys.executable, "-B", maker, output]
        subprocess.run(command, check=True, capture_output=True, timeout=20)
        before = {p.name: p.read_bytes() for p in output.iterdir()}
        self.assertEqual(set(before), {"reference.png", "amber.png", "teal.png", "indigo.png"})
        with Image.open(output / "reference.png") as original, Image.open(
                output / "teal.png") as revised, Image.open(output / "amber.png") as clipped, Image.open(
                output / "indigo.png") as preview:
            self.assertEqual(original.size, (800, 480))
            self.assertEqual(preview.size, (125, 75))
            date = ImageChops.difference(original, revised).getbbox()
            credit = ImageChops.difference(revised, clipped).getbbox()
            self.assertIsNotNone(date)
            self.assertIsNotNone(credit)
            self.assertGreaterEqual(date[1], 195)
            self.assertLess(date[3], 400)
            self.assertGreaterEqual(credit[1], 425)
            self.assertEqual(credit[2], 800)
        rerun = subprocess.run(command, capture_output=True, timeout=20)
        self.assertNotEqual(rerun.returncode, 0)
        self.assertEqual(before, {p.name: p.read_bytes() for p in output.iterdir()})


class PaletteTests(LocalTest):
    def setUp(self):
        super().setUp()
        self.path = self.root / "withheld.json"
        self.row = dict(name="A & B", ink="#000000", paper="#FFFFFF",
                        accent="#ff0000", on_accent="#FFFFFF")
        self.path.write_text(json.dumps([self.row]))

    def test_reference_values_and_output(self):
        board = self.root / "sheet.svg"
        r = self.cli(PALETTE, 0, self.path, "--svg", board)
        a, b, c = r["routes_in_input_order"][0]
        self.assertEqual(a["ratio"], 21)
        self.assertAlmostEqual(b["ratio"], 1.05 / (0.2126 + 0.05), places=10)
        self.assertEqual(c["result"], "measure")
        svg = ElementTree.parse(board)
        self.assertIn("A & B", "".join(svg.getroot().itertext()))
        self.assertNotIn("href=", board.read_text())

    def test_before_rounding(self):
        r = self.cli(PALETTE, 1, self.path, "--target", "4")
        a, b, c = r["routes_in_input_order"][0]
        self.assertEqual([x["result"] for x in (a, b, c)], ["met", "below", "measure"])

    def test_fictional_set(self):
        r = self.cli(PALETTE, 0, COLOUR / "assets/routes.json", "--target", "4.5")
        self.assertEqual(len(r["routes_in_input_order"]), 3)
        self.assertAlmostEqual(r["routes_in_input_order"][0][2]["ratio"], 1.3451, places=4)

    def test_no_overwrite(self):
        path = self.root / "existing.svg"
        path.write_text("unchanged")
        self.cli(PALETTE, 2, self.path, "--svg", path)
        self.assertEqual(path.read_text(), "unchanged")

    def test_invalid_input(self):
        for rows in [[], [self.row, self.row], [dict(self.row, name="<script>")],
                     [dict(self.row, ink="#11223344")], [dict(self.row, paper=0)]]:
            self.path.write_text(json.dumps(rows))
            self.cli(PALETTE, 2, self.path)
        self.path.write_text('[{"name":"a","name":"b"}]')
        self.cli(PALETTE, 2, self.path)

    def test_invalid_target(self):
        for target in ("nan", "0", "22"):
            self.cli(PALETTE, 2, self.path, "--target", target)


@unittest.skipUnless(importlib.util.find_spec("pymupdf"), "Optional PyMuPDF unavailable")
class PDFTests(LocalTest):
    def setUp(self):
        super().setUp()
        import pymupdf as pdf
        self.pdf = pdf
        self.path = self.root / "withheld.pdf"

    def make(self, rotate=0, repeat=False, outside=False):
        with self.pdf.open() as doc:
            p = doc.new_page(width=360, height=270)
            p.insert_text((32, 66), "withheld")
            doc.set_metadata({"author": "withheld"})
            p = doc.new_page(width=360, height=270)
            image = self.pdf.Pixmap(self.pdf.csRGB, (0, 0, 180, 135), False)
            image.clear_with(100)
            rect = self.pdf.Rect(-20 if outside else 20, 20, 200, 155)
            p.insert_image(rect, pixmap=image, keep_proportion=False)
            p.set_rotation(rotate)
            if repeat:
                doc.fullcopy_page(0)
            doc.save(self.path)

    def test_clean_and_unchanged(self):
        self.make()
        before = self.path.read_bytes()
        r = self.cli(PDF, 0, self.path, "--pages", "2", "--min-ppi", "72")
        self.assertIsNone(r["pages"][0]["min_ppi"])
        self.assertEqual(r["pages"][1]["min_ppi"], 72)
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(list(self.root.iterdir()), [self.path])

    def test_count_duplicate_and_low_detail(self):
        self.make(repeat=True)
        r = self.cli(PDF, 1, self.path, "--pages", "4", "--min-ppi", "180")
        self.assertIn("count_mismatch", r["flags"])
        self.assertEqual(r["pages"][1]["below"], [1])
        self.assertEqual(r["pages"][2]["same_as"], 1)

    def test_rotated_page(self):
        self.make(rotate=90)
        r = self.cli(PDF, 1, self.path)
        self.assertIn("mixed_page_sizes", r["flags"])
        self.assertEqual(r["pages"][1]["edge"], [])
        self.assertEqual(r["pages"][1]["min_ppi"], 72)

    def test_crosses_edge(self):
        self.make(outside=True)
        r = self.cli(PDF, 1, self.path)
        self.assertEqual(r["pages"][1]["edge"], [1])
        self.assertAlmostEqual(r["pages"][1]["min_ppi"], 58.909, places=3)

    def test_uniform(self):
        with self.pdf.open() as doc:
            doc.new_page()
            doc.save(self.path)
        r = self.cli(PDF, 1, self.path)
        self.assertIn("uniform_preview", r["pages"][0]["flags"])

    def test_encrypted(self):
        with self.pdf.open() as doc:
            doc.new_page()
            doc.save(self.path, encryption=self.pdf.PDF_ENCRYPT_AES_256,
                     owner_pw=secrets.token_hex(8), user_pw=secrets.token_hex(8))
        self.assertIn("error", self.cli(PDF, 2, self.path))

    def test_unavailable_or_invalid(self):
        self.cli(PDF, 2, self.path)
        self.path.write_bytes(b"withheld")
        self.cli(PDF, 2, self.path)
        self.cli(PDF, 2, self.path, "--min-ppi", "nan")


if __name__ == "__main__":
    unittest.main()
