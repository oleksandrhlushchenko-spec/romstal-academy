"""Вигляд слайдів «як в уроці 1»: фото обладнання, схеми з рухом, плитки плану, крупний текст.

deck_lib.page(..., look=...) викликає apply() для всіх слайдів уроку, тож звичайні слайди (картки, таблиці, кроки)
отримують новий вигляд без змін у build.py. Схеми малюємо функціями svg/pipe/I/IC нижче, анімації технологій — tech.py.

Масштаб тексту кожного слайда (щоб він заповнював екран) лежить у fit.json, його рахує source/fit.mjs у браузері.
"""
import base64, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, 'img')
SIZE = {k: tuple(v) for k, v in json.load(open(os.path.join(IMG, 'sizes.json'))).items()}
SVG0 = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
GRAD = ('<linearGradient id="g-blue" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#45c0f5"/><stop offset="1" stop-color="#1a7fbf"/></linearGradient>'
        '<linearGradient id="g-tank" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ff6f59"/><stop offset="1" stop-color="#2f8fd6"/></linearGradient>')


def T(u, e=None):
    return u if e is None else '<span class="l-uk">%s</span><span class="l-en">%s</span>' % (u, e)


def TS(u, e=None):
    return u if e is None else '<tspan class="l-uk">%s</tspan><tspan class="l-en">%s</tspan>' % (u, e)


# ---------------------------------------------------------------- фото з common/img, у колоді кожне один раз
def I(n, x, y, w=None, h=None, op=''):
    """фото в svg за шириною або висотою"""
    W, H = SIZE[n]
    k = w / W if w else h / H
    return '<use class="im" href="#i-%s" transform="translate(%.1f %.1f) scale(%.4f)" %s/>' % (n, x, y, k, op)


def IC(n, cx, cy, w, h, op=''):
    """фото в svg, вписане в w × h з центром cx, cy"""
    W, H = SIZE[n]
    k = min(w / W, h / H)
    return I(n, cx - W * k / 2, cy - H * k / 2, w=W * k, op=op)


def P(n, style='', cls=''):
    """фото окремим елементом HTML"""
    return '<svg class="pi %s" viewBox="0 0 %d %d" style="%s"><use href="#i-%s"/></svg>' % ((cls,) + SIZE[n] + (style, n))


def sprite(html):
    o = ''
    for n in sorted(set(re.findall(r'href="#i-([\w-]+)"', html))):
        with open(os.path.join(IMG, n + '.webp'), 'rb') as f:
            o += '<image id="i-%s" width="%d" height="%d" href="data:image/webp;base64,%s"/>\n' % ((n,) + SIZE[n] + (base64.b64encode(f.read()).decode(),))
    return SVG0 + o + GRAD + '</defs></svg>\n'


# ---------------------------------------------------------------- схеми
def tx(x, y, t, cls='', a='', **st):
    t = t if isinstance(t, tuple) else (t,)
    s = ';'.join('%s:%s' % (k.replace('_', '-'), v) for k, v in st.items())
    return '<text x="%s" y="%s"%s%s%s>%s</text>' % (x, y, ' class="%s"' % cls if cls else '', ' text-anchor="%s"' % a if a else '', ' style="%s"' % s if s else '', TS(*t))


def pipe(d, c='liq', rev=False):
    """труба з рухомими точками: liq gas hot warm mid cold"""
    return '<path class="tb %s" d="%s"/><path class="fl %s%s" d="%s"/>' % (c, d, c, ' rv' if rev else '', d)


def dot(x, y, r=9, c='#ed1d24'):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="#0c2140" stroke-width="3"/>' % (x, y, r, c)


def room(x, y, w, h, ex=''):
    return '<rect class="room" x="%s" y="%s" width="%s" height="%s" rx="18" %s/>' % (x, y, w, h, ex)


def pill(x, y, t, c='#1d8fd0', w=None, fg='#fff', size=20):
    """підпис у капсулі з центром x, y"""
    w = w or 34 + max(len(re.sub('<[^>]+>|&#?\\w+;', '·', s)) for s in (t if isinstance(t, tuple) else (t,))) * size * .62
    return '<rect x="%.0f" y="%d" width="%.0f" height="%d" rx="%d" fill="%s"/>' % (x - w / 2, y - size, w, size * 2, size, c) + tx(x, y + size * .36, t, '', 'middle', fill=fg, font_size='%dpx' % size, font_weight=700)


