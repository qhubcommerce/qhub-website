/* QHUB HERBAL – site.js (không phụ thuộc thư viện) */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var fmt = function (n) { return n.toLocaleString('vi-VN') + 'đ'; };

  // Menu mobile
  var burger = $('.hdr__burger'), nav = $('#nav');
  if (burger) burger.addEventListener('click', function () {
    var open = nav.classList.toggle('is-open');
    burger.setAttribute('aria-expanded', open);
  });
  $$('#nav a').forEach(function (a) { a.addEventListener('click', function () { nav.classList.remove('is-open'); burger && burger.setAttribute('aria-expanded', false); }); });

  // Lọc sản phẩm theo nhu cầu
  $$('.chip').forEach(function (c) {
    c.addEventListener('click', function () {
      var f = c.getAttribute('data-filter');
      $$('.chip').forEach(function (x) { x.classList.toggle('is-on', x === c); x.setAttribute('aria-selected', x === c); });
      $$('#pgrid .card').forEach(function (card) { card.hidden = !(f === 'all' || card.getAttribute('data-cat') === f); });
    });
  });

  // Thư viện ảnh trang sản phẩm
  var main = $('#pdMain'), stage = $('#pdStage');
  $$('.pd__thumbs button').forEach(function (b) {
    b.addEventListener('click', function () {
      main.src = b.getAttribute('data-src');
      if (stage) stage.classList.toggle('is-photo', !!b.getAttribute('data-photo'));
      $$('.pd__thumbs button').forEach(function (x) { x.classList.toggle('is-on', x === b); });
    });
  });

  // Lọc bài viết (hỗ trợ ?c=thao-moc)
  function pfilter(f) {
    $$('[data-pfilter]').forEach(function (x) { var on = x.getAttribute('data-pfilter') === f; x.classList.toggle('is-on', on); x.setAttribute('aria-selected', on); });
    $$('#postgrid .post').forEach(function (p) { p.hidden = !(f === 'all' || p.getAttribute('data-cat') === f); });
  }
  $$('[data-pfilter]').forEach(function (c) { c.addEventListener('click', function () { pfilter(c.getAttribute('data-pfilter')); }); });
  var qc = (location.search.match(/[?&]c=([\w-]+)/) || [])[1];
  if (qc && location.pathname === '/kien-thuc/') location.replace('/kien-thuc/chu-de/' + qc + '/');

  // Lightbox ảnh
  var lb = $('#lb');
  if (lb) {
    $$('[data-lb]').forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); $('img', lb).src = a.getAttribute('href'); lb.classList.add('is-on'); });
    });
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.tagName === 'BUTTON') lb.classList.remove('is-on'); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') lb.classList.remove('is-on'); });
  }

  // Thanh mua dính khi cuộn qua khung giá
  var sb = $('#stickyBuy'), bb = $('#buybox'), od = $('#dat-hang');
  if (sb && bb && 'IntersectionObserver' in window) {
    var past = false, inOrder = false;
    var upd = function () { sb.classList.toggle('is-on', past && !inOrder); };
    new IntersectionObserver(function (es) { past = !es[0].isIntersecting && es[0].boundingClientRect.top < 0; upd(); }).observe(bb);
    if (od) new IntersectionObserver(function (es) { inOrder = es[0].isIntersecting; upd(); }).observe(od);
  }

  function initOrder() {
  // ===== Form đặt hàng =====
  var form = $('#oform');
  if (!form) return null;
  var items = $$('.pick__item', form);

  function recalc() {
    var n = 0, kinds = 0;
    items.forEach(function (it) {
      var cb = $('input[type=checkbox]', it), q = $('.qty__n', it);
      if (cb.checked) { kinds++; n += Math.max(1, parseInt(q.value, 10) || 1); }
    });
    var g = gifts(n), ship = shipFee(n), tot = n * QH.price + ship;
    $('#osum').textContent = fmt(tot);
    $('#ocount').textContent = n ? ('Nhận ' + (n + g) + ' hộp' + (g ? ' (tặng ' + g + ')' : '') + ' · tiết kiệm ' + fmt(n * (QH.list - QH.price) + g * QH.list)) : 'Chưa chọn sản phẩm';
    var B = QH.buy || 2, r = n % B, need = r ? B - r : 0;
    var hint = $('#ohint');
    if (hint) { hint.hidden = !r; hint.textContent = 'Thêm ' + need + ' hộp nữa (loại nào cũng được) để được TẶNG ' + (g ? 'thêm ' : '') + '1 hộp bạn tự chọn.'; }
    // Thanh tiến độ quà tặng (đúng theo số hộp đã chọn, không đếm ngược, không số ảo)
    var gp = $('#ogprog', form);
    if (gp) {
      var odd = !!r, msg;
      if (!n) msg = 'Chọn ' + B + ' hộp bất kỳ để được TẶNG 1 hộp' + (QH.fsq > 1 ? ' · từ ' + QH.fsq + ' hộp freeship' : '');
      else if (odd) msg = (ship ? 'Thêm 1 hộp là FREESHIP · ' : '') + 'Thêm ' + need + ' hộp nữa là được TẶNG ' + (g ? 'thêm ' : '') + '1 hộp';
      else msg = 'Đã mở quà: TẶNG ' + g + ' hộp tự chọn – nhận ' + (n + g) + ' hộp' + (QH.fsq > 1 ? ' · freeship' : '');
      $('#ogmsg', form).textContent = msg;
      $('#ogbar', form).style.width = (!n ? 0 : odd ? Math.round(r / B * 100) : 100) + '%';
      $('#ogadd', form).hidden = !odd;
      var was = gp.classList.contains('is-won');
      gp.classList.toggle('is-won', n > 0 && !odd);
      if (!was && n > 0 && !odd) { gp.classList.remove('pop'); void gp.offsetWidth; gp.classList.add('pop'); }
    }
    var ol = $('#olines', form);
    if (ol) {
      var li = [];
      items.forEach(function (it) { var cb = $('input[type=checkbox]', it); if (cb.checked) li.push(cb.value + ' × ' + Math.max(1, parseInt($('.qty__n', it).value, 10) || 1)); });
      ol.innerHTML = '';
      li.forEach(function (t) { var e = document.createElement('li'); e.textContent = t; ol.appendChild(e); });
      if (g) { var e2 = document.createElement('li'); e2.className = 'is-gift'; e2.textContent = 'Quà tặng: ' + g + ' hộp (0đ)'; ol.appendChild(e2); }
      if (li.length) { var e3 = document.createElement('li'); e3.className = 'is-ship' + (ship ? ' is-fee' : ''); e3.textContent = 'Phí giao hàng: ' + (ship ? fmt(ship) + ' (mua thêm 1 hộp là freeship)' : 'miễn phí'); ol.appendChild(e3); }
    }
    // nút đặt hàng hiện luôn số tiền cần trả
    var ob = $('#osubmit', form);
    if (ob && !ob.disabled) { var lb = n ? 'Đặt hàng · ' + fmt(tot) : 'Đặt hàng ngay'; ob.setAttribute('data-label', lb); ob.textContent = lb; }
    renderGifts(g);
  }
  function gifts(n) { return Math.floor(n / (QH.buy || 2)) * (QH.get || 1); }
  function shipFee(n) { return n > 0 && n < (QH.fsq || 1) ? (QH.ship || 0) : 0; }
  var gbox = $('#ogift', form), glist = $('#ogiftl', form), gtpl = $('#ogiftt', form);
  function firstPicked() { var c = $('.pick__item input[type=checkbox]:checked', form); return c ? c.value : null; }
  function renderGifts(g) {
    if (!gbox) return;
    gbox.hidden = !g; $('#ogiftn', form).textContent = g;
    var cur = $$('select', glist);
    while (cur.length > g) { glist.removeChild(cur.pop()); }
    while (cur.length < g) {
      var sel = gtpl.content.firstElementChild.cloneNode(true);
      var fp = firstPicked(); if (fp) sel.value = fp;
      glist.appendChild(sel); cur.push(sel);
    }
  }
  function giftLine() {
    if (!glist) return '';
    var c = {}; $$('select', glist).forEach(function (s) { c[s.value] = (c[s.value] || 0) + 1; });
    return Object.keys(c).map(function (k) { return k + ' x ' + c[k]; }).join(', ');
  }
  items.forEach(function (it) {
    var q = $('.qty__n', it);
    $$('.qty__b', it).forEach(function (b) {
      b.addEventListener('click', function (e) {
        e.preventDefault(); e.stopPropagation();
        q.value = Math.min(99, Math.max(1, (parseInt(q.value, 10) || 1) + parseInt(b.getAttribute('data-d'), 10)));
        recalc();
      });
    });
    q.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); q.focus(); });
    q.addEventListener('input', recalc);
    $('input[type=checkbox]', it).addEventListener('change', function () { $('[data-err=sp]', form).hidden = true; recalc(); });
  });

  var addb = $('#ogadd', form);
  if (addb) addb.addEventListener('click', function () {
    var on = $$('.pick__item', form).filter(function (it) { return $('input[type=checkbox]', it).checked; });
    var it = on[on.length - 1]; if (!it) return;
    var q = $('.qty__n', it); q.value = Math.min(99, (parseInt(q.value, 10) || 1) + 1); recalc();
  });

  function select(slugs, qty, exact) {
    slugs.forEach(function (s) {
      var cb = $('input[data-slug="' + s + '"]', form);
      if (cb) { cb.checked = true; if (qty) { var q = $('.qty__n', cb.closest('.pick__item')); if (q) q.value = exact ? qty : Math.max(parseInt(q.value, 10) || 1, qty); } }
    });
    recalc();
  }
  $$('[data-order]').forEach(function (a) {
    a.addEventListener('click', function () { select(a.getAttribute('data-order').split(','), parseInt(a.getAttribute('data-qty') || '0', 10), a.hasAttribute('data-set')); });
  });
  recalc();
  window.QHselect = select;

  // Nguồn truy cập (UTM, trang đầu tiên)
  try {
    var qs = location.search;
    if (qs.indexOf('utm_') > -1 && !sessionStorage.getItem('qh_src')) sessionStorage.setItem('qh_src', qs.slice(1));
    if (!sessionStorage.getItem('qh_land')) sessionStorage.setItem('qh_land', location.pathname + ' | ref: ' + (document.referrer || 'trực tiếp'));
  } catch (e) {}

  ['ten', 'sdt'].forEach(function (k) { var f = form.elements[k]; if (f) f.addEventListener('input', function () { var el = $('[data-err=' + k + ']', form); if (el && !el.hidden) { el.hidden = true; f.classList.remove('is-bad'); } }); });
  function showErr(name, show) { var el = $('[data-err=' + name + ']', form); if (el) el.hidden = !show; var f = form.elements[name]; if (f && f.classList) f.classList.toggle('is-bad', show); }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var ten = form.ten.value.trim(), sdt = form.sdt.value.replace(/[\s.\-()]/g, ''), dc = form.diachi.value.trim();
    if (sdt.indexOf('+84') === 0) sdt = '0' + sdt.slice(3);
    var lines = [], n = 0;
    items.forEach(function (it) {
      var cb = $('input[type=checkbox]', it);
      if (cb.checked) { var q = Math.max(1, parseInt($('.qty__n', it).value, 10) || 1); n += q; lines.push(cb.value + ' x ' + q); }
    });
    var ok = true;
    showErr('sp', !lines.length); if (!lines.length) ok = false;
    showErr('ten', ten.length < 2); if (ten.length < 2) ok = false;
    var badPhone = !/^0\d{9}$/.test(sdt); showErr('sdt', badPhone); if (badPhone) ok = false;
    if (form.dongy) { var agree = form.dongy.checked; showErr('dongy', !agree); if (!agree) ok = false; }
    if (!ok) { var first = $('.oform__err:not([hidden])', form); first && first.scrollIntoView({ behavior: 'smooth', block: 'center' }); return; }
    if (form.website.value) return; // chặn bot

    var btn = $('#osubmit'), fail = $('#ofail'), BTN = btn.getAttribute('data-label') || btn.textContent;
    btn.setAttribute('data-label', BTN);
    fail.hidden = true; btn.disabled = true; btn.textContent = 'Đang gửi đơn…';
    var src = ''; try { src = (sessionStorage.getItem('qh_land') || '') + (sessionStorage.getItem('qh_src') ? ' | ' + sessionStorage.getItem('qh_src') : ''); } catch (x) {}
    var sdtFmt = sdt.slice(0, 4) + ' ' + sdt.slice(4, 7) + ' ' + sdt.slice(7);
    var gl = giftLine(), gn = gifts(n), sf = shipFee(n), tot = n * QH.price + sf;
    var tag = QH.end ? 'ƯU ĐÃI SỐC ' + fmt(QH.price) + '/hộp, mua ' + QH.buy + ' tặng ' + QH.get : 'mua ' + QH.buy + ' tặng ' + QH.get;
    var data = { ten: ten, sdt: sdtFmt, diachi: dc || '(Chưa ghi – QHUB hỏi khi gọi xác nhận)', sp: lines.join('; ') + (gl ? ' | TẶNG (' + tag + '): ' + gl : (QH.end ? ' | ' + tag : '')), tong: n + ' hộp – ' + (sf ? fmt(n * QH.price) + ' + ship ' + fmt(sf) + ' = ' + fmt(tot) : fmt(tot) + ' (freeship)') + (gn ? ' (+ tặng ' + gn + ' hộp)' : ''), nguon: location.pathname + (src ? ' | ' + src : '') };
    var body = new URLSearchParams();
    Object.keys(QH.fields).forEach(function (k) { if (data[k] !== undefined) body.append(QH.fields[k], data[k]); });

    if (!QH.formAction) { btn.disabled = false; btn.textContent = BTN; fail.hidden = false; return; }
    var done = false;
    var timer = setTimeout(function () { if (!done) { done = true; btn.disabled = false; btn.textContent = BTN; fail.hidden = false; } }, 15000);
    fetch(QH.formAction, { method: 'POST', mode: 'no-cors', body: body })
      .then(function () {
        if (done) return; done = true; clearTimeout(timer);
        try { sessionStorage.setItem('qh_last', JSON.stringify({ ten: ten, sp: gl ? lines.concat(['Quà tặng: ' + gl]) : lines, tong: data.tong })); } catch (x) {}
        if (window.gtag) { var its = lines.map(function (l) { var m = l.match(/^(.*) x (\d+)$/); return { item_name: m ? m[1] : l, quantity: m ? +m[2] : 1, price: QH.price }; }); gtag('event', 'generate_lead', { currency: 'VND', value: tot }); gtag('event', 'purchase', { transaction_id: 'W' + Date.now(), currency: 'VND', value: tot, shipping: sf, items: its }); }
        location.href = '/cam-on/';
      })
      .catch(function () { if (done) return; done = true; clearTimeout(timer); btn.disabled = false; btn.textContent = BTN; fail.hidden = false; });
  });
  }
  var slot = $('#order-slot');
  if (slot) {
    var pre = slot.getAttribute('data-pre');
    fetch('/assets/order.html?v=' + (QH.v || '')).then(function (r) { return r.text(); }).then(function (h) {
      var t = document.createElement('div'); t.innerHTML = h; var sec = t.firstElementChild; slot.parentNode.replaceChild(sec, slot);
      initOrder(); if (pre && window.QHselect) window.QHselect([pre]);
      if (location.hash === '#dat-hang') sec.scrollIntoView();
    }).catch(function () {});
  } else initOrder();
})();

