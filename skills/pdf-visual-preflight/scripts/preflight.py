"""Read-only local PDF measurements. No document text, filenames or previews in output."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import sys


def box(rect):
    return [round(x, 3) for x in rect]


def inspect_page(page, seen, threshold, pdf):
    size = page.rect
    longest = max(size.width, size.height)
    if not 0 < min(size.width, size.height) <= longest <= 30000:
        raise ValueError
    scale = min(2, 1024 / longest)
    pix = page.get_pixmap(matrix=pdf.Matrix(scale, scale), colorspace=pdf.csRGB,
                          alpha=False, annots=True)
    key = pix.width, pix.height, hashlib.sha256(pix.samples).digest()
    number = page.number + 1
    flags = []
    first = seen.setdefault(key, number)
    if first != number:
        flags.append("same_preview")
    if pix.is_unicolor:
        flags.append("uniform_preview")
    low = []
    minimum = None
    unknown = 0
    edge = []
    # get_image_info returns unrotated coordinates, even on rotated pages.
    view = size * page.derotation_matrix
    images = page.get_image_info()
    for i, image in enumerate(images, 1):
        a, b, c, d, _, _ = image["transform"]
        width, height = math.hypot(a, b), math.hypot(c, d)
        if not (width and height and image["width"] and image["height"] and a*d != b*c):
            unknown += 1
            continue
        ppi = min(72 * image["width"] / width, 72 * image["height"] / height)
        if not math.isfinite(ppi) or ppi <= 0:
            unknown += 1
            continue
        minimum = ppi if minimum is None else min(minimum, ppi)
        if threshold is not None and ppi + 1e-6 < threshold:
            low.append(i)
        x0, y0, x1, y1 = image["bbox"]
        if x0 < view.x0-.1 or y0 < view.y0-.1 or x1 > view.x1+.1 or y1 > view.y1+.1:
            edge.append(i)
    if low:
        flags.append("below_target")
    if unknown:
        flags.append("unmeasured_placement")
    if edge:
        flags.append("placement_crosses_view")
    return dict(page=number, view_pt=box(size), rotation=page.rotation,
                crop_pt=box(page.cropbox), trim_pt=box(page.trimbox), bleed_pt=box(page.bleedbox),
                same_as=first if first != number else None, images=len(images),
                min_ppi=round(minimum, 3) if minimum is not None else None,
                below=low, edge=edge, unknown=unknown, flags=flags)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--pages", type=int)
    parser.add_argument("--min-ppi", type=float)
    args = parser.parse_args()
    try:
        if args.pages is not None and args.pages < 1:
            raise ValueError
        if args.min_ppi is not None and not 0 < args.min_ppi < math.inf:
            raise ValueError
        path = args.source
        if (path.suffix.lower() != ".pdf" or path.is_symlink() or not path.is_file()
                or path.stat().st_size > 128 * 1024 * 1024):
            raise ValueError
        import pymupdf as pdf
        pdf.TOOLS.mupdf_display_errors(False)
        pdf.TOOLS.mupdf_display_warnings(False)
        with pdf.open(path) as doc:
            if not doc.is_pdf or doc.needs_pass or not 1 <= doc.page_count <= 200:
                raise ValueError
            if doc.xref_get_key(-1, "Encrypt")[0] != "null":
                raise ValueError
            seen = {}
            rows = [inspect_page(p, seen, args.min_ppi, pdf) for p in doc]
            flags = []
            if doc.is_repaired or pdf.TOOLS.mupdf_warnings():
                flags.append("parser_warning")
            if args.pages is not None and doc.page_count != args.pages:
                flags.append("count_mismatch")
            if len({tuple(row["view_pt"]) for row in rows}) > 1:
                flags.append("mixed_page_sizes")
            result = dict(count=doc.page_count, expected=args.pages, target_ppi=args.min_ppi,
                          flags=flags, pages=rows)
            output = json.dumps(result, allow_nan=False)
    except ImportError:
        print('{"error":"PyMuPDF unavailable"}')
        return 2
    except Exception:
        print('{"error":"PDF checks incomplete. Check input, limits and local parser."}')
        return 2
    print(output)
    if any(row["unknown"] for row in rows) or "parser_warning" in flags:
        return 2
    return int(bool(flags or any(row["flags"] for row in rows)))


if __name__ == "__main__":
    sys.exit(main())
