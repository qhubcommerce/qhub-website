# -*- coding: utf-8 -*-
"""Ảnh nền trắng trong "sương sớm" cho trang sản phẩm qhubherbal.com (17/12/2026).
Chạy từ thư mục _qhubherbal:  python3 tools/dew_img.py
Tạo media/gallery/<slug>-uu-dai.webp   (Mua 2 tặng 1, giá niêm yết gạch → giá bán)
     media/gallery/<slug>-cong-dung.webp (công dụng từng vị thảo mộc theo kinh nghiệm dân gian)
Giá lấy từ data.SITE, công dụng từ data.HERB_USES – đổi data rồi chạy lại là ảnh cập nhật."""
import os, sys, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import data

IMG = os.path.join(ROOT, 'site/assets/img')
TTF = os.path.join(ROOT, 'tools/ttf')
S = data.SITE
vnd = lambda n: f"{n:,}".replace(',', '.') + 'đ'
FOREST = (29, 74, 54)
FOREST_D = (18, 50, 36)
GOLD = (168, 122, 46)
MUTED = (96, 112, 103)
RED = (178, 40, 30)


def font(w, s):
    return ImageFont.truetype(os.path.join(TTF, f'bvp-{w}.ttf'), s)


# ---------- nền sương sớm: phần trống bên trái ảnh hero-dew + cụm sen bên phải ----------
_DEW = Image.open(os.path.join(IMG, 'hero-dew-2000.webp')).convert('RGBA')


def dew_bg(W=900, H=900, veil=0.0, lotus=True, flip=False):
    a = _DEW.crop((0, 0, 880, 1117))
    k = max(W / a.width, H / a.height)
    a = a.resize((int(a.width * k), int(a.height * k)), Image.LANCZOS)
    y0 = int((a.height - H) * 0.35)
    bg = a.crop((0, y0, W, y0 + H))
    if flip:
        bg = bg.transpose(Image.FLIP_LEFT_RIGHT)
    if lotus:
        l = _DEW.crop((1560, 300, 2000, 1117))
        kk = H * 0.78 / l.height
        l = l.resize((int(l.width * kk), int(l.height * kk)), Image.LANCZOS)
        m = Image.new('L', l.size, 255)
        d = ImageDraw.Draw(m)
        f = int(l.width * 0.45)
        for i in range(f):
            d.line([(i, 0), (i, l.height)], fill=int(255 * (i / f) ** 1.6))
        ft = int(l.height * 0.25)
        top = Image.new('L', l.size, 255); dt = ImageDraw.Draw(top)
        for i in range(ft):
            dt.line([(0, i), (l.width, i)], fill=int(255 * (i / ft) ** 1.4))
        from PIL import ImageChops
        m = ImageChops.multiply(m, top)
        l.putalpha(ImageChops.multiply(l.getchannel('A'), m))
        if flip:
            l = l.transpose(Image.FLIP_LEFT_RIGHT)
            bg.alpha_composite(l, (0, H - l.height))
        else:
            bg.alpha_composite(l, (W - l.width, H - l.height))
    if veil:
        v = Image.new('RGBA', (W, H), (255, 255, 255, int(255 * veil)))
        bg.alpha_composite(v)
    return bg


