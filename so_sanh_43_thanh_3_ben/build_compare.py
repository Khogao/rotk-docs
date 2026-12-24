#!/usr/bin/env python3
"""Build 3-way 43-castle comparison page: KOEI 1995 Gốc vs ROTK-Claude vs ROTK-Gemini."""
import glob
import html as html_lib
import os
import re
import shutil

OUT_DIR = "/Users/phile/Antigravity/ROTK-Tai-Lieu-Web-Gemini/04_Sach_Huong_Dan_Va_So_Sanh_HTML/so_sanh_43_thanh_3_ben"
IMG_DIR = os.path.join(OUT_DIR, "img")
CLAUDE_WEB = "/Users/phile/Antigravity/ROTK-Reference-Archive/06_Ban_Nhap_43_Thanh/web"
CLAUDE_CASTLES = "/Users/phile/Antigravity/ROTK-Tai-Nguyen-Claude/04_Tranh_43_Thanh/Mua_Xuan_Ha"
GEMINI_CASTLES = "/Users/phile/Antigravity/ROTK-Gemini/docs/game_guide/assets"


def main():
    os.makedirs(IMG_DIR, exist_ok=True)
    src_html = open(os.path.join(CLAUDE_WEB, "index.html"), encoding="utf-8").read()

    nav_items = re.findall(r'<a href="#t(\d+)" data-k="([^"]+)">([^<]+)</a>', src_html)
    kind_by_id = {int(i): k for i, k, _ in nav_items}
    label_by_id = {int(i): lbl for i, _, lbl in nav_items}

    secs = re.findall(r'<section id="t(\d+)"[^>]*>(.*?)</section>', src_html, re.S)
    assert len(secs) == 43, f"Expected 43 sections, got {len(secs)}"

    cities = []
    for sid_str, body in secs:
        cid = int(sid_str)
        nn = f"{cid:02d}"
        h2_m = re.search(r"<h2>(.*?)</h2>", body, re.S)
        p_m = re.search(r"<p>(.*?)</p>", body, re.S)
        imgs = re.findall(r'src="(anh/[^"]+)"', body)
        assert imgs, f"Missing KOEI image for city {cid}"

        koei_src = os.path.join(CLAUDE_WEB, imgs[0])
        claude_matches = sorted(glob.glob(os.path.join(CLAUDE_CASTLES, f"{nn}_*.jpg")))
        assert claude_matches, f"Missing Claude castle image for {nn}"
        claude_src = claude_matches[0]
        gemini_src = os.path.join(GEMINI_CASTLES, f"city_{nn}.jpg")
        assert os.path.isfile(gemini_src), f"Missing Gemini castle image for {nn}: {gemini_src}"

        for prefix, src in [("koei", koei_src), ("claude", claude_src), ("gemini", gemini_src)]:
            dst = os.path.join(IMG_DIR, f"{prefix}_{nn}.jpg")
            shutil.copy2(src, dst)
            assert os.path.getsize(dst) > 0, f"Empty file copied: {dst}"

        # Plain title for alt text
        plain_h2 = re.sub(r"<[^>]+>", "", h2_m.group(1) if h2_m else str(cid)).strip()
        cities.append({
            "id": cid,
            "nn": nn,
            "kind": kind_by_id.get(cid, "thang"),
            "nav": label_by_id.get(cid, f"{cid}"),
            "h2": h2_m.group(1) if h2_m else str(cid),
            "desc": p_m.group(1) if p_m else "",
            "plain": plain_h2,
        })

    cities.sort(key=lambda c: c["id"])
    total_imgs = len([f for f in os.listdir(IMG_DIR) if f.endswith(".jpg")])
    assert total_imgs == 129, f"Expected 129 images, got {total_imgs}"

    nav_html = "\n".join(
        f'<a href="#t{c["id"]}" data-k="{c["kind"]}">{html_lib.escape(c["nav"])}</a>'
        for c in cities
    )

    sections_html = []
    for c in cities:
        nn = c["nn"]
        alt_base = html_lib.escape(c["plain"])
        sections_html.append(f"""<section id="t{c['id']}" data-k="{c['kind']}">
  <h2>{c['h2']}</h2>
  <p>{c['desc']}</p>
  <div class="trio">
    <figure>
      <span class="badge b-koei">KOEI 1995 Gốc</span>
      <img loading="lazy" src="img/koei_{nn}.jpg" alt="{alt_base} — KOEI 1995 Gốc" data-zoom="1">
      <figcaption>Ảnh quét sách hướng dẫn KOEI 1995 (SAN004)</figcaption>
    </figure>
    <figure>
      <span class="badge b-claude">ROTK-Claude</span>
      <img loading="lazy" src="img/claude_{nn}.jpg" alt="{alt_base} — ROTK-Claude" data-zoom="1">
      <figcaption>Bản dựng ROTK-Claude (mùa Xuân/Hạ)</figcaption>
    </figure>
    <figure>
      <span class="badge b-gemini">ROTK-Gemini</span>
      <img loading="lazy" src="img/gemini_{nn}.jpg" alt="{alt_base} — ROTK-Gemini" data-zoom="1">
      <figcaption>Bản dựng ROTK-Gemini (xuất mới 24/12/2026)</figcaption>
    </figure>
  </div>
</section>""")

    page = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>So sánh 43 thành: KOEI 1995 vs ROTK-Claude vs ROTK-Gemini</title>
