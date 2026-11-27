# -*- coding: utf-8 -*-
"""
Görselleri adaptif WebP varyantlarına dönüştürür (yalnızca derleme aracı; site Pillow gerektirmez).

    python -m pip install --user pillow
    python tools/optimize_images.py

Çıktı: assets/img/aki/opt/<ad>-<genişlik>.webp
build.py bu klasördeki varyantları otomatik bulur ve srcset/sizes üretir.
Yeni fotoğraf eklediğinizde bu betiği yeniden çalıştırın.
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "img" / "aki"
OUT = SRC / "opt"
STEPS = (480, 800, 1200, 1600, 1920)
SPECIAL = {"AKIYAPI-INSAAT": (240, 480)}          # logo: header'da ~120px genişlik, 2x yoğunluk
SKIP_PREFIX = ("cropped-",)                        # favicon olduğu gibi kalır


def widths_for(stem, w):
    if stem in SPECIAL:
        return [x for x in SPECIAL[stem] if x <= w]
    ws = [x for x in STEPS if x < w]
    return ws + [w]


def main():
    OUT.mkdir(exist_ok=True)
    total_in = total_out = 0
    for f in sorted(SRC.iterdir()):
        if not f.is_file() or f.suffix.lower() not in (".jpg", ".jpeg", ".png") or f.name.startswith(SKIP_PREFIX):
            continue
        im = Image.open(f)
        has_alpha = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
        im = im.convert("RGBA" if has_alpha else "RGB")
        total_in += f.stat().st_size
        for w in widths_for(f.stem, im.width):
            h = round(im.height * w / im.width)
            out = OUT / f"{f.stem}-{w}.webp"
            im.resize((w, h), Image.LANCZOS).save(out, "WEBP", quality=78, method=6)
            total_out += out.stat().st_size
            print(f"{out.name:34s} {w}x{h}  {out.stat().st_size // 1024} KB")
    print(f"kaynak: {total_in // 1024} KB, tüm varyantlar: {total_out // 1024} KB")


if __name__ == "__main__":
    main()
