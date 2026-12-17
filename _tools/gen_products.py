import json, re, html, os
SITE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src=open(f'{SITE}/qhub-herbal.html',encoding='utf-8').read()
V=re.search(r'styles\.css\?v=([A-Za-z0-9]+)',open(f'{SITE}/index.html',encoding='utf-8').read()).group(1)
tail=src[src.index('<div class="modal" id="order-modal"'):src.index('<script src="products.js?v=')]

# parse products.js with node for exactness
import subprocess
out=subprocess.check_output(['node','-e',"global.window={};eval(require('fs').readFileSync('%s/products.js','utf8'));console.log(JSON.stringify(window.QHUB_HERBAL))"%SITE])
H=json.loads(out)
P=H['products']
e=html.escape

STORY={
'dhc':["Những đêm thức khuya, bữa tiệc kéo dài, đồ chiên nướng, cay nóng và vài ly cho trọn cuộc vui. Nhịp sống ấy quen thuộc với rất nhiều người, nhất là những ai thường xuyên gặp gỡ, tiếp khách.",
       "Trà Cà Gai – Diệp Hạ Châu phối cà gai leo và diệp hạ châu, hai vị quen thuộc trong y văn phương Đông, cùng xạ đen, an xoa, giảo cổ lam. Cỏ ngọt cho trà hậu ngọt tự nhiên mà không cần thêm đường. Một thói quen nhẹ nhàng để cân bằng lại sau những ngày nhiều cuộc hẹn."],
'nv':["Phong độ là nhất thời, phong thái mới là thứ ở lại. Sự vững vàng của người đàn ông hiện ra trong ánh mắt, dáng đứng và sự tự tin bên người mình thương.",
      "Trà Nam Vương phối bảy vị thảo mộc phương Đông: ba kích, nhục thung dung, nấm ngọc cẩu, kim tiền thảo, dứa dại, mú từn và cỏ ngọt. Đóng túi lọc tiện pha, đây là thói quen chăm sóc bản thân gọn gàng giữa lịch làm việc bận rộn, và cũng là món quà biếu tinh tế."],
'xht':["Giấc ngủ là lúc cơ thể làm những việc quan trọng nhất của một ngày. Một buổi tối được thả lỏng đúng cách thường bắt đầu từ vài thói quen nhỏ: tắt bớt màn hình, giảm ánh sáng, và một tách trà ấm.",
       "Trà Xấu Hổ Tím – Tâm Sen phối xấu hổ tím, tâm sen, lạc tiên cùng đinh lăng và hoa cúc vàng. Hương cúc dịu, vị thanh của tâm sen, hậu ngọt nhẹ từ cỏ ngọt — một tách trà để khép lại ngày dài."],
'ndv':["Những ngày ấy đến đều đặn mỗi tháng. Không tránh được, nhưng có thể đón nhận nhẹ nhàng hơn: giữ ấm cơ thể, nghỉ ngơi nhiều hơn một chút, và một tách trà ấm được chuẩn bị sẵn.",
       "Trà Ngày Dâu Về phối gừng, ngải cứu, táo đỏ — những vị tính ấm — cùng ích mẫu, mâm xôi, cỏ máu, cam thảo và thiên niên kiện. Nếu bạn là người ở bên, một hộp trà là cách quan tâm không cần nhiều lời."],
'loi':["Một bữa tiệc thịnh soạn, một buổi lẩu nướng cùng bạn bè. Những món ngon khó lòng từ chối, và ta thường ăn nhiều hơn dự định.",
       "Trà Lá Ổi Mix Lá Sen có vị thanh mát của lá sen, hương ngũ cốc của gạo lứt rang, cùng lá ổi và giảo cổ lam. Ngọt nhẹ từ cỏ ngọt, không cần thêm đường — một tách trà dễ uống để khép lại bữa ăn."],
'dta':["Deadline, việc nhà, màn hình cả ngày. Tâm trí hiếm khi có lúc được nghỉ.",
       "Trà Dưỡng Tâm An là năm phút cho riêng mình: hương thơm hoa cúc, vị thanh của tâm sen, dịu nhẹ của lạc tiên, cùng đinh lăng. Bốn vị tinh gọn trong mỗi túi trà — một khoảng lặng để lắng lại, rồi bước tiếp nhẹ nhõm hơn."],
'dn':["Nét tươi tắn không đến từ một lớp phấn, mà từ những ngày ngủ đủ, ăn lành và lòng nhẹ nhõm. Giữa lịch làm việc kín, màn hình từ sáng đến tối và những ly trà sữa thay bữa phụ, người phụ nữ hiếm khi có vài phút cho riêng mình.",
      "Trà Dưỡng Nhan gói chín vị hoa và thảo mộc: hoa hồng, kỷ tử, táo đỏ, đông trùng hạ thảo, cùng hoa nhài, tía tô, lá sen, hoa cúc và cỏ ngọt. Hương hoa dịu ngọt, hậu ngọt thanh mà không thêm đường, không caffeine — năm phút mỗi ngày để nâng niu chính mình, và cũng là món quà tinh tế cho mẹ, vợ, bạn gái."],
}
# Mã vạch EAN-13 in trên hộp (theo hồ sơ tự công bố)
GTIN={'dhc':'8936244311522','nv':'8936244311553','xht':'8936244311539','ndv':'8936244311560','loi':'8936244311546','dta':'8936244311577','dn':'8936244311836'}
IMGBASE={'dhc': 'tra-ca-gai-diep-ha-chau', 'nv': 'tra-nam-vuong', 'xht': 'tra-xau-ho-tim-tam-sen', 'ndv': 'tra-ngay-dau-ve', 'loi': 'tra-la-oi-mix-la-sen', 'dta': 'tra-duong-tam-an', 'dn': 'tra-duong-nhan'}
IMGLAB={1: 'combo-mua-2-tang-1', 2: 'thanh-phan', 3: 'ly-do-nen-chon', 4: 'cach-pha', 5: 'cam-ket'}
def fix_imgs(h):
    return re.sub(r'\bg-(dhc|nv|xht|ndv|loi|dta|dn)-([1-5])\.jpg', lambda m: f"{IMGBASE[m.group(1)]}-{IMGLAB[int(m.group(2))]}.jpg", h)
