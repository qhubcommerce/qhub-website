# -*- coding: utf-8 -*-
"""Dựng bộ ảnh chương trình "Ưu đãi sốc cuối năm" (FLASH trong data.py) bằng HTML + Playwright.
Chạy từ thư mục _qhubherbal:  python3 tools/flash_sale.py
Ra:
  site/assets/img/flash/<slug>.webp          1080×1080 – ảnh từng vị (trang sản phẩm qhubherbal.com)
  site/assets/img/flash/og.jpg               1200×630  – ảnh chia sẻ Facebook/Zalo
  site/assets/img/flash/post-nam-vuong.jpg   1080×1350 – ảnh đăng Facebook/Zalo, Nam Vương làm chính
  site/assets/img/flash/banner-*.webp        ảnh banner trang chủ (desktop 1600×560, mobile 1080×1080)
  ../flash-<id>.jpg, ../flash-og.jpg         bản JPG cho trang QHUB HERBAL trên qhub.com.vn
"""
import os, sys, base64, io
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import data
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, 'site/assets/img')
OUT = os.path.join(IMG, 'flash'); os.makedirs(OUT, exist_ok=True)
SITE_QHUB = os.path.dirname(ROOT)
F = data.FLASH
GF = '/usr/share/fonts/truetype/google-fonts'
BVP = os.path.join(ROOT, 'tools/ttf')
vnd = lambda n: f"{n:,}".replace(',', '.')
PCT = round((1 - F['price'] / F['ref']) * 100)
QID = {'ca-gai-diep-ha-chau': 'dhc', 'nam-vuong': 'nv', 'xau-ho-tim-tam-sen': 'xht', 'ngay-dau-ve': 'ndv',
       'la-oi-mix-la-sen': 'loi', 'duong-tam-an': 'dta', 'duong-nhan': 'dn'}


def uri(path, fmt='png', w=None):
    im = Image.open(path)
    if w and im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()


def furi(path):
    return 'data:font/ttf;base64,' + base64.b64encode(open(path, 'rb').read()).decode()
FONTS = (f"@font-face{{font-family:M;src:url({furi(GF + '/ofl/montserrat/Montserrat[wght].ttf')});font-weight:100 900}}"
         f"@font-face{{font-family:L;src:url({furi(GF + '/Lora-Variable.ttf')});font-weight:400 700}}"
         f"@font-face{{font-family:L;font-style:italic;src:url({furi(GF + '/Lora-Italic-Variable.ttf')});font-weight:400 700}}"
         f"@font-face{{font-family:B;src:url({furi(BVP + '/bvp-400.ttf')});font-weight:400}}"
         f"@font-face{{font-family:B;src:url({furi(BVP + '/bvp-600.ttf')});font-weight:600}}"
         f"@font-face{{font-family:B;src:url({furi(BVP + '/bvp-700.ttf')});font-weight:700}}")
