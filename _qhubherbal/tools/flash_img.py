# -*- coding: utf-8 -*-
"""Ảnh "Ưu đãi sốc cuối năm" (15–31/12/2026) cho qhubherbal.com.
Chạy từ thư mục _qhubherbal:  python3 tools/flash_img.py
Tạo:
  site/assets/img/flash/banner-1920.webp, banner-1200.webp, banner-m-1080.webp, banner-m-720.webp
  site/assets/img/og/flash.jpg, og/flash-<slug>.jpg
  media/gallery/<slug>-uu-dai-soc.webp   (ảnh đầu bộ sưu tập trang sản phẩm)
Giá, ngày lấy từ data.FLASH."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import data

F = data.FLASH
PRODUCTS = data.PRODUCTS
TTF = os.path.join(ROOT, 'tools/ttf')
IMG = os.path.join(ROOT, 'site/assets/img')
vnd = lambda n: f"{n:,}".replace(',', '.') + 'đ'
PRICE, REF = F['price'], data.SITE['price_sale']
OFF = round((1 - PRICE / REF) * 100)
D1 = F['start'][8:10] + '.' + F['start'][5:7]
D2 = F['end'][8:10] + '.' + F['end'][5:7] + '.' + F['end'][:4]


def font(w, s):
    return ImageFont.truetype(os.path.join(TTF, f'bvp-{w}.ttf'), s)


# ---------- màu ----------
FOREST_D = (10, 34, 26)
FOREST = (24, 66, 49)
FOREST_L = (38, 92, 66)
GOLD = [(255, 236, 170), (240, 196, 98), (196, 140, 52)]
CREAM = (250, 245, 230)
RED = (214, 52, 38)
RED_D = (160, 28, 20)


def radial_bg(w, h, cx, cy, inner=FOREST_L, outer=FOREST_D, r=None):
    r = r or math.hypot(w, h) * 0.62
    y, x = np.ogrid[:h, :w]
    t = np.clip(np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / r, 0, 1)[..., None] ** 1.15
    a, b = np.array(inner, float), np.array(outer, float)
    img = (a * (1 - t) + b * t).astype(np.uint8)
    return Image.fromarray(np.repeat(img, 1, axis=2) if img.shape[2] == 3 else img, 'RGB').convert('RGBA')


def vgrad(w, h, stops):
    """Gradient dọc nhiều điểm màu."""
    ys = np.linspace(0, 1, h)[:, None]
    n = len(stops) - 1
    out = np.zeros((h, 1, 3))
    for i in range(n):
        lo, hi = i / n, (i + 1) / n
        m = ((ys >= lo) & (ys <= hi))[..., None]
        t = ((ys - lo) / (hi - lo))[..., None]
        c = np.array(stops[i]) * (1 - t) + np.array(stops[i + 1]) * t
        out = np.where(m, c, out)
    return Image.fromarray(np.repeat(out, w, axis=1).astype(np.uint8), 'RGB').convert('RGBA')


def glow(base, cx, cy, rad, color, alpha):
    """Vầng sáng mềm (vẽ ở 1/4 kích thước rồi phóng)."""
    w, h = base.size
    s = 4
    g = Image.new('L', (w // s, h // s), 0)
    ImageDraw.Draw(g).ellipse([(cx - rad) / s, (cy - rad) / s, (cx + rad) / s, (cy + rad) / s], fill=int(255 * alpha))
    g = g.filter(ImageFilter.GaussianBlur(rad / s / 2.2)).resize((w, h), Image.BILINEAR)
    layer = Image.new('RGBA', (w, h), color + (0,))
    layer.putalpha(g)
    base.alpha_composite(layer)


def text_size(fnt, txt):
    b = fnt.getbbox(txt)
    return b[2] - b[0], b[3] - b[1], b


def draw_text_fill(base, xy, txt, fnt, fill, anchor='la', shadow=None):
    """Vẽ chữ; fill là màu hoặc danh sách điểm màu (gradient dọc)."""
    x, y = xy
    mask = Image.new('L', base.size, 0)
    ImageDraw.Draw(mask).text((x, y), txt, font=fnt, fill=255, anchor=anchor)
    bb = mask.getbbox()
    if not bb:
        return (x, y, x, y)
    if shadow:
        off, blur, col = shadow
        sm = mask.filter(ImageFilter.GaussianBlur(blur))
        sl = Image.new('RGBA', base.size, col[:3] + (0,))
        sl.putalpha(sm.point(lambda v: int(v * col[3] / 255)))
        base.alpha_composite(sl, (off[0], off[1]))
    if isinstance(fill, list):
        layer = Image.new('RGBA', base.size, fill[-1] + (0,))
        layer.paste(vgrad(bb[2] - bb[0], bb[3] - bb[1], fill), (bb[0], bb[1]))
        layer.putalpha(mask)
    else:
        layer = Image.new('RGBA', base.size, tuple(fill[:3]) + (0,))
        k = fill[3] / 255 if len(fill) == 4 else 1
        layer.putalpha(mask if k == 1 else mask.point(lambda v: int(v * k)))
    base.alpha_composite(layer)
    return bb


def pill(base, box, fill, outline=None, width=2, radius=None):
    x0, y0, x1, y1 = box
    radius = radius if radius is not None else (y1 - y0) // 2
    lay = Image.new('RGBA', base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle(box, radius, fill=fill, outline=outline, width=width)
    base.alpha_composite(lay)


def drop_shadow(base, im, pos, blur=24, off=(0, 22), alpha=150):
    a = im.getchannel('A')
    pad = blur * 3
    sh = Image.new('L', (im.width + pad * 2, im.height + pad * 2), 0)
    sh.paste(a, (pad, pad))
    sh = sh.resize((sh.width // 4, sh.height // 4)).filter(ImageFilter.GaussianBlur(blur / 4)).resize((im.width + pad * 2, im.height + pad * 2))
    lay = Image.new('RGBA', sh.size, (0, 10, 5, 0))
    lay.putalpha(sh.point(lambda v: int(v * alpha / 255)))
    base.alpha_composite(lay, (int(pos[0] - pad + off[0]), int(pos[1] - pad + off[1])))
    base.alpha_composite(im, (int(pos[0]), int(pos[1])))


def reflection(base, im, pos, h_frac=0.22, alpha=70):
    r = im.transpose(Image.FLIP_TOP_BOTTOM)
    hh = int(im.height * h_frac)
    r = r.crop((0, 0, im.width, hh))
    grad = np.linspace(alpha, 0, hh)[:, None].repeat(im.width, 1).astype(np.uint8)
    a = np.minimum(np.array(r.getchannel('A')), grad)
    r.putalpha(Image.fromarray(a))
    base.alpha_composite(r, (int(pos[0]), int(pos[1] + im.height)))


def burst(base, cx, cy, r_out, r_in, n=18, fill=RED, rot=0, shadow=True):
    pts = []
    for i in range(n * 2):
        ang = math.pi * i / n + rot
        rr = r_out if i % 2 == 0 else r_in
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    if shadow:
        sh = Image.new('L', base.size, 0)
        ImageDraw.Draw(sh).polygon([(x + 6, y + 10) for x, y in pts], fill=120)
        sh = sh.filter(ImageFilter.GaussianBlur(10))
        lay = Image.new('RGBA', base.size, (40, 0, 0, 0)); lay.putalpha(sh)
        base.alpha_composite(lay)
    lay = Image.new('RGBA', base.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).polygon(pts, fill=fill + (255,))
    base.alpha_composite(lay)
    # vòng trong
    lay = Image.new('RGBA', base.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse([cx - r_in * .86, cy - r_in * .86, cx + r_in * .86, cy + r_in * .86], outline=(255, 220, 150, 200), width=max(2, int(r_in * .04)))
    base.alpha_composite(lay)


def strike(base, bb, col=(220, 200, 170, 230), w=3):
    lay = Image.new('RGBA', base.size, (0, 0, 0, 0))
    y = (bb[1] + bb[3]) // 2 + 2
    ImageDraw.Draw(lay).line([(bb[0] - 4, y + 3), (bb[2] + 4, y - 3)], fill=col, width=w)
    base.alpha_composite(lay)


def leaves(base, items):
    for name, x, y, scale, rot, alpha, blur in items:
        p = os.path.join(IMG, name)
        im = Image.open(p).convert('RGBA')
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS).rotate(rot, expand=True, resample=Image.BICUBIC)
        if blur:
            im = im.filter(ImageFilter.GaussianBlur(blur))
        a = im.getchannel('A').point(lambda v: int(v * alpha))
        im.putalpha(a)
        base.alpha_composite(im, (int(x), int(y)))


def sparkles(base, pts):
    lay = Image.new('RGBA', base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for x, y, s in pts:
        d.polygon([(x, y - s), (x + s * .22, y - s * .22), (x + s, y), (x + s * .22, y + s * .22), (x, y + s), (x - s * .22, y + s * .22), (x - s, y), (x - s * .22, y - s * .22)], fill=(255, 232, 170, 230))
    base.alpha_composite(lay.filter(ImageFilter.GaussianBlur(.6)))


def box(slug, h, three_d=False):
    p = os.path.join(IMG, 'products', slug + ('-3d' if three_d else '') + '.webp')
    im = Image.open(p).convert('RGBA')
    im = im.crop(im.getbbox())
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


ORDER = ['xau-ho-tim-tam-sen', 'ca-gai-diep-ha-chau', 'duong-tam-an', 'nam-vuong', 'ngay-dau-ve', 'la-oi-mix-la-sen', 'duong-nhan']


def lineup(base, cx, base_y, h_center, spread, order=ORDER, hero='nam-vuong'):
    """Xếp 7 hộp hình quạt, hộp giữa lớn nhất (đứng trước)."""
    n = len(order)
    mid = n // 2
    layers = []
    for i, s in enumerate(order):
        k = abs(i - mid)
        hh = int(h_center * (1 - 0.11 * k))
        im = box(s, hh, three_d=(s == hero and k == 0))
        x = cx + (i - mid) * spread * (1 - 0.06 * k) - im.width / 2
        y = base_y - hh - k * h_center * 0.035
        layers.append((k, im, x, y))
    for k, im, x, y in sorted(layers, key=lambda t: -t[0]):
        if k:  # hộp phía sau tối nhẹ cho có chiều sâu
            dark = Image.new('RGBA', im.size, (0, 0, 0, 0))
            dark.putalpha(im.getchannel('A').point(lambda v: int(v * 0.10 * k)))
            im = im.copy(); im.alpha_composite(dark)
        reflection(base, im, (x, y), 0.16, 55)
        drop_shadow(base, im, (x, y), blur=26, off=(10, 18), alpha=170)


def price_block(base, x, y, s=1.0, center=False):
    """59.000đ /hộp + 105.000đ gạch + -44%."""
    fp = font(700, int(150 * s))
    txt = vnd(PRICE)
    w, h, bb = text_size(fp, txt)
    if center:
        x = x - (w + int(110 * s)) / 2
    bbp = draw_text_fill(base, (x, y), txt, fp, GOLD, shadow=((0, int(8 * s)), int(14 * s), (0, 0, 0, 150)))
    fu = font(600, int(40 * s))
    draw_text_fill(base, (bbp[2] + int(10 * s), bbp[3] - int(2 * s)), '/hộp', fu, CREAM, anchor='ls')
    fr = font(600, int(36 * s))
    ry = bbp[1] - int(16 * s)
    bb2 = draw_text_fill(base, (bbp[2] + int(12 * s), ry), vnd(REF), fr, (205, 214, 200), anchor='lb')
    strike(base, bb2, (240, 120, 100, 255), max(2, int(4 * s)))
    return bbp


def chip(base, x, y, icon, a, b, s=1.0, fill=(255, 250, 236, 245), col=FOREST_D, accent=RED):
    fa, fb = font(700, int(30 * s)), font(600, int(30 * s))
    wa = text_size(fa, a)[0]; wb = text_size(fb, b)[0]
    pad = int(26 * s); ic = int(44 * s); gap = int(12 * s)
    W = pad + ic + gap + wa + int(10 * s) + wb + pad
    H = int(70 * s)
    pill(base, (x, y, x + W, y + H), fill)
    # icon tròn
    cx, cy = x + pad + ic // 2, y + H // 2
    pill(base, (cx - ic // 2, cy - ic // 2, cx + ic // 2, cy + ic // 2), accent + (255,))
    if icon == 'check':
        r = ic * .22
        lay = Image.new('RGBA', base.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).line([(cx - r * 1.1, cy + r * .05), (cx - r * .25, cy + r * .9), (cx + r * 1.2, cy - r * .8)], fill=(255, 255, 255, 255), width=max(3, int(ic * .11)), joint='curve')
        base.alpha_composite(lay)
    else:
        draw_text_fill(base, (cx, cy + 1), icon, font(700, int(24 * s)), (255, 255, 255), anchor='mm')
    tx = x + pad + ic + gap
    draw_text_fill(base, (tx, cy), a, fa, accent, anchor='lm')
    draw_text_fill(base, (tx + wa + int(10 * s), cy), b, fb, col, anchor='lm')
    return W, H


def badge_off(base, cx, cy, r):
    burst(base, cx, cy, r, r * 0.82, n=20, fill=RED, rot=0.1)
    draw_text_fill(base, (cx, cy - r * 0.18), 'GIẢM', font(700, int(r * 0.28)), (255, 236, 200), anchor='mm')
    draw_text_fill(base, (cx, cy + r * 0.2), f'{OFF}%', font(700, int(r * 0.56)), (255, 255, 255), anchor='mm')


def logo(base, x, y, h, white=True):
    p = os.path.join(IMG, 'logo-white.png' if white else 'logo-forest.png')
    im = Image.open(p).convert('RGBA')
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    base.alpha_composite(im, (int(x), int(y)))
    return im.width


def save(im, path, q=86):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    rgb = im.convert('RGB')
    if path.endswith('.webp'):
        rgb.save(path, 'WEBP', quality=q, method=4)
    else:
        rgb.save(path, 'JPEG', quality=q, optimize=False, progressive=True)
    print('->', os.path.relpath(path, ROOT), im.size)


# ================= BANNER NGANG =================
def banner_desktop(W=1920, H=760):
    b = radial_bg(W, H, W * 0.7, H * 0.55, FOREST_L, FOREST_D, r=W * 0.62)
    glow(b, W * 0.72, H * 0.5, 430, (255, 205, 110), 0.30)
    glow(b, W * 0.2, H * 0.2, 380, (90, 160, 110), 0.18)
    leaves(b, [('leaf-fresh-1.webp', -120, -140, .62, 25, .5, 2), ('leaf-fresh-3.webp', W - 330, H - 300, .62, -20, .45, 3),
               ('leaf-blur-a.webp', W * .45, -120, .7, 0, .35, 0), ('leaf-fresh-2.webp', W - 260, -150, .5, 160, .35, 4)])
    lineup(b, W * 0.715, H - 92, 520, 150)
    sparkles(b, [(W * .56, 120, 14), (W * .9, 150, 10), (W * .62, H - 170, 9), (W * .95, H * .55, 12), (W * .47, H * .62, 8)])
    badge_off(b, W * 0.905, 150, 92)
    x = 120
    lw = logo(b, x, 58, 46)
    # nhãn ngày
    fd = font(700, 26)
    t = f'{D1} – {D2}  ·  CHỈ CÓ TẠI WEBSITE'
    tw = text_size(fd, t)[0]
    pill(b, (x, 128, x + tw + 52, 178), (255, 255, 255, 0), outline=(240, 196, 98, 255), width=2)
    draw_text_fill(b, (x + 26, 153), t, fd, (250, 220, 150), anchor='lm')
    draw_text_fill(b, (x - 6, 300), 'ƯU ĐÃI SỐC', font(700, 128), CREAM, anchor='ls', shadow=((0, 6), 10, (0, 0, 0, 140)))
    draw_text_fill(b, (x, 356), 'Đồng giá cả 7 vị trà QHUB HERBAL', font(600, 38), (214, 230, 205), anchor='ls')
    fg = font(600, 32)
    gw = fg.getlength('Giá thường ')
    draw_text_fill(b, (x, 410), 'Giá thường ', fg, (190, 205, 190), anchor='ls')
    bb = draw_text_fill(b, (x + gw, 410), vnd(REF), fg, (215, 222, 210), anchor='ls')
    strike(b, bb, (240, 120, 100, 255), 4)
    bbp = draw_text_fill(b, (x - 6, 560), vnd(PRICE), font(700, 150), GOLD, anchor='ls', shadow=((0, 8), 14, (0, 0, 0, 150)))
    draw_text_fill(b, (bbp[2] + 10, 556), '/hộp', font(600, 40), CREAM, anchor='ls')
    cw, ch = chip(b, x, 594, 'check', 'Mua 2 hộp', 'Freeship toàn quốc', 1.0)
    chip(b, x + cw + 18, 594, '+1', 'Mua 3', 'tặng 1 hộp', 1.0)
    draw_text_fill(b, (x, 714), 'Nhận hàng mới trả tiền  ·  Hotline/Zalo ' + data.SITE['hotline'], font(400, 26), (190, 210, 190), anchor='ls')
    return b


# ================= BANNER DỌC (điện thoại) =================
def banner_mobile(W=1080, H=1350):
    b = radial_bg(W, H, W * 0.5, H * 0.56, FOREST_L, FOREST_D, r=H * 0.7)
    glow(b, W * .5, H * .55, 420, (255, 205, 110), 0.30)
    leaves(b, [('leaf-fresh-1.webp', -170, -150, .6, 25, .5, 2), ('leaf-fresh-3.webp', W - 250, H * .42, .5, -20, .4, 3),
               ('leaf-fresh-2.webp', -160, H * .5, .45, 60, .35, 4)])
    logo(b, W / 2 - 110, 54, 42)
    fd = font(700, 28)
    t = f'{D1} – {D2}  ·  CHỈ CÓ TẠI WEBSITE'
    tw = text_size(fd, t)[0]
    pill(b, (W / 2 - tw / 2 - 28, 122, W / 2 + tw / 2 + 28, 176), (255, 255, 255, 0), outline=(240, 196, 98, 255), width=2)
    draw_text_fill(b, (W / 2, 149), t, fd, (250, 220, 150), anchor='mm')
    draw_text_fill(b, (W / 2, 336), 'ƯU ĐÃI SỐC', font(700, 138), CREAM, anchor='ms', shadow=((0, 6), 10, (0, 0, 0, 140)))
    draw_text_fill(b, (W / 2, 394), 'Đồng giá cả 7 vị trà QHUB HERBAL', font(600, 40), (214, 230, 205), anchor='ms')
    lineup(b, W / 2, 880, 400, 112)
    badge_off(b, W - 150, 470, 92)
    sparkles(b, [(110, 470, 14), (W - 90, 700, 10), (160, 820, 9)])
    # giá
    fp = font(700, 160)
    txt = vnd(PRICE)
    w = text_size(fp, txt)[0]
    fu = font(600, 44)
    wu = text_size(fu, '/hộp')[0]
    x = W / 2 - (w + wu + 12) / 2
    bbp = draw_text_fill(b, (x, 1105), txt, fp, GOLD, anchor='ls', shadow=((0, 8), 14, (0, 0, 0, 150)))
    draw_text_fill(b, (bbp[2] + 12, 1103), '/hộp', fu, CREAM, anchor='ls')
    bb2 = draw_text_fill(b, (W / 2, 958), 'Giá thường ' + vnd(REF), font(600, 38), (205, 214, 200), anchor='ms')
    strike(b, (bb2[0] + font(600, 38).getlength('Giá thường '), bb2[1], bb2[2], bb2[3]), (240, 120, 100, 255), 4)
    s = .92
    fa = font(700, int(30 * s))
    w1 = 26 * s * 2 + 44 * s + 12 * s + text_size(fa, 'Mua 2 hộp')[0] + 10 * s + text_size(font(600, int(30 * s)), 'Freeship')[0]
    w2 = 26 * s * 2 + 44 * s + 12 * s + text_size(fa, 'Mua 3')[0] + 10 * s + text_size(font(600, int(30 * s)), 'tặng 1 hộp')[0]
    x0 = W / 2 - (w1 + w2 + 16) / 2
    chip(b, int(x0), 1160, 'check', 'Mua 2 hộp', 'Freeship', s)
    chip(b, int(x0 + w1 + 16), 1160, '+1', 'Mua 3', 'tặng 1 hộp', s)
    draw_text_fill(b, (W / 2, 1290), 'Nhận hàng mới trả tiền · Zalo ' + data.SITE['hotline'], font(400, 30), (190, 210, 190), anchor='ms')
    return b


# ================= ẢNH VUÔNG TỪNG SẢN PHẨM (trang sản phẩm) =================
def square(p, W=900):
    H = W
    b = radial_bg(W, H, W * .5, H * .58, FOREST_L, FOREST_D, r=W * .78)
    glow(b, W * .5, H * .6, 300, (255, 205, 110), 0.32)
    leaves(b, [('leaf-fresh-1.webp', -150, -150, .5, 25, .45, 2), ('leaf-fresh-3.webp', W - 220, H - 240, .45, -20, .4, 3)])
    logo(b, 48, 42, 34)
    fd = font(700, 22)
    t = f'{D1} – {D2}'
    tw = text_size(fd, t)[0]
    pill(b, (W - tw - 48 - 40, 40, W - 48, 82), (255, 255, 255, 0), outline=(240, 196, 98, 255), width=2)
    draw_text_fill(b, (W - 48 - 20 - tw, 61), t, fd, (250, 220, 150), anchor='lm')
    draw_text_fill(b, (W / 2, 184), 'ƯU ĐÃI SỐC', font(700, 104), CREAM, anchor='ms', shadow=((0, 5), 9, (0, 0, 0, 140)))
    draw_text_fill(b, (W / 2, 234), p['name'], font(600, 36), (214, 230, 205), anchor='ms')
    im = box(p['slug'], 410, three_d=True)
    x, y = 96, 282
    reflection(b, im, (x, y), .14, 55)
    drop_shadow(b, im, (x, y), blur=24, off=(10, 18), alpha=170)
    badge_off(b, x + 18, y + 22, 64)
    rx = 440
    bb = draw_text_fill(b, (rx + 4, 352), 'Giá thường ' + vnd(REF), font(600, 30), (205, 214, 200), anchor='ls')
    strike(b, (bb[0] + font(600, 30).getlength('Giá thường '), bb[1], bb[2], bb[3]), (240, 120, 100, 255), 4)
    draw_text_fill(b, (rx, 456), vnd(PRICE), font(700, 92), GOLD, anchor='ls', shadow=((0, 6), 10, (0, 0, 0, 150)))
    draw_text_fill(b, (rx + 4, 502), '/hộp 30 túi lọc', font(600, 30), CREAM, anchor='ls')
    s = .86
    chip(b, int(rx), 534, 'check', 'Mua 2', 'Freeship', s)
    chip(b, int(rx), 610, '+1', 'Mua 3', 'tặng 1', s)
    pill(b, (60, H - 128, W - 60, H - 52), (255, 250, 236, 240))
    draw_text_fill(b, (W / 2, H - 90), f'Mua 3 hộp chỉ {vnd(PRICE * 3)} – nhận 4 hộp, freeship', font(700, 31), FOREST_D, anchor='mm')
    return b


# ================= OG 1200x630 =================
def og(p=None, W=1200, H=630):
    b = radial_bg(W, H, W * .7, H * .55, FOREST_L, FOREST_D, r=W * .7)
    glow(b, W * .72, H * .55, 300, (255, 205, 110), 0.30)
    leaves(b, [('leaf-fresh-1.webp', -130, -150, .45, 25, .45, 2), ('leaf-fresh-3.webp', W - 210, H - 220, .42, -20, .4, 3)])
    if p:
        im = box(p['slug'], 470, three_d=True)
        x, y = W * .73 - im.width / 2, H - 520 - 40
        reflection(b, im, (x, y), .1, 50)
        drop_shadow(b, im, (x, y), blur=20, off=(8, 14), alpha=170)
        title2 = p['name']
    else:
        lineup(b, W * .775, H - 70, 400, 86)
        title2 = 'Đồng giá cả 7 vị trà'
    badge_off(b, W - 92, 96, 70)
    x = 70
    logo(b, x, 44, 34)
    draw_text_fill(b, (x - 4, 200), 'ƯU ĐÃI SỐC', font(700, 92), CREAM, anchor='ls', shadow=((0, 5), 9, (0, 0, 0, 140)))
    draw_text_fill(b, (x, 248), title2, font(600, 32), (214, 230, 205), anchor='ls')
    bbp = draw_text_fill(b, (x - 4, 400), vnd(PRICE), font(700, 112), GOLD, anchor='ls', shadow=((0, 6), 10, (0, 0, 0, 150)))
    draw_text_fill(b, (bbp[2] + 8, 398), '/hộp', font(600, 32), CREAM, anchor='ls')
    bb = draw_text_fill(b, (x, 298), 'Giá thường ' + vnd(REF), font(600, 28), (205, 214, 200), anchor='ls')
    strike(b, (bb[0] + font(600, 28).getlength('Giá thường '), bb[1], bb[2], bb[3]), (240, 120, 100, 255), 4)
    s = .8
    cw, _ = chip(b, x, 432, 'check', 'Mua 2', 'Freeship', s)
    chip(b, x + cw + 12, 432, '+1', 'Mua 3', 'tặng 1', s)
    draw_text_fill(b, (x, 560), f'{D1} – {D2} · Đặt tại qhubherbal.com', font(600, 26), (250, 220, 150), anchor='ls')
    return b


if __name__ == '__main__':
    only = sys.argv[1:]
    out = os.path.join(IMG, 'flash')
    if not only or 'banner' in only:
        d = banner_desktop()
        save(d, os.path.join(out, 'banner-1920.webp'), 84)
        save(d.resize((1200, 475), Image.LANCZOS), os.path.join(out, 'banner-1200.webp'), 86)
        m = banner_mobile()
        save(m, os.path.join(out, 'banner-m-1080.webp'), 84)
        save(m.resize((720, 900), Image.LANCZOS), os.path.join(out, 'banner-m-720.webp'), 86)
    if not only or 'og' in only:
        save(og(), os.path.join(IMG, 'og', 'flash.jpg'), 86)
        for p in PRODUCTS:
            save(og(p), os.path.join(IMG, 'og', f"flash-{p['slug']}.jpg"), 86)
    if not only or 'square' in only:
        for p in PRODUCTS:
            save(square(p), os.path.join(ROOT, 'media/gallery', f"{p['slug']}-uu-dai-soc.webp"), 86)
