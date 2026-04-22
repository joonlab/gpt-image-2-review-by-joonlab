"""
images/*.png → web/public/gallery/*.webp 변환.
원본 해상도 유지, quality 85, method 6 (최고 품질 압축).
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC = PROJECT_ROOT / "images"
DST = PROJECT_ROOT / "web" / "public" / "gallery"
LOGO_SRC = Path("/Users/joon/Downloads/준랩_로고_투명_배경.png")
LOGO_DST = PROJECT_ROOT / "web" / "public" / "logo.png"


def main() -> None:
    DST.mkdir(parents=True, exist_ok=True)
    total_src = 0
    total_dst = 0
    for png in sorted(SRC.glob("*.png")):
        out = DST / (png.stem + ".webp")
        with Image.open(png) as im:
            im.save(out, "WEBP", quality=85, method=6)
        s_src = png.stat().st_size
        s_dst = out.stat().st_size
        total_src += s_src
        total_dst += s_dst
        print(f"  {png.name} {s_src/1024:.0f}KB → {out.name} {s_dst/1024:.0f}KB ({s_dst/s_src*100:.0f}%)")
    print(f"\n합계: {total_src/1024/1024:.1f}MB → {total_dst/1024/1024:.1f}MB")

    # 로고 복사
    LOGO_DST.parent.mkdir(parents=True, exist_ok=True)
    LOGO_DST.write_bytes(LOGO_SRC.read_bytes())
    print(f"\n로고 복사: {LOGO_SRC.name} → {LOGO_DST}")


if __name__ == "__main__":
    main()