CSS = FONTS + f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:var(--w);height:var(--h);overflow:hidden}}
body{{font-family:B;color:#fff;position:relative;
 background:radial-gradient(120% 90% at 70% 35%,#b3182b 0%,#7d0b1b 45%,#3f0410 100%)}}
.gold{{background:linear-gradient(180deg,#fff3c4 0%,#f6d27a 35%,#d99a2b 70%,#f7dc8c 100%);-webkit-background-clip:text;background-clip:text;color:transparent}}
.rays{{position:absolute;inset:-30%;background:repeating-conic-gradient(from 0deg at 68% 45%,rgba(255,215,130,.07) 0 6deg,transparent 6deg 14deg);}}
.spark{{position:absolute;border-radius:50%;background:radial-gradient(circle,#fff6d6 0,rgba(255,220,140,.7) 30%,transparent 70%)}}
.frame{{position:absolute;inset:22px;border:2px solid rgba(246,210,122,.55);border-radius:26px}}
.logo{{display:flex;align-items:center;gap:12px;font-family:B;font-weight:700;letter-spacing:.18em;font-size:22px}}
.logo img{{width:44px;height:44px}}
.kicker{{font-family:M;font-weight:800;letter-spacing:.22em;text-transform:uppercase;color:#ffe3a0}}
.title{{font-family:M;font-weight:900;line-height:.92;text-transform:uppercase;letter-spacing:-.01em}}
.price{{font-family:M;font-weight:900;letter-spacing:-.03em;line-height:.9}}
.unit{{font-family:B;font-weight:600;color:#ffe9b8}}
.old{{font-family:B;font-weight:600;color:rgba(255,255,255,.72);text-decoration:line-through;text-decoration-thickness:3px;text-decoration-color:#ffd36a}}
.off{{display:inline-flex;align-items:center;justify-content:center;font-family:M;font-weight:900;color:#5a0612;
 background:linear-gradient(180deg,#fff1b8,#f2c056);border-radius:999px;box-shadow:0 6px 18px rgba(0,0,0,.25)}}
.chips{{display:flex;flex-wrap:wrap;gap:14px}}
.chip{{display:flex;align-items:center;gap:12px;background:rgba(255,255,255,.1);border:1.5px solid rgba(246,210,122,.6);
 border-radius:18px;padding:14px 20px;backdrop-filter:blur(2px)}}
.chip b{{font-family:M;font-weight:800;color:#ffe08a;white-space:nowrap}}
.chip span{{font-weight:600;color:#fff;white-space:nowrap}}
.chip i{{font-style:normal;display:inline-flex;width:40px;height:40px;border-radius:50%;background:#ffd36a;color:#6d0716;align-items:center;justify-content:center;font-family:M;font-weight:900}}
.box{{position:absolute;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))}}
.glow{{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(255,214,120,.55),rgba(255,180,80,.15) 45%,transparent 70%)}}
.foot{{font-weight:600;color:#ffe9b8}}
.date{{font-family:M;font-weight:800;color:#ffd36a;letter-spacing:.04em}}
"""

def sparks(n, w, h, seed=7):
    import random
    r = random.Random(seed); s = ''
    for _ in range(n):
        d = r.choice([6, 8, 10, 14, 18, 26]); s += f'<i class="spark" style="left:{r.randint(0,w)}px;top:{r.randint(0,h)}px;width:{d}px;height:{d}px;opacity:{r.uniform(.35,.9):.2f}"></i>'
    return s

LOGO = uri(os.path.join(IMG, 'symbol-white.png'), w=120)
CHIPS = lambda fs: f"""<div class="chips" style="font-size:{fs}px">
 <div class="chip"><i style="font-size:{fs}px">2</i><div><b>MUA 2 HỘP</b><br><span>Miễn phí giao hàng</span></div></div>
 <div class="chip"><i style="font-size:{fs}px">+1</i><div><b>MUA 3 TẶNG 1</b><br><span>Hộp tặng tự chọn vị</span></div></div>
</div>"""


def square(p):
    box = uri(os.path.join(IMG, 'products', p['slug'] + '.webp'), w=700)
    return f"""<html style="--w:1080px;--h:1080px"><head><style>{CSS}</style></head><body>
<div class="rays"></div>{sparks(26,1080,1080, hash(p['slug'])%97)}<div class="frame"></div>
<div class="glow" style="left:520px;top:280px;width:660px;height:660px"></div>
<img class="box" src="{box}" style="right:62px;top:352px;width:338px;transform:rotate(4deg)">
<div style="position:absolute;left:64px;top:62px;right:64px">
 <div class="logo"><img src="{LOGO}">QHUB HERBAL</div>
 <p class="kicker" style="font-size:22px;margin-top:40px">{F['dates']}</p>
 <h1 class="title gold" style="font-size:80px;margin-top:12px">Ưu đãi<br>sốc cuối năm</h1>
 <p style="font-family:L;font-style:italic;font-size:34px;margin-top:18px;color:#ffe9b8">{p['name']}</p>
</div>
<div style="position:absolute;left:64px;top:560px">
 <div class="unit" style="font-size:26px">Chỉ còn</div>
 <div class="price gold" style="font-size:150px">{vnd(F['price'])}<span style="font-size:64px">đ</span></div>
 <div style="display:flex;align-items:center;gap:16px;margin-top:8px">
  <span class="unit" style="font-size:28px">/hộp 30 túi lọc</span><span class="old" style="font-size:30px">{vnd(F['ref'])}đ</span>
  <span class="off" style="font-size:30px;padding:6px 16px">-{PCT}%</span></div>
</div>
<div style="position:absolute;left:64px;bottom:118px">{CHIPS(24)}</div>
<p class="foot" style="position:absolute;left:64px;right:64px;bottom:58px;font-size:22px">Áp dụng khi đặt hàng tại website · Hộp tặng được chọn khác vị</p>
</body></html>"""


def og():
    lineup = uri(os.path.join(IMG, 'lineup.webp'), w=1400)
    return f"""<html style="--w:1200px;--h:630px"><head><style>{CSS}</style></head><body>
<div class="rays"></div>{sparks(22,1200,630,3)}<div class="frame" style="inset:16px;border-radius:20px"></div>
<div class="glow" style="left:560px;top:250px;width:700px;height:520px"></div>
<img class="box" src="{lineup}" style="left:560px;top:330px;width:600px">
<div style="position:absolute;left:54px;top:46px;width:620px">
 <div class="logo" style="font-size:18px"><img src="{LOGO}" style="width:36px;height:36px">QHUB HERBAL</div>
 <h1 class="title gold" style="font-size:62px;margin-top:22px">Ưu đãi sốc<br>cuối năm</h1>
 <p class="kicker" style="font-size:18px;margin-top:14px">Tất cả 7 vị trà · {F['dates']}</p>
 <div style="margin-top:26px" class="unit"><span style="font-size:22px">Chỉ còn</span></div>
 <div class="price gold" style="font-size:112px">{vnd(F['price'])}<span style="font-size:48px">đ</span><span class="unit" style="font-size:26px;letter-spacing:0;margin-left:8px">/hộp</span></div>
 <div style="display:flex;gap:14px;align-items:center;margin-top:10px"><span class="old" style="font-size:24px">{vnd(F['ref'])}đ</span><span class="off" style="font-size:24px;padding:4px 14px">-{PCT}%</span></div>
</div>
<div style="position:absolute;right:54px;top:56px;text-align:right">
 <div class="chip" style="display:inline-block;font-size:20px;text-align:left"><b>MUA 2 HỘP</b> <span>· Freeship</span></div><br>
 <div class="chip" style="display:inline-block;font-size:20px;text-align:left;margin-top:12px"><b>MUA 3 TẶNG 1</b> <span>· Tự chọn vị</span></div>
</div>
</body></html>"""


def post_nv():
    nv = uri(os.path.join(IMG, 'products/nam-vuong.webp'), w=700)
    lineup = uri(os.path.join(IMG, 'lineup.webp'), w=1200)
    return f"""<html style="--w:1080px;--h:1350px"><head><style>{CSS}</style></head><body>
<div class="rays"></div>{sparks(34,1080,1350,11)}<div class="frame"></div>
<div class="glow" style="left:300px;top:330px;width:820px;height:820px"></div>
<img class="box" src="{nv}" style="right:70px;top:420px;width:320px;transform:rotate(4deg)">
<div style="position:absolute;left:64px;top:62px;right:64px">
 <div class="logo"><img src="{LOGO}">QHUB HERBAL</div>
 <p class="kicker" style="font-size:24px;margin-top:40px">{F['dates']}</p>
 <h1 class="title gold" style="font-size:100px;margin-top:10px">Ưu đãi<br>sốc cuối năm</h1>
 <p style="font-family:L;font-style:italic;font-size:40px;margin-top:20px;color:#ffe9b8">Trà Nam Vương &amp; cả 7 vị trà</p>
</div>
<div style="position:absolute;left:64px;top:620px">
 <div class="unit" style="font-size:30px">Chỉ còn</div>
 <div class="price gold" style="font-size:150px">{vnd(F['price'])}<span style="font-size:72px">đ</span></div>
 <div style="display:flex;align-items:center;gap:16px;margin-top:10px">
  <span class="unit" style="font-size:30px">/hộp</span><span class="old" style="font-size:32px">{vnd(F['ref'])}đ</span>
  <span class="off" style="font-size:32px;padding:6px 18px">-{PCT}%</span></div>
</div>
<div style="position:absolute;left:64px;top:900px">{CHIPS(24)}</div>
<img src="{lineup}" style="position:absolute;left:90px;right:90px;bottom:118px;width:900px;filter:drop-shadow(0 16px 24px rgba(0,0,0,.4))">
<p class="foot" style="position:absolute;left:64px;right:64px;bottom:52px;font-size:25px;text-align:center">Đặt tại qhubherbal.com · Hotline/Zalo {data.SITE['hotline']}</p>
</body></html>"""


def banner(w, h, mobile=False):
    lineup = uri(os.path.join(IMG, 'lineup.webp'), w=1600)
    nv = uri(os.path.join(IMG, 'products/nam-vuong.webp'), w=700)
    if mobile:
        return f"""<html style="--w:{w}px;--h:{h}px"><head><style>{CSS}</style></head><body>
<div class="rays"></div>{sparks(26,w,h,5)}
<div class="glow" style="left:480px;top:300px;width:700px;height:700px"></div>
<img class="box" src="{nv}" style="right:64px;top:380px;width:320px;transform:rotate(4deg)">
<div style="position:absolute;left:60px;top:60px;right:60px">
 <p class="kicker" style="font-size:26px">{F['dates']}</p>
 <h1 class="title gold" style="font-size:92px;margin-top:10px">Ưu đãi<br>sốc cuối năm</h1>
</div>
<div style="position:absolute;left:60px;top:460px">
 <div class="unit" style="font-size:30px">Tất cả 7 vị · chỉ còn</div>
 <div class="price gold" style="font-size:156px">{vnd(F['price'])}<span style="font-size:66px">đ</span></div>
 <div style="display:flex;align-items:center;gap:14px;margin-top:8px"><span class="unit" style="font-size:30px">/hộp</span><span class="old" style="font-size:32px">{vnd(F['ref'])}đ</span><span class="off" style="font-size:30px;padding:5px 16px">-{PCT}%</span></div>
</div>
<div style="position:absolute;left:60px;bottom:70px">{CHIPS(28)}</div>
</body></html>"""
    return f"""<html style="--w:{w}px;--h:{h}px"><head><style>{CSS}</style></head><body>
<div class="rays"></div>{sparks(30,w,h,9)}
<div class="glow" style="left:820px;top:120px;width:760px;height:620px"></div>
<img class="box" src="{lineup}" style="left:800px;top:262px;width:770px">
<div style="position:absolute;left:80px;top:58px;width:720px">
 <p class="kicker" style="font-size:20px">{F['dates']} · Tất cả 7 vị trà</p>
 <h1 class="title gold" style="font-size:72px;margin-top:10px">Ưu đãi sốc<br>cuối năm</h1>
 <div style="display:flex;align-items:flex-end;gap:22px;margin-top:22px">
  <div class="price gold" style="font-size:136px">{vnd(F['price'])}<span style="font-size:56px">đ</span></div>
  <div style="padding-bottom:14px"><span class="off" style="font-size:26px;padding:4px 14px">-{PCT}%</span><div class="unit" style="font-size:26px;margin-top:6px">/hộp</div><div class="old" style="font-size:26px">{vnd(F['ref'])}đ</div></div>
 </div>
 <div style="margin-top:28px">{CHIPS(22)}</div>
</div>
<div class="chip" style="position:absolute;right:70px;top:58px;font-size:22px"><b>NAM VƯƠNG</b><span>&amp; cả 7 vị đều 59K</span></div>
</body></html>"""


def shoot(page, html, w, h, path, q=88):
    page.set_viewport_size({'width': w, 'height': h})
    page.set_content(html, wait_until='load'); page.wait_for_timeout(250)
    png = page.screenshot(type='png')
    im = Image.open(io.BytesIO(png)).convert('RGB')
    if path.endswith('.webp'): im.save(path, 'WEBP', quality=q, method=6)
    else: im.save(path, 'JPEG', quality=q, optimize=True, progressive=True)
    print('->', os.path.relpath(path, SITE_QHUB), im.size)


if __name__ == '__main__':
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(device_scale_factor=1)
        for p in data.PRODUCTS:
            h = square(p)
            shoot(pg, h, 1080, 1080, os.path.join(OUT, p['slug'] + '.webp'))
            shoot(pg, h, 1080, 1080, os.path.join(SITE_QHUB, f"flash-{QID[p['slug']]}.jpg"), q=84)
        shoot(pg, og(), 1200, 630, os.path.join(OUT, 'og.jpg'))
        shoot(pg, og(), 1200, 630, os.path.join(SITE_QHUB, 'flash-og.jpg'))
        shoot(pg, post_nv(), 1080, 1350, os.path.join(OUT, 'post-nam-vuong.jpg'), q=90)
        shoot(pg, banner(1600, 560), 1600, 560, os.path.join(OUT, 'banner-1600.webp'))
        shoot(pg, banner(1080, 1080, True), 1080, 1080, os.path.join(OUT, 'banner-m-1080.webp'))
        b.close()
