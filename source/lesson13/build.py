#!/usr/bin/env python3
"""Урок 12 · Великі чилери Midea: тепловий насос-чилер Aqua thermal Super MH-SU 50–140 кВт (Alex 2026-12-15: лише Super, MC-SU прибрано).
Запуск: python3 build.py [out.html]
Джерела: UA-брошура Midea Aqua thermal Super MH-SU50–140 2026-07 V4 (Drive 1JBul16ngsWdQPWZkgyoBhgGJ51o58LKJ, src/*.pdf) + PDC Super EN.
Анімації Romstal Clima (assets/anim-*.js): evi, ch16, chbms (ті самі, що на сторінці aqua-super.html).
Генератор і стиль з уроку 7 (lesson0–11 css), додатки в lesson13.css. Попередня версія з MC-SU: git історії немає, див. пам’ять проєкту."""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, 'assets')
ANIM_UK = open(os.path.join(A, 'anim-uk.js')).read()
ANIM_EN = open(os.path.join(A, 'anim-en.js')).read()
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lesson13-midea-chillers.html')


def b64(path, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())


LOGO = b64('/mnt/project-files/brand/romstal-logo.png', 'image/png')
FONT = open(os.path.join(A, 'font.css')).read()
IMG = {os.path.splitext(f)[0]: b64(os.path.join(HERE, 'img', f), 'image/webp') for f in os.listdir(os.path.join(HERE, 'img')) if f.endswith('.webp')}


def T(uk, en):
    return '<span class="l-uk">%s</span><span class="l-en">%s</span>' % (uk, en)


def TS(uk, en):
    return '<tspan class="l-uk">%s</tspan><tspan class="l-en">%s</tspan>' % (uk, en)


def DOC(k, uk, en_, mh=600, extra=''):
    """a figure cut from the Midea documentation (img/doc_*.webp), with a short source line"""
    return '<div class="docimg a" %s><img src="%s" style="max-height:%dpx"><span>%s</span></div>' % (extra, IMG[k], mh, T(uk, en_))


def tag(uk, en, cls=''):
    return '<div class="a"><span class="tag %s">%s</span></div>' % (cls, T(uk, en))


def h2(uk, en):
    return '<h2 class="a">%s</h2>' % T(uk, en)


def note(uk, en):
    return '<p class="note a">%s</p>' % T(uk, en)


def en(x):
    x = re.sub(r'(\d),(\d)', r'\1.\2', x)
    for a, b in ((' кВт', ' kW'), ('кВт', 'kW'), (' мм', ' mm'), (' м³/год', ' m³/h'), (' м³', ' m³'), (' м', ' m'), (' кг', ' kg'),
                 (' Па', ' Pa'), (' Вт', ' W'), (' год', ' h'), ('до ', 'to '), ('від ', 'from '), (' В', ' V'), (' А', ' A'), (' см³', ' cm³')):
        x = x.replace(a, b)
    return x


def U(x):
    return x if en(x) == x else T(x, en(x))


def cell(c):
    """str / (uk, en); a leading '!' marks a highlighted cell, '+' a 'good' cell, '-' a 'bad' cell"""
    cls = ''
    if isinstance(c, str) and c and c[0] in '!+-' and len(c) > 1 and not (c[0] == '-' and c[1].isdigit()):
        cls, c = {'!': 'hl', '+': 'okc', '-': 'noc'}[c[0]], c[1:]
    elif isinstance(c, tuple) and c[0] and c[0][0] in '!+-' and len(c[0]) > 1 and not (c[0][0] == '-' and c[0][1].isdigit()):
        cls, c = {'!': 'hl', '+': 'okc', '-': 'noc'}[c[0][0]], (c[0][1:], c[1][1:] if c[1][:1] == c[0][0] else c[1])
    return cls, (T(*c) if isinstance(c, tuple) else U(c))


def table(head, rows, cls=''):
    h = ''.join('<th>%s</th>' % cell(c)[1] for c in head)
    body = ''
    for r in rows:
        body += '<tr>' + ''.join('<td class="%s">%s</td>' % cell(c) for c in r) + '</tr>'
    return '<table class="a %s"><tr>%s</tr>%s</table>' % (cls, h, body)


def card(h_uk, h_en, items, cls=''):
    li = ''.join('<li>%s</li>' % T(a, b) for a, b in items)
    return '<div class="card %s"><h3>%s</h3><ul>%s</ul></div>' % (cls, T(h_uk, h_en), li)


def badge(num, uk, en_):
    return '<div class="bdg"><b>%s</b><small>%s</small></div>' % (U(num), T(uk, en_))


def kpi(val, uk, en_, cls=''):
    return '<div class="k %s"><b>%s</b><span>%s</span></div>' % (cls, T(*val) if isinstance(val, tuple) else U(val), T(uk, en_))


def warn(uk, en_):
    return '<div class="warn a"><b>!</b><p>%s</p></div>' % T(uk, en_)


def fmt(v, d=1):
    return ('%.*f' % (d, v)).replace('.', ',')


slides = []


def S(html, cls=''):
    slides.append('<section class="slide %s">%s</section>' % (cls, html))




SEC = {
    'in': ('Вступ', 'Introduction'),
    'su': ('Aqua thermal Super', 'Aqua thermal Super'),
    'des': ('Проєктування', 'Design'),
    'fin': ('Практика', 'Practice'),
}


def st(k, extra=None):
    u, e = SEC[k]
    if extra:
        u, e = u + ' · ' + extra[0], e + ' · ' + extra[1]
    return tag(u, e)


def img(k, h, extra=''):
    return '<img src="%s" style="max-height:%dpx;max-width:100%%;object-fit:contain;display:block;margin:0 auto" %s>' % (IMG[k], h, extra)


# ================================================================ data: Super (UA brochure V4 2026-07-20)
# model, heat A7W65 (kW, COP), A7W55, A7W45, A7W35, SCOP55, SCOP35, cool A35W7 (kW, EER), A35W18, sound power, sound 1 m, dims, kg, DN, air m3/h
SU = [
    ('MH-SU50-RN8L', (49.9, 2.51), (49.8, 3.20), (49.6, 4.05), (49.5, 4.73), 3.40, 4.50, (50.25, 3.48), (50.4, 5.28), 80, 64, '2000×1770×960', 440, 'DN50', 22000),
    ('MH-SU65-RN8L', (60, 2.30), (64, 3.00), (65, 3.55), (64, 4.20), 3.40, 4.50, (57, 3.00), (76, 3.75), 80, 64, '2000×1770×960', 440, 'DN50', 22000),
    ('MH-SU75-RN8L', (61, 2.28), (66, 2.98), (75, 3.40), (77, 3.90), 3.40, 4.50, (70, 2.61), (86, 3.72), 86, 69, '2000×1770×960', 440, 'DN50', 28500),
    ('MH-SU110-RN8L', (100, 2.33), (106, 3.00), (110, 3.68), (112, 4.15), 3.25, 4.25, (100, 3.05), (128, 3.80), 80, 64, '2220×2300×1135', 670, 'DN65', 32500),
    ('MH-SU140-RN8L', (110, 2.20), (126, 2.56), (140, 3.13), (142, 3.72), 3.25, 4.25, (130, 2.60), (138, 3.80), 92, 73, '2220×2300×1135', 670, 'DN65', 50000),
]