vnd=lambda n:f"{n:,}".replace(',','.')+'đ'
pct=round((1-H['price']/H['priceOld'])*100)

TITLE_KEYS = {"ca-gai-diep-ha-chau": "cà gai leo, xạ đen, giảo cổ lam", "nam-vuong": "ba kích, nhục thung dung, nấm ngọc cẩu",
              "xau-ho-tim-tam-sen": "lạc tiên, đinh lăng, hoa cúc vàng", "ngay-dau-ve": "ích mẫu, ngải cứu, gừng, táo đỏ",
              "la-oi-mix-la-sen": "giảo cổ lam, gạo lứt", "duong-tam-an": "lạc tiên, tâm sen, đinh lăng", "duong-nhan": "hoa hồng, kỷ tử, táo đỏ"}
def ptitle(p):
    k = TITLE_KEYS.get(p['slug'].replace('tra-', '').replace('.html', ''))
    return f"{p['name']} chính hãng QHUB HERBAL" + (f" – {k}" if k else "")
def header():
    return '''<header class="site-header" id="top">
  <div class="wrap">
    <a class="brand" href="./" aria-label="QHUB Commerce — trang chủ">
      <img src="/logo-qhub-white.png" alt="" width="45" height="48">
      <span>QHUB<small>COMMERCE</small></span>
    </a>
    <nav class="nav" id="nav" aria-label="Điều hướng">
      <a href="qhub-herbal.html#san-pham">Bảy vị trà</a>
      <a href="/kien-thuc/">Kiến thức</a>
      <a href="qhub-herbal.html">QHUB HERBAL</a>
      <a href="./#lam-gi">QHUB Commerce làm gì</a>
      <a href="./#dat-lich">Hợp tác cùng QHUB</a>
    </nav>
    <a class="btn btn-primary btn-sm" href="#mua">Mua ngay</a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="nav" aria-label="Mở menu">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
  </div>
</header>'''

def meta_desc(p):
    tail=f" {vnd(H['price'])}/hộp, mua 2 tặng 1, freeship, nhận hàng mới trả tiền."
    head=f"{p['name']} chính hãng QHUB HERBAL: "
    first=re.split(r'(?<=[.!?])\s',p['desc'])[0].rstrip('.')
    room=165-len(tail)-len(head)
    if len(first)>room:
        first=first[:room].rsplit(' ',1)[0].rstrip(' ,:;')+'…'
    else:
        first+='.'
    return head+first[0].lower()+first[1:]+tail

