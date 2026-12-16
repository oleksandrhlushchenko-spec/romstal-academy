#!/usr/bin/env python3
"""Урок 10 · Midea V6R: VRF з рекуперацією теплоти (3-трубна система, MS-блоки, гідромодуль). Запуск: python3 build.py [out.html]
Джерела (Alex 2026-12-15: урок про V6R; V6R немає в каталозі Romstal, тому моделі Midea без кодів Romstal):
  • Midea V6R Series Engineering Data Book, EU 8–18HP, 50 Hz, 2022-02-17 V1.1 (EN, 178 с.; Alex завантажив, копія src/V6R_EU_tech_manual_8-18HP_2022_v1.1.pdf):
    ч.1 табл. 1-1.5/1-1.6, 1-5.1/1-5.2 (CR); ч.2 табл. 2-1.1…2-1.10 (техдані ЗБ і MS), рис. 2-10.1…2-10.3 (діапазони), табл. 2-12.4 (аксесуари);
    ч.3 §2.2 (MS: ≥ 5 м труби до приміщення), §4.3–4.8 (траси, діаметри, MS, приклад, витік), §8.1 (дозаправка), рис. 3-9.7 (датчики витоку MS01).
    Рисунки -> img/doc_*.webp, фото ЗБ / MS / гідромодуля -> img/odu*.webp, ms*.webp, ht.webp.
  • Каталог Midea VRF EU, розділ 04 (UA, Drive 1aftGO7CyIwSPgAXdKUlUW1a6fSHEbzvQ, с. 175–180): EER до 7,8 при одночасній роботі (8 HP),
    гаряча вода 25–80 °C, безперервне опалення під час відтайки, незалежне керування ТО і компресором, MS01: кульовий клапан 3200 кроків, сухий контакт витоку.
Схеми режимів 3-трубної системи — власні анімовані SVG (у мануалі їх немає). Генератор і стиль з уроку 7."""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, 'assets')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lesson10-v6r-heat-recovery.html')


def b64(path, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())


LOGO = b64('/mnt/project-files/brand/romstal-logo.png', 'image/png')
FONT = open(os.path.join(A, 'font.css')).read()
IMG = {k: b64(os.path.join(HERE, 'img', k + '.webp'), 'image/webp') for k in
       ('odu1', 'odu2', 'odu3', 'ht', 'ms01', 'ms04', 'ms12', 'doc_lim', 'doc_ms01', 'doc_ms12', 'doc_merge', 'doc_ex', 'doc_leak', 'doc_oplim')}


def DOC(k, uk, en_, mh=600, extra=''):
    """a figure cut from the Midea documentation (img/doc_*.webp), with a short source line"""
    return '<div class="docimg a" %s><img src="%s" style="max-height:%dpx"><span>%s</span></div>' % (extra, IMG[k], mh, T(uk, en_))


def T(uk, en):
    return '<span class="l-uk">%s</span><span class="l-en">%s</span>' % (uk, en)


def TS(uk, en):
    return '<tspan class="l-uk">%s</tspan><tspan class="l-en">%s</tspan>' % (uk, en)


def tag(uk, en, cls=''):
    return '<div class="a"><span class="tag %s">%s</span></div>' % (cls, T(uk, en))


def h2(uk, en):
    return '<h2 class="a">%s</h2>' % T(uk, en)


def note(uk, en):
    return '<p class="note a">%s</p>' % T(uk, en)


def en(x):
    x = re.sub(r'(\d),(\d)', r'\1.\2', x)
    for a, b in ((' кВт', ' kW'), ('кВт', 'kW'), (' мм', ' mm'), (' м³', ' m³'), (' м²', ' m²'), (' м', ' m'), (' кг/м', ' kg/m'), (' кг', ' kg'),
                 (' л/год', ' L/h'), (' Па', ' Pa'), (' год', ' h'), ('до ', 'to '), ('від ', 'from ')):
        x = x.replace(a, b)
    return x


def U(x):
    return x if en(x) == x else T(x, en(x))


def cell(c):
    """str / (uk, en); a leading '!' marks a highlighted cell, '+' a 'good' cell"""
    cls = ''
    if isinstance(c, str) and c and c[0] in '!+':
        cls, c = {'!': 'hl', '+': 'okc'}[c[0]], c[1:]
    elif isinstance(c, tuple) and c[0] and c[0][0] in '!+':
        cls, c = {'!': 'hl', '+': 'okc'}[c[0][0]], (c[0][1:], c[1][1:] if c[1][:1] == c[0][0] else c[1])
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
    return '<div class="k %s"><b>%s</b><span>%s</span></div>' % (cls, U(val), T(uk, en_))


def warn(uk, en_):
    return '<div class="warn a"><b>!</b><p>%s</p></div>' % T(uk, en_)


def fmt(v, d=2):
    return ('%.*f' % (d, v)).replace('.', ',')


slides = []


def S(html, cls=''):
    slides.append('<section class="slide %s">%s</section>' % (cls, html))


def st(k, extra=None):
    u, e = SEC[k]
    if extra:
        u, e = u + ' · ' + extra[0], e + ' · ' + extra[1]
    return tag(u, e)



SEC = {
    'in': ('Вступ', 'Introduction'),
    'line': ('Лінійка V6R', 'V6R lineup'),
    'how': ('Як працює рекуперація', 'How heat recovery works'),
    'ms': ('MS-блоки', 'MS boxes'),
    'hw': ('Гідромодуль і технології', 'Hydro module and technologies'),
    'pipe': ('Проєктування', 'Design'),
}


def P(x):
    """plain number with a decimal comma"""
    return ('%g' % x).replace('.', ',')


# ================================================================ data from the tech manual (Engineering Data Book V6R EU 2022 V1.1)
# tab. 2-1.1 / 2-1.2: single modules
MOD = [  # HP, model, cool, heat, heat max, EER, COP, SEER, SCOP, dB(A), WxHxD, kg, charge
    (8, 'MV6-R252WV2RN1', 22.4, 22.4, 25, 3.43, 4.47, 7.26, 4.29, 58, '990×1635×790', 232, 8),
    (10, 'MV6-R280WV2RN1', 28, 28, 31.5, 2.86, 4.05, 6.60, 4.39, 61, '990×1635×790', 232, 8),
    (12, 'MV6-R335WV2RN1', 33.5, 33.5, 37.5, 2.82, 3.71, 6.80, 4.59, 62, '990×1635×790', 232, 8),
    (14, 'MV6-R400WV2RN1', 40, 40, 45, 3.03, 3.98, 6.65, 4.27, 63, '1340×1635×825', 300, 10),
    (16, 'MV6-R450WV2RN1', 45, 45, 50, 2.58, 3.69, 6.44, 4.33, 64, '1340×1635×825', 300, 10),
    (18, 'MV6-R500WV2RN1', 50, 50, 56, 2.27, 3.71, 6.22, 4.35, 65, '1340×1635×825', 300, 10)]
# tab. 1-1.6 + 2-1.3…2-1.8: factory-recommended combinations, cooling kW, SEER
COMB = [(20, '560', '10+10', 56, 6.57), (22, '615', '10+12', 61.5, 6.68), (24, '680', '10+14', 68, 6.60), (26, '735', '12+14', 73.5, 6.69),
        (28, '785', '12+16', 78.5, 6.58), (30, '835', '12+18', 83.5, 6.43), (32, '900', '16+16', 90, 6.42), (34, '950', '16+18', 95, 6.30),
        (36, '1000', '18+18', 100, 6.20), (38, '1070', '12+12+14', 107, 6.71), (40, '1120', '12+12+16', 112, 6.62), (42, '1185', '12+14+16', 118.5, 6.58),
        (44, '1235', '12+16+16', 123.5, 6.52), (46, '1300', '14+16+16', 130, 6.47), (48, '1350', '16+16+16', 135, 6.42), (50, '1400', '16+16+18', 140, 6.34),
        (52, '1450', '16+18+18', 145, 6.27), (54, '1500', '18+18+18', 150, 6.20)]
assert len(COMB) == 18 and COMB[-1][3] == 150
# tab. 3-4.12 + 2-1.9/2-1.10: MS boxes
MS = [('MS01/N1-D', 1, 8, 8, 32, 32, 40, '440×195×296', 10.5), ('MS04/N1-D', 4, 5, 20, 16, 49, 44, '668×250×574', 33), ('MS06/N1-D', 6, 5, 30, 16, 63, 45, '668×250×574', 36),
      ('MS08/N1-D', 8, 5, 40, 16, 85, 47, '974×250×574', 48), ('MS10/N1-D', 10, 5, 47, 16, 85, 47, '974×250×574', 51), ('MS12/N1-D', 12, 5, 47, 16, 85, 47, '974×250×574', 54)]