# ================================================================ data: Super M versions (UA brochure V4): model, A7W35 kW/COP, A7W55 kW/COP, A35W7 kW/EER, LwA, kg
SUM = [
    ('MH-SU50M-RN8L', (50, 4.40), (50, 3.15), (50, 3.30), 83, '475'),
    ('MH-SU65M-RN8L', (64.65, 3.95), (64.15, 2.96), (56.68, 2.86), 83, '475'),
    ('MH-SU75M-RN8L', (77.7, 3.59), (66.15, 2.94), (69.29, 2.45), 89, '475'),
    ('MH-SU110M-RN8L', (113.14, 3.97), (106.32, 2.97), (99.33, 2.91), 83, '746'),
    ('MH-SU140M-RN8L', (142.94, 3.53), (126.37, 2.51), (129.29, 2.49), 93, '746'),
]
# ================================================================ worked example: 500 kW heating, A7, water 45 / 55 °C
LOAD = 500
def su(m):
    return [x for x in SU if x[0] == m][0]
S110, S140 = su('MH-SU110-RN8L'), su('MH-SU140-RN8L')
N = 5
QH45 = N * S110[3][0]                       # 550
QH55 = N * S110[2][0]                       # 530
PIN45 = N * 29.90                           # 149.5
QC7 = N * S110[7][0]                        # 500
FLOW = QH45 / (4.187 * 5) * 3.6
FMOD = FLOW / N
QN1 = (N - 1) * S110[3][0]                  # 440


def f1(v):
    return fmt(v, 1) if v != int(v) else str(int(v))


def anim(sec, extra, k, u, e):
    S('%s%s<div class="ascheme a" data-anim-inline="%s"></div>' % (st(sec, extra), h2(u, e), k), 'tech')