HERBAL_BTN = {
    "dn": '      <a class="btn pd-herbal" href="https://qhubherbal.com/san-pham/duong-nhan/?utm_source=qhub.com.vn&amp;utm_medium=referral&amp;utm_campaign=trang-tra-cu" style="width:100%;margin:4px 0 12px;background:#fff;color:var(--forest);box-shadow:inset 0 0 0 2px var(--forest)">Đặt hàng trên web QHUB HERBAL →</a>\n',
}
import importlib.util as _ilu
_sp=_ilu.spec_from_file_location("qh_data", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_qhubherbal", "data.py")); _qd=_ilu.module_from_spec(_sp); _sp.loader.exec_module(_qd)
POWER=getattr(_qd,"POWER",{})
# Bỏ mọi phần tử class fl-on khi chương trình flash đã hết hạn
def strip_flon(s):
    n=0
    while True:
        m=re.search(r'<(\w+)\b[^>]*\bclass="[^"]*\bfl-on\b[^"]*"[^>]*>',s)
        if not m: return s,n
        tag=m.group(1); depth=1; pos=m.end()
        if tag in('img','source','br','input'): end=m.end()
        else:
            while depth:
                o=re.compile(r'<(/?)%s\b[^>]*>'%tag).search(s,pos)
                depth+= -1 if o.group(1) else 1; pos=o.end()
            end=pos
        ls=s.rfind('\n',0,m.start())+1
        if s[ls:m.start()].strip()=='' and s[end:end+1]=='\n': s=s[:ls]+s[end+1:]
        else: s=s[:m.start()]+s[end:]
        n+=1

def _dt_ended(F):
    import datetime as _dt
    return _dt.datetime.fromisoformat(F['end']) < _dt.datetime.now(_dt.timezone.utc)

def page(p):
    i=p['id']; url='https://qhub.com.vn/'+p['slug']
    base=p['slug'][:-5]
    gal=[(f'{base}-uu-dai.webp',f"{p['name']} — ưu đãi mua 2 tặng 1 khi đặt tại website",True),(f'{base}-cong-dung.webp',f"{p['name']} — công dụng từng vị thảo mộc",False)]+[(f'g-{i}-{k}.jpg',f"{p['name']} — {H['galleryLabels'][k]}",False) for k in range(1,6)]
    pw=POWER.get(base[4:])
    power_html=('' if not pw else f'''<section class="pd-sec pd-power">
  <div class="wrap">
    <h2>{e(pw[0])}</h2>
    <p class="sub">Từng vị trong túi {e(p['name'])} và công dụng của nó theo kinh nghiệm dân gian, quan niệm phương Đông.</p>
    <ul class="pd-check pd-power-list">'''+''.join(f'<li><b>{e(t)}</b>{e(d)}</li>' for _k,t,d in pw[1])+'''</ul>
    <p class="pd-note">Công dụng nêu trên là của từng vị thảo mộc theo kinh nghiệm dân gian và quan niệm phương Đông. Sản phẩm là trà thảo mộc túi lọc, không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh.</p>
  </div>
</section>

''')
    FLOFF=' class="fl-off"'
    thumbs=''.join(f'<button type="button"{FLOFF if "mua 2 tặng 1" in a.lower() else ""} data-src="{s}" data-alt="{e(a)}"aria-pressed="{"true" if n==0 else "false"}" aria-label="Xem ảnh: {e(a)}"><img src="{s}" alt="" loading="lazy" decoding="async"></button>' for n,(s,a,b) in enumerate(gal))
    # Ưu đãi sốc cuối năm: ảnh riêng từng vị, chỉ hiện khi products.js bật flash (main.js tự chọn ảnh này)
    FL=H.get('flash')
    # Chương trình đã kết thúc thì không in khối flash ra HTML (tránh giá cũ còn trong mã nguồn)
    import datetime as _dt
    if FL and _dt.datetime.fromisoformat(FL['end']) < _dt.datetime.now(_dt.timezone.utc): FL=None
    if FL: thumbs=f'<button type="button" class="fl-on" data-src="flash-{i}.jpg" data-alt="{e(p["name"])} – {FL["name"]} {vnd(FL["price"])}/hộp" aria-pressed="false" aria-label="Xem ảnh: {FL["name"]}"><img src="flash-{i}.jpg" alt="" loading="lazy" decoding="async"></button>'+thumbs
    ings=''.join((lambda m:f'<li><span>{e(m.group(1))}</span>'+(f'<b>{m.group(2)}</b>' if m.group(2) else '')+'</li>')(re.match(r'(.+?)(?: (\d+%))?$',x)) for x in p['ing'])
    ing_plain=', '.join(p['ing'])
    others=''.join(f'''<a class="mini" href="{o['slug']}" style="--pc:{o['color']};--pt:{o['tint']}"><span class="mi"><img src="g-{o['id']}-2.jpg" alt="" loading="lazy" decoding="async"></span><b>{e(o['name'])}</b><small>{e(o['tagline'])}</small></a>''' for o in P if o['id']!=i)
    ld={"@context":"https://schema.org","@type":"Product","name":p['name'],"sku":"QHH-"+i.upper(),"gtin13":GTIN[i],
        "image":['https://qhub.com.vn/'+g[0] for g in gal],"description":p['desc'],
        "brand":{"@type":"Brand","name":"QHUB HERBAL","logo":"https://qhub.com.vn/herbal-symbol-forest.png"},"category":"Trà thảo mộc túi lọc",
        "manufacturer":{"@type":"Organization","name":"CÔNG TY TNHH QHUB COMMERCE","url":"https://qhub.com.vn/"},
        "offers":{"@type":"Offer","url":url,"priceCurrency":"VND","price":str(H['price']),"availability":"https://schema.org/InStock","itemCondition":"https://schema.org/NewCondition",
                  "seller":{"@id":"https://qhub.com.vn/#organization"},
                  "shippingDetails":{"@type":"OfferShippingDetails","shippingRate":{"@type":"MonetaryAmount","value":"0","currency":"VND"},
                      "shippingDestination":{"@type":"DefinedRegion","addressCountry":"VN"},
                      "deliveryTime":{"@type":"ShippingDeliveryTime","handlingTime":{"@type":"QuantitativeValue","minValue":0,"maxValue":1,"unitCode":"DAY"},"transitTime":{"@type":"QuantitativeValue","minValue":2,"maxValue":5,"unitCode":"DAY"}}},
                  "hasMerchantReturnPolicy":{"@type":"MerchantReturnPolicy","applicableCountry":"VN","returnPolicyCategory":"https://schema.org/MerchantReturnFiniteReturnWindow","merchantReturnDays":7,"returnMethod":"https://schema.org/ReturnByMail","returnFees":"https://schema.org/ReturnFeesCustomerResponsibility","merchantReturnLink":"https://qhub.com.vn/chinh-sach.html#doi-tra"}}}
    ing_names=[re.sub(r'\s*\d+%','',x) for x in p['ing']]
    sweet=(" Vị ngọt nhẹ đến từ cỏ ngọt." if any('Cỏ ngọt' in x for x in ing_names) else "")
    faq=[
     (f"{p['name']} chính hãng giá bao nhiêu?", f"{vnd(H['price'])}/hộp 30 túi lọc (giá niêm yết {vnd(H['priceOld'])}). Đặt tại website được mua 2 tặng 1: trả {vnd(2*H['price'])} nhận 3 hộp, hộp tặng được chọn vị khác, miễn phí giao hàng. Trên TikTok Shop và Shopee là mua 3 tặng 1, giá theo giỏ hàng trên sàn."),
     (f"Trong túi {p['name']} có những gì?", f"{len(ing_names)} vị: {', '.join(x.lower() if j else x for j,x in enumerate(ing_names))}. Thành phần in đầy đủ trên hộp, theo hồ sơ tự công bố số {p['tcb']}."),
     (f"Pha {p['name']} thế nào cho ngon?", "Cho 1 túi lọc vào cốc, rót khoảng 200 ml nước sôi 95–100 °C, hãm 5 phút rồi thưởng thức khi còn ấm. Có thể hãm thêm nước lần hai nếu thích vị nhạt hơn."),
     (f"{p['name']} có thêm đường không?", "Không thêm đường."+sweet+" Mỗi túi lọc 3 g, hộp 30 túi, khối lượng tịnh 90 g."),
     (f"Ai không nên dùng {p['name']}?", p['note']+" Sản phẩm là thực phẩm, không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh."),
     (f"Làm sao biết {p['name']} là hàng chính hãng?", f"Hộp chính hãng in logo QHUB HERBAL, tên CÔNG TY TNHH QHUB COMMERCE, số tự công bố {p['tcb']}, mã vạch {GTIN[i]}, số lô, NSX và HSD dưới đáy hộp. Nên mua tại qhubherbal.com, qhub.com.vn hoặc gian hàng chính thức QHUB HERBAL trên TikTok Shop, Shopee; cần kiểm tra thì gọi hoặc nhắn Zalo 0856 510 113."),
     ("Giao hàng và đổi trả thế nào?", "Miễn phí giao hàng toàn quốc, nhận hàng 2–5 ngày, được kiểm hàng rồi mới thanh toán (COD). Đổi trả trong 7 ngày khi lỗi sản xuất, hộp móp méo, giao sai, hoặc đổi ý nếu hộp còn nguyên seal."),
    ]
    faq_ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
    faq_html=''.join(f'<details class="pd-q"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in faq)
    crumbs={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"QHUB Commerce","item":"https://qhub.com.vn/"},
        {"@type":"ListItem","position":2,"name":"QHUB HERBAL","item":"https://qhub.com.vn/qhub-herbal.html"},
        {"@type":"ListItem","position":3,"name":p['name'],"item":url}]}
    story=''.join(f'<p>{e(s)}</p>' for s in STORY[i])
    return f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(ptitle(p))}</title>