// ===== Ẩn nút treo khi đang ở form đặt hàng =====
(function () {
  var f = document.querySelector('.fpromo'); if (!f || !('IntersectionObserver' in window)) return;
  var inOrder = false, top = true;
  var upd = function () { f.classList.toggle('is-hide', inOrder || top); };
  var onS = function () { top = window.scrollY < 500; upd(); }; window.addEventListener('scroll', onS, { passive: true }); onS();
  var watch = function () { var od = document.getElementById('dat-hang'); if (!od) return;
    new IntersectionObserver(function (es) { inOrder = es[0].isIntersecting; upd(); }, { threshold: 0.15 }).observe(od.closest('section') || od); };
  watch(); setTimeout(watch, 2500);
})();

// ===== Slider kiến thức tự lướt 5 giây =====
(function () {
  document.querySelectorAll('.ks').forEach(function (ks) {
    var tr = ks.querySelector('.ks__track'), ms = parseInt(ks.getAttribute('data-auto') || '5000', 10), paused = false, timer;
    var bar = document.createElement('div'); bar.className = 'ks__bar'; bar.innerHTML = '<i></i>'; ks.parentNode.insertBefore(bar, ks.nextSibling);
    var bi = bar.firstChild;
    function step(dir) {
      var card = tr.querySelector('.post'); if (!card) return;
      var w = card.getBoundingClientRect().width + parseFloat(getComputedStyle(tr).columnGap || 24);
      var max = tr.scrollWidth - tr.clientWidth - 4;
      if (dir > 0 && tr.scrollLeft >= max) tr.scrollTo({ left: 0 }); else if (dir < 0 && tr.scrollLeft <= 4) tr.scrollTo({ left: max }); else tr.scrollBy({ left: dir * w });
    }
    function restart() { clearInterval(timer); bi.classList.remove('run'); void bi.offsetWidth; if (!paused) { bi.classList.add('run'); timer = setInterval(function () { step(1); bi.classList.remove('run'); void bi.offsetWidth; bi.classList.add('run'); }, ms); } }
    ks.querySelector('.ks__next').addEventListener('click', function () { step(1); restart(); });
    ks.querySelector('.ks__prev').addEventListener('click', function () { step(-1); restart(); });
    ['mouseenter', 'focusin', 'touchstart'].forEach(function (ev) { ks.addEventListener(ev, function () { paused = true; restart(); }, { passive: true }); });
    ['mouseleave', 'focusout'].forEach(function (ev) { ks.addEventListener(ev, function () { paused = false; restart(); }); });
    ks.addEventListener('touchend', function () { setTimeout(function () { paused = false; restart(); }, 6000); }, { passive: true });
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) paused = true;
    restart();
  });
})();

