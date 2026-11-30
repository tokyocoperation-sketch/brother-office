#!/usr/bin/env python3
"""브라더부동산 AI 오피스 — 정적 웹앱 빌드 스크립트.
index.template.html + office-data.json -> index.html (데이터 인라인) 및 downloads/brother-ai-office.html (단일 파일)
"""
import base64, io, json, pathlib, shutil
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
WS = ROOT.parents[1]
SRC_IMG = WS / "downloads" / "office-style-1-isometric.png"

data = json.loads((ROOT / "office-data.json").read_text(encoding="utf-8"))
tpl = (ROOT / "index.template.html").read_text(encoding="utf-8")

# --- assets: web-optimized map ---
assets = ROOT / "assets"
assets.mkdir(exist_ok=True)
im = Image.open(SRC_IMG).convert("RGB")
# 도면 영역만 남기고 상단 타이틀 카드·하단 탭바를 잘라낸다
im = im.crop((0, 312, 941, 1372))

map_web = im.resize((760, round(760 * im.height / im.width)), Image.LANCZOS)
map_web.save(assets / "office-map.jpg", "JPEG", quality=82, optimize=True, progressive=True)

map_small = im.resize((560, round(560 * im.height / im.width)), Image.LANCZOS)
buf = io.BytesIO()
map_small.save(buf, "JPEG", quality=76, optimize=True, progressive=True)
small_b64 = base64.b64encode(buf.getvalue()).decode()

# --- PWA icon ---
def make_icon(size):
    from PIL import ImageDraw
    ic = Image.new("RGB", (size, size), "#101112")
    d = ImageDraw.Draw(ic)
    d.rounded_rectangle([0, 0, size, size], radius=int(size * 0.22), fill="#101112")
    # lime rounded square with B
    pad = int(size * 0.16)
    d.rounded_rectangle([pad, pad, size - pad, size - pad], radius=int(size * 0.16), fill="#c4f568")
    try:
        from PIL import ImageFont
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", int(size * 0.5))
    except Exception:
        f = None
    txt = "B"
    if f:
        bb = d.textbbox((0, 0), txt, font=f)
        d.text(((size - (bb[2] - bb[0])) / 2 - bb[0], (size - (bb[3] - bb[1])) / 2 - bb[1]), txt, fill="#101112", font=f)
    return ic

for s in (192, 512):
    make_icon(s).save(assets / f"icon-{s}.png", "PNG", optimize=True)

# --- manifest ---
manifest = {
    "name": "브라더부동산 AI 오피스",
    "short_name": "브라더 AI 오피스",
    "start_url": "./index.html",
    "display": "standalone",
    "background_color": "#0d0e0f",
    "theme_color": "#101112",
    "lang": "ko",
    "icons": [
        {"src": "assets/icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "assets/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"},
    ],
}
(ROOT / "manifest.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

# --- index.html (JSON inline as fallback, live fetch over http) ---
data_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
safe_json = data_json.replace("</", "<\\/")
html = tpl.replace("__OFFICE_DATA__", safe_json)
(ROOT / "index.html").write_text(html, encoding="utf-8")

# --- single-file local copy (image inlined) ---
local = html.replace('src="assets/office-map.jpg"', 'src="data:image/jpeg;base64,' + small_b64 + '"')
local = local.replace('<link rel="manifest" href="manifest.webmanifest">\n', "")
local = local.replace('<link rel="icon" href="assets/icon-192.png">\n', "")
local = local.replace('<link rel="apple-touch-icon" href="assets/icon-192.png">\n', "")
(WS / "downloads" / "brother-ai-office.html").write_text(local, encoding="utf-8")

print("index.html", len(html.encode()), "bytes")
print("local copy", len(local.encode()), "bytes")
print("map", (assets / "office-map.jpg").stat().st_size, "bytes")