# selection example (§4.6): 12 + 14 + 16 HP = 42 HP, 11 IDUs + 2 HT hydro modules
EX_MS = [('MS1', 'MS04', 'N1–N3', 3 * 14), ('MS2', 'MS04', 'N4–N8', 2 * 14 + 3 * 4.5), ('MS3', 'MS01', 'N9–N10', 2 * 16), ('MS4', 'MS01', 'N11', 14)]
assert EX_MS[1][3] == 41.5 and EX_MS[2][3] == 32


# ================================================================ animated 3-pipe scheme
MODES = {  # IDU modes and relative loads; ODU heat exchanger role follows the balance
    'cool': ([('c', 1), ('c', 1), ('c', 1)]),
    'heat': ([('h', 1), ('h', 1), ('h', 1)]),
    'mc': ([('c', 1), ('c', 1), ('h', .5)]),
    'mh': ([('h', 1), ('h', 1), ('c', .5)]),
}
XS = [640, 1040, 1440]          # MS / IDU centres
YH, YL, YQ = 170, 240, 310      # HP gas, LP gas, liquid
X0 = 340                        # ODU outlet


def seg(x1, y1, x2, y2, kind, flow):
    """pipe segment: kind hp/lp/lq; flow +1 along the drawn direction, -1 against, 0 idle"""
    d = 'M%d %dL%d %d' % (x1, y1, x2, y2)
    if not flow:
        return '<path class="pp idle" d="%s"/>' % d
    return '<path class="pp %s" d="%s"/><path class="fl %s%s" d="%s"/>' % (kind, d, kind, ' rv' if flow < 0 else '', d)