def pill(x, y, t, cls, w=220):
    return '<g class="pill %s"><rect x="%d" y="%d" width="%d" height="40" rx="20"/><text x="%d" y="%d">%s</text></g>' % (cls, x - w // 2, y - 20, w, x, y + 8, t)


# ================================================================ SVG: Super principle, 3 modes (heating / DHW / cooling), cycles 12 s
def hp_svg():
    SUP, RET, RETB = 'M360 232 H600', 'M600 600 H440 V392 H360', 'M950 520 V600 H600'
    TOBUF, TODHW, DHWR = 'M600 232 H900', 'M600 232 V330', 'M600 540 V600'
    SEC, SECR = 'M1000 262 H1670', 'M1670 470 H1000'
    o = ['<svg class="hxs hps" viewBox="0 70 1700 560" xmlns="http://www.w3.org/2000/svg">']
    # base (inactive) pipes
    for d in (SUP, RET, RETB, TOBUF, TODHW, DHWR, SEC, SECR):
        o.append('<path d="%s" class="pq t-off"/>' % d)
    for x in (1180, 1380, 1580):
        o.append('<path d="M%d 262 V320 M%d 410 V470" class="pq sm t-off"/>' % (x, x))
    # buffer tank, DHW tank, valve, pump, terminals
    o.append('<rect x="900" y="190" width="100" height="330" rx="40" class="tank2"/><text x="950" y="350" class="tsm">%s</text><text x="950" y="376" class="tsm">%s</text>' % (TS('буфер', 'buffer'), TS('', '')))
    o.append('<rect x="540" y="330" width="120" height="210" rx="36" class="tank2"/>')
    o.append('<path d="M575 380 h50 l-50 22 h50 l-50 22 h50 l-50 22 h50" class="coil"/>')
    o.append('<text x="600" y="500" class="tsm">%s</text>' % TS('бак ГВП', 'DHW tank'))
    o.append('<g class="vlv3"><path d="M584 216 L616 216 L600 232 Z"/><path d="M584 248 L616 248 L600 232 Z"/><path d="M616 216 L616 248 L600 232 Z"/></g>')
    o.append('<text x="600" y="196" class="tsm">%s</text>' % TS('3-ходовий клапан', '3-way valve'))
    o.append('<circle cx="1070" cy="262" r="24" class="pmp"/><path d="M1059 251 L1085 262 L1059 273 Z" class="pmpa"/>')
    names = [('фанкойли', 'fan coils'), ('AHU', 'AHU'), ('тепла підлога', 'underfloor')]
    for i, x in enumerate((1180, 1380, 1580)):
        o.append('<rect x="%d" y="320" width="184" height="90" rx="12" class="term"/><text x="%d" y="372" class="tt">%s</text>' % (x - 92, x, TS(*names[i])))
    # mode overlays
    modes = [
        ('m1', 't-hot', 't-mid', [SUP, TOBUF], [RETB, RET], True, TS('тепло з повітря, навіть при −25 °C', 'heat from the air, even at −25 °C'), pill(760, 140, TS('подача 25…65 °C', 'supply 25…65 °C'), 't-hot', 280)),
        ('m2', 't-hot', 't-mid', [SUP, TODHW], [DHWR, RET], False, TS('тепло з повітря → бак ГВП', 'heat from the air → DHW tank'), pill(760, 140, TS('ГВП 30…62 °C, з ТЕНом 70 °C', 'DHW 30…62 °C, 70 °C with heater'), 't-hot', 420)),
        ('m3', 't-cold', 't-mid', [SUP, TOBUF], [RETB, RET], True, TS('тепло конденсації → в повітря', 'condensing heat → to the air'), pill(760, 140, TS('подача 7 °C (0…20 °C)', 'supply 7 °C (0…20 °C)'), 't-cold', 300)),
    ]
    for cls, sc, rc, sp, rp, sec, air, pl in modes:
        g = ['<g class="mm %s">' % cls]
        for d in sp:
            g.append('<path d="%s" class="pq %s"/><path d="%s" class="flw"/>' % (d, sc, d))
        for d in rp:
            g.append('<path d="%s" class="pq %s"/><path d="%s" class="flw"/>' % (d, rc, d))
        if sec:
            g.append('<path d="%s" class="pq %s"/><path d="%s" class="flw"/><path d="%s" class="pq %s"/><path d="%s" class="flw"/>' % (SEC, sc, SEC, SECR, rc, SECR))
            for x in (1180, 1380, 1580):
                g.append('<path d="M%d 262 V320" class="pq sm %s"/><path d="M%d 410 V470" class="pq sm %s"/>' % (x, sc, x, rc))
            g.append('<circle cx="1070" cy="262" r="24" class="pmp"/><path d="M1059 251 L1085 262 L1059 273 Z" class="pmpa"/>')
        g.append('<text x="40" y="130" class="hlb %s" style="text-anchor:start">%s</text>' % (sc, air))
        g.append(pl)
        g.append('</g>')
        o.append(''.join(g))
    o.append('<image href="%s" x="20" y="120" width="390" height="420" preserveAspectRatio="xMidYMid meet"/>' % IMG['sup_l'])
    o.append('<text x="215" y="520" class="ut">Aqua thermal Super</text>')
    o.append('</svg>')
    return ''.join(o)


# ================================================================ SVG: hydraulic scheme of a 4-module plant (general practice)
def hyd_svg():
    o = ['<svg class="hxs hys" viewBox="0 0 1720 560" xmlns="http://www.w3.org/2000/svg">']
    xs = (130, 420, 710, 1000)
    RH, SH = 330, 262          # return header y, supply header y
    for i, x in enumerate(xs):
        o.append('<rect x="%d" y="30" width="230" height="110" rx="14" class="odu"/><text x="%d" y="94" class="ut dk">Super №%d</text>' % (x, x + 115, i + 1))
        xi, xo = x + 60, x + 170      # inlet (return), outlet (supply)
        o.append('<path d="M%d %d V140" class="pq t-mid sm"/>' % (xi, RH))
        o.append('<path d="M%d 140 V%d" class="pq t-cold sm"/>' % (xo, SH))
        o.append('<path d="M%d %d V140" class="flw fsm"/><path d="M%d 140 V%d" class="flw fsm"/>' % (xi, RH, xo, SH))
        # filter on the inlet, valves on both
        o.append('<path d="M%d 186 l-16 26 h32 Z" class="flt"/>' % xi)
        o.append('<path d="M%d 232 l-14 -9 v18 Z M%d 232 l14 -9 v18 Z" class="vlv"/>' % (xi - 14, xi + 14) if False else '')
        o.append('<g class="vlv"><path d="M%d 160 l-12 -8 v16 Z"/><path d="M%d 160 l12 -8 v16 Z"/></g>' % (xi, xi))
        o.append('<g class="vlv"><path d="M%d 160 l-12 -8 v16 Z"/><path d="M%d 160 l12 -8 v16 Z"/></g>' % (xo, xo))
    # supply header: from module 1 outlet to the right, to the buffer tank
    sh = 'M300 %d H1330' % SH
    o.append('<path d="%s" class="pq t-cold"/><path d="%s" class="flw"/>' % (sh, sh))
    # return header fed from the LEFT end (reverse return)
    rh = 'M80 %d H1060' % RH
    o.append('<path d="%s" class="pq t-mid"/><path d="%s" class="flw"/>' % (rh, rh))
    # buffer tank
    o.append('<rect x="1330" y="200" width="100" height="230" rx="40" class="tank2"/><text x="1380" y="322" class="tsm">%s</text>' % TS('бак', 'tank'))
    o.append('<path d="M1380 200 V176" class="pq t-cold sm"/><circle cx="1380" cy="168" r="10" class="av"/><text x="1380" y="150" class="tsm">%s</text>' % TS('повітровідвідник', 'air vent'))
    # secondary circuit to terminals
    s2 = 'M1430 240 H1580'
    o.append('<path d="%s" class="pq t-cold"/><path d="%s" class="flw"/>' % (s2, s2))
    o.append('<circle cx="1505" cy="240" r="24" class="pmp"/><path d="M1494 229 L1520 240 L1494 251 Z" class="pmpa"/><text x="1505" y="205" class="tsm">%s</text>' % TS('насос 2', 'pump 2'))
    o.append('<rect x="1580" y="210" width="120" height="200" rx="14" class="term"/><text x="1640" y="300" class="tt">%s</text><text x="1640" y="330" class="tt s">%s</text>' % (TS('спожи-', 'termi-'), TS('вачі', 'nals')))
    # return from terminals to the left end of the return header + tank return
    r2 = 'M1640 410 V500 H80 V%d' % RH
    o.append('<path d="%s" class="pq t-mid"/><path d="%s" class="flw"/>' % (r2, r2))
    o.append('<path d="M1380 430 V500" class="pq t-mid sm"/>')
    # primary pump (built into M versions) + expansion tank + strainer on the common return
    o.append('<circle cx="80" cy="430" r="24" class="pmp"/><path d="M69 441 L80 415 L91 441 Z" class="pmpa"/>')
    o.append('<text x="30" y="548" class="tsm l">%s</text>' % TS('насос 1 (у M-версії — вбудований)', 'pump 1 (built into M versions)'))
    o.append('<ellipse cx="200" cy="440" rx="34" ry="22" class="exp"/><path d="M200 462 V500" class="pq t-mid sm"/><text x="200" y="404" class="tsm">%s</text>' % TS('розшир. бак', 'exp. tank'))
    o.append(pill(1200, SH + 34, TS('подача', 'supply'), 't-cold', 160))
    o.append(pill(560, RH + 36, TS('зворотна', 'return'), 't-mid', 170))
    o.append(pill(1000, 535, TS('зворотна лінія заходить з протилежного кінця (Тіхельман)', 'the return enters from the opposite end (reverse return)'), 't-warn', 860))
    o.append('</svg>')
    return ''.join(o)


# ================================================================ 1 Title
S('''
<div class="title-grid">
 <div>
  %s
  <h1 class="a" style="margin-top:46px;font-size:84px">%s</h1>
  <p class="lead a" style="margin-top:28px">%s</p>
  <div class="bdgs a" style="margin-top:38px">%s%s%s%s</div>
 </div>
 <div class="hero a">%s</div>
</div>''' % (tag('Урок 12 · Для проєктувальників', 'Lesson 12 · For design engineers', 'grad'),
             T('Великі чилери <span class="c">Midea</span>', 'Large <span class="c">Midea</span> chillers'),
             T('Aqua thermal Super 50–140 кВт: інверторний тепловий насос-чилер на R32 для опалення, ГВП і охолодження. Лінійка, технології, каскад до 16 блоків, керування і проєктування водяного контуру',
               'Aqua thermal Super 50–140 kW: an R32 inverter heat pump chiller for heating, DHW and cooling. Range, technology, cascades of up to 16 units, controls and water-loop design'),
             badge('50–140', 'кВт один блок', 'kW per unit'), badge('2240', 'кВт до 16 блоків', 'kW, up to 16 units'),
             badge('65 °C', 'вода при −10 °C', 'water at −10 °C'), badge('−25 °C', 'обігрів', 'heating'),
             img('sup_l', 620)), 'title')

# ================================================================ 2 Agenda
agenda = [('5', 'Де Aqua thermal Super в лінійці Ромстал і як працює тепловий насос-чилер', 'Where Aqua thermal Super sits in the Romstal range and how a heat pump chiller works'),
          ('20', 'Super: моделі, гідромодуль, технології, каскад, вода до 65 °C, діапазони, керування', 'Super: models, hydro module, technology, cascade, water up to 65 °C, ranges, controls'),
          ('13', 'Проєктування: гідравліка, витрата, об’єм, розміщення', 'Design: hydraulics, flow, volume, siting'),
          ('7', 'Приклад підбору на 500 кВт опалення і чек-лист', 'A 500 kW heating selection example and checklist')]
ag = ''.join('<div class="ag"><em>%s\'</em>%s</div>' % (m, T(u, e)) for m, u, e in agenda)
S('%s%s<div class="agenda a">%s</div><div class="ag qa a" style="margin-top:22px;max-width:820px"><em>15\'</em>%s</div>%s' % (
    tag('План уроку · 1 год', 'Lesson plan · 1 h'), h2('Що розберемо сьогодні', 'What we will cover today'), ag, T('Запитання та тест', 'Q&A and test'),
    note('Цифри — з UA-брошури Midea Aqua thermal Super MH-SU50–140 (2026-07, V4) і PDC Super (EN). Анімації — з сайту Romstal Clima. Вибір «VRF чи чилер» — в уроці 8, тут не повторюємо.',
         'Figures come from the Midea Aqua thermal Super MH-SU50–140 UA brochure (2026-07, V4) and the Super PDC (EN). Animations come from the Romstal Clima site. Choosing between VRF and a chiller is lesson 8 and is not repeated here.')))

# ================================================================ 3 Place in the range
def lcard(k, h, name, kw, txt):
    return '<div class="card lc"><div class="lci">%s</div><h3>%s</h3><b class="lkw">%s</b><p>%s</p></div>' % (img(k, h), name, U(kw), T(*txt))


S('%s%s<div class="grid g3 a" style="gap:28px;align-items:stretch">%s%s%s</div>' % (
    st('in'), h2('Гідравлічні системи Midea у Ромстал: від котеджу до ТРЦ', 'Midea hydronic systems at Romstal: from a house to a mall'),
    lcard('arctic', 230, 'Arctic Split / Mono', 'до 16 кВт', ('Будинки і квартири: опалення, ГВП, охолодження. Уроки 9 і 11.', 'Houses and flats: heating, DHW, cooling. Lessons 9 and 11.')),
    lcard('marsl', 230, 'Mars 35 · Mars Large 50/70', '35–70 кВт', ('Малий комерційний сегмент, R290, каскади. Урок 10.', 'Small commercial, R290, cascades. Lesson 10.')),
    lcard('sup_l', 230, 'Aqua thermal Super', '50–140 кВт × 16', ('Офіси, ТРЦ, готелі, лікарні, виробництво, заміна котелень: до 2240 кВт в одній групі. Цей урок.', 'Offices, malls, hotels, hospitals, industry, boiler-room replacement: up to 2240 kW in one group. This lesson.'))) +
    note('Super — повністю інверторний тепловий насос-чилер повітря–вода на R32 з паровою інжекцією: опалення до 65 °C, ГВП до 62 °C (70 °C з ТЕНом у баку), охолодження води 0…20 °C.',
         'Super is a fully inverter R32 air-to-water heat pump chiller with vapour injection: heating up to 65 °C, DHW up to 62 °C (70 °C with a tank heater), chilled water 0…20 °C.'), 'fill')

# ================================================================ 4 Principle: 3 modes
steps4 = [('Опалення', 'Heating', 'вода 25…65 °C · повітря −25…43 °C', 'water 25…65 °C · air −25…43 °C', 'hot'),
          ('ГВП', 'DHW', '30…62 °C, з ТЕНом у баку 70 °C', '30…62 °C, 70 °C with a tank heater', 'hot'),
          ('Охолодження', 'Cooling', 'вода 0…20 °C · повітря −15…48 °C', 'water 0…20 °C · air −15…48 °C', 'cold')]
S('%s%s<div class="a card svgc">%s</div><div class="st13 a">%s</div>' % (
    st('in', ('принцип', 'principle')), h2('Три режими одного блока: опалення, ГВП, охолодження', 'One unit, three modes: heating, DHW, cooling'), hp_svg(),
    ''.join('<div class="s%d"><em>%d</em><h3>%s</h3><span class="%s">%s</span></div>' % (i + 1, i + 1, T(a, b), c, U(T(u, e))) for i, (a, b, u, e, c) in enumerate(steps4))), 'tech tech4')

# ================================================================ 5 Divider Super
S('<div class="center">%s<h1 class="a" style="margin-top:46px">%s</h1><p class="lead a" style="margin-top:28px">%s</p><div class="a" style="margin-top:40px;display:flex;gap:40px;justify-content:center">%s%s</div></div>' % (
    tag('Частина 1', 'Part 1', 'grad'), T('Aqua thermal <span class="c">Super</span>', 'Aqua thermal <span class="c">Super</span>'),
    T('Тепловий насос-чилер 50–140 кВт: вода до 65 °C при −10 °C, робота до −25 °C', 'A 50–140 kW heat pump chiller: water up to 65 °C at −10 °C, operation down to −25 °C'),
    img('sup_s', 250), img('sup_l2', 250)), 'divider')

# ================================================================ 6 Super range
rows = []
for r in SU:
    m, w65, w55, w45, w35, s55, s35, c7, c18, lw, lp, dim, kg, dn, air = r
    rows.append([m, U(f1(w35[0])), U(fmt(w35[1], 2)), U(f1(w55[0])), U(fmt(w55[1], 2)), U(f1(w65[0])), U(fmt(w65[1], 2)), U(fmt(s55, 2)), U(f1(c7[0])), U(fmt(c7[1], 2)), str(lw), dim, str(kg)])
S('%s%s%s<div class="split" style="grid-template-columns:1fr 1fr 1fr;gap:24px;margin-top:20px">%s%s%s</div>' % (
    st('su', ('лінійка', 'range')), h2('П’ять моделей: 50, 65, 75, 110 і 140 кВт', 'Five models: 50, 65, 75, 110 and 140 kW'),
    table([('Модель', 'Model'), ('A7W35, кВт', 'A7W35, kW'), 'COP', ('A7W55, кВт', 'A7W55, kW'), 'COP', ('A7W65, кВт', 'A7W65, kW'), 'COP', 'SCOP 55', ('A35W7, кВт', 'A35W7, kW'), 'EER', ('LwA, дБ', 'LwA, dB'), ('Ш×В×Г, мм', 'W×H×D, mm'), ('кг', 'kg')], rows, 'gl c sm nw'),
    kpi(('2 корпуси', '2 casings'), '50/65/75 кВт — 2000 × 960 мм, 440 кг; 110/140 кВт — 2220 × 1135 мм, 670 кг', '50/65/75 kW: 2000 × 960 mm, 440 kg; 110/140 kW: 2220 × 1135 mm, 670 kg'),
    kpi(('SCOP 4,25–4,50', 'SCOP 4.25–4.50'), 'сезонна ефективність при 35 °C; при 55 °C — 3,25–3,40', 'seasonal efficiency at 35 °C; 3.25–3.40 at 55 °C', 'sm'),
    kpi('380–415 В', 'живлення 3~50 Гц; вода DN50 (50–75 кВт) і DN65 (110–140 кВт)', '3~50 Hz supply; water DN50 (50–75 kW) and DN65 (110–140 kW)')) +
    note('Опалення при повітрі 7 °C і воді на виході 35 / 55 / 65 °C; охолодження при 35 °C і воді 7 °C. Заправка R32: 9 кг (50–75 кВт), 15,5 кг (110–140 кВт). ТО з боку води — пластинчастий, ЕРВ, вентилятори DC.',
         'Heating at 7 °C air and 35 / 55 / 65 °C leaving water; cooling at 35 °C and 7 °C water. R32 charge: 9 kg (50–75 kW), 15.5 kg (110–140 kW). Plate water-side HX, EEV, DC fans.'), 'fill')

# ================================================================ 7 Hydro module (M versions)
rows = [[m, U('%s / %s' % (f1(a[0]), fmt(a[1], 2))), U('%s / %s' % (f1(b[0]), fmt(b[1], 2))), U('%s / %s' % (f1(c[0]), fmt(c[1], 2))), str(lw), kg] for m, a, b, c, lw, kg in SUM]
S('''%s%s%s<div class="split" style="grid-template-columns:1.25fr .75fr;gap:34px;align-items:start;margin-top:22px"><div>%s</div><div>%s</div></div>''' % (
    st('su', ('гідромодуль', 'hydro module')), h2('Версія «M»: насос і бак уже всередині', 'The “M” version: pump and tank built in'),
    table([('Модель', 'Model'), ('A7W35, кВт / COP', 'A7W35, kW / COP'), ('A7W55, кВт / COP', 'A7W55, kW / COP'), ('A35W7, кВт / EER', 'A35W7, kW / EER'), ('LwA, дБ', 'LwA, dB'), ('кг', 'kg')], rows, 'gl c sm nw'),
    card('Що входить у гідромодуль (опція)', 'What the optional hydro module includes', [
        ('Інверторний насос, розширювальний бак, запобіжний клапан, повітровідвідник, реле протоку.', 'Inverter pump, expansion tank, safety valve, air vent, flow switch.'),
        ('Монтаж на об’єкті простіший: менше вузлів у котельні чи на даху.', 'Simpler site installation: fewer components in the plant room or on the roof.'),
        ('Насос усередині, тому його напір треба звірити з опором зовнішньої мережі (дані насоса — у документації Midea на M-версію).', 'With the pump inside, its head must be checked against the external network (pump data are in the Midea M-version documents).'),
        ('Насос трохи знижує COP/EER і додає 35–76 кг та 1–3 дБ(А) звукової потужності.', 'The pump slightly lowers COP/EER and adds 35–76 kg and 1–3 dB(A) of sound power.')], 'sm2'),
    '<div class="a card wbg2">%s<p class="cap">%s</p></div>' % (img('hydro', 260), T('Гідромодуль у корпусі Super (брошура Midea)', 'Hydro module inside the Super casing (Midea brochure)'))), 'fill')

# ================================================================ 8 EVI animation (Romstal Clima)
anim('su', ('EVI', 'EVI'), 'evi', 'Парова інжекція: 65 °C при −10 °C і обігрів до −25 °C', 'Vapour injection: 65 °C at −10 °C and heating down to −25 °C')

# ================================================================ 9 Technology
S('''%s%s<div class="split" style="grid-template-columns:.8fr 1.2fr;gap:34px;align-items:start"><div class="card">%s<h3 style="margin-top:14px">%s</h3><ul><li>%s</li></ul></div><div class="grid g2" style="gap:20px">%s%s%s%s</div></div>''' % (
    st('su', ('технології', 'technology')), h2('Повний DC-інвертор і надійність', 'Full DC inverter and reliability'),
    img('pcbcool', 260, 'class="wbg"'), T('Охолодження плати фреоном', 'Refrigerant-cooled PCB'),
    T('Мікроканальний радіатор охолоджує силову електроніку холодоагентом і знижує нагрів електроблока у важких умовах роботи.', 'A microchannel heat sink cools the power electronics with refrigerant and reduces electrical-box heating in severe conditions.'),
    card('Повністю DC', 'All DC', [('Інверторні компресор, вентилятор і насос: швидкий запуск, рідші пуски і зупинки, споживання точно під навантаження.', 'Inverter compressor, fan and pump: quick start-up, fewer starts and stops, consumption matched to the real load.')], 'sm2'),
    card('Захист', 'Protection', [('Багатоступеневий захист роботи, антикорозійний захист теплообмінника.', 'Multi-stage operating protection and anti-corrosion coil protection.')], 'sm2'),
    card('Комфорт', 'Comfort', [('Кілька тихих режимів; кліматичні криві автоматично коригують температуру води за погодою.', 'Several silent modes; climate curves adjust water temperature to the weather automatically.')], 'sm2'),
    card('Сервіс', 'Service', [('Оновлення програми через USB, без ноутбука і програматора.', 'Software update through USB, without a laptop or programmer.')], 'sm2')), 'fill')

# ================================================================ 10 Cascade animation (Romstal Clima ch16)
anim('su', ('каскад', 'cascade'), 'ch16', 'Каскад до 16 блоків: одна група, один пульт', 'Cascade of up to 16 units: one group, one controller')

# ================================================================ 11 Modularity facts
S('%s%s<div class="kp a" style="display:grid;grid-template-columns:repeat(3,1fr);gap:22px">%s%s%s</div><div class="grid g3 a" style="gap:22px;margin-top:22px">%s%s%s</div>' % (
    st('su', ('модульність', 'modularity')), h2('До 16 блоків у групі: до 2240 кВт', 'Up to 16 units in a group: up to 2240 kW'),
    kpi(('16 × 140 = 2240 кВт', '16 × 140 = 2240 kW'), 'тепла при A7W45 від однієї групи з одним пультом', 'of heat at A7W45 from one group with one controller', 'sm'),
    kpi(('16 пультів', '16 controllers'), 'в одній BMS по Modbus', 'in one BMS over Modbus'),
    kpi('256', 'блоків у диспетчеризації будівлі', 'units in the building BMS'),
    card('Почергова робота', 'Duty rotation', [('Блоки працюють по черзі з рівним напрацюванням — рівномірний знос.', 'Units take turns with equal running hours: even wear.')], 'sm2'),
    card('Резервування', 'Back-up', [('Блок вийшов з ладу — решта підхоплюють навантаження, система працює далі.', 'If a unit fails, the others take its load and the system keeps running.')], 'sm2'),
    card('Почергова відтайка', 'Alternate defrost', [('Блоки відтаюють не всі разом, тому температура подачі в групі майже не просідає.', 'Units do not defrost all at once, so the group supply temperature barely dips.')], 'sm2')) +
    note('Групове керування до 16 блоків одним пультом, до 16 пультів і 256 блоків у BMS — за брошурою Midea Super 2026-07.',
         'Group control of up to 16 units with one controller, up to 16 controllers and 256 units in a BMS: Midea Super brochure 2026-07.'), 'fill')

# ================================================================ 12 Super capacity vs water temperature (real data)
def bars(m):
    r = su(m)
    pts = [('35', r[4]), ('45', r[3]), ('55', r[2]), ('65', r[1])]
    mx = max(p[1][1] for p in pts)
    return '<div class="abw a4">' + ''.join('<div class="ab"><b>%s</b><i style="--h:%d%%"></i><em>W%s</em><small>%s</small></div>' % (U('COP ' + fmt(v[1], 2)), round(v[1] / mx * 92), t, U(f1(v[0]) + ' кВт')) for t, v in pts) + '</div>'


S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:44px;align-items:start"><div class="card">%s%s</div><div class="card">%s%s</div></div>%s''' % (
    st('su', ('вода до 65 °C', 'water up to 65 °C')), h2('Гарячіша вода: потужність тримається, COP падає', 'Hotter water: capacity holds, COP falls'),
    '<h3>MH-SU140-RN8L · %s</h3>' % T('повітря 7 °C', 'air 7 °C'), bars('MH-SU140-RN8L'),
    '<h3>MH-SU65-RN8L · %s</h3>' % T('повітря 7 °C', 'air 7 °C'), bars('MH-SU65-RN8L'),
    note('Дані брошури Midea: обігрів при A7 і воді на виході 35 / 45 / 55 / 65 °C. Висота стовпця — COP, під ним — теплопродуктивність. Від W35 до W65 COP падає приблизно в 1,7–1,8 раза: низькотемпературні опалювальні прилади дають найбільшу економію.',
         'Midea brochure data: heating at A7 with leaving water 35 / 45 / 55 / 65 °C. Bar height is COP, capacity is below it. From W35 to W65 COP falls about 1.7–1.8 times: low-temperature emitters save the most.')), 'fill')