<meta name="description" content="{e(meta_desc(p))}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="product">
<meta property="og:title" content="{e(ptitle(p))}">
<meta property="og:description" content="{e(p['tagline'])} {vnd(H['price'])}/hộp (giá gốc {vnd(H['priceOld'])}), mua 2 tặng 1.">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="QHUB Commerce">
<meta property="og:image" content="https://qhub.com.vn/g-{i}-1.jpg">
<meta name="theme-color" content="{p['color']}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon-96x96.png" type="image/png" sizes="96x96">
<link rel="icon" href="/favicon-192x192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css?v={V}">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(crumbs,ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq_ld,ensure_ascii=False)}</script>
</head>
<body class="h-body pd" style="--pc:{p['color']};--pt:{p['tint']}">
<a class="skip" href="#main">Bỏ qua tới nội dung</a>

{header()}

<main id="main">
<div class="wrap pd-crumb"><nav aria-label="Đường dẫn"><a href="./">QHUB Commerce</a><span aria-hidden="true">/</span><a href="qhub-herbal.html">QHUB HERBAL</a><span aria-hidden="true">/</span><span aria-current="page">{e(p['short'])}</span></nav></div>

<section class="pd-top" id="mua">
  <div class="wrap">
    <div class="pd-gallery">
      <div class="pd-main"><img src="{base}-uu-dai.webp" alt="{e(p['name'])} — ưu đãi mua 2 tặng 1 khi đặt tại website" width="900" height="900" fetchpriority="high"></div>
      <div class="pd-thumbs">{thumbs}</div>
    </div>
    <div class="pd-info">
      <p class="tag">{e(p['tagline'])}</p>
      <h1>{e(p['name'])}</h1>
      <p class="lead">{e(p['desc'])}</p>
      <div class="pd-price fl-off"><span class="now">{vnd(H['price'])}</span><span class="old">{vnd(H['priceOld'])}</span><span class="off">-{pct}%</span><span class="unit">/ hộp 30 túi lọc · Giá đã gồm thuế (nếu có), miễn phí giao hàng</span></div>
{'' if not FL else f'''      <div class="pd-flash fl-on"><b>⚡ {FL['name'] if FL else ''} {FL['dates'] if FL else ''}</b> · còn <span data-cd>vài ngày</span><br>Tất cả các vị {vnd(FL['price']) if FL else ''}/hộp · Mua 2 hộp miễn phí giao hàng · Mua 3 tặng 1 · Đơn 1 hộp phí giao hàng {vnd(FL['shipFee']) if FL else ''}</div>'''}
{'' if not FL else f'''      <div class="pd-price fl-on"><span class="now">{vnd(FL['price']) if FL else ''}</span><span class="old">{vnd(FL['ref']) if FL else ''}</span><span class="off">-{round((1-FL['price']/FL['ref'])*100) if FL else 0}%</span><span class="unit">/ hộp 30 túi lọc · Giá đã gồm thuế (nếu có), freeship từ {FL['freeShipMin'] if FL else 2} hộp</span></div>'''}
{'' if not FL else f'''      <div class="pd-deal fl-on"><b>Mua 3 tặng 1</b><span>Cứ 3 hộp được tặng thêm 1 hộp. Hộp tặng được chọn vị khác.</span></div>'''}
      <div class="pd-deal fl-off"><b>Mua 2 tặng 1</b><span>Cứ 2 hộp được tặng thêm 1 hộp. Hộp tặng được chọn vị khác.</span></div>
      <div class="pd-buy">
        <div class="qty" role="group" aria-label="Số hộp"><button type="button" id="pd-minus" aria-label="Bớt 1 hộp">−</button><input id="pd-qty" type="number" min="1" max="99" value="2" inputmode="numeric" aria-label="Số hộp mua"><button type="button" id="pd-plus" aria-label="Thêm 1 hộp">+</button></div>
        <button class="btn btn-forest" type="button" data-buy="{i}" data-qty="#pd-qty">Đặt mua</button>
      </div>
      <p class="pd-calc" id="pd-calc" aria-live="polite"></p>
{HERBAL_BTN.get(i,'')}      <a class="pd-zalo" href="https://zalo.me/0856510113" target="_blank" rel="noopener">Hoặc nhắn Zalo 0856 510 113 để được tư vấn</a>
      <dl class="pd-facts">
        <div><dt>Giao hàng</dt><dd><span class="fl-off">Miễn phí toàn quốc</span><span class="fl-on">Freeship từ 2 hộp</span></dd></div>
        <div><dt>Thanh toán</dt><dd>Khi nhận hàng</dd></div>
        <div><dt>Đổi trả</dt><dd>Trong 7 ngày</dd></div>
      </dl>
    </div>
  </div>