def hr_svg(mode):
    idu = MODES[mode]
    cool = sum(v for m, v in idu if m == 'c')
    heat = sum(v for m, v in idu if m == 'h')
    odu = 'cond' if cool > heat else 'evap'
    o = []
    # main pipes, segment by segment
    xs = [X0] + XS
    q = cool - heat  # liquid produced by the ODU condenser (>0) or taken by the ODU evaporator (<0)
    for k in range(3):
        hp = 1 if any(m == 'h' for m, _ in idu[k:]) else 0
        lp = -1 if any(m == 'c' for m, _ in idu[k:]) else 0
        o.append(seg(xs[k], YH, xs[k + 1], YH, 'hp', hp))
        o.append(seg(xs[k], YL, xs[k + 1], YL, 'lp', lp))
        o.append(seg(xs[k], YQ, xs[k + 1], YQ, 'lq', 1 if q > 1e-9 else (-1 if q < -1e-9 else 0)))
        m, v = idu[k]
        q += (-v if m == 'c' else v)
    # pipe names
    o.append('<text class="pn hp" x="%d" y="%d">%s</text>' % (X0 + 14, YH - 14, TS('Газ високого тиску', 'High pressure gas')))
    o.append('<text class="pn lp" x="%d" y="%d">%s</text>' % (X0 + 14, YL - 14, TS('Газ низького тиску', 'Low pressure gas')))
    o.append('<text class="pn lq" x="%d" y="%d">%s</text>' % (X0 + 14, YQ - 14, TS('Рідина', 'Liquid')))
    for k, (m, v) in enumerate(idu):
        c = XS[k]
        h = m == 'h'
        # stubs from the mains down to the MS box (halo first so crossings read as bridges)
        for x, y, kind, act, fl in ((c - 50, YH, 'hp', h, 1), (c, YL, 'lp', not h, -1), (c + 50, YQ, 'lq', True, 1 if not h else -1)):
            o.append('<path class="halo" d="M%d %dL%d 400"/>' % (x, y + 10, x))
            o.append(seg(x, y, x, 400, kind, fl if act else 0))
            if not act:
                o.append('<g class="vx" transform="translate(%d 382)"><path d="M-9 -9L9 9M9 -9L-9 9"/></g>' % x)
            o.append('<circle class="tee %s" cx="%d" cy="%d" r="7"/>' % (kind if act else 'idle', x, y))
        o.append('<rect class="msb" x="%d" y="400" width="200" height="72" rx="10"/><text class="msl" x="%d" y="446">MS</text>' % (c - 100, c))
        # MS -> IDU: gas line (hot or cold) and liquid line
        o.append(seg(c - 30, 472, c - 30, 560, 'hp' if h else 'lp', 1 if h else -1))
        o.append(seg(c + 30, 472, c + 30, 560, 'lq', -1 if h else 1))
        o.append('<rect class="iu %s" x="%d" y="560" width="240" height="70" rx="12"/>' % (m, c - 120))
        o.append('<text class="iul" x="%d" y="603">%s %d</text>' % (c, TS('ВБ', 'IDU'), k + 1))
        o.append('<text class="ium %s" x="%d" y="676">%s</text>' % (m, c, TS('Обігрів', 'Heating') if h else TS('Охолодження', 'Cooling')))
        o.append('<g class="wv %s" transform="translate(%d 560)">%s</g>' % (m, c + 150, ''.join(
            '<path d="M%d 0c-8 -12 8 -24 0 -36s8 -24 0 -36"/>' % dx for dx in (0, 18, 36))))
    # outdoor unit
    o.append('<rect class="odu" x="30" y="90" width="%d" height="470" rx="18"/>' % (X0 - 30))
    o.append('<text class="odl" x="%d" y="132">%s</text>' % ((X0 + 30) // 2, TS('Зовнішній блок', 'Outdoor unit')))
    o.append('<circle class="cmp" cx="185" cy="455" r="66"/><text class="cml" x="185" y="463">%s</text>' % TS('Компресор', 'Compressor'))
    o.append('<rect class="hx %s" x="70" y="170" width="230" height="190" rx="12"/>' % odu)
    for i in range(9):
        o.append('<path class="fin" d="M%d 182V348"/>' % (88 + i * 25))
    o.append('<text class="hxl" x="185" y="258">%s</text><text class="hxs %s" x="185" y="292">%s</text>' % (
        TS('Теплообмінник', 'Heat exchanger'), odu, TS('конденсатор', 'condenser') if odu == 'cond' else TS('випарник', 'evaporator')))
    arr = ''.join('<path d="M%d 160l0 -46" /><path d="M%d 114l-9 14M%d 114l9 14"/>' % (x, x, x) for x in (120, 185, 250)) if odu == 'cond' else \
        ''.join('<path d="M%d 66l0 46"/><path d="M%d 112l-9 -14M%d 112l9 -14"/>' % (x, x, x) for x in (120, 185, 250))
    o.append('<g class="air %s" transform="translate(0 %d)">%s</g>' % (odu, -50 if odu == 'cond' else -60, arr))
    return '<svg class="hr3" viewBox="0 0 1720 700">%s</svg>' % ''.join(o)


MODE_TXT = {
    'cool': (('Лише охолодження', 'Cooling only'),
             ('Усі ВБ охолоджують. ТО зовнішнього блока — конденсатор: тепло з будівлі йде назовні. Лінія газу високого тиску не працює.',
              'All IDUs cool. The ODU heat exchanger is a condenser: the heat leaves the building. The high pressure gas line is idle.')),
    'heat': (('Лише обігрів', 'Heating only'),
             ('Усі ВБ гріють гарячим газом. ТО зовнішнього блока — випарник: бере тепло з вулиці. Лінія газу низького тиску не працює.',
              'All IDUs heat with hot gas. The ODU heat exchanger is an evaporator: it takes heat from outdoors. The low pressure gas line is idle.')),
    'mc': (('Переважно охолодження', 'Mainly cooling'),
           ('ВБ 3 гріє теплом, забраним у ВБ 1–2: його конденсат іде рідиною до них. Надлишок тепла скидає ТО зовнішнього блока (конденсатор).',
            'IDU 3 heats with the heat taken from IDUs 1–2: its condensate flows to them as liquid. The surplus heat is rejected by the ODU heat exchanger (condenser).')),
    'mh': (('Переважно обігрів', 'Mainly heating'),
           ('ВБ 1–2 гріють; частина їхньої рідини кипить у ВБ 3, який охолоджує. Нестачу тепла добирає ТО зовнішнього блока (випарник).',
            'IDUs 1–2 heat; part of their liquid boils in IDU 3, which cools. The missing heat comes from the ODU heat exchanger (evaporator).')),
}


def mode_slide(mode, n):
    (tu, te), (cu, ce) = MODE_TXT[mode]
    S('%s<h2 class="a cmp2">%s</h2><div class="hrw a">%s</div><p class="cap a">%s</p>' % (
        st('how', ('режим %d з 4' % n, 'mode %d of 4' % n)), T(tu, te), hr_svg(mode), T(cu, ce)), 'fill anim')


# ================================================================ 1 Title
S('''
<div class="title-grid">
 <div>
  %s
  <h1 class="a" style="margin-top:50px;font-size:88px">%s</h1>
  <p class="lead a" style="margin-top:30px">%s</p>
  <div class="bdgs a" style="margin-top:40px">%s%s%s%s</div>
 </div>
 <div class="hero a duo10"><img src="%s"><img src="%s"></div>
</div>''' % (tag('Урок 10 · Для проєктувальників', 'Lesson 10 · For design engineers', 'grad'),
             T('Midea <span class="c">V6R</span>: VRF з рекуперацією теплоти', 'Midea <span class="c">V6R</span>: heat recovery VRF'),
             T('Одночасне охолодження й обігрів в одній системі: три труби, MS-блоки, гаряча вода 25–80 °C, правила траси і підбору MS-блоків',
               'Simultaneous cooling and heating in one system: three pipes, MS boxes, 25–80 °C hot water, piping and MS box selection rules'),
             badge('8–54 HP', 'до 150 кВт', 'up to 150 kW'), badge('3', 'труби', 'pipes'), badge('7,8', 'EER одночасної роботи', 'simultaneous EER'),
             badge('64', 'внутрішні блоки', 'indoor units'), IMG['odu2'], IMG['ms12']), 'title')

# ================================================================ 2 Agenda
agenda = [('5', 'Навіщо рекуперація і де вона окупається', 'Why heat recovery and where it pays off'), ('7', 'Лінійка V6R, CR, діапазони', 'V6R lineup, CR, operating ranges'),
          ('10', 'Три труби: 4 режими роботи', 'Three pipes: 4 operating modes'), ('8', 'MS-блоки: порти, правила, витік', 'MS boxes: ports, rules, leaks'),
          ('5', 'Гідромодуль 25–80 °C і технології', '25–80 °C hydro module and technologies'), ('10', 'Траса, діаметри, приклад, дозаправка', 'Piping, sizes, example, extra charge')]
ag = ''.join('<div class="ag"><em>%s\'</em>%s</div>' % (m, T(u, e)) for m, u, e in agenda)
S('%s%s<div class="agenda a">%s</div><div class="ag qa a" style="margin-top:26px;max-width:820px"><em>15\'</em>%s</div>%s' % (
    tag('План уроку · 1 год', 'Lesson plan · 1 h'), h2('Що розберемо сьогодні', 'What we will cover today'), ag,
    T('Запитання та тест', 'Q&A and test'),
    note('Усі цифри — з техданих Midea V6R (Engineering Data Book, EU, 8–18 HP) і каталогу Midea VRF EU. V6R працює на R410A. Як підбирати ВБ і ЗБ за таблицями, ми розібрали в уроці 7: для V6R порядок той самий.',
         'All figures come from the Midea V6R tech data (Engineering Data Book, EU, 8–18 HP) and the Midea VRF EU catalogue. V6R runs on R410A. Selecting IDUs and ODUs from the tables was covered in lesson 7: for V6R the procedure is the same.')))

# ================================================================ 3 Two pipes vs three pipes
S('''%s%s<div class="grid g2 a" style="gap:40px;margin-top:10px">
<div class="card vs10"><div class="pn10"><i class="lq"></i><i class="lp"></i></div><h3>%s</h3><ul>%s</ul></div>
<div class="card vs10 hl"><div class="pn10"><i class="hp"></i><i class="lp"></i><i class="lq"></i></div><h3>%s</h3><ul>%s</ul></div></div>%s''' % (
    st('in'), h2('Тепловий насос чи рекуперація: дві труби проти трьох', 'Heat pump or heat recovery: two pipes vs three'),
    T('VRF тепловий насос (V8, EasyFit)', 'Heat pump VRF (V8, EasyFit)'),
    ''.join('<li>%s</li>' % T(a, b) for a, b in (
        ('Дві труби: рідина і газ.', 'Two pipes: liquid and gas.'),
        ('Уся система в одному режимі: або холод, або тепло.', 'The whole system in one mode: either cooling or heating.'),
        ('Приміщення, якому потрібен інший режим, чекає або «конфліктує» за пріоритетом.', 'A room that needs the other mode waits or “conflicts” by priority.'),
        ('Тепло, забране з приміщень, викидається на вулицю.', 'The heat taken from rooms is rejected outdoors.'))),
    T('VRF з рекуперацією (V6R)', 'Heat recovery VRF (V6R)'),
    ''.join('<li>%s</li>' % T(a, b) for a, b in (
        ('Три труби: газ високого тиску, газ низького тиску, рідина.', 'Three pipes: high pressure gas, low pressure gas, liquid.'),
        ('Кожен порт MS-блока сам обирає режим своїх ВБ: холод чи тепло.', 'Each MS box port chooses its IDUs’ mode itself: cooling or heating.'),
        ('Тепло з приміщень, які охолоджуються, переходить у ті, які гріються.', 'Heat from the rooms being cooled moves to the rooms being heated.'),
        ('Зовнішній блок покриває лише різницю між холодом і теплом.', 'The outdoor unit covers only the difference between cooling and heating.'))),
    note('Холодоагент і ВБ ті самі, що у V8: різниця в трасі (третя труба), MS-блоках і логіці зовнішнього блока.',
         'Refrigerant and IDUs are the same as in V8: the difference is the piping (a third pipe), the MS boxes and the outdoor unit logic.')), 'fill')

# ================================================================ 4 Where it pays off
apps = [('Готелі', 'Hotels', 'Номери на сонячному і тіньовому фасаді, ресторан, кухня, спа: у міжсезоння одним холодно, іншим жарко. Плюс гаряча вода від гідромодуля.',
         'Rooms on sunny and shaded facades, restaurant, kitchen, spa: in shoulder seasons some are cold and others hot. Plus hot water from the hydro module.'),
        ('Офіси', 'Offices', 'Внутрішня зона з людьми і технікою охолоджується навіть узимку, периметр біля вікон — гріється.',
         'The core zone with people and equipment needs cooling even in winter, the perimeter by the windows needs heating.'),
        ('Серверні й техприміщення', 'Server and tech rooms', 'Охолодження цілий рік: їхнє тепло йде на обігрів сусідніх зон, а не на вулицю.',
         'Year-round cooling: their heat goes to heat neighbouring zones, not outdoors.'),
        ('ТРЦ, ресторани, клініки', 'Malls, restaurants, clinics', 'Зали з людьми й освітленням, кухні, кабінети з різним режимом у той самий час.',
         'Halls with people and lighting, kitchens, rooms with different modes at the same time.')]
S('%s%s<div class="grid g2 a" style="gap:28px">%s</div>%s' % (
    st('in'), h2('Де рекуперація окупається', 'Where heat recovery pays off'),
    ''.join('<div class="card ap10"><em>%d</em><h3>%s</h3><p>%s</p></div>' % (i + 1, T(a, b), T(c, d)) for i, (a, b, c, d) in enumerate(apps)),
    warn('Рекуперація має сенс, коли в будівлі довго й одночасно є потреба і в холоді, і в теплі. Якщо всі приміщення завжди в одному режимі, достатньо V8: три труби і MS-блоки коштують дорожче.',
         'Heat recovery makes sense when the building needs cooling and heating at the same time for long periods. If all rooms are always in one mode, V8 is enough: three pipes and MS boxes cost more.')), 'fill')

# ================================================================ 5 Single modules
mrows = [['%d HP' % m[0], m[1], P(m[2]), P(m[3]) + ' / ' + P(m[4]), P(m[5]) + ' / ' + P(m[6]), P(m[7]) + ' / ' + P(m[8]), str(m[9]), m[10], str(m[11])] for m in MOD]
S('''%s%s<div class="split" style="grid-template-columns:.5fr 1.5fr;gap:36px;align-items:center">
<div class="odus a"><img src="%s"><img src="%s"></div>
<div>%s%s</div></div>''' % (
    st('line', ('модулі', 'modules')), h2('Модулі 8–18 HP: 22,4–50 кВт', '8–18 HP modules: 22.4–50 kW'), IMG['odu1'], IMG['odu2'],
    table(['HP', ('Модель', 'Model'), ('Холод, кВт', 'Cool, kW'), ('Тепло ном. / макс., кВт', 'Heat rated / max, kW'), 'EER / COP', 'SEER / SCOP', 'дБ(А)',
           ('Ш×В×Г, мм', 'W×H×D, mm'), ('кг', 'kg')], mrows, 'gl c sm nw'),
    note('Техдані V6R, табл. 2-1.1, 2-1.2. 380–415 В, 3 ф. Один DC-інверторний компресор; 8–12 HP — один вентилятор, 14–18 HP — два. Напір вентилятора 0 / 20 / 40 / 60 / 80 Па на вибір. Заводська заправка 8 кг (8–12 HP) і 10 кг (14–18 HP).',
         'V6R tech data, tables 2-1.1, 2-1.2. 380–415 V, 3 ph. One DC inverter compressor; 8–12 HP — one fan, 14–18 HP — two. Fan static pressure selectable 0 / 20 / 40 / 60 / 80 Pa. Factory charge 8 kg (8–12 HP) and 10 kg (14–18 HP).')), 'fill')

# ================================================================ 6 Combinations
half = len(COMB) // 2
ctab = lambda rows: table(['HP', ('Модель MV6-R…', 'Model MV6-R…'), ('Модулі, HP', 'Modules, HP'), ('Холод, кВт', 'Cool, kW'), 'SEER'],
                          [['%d' % h, m + 'WV2RN1', c, P(k), P(s)] for h, m, c, k, s in rows], 'gl c sm nw')
S('''%s%s<div class="grid g2 a" style="gap:36px">%s%s</div>%s''' % (
    st('line', ('комбінації', 'combinations')), h2('Системи 20–54 HP: два або три модулі', '20–54 HP systems: two or three modules'), ctab(COMB[:half]), ctab(COMB[half:]),
    note('Техдані V6R, табл. 1-1.6 (комбінації рекомендовані заводом, інші теж можливі). Модулі з’єднують рефнетами ЗБ FQZHW-02SB1 (два) або FQZHW-03SB1 (три): від модуля до рефнета ≤ 10 м, рефнети горизонтально і не вище за виходи модулів. До 64 ВБ на систему.',
         'V6R tech data, table 1-1.6 (factory recommended combinations, others are possible). Modules are joined with FQZHW-02SB1 (two) or FQZHW-03SB1 (three) ODU branch kits: module to kit ≤ 10 m, kits horizontal and not above the module outlets. Up to 64 IDUs per system.')), 'fill')

# ================================================================ 7 Combination ratio
S('''%s%s<div class="split" style="grid-template-columns:1.25fr .75fr;gap:40px;align-items:start">
<div>%s%s</div>
<div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('line', ('коефіцієнт комбінації', 'combination ratio')), h2('Коефіцієнт комбінації: до 200 %', 'Combination ratio: up to 200 %'),
    table([('Що підключено', 'What is connected'), ('Загальний CR', 'Total CR'), ('Обмеження', 'Limit')],
          [[('Лише ВБ, один модуль', 'IDUs only, one module'), '!50–200 %', '—'],
           [('Лише ВБ, два модулі', 'IDUs only, two modules'), '50–150 %', '—'],
           [('Лише ВБ, три модулі', 'IDUs only, three modules'), '50–130 %', '—'],
           [('ВБ + гідромодуль', 'IDUs + hydro module'), '50–200 %', ('ВБ 50–130 %, гідромодуль 0–100 %', 'IDUs 50–130 %, hydro module 0–100 %')],
           [('ВБ + AHU Kit', 'IDUs + AHU kit'), '50–100 %', ('AHU ≤ 50 %', 'AHU ≤ 50 %')],
           [('ВБ + блоки свіжого повітря', 'IDUs + fresh air units'), '50–100 %', ('свіже повітря ≤ 30 %', 'fresh air ≤ 30 %')],
           [('Лише блоки свіжого повітря', 'Fresh air units only'), '50–100 %', '—']], 'gl sm crt'),
    note('Техдані V6R, табл. 1-5.1. CR = сума індексів ВБ / індекс ЗБ × 100 %. Лише гідромодулі або лише AHU Kit на систему — не можна.',
         'V6R tech data, table 1-5.1. CR = sum of IDU indices / ODU index × 100 %. A system of hydro modules only or AHU kits only is not allowed.'),
    card('Чому у V6R CR вищий, ніж у V8', 'Why V6R allows a higher CR than V8', [
        ('При рекуперації частина ВБ охолоджує, частина гріє: зовнішній блок покриває лише різницю.', 'With heat recovery some IDUs cool and some heat: the outdoor unit covers only the difference.'),
        ('Тому один модуль 8 HP (індекс 224) може живити ВБ із сумою до 448.', 'So a single 8 HP module (index 224) can feed IDUs totalling up to 448.')], 'sm2'),
    card('Умова для CR понад 130 %', 'Condition for CR above 130 %', [
        ('Середній об’єм теплообмінників ВБ — менше 0,284 л/кВт. Програма підбору Midea враховує це автоматично.', 'The average IDU heat exchanger volume must be below 0.284 L/kW. The Midea selection software checks this automatically.'),
        ('Пікові навантаження все одно перевіряють за таблицями при фактичному CR (урок 7).', 'Peak loads are still checked against the tables at the actual CR (lesson 7).')], 'sm2')), 'fill')

# ================================================================ 8 Operating ranges
S('''%s%s<div class="split" style="grid-template-columns:.62fr 1.38fr;gap:40px;align-items:start">
%s
<div class="grid a" style="gap:22px">
<div class="grid g3" style="gap:20px">%s%s%s</div>%s%s</div></div>''' % (
    st('line', ('діапазони', 'ranges')), h2('Робочі діапазони за температурою надворі', 'Operating ranges by outdoor temperature'),
    DOC('doc_oplim', 'Рис. 2-10.1–2-10.3: охолодження, ГВП, обігрів', 'Fig. 2-10.1–2-10.3: cooling, DHW, heating', 660),
    kpi('−15…+52 °C', 'охолодження (DB)', 'cooling (DB)', 'sm'), kpi('−25…+19 °C', 'обігрів (WB); −25…+27 °C DB', 'heating (WB); −25…+27 °C DB', 'sm'),
    kpi('−20…+43 °C', 'гаряча вода (DB)', 'hot water (DB)', 'sm'),
    card('Що з цього випливає для проєкту', 'What this means for the design', [
        ('Охолодження від −15 до −5 °C надворі — лише для ВБ, підключених через MS01 (примітка 6 до табл. 2-1.1). Серверну, яка холодить узимку, ставте на MS01.',
         'Cooling at −15 to −5 °C outdoors — only for IDUs connected via MS01 (note 6 to table 2-1.1). Put a server room that cools in winter on an MS01.'),
        ('Гаряча вода у спеку, у верхній частині діапазону ГВП, можлива лише тоді, коли працюють ВБ на охолодження (рис. 2-10.2): тепло для води береться з приміщень.',
         'Hot water in hot weather, at the top of the DHW range, is only possible while IDUs are cooling (fig. 2-10.2): the heat for the water comes from the rooms.'),
        ('Змішані режими вужчі (каталог V6R): переважно охолодження −15…+27 °C DB, переважно обігрів −15…+19 °C WB. Біля −15 °C змішаний режим можливий лише за певних умов.',
         'Mixed modes are narrower (V6R catalogue): mainly cooling −15…+27 °C DB, mainly heating −15…+19 °C WB. Near −15 °C a mixed mode runs only under certain conditions.')], 'sm2'),
    note('Діаграми побудовано для еквівалентної траси 7,5 м і нульового перепаду.', 'The charts assume a 7.5 m equivalent pipe length and zero height difference.')), 'fill')

# ================================================================ 9 Three pipes: roles
S('''%s%s<div class="grid g3 a" style="gap:28px;margin-top:6px">%s</div>
<div class="split a" style="grid-template-columns:1fr 1fr;gap:36px;margin-top:30px">%s%s</div>''' % (
    st('how'), h2('Три труби і MS-блок: хто що робить', 'Three pipes and the MS box: who does what'),
    ''.join('<div class="card pr10 %s"><i></i><h3>%s</h3><p>%s</p></div>' % (k, T(a, b), T(c, d)) for k, a, b, c, d in (
        ('hp', 'Газ високого тиску', 'High pressure gas', 'Гарячий газ від компресора до ВБ, які гріють. У них він конденсується.',
         'Hot gas from the compressor to the IDUs that heat. It condenses in them.'),
        ('lp', 'Газ низького тиску', 'Low pressure gas', 'Пара від ВБ, які охолоджують, назад до компресора.',
         'Vapour from the IDUs that cool back to the compressor.'),
        ('lq', 'Рідина', 'Liquid', 'Спільна для всіх: несе рідину від тих, хто конденсує, до тих, хто випаровує, у будь-якому напрямку.',
         'Common to all: carries liquid from those condensing to those evaporating, in either direction.'))),
    card('MS-блок (Mode Selection)', 'MS box (Mode Selection)', [
        ('Стоїть між трьома трубами і ВБ. До ВБ від нього йдуть звичайні дві труби.', 'Sits between the three pipes and the IDUs. Ordinary two pipes run from it to the IDUs.'),
        ('Клапани MS з’єднують газову трубу ВБ або з лінією високого тиску (обігрів), або з лінією низького (охолодження).', 'The MS valves connect the IDU gas pipe either to the high pressure line (heating) or to the low pressure line (cooling).'),
        ('Перемикання — плавне, кульовими клапанами з електроприводом.', 'Switching is smooth, by motorised ball valves.')], 'sm2'),
    card('Зовнішній блок', 'Outdoor unit', [
        ('Рахує баланс: якщо холоду потрібно більше, його ТО працює конденсатором; якщо тепла — випарником.', 'It balances the load: if more cooling is needed, its heat exchanger works as a condenser; if more heating — as an evaporator.'),
        ('Далі — чотири режими на анімації. Кольори: червоний — гарячий газ, синій — холодна пара, жовтий — рідина, сірий — лінія без потоку.',
         'Next — the four modes in animation. Colours: red — hot gas, blue — cold vapour, yellow — liquid, grey — a line with no flow.')], 'sm2')), 'fill')

# ================================================================ 10–13 Modes
for n, m in enumerate(('cool', 'heat', 'mc', 'mh'), 1):
    mode_slide(m, n)

# ================================================================ 14 Efficiency of simultaneous operation
S('''%s%s<div class="split" style="grid-template-columns:.8fr 1.2fr;gap:44px;align-items:start">
<div class="grid a" style="gap:22px">%s%s</div>
<div class="grid a" style="gap:22px">%s%s</div></div>''' % (
    st('how', ('ефективність', 'efficiency')), h2('Ефективність одночасної роботи', 'Efficiency of simultaneous operation'),
    kpi('7,8', 'EER одночасної роботи, 8 HP (каталог Midea VRF EU, умови EN 14511: надворі 7 °C DB / 6 °C WB)', 'simultaneous EER, 8 HP (Midea VRF EU catalogue, EN 14511 conditions: 7 °C DB / 6 °C WB outdoors)'),
    table(['8 HP', ('Холод', 'Cooling'), ('Тепло', 'Heating')], [[('Потужність, кВт', 'Capacity, kW'), '22,4', '22,4'], [('Споживання, кВт', 'Power input, kW'), '6,54', '5,01'],
                                                              [('Ефективність', 'Efficiency'), 'EER 3,43', 'COP 4,47']], 'gl c'),
    card('Чому так багато', 'Why so high', [
        ('Корисний результат — і холод, і тепло одночасно, а компресор працює один раз.', 'The useful output is both cooling and heating at once, while the compressor works once.'),
        ('Найвища ефективність — коли холоду й тепла потрібно порівну: ТО зовнішнього блока майже не працює.', 'Efficiency peaks when cooling and heating needs are equal: the outdoor heat exchanger hardly works.'),
        ('Окремо в режимах «лише холод» і «лише тепло» V6R працює як звичайний тепловий насос (EER 3,43, COP 4,47 для 8 HP).', 'In “cooling only” and “heating only” modes V6R works as an ordinary heat pump (EER 3.43, COP 4.47 for 8 HP).')], 'sm2'),
    warn('EER 7,8 — пікове значення для 8 HP за найкращого співвідношення холоду і тепла. Для розрахунку річного споживання беріть SEER і SCOP модуля та реальний профіль навантажень будівлі.',
         'EER 7.8 is the peak value for 8 HP at the best cooling-to-heating ratio. For annual consumption use the module SEER and SCOP and the real building load profile.')), 'fill')

# ================================================================ 15 MS lineup
msrows = [[n, str(g), str(u), str(t), P(c), P(s), str(db), d, P(w)] for n, g, u, t, c, s, db, d, w in MS]
S('''%s%s<div class="msimgs a"><div><img src="%s"><b>MS01</b></div><div><img src="%s"><b>MS04 / MS06</b></div><div><img src="%s"><b>MS08 / MS10 / MS12</b></div></div>%s%s''' % (
    st('ms'), h2('MS-блоки: від одного порту до дванадцяти', 'MS boxes: from one port to twelve'), IMG['ms01'], IMG['ms04'], IMG['ms12'],
    table([('Модель', 'Model'), ('Портів', 'Ports'), ('ВБ на порт', 'IDUs per port'), ('ВБ разом', 'IDUs total'), ('кВт на порт', 'kW per port'), ('кВт разом', 'kW total'),
           'дБ(А)', ('Ш×В×Г, мм', 'W×H×D, mm'), ('кг', 'kg')], msrows, 'gl c sm nw a'),
    note('Техдані V6R, табл. 3-4.12, 2-1.9, 2-1.10. Живлення 220–240 В, 1 ф. Рівень звуку — 1 м під блоком у момент перемикання режиму.',
         'V6R tech data, tables 3-4.12, 2-1.9, 2-1.10. Supply 220–240 V, 1 ph. Sound level — 1 m below the box while it switches mode.')), 'fill')

# ================================================================ 16 MS01
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:40px;align-items:start">
<div>%s<div class="grid g2" style="gap:18px;margin-top:22px">%s%s%s%s</div></div>
<div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('ms', ('MS01', 'MS01')), h2('MS01: один порт на 8 ВБ і 32 кВт', 'MS01: one port for 8 IDUs and 32 kW'),
    DOC('doc_ms01', 'Рис. 3-4.7: до MS01 — до 8 ВБ сумарно до 32 кВт', 'Fig. 3-4.7: up to 8 IDUs totalling up to 32 kW on an MS01', 200),
    kpi('3200', 'кроків кульового клапана', 'ball valve steps', 'sm'), kpi('−15 °C', 'охолодження надворі', 'cooling outdoors', 'sm'),
    kpi('5', 'датчиків витоку на блок', 'leak sensors per box', 'sm'), kpi('10,5 кг', 'стеля або стіна', 'ceiling or wall', 'sm'),
    card('Коли MS01', 'When to use MS01', [
        ('Одна зона з одним режимом: кілька ВБ одного приміщення або великий ВБ на 16–32 кВт.', 'One zone with one mode: several IDUs of one room or a large 16–32 kW IDU.'),
        ('Серверні й техприміщення, яким потрібне охолодження взимку (до −15 °C надворі).', 'Server and tech rooms that need cooling in winter (down to −15 °C outdoors).'),
        ('Приміщення, де потрібен контроль витоку холодоагенту.', 'Rooms where refrigerant leak detection is needed.'),
        ('Компактний (440×195×296 мм), дренаж не потрібен, труби можна підводити з двох боків.', 'Compact (440×195×296 mm), no drain needed, pipes can come from either side.')], 'sm2'),
    warn('Усі ВБ на одному MS01 працюють в одному режимі. Якщо потрібен автоматичний режим (Auto), до MS01 підключають лише один ВБ.',
         'All IDUs on one MS01 run in the same mode. If Auto mode is required, only one IDU may be connected to the MS01.')), 'fill')

# ================================================================ 17 MS04-12 ports
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:36px;align-items:start">
<div class="grid" style="gap:18px">%s%s</div>
<div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('ms', ('MS04–MS12', 'MS04–MS12')), h2('MS04–MS12: порти, групи, об’єднання портів', 'MS04–MS12: ports, groups, merged ports'),
    DOC('doc_ms12', 'Рис. 3-4.8, 3-4.9: до 5 ВБ і 16 кВт на порт; ВБ 16–28 кВт — на два об’єднані порти', 'Fig. 3-4.8, 3-4.9: up to 5 IDUs and 16 kW per port; a 16–28 kW IDU on two merged ports', 220),
    DOC('doc_merge', 'Рис. 3-4.10, 3-4.11: правильно об’єднано 1+2 (ліворуч), неправильно 2+3 (праворуч)', 'Fig. 3-4.10, 3-4.11: correct merge 1+2 (left), wrong merge 2+3 (right)', 240),
    card('Правила портів', 'Port rules', [
        ('Порт = група: до 5 ВБ сумарно до 16 кВт, усі в одному режимі.', 'A port = a group: up to 5 IDUs totalling up to 16 kW, all in one mode.'),
        ('Кілька ВБ на порту — через рефнет FQZHN-01D / 02D (за потужністю ВБ після нього).', 'Several IDUs on a port — via an FQZHN-01D / 02D branch joint (by the IDU capacity after it).'),
        ('ВБ 16–28 кВт — на два порти, об’єднані рефнетом FQZHN-09A. Лише пари 1+2, 3+4, 5+6 … 11+12.', 'A 16–28 kW IDU — on two ports merged with an FQZHN-09A joint. Only pairs 1+2, 3+4, 5+6 … 11+12.'),
        ('Режим Auto потрібен — один ВБ на порт.', 'Auto mode needed — one IDU per port.')], 'sm2'),
    card('Правила системи', 'System rules', [
        ('Кілька MS-блоків в одній системі — паралельно, кожен від свого рефнета.', 'Several MS boxes in one system — in parallel, each from its own branch joint.'),
        ('Колектори DXFQT4 / DXFQT8 — лише після MS; після колектора вже нічого не розгалужують.', 'DXFQT4 / DXFQT8 headers — only downstream of an MS; nothing branches after a header.'),
        ('Від MS до ВБ — не більше 40 м.', 'MS to IDU — 40 m max.')], 'sm2')), 'fill')

# ================================================================ 18 MS placement and leaks
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:36px;align-items:start">
<div class="grid" style="gap:20px">%s%s</div>
<div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('ms', ('розміщення і витік', 'placement and leaks')), h2('Де ставити MS і як захиститися від витоку', 'Where to put the MS and how to guard against leaks'),
    DOC('doc_leak', 'Рис. 3-4.14: витік у найменшому приміщенні — розрахунок A / B', 'Fig. 3-4.14: a leak in the smallest room — the A / B check', 380),
    card('Витік R410A', 'R410A leak', [
        ('Перевірка, як в уроці 7: A (уся заправка) / B (об’єм найменшого приміщення) < 0,44 кг/м³.', 'The check as in lesson 7: A (total charge) / B (volume of the smallest room) < 0.44 kg/m³.'),
        ('Якщо ні — механічна вентиляція: постійна або від датчика витоку. R410A важчий за повітря: увага підвалам.', 'If not — mechanical ventilation: continuous or driven by a leak detector. R410A is heavier than air: watch basements.')], 'sm2'),
    card('Розміщення MS-блока', 'MS box placement', [
        ('Не над приміщеннями з вимогами до тиші: коридори, підсобні, технічні зони.', 'Not above rooms that must be quiet: corridors, utility and technical areas.'),
        ('Між MS і приміщенням з людьми — не менше 5 м труби; без підвісної стелі — звукоізоляція труб.', 'At least 5 m of pipe between the MS and an occupied room; without a false ceiling — insulate the pipes for sound.'),
        ('Шпильки, що тримають подвійну вагу блока; доступ до блока керування: люк ≥ 400 мм, 500 мм з боків.', 'Hanger rods rated for twice the box weight; access to the control box: hatch ≥ 400 mm, 500 mm at the sides.')], 'sm2'),
    card('Датчики на MS01', 'Sensors on an MS01', [
        ('До 5 датчиків витоку на роз’єми CN3–CN7 плати; кількість задають ENC1, S1-1 = ON.', 'Up to 5 leak sensors on board connectors CN3–CN7; set their number with ENC1, S1-1 = ON.'),
        ('Сухий контакт для сигналізації і витяжного вентилятора: при витоку вмикаються тривога й витяжка.', 'A dry contact for an alarm and an exhaust fan: on a leak the alarm and extraction switch on.')], 'sm2')), 'fill')

# ================================================================ 19 HT hydro module
S('''%s%s<div class="split" style="grid-template-columns:.42fr 1.58fr;gap:40px;align-items:center">
<div class="htimg a"><img src="%s"></div>
<div class="grid a" style="gap:20px"><div class="grid g3" style="gap:20px">%s%s%s</div>
<div class="grid g2" style="gap:20px">%s%s</div></div></div>''' % (
    st('hw', ('гідромодуль', 'hydro module')), h2('Високотемпературний гідромодуль: вода 25–80 °C', 'High temperature hydro module: 25–80 °C water'), IMG['ht'],
    kpi('14 кВт', 'індекс 140', 'index 140', 'sm'), kpi('25–80 °C', 'вода: тепла підлога, радіатори, ГВП', 'water: underfloor, radiators, DHW', 'sm'),
    kpi('≤ 100 %', 'гідромодулі від потужності ЗБ', 'hydro modules of ODU capacity', 'sm'),
    card('Як підключати', 'How to connect', [
        ('Лише до рефнетів (від першого і далі), ніколи до MS-блока чи колектора.', 'Only to branch joints (the first one and after), never to an MS box or a header.'),
        ('Труби до гідромодуля — за табл. 3-4.10: для одного модуля 14 кВт — 9,53 / 12,7 мм.', 'Pipes to the hydro module — per table 3-4.10: for one 14 kW module — 9.53 / 12.7 mm.'),
        ('Загальний CR ≤ 200 %; ВБ 50–130 %. Система лише з гідромодулів не допускається.', 'Total CR ≤ 200 %; IDUs 50–130 %. A system of hydro modules only is not allowed.')], 'sm2'),
    card('Траса коротша, ніж без нього', 'Piping is shorter than without it', [
        ('Загалом ≤ 600 м (замість 1000 м).', 'Total ≤ 600 m (instead of 1000 m).'),
        ('До найдальшого: 135 м фактично / 160 м еквівалентно.', 'To the farthest: 135 m actual / 160 m equivalent.'),
        ('Перепад ЗБ–ВБ: 50 м (ЗБ вище) / 40 м (ЗБ нижче); після першого рефнета — 40 м без розширення до 90 м.', 'ODU–IDU height: 50 m (ODU above) / 40 m (ODU below); after the first joint — 40 m with no extension to 90 m.')], 'sm2')), 'fill')

# ================================================================ 20 Technologies: continuous heating and independent HX
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:44px;align-items:start">
<div class="dfw a">%s<p class="cap">%s</p></div>
<div class="grid a" style="gap:22px">%s%s</div></div>''' % (
    st('hw', ('технології', 'technologies')), h2('Безперервне опалення під час відтайки', 'Continuous heating during defrost'),
    '''<svg class="df10" viewBox="0 0 760 420">
<g class="m1"><rect x="40" y="60" width="300" height="260" rx="18"/><text x="190" y="120">%s 1</text><text class="sa" x="190" y="200">%s</text><text class="sb" x="190" y="200">%s</text></g>
<g class="m2"><rect x="420" y="60" width="300" height="260" rx="18"/><text x="570" y="120">%s 2</text><text class="sa" x="570" y="200">%s</text><text class="sb" x="570" y="200">%s</text></g>
<path class="hl10" d="M40 370H720"/><text class="ft" x="380" y="408">%s</text></svg>''' % (
        TS('Модуль', 'Module'), TS('відтайка', 'defrost'), TS('обігрів', 'heating'), TS('Модуль', 'Module'), TS('обігрів', 'heating'), TS('відтайка', 'defrost'),
        TS('Подача тепла у ВБ не переривається', 'Heat supply to the IDUs never stops')),
    T('Модулі комбінованої системи відтають по черзі: поки один у відтайці, інші гріють.', 'The modules of a combined system defrost in turn: while one defrosts, the others heat.'),
    card('Безперервне опалення', 'Continuous heating', [
        ('Лише в системі з двох або трьох модулів: модулі відтають по черзі, до 5 хв кожен, тепло у ВБ подається без перерви.', 'Only in a system of two or three modules: the modules defrost in turn, up to 5 min each, and heat keeps flowing to the IDUs.'),
        ('Заводське налаштування — звичайна реверсивна відтайка (135 с – 9 хв, обігрів зупиняється). Безперервне опалення вмикають DIP-перемикачем S6-2 на платі ЗБ.', 'Factory default is ordinary reverse-cycle defrost (135 s – 9 min, heating stops). Continuous heating is enabled with DIP switch S6-2 on the ODU main PCB.'),
        ('Потрібні ВБ 2-го покоління: DC, випущені після 31.05.2020 (жовта наліпка на упаковці), або AC 2-го покоління.', 'Needs 2nd generation IDUs: DC units made after 31.05.2020 (yellow label on the box) or 2nd generation AC units.')], 'sm2'),
    card('Незалежне керування ТО і компресором', 'Independent control of the HX and the compressor', [
        ('У системі з кількох модулів ТО модуля працює навіть тоді, коли його компресор стоїть.', 'In a multi-module system a module’s heat exchanger keeps working even when its compressor is stopped.'),
        ('Уся площа теплообмінників використовується при частковому навантаженні: нижчий тиск конденсації, вища ефективність.', 'The whole heat exchanger area is used at part load: lower condensing pressure, higher efficiency.')], 'sm2')), 'fill')

# ================================================================ 21 Piping limits
S('''%s%s<div class="split" style="grid-template-columns:1.15fr .85fr;gap:36px;align-items:start">
%s
<div>%s%s</div></div>''' % (
    st('pipe', ('ліміти траси', 'piping limits')), h2('Допустимі довжини і перепади', 'Permitted lengths and height differences'),
    DOC('doc_lim', 'Рис. 3-4.2: система лише з ВБ; MS-блоки паралельно, колектор — лише після MS', 'Fig. 3-4.2: IDU-only system; MS boxes in parallel, header only after an MS', 640),
    table([('Ділянка', 'Section'), ('Ліміт', 'Limit')],
          [[('Уся траса (магістралі від першого рефнета до MS × 2)', 'Total piping (mains from the first joint to the MS × 2)'), '!1000 м'],
           [('Від рефнета ЗБ до найдальшого ВБ, факт. / екв.', 'ODU joint to the farthest IDU, actual / equiv.'), '175 / 200 м'],
           [('Від першого рефнета до найдальшого ВБ', 'First joint to the farthest IDU'), '40 / 90 м'],
           [('Від MS до ВБ', 'MS to IDU'), '40 м'], [('Від модуля до рефнета ЗБ', 'Module to ODU joint'), '10 м'],
           [('Перепад ЗБ–ВБ', 'ODU–IDU height'), '!110 м'], [('Перепад між ВБ', 'Height between IDUs'), '30 м']], 'gl sm c2nw'),
    note('Техдані V6R, табл. 3-4.3. Еквівалентна довжина: рефнет 0,5 м, MS-блок 1 м. З AHU Kit — ті самі довжини, але перепад ЗБ–ВБ 50 / 40 м.',
         'V6R tech data, table 3-4.3. Equivalent length: branch joint 0.5 m, MS box 1 m. With AHU kits — the same lengths, but ODU–IDU height 50 / 40 m.')), 'fill')

# ================================================================ 22 When to upsize
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:40px;align-items:start">
<div class="grid a" style="gap:20px">%s%s</div>
<div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('pipe', ('збільшення діаметрів', 'upsizing')), h2('Коли збільшувати діаметр рідинної труби', 'When to upsize the liquid pipe'),
    card('Рідинна труба магістралі L1 — на типорозмір більша, якщо', 'Main pipe L1 liquid — one size up if', [
        ('еквівалентна довжина до найдальшого ВБ > 90 м;', 'the equivalent length to the farthest IDU > 90 m;'),
        ('ЗБ вище за ВБ більш ніж на 50 м (і тоді маслопідйомна петля на газовій магістралі кожні 10 м);', 'the ODU is more than 50 m above the IDUs (then also an oil return bend on the gas main every 10 m);'),
        ('ЗБ нижче за ВБ більш ніж на 40 м.', 'the ODU is more than 40 m below the IDUs.'),
        ('Збільшують лише один раз, навіть якщо виконано кілька умов.', 'Upsize only once, even if several conditions apply.')], 'sm2'),
    table([('Було, мм', 'Was, mm'), '9,53', '12,7', '15,9', '19,1', '22,2'], [[('Стало, мм', 'Becomes, mm'), '+12,7', '+15,9', '+19,1', '+22,2', '+25,4']], 'gl c'),
    card('Від першого рефнета до найдальшого ВБ 90 м замість 40 м', 'First joint to the farthest IDU 90 m instead of 40 m', [
        ('Кожен ВБ — не далі 40 м від свого рефнета або MS.', 'Each IDU is no more than 40 m from its joint or MS.'),
        ('Різниця між найдальшою і найближчою гілкою від першого рефнета ≤ 40 м.', 'Farthest minus nearest branch from the first joint ≤ 40 m.'),
        ('Внутрішні магістралі від першого рефнета до MS збільшують на типорозмір (табл. 3-4.2); якщо вони стали більші за L1 — збільшують і L1.', 'Inner mains from the first joint to the MS are upsized one step (table 3-4.2); if they become larger than L1, L1 is upsized too.')], 'sm2'),
    warn('Рефнети — лише U-подібні, не трійники; не ближче 500 мм до відводу 90°, іншого рефнета чи прямої ділянки до ВБ.',
         'Branch joints must be U-type, never tees; at least 500 mm from a 90° bend, another joint or the straight run to an IDU.')), 'fill')