# ================================================================ 13 Operating ranges
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:34px;align-items:start"><div>%s%s</div><div>%s%s</div></div>''' % (
    st('su', ('діапазони', 'ranges')), h2('Робочі діапазони Super', 'Super operating ranges'),
    table(['', ('Повітря', 'Air'), ('Вода на виході', 'Leaving water')],
          [[('Охолодження', 'Cooling'), '−15…48 °C', '0…20 °C'], [('Опалення', 'Heating'), '!−25…43 °C', '!25…65 °C'], [('ГВП', 'DHW'), '−20…43 °C', ('30…62 °C; до 70 °C з ТЕНом у баку', '30…62 °C; up to 70 °C with a tank heater')]], 'gl c sm'),
    note('ТЕН у баку ГВП постачається на місці (не входить у комплект Midea).', 'The DHW tank heater is field-supplied (not in the Midea scope).'),
    card('Що це дає проєкту', 'What it means for the project', [
        ('65 °C при −10 °C зовні: Super може живити радіатори котельні, що замінюється, без заміни приладів.', '65 °C at −10 °C outdoors: Super can feed the radiators of a replaced boiler room without changing emitters.'),
        ('Робота в обігріві до −25 °C покриває розрахункові температури більшості міст України; потужність при морозі беріть з таблиць Midea, а не з номіналу A7.', 'Heating down to −25 °C covers design temperatures of most Ukrainian cities; take frost capacity from Midea tables, not from the A7 rating.')], 'sm2'),
    warn('Вода нижче 5 °C в охолодженні — лише з антифризом (гліколем). З гліколем падають продуктивність і витрата — перераховуйте насос і ТО.',
         'Leaving water below 5 °C in cooling needs antifreeze (glycol). Glycol lowers capacity and flow: recheck the pump and HX.')), 'fill')