</section>

<section class="pd-sec pd-inside">
  <div class="wrap pd-two">
    <div>
      <h2>Bên trong một túi trà</h2>
      <p class="sub">{len(p['ing'])} nguyên liệu thảo mộc. {"Thành phần và tỷ lệ được ghi rõ trên hộp." if any('%' in x for x in p['ing']) else "Thành phần được ghi rõ trên hộp."}</p>
      <ul class="pd-ing">{ings}</ul>
    </div>
    <figure class="pd-fig"><img src="g-{i}-2.jpg" alt="Thành phần {e(p['name'])}" loading="lazy" decoding="async" width="1080" height="1080"></figure>
  </div>
</section>

<section class="pd-sec pd-story">
  <div class="wrap pd-two rev">
    <figure class="pd-fig"><img src="g-{i}-3.jpg" alt="Lý do nên chọn {e(p['name'])}" loading="lazy" decoding="async" width="1080" height="1080"></figure>
    <div>
      <h2>{e(p['tagline'])}</h2>
      {story}
      <p class="pd-fit"><b>Phù hợp với</b>{e(p['fit'])}</p>
    </div>
  </div>
</section>

<section class="pd-sec pd-brew">
  <div class="wrap">
    <h2>Cách pha</h2>
    <ol class="pd-steps">
      <li><b>1 túi lọc</b><span>Cho vào cốc</span></li>
      <li><b>200 ml nước sôi</b><span>Ở 95–100 °C</span></li>
      <li><b>Hãm 5 phút</b><span>Cho trà ngấm đều</span></li>
      <li><b>Thưởng thức</b><span>Ngon nhất khi còn ấm</span></li>
    </ol>
  </div>