def glass(base, box, r=22, alpha=200, border=(255, 255, 255, 235), shadow=True):
    x0, y0, x1, y1 = [int(v) for v in box]
    if shadow:
        sh = Image.new('L', base.size, 0)
        ImageDraw.Draw(sh).rounded_rectangle((x0 + 4, y0 + 14, x1 - 4, y1 + 14), r, fill=60)
        sh = sh.resize((base.width // 4, base.height // 4)).filter(ImageFilter.GaussianBlur(5)).resize(base.size)
        lay = Image.new('RGBA', base.size, (20, 60, 40, 0)); lay.putalpha(sh)
        base.alpha_composite(lay)
    # làm mờ phần nền phía sau thẻ cho chữ dễ đọc
    reg = base.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(10))
    m = Image.new('L', reg.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, reg.width - 1, reg.height - 1), r, fill=255)
    base.paste(reg, (x0, y0), m)
    lay = Image.new('RGBA', base.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle((x0, y0, x1, y1), r, fill=(255, 255, 255, alpha), outline=border, width=2)
    base.alpha_composite(lay)


def text(base, xy, s, fnt, fill, anchor='la', spacing=0):
    d = ImageDraw.Draw(base)
    if spacing:
        x, y = xy
        if anchor[0] == 'm':
            w = sum(fnt.getlength(c) + spacing for c in s) - spacing
            x -= w / 2; anchor = 'l' + anchor[1]
        for c in s:
            d.text((x, y), c, font=fnt, fill=fill, anchor=anchor)
            x += fnt.getlength(c) + spacing
        return
    d.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def wrap(s, fnt, maxw):
    words, lines, cur = s.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if fnt.getlength(t) <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines


def box(slug, h, three_d=False):
    im = Image.open(os.path.join(IMG, 'products', slug + ('-3d' if three_d else '') + '.webp')).convert('RGBA')
    im = im.crop(im.getbbox())
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def place(base, im, x, y, refl=0.18, shadow=110):
    # bóng đổ mềm trên mặt bàn ướt + phản chiếu
    sw = int(im.width * 1.1)
    sh = Image.new('L', (sw + 80, 90), 0)
    ImageDraw.Draw(sh).ellipse((40, 30, sw + 40, 70), fill=shadow)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    lay = Image.new('RGBA', sh.size, (30, 60, 45, 0)); lay.putalpha(sh)
    base.alpha_composite(lay, (int(x - (sw - im.width) / 2 - 40), int(y + im.height - 50)))
    if refl:
        r = im.transpose(Image.FLIP_TOP_BOTTOM)
        hh = int(im.height * refl)
        r = r.crop((0, 0, im.width, hh))
        g = Image.linear_gradient('L').resize((im.width, hh)).point(lambda v: int((255 - v) * 0.28))
        from PIL import ImageChops
        r.putalpha(ImageChops.multiply(r.getchannel('A'), g))
        base.alpha_composite(r, (int(x), int(y + im.height)))
    base.alpha_composite(im, (int(x), int(y)))


def herb(key, size):
    im = Image.open(os.path.join(IMG, 'ing', key + '.webp')).convert('RGBA')
    im = im.resize((size, size), Image.LANCZOS)
    m = Image.new('L', (size * 4, size * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    m = m.resize((size, size), Image.LANCZOS)
    from PIL import ImageChops
    im.putalpha(ImageChops.multiply(im.getchannel('A'), m))
    out = Image.new('RGBA', (size + 12, size + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    d.ellipse((0, 0, size + 11, size + 11), fill=(255, 255, 255, 255))
    out.alpha_composite(im, (6, 6))
    return out


def logo(base, x, y, h):
    im = Image.open(os.path.join(IMG, 'logo-forest.png')).convert('RGBA')
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    base.alpha_composite(im, (int(x), int(y)))


def seal(base, cx, cy, r, l1, l2):
    """Con dấu tròn đỏ trầm viền vàng – tinh tế, không chói."""
    s = 4
    lay = Image.new('RGBA', (r * 2 * s + 40 * s, r * 2 * s + 40 * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    c = lay.width // 2
    d.ellipse((c - r * s, c - r * s + 8 * s, c + r * s, c + r * s + 8 * s), fill=(80, 20, 10, 70))
    lay = lay.filter(ImageFilter.GaussianBlur(6 * s))
    d = ImageDraw.Draw(lay)
    d.ellipse((c - r * s, c - r * s, c + r * s, c + r * s), fill=RED + (255,))
    d.ellipse((c - (r - 6) * s, c - (r - 6) * s, c + (r - 6) * s, c + (r - 6) * s), outline=(232, 196, 128, 255), width=2 * s)
    lay = lay.resize((lay.width // s, lay.height // s), Image.LANCZOS)
    base.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))
    text(base, (cx, cy - r * 0.2), l1, font(700, int(r * 0.42)), (255, 255, 255), 'mm')
    text(base, (cx, cy + r * 0.3), l2, font(600, int(r * 0.26)), (255, 232, 190), 'mm')


def save(im, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.convert('RGB').save(path, 'WEBP', quality=86, method=4)
    print('->', os.path.relpath(path, ROOT))


# ================= Ảnh 1: Mua 2 tặng 1 =================
def img_offer(p, W=900, H=900):
    b = dew_bg(W, H, veil=0.08, flip=(int(p['no']) % 2 == 0))
    logo(b, 44, 38, 46)
    text(b, (W / 2, 128), 'ƯU ĐÃI KHI ĐẶT TẠI WEBSITE', font(700, 21), GOLD, 'mm', spacing=4)
    f = font(700, 92)
    a1, a2 = 'MUA 2 ', 'TẶNG 1'
    w = f.getlength(a1 + a2)
    x = W / 2 - w / 2
    text(b, (x, 232), a1, f, FOREST, 'ls')
    text(b, (x + f.getlength(a1), 232), a2, f, RED, 'ls')
    fn = font(600, 28)
    nw = fn.getlength(p['name'])
    glass(b, (W / 2 - nw / 2 - 30, 258, W / 2 + nw / 2 + 30, 310), r=26, alpha=215, shadow=False)
    text(b, (W / 2, 285), p['name'], fn, FOREST, 'mm')
    # 3 hộp: hai hộp mặt trước hai bên, hộp 3D ở giữa
    base_y = 655
    side = box(p['slug'], 268)
    mid = box(p['slug'], 330, three_d=True)
    place(b, side, W / 2 - 250, base_y - side.height - 6, refl=0.12)
    place(b, side.copy(), W / 2 + 250 - side.width, base_y - side.height - 6, refl=0.12)
    place(b, mid, W / 2 - mid.width / 2 + 6, base_y - mid.height + 14, refl=0.14, shadow=140)
    seal(b, W / 2 + 250 - side.width + side.width * 0.82, base_y - side.height + 6, 56, 'TẶNG', '1 HỘP')
    # thanh giá
    glass(b, (60, 712, W - 60, 858), r=28, alpha=225)
    text(b, (96, 752), 'Giá niêm yết', font(400, 21), MUTED, 'ls')
    fl = font(600, 26)
    lx = 96 + font(400, 21).getlength('Giá niêm yết ') + 4
    text(b, (lx, 752), vnd(S['price_list']), fl, MUTED, 'ls')
    lw = fl.getlength(vnd(S['price_list']))
    ImageDraw.Draw(b).line([(lx - 2, 743), (lx + lw + 2, 741)], fill=(178, 40, 30, 255), width=3)
    fp = font(700, 64)
    text(b, (92, 832), vnd(S['price_sale']), fp, FOREST, 'ls')
    text(b, (96 + fp.getlength(vnd(S['price_sale'])) + 6, 830), '/hộp', font(600, 24), FOREST, 'ls')
    # cột phải
    xr = W - 96
    ImageDraw.Draw(b).line([(W / 2 + 50, 738), (W / 2 + 50, 832)], fill=(29, 74, 54, 60), width=2)
    text(b, (xr, 762), f"Trả {vnd(S['price_sale'] * 2)}", font(700, 32), RED, 'rs')
    text(b, (xr, 797), 'nhận 3 hộp', font(600, 21), FOREST, 'rs')
    text(b, (xr, 828), f"chỉ khoảng {vnd(S['promo_unit'])}/hộp", font(400, 19), MUTED, 'rs')
    return b


# ================= Ảnh 2: Công dụng từng vị thảo mộc =================
def img_uses(p, W=900, H=900):
    b = dew_bg(W, H, veil=0.22, lotus=True, flip=(int(p['no']) % 2 == 1))
    logo(b, 44, 38, 46)
    bx = box(p['slug'], 150, three_d=True)
    place(b, bx, W - 70 - bx.width, 34, refl=0.0, shadow=90)
    ings = p['ings']
    n = len(ings)
    text(b, (48, 140), 'CÔNG DỤNG TỪNG VỊ THẢO MỘC', font(700, 20), GOLD, 'ls', spacing=3)
    text(b, (46, 192), f"{n} vị thảo mộc thật", font(700, 46), FOREST, 'ls')
    text(b, (48, 230), f"trong {p['name']}", font(600, 28), (52, 110, 78), 'ls')
    cols = 2 if n <= 4 else 3
    rows = math.ceil(n / cols)
    top, bottom, gx, gy, mx = 262, 806, 14, 14, 44
    cw = (W - 2 * mx - gx * (cols - 1)) / cols
    ch = (bottom - top - gy * (rows - 1)) / rows
    for i, (key, name, pct, role, *_rest) in enumerate(ings):
        r_, c_ = divmod(i, cols)
        if r_ == rows - 1 and n % cols:  # canh giữa hàng cuối
            off = (cols - n % cols) * (cw + gx) / 2
        else:
            off = 0
        x0 = mx + c_ * (cw + gx) + off
        y0 = top + r_ * (ch + gy)
        glass(b, (x0, y0, x0 + cw, y0 + ch), r=20, alpha=215)
        use = data.HERB_USES.get(key, ('', ''))[0]
        if cols == 2:
            hs = 112
            hi = herb(key, hs)
            b.alpha_composite(hi, (int(x0 + 18), int(y0 + 20)))
            nm = name + (f' {pct}' if pct else '')
            tx = x0 + 18 + hi.width + 16
            tw = cw - (tx - x0) - 18
            text(b, (tx, y0 + 62), nm, font(700, 28), FOREST, 'ls')
            fy = y0 + 94
            for ln in wrap(use.replace(' · ', ', '), font(600, 19), tw)[:2]:
                text(b, (tx, fy), ln, font(600, 19), GOLD, 'ls'); fy += 25
            long = data.HERB_USES.get(key, ('', ''))[1]
            fy = max(fy, y0 + 20 + hi.height) + 28
            fl = font(400, 17)
            lines = wrap(long, fl, cw - 36)
            maxl = int((y0 + ch - 16 - fy) // 24) + 1
            if len(lines) > maxl:
                lines = lines[:maxl]; lines[-1] = lines[-1].rstrip(',.;') + '…'
            for ln in lines:
                text(b, (x0 + 18, fy), ln, fl, (58, 72, 64), 'ls'); fy += 24
        else:
            hs = int(min(ch * 0.46, 104)) if rows < 3 else 72
            hi = herb(key, hs)
            b.alpha_composite(hi, (int(x0 + cw / 2 - hi.width / 2), int(y0 + 12)))
            ty = y0 + 8 + hi.height + 26
            nm = name + (f' {pct}' if pct else '')
            fnm = font(700, 23 if font(700, 23).getlength(nm) < cw - 20 else 20)
            text(b, (x0 + cw / 2, ty), nm, fnm, FOREST, 'ms')
            fy = ty + 23
            fu = font(600, 16)
            for ln in wrap(use.replace(' · ', ', '), fu, cw - 24)[:2]:
                text(b, (x0 + cw / 2, fy), ln, fu, GOLD, 'ms'); fy += 20
    glass(b, (44, 822, W - 44, 884), r=18, alpha=225, shadow=False)
    text(b, (W / 2, 845), 'Công dụng của từng vị theo kinh nghiệm dân gian & quan niệm phương Đông', font(600, 17), FOREST_D, 'mm')
    text(b, (W / 2, 868), 'Sản phẩm là trà thảo mộc túi lọc, không phải là thuốc, không thay thế thuốc chữa bệnh.', font(400, 15), MUTED, 'mm')
    return b


if __name__ == '__main__':
    only = sys.argv[1:]
    for p in data.PRODUCTS:
        if only and p['slug'] not in only:
            continue
        save(img_offer(p), os.path.join(ROOT, 'media/gallery', f"{p['slug']}-uu-dai.webp"))
        save(img_uses(p), os.path.join(ROOT, 'media/gallery', f"{p['slug']}-cong-dung.webp"))