# ================================================================ 14 BMS animation (Romstal Clima chbms)
anim('su', ('керування', 'controls'), 'chbms', 'Modbus BMS: до 16 пультів і 256 блоків', 'Modbus BMS: up to 16 controllers and 256 units')

# ================================================================ 15 Divider design
S('<div class="center">%s<h1 class="a" style="margin-top:46px">%s</h1><p class="lead a" style="margin-top:28px">%s</p></div>' % (
    tag('Частина 2', 'Part 2', 'grad'), T('Проєктування <span class="c">водяного контуру</span>', 'Designing <span class="c">the water loop</span>'),
    T('Гідравліка, витрата, об’єм системи, розміщення на даху чи майданчику', 'Hydraulics, flow, system volume, siting on a roof or a pad')), 'divider')

# ================================================================ 16 Hydraulic scheme
S('%s%s<div class="a card svgc">%s</div><div class="grid g4 a" style="gap:18px;margin-top:16px">%s%s%s%s</div>' % (
    st('des', ('гідравліка', 'hydraulics')), h2('Типова схема групи блоків', 'Typical layout of a unit group'), hyd_svg(),
    card('Паралельно', 'In parallel', [('Блоки на спільних колекторах; зворотну лінію підводять з протилежного кінця — витрата між блоками рівна.', 'Units on common headers; the return enters from the opposite end so flow is equal.')], 'sm2'),
    card('На кожному блоці', 'At each unit', [('Запірна арматура на вході і виході, фільтр на вході, гнучкі вставки від вібрації.', 'Isolation valves in and out, an inlet strainer, flexible connectors against vibration.')], 'sm2'),
    card('Бак і два контури', 'Tank and two loops', [('Буферний бак розв’язує контур теплових насосів і споживачів: відтайка і мала витрата не зривають роботу.', 'A buffer tank decouples the heat pump loop from terminals: defrost and low flow do not upset operation.')], 'sm2'),
    card('Безпека', 'Safety', [('Реле протоку, розширювальний бак, запобіжний клапан, повітровідвідники у верхніх точках.', 'Flow switch, expansion tank, safety valve, air vents at high points.')], 'sm2')) +
    note('Це загальна інженерна практика, а не схема з документації Midea. Обв’язку конкретного об’єкта звіряйте з інструкцією з монтажу Super (запит у техвідділі Ромстал).',
         'This is general engineering practice, not a layout from Midea documents. Check each project against the Super installation manual (ask the Romstal technical department).'), 'fill md9')