</section>

<section class="pd-sec pd-spec-wrap">
  <div class="wrap pd-two top">
    <div>
      <h2>Thông tin sản phẩm</h2>
      <dl class="pd-spec">
        <div><dt>Tên sản phẩm</dt><dd>{e(p['name'])}</dd></div>
        <div><dt>Loại</dt><dd>Trà thảo mộc túi lọc</dd></div>
        <div><dt>Thành phần</dt><dd>{e(ing_plain)}</dd></div>
        <div><dt>Quy cách</dt><dd>Hộp 30 gói × 3 g, khối lượng tịnh 90 g</dd></div>
        <div><dt>Cách dùng</dt><dd>Hãm 1 túi lọc với 200 ml nước sôi 95–100 °C trong 5 phút</dd></div>
        <div><dt>Bảo quản</dt><dd>Nơi khô ráo, thoáng mát, tránh ánh nắng trực tiếp</dd></div>
        <div><dt>Hạn sử dụng</dt><dd>24 tháng kể từ ngày sản xuất. Số lô, NSX, HSD in dưới đáy hộp</dd></div>
        <div><dt>Số tự công bố</dt><dd>{e(p['tcb'])}</dd></div>
        <div><dt>Xuất xứ</dt><dd>Việt Nam</dd></div>
        <div><dt>Thương hiệu</dt><dd>QHUB HERBAL — CÔNG TY TNHH QHUB COMMERCE</dd></div>
      </dl>
    </div>
    <aside class="pd-side">
      <div class="pd-note"><h3>Lưu ý khi dùng</h3><p>{e(p['note'])}</p><p class="dis">Sản phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh.</p></div>
      <div class="pd-promise">
        <h3>QHUB HERBAL cam kết</h3>
        <ul>
          <li><b>Chính hãng</b>Đúng bao bì, đúng thành phần in trên nhãn</li>
          <li><b>Miễn phí giao hàng toàn quốc</b>Thanh toán khi nhận hàng, được kiểm hàng trước khi trả tiền</li>
          <li><b>Hạn dùng rõ ràng</b>Số lô, ngày sản xuất, hạn dùng in dưới đáy hộp</li>
          <li><b>Đóng gói cẩn thận</b>Hộp cứng, chèn kỹ trước khi giao</li>
          <li><b>Đổi trả trong 7 ngày</b>Khi lỗi sản xuất, hộp móp méo, giao sai, hoặc khi đổi ý nếu hộp còn nguyên seal. <a href="chinh-sach.html#doi-tra">Xem chính sách</a></li>
          <li><b>Tư vấn tận tình</b>Giải đáp cách dùng trước và sau khi mua</li>
        </ul>
      </div>
    </aside>
  </div>