# ================================================================ 23 Pipe sizes
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:36px;align-items:start">
<div>%s%s</div>
<div>%s%s</div></div>''' % (
    st('pipe', ('діаметри', 'pipe sizes')), h2('Діаметри трьох труб і рефнети', 'Sizes of the three pipes and branch joints'),
    table([('ЗБ, HP', 'ODU, HP'), ('Рідина', 'Liquid'), ('Газ НТ', 'LP gas'), ('Газ ВТ', 'HP gas'), ('Рефнет A', 'Joint A')],
          [['8', '9,53', '19,1', '15,9', '…-02SB1'], ['10', '9,53', '22,2', '19,1', '…-02SB1'], ['12', '12,7', '28,6', '19,1', '…-03SB1'], ['14–16', '12,7', '28,6', '22,2', '…-03SB1'],
           ['18', '15,9', '28,6', '22,2', '…-03SB1'], ['20–22', '15,9', '28,6', '28,6', '…-03SB1'], ['24', '15,9', '34,9', '28,6', '…-04SB1'], ['26–34', '19,1', '34,9', '28,6', '…-04SB1'],
           ['36', '19,1', '41,3', '28,6', '…-05SB1'], ['38–54', '19,1', '41,3', '34,9', '…-05SB1']], 'gl c sm nw'),
    note('Табл. 3-4.8: магістраль L1 (від рефнета ЗБ до першого рефнета) і перший рефнет FQZHN-…SB1 — за потужністю ЗБ, мм.', 'Table 3-4.8: main pipe L1 (ODU joint to the first joint) and the first FQZHN-…SB1 joint — by ODU capacity, mm.'),
    table([('Σ ВБ після, ×100 Вт', 'Σ IDU after, ×100 W'), ('Рідина', 'Liquid'), ('Газ НТ', 'LP gas'), ('Газ ВТ', 'HP gas'), ('Рефнет', 'Joint')],
          [['< 168', '9,53', '15,9', '12,7', '…-01SB1'], ['168–224', '9,53', '19,1', '15,9', '…-02SB1'], ['224–330', '9,53', '22,2', '19,1', '…-02SB1'],
           ['330–470', '12,7', '28,6', '19,1', '…-03SB1'], ['470–710', '15,9', '28,6', '28,6', '…-03SB1'], ['710–1040', '19,1', '34,9', '28,6', '…-04SB1'], ['≥ 1040', '19,1', '41,3', '28,6', '…-05SB1']], 'gl c sm nw'),
    note('Табл. 3-4.9: магістралі від першого рефнета до MS — за сумою потужностей ВБ після них (без гідромодулів). Від MS до ВБ — дві труби за табл. 3-4.11: < 5,6 кВт — 6,35 / 12,7; 5,6–16 кВт — 9,53 / 15,9; 16–22,4 кВт — 9,53 / 19,1; ≥ 22,4 кВт — 9,53 / 22,2 мм.',
         'Table 3-4.9: mains from the first joint to the MS — by the sum of IDU capacities after them (hydro modules excluded). MS to IDU — two pipes per table 3-4.11: < 5.6 kW — 6.35 / 12.7; 5.6–16 kW — 9.53 / 15.9; 16–22.4 kW — 9.53 / 19.1; ≥ 22.4 kW — 9.53 / 22.2 mm.')), 'fill')

# ================================================================ 24 Example
exrows = [[a, b, c, P(d)] for a, b, c, d in EX_MS]
S('''%s%s<div class="split" style="grid-template-columns:1.2fr .8fr;gap:36px;align-items:start">
<div>%s%s</div>
<div class="grid a" style="gap:18px">%s%s</div></div>''' % (
    st('pipe', ('приклад Midea', 'Midea example')), h2('Приклад з техданих: 42 HP, 4 MS, 2 гідромодулі', 'Tech data example: 42 HP, 4 MS, 2 hydro modules'),
    DOC('doc_ex', 'Рис. 3-4.12: 12 + 14 + 16 HP, 11 ВБ і 2 гідромодулі (N12, N13); у дужках — індекси ВБ', 'Fig. 3-4.12: 12 + 14 + 16 HP, 11 IDUs and 2 hydro modules (N12, N13); IDU indices in brackets', 560),
    note('L1 для 42 HP: 19,1 / 41,3 / 34,9 мм (рідина / газ НТ / газ ВТ), перший рефнет FQZHN-05SB1; три модулі — рефнети ЗБ FQZHW-03SB1.',
         'L1 for 42 HP: 19.1 / 41.3 / 34.9 mm (liquid / LP gas / HP gas), first joint FQZHN-05SB1; three modules — FQZHW-03SB1 ODU joints.'),
    table(['MS', ('Модель', 'Model'), ('ВБ', 'IDUs'), ('кВт', 'kW')], exrows, 'gl c sm'),
    card('Як обрали MS', 'How the MS boxes were chosen', [
        ('MS1, MS2: по 41–42 кВт ≤ 49 кВт — MS04.', 'MS1, MS2: 41–42 kW each ≤ 49 kW — MS04.'),
        ('MS3: два ВБ по 16 кВт у приміщеннях з датчиками витоку — MS01 (32 кВт).', 'MS3: two 16 kW IDUs in rooms with leak sensors — MS01 (32 kW).'),
        ('MS4: один ВБ 14 кВт — MS01. Гідромодулі — на рефнет E, без MS.', 'MS4: one 14 kW IDU — MS01. Hydro modules — on joint E, no MS.')], 'sm2')), 'fill')


# ================================================================ 25 Extra charge
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:40px;align-items:start">
<div><div class="fx a"><h3>%s</h3><p class="fm">R = R1 + R2 + R3</p></div>%s</div>
<div class="grid a" style="gap:20px">%s%s%s</div></div>''' % (
    st('pipe', ('дозаправка', 'extra charge')), h2('Дозаправка R410A: три складові', 'R410A extra charge: three parts'),
    T('Формула з техданих V6R (§8.1)', 'Formula from the V6R tech data (§8.1)'),
    table([('Складова', 'Part'), ('Як рахують', 'How it is counted')],
          [['R1', ('на кожен модуль: 8–10 HP — 2 кг; 12 HP — 2,6; 14 HP — 4,9; 16 HP — 5,5; 18 HP — 5,7 кг', 'per module: 8–10 HP — 2 kg; 12 HP — 2.6; 14 HP — 4.9; 16 HP — 5.5; 18 HP — 5.7 kg')],
           ['R2', ('на кожен MS: MS01 — 0,1 кг; MS04, MS06 — 0,5 кг; MS08–MS12 — 1,0 кг', 'per MS: MS01 — 0.1 kg; MS04, MS06 — 0.5 kg; MS08–MS12 — 1.0 kg')],
           ['R3', ('за рідинними трубами, еквівалентна довжина × кг/м; рефнет = 0,5 м', 'by liquid pipes, equivalent length × kg/m; joint = 0.5 m')]], 'gl sm'),
    table([('Рідина, мм', 'Liquid, mm'), '6,35', '9,53', '12,7', '15,9', '19,1', '22,2', '25,4', '28,6'],
          [[('кг/м', 'kg/m'), '0,022', '0,057', '0,110', '0,170', '0,260', '0,360', '0,520', '0,680']], 'gl c sm nw'),
    card('На що звернути увагу', 'What to watch', [
        ('Крім рідинних труб, рахують R1 — постійну добавку на кожен модуль — і R2 на кожен MS-блок.', 'Besides the liquid pipes, count R1 — a fixed amount per module — and R2 per MS box.'),
        ('Повна заправка A = заводська (8 або 10 кг на модуль) + R. Її і перевіряють на 0,44 кг/м³.', 'The full charge A = factory (8 or 10 kg per module) + R. That is what you check against 0.44 kg/m³.'),
        ('Заправлену кількість записують на ЗБ.', 'Record the charged amount on the ODU.')], 'sm2'),
    '<div class="fx"><h3>%s</h3><p class="fm">%s</p><p class="fm">%s</p></div>' % (T('Приклад з техданих: 12 + 14 + 16 HP, 2 × MS04, 2 × MS01', 'Tech data example: 12 + 14 + 16 HP, 2 × MS04, 2 × MS01'),
        U('R1 = 2,6 + 4,9 + 5,5 = <b>13,0 кг</b>'), T('R2 = 2 × 0,5 + 2 × 0,1 = <b>1,2 кг</b>; R3 — за довжинами рідинних труб', 'R2 = 2 × 0.5 + 2 × 0.1 = <b>1.2 kg</b>; R3 — by liquid pipe lengths'))), 'fill')