# ================================================================ 17 Flow
def fl(q):
    return q / (4.187 * 5) * 3.6


S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:34px;align-items:start"><div class="kp a">%s%s%s</div><div>%s%s</div></div>''' % (
    st('des', ('витрата', 'flow')), h2('Витрата води: від потужності і ΔT', 'Water flow: from capacity and ΔT'),
    kpi(('G = Q · 3600 / (c · ρ · Δt)', 'G = Q · 3600 / (c · ρ · Δt)'), 'вода: c = 4,187 кДж/(кг·К), ρ ≈ 1000 кг/м³, Δt = 5 K', 'water: c = 4.187 kJ/(kg·K), ρ ≈ 1000 kg/m³, Δt = 5 K', 'sm'),
    kpi(('%s м³/год' % fmt(fl(140)), '%s m³/h' % fmt(fl(140)).replace(',', '.')), 'на MH-SU140 в опаленні A7W45 (140 кВт); у охолодженні A35W7 (130 кВт) — %s м³/год' % fmt(fl(130)), 'per MH-SU140 heating at A7W45 (140 kW); %s m³/h in cooling at A35W7 (130 kW)' % fmt(fl(130)).replace(',', '.')),
    kpi(('%s м³/год' % fmt(fl(75)), '%s m³/h' % fmt(fl(75)).replace(',', '.')), 'на MH-SU75 в опаленні A7W45 (75 кВт)', 'per MH-SU75 heating at A7W45 (75 kW)'),
    card('Що перевірити', 'What to check', [
        ('Витрату через кожен блок тримати близькою до номінальної: мала витрата — спрацює реле протоку або захист від замерзання.', 'Keep flow through each unit close to rated: too low trips the flow switch or freeze protection.'),
        ('Опір ПТО блока + труби + арматура + споживачі ≤ напір насоса. Втрати тиску ПТО Super — 34–65 кПа (за брошурою).', 'Unit HX + pipes + fittings + terminals ≤ pump head. Super HX pressure drop is 34–65 kPa (brochure).'),
        ('Двоходові клапани на споживачах змінюють витрату — тоді потрібен буфер і другий контур з власним насосом.', 'Two-way valves on terminals vary flow: then use a buffer and a secondary loop with its own pump.')], 'sm2'),
    warn('Гліколь: при воді нижче 5 °C або якщо систему не зливають на зиму. Гліколь збільшує в’язкість — витрата зростає, продуктивність і напір насоса падають.',
         'Glycol: below 5 °C leaving water, or if the system is not drained for winter. Glycol raises viscosity: flow must rise, capacity and pump head fall.')), 'fill')