</section>

{power_html}<section class="pd-sec pd-auth">
  <div class="wrap pd-two top">
    <div>
      <h2>Nhận biết {e(p['name'])} chính hãng</h2>
      <p class="sub">Hộp trà QHUB HERBAL chính hãng có đủ những dấu hiệu dưới đây.</p>
      <ul class="pd-check">
        <li><b>Logo QHUB HERBAL</b>và tên CÔNG TY TNHH QHUB COMMERCE trên hộp</li>
        <li><b>Số tự công bố {e(p['tcb'])}</b>in trên nhãn</li>
        <li><b>Mã vạch {GTIN[i]}</b>quét ra đúng tên sản phẩm</li>
        <li><b>Số lô, NSX, HSD</b>in dưới đáy hộp, hạn dùng 24 tháng</li>
        <li><b>Hộp 30 gói × 3 g</b>khối lượng tịnh 90 g, seal nguyên vẹn</li>
      </ul>
    </div>
    <div>
      <h2>Mua chính hãng ở đâu</h2>
      <ul class="pd-check">
        <li><b>Website</b>qhubherbal.com hoặc ngay trên trang này – mua 2 tặng 1</li>
        <li><b>TikTok Shop, Shopee</b>gian hàng chính thức QHUB HERBAL – mua 3 tặng 1</li>
        <li><b>Zalo / Hotline 0856 510 113</b>đặt hàng, kiểm tra hộp trà bạn đang có</li>
      </ul>
    </div>
  </div>
</section>

<section class="pd-sec pd-faq">
  <div class="wrap">
    <h2>Câu hỏi thường gặp về {e(p['name'])}</h2>
    <div class="pd-qs">{faq_html}</div>
  </div>
</section>

<section class="pd-sec pd-more-wrap">
  <div class="wrap">
    <div class="pd-more-head"><h2>Các vị khác của QHUB HERBAL</h2><a class="link-forest" href="qhub-herbal.html#san-pham">Xem cả bảy vị</a></div>
    <div class="pd-more">{others}</div>
  </div>
</section>
</main>

{tail}<script src="products.js?v={V}"></script>
<script src="main.js?v={V}"></script>
</body>
</html>
'''
for p in P:
    _html=fix_imgs(page(p))
    if not H.get('flash') or _dt_ended(H['flash']): _html=strip_flon(_html)[0]
    open(f"{SITE}/{p['slug']}",'w',encoding='utf-8').write(_html)
    print('wrote',p['slug'])