# ================================================================ 26 Checklist
take = [('Рекуперація — коли будівля довго й одночасно потребує холоду і тепла; інакше досить V8.', 'Heat recovery — when the building needs cooling and heating at the same time for long periods; otherwise V8 is enough.'),
        ('CR: 200 % (1 модуль), 150 % (2), 130 % (3); з гідромодулем — до 200 %, гідромодулі ≤ 100 % ЗБ.', 'CR: 200 % (1 module), 150 % (2), 130 % (3); with a hydro module — up to 200 %, hydro modules ≤ 100 % of ODU.'),
        ('MS: порт ≤ 5 ВБ і 16 кВт, один режим на порт; 16–28 кВт — порти 1+2, 3+4…; MS01 — 8 ВБ, 32 кВт, холод до −15 °C, витік.', 'MS: port ≤ 5 IDUs and 16 kW, one mode per port; 16–28 kW — ports 1+2, 3+4…; MS01 — 8 IDUs, 32 kW, cooling to −15 °C, leaks.'),
        ('MS — над коридорами, ≥ 5 м труби до приміщення, люк для сервісу; від MS до ВБ ≤ 40 м.', 'MS — above corridors, ≥ 5 m of pipe to an occupied room, a service hatch; MS to IDU ≤ 40 m.'),
        ('Траса 1000 м (магістралі до MS × 2), 175 / 200 м, 40 / 90 м, перепад 110 / 30 м; з гідромодулем — 600 м і 50 / 40 м.', 'Piping 1000 m (mains to MS × 2), 175 / 200 m, 40 / 90 m, height 110 / 30 m; with a hydro module — 600 m and 50 / 40 m.'),
        ('Дозаправка R = R1 + R2 + R3; A / B < 0,44 кг/м³ у найменшому приміщенні.', 'Extra charge R = R1 + R2 + R3; A / B < 0.44 kg/m³ in the smallest room.')]