# ================================================================ 18 System volume, water quality, DHW
S('''%s%s<div class="grid g3 a" style="gap:24px;align-items:start">%s%s%s</div>''' % (
    st('des', ('об’єм і вода', 'volume and water')), h2('Об’єм системи, якість води, ГВП, зима', 'System volume, water quality, DHW, winter'),
    card('Об’єм і якість води', 'Volume and water quality', [
        ('Малий об’єм води дає часті пуски і провали температури під час відтайки. Мінімальний об’єм — за інструкцією з монтажу; якщо менше — буферний бак.', 'A small water volume means frequent starts and dips in defrost. Take the minimum volume from the installation manual; if less, add a buffer tank.'),
        ('Пластинчастий ТО чутливий до бруду: фільтр на вході кожного блока, промивка мережі до підключення.', 'A plate HX is sensitive to dirt: a strainer at each unit inlet, flush the network before connecting.')], 'sm2'),
    card('ГВП', 'DHW', [
        ('Бойлер з теплообмінником великої площі під воду 55–62 °C від теплового насоса; перемикання опалення/ГВП — 3-ходовим клапаном.', 'A tank with a large coil for 55–62 °C water from the heat pump; switch heating/DHW with a 3-way valve.'),
        ('Догрів до 70 °C і термічна дезінфекція — ТЕНом у баку (постачається на місці).', 'Boost to 70 °C and thermal disinfection by a tank heater (field-supplied).')], 'sm2'),
    card('Зима', 'Winter', [
        ('Захист від замерзання і реле протоку — у блоці; при відключенні живлення вода в зовнішніх трубах може замерзнути.', 'Freeze protection and flow switch are built in; on a power cut water in outdoor pipes can freeze.'),
        ('Якщо система взимку може стояти — гліколь або злив; труби на даху — з ізоляцією і кабельним обігрівом.', 'If the system may stand idle in winter: glycol or drain; insulate rooftop pipes and add trace heating.')], 'sm2')) +
    note('Схема ГВП і параметри бойлера — загальна практика; конкретне рішення звіряйте з документацією Midea і техвідділом Ромстал.', 'The DHW layout and tank data are general practice; check the specific solution with Midea documents and the Romstal technical department.'), 'fill')

# ================================================================ 19 Siting
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:34px;align-items:start"><div class="kp a">%s%s%s</div><div>%s%s</div></div>''' % (
    st('des', ('розміщення', 'siting')), h2('Розміщення на даху або майданчику', 'Siting on a roof or a pad'),
    kpi(('440 / 670 кг', '440 / 670 kg'), 'маса блока 50–75 / 110–140 кВт; у M-версії — 475 / 746 кг: перевіряйте несучу здатність перекриття', 'unit weight 50–75 / 110–140 kW; M version 475 / 746 kg: check the roof slab capacity'),
    kpi(('64–73 дБ(А)', '64–73 dB(A)'), 'звуковий тиск на 1 м (A7W45); звукова потужність — 80–92 дБ(А)', 'sound pressure at 1 m (A7W45); sound power 80–92 dB(A)'),
    kpi(('22 000–50 000 м³/год', '22,000–50,000 m³/h'), 'повітря через блок: вільний вхід і викид обов’язкові', 'air through a unit: free entry and discharge are a must', 'sm'),
    card('Правила', 'Rules', [
        ('Вільний вхід повітря з боків і викид угору; не ставити під навісом, де викид повертається на вхід.', 'Free air entry at the sides and discharge upward; no canopy where discharge recirculates.'),
        ('Сервісні зазори і відстані між блоками — за інструкцією з монтажу.', 'Service clearances and distances between units: per the installation manual.'),
        ('Рама або фундамент над рівнем снігу, віброопори, дренаж талої води при відтайці.', 'Frame or plinth above snow level, anti-vibration mounts, drainage of melt water from defrost.'),
        ('Біля житла — тихі режими плюс розрахунок шуму на межі ділянки.', 'Near housing: silent modes plus a noise check at the boundary.')], 'sm2'),
    note('Маси, шум і витрата повітря — з брошури Super. Конкретні зазори в брошурі не наведено.', 'Weights, noise and air flow come from the Super brochure. Exact clearances are not given there.')), 'fill')

# ================================================================ 20 Selection example
def opt(m, n):
    r = su(m)
    return [('%d × %s' % (n, m.replace('-RN8L', ''))), U(f1(n * r[3][0])), U(fmt(r[3][1], 2)), U(f1(n * r[2][0])), U(fmt(r[2][1], 2))]


orow = [opt('MH-SU140-RN8L', 4), opt('MH-SU110-RN8L', 5), opt('MH-SU75-RN8L', 7)]
orow[1] = ['!' + c for c in orow[1]]
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:34px;align-items:start"><div>%s%s</div><div class="kp a">%s%s%s%s</div></div>''' % (
    st('fin', ('приклад', 'example')), h2('Приклад: опалення 500 кВт (A7, вода 45 або 55 °C)', 'Example: 500 kW of heating (A7, 45 or 55 °C water)'),
    table([('Варіант', 'Option'), ('W45, кВт', 'W45, kW'), 'COP', ('W55, кВт', 'W55, kW'), 'COP'], orow, 'gl c'),
    card('Рішення', 'Decision', [
        ('5 × MH-SU110: %s кВт при W45 і %s кВт при W55 — найвищий COP з трьох варіантів (3,68 / 3,00).' % (f1(QH45), f1(QH55)), '5 × MH-SU110: %s kW at W45 and %s kW at W55, the best COP of the three (3.68 / 3.00).' % (f1(QH45), f1(QH55))),
        ('Улітку та сама група дає %s кВт холоду при 35 °C і воді 7 °C.' % f1(QC7), 'In summer the same group gives %s kW of cooling at 35 °C and 7 °C water.' % f1(QC7)),
        ('Номінал A7 — лише для порівняння. При розрахунковому морозі потужність менша: беріть її з таблиць Midea і плануйте бівалентну точку (як в уроці 10).', 'The A7 rating is only for comparison. At design frost the capacity is lower: take it from Midea tables and plan the bivalent point (as in lesson 10).')], 'sm2'),
    kpi('%s кВт' % f1(QH45), 'тепла групи при A7W45', 'group heat at A7W45'),
    kpi(('%s м³/год' % fmt(FLOW), '%s m³/h' % fmt(FLOW).replace(',', '.')), 'витрата при Δt = 5 K: по %s м³/год на блок' % fmt(FMOD), 'flow at Δt = 5 K: %s m³/h per unit' % fmt(FMOD).replace(',', '.')),
    kpi(('%s кВт' % fmt(PIN45), '%s kW' % fmt(PIN45).replace(',', '.')), 'електроспоживання при A7W45 (5 × 29,9 кВт)', 'power input at A7W45 (5 × 29.9 kW)'),
    kpi('%d кВт (%d %%)' % (QN1, round(QN1 / LOAD * 100)), 'лишається, якщо один блок зупинився: для критичних об’єктів — N+1', 'remain if one unit stops: take N+1 for critical sites')) +
    note('Дані — брошура Midea Super: опалення при 7 °C повітря. Варіанти підібрано з однакових блоків.', 'Data: Midea Super brochure, heating at 7 °C air. Options use identical units.'), 'fill')

