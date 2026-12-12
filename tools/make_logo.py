"""커스포지 로고 (400x400): 르엘 토끼 + 오른쪽 아래 던전 문 배지"""
import sys
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
N, S = 400, 4
base = Image.open(src).convert("RGBA").resize((N, N), Image.LANCZOS)
img = Image.new("RGBA", (N * S, N * S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
INK = (52, 22, 30, 255)
cx, cy, r1, r2 = 310 * S, 310 * S, 78 * S, 68 * S
d.ellipse([cx - r1, cy - r1, cx + r1, cy + r1], fill=INK)
d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=(253, 246, 248, 255))
k = S * 6.2   # 64px 아이콘 비율을 키움
GLYPH = sys.argv[3] if len(sys.argv) > 3 else "gate"
gap = (253, 246, 248, 255)
if GLYPH == "dice":
    r = 6.6 * k
    d.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=2.2 * k, fill=INK)
    for dx, dy in ((-3.1, -3.1), (3.1, -3.1), (0, 0), (-3.1, 3.1), (3.1, 3.1)):
        d.ellipse([cx + (dx - 1.25) * k, cy + (dy - 1.25) * k, cx + (dx + 1.25) * k, cy + (dy + 1.25) * k], fill=gap)
else:
    l, r, top, bot = cx - 6.4 * k, cx + 6.4 * k, cy - 7.2 * k, cy + 7.0 * k
    w = r - l
    d.rectangle([l, top + w / 2, r, bot], fill=INK)
    d.ellipse([l, top, r, top + w], fill=INK)
    for x in (cx - 3.1 * k, cx, cx + 3.1 * k):
        d.rectangle([x - 0.55 * k, top + 3.0 * k, x + 0.55 * k, bot - 1.4 * k], fill=gap)
    d.rectangle([l + 1.4 * k, cy + 0.6 * k, r - 1.4 * k, cy + 1.7 * k], fill=gap)
img = img.resize((N, N), Image.LANCZOS)
base.alpha_composite(img)
base.convert("RGB").save(out)
print("저장:", out)