S('%s%s<div class="tk a">%s</div>' % (tag('Висновки', 'Conclusions'), h2('Чек-лист проєктувальника V6R', 'V6R designer checklist'),
                                      ''.join('<div class="ti"><em>%d</em><p>%s</p></div>' % (i + 1, T(u, e)) for i, (u, e) in enumerate(take))))

# ================================================================ 27 Q&A
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('15 хвилин', '15 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім тест на 10 запитань.', 'First your questions, then a 10-question test.')), 'divider')

# ================================================================ 28 Thanks
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:60px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('Техдані Midea V6R і допомога з підбором — у вашого менеджера Ромстал.',
                                  'Midea V6R tech data and selection support are available from your Romstal manager.'), LOGO), 'divider')

CSS = ''.join(open(os.path.join(HERE, f)).read() for f in ('deck.css', 'lesson0.css', 'lesson3.css', 'lesson5.css', 'lesson6.css', 'lesson7.css', 'lesson10.css'))
JS = open(os.path.join(HERE, 'deck.js')).read().replace(
    '<span class="l-uk">Урок 0 · Що таке VRF-система</span><span class="l-en">Lesson 0 · What is a VRF system</span>',
    '<span class="l-uk">Урок 10 · Midea V6R: VRF з рекуперацією теплоти</span><span class="l-en">Lesson 10 · Midea V6R: heat recovery VRF</span>')
assert 'Урок 10' in JS
html = '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Урок 10. Midea V6R: VRF з рекуперацією теплоти</title>
<style>%s</style><style>%s</style></head><body>
<div id="stage">%s</div>
<div id="ui"><button id="lang" type="button" title="UA / EN"><span class="l-uk">UA · <b>EN</b></span><span class="l-en"><b>UA</b> · EN</span></button></div>
<div id="nav"><button id="prev" type="button" aria-label="Back">&#9664;</button><input id="seek" type="range" min="1" value="1" aria-label="Slide"><span id="pg"></span><button id="next" type="button" aria-label="Next">&#9654;</button></div><div id="progress"></div><div id="counter"></div>
<script>var LOGO="%s";</script>
<script type="text/plain" id="anim-uk"></script>
<script type="text/plain" id="anim-en"></script>
<script>%s</script>
</body></html>''' % (FONT, CSS, '\n'.join(slides), LOGO, JS)
open(OUT, 'w').write(html)
print('slides', len(slides), 'bytes', len(html))