# ================================================================ 21 Checklist
chk = [('Навантаження опалення, ГВП і холоду; температури води: 35–45 °C для теплої підлоги і фанкойлів, до 65 °C для радіаторів', 'Heating, DHW and cooling loads; water temperatures: 35–45 °C for underfloor and fan coils, up to 65 °C for radiators'),
       ('Потужність при розрахунковому морозі — з таблиць Midea, бівалентна точка і резервне джерело', 'Capacity at design frost from Midea tables, bivalent point and back-up source'),
       ('Кількість блоків і резерв N+1; до 16 блоків на пульт, до 256 у BMS', 'Number of units and N+1 back-up; up to 16 units per controller, up to 256 in BMS'),
       ('Витрата через кожен блок, напір насоса (M-версія чи зовнішній), опір мережі', 'Flow through each unit, pump head (M version or external), network resistance'),
       ('Мінімальний об’єм води, буферний бак, другий контур при двоходових клапанах', 'Minimum water volume, buffer tank, secondary loop with two-way valves'),
       ('ГВП: бойлер, 3-ходовий клапан, ТЕН для 70 °C і дезінфекції', 'DHW: tank, 3-way valve, heater for 70 °C and disinfection'),
       ('Вода нижче 5 °C або простій узимку — гліколь і перерахунок', 'Water below 5 °C or winter standstill: glycol and recalculation'),
       ('Дах: маса, віброопори, зазори, шум, дренаж талої води', 'Roof: weight, anti-vibration mounts, clearances, noise, melt-water drainage')]
S('%s%s<div class="tk a">%s</div>' % (st('fin', ('чек-лист', 'checklist')), h2('Чек-лист проєктувальника', 'Designer checklist'),
    ''.join('<div class="ti"><em>✓</em><p>%s</p></div>' % T(u, e) for u, e in chk)), 'fill')

# ================================================================ 22 Takeaways
take = [('Aqua thermal Super — повністю інверторний тепловий насос-чилер на R32: 50, 65, 75, 110 і 140 кВт.', 'Aqua thermal Super is a fully inverter R32 heat pump chiller: 50, 65, 75, 110 and 140 kW.'),
        ('Парова інжекція дає воду до 65 °C при −10 °C і обігрів до −25 °C; ГВП до 62 °C, з ТЕНом — до 70 °C.', 'Vapour injection gives 65 °C water at −10 °C and heating down to −25 °C; DHW up to 62 °C, 70 °C with a heater.'),
        ('Чим нижча температура води, тим вищий COP: від W35 до W65 він падає в 1,7–1,8 раза.', 'The lower the water temperature, the higher the COP: from W35 to W65 it falls 1.7–1.8 times.'),
        ('До 16 блоків на один пульт (до 2240 кВт), почергова робота і відтайка, резервування; Modbus — до 256 блоків у BMS.', 'Up to 16 units per controller (up to 2240 kW), duty rotation and alternate defrost, back-up; Modbus up to 256 units in BMS.'),
        ('M-версії мають насос, бак, реле протоку і клапан усередині — але напір насоса треба звірити з мережею.', 'M versions have the pump, tank, flow switch and valve inside, but the pump head must match the network.'),
        ('Проєкт — це гідравліка: рівна витрата через блоки, об’єм і буфер, фільтри, гліколь, місце на даху.', 'The project is hydraulics: even flow through units, volume and buffer, strainers, glycol, roof space.')]
S('%s%s<div class="tk a">%s</div>' % (tag('Висновки', 'Conclusions'), h2('Ключові висновки', 'Key takeaways'),
    ''.join('<div class="ti"><em>%d</em><p>%s</p></div>' % (i + 1, T(u, e)) for i, (u, e) in enumerate(take))))

# ================================================================ 26 Q&A
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('15 хвилин', '15 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім тест на 10 запитань.', 'First your questions, then a 10-question test.')), 'divider')

# ================================================================ 27 Thanks
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:60px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('Брошура Aqua thermal Super, інструкції з монтажу і підбір під ваш об’єкт — у техвідділі і у вашого менеджера Ромстал.',
                                  'The Aqua thermal Super brochure, installation manuals and selection for your project are available from the technical department and your Romstal manager.'), LOGO), 'divider')

CSS = ''.join(open(os.path.join(HERE, f)).read() for f in ('deck.css', 'lesson0.css', 'lesson3.css', 'lesson5.css', 'lesson6.css', 'lesson7.css', 'lesson9.css', 'lesson11.css', 'lesson13.css'))
JS = open(os.path.join(HERE, 'deck.js')).read().replace(
    '<span class="l-uk">Урок 0 · Що таке VRF-система</span><span class="l-en">Lesson 0 · What is a VRF system</span>',
    '<span class="l-uk">Урок 12 · Великі чилери Midea</span><span class="l-en">Lesson 12 · Large Midea chillers</span>')
assert 'Урок 12' in JS
html = '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Урок 12. Великі чилери Midea: Aqua thermal Super</title>
<style>%s</style><style>%s</style></head><body>
<div id="stage">%s</div>
<div id="ui"><button id="lang" type="button" title="UA / EN"><span class="l-uk">UA · <b>EN</b></span><span class="l-en"><b>UA</b> · EN</span></button></div>
<div id="nav"><button id="prev" type="button" aria-label="Back">&#9664;</button><input id="seek" type="range" min="1" value="1" aria-label="Slide"><span id="pg"></span><button id="next" type="button" aria-label="Next">&#9654;</button></div><div id="progress"></div><div id="counter"></div>
<script>var LOGO="%s";</script>
<script type="text/plain" id="anim-uk">%s</script>
<script type="text/plain" id="anim-en">%s</script>
<script>%s</script>
</body></html>''' % (FONT, CSS, '\n'.join(slides), LOGO, ANIM_UK, ANIM_EN, JS)
open(OUT, 'w').write(html)
print('slides', len(slides), 'bytes', len(html), 'QH45', QH45, 'QH55', QH55, 'PIN45', PIN45, 'QC7', QC7, 'FLOW', round(FLOW, 1), 'FMOD', round(FMOD, 1), 'QN1', QN1)