<style>
:root {{
  color-scheme: light;
  --ink: #24201b;
  --dim: #6d6459;
  --paper: #f5f1ea;
  --card: #fdfbf7;
  --line: #d9d0c3;
  --red: #9c2f22;
  --navy: #0e2240;
  --gold-ink: #855d12;
}}
* {{ box-sizing: border-box; }}
html {{ scroll-behavior: smooth; scroll-padding-top: 84px; }}
body {{
  margin: 0;
  background: var(--paper);
  color: var(--ink);
  font: 16px/1.55 -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  font-variant-numeric: tabular-nums;
}}
main, header {{ max-width: 1520px; margin: auto; padding: 0 24px; }}
h1 {{ font: 600 32px/1.2 Georgia, serif; margin: 32px 0 8px; text-wrap: balance; }}
header p {{ max-width: 78ch; margin: 6px 0; color: var(--dim); }}
header .note {{ color: var(--ink); background: var(--card); border: 1px solid var(--line); border-left: 4px solid var(--navy); padding: 10px 14px; border-radius: 6px; margin: 14px 0 18px; max-width: 90ch; }}
.bar {{
  position: sticky; top: 0; z-index: 20;
  background: rgba(245, 241, 234, 0.96);
  border-bottom: 1px solid var(--line);
  backdrop-filter: blur(8px);
}}
.bar div {{
  max-width: 1520px; margin: auto;
  padding: 10px 24px;
  display: flex; gap: 8px; overflow-x: auto;
  -webkit-overflow-scrolling: touch;
}}
button {{
  font: inherit; font-size: 15px; min-height: 44px;
  padding: 0 16px;
  border: 1px solid var(--line); background: #fff; color: var(--ink);
  border-radius: 8px; white-space: nowrap; cursor: pointer;
}}
button[aria-pressed="true"] {{ background: var(--navy); color: #fff; border-color: var(--navy); }}
button:focus-visible, a:focus-visible, img[data-zoom]:focus-visible {{ outline: 3px solid var(--red); outline-offset: 2px; }}
nav {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
  gap: 0 14px;
  margin: 18px 0 8px;
}}
nav a {{
  color: var(--ink); text-decoration: none;
  padding: 9px 0; border-bottom: 1px solid var(--line);
  font-size: 15px;
}}
nav a:hover {{ color: var(--red); }}
section {{ padding: 30px 0 26px; border-bottom: 1px solid var(--line); }}
h2 {{ font: 600 24px/1.25 Georgia, serif; margin: 0; }}
h2 b {{ color: var(--red); font-weight: 700; margin-right: 6px; }}
h2 span {{ font: 15px -apple-system, sans-serif; color: var(--dim); margin-left: 8px; }}
section > p {{ margin: 4px 0 14px; color: var(--dim); }}
.trio {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
}}
figure {{
  margin: 0;
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 8px;
  display: flex; flex-direction: column; gap: 6px;
}}
.badge {{
  align-self: flex-start;
  font-size: 12px; font-weight: 700; letter-spacing: 0.02em;
  padding: 2px 8px; border-radius: 4px;
}}
.b-koei {{ background: #e9e0d0; color: #5b3b14; }}
.b-claude {{ background: #e2e8f2; color: #0e2240; }}
.b-gemini {{ background: #f3ebd6; color: #855d12; }}
img {{
  display: block; width: 100%;
  aspect-ratio: 16/9; object-fit: contain;
  background: #ddd4c6; border-radius: 4px;
  cursor: zoom-in;
}}
figcaption {{ font-size: 13px; color: var(--dim); }}
[hidden] {{ display: none !important; }}
.lightbox {{
  position: fixed; inset: 0; z-index: 100;
  background: rgba(14, 20, 30, 0.92);
  display: none; align-items: center; justify-content: center;
  flex-direction: column; gap: 12px;
  padding: 18px env(safe-area-inset-right) calc(18px + env(safe-area-inset-bottom)) env(safe-area-inset-left);
}}
.lightbox.open {{ display: flex; }}
.lightbox img {{
  max-width: 96vw; max-height: 82dvh;
  width: auto; height: auto;
  aspect-ratio: auto; background: transparent;
  cursor: zoom-out;
}}
.lightbox p {{ color: #f5f1ea; margin: 0; font-size: 15px; text-align: center; }}
.lightbox button {{ background: rgba(255,255,255,0.14); color: #fff; border-color: rgba(255,255,255,0.35); }}
@media (max-width: 820px) {{
  .trio {{ grid-template-columns: 1fr; }}
  main, header {{ padding: 0 14px; }}
  .bar div {{ padding: 8px 14px; }}
  h1 {{ font-size: 25px; }}
}}
</style>
</head>
<body>
<header>
  <h1>43 thành: KOEI 1995 vs ROTK-Claude vs ROTK-Gemini</h1>
  <p>Mỗi thành đặt cạnh nhau theo đúng 3 cột: <strong>KOEI 1995 Gốc</strong> · <strong>ROTK-Claude</strong> · <strong>ROTK-Gemini</strong>. Chạm vào bất kỳ ảnh nào để phóng to toàn màn hình.</p>
  <div class="note">
    <strong>Ghi chú:</strong> Trang lưu ngoài kho git <code>ROTK-Gemini</code> để tách bạch bản quyền ảnh quét KOEI 1995. Ảnh <strong>ROTK-Gemini</strong> là bản mới xuất ngày 24/12/2026 (0 kho lương, 0 phủ đường).
  </div>
</header>
<div class="bar">
  <div>
    <button data-f="" aria-pressed="true">Tất cả 43</button>
    <button data-f="dinh" aria-pressed="false">Có đình 13</button>
    <button data-f="nho" aria-pressed="false">Khối cổng không đình 12</button>
    <button data-f="thang" aria-pressed="false">Tường thẳng 18</button>
  </div>
</div>
<main>
  <nav aria-label="Danh sách thành">
    {nav_html}
  </nav>
  {"".join(sections_html)}
</main>
<div class="lightbox" id="lb" role="dialog" aria-modal="true" aria-label="Xem ảnh phóng to">
  <img id="lb-img" alt="">
  <p id="lb-cap"></p>
  <button type="button" id="lb-close">Đóng (Esc)</button>
</div>
<script>
const btns = [...document.querySelectorAll('.bar button')];
const items = [...document.querySelectorAll('section, nav a')];
for (const b of btns) {{
  b.addEventListener('click', () => {{
    const f = b.dataset.f;
    for (const x of btns) x.setAttribute('aria-pressed', x === b ? 'true' : 'false');
    for (const el of items) el.hidden = !!f && el.dataset.k !== f;
  }});
}}
const lb = document.getElementById('lb');
const lbImg = document.getElementById('lb-img');
const lbCap = document.getElementById('lb-cap');
const closeLb = () => {{ lb.classList.remove('open'); lbImg.removeAttribute('src'); }};
document.querySelectorAll('img[data-zoom]').forEach(img => {{
  img.tabIndex = 0;
  const open = () => {{ lbImg.src = img.src; lbCap.textContent = img.alt; lb.classList.add('open'); }};
  img.addEventListener('click', open);
  img.addEventListener('keydown', e => {{ if (e.key === 'Enter' || e.key === ' ') {{ e.preventDefault(); open(); }} }});
}});
lb.addEventListener('click', e => {{ if (e.target !== lbImg) closeLb(); }});
lbImg.addEventListener('click', closeLb);
document.getElementById('lb-close').addEventListener('click', closeLb);
document.addEventListener('keydown', e => {{ if (e.key === 'Escape') closeLb(); }});
</script>
</body>
</html>
"""
    out_html = os.path.join(OUT_DIR, "index.html")
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"OK: {len(cities)} cities, {total_imgs} images -> {out_html}")


if __name__ == "__main__":
    main()