def air(x, y, w=120, n=9, warm=False, up=False):
    return '<g class="air%s%s">%s</g>' % (' w' if warm else '', ' up' if up else '', ''.join(
        '<circle cx="%.0f" cy="%d" r="3.4" style="animation-delay:-%.2fs"/>' % (x + w * ((j * .7549 + .3) % 1), y, (j * .5698 % 1) * 2.4) for j in range(n)))


def pump(x, y, r=20):
    return '<circle cx="%s" cy="%s" r="%s" fill="#0c2140" stroke="#fff" stroke-width="4"/><path d="M%s %s l%s %s l-%s %s z" fill="#fff"/>' % (x, y, r, x - r * .4, y - r * .5, r, r * .5, r, r * .5)


def valve(x, y, c='#f2a04e', v=False):
    return ('<g transform="translate(%s %s)%s"><path d="M-22 -15 L22 15 V-15 L-22 15 Z" fill="#0c2140" stroke="%s" stroke-width="4" stroke-linejoin="round"/></g>'
            % (x, y, ' rotate(90)' if v else '', c))


def fins(x, y, w, h, step=20, c='rgba(169,199,230,.5)'):
    return '<path d="%s" stroke="%s" stroke-width="3"/>' % (''.join('M%d %dV%d' % (a, y, y + h) for a in range(int(x), int(x + w) + 1, step)), c)


def coil(x, y, w, h):
    """теплообмінник"""
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="14" fill="#14294a" stroke="#a9c7e6" stroke-width="3"/>' % (x, y, w, h) + (
        fins(x + 18, y + 12, w - 36, h - 24) if w > h else '<path d="%s" stroke="rgba(169,199,230,.5)" stroke-width="3"/>' % ''.join('M%d %dh%d' % (x + 12, a, w - 24) for a in range(int(y + 18), int(y + h - 10), 20)))


def svg(w, h, body, cls='', style=''):
    return '<svg class="d %s" viewBox="0 0 %d %d" style="%s">%s</svg>' % (cls, w, h, style, body)


# ---------------------------------------------------------------- готові слайди
def agenda(sl, pics):
    """план уроку плитками: хвилини, фото, тема і смуга часу"""
    it = re.findall(r'<div class="ag( qa| pause)?[^"]*"[^>]*><em>(\d+)\'</em>(<span class="l-uk">.*?</span><span class="l-en">.*?</span>)</div>', sl)
    if not it:
        return sl
    n = len(it)
    cols = 5 if n in (9, 10) else 3 if n in (5, 6) else 4
    h = 246
    o = ''
    for i, (c, m, t) in enumerate(it):
        ph = ''.join(P(x) for x in (pics[i].split() if i < len(pics) and pics[i] else []))
        o += '<div class="tile%s" style="height:%dpx"><em>%s<small>\'</small></em><div class="pic">%s</div><b>%s</b></div>' % (c, h, m, ph, t)
    bar = ''.join('<i class="%s" style="flex:%s">%s\'</i>' % (c.strip(), m, m) for c, m, t in it)
    note = re.search(r'<p class="note.*?</p>', sl, re.S)
    head = sl[:sl.index('<div class="agenda')]
    return head + '<div class="tbar a">%s</div><div class="agt a" style="grid-template-columns:repeat(%d,1fr)">%s</div>%s</section>' % (bar, cols, o, note.group() if note else '')


def lineup(sl, names):
    if not names:
        return sl
    k = sl.rindex('</section>')
    return (sl[:k] + '<div class="lineup a">%s</div>' % ''.join(P(n, 'height:%dpx' % h) for n, h in names) + '</section>').replace('divider', 'divider lnx', 1)


def apply(slides, cfg, fit):
    """cfg: pics — фото плиток плану, line — ряд фото на останніх слайдах [(назва, висота)]"""
    out = []
    for i, s in enumerate(slides):
        head = re.match(r'<section class="slide ([^"]*)"', s)
        c = head.group(1)
        if 'tkx' in c.split() or 'raw' in c.split():
            out.append(s)
            continue
        if 'class="agenda' in s:
            s = agenda(s, cfg.get('pics', ()))
        if 'divider' in c and i >= len(slides) - 2:
            s = lineup(s, cfg.get('line') if i == len(slides) - 2 else None)
        s = s.replace('<section class="slide ', '<section class="slide nv ', 1)
        k = fit.get(str(i + 1))
        m = re.search(r'<h2.*?</h2>', s, re.S)
        if m and k and k != 1:
            e = s.rindex('</section>')
            s = s[:m.end()] + '<div class="fit" style="zoom:%s">' % k + s[m.end():e] + '</div>' + s[e:]
        out.append(s)
    return out
