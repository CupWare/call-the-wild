"""One overview image of every concept in the gallery: assets/concepts/CONTACT_SHEET.png.

Run: python tools/contact_sheet.py
"""
import re

from PIL import Image, ImageDraw, ImageFont

from gen_concepts import ROOT, parse

COLS, W, H, LABEL = 5, 420, 280, 34


def main():
    entries = parse()
    rows = -(-len(entries) // COLS)
    sheet = Image.new("RGB", (COLS * W, rows * (H + LABEL)), "#F4F1E8")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.truetype("arial.ttf", 20)
    for i, e in enumerate(entries):
        x, y = (i % COLS) * W, (i // COLS) * (H + LABEL)
        if e["path"].exists():
            img = Image.open(e["path"]).convert("RGB")
            img.thumbnail((W - 10, H - 10))
            sheet.paste(img, (x + (W - img.width) // 2, y + (H - img.height) // 2))
        else:
            draw.rectangle([x + 5, y + 5, x + W - 5, y + H - 5], outline="#999")
            draw.text((x + 20, y + H // 2), "not generated yet", fill="#999", font=font)
        name = re.sub(r"^ART-\d+_", "", e["path"].stem).replace("_", " ")
        draw.text((x + 8, y + H + 4), f"{e['id']}  {name}", fill="#2B2620", font=font)
    out = ROOT / "assets/concepts/CONTACT_SHEET.png"
    sheet.save(out)
    print(f"saved {out.relative_to(ROOT)} ({sum(e['path'].exists() for e in entries)}/29 images)")


if __name__ == "__main__":
    main()