// ===== Video YouTube (tự phát không tiếng khi cuộn tới) =====
(function () {
  document.querySelectorAll('.vbox[data-yt]').forEach(function (v) {
    var id = v.getAttribute('data-yt');
    function play(sound) { if (v.querySelector('iframe')) return; var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&mute=' + (sound ? 0 : 1) + '&loop=1&playlist=' + id + '&playsinline=1&rel=0&modestbranding=1';
      f.allow = 'autoplay; encrypted-media; picture-in-picture'; f.allowFullscreen = true; f.title = 'Video vùng nguyên liệu QHUB HERBAL'; v.appendChild(f); }
    v.querySelector('.vbox__play').addEventListener('click', function () { play(true); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es, o) { if (es[0].isIntersecting) { play(false); o.disconnect(); } }, { threshold: 0.5 }).observe(v);
  });
})();

// ===== Đồng hồ đếm ngược Ưu đãi sốc (QH.end) – thời gian thật đến hạn chót, không giả lập =====
(function () {
  if (!window.QH || !(QH.end || QH.cdEnd)) return;
  var end = new Date(QH.end || QH.cdEnd).getTime(); if (isNaN(end)) return;
  var one = document.querySelectorAll('[data-cd]'), many = document.querySelectorAll('[data-cdx]');
  if (!one.length && !many.length) return;
  var p2 = function (x) { return (x < 10 ? '0' : '') + x; };
  function tick() {
    var t = Math.max(0, Math.floor((end - Date.now()) / 1000));
    var d = Math.floor(t / 86400), h = Math.floor(t % 86400 / 3600), m = Math.floor(t % 3600 / 60), s = t % 60;
    var txt = t ? (d ? d + ' ngày ' : '') + p2(h) + ':' + p2(m) + ':' + p2(s) : 'đã kết thúc';
    for (var i = 0; i < one.length; i++) one[i].textContent = txt;
    for (var j = 0; j < many.length; j++) {
      var u = many[j].querySelectorAll('[data-u]'), v = { d: d, h: h, m: m, s: s };
      for (var k = 0; k < u.length; k++) u[k].textContent = p2(v[u[k].getAttribute('data-u')]);
    }
    if (t) setTimeout(tick, 1000 - Date.now() % 1000);
  }
  tick();
})();
