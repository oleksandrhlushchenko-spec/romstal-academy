#!/usr/bin/env python3
"""Урок 5 · Midea V9 VRF (R32): лінійка, конструкція, безпека R32 з SV box, проєктування. Запуск: python3 build.py [out.html]
Джерела (усі PDF лежать поруч у src/, оригінали на Drive у папці VRF > V9 > Інструкції):
  • Technical Manual Midea VRF V9 EU R32, 2026-12-10 V4 (EN, 161 с., Drive 1dFtQZ3hXZKXJmqEef5-Ck5Nnls3FrrEK): характеристики, комбінації,
    коефіцієнт під’єднання, SV box, ліміт заправки R32, траси, діаметри, дозаправка, повітропроводи, налаштування SV box.
  • Service Manual Midea VRF V9 EU R32, 2026-08-25 V4 (EN, 282 с., Drive 1GpY3sXYt3u4f3vFhezuV7ER5iJXGbaWx): холодильний контур, вузли,
    керування EEV (охолодження електроніки EEVQ/EEVD), відтайка, тихі режими, обмеження потужності, налаштування відсічення.
  • Product Brochure Midea VRF V9 R32, 2026-09 V3 (Drive 1BSU9VDmSi6brLDe9WzvM71cYxNSaWaGB): рисунки конструкції, лінійка, пульти.
  • Каталог Romstal VRF V8 2026 (/mnt/project-files/…print (1).pdf): дані V8 PRO для порівняння.
Рисунки: crop_figures.py -> img/doc_*.webp, img/odu.webp. Генератор і стиль з уроку 11, додатки в lesson12.css."""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, 'assets')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lesson12-midea-v9.html')


def b64(path, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())


LOGO = b64('/mnt/project-files/brand/romstal-logo.png', 'image/png')
FONT = open(os.path.join(A, 'font.css')).read()
PH = {k: b64(os.path.join(HERE, 'photos', k + '.jpg'), 'image/jpeg') for k in ('p1', 'p2', 'q3')}
IMG = {os.path.splitext(f)[0]: b64(os.path.join(HERE, 'img', f), 'image/webp') for f in os.listdir(os.path.join(HERE, 'img')) if f.endswith('.webp')}


def T(uk, en):
    return '<span class="l-uk">%s</span><span class="l-en">%s</span>' % (uk, en)


def TS(uk, en):
    return '<tspan class="l-uk">%s</tspan><tspan class="l-en">%s</tspan>' % (uk, en)


def DOC(k, uk, en_, mh=600, extra=''):
    """a figure cut from the Midea documentation (img/doc_*.webp), with a short source line"""
    st = 'style="max-height:%dpx"' % mh
    if 'uk_' + k in IMG:   # Ukrainian labels (translate_figs.py) in UA, the original figure in EN
        im = '<img class="l-uk" src="%s" %s><img class="l-en" src="%s" %s>' % (IMG['uk_' + k], st, IMG[k], st)
    else: im = '<img src="%s" %s>' % (IMG[k], st)
    return '<div class="docimg a" %s>%s<span>%s</span></div>' % (extra, im, T(uk, en_))


def tag(uk, en, cls=''):
    return '<div class="a"><span class="tag %s">%s</span></div>' % (cls, T(uk, en))


def h2(uk, en):
    return '<h2 class="a">%s</h2>' % T(uk, en)


def note(uk, en):
    return '<p class="note a">%s</p>' % T(uk, en)


def en(x):
    x = re.sub(r'(\d),(\d)', r'\1.\2', x)
    for a, b in ((' кВт', ' kW'), ('кВт', 'kW'), (' мм', ' mm'), (' м³/год', ' m³/h'), (' м³', ' m³'), (' м', ' m'), (' кг', ' kg'),
                 (' МПа', ' MPa'), (' Па', ' Pa'), (' м²', ' m²'), (' Вт', ' W'), (' год', ' h'), ('до ', 'to '), ('від ', 'from '), (' В', ' V'), (' А', ' A'), (' см³', ' cm³')):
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
    'rng': ('Лінійка', 'Range'),
    'tec': ('Технології', 'Technology'),
    'r32': ('R32 і безпека', 'R32 and safety'),
    'des': ('Проєктування', 'Design'),
    'ins': ('Монтаж і керування', 'Installation and controls'),
    'fin': ('Практика', 'Practice'),
}


def st(k, extra=None):
    u, e = SEC[k]
    if extra:
        u, e = u + ' · ' + extra[0], e + ' · ' + extra[1]
    return tag(u, e)


def f2(v):
    return fmt(v, 2)


# ================================================================ data: V9 (TM tab. 2-1.1…2-1.3, 1-5.2, 3-8.3)
# HP, model, cool kW, cool kW in, EER, SEER, heat rated kW in, COP, SCOP, heat max kW, max IDU, factory charge kg, liquid/gas mm, dB(A), kg, combination
V9 = [
    (8, 'MV9-252WV2RN8E', 25.2, 6.3, 4.00, 8.58, 5.5, 4.55, 4.88, 27, 13, 6.7, '12,7 / 25,4', 58, '207', ''),
    (10, 'MV9-280WV2RN8E', 28, 7.9, 3.55, 8.38, 6.3, 4.45, 4.89, 31.5, 16, 6.7, '12,7 / 25,4', 58, '207', ''),
    (12, 'MV9-335WV2RN8E', 33.5, 9.7, 3.45, 8.18, 8.1, 4.15, 4.80, 37.5, 19, 6.7, '12,7 / 25,4', 61, '207', ''),
    (14, 'MV9-400WV2RN8E', 40, 12.1, 3.30, 8.13, 9.9, 4.05, 4.80, 45, 23, 8.5, '15,9 / 28,6', 63, '224', ''),
    (16, 'MV9-450WV2RN8E', 45, 14.5, 3.10, 8.00, 11.3, 4.00, 4.76, 50, 26, 8.5, '15,9 / 28,6', 65, '224', ''),
    (18, 'MV9-500WV2RN8E', 50, 13.3, 3.75, 8.53, 11.1, 4.50, 4.93, 56, 29, 13.4, '15,9 / 31,8', 61, '207+207', '8+10'),
    (20, 'MV9-560WV2RN8E', 56, 15.8, 3.55, 8.44, 12.6, 4.45, 4.91, 63, 33, 13.4, '19,1 / 31,8', 61, '207+207', '10+10'),
    (22, 'MV9-615WV2RN8E', 61.5, 17.6, 3.49, 8.36, 14.4, 4.28, 4.86, 69, 36, 13.4, '19,1 / 31,8', 63, '207+207', '10+12'),
    (24, 'MV9-670WV2RN8E', 67, 19.4, 3.45, 8.29, 16.1, 4.15, 4.82, 75, 39, 13.4, '19,1 / 31,8', 64, '207+207', '12+12'),
    (26, 'MV9-730WV2RN8E', 73, 21.7, 3.37, 8.21, 17.8, 4.09, 4.82, 81.5, 43, 15.2, '22,2 / 38,1', 65, '207+224', '12+14'),
    (28, 'MV9-785WV2RN8E', 78.5, 23.8, 3.30, 8.17, 19.4, 4.05, 4.82, 87.5, 46, 17, '22,2 / 38,1', 66, '224+224', '14+14'),
    (30, 'MV9-850WV2RN8E', 85, 26.6, 3.19, 8.09, 21.1, 4.02, 4.83, 95, 50, 17, '22,2 / 38,1', 67, '224+224', '14+16'),
    (32, 'MV9-900WV2RN8E', 90, 29.0, 3.10, 8.01, 22.5, 4.00, 4.83, 100, 53, 17, '22,2 / 38,1', 68, '224+224', '16+16'),
]
V = {r[0]: r for r in V9}
for r in V9:   # EER = capacity / input (TM rounding)
    assert abs(r[2] / r[3] - r[4]) < 0.06, r
assert [r[10] for r in V9] == [13, 16, 19, 23, 26, 29, 33, 36, 39, 43, 46, 50, 53]
# V8 PRO (Romstal VRF V8 catalogue 2026, p.4): kW -> (SEER, SCOP, max IDU, kg, width mm, modules)
PRO = {45: (6.83, 4.27, 26, 215, 940), 56: (6.63, 4.20, 33, 295, 1340), 67: (6.14, 4.32, 39, 315, 1340), 85: (5.93, 4.20, 50, 396, 1880), 90: (5.78, 4.20, 53, 396, 1880)}
V9K = {r[2]: r for r in V9}
CMP = [(k, V9K[k][5], PRO[k][0], V9K[k][8], PRO[k][1]) for k in (45, 56, 67, 85, 90)]
GAIN = [(v - p) / p * 100 for _, v, p, _, _ in CMP]
assert 17 < min(GAIN) and max(GAIN) < 39, GAIN
# SV box (TM tab. 2-1.4)
SVB = [('N8SV-01A', 1, 9, 9, '33,5', '33,5', '720×295×780', 25), ('N8SV-04A', 4, 5, 20, '16', '64', '720×295×780', 28.6),
       ('N8SV-06A', 6, 5, 30, '16', '96', '920×295×780', 37.4), ('N8SV-08A', 8, 5, 40, '16', '96', '920×295×780', 39.9)]
# R32 charge limit (TM selection flowchart): Mmax = 0.5 × LFL × Hr × A, LFL(R32) = 0.307 kg/m³
LFL = 0.307
def mmax(hr, a):
    return 0.5 * LFL * hr * a
# additional charge (TM tab. 3-8.1), kg per m of liquid pipe
ADD = [('6,35', 0.019), ('9,52', 0.049), ('12,7', 0.096), ('15,9', 0.153), ('19,1', 0.236), ('22,2', 0.317), ('25,4', 0.424)]
# worked example, 16+16 HP: equivalent liquid lengths per diameter (illustrative layout)
EXL = [('19,1', 0.236, 40), ('15,9', 0.153, 30), ('12,7', 0.096, 20), ('9,52', 0.049, 60), ('6,35', 0.019, 50)]
R1 = sum(k * l for _, k, l in EXL)
NSV = 3
R3 = 0.5 * NSV
RADD = R1 + R3
RT = V[32][11] + RADD
assert abs(R1 - 19.84) < 0.01 and RADD < 62.82 and RT < 79.82
HR, AROOM = 2.7, 15
MM15 = mmax(HR, AROOM)
AFULL = RT / (0.5 * LFL * HR)
assert abs(MM15 - 6.22) < 0.01 and abs(AFULL - 92.5) < 0.5
# SV box port example: N8SV-04A port, 3 cassettes 2.8+3.6+4.5 kW = 10.9 kW <= 16 kW


# ================================================================ SVG: SV box leak cut-off (animated)
def sv_svg():
    o = []
    # outdoor unit
    o.append('<rect x="40" y="150" width="190" height="250" rx="16" class="odu9"/>' + ''.join('<path d="M62 %d H208" class="odul"/>' % y for y in range(190, 380, 26)))
    o.append('<text x="135" y="438" class="ut">%s</text>' % TS('Зовнішній блок V9', 'V9 outdoor unit'))
    # main pipes to SV box
    o.append('<path d="M230 250 H600" class="pq t-hot"/><path d="M230 300 H600" class="pq t-cold"/>')
    o.append('<path d="M230 250 H600" class="flw"/><path d="M600 300 H230" class="flw"/>')
    o.append('<text x="415" y="225" class="tsm">%s</text><text x="415" y="345" class="tsm">%s</text>' % (TS('газ', 'gas'), TS('рідина', 'liquid')))
    # SV box
    o.append('<rect x="600" y="140" width="230" height="270" rx="14" class="svb"/>')
    o.append('<text x="715" y="125" class="ut">SV box N8SV-04A</text>')
    ys = [175, 245, 315, 385]
    for i, y in enumerate(ys):
        lk = ' lkp' if i == 2 else ''
        o.append('<g class="port%s"><path d="M830 %d H1250" class="pq t-mid thin2"/><path d="M830 %d H1250" class="flw fsm"/>'
                 '<g class="vlv"><path d="M790 %d l-22 -16 v32 z M790 %d l22 -16 v32 z"/></g></g>' % (lk, y, y, y, y))
        o.append('<text x="700" y="%d" class="tsm pl">%s %d</text>' % (y + 7, TS('порт', 'port'), i + 1))
    # indoor units
    for i, y in enumerate(ys):
        o.append('<rect x="1250" y="%d" width="140" height="46" rx="10" class="idu9"/>' % (y - 23))
        o.append('<text x="1320" y="%d" class="tsm dk">%s</text>' % (y + 7, TS('ВБ %d' % (i + 1), 'IDU %d' % (i + 1))))
    # leak at IDU 3 + sensor (to the right of IDU 3, clear of IDU 4)
    y = ys[2]
    o.append('<g class="lk"><circle cx="1428" cy="%d" r="18" class="puff"/><circle cx="1458" cy="%d" r="12" class="puff p2"/><text x="1530" y="%d" class="lkt">%s</text></g>' % (y - 30, y - 50, y - 36, TS('витік!', 'leak!')))
    o.append('<g class="sns"><rect x="1410" y="%d" width="66" height="36" rx="8"/><text x="1443" y="%d">%s</text></g>' % (y + 2, y + 26, TS('датчик', 'sensor')))
    o.append('<path d="M1500 %d C1560 %d 1560 470 1250 470 H800 V%d" class="sig"/>' % (y + 20, y + 20, ys[3] + 30))
    o.append('<g class="lk"><text x="1040" y="500" class="lkt2">%s</text></g>' % TS('сигнал → клапани порту 3 закриваються', 'signal → port 3 valves close'))
    return '<svg class="svs" viewBox="20 90 1580 430">%s</svg>' % ''.join(o)


# ================================================================ SVG: SEER bars V9 vs V8 PRO at equal capacity
def seer_svg():
    o = []
    x0, y0, h, w = 120, 380, 330, 100
    top = 9.0
    for i, (k, v, p, _, _) in enumerate(CMP):
        x = x0 + i * 290
        for j, (val, cls) in enumerate(((p, 'bp8'), (v, 'bv9'))):
            hh = val / top * h
            o.append('<rect x="%d" y="%.0f" width="%d" height="%.0f" rx="8" class="%s"/>' % (x + j * (w + 14), y0 - hh, w, hh, cls))
            o.append('<text x="%d" y="%.0f" class="bvl">%s</text>' % (x + j * (w + 14) + w / 2, y0 - hh - 12, TS(f2(val), ('%.2f' % val))))
        o.append('<text x="%d" y="%d" class="bxl">%s</text>' % (x + w + 7, y0 + 40, TS('%s кВт' % fmt(k, 0), '%d kW' % k)))
        o.append('<text x="%d" y="%d" class="bgn">+%d %%</text>' % (x + w + 7, y0 + 90, round(GAIN[i])))
    o.append('<path d="M100 %d H1560" class="lax"/>' % y0)
    o.append('<rect x="130" y="-40" width="30" height="24" class="bp8"/><text x="172" y="-20" class="blg">V8 PRO (R410A)</text>')
    o.append('<rect x="520" y="-40" width="30" height="24" class="bv9"/><text x="562" y="-20" class="blg">V9 (R32)</text>')
    o.append('<text x="1540" y="-20" class="blg" text-anchor="end">SEER</text>')
    return '<svg class="bars" viewBox="80 -70 1500 560">%s</svg>' % ''.join(o)


# ================================================================ 1 Title
S('''
<div class="title-grid">
 <div>
  %s
  <h1 class="a" style="margin-top:46px;font-size:84px">%s</h1>
  <p class="lead a" style="margin-top:28px">%s</p>
  <div class="bdgs a" style="margin-top:38px">%s%s%s%s</div>
 </div>
 <div class="hero a"><img src="%s" style="max-height:800px"></div>
</div>''' % (tag('Урок 5 · Для проєктувальників', 'Lesson 5 · For design engineers', 'grad'),
             T('Midea <span class="c">V9 VRF</span> на R32', 'Midea <span class="c">V9 VRF</span> on R32'),
             T('Дев’яте покоління модульних VRF Midea: лінійка 25–90 кВт, нові технології, безпека R32 з SV box, правила проєктування і заправки',
               'The ninth generation of Midea modular VRF: 25–90 kW range, new technology, R32 safety with the SV box, design and charging rules'),
             badge('8–32', 'HP, до 2 модулів', 'HP, up to 2 modules'), badge('8,6', 'SEER до', 'SEER up to'),
             badge('−30 °C', 'обігрів', 'heating'), badge('53', 'внутр. блоки', 'indoor units'), IMG['odu']), 'title')

# ================================================================ 2 Agenda
agenda = [('5', 'Що таке V9 і де його місце', 'What V9 is and where it fits'), ('10', 'Лінійка, комбінації, порівняння з V8 PRO', 'Range, combinations, comparison with V8 PRO'),
          ('12', 'Технології: теплообмінник 310°, ShieldBox, охолодження електроніки, контур', 'Technology: 310° coil, ShieldBox, electronics cooling, circuit'),
          ('15', 'R32 і безпека: SV box, відсічення, ліміт заправки', 'R32 and safety: SV box, cut-off, charge limit'),
          ('13', 'Проєктування: траси, діаметри, дозаправка', 'Design: piping, sizes, additional charge'), ('5', 'Монтаж, керування, чек-лист', 'Installation, controls, checklist')]
ag = ''.join('<div class="ag"><em>%s\'</em>%s</div>' % (m, T(u, e)) for m, u, e in agenda)
S('%s%s<div class="agenda a">%s</div><div class="ag qa a" style="margin-top:22px;max-width:820px"><em>30\'</em>%s</div>%s' % (
    tag('План уроку · 1,5 год', 'Lesson plan · 1.5 h'), h2('Що розберемо сьогодні', 'What we will cover today'), ag, T('Запитання та тест', 'Q&A and test'),
    note('Цифри — з документації Midea: V9 Technical Manual EU R32 (2026-12), Service Manual (2026-08), брошура V9 (2026-09). Дані V8 PRO — з каталогу Ромстал VRF V8 2026.',
         'Figures come from Midea documentation: V9 Technical Manual EU R32 (2026-12), Service Manual (2026-08), V9 brochure (2026-09). V8 PRO data comes from the Romstal VRF V8 2026 catalogue.')))

# ================================================================ 3 What is V9
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:40px;align-items:start"><div class="kp a">%s%s%s%s</div><div>%s%s</div></div>''' % (
    st('in'), h2('V9 — модульний VRF на R32', 'V9 is a modular VRF on R32'),
    kpi('25,2–90 кВт', '5 модулів 8–16 HP і 8 комбінацій із двох модулів до 32 HP', '5 modules 8–16 HP and 8 two-module combinations up to 32 HP'),
    kpi('R32', 'GWP 675 — утричі нижче за R410A (2088); заправка 6,7–8,5 кг на модуль', 'GWP 675, three times lower than R410A (2088); 6.7–8.5 kg per module'),
    kpi('SEER 8,0–8,6', 'SCOP 4,8–4,9: сезонна ефективність вища, ніж у V8 PRO', 'SCOP 4.8–4.9: higher seasonal efficiency than V8 PRO'),
    kpi('SV box', 'нова деталь системи: клапани відсічення R32 на кожному порту', 'a new system part: R32 shut-off valves on every port'),
    card('Що нового для проєктувальника', 'What is new for the designer', [
        ('R32 належить до класу A2L (слабко горючий), тому кількість фреону обмежується площею приміщень.', 'R32 is class A2L (mildly flammable), so the refrigerant amount is limited by room areas.'),
        ('Внутрішні блоки під’єднуються через SV box: при витоку закривається порт, і в приміщення може потрапити лише фреон цього порту.', 'Indoor units connect through an SV box: on a leak the port closes, so only that port’s refrigerant can reach the room.'),
        ('Датчики витоку в кожному внутрішньому блоці або в приміщенні.', 'Leak sensors in every indoor unit or room.'),
        ('Решта логіки знайома з V8: коефіцієнт під’єднання, рефнети, траси до 1200 м.', 'The rest is familiar from V8: combination ratio, branch joints, piping up to 1200 m.')], 'sm2'),
    note('V9 представлено в березні 2026 р. (виставка MCE, Мілан). Моделі в уроці — назви Midea (MV9-…WV2RN8E), кодів Ромстал поки немає.',
         'V9 was introduced in March 2026 (MCE show, Milan). Models in this lesson use Midea names (MV9-…WV2RN8E); Romstal codes are not assigned yet.')), 'fill')

# ================================================================ 4 Range: singles
rows = [['%d HP' % r[0], r[1], fmt(r[2]), fmt(r[9]), f2(r[5]), f2(r[8]), str(r[10]), fmt(r[11]), r[12], str(r[13]), r[14]] for r in V9[:5]]
S('%s%s%s%s%s' % (
    st('rng', ('модулі', 'modules')), h2('П’ять модулів 8–16 HP в одному корпусі', 'Five 8–16 HP modules in one casing'),
    DOC('doc_odus', 'Брошура V9: модулі 8–16 HP і комбінації 18–32 HP', 'V9 brochure: 8–16 HP modules and 18–32 HP combinations', 230),
    table([('HP', 'HP'), ('Модель', 'Model'), ('Холод, кВт', 'Cool, kW'), ('Тепло макс., кВт', 'Heat max, kW'), 'SEER', 'SCOP', ('Макс. ВБ', 'Max IDU'),
           ('R32, кг', 'R32, kg'), ('Труби, мм', 'Pipes, mm'), ('дБ(А)', 'dB(A)'), ('кг', 'kg')], rows, 'gl c sm'),
    note('Усі модулі — 960 × 1760 × 840 мм, 380–415 В 3N~ 50 Гц, один DC-інверторний компресор і один DC-вентилятор. Номінальний обігрів дорівнює холоду; максимальний вищий на 7–13 %.',
         'All modules are 960 × 1760 × 840 mm, 380–415 V 3N~ 50 Hz, one DC inverter compressor and one DC fan. Rated heating equals cooling; maximum is 7–13 % higher.')), 'fill')

# ================================================================ 5 Range: combinations
rows = [['%d HP' % r[0], r[15], fmt(r[2]), fmt(r[9]), f2(r[5]), f2(r[8]), str(r[10]), fmt(r[11]), r[12], str(r[13])] for r in V9[5:]]
S('''%s%s<div class="split" style="grid-template-columns:1.5fr .5fr;gap:30px;align-items:start"><div>%s</div><div class="kp a">%s%s%s</div></div>''' % (
    st('rng', ('комбінації', 'combinations')), h2('Комбінації 18–32 HP: два модулі', 'Combinations 18–32 HP: two modules'),
    table([('HP', 'HP'), ('Модулі', 'Modules'), ('Холод, кВт', 'Cool, kW'), ('Тепло макс., кВт', 'Heat max, kW'), 'SEER', 'SCOP', ('Макс. ВБ', 'Max IDU'),
           ('R32, кг', 'R32, kg'), ('Труби, мм', 'Pipes, mm'), ('дБ(А)', 'dB(A)')], rows, 'gl c sm nw'),
    kpi('2', 'модулі максимум; рефнет ЗБ FQZHW-02N1E', 'modules at most; ODU joint FQZHW-02N1E'),
    kpi('90 кВт', 'найбільша система', 'the largest system'),
    kpi('W1 ≥ W2', 'більший модуль — головний', 'the larger module is the master')), 'fill')

# ================================================================ 6 V9 vs V8 PRO
rows = [[('%d кВт' % k, '%d kW' % k), '%d HP' % next(r[0] for r in V9 if r[2] == k), ('+' + f2(v), '+%.2f' % v), f2(p), ('+' + f2(sv), '+%.2f' % sv), f2(sp),
         str(V9K[k][10]), str(PRO[k][2])] for k, v, p, sv, sp in CMP]
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:34px;align-items:start"><div><div class="a card svgc">%s</div>%s</div><div>%s</div></div>''' % (
    st('rng', ('порівняння', 'comparison')), h2('V9 проти V8 PRO при однаковій потужності', 'V9 vs V8 PRO at equal capacity'), seer_svg(),
    card('Як читати', 'How to read it', [
        ('SEER V9 на 17–39 % вищий, SCOP — на 11–17 % вищий: менше річне споживання.', 'V9 SEER is 17–39 % higher and SCOP 11–17 % higher: lower annual consumption.'),
        ('Від 50 кВт V9 — це два модулі по 960 мм, а V8 PRO — один модуль 1340–1880 мм. Перевірте місце на даху.', 'From 50 kW V9 is two 960 mm modules while V8 PRO is one 1340–1880 mm module. Check the roof space.'),
        ('V8 PRO лишається вибором для систем понад 90 кВт (до 270 кВт із трьох модулів) і там, де R32 обмежує площа приміщень.', 'V8 PRO stays the choice for systems above 90 kW (up to 270 kW with three modules) and where room areas limit R32.')], 'sm2'),
    table([('Потужність', 'Capacity'), ('V9', 'V9'), ('SEER V9', 'SEER V9'), ('SEER PRO', 'SEER PRO'), ('SCOP V9', 'SCOP V9'), ('SCOP PRO', 'SCOP PRO')], [r[:6] for r in rows], 'gl c nw')), 'fill')

# ================================================================ 7 Operating range and frost factors
FROST = [(-7, 0.94), (-5, 0.93), (-2, 0.89), (0, 0.80), (2, 0.83), (5, 0.88), (7, 1.0)]
S('''%s%s<div class="split" style="grid-template-columns:.9fr 1.1fr;gap:40px;align-items:start"><div class="kp a">%s%s%s</div><div>%s%s%s</div></div>''' % (
    st('rng', ('робочий діапазон', 'operating range')), h2('Робочий діапазон і поправка на відтайку', 'Operating range and defrost correction'),
    kpi('−15…+55 °C', 'охолодження за зовнішньою температурою (сухий термометр)', 'cooling by outdoor dry-bulb temperature'),
    kpi('−30…+30 °C', 'обігрів за зовнішньою температурою (вологий термометр)', 'heating by outdoor wet-bulb temperature'),
    kpi('0,80', 'найгірша поправка на іній при 0 °C і 85 % вологості', 'the worst frost factor, at 0 °C and 85 % RH'),
    table([('t на вході ТО, °C (RH 85 %)', 'Coil inlet t, °C (RH 85 %)')] + [('%d' % t).replace('-', '−') for t, _ in FROST],
          [[('Поправка на іній', 'Frost factor')] + [f2(k) for _, k in FROST]], 'gl c'),
    note('TM, табл. 2-8.21: таблиці теплопродуктивності не враховують іній і відтайку. Розрахункова потужність = значення з таблиці × поправка.',
         'TM, tab. 2-8.21: heating capacity tables do not include frost and defrost. Design capacity = table value × factor.'),
    card('Приклад', 'Example', [
        ('16 HP: номінал 45 кВт. Якщо за таблицею при −2 °C блок дає 40 кВт, розрахункова потужність — 40 × 0,89 = 35,6 кВт.', '16 HP: 45 kW rated. If the table gives 40 kW at −2 °C, design capacity is 40 × 0.89 = 35.6 kW.'),
        ('Найбільше втрачаємо біля 0 °C при високій вологості — типова київська зима.', 'The largest loss is near 0 °C at high humidity, a typical Kyiv winter.')], 'sm2')), 'fill')

# ================================================================ 8 310° heat exchanger + service panel
S('''%s%s<div class="grid g2 a" style="gap:34px;align-items:start"><div>%s%s</div><div>%s%s</div></div>''' % (
    st('tec', ('теплообмінник', 'heat exchanger')), h2('Теплообмінник 310° G-типу і компактний щит', '310° G-type coil and compact control box'),
    DOC('doc_hx310', 'Брошура: щит менший на 70 %, площа теплообмінника більша на 32 %', 'Brochure: control box 70 % smaller, coil area 32 % larger', 330),
    card('Що це дає', 'What it brings', [
        ('Теплообмінник огинає корпус на 310°: більша площа обдуву при тій самій площі блока 960 × 840 мм.', 'The coil wraps 310° around the casing: more face area on the same 960 × 840 mm footprint.'),
        ('Краще відведення тепла в спеку, охолодження до +55 °C; місце звільнив щит ShieldBox, менший на 70 %.', 'Better heat rejection in hot weather, cooling to +55 °C; the space was freed by the ShieldBox, 70 % smaller.')], 'sm2'),
    DOC('doc_panel', 'Брошура: передня панель відкривається одним гвинтом і повертається', 'Brochure: the front panel opens with one screw and swings aside', 330),
    card('Сервіс', 'Service', [
        ('Доступ до щита і компресора — через одну панель; щит має віконце для індикації і відкидну кришку.', 'One panel gives access to the control box and compressor; the box has an inspection window and a flip-up cover.')], 'sm2')), 'fill')

# ================================================================ 9 ShieldBox II
S('''%s%s<div class="split" style="grid-template-columns:1.15fr .85fr;gap:34px;align-items:start"><div>%s</div><div>%s%s</div></div>''' % (
    st('tec', ('ShieldBox II', 'ShieldBox II')), h2('ShieldBox II: герметичний щит IP68 з трьома зонами', 'ShieldBox II: sealed IP68 box with three zones'),
    DOC('doc_zones', 'Брошура: зони Function, Drive і Power', 'Brochure: Function, Drive and Power zones', 520),
    DOC('doc_ip68', 'IP68: пилонепроникний, витримує тривале занурення у воду', 'IP68: dust-tight, withstands long immersion in water', 240),
    card('Три зони', 'Three zones', [
        ('Функціональна: кришка, віконце, клеми зовнішніх з’єднань — монтажник працює тут.', 'Function: cover, window and terminals for field wiring: the installer works here.'),
        ('Приводна: інверторна плата в литому алюмінієвому корпусі IP68, до плат не доторкнутися.', 'Drive: the inverter board in a die-cast aluminium IP68 housing, no access to boards.'),
        ('Силова: живлення без нейтралі, без контакту з проводами.', 'Power: supply without neutral, no contact with wires.'),
        ('Для об’єктів біля моря, пилових цехів і дахів з опадами.', 'For seaside sites, dusty plants and roofs exposed to weather.')], 'sm2')), 'fill')

# ================================================================ 10 Phase-change cooling of electronics
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:34px;align-items:start"><div>%s</div><div>%s%s</div></div>''' % (
    st('tec', ('охолодження електроніки', 'electronics cooling')), h2('Електроніку охолоджує хладагент, а не повітря', 'Refrigerant cools the electronics, not air'),
    DOC('doc_pcc', 'Брошура: фазоперехідне охолодження щита хладагентом, 30 °C', 'Brochure: phase-change refrigerant cooling of the box, 30 °C', 460),
    card('Як працює', 'How it works', [
        ('Частина рідкого хладагенту проходить через охолоджувальну пластину під інверторним модулем і кипить там.', 'Part of the liquid refrigerant flows through a cold plate under the inverter module and boils there.'),
        ('Два ЕРВ: EEVQ на вході і EEVD на виході ділянки. Вони тримають температуру модуля не вище 85 °C і без конденсату у щиті.', 'Two EEVs, EEVQ at the inlet and EEVD at the outlet, keep the module at no more than 85 °C and free of condensation.'),
        ('Хладагент на виході контролює датчик T9, модуль — власний NTC.', 'Sensor T9 watches the refrigerant at the outlet, the module has its own NTC.')], 'sm2'),
    card('Навіщо', 'Why', [
        ('Щит закритий IP68 — повітрям його не охолодиш. Холодна електроніка працює довше і без зниження частоти в спеку.', 'An IP68 box cannot be air-cooled. Cool electronics last longer and do not derate in the heat.')], 'sm2')), 'fill')

# ================================================================ 11 Refrigerant circuit
S('''%s%s<div class="grid g2 a" style="gap:28px;align-items:start">%s%s</div>%s''' % (
    st('tec', ('контур', 'circuit')), h2('Холодильний контур модуля 8–16 HP', 'Refrigerant circuit of the 8–16 HP module'),
    DOC('doc_cool', 'SM, рис. 2-3.1: охолодження', 'SM, fig. 2-3.1: cooling', 360), DOC('doc_heat', 'SM, рис. 2-3.2: обігрів', 'SM, fig. 2-3.2: heating', 360),
    '<div class="grid g4 a" style="gap:18px;margin-top:14px">%s%s%s%s</div>' % (
        card('Маслосепаратор', 'Oil separator', [('Повертає до 99 % масла в компресор.', 'Returns up to 99 % of oil to the compressor.')], 'sm2'),
        card('Переохолоджувач', 'Subcooler', [('Влітку — переохолодження рідини, взимку — пара в компресор: більше тепла в мороз.', 'Adds liquid subcooling in summer; feeds vapour to the compressor in winter for more heat in frost.')], 'sm2'),
        card('SV10', 'SV10', [('Гарячий газ у низ теплообмінника: краще тане лід при відтайці.', 'Hot gas to the coil bottom: ice melts better during defrost in hard frost.')], 'sm2'),
        card('SV7, SV4', 'SV7, SV4', [('SV7 — байпас при пуску і малому навантаженні; SV4 (опція) — масло на низькій частоті.', 'SV7: bypass at start-up and low load; SV4 (optional): oil control at low frequency.')], 'sm2'))), 'fill')

# ================================================================ 12 Controls: defrost, silent, power limit
S('''%s%s<div class="grid g3 a" style="gap:24px;align-items:start">%s%s%s</div><div class="grid g3 a" style="gap:24px;margin-top:6px">%s%s%s</div>''' % (
    st('tec', ('керування', 'control')), h2('Відтайка, тихі режими й обмеження потужності', 'Defrost, silent modes and power limit'),
    card('Відтайка', 'Defrost', [
        ('Старт: Te < −2 °C і T4 < 20 °C, плюс різке падіння температури на виході ТО або 1 год після попередньої відтайки.', 'Start: Te < −2 °C and T4 < 20 °C, plus a sharp drop at the coil outlet or 1 h since the last defrost.'),
        ('Не менше 135 с, не більше 9 хв; кінець — при Pc ≥ 3,0 МПа або прогрітому ТО.', 'At least 135 s, at most 9 min; ends at Pc ≥ 3.0 MPa or a warm coil.')], 'sm2'),
    card('Тихі режими', 'Silent modes', [
        ('14 рівнів: обмежують кроки вентилятора і частоту компресора.', '14 levels limit fan steps and compressor frequency.'),
        ('Нічний тихий режим за часом — налаштування на платі.', 'Night silent mode on a schedule, set on the board.')], 'sm2'),
    card('Обмеження потужності', 'Power limit', [
        ('n23: від 40 до 100 % з кроком 1 %. Знижує піковий струм, коли обмежена електрична потужність об’єкта.', 'n23: 40 to 100 % in 1 % steps. Cuts peak current when the site power is limited.')], 'sm2'),
    card('Захист від снігу', 'Snow protection', [
        ('T4 ≤ 3 °C і блок стоїть 15 або 30 хв — вентилятор коротко обертається і скидає сніг.', 'T4 ≤ 3 °C and the unit idle for 15 or 30 min: the fan runs briefly to clear snow.')], 'sm2'),
    card('Ротація', 'Rotation', [
        ('За замовчуванням модулі системи по черзі стають першими в роботі — рівномірне напрацювання.', 'By default the modules take turns starting first: even running hours.')], 'sm2'),
    card('Перевантаження', 'Overload', [
        ('Якщо ввімкнено ≥ 130 % індексу ЗБ, ВБ переходять на низьку швидкість до < 105 %.', 'With ≥ 130 % of the ODU index running, IDUs drop to low fan speed until < 105 %.')], 'sm2')), 'fill')

# ================================================================ 13 R32 basics
S('''%s%s<div class="split" style="grid-template-columns:.85fr 1.15fr;gap:40px;align-items:start"><div class="kp a">%s%s%s%s</div><div>%s%s</div></div>''' % (
    st('r32'), h2('R32 у VRF: що змінюється', 'R32 in VRF: what changes'),
    kpi('A2L', 'слабко горючий за EN/IEC 60335-2-40; нижня межа займання LFL = 0,307 кг/м³', 'mildly flammable per EN/IEC 60335-2-40; lower flammability limit LFL = 0.307 kg/m³'),
    kpi('4,2 МПа', 'розрахунковий тиск: лише нова мідь для R32, без старих трас', 'design pressure: new copper for R32 only, no reuse of old piping'),
    kpi('< 79,82 кг', 'загальна заправка однієї системи; більше — ділити на незалежні системи', 'total charge of one system; above that split into independent systems'),
    kpi('0,44 кг/м³', 'граничний вміст R32 у приміщенні за європейськими нормами', 'R32 concentration limit in an occupied room under European standards'),
    card('Чому не можна просто замінити R410A на R32', 'Why you cannot just swap R410A for R32', [
        ('У VRF багато фреону, а приміщення бувають маленькі. При витоку весь заряд системи може опинитися в одній кімнаті.', 'VRF holds a lot of refrigerant and rooms can be small. On a leak the whole system charge could end up in one room.'),
        ('Норма обмежує, скільки фреону може потрапити в приміщення: залежить від площі і висоти встановлення.', 'The standard limits how much refrigerant may enter a room: it depends on the area and installation height.'),
        ('V9 вирішує це трьома засобами: датчик витоку, клапани відсічення в SV box і система відповідає вимогам до систем підвищеної герметичності.', 'V9 handles it with three measures: leak sensors, shut-off valves in the SV box and an enhanced-tightness system design.'),
        ('Систему V9 оцінено TÜV за трирівневою схемою безпеки для VRF на горючих хладагентах.', 'The V9 system was assessed by TÜV under a three-tier safety scheme for VRF on flammable refrigerants.')], 'sm2'),
    note('TM, розділ «About the Refrigerant». У розділі 2.2.2 TM наводить 78,92 кг, у таблиці заправки і блок-схемі — 79,82 кг; у проєкті тримайте запас від обох чисел.',
         'TM, “About the Refrigerant”. Section 2.2.2 gives 78.92 kg, the charge table and flowchart give 79.82 kg; keep a margin from both in the design.')), 'fill')

# ================================================================ 14 Protection chain (animated)
S('%s%s<div class="a card svgc">%s</div><div class="grid g3 a" style="gap:22px;margin-top:16px">%s%s%s</div>' % (
    st('r32', ('відсічення', 'cut-off')), h2('Як спрацьовує захист від витоку', 'How the leak protection works'), sv_svg(),
    card('1. Датчик', '1. Sensor', [('Датчик R32 у внутрішньому блоці або в приміщенні, на висоті 1,5 м від підлоги. Внутрішні блоки не нижче 1,8 м.', 'An R32 sensor in the indoor unit or room, 1.5 m above the floor. Indoor units no lower than 1.8 m.')], 'sm2'),
    card('2. Сигнал', '2. Signal', [('ВБ або SV box передає сигнал витоку на ЗБ: код A11, вентилятор ВБ працює, щоб розвіяти фреон.', 'The IDU or SV box reports the leak to the ODU: code A11, the IDU fan runs to disperse refrigerant.')], 'sm2'),
    card('3. Відсічення', '3. Cut-off', [('Закриваються клапани SV box. За замовчуванням — усі порти і зупинка системи; варіант «один до одного» — лише порт аварійного ВБ (меню N33).', 'SV box valves close. By default all ports and the system stops; the one-to-one option closes only the faulty IDU port (menu N33).')], 'sm2')), 'fill md9')

# ================================================================ 15 SV box range
rows = [[m, str(p), str(ip), str(ib), c1, cb, d, fmt(kg)] for m, p, ip, ib, c1, cb, d, kg in SVB]
S('''%s%s<div class="split" style="grid-template-columns:1.2fr .8fr;gap:34px;align-items:start"><div>%s%s</div><div>%s%s</div></div>''' % (
    st('r32', ('SV box', 'SV box')), h2('SV box: чотири моделі на 1–8 портів', 'SV box: four models with 1–8 ports'),
    table([('Модель', 'Model'), ('Портів', 'Ports'), ('ВБ на порт', 'IDU per port'), ('ВБ на box', 'IDU per box'), ('кВт на порт', 'kW per port'), ('кВт на box', 'kW per box'),
           ('Ш×В×Г, мм', 'W×H×D, mm'), ('кг', 'kg')], rows, 'gl c sm nw'),
    note('TM, табл. 2-1.4. Живлення 220–240 В 1~, 20–50 Вт. Труби на вході 15,9 / 28,6 мм, дренаж Ø25, вбудований дренажний насос з напором 1200 мм.',
         'TM, tab. 2-1.4. Power 220–240 V 1~, 20–50 W. Inlet pipes 15.9 / 28.6 mm, Ø25 drain, built-in drain pump with 1200 mm head.'),
    DOC('doc_svbox', 'Брошура: ЗБ — SV box — внутрішній блок', 'Brochure: ODU — SV box — indoor unit', 220),
    card('Правила', 'Rules', [
        ('Порт: до 5 ВБ і до 16 кВт (у 01A — 9 ВБ і 33,5 кВт).', 'Port: up to 5 IDUs and 16 kW (01A: 9 IDUs and 33.5 kW).'),
        ('ВБ понад 16 кВт — на два об’єднані порти, перемикач SW1-2 = ON.', 'An IDU above 16 kW goes on two merged ports, switch SW1-2 = ON.'),
        ('Адреса SV box 1…F; не задана — помилка U38.', 'SV box address 1…F; if unset, error U38.'),
        ('SV box купують лише в Midea; можна ставити в приміщенні або надворі.', 'SV boxes are bought from Midea only; indoor or outdoor installation.')], 'sm2')), 'fill')

# ================================================================ 16 Charge limit per port
rooms = [(10, 2.7), (15, 2.7), (30, 3.0)]
rows = [[('%d м²' % a, '%d m²' % a), fmt(h), ('+' + fmt(mmax(h, a)) + ' кг', '+%.1f kg' % mmax(h, a))] for a, h in rooms]
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:36px;align-items:start"><div>%s%s</div><div>%s%s</div></div>''' % (
    st('r32', ('ліміт заправки', 'charge limit')), h2('Ліміт фреону рахують для кожного порту SV box', 'The refrigerant limit is checked per SV box port'),
    '<div class="formula a">M<sub>max</sub> = 0,5 × LFL × H<sub>r</sub> × A</div>',
    card('Позначення (TM, блок-схема підбору)', 'Symbols (TM, selection flowchart)', [
        ('LFL = 0,307 кг/м³ для R32; Hr — висота встановлення внутрішнього блока, м; A — площа найменшого приміщення на цьому порту, м².', 'LFL = 0.307 kg/m³ for R32; Hr is the indoor unit installation height, m; A is the area of the smallest room on that port, m².'),
        ('Mrel — фреон, що може вийти з порту (труби після SV box + ТО внутрішніх блоків); рахує HVACSSP.', 'Mrel is the refrigerant that can escape from the port (piping after the SV box + IDU coils); HVACSSP calculates it.'),
        ('Mrel ≤ Mmax. Інакше: більше приміщення, менше ВБ на порту, коротша траса або два порти.', 'Mrel ≤ Mmax. Otherwise: bigger room, fewer IDUs per port, shorter piping or two ports.')], 'sm2'),
    DOC('doc_flow', 'TM, с. 104: перевірка кожного порту SV box', 'TM, p. 104: check of each SV box port', 430),
    table([('Площа A', 'Area A'), ('Hr, м', 'Hr, m'), ('Mmax', 'Mmax')], rows, 'gl c sm')), 'fill')

# ================================================================ 17 Example: why the SV box
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:40px;align-items:start"><div class="kp a">%s%s%s</div><div>%s%s</div></div>''' % (
    st('r32', ('приклад', 'example')), h2('Приклад: офіс на 32 HP і кабінет 15 м²', 'Example: a 32 HP office and a 15 m² room'),
    kpi('%s кг' % fmt(RT), 'загальна заправка системи 16+16 HP із прикладу на слайді про дозаправку', 'total charge of the 16+16 HP system from the charging slide example'),
    kpi('%s кг' % f2(MM15), 'Mmax для кабінету 15 м² з касетою на висоті 2,7 м', 'Mmax for a 15 m² room with a cassette at 2.7 m'),
    kpi('%s м²' % fmt(AFULL, 0), 'таку площу мав би мати найменший кабінет, якби весь фреон міг вийти в нього', 'the smallest room would need this area if all the refrigerant could leak into it'),
    card('Висновок', 'Conclusion', [
        ('Без відсічення система V9 на R32 у звичайному офісі неможлива: кабінети по 10–20 м² приймають лише 4–8 кг.', 'Without cut-off an R32 V9 system in an ordinary office is impossible: 10–20 m² rooms accept only 4–8 kg.'),
        ('SV box ділить систему на порти. При витоку в кабінет може потрапити лише Mrel свого порту: труби після SV box і теплообмінники ВБ цього порту.', 'The SV box splits the system into ports. On a leak only the port’s Mrel can reach the room: piping after the SV box and the IDU coils on that port.'),
        ('Тому SV box ставлять ближче до приміщень, а траса SV box — найдальший ВБ обмежена 40 м.', 'So the SV box sits close to the rooms, and the SV box to farthest IDU run is limited to 40 m.')], 'sm2'),
    note('Mmax = 0,5 × 0,307 × 2,7 × 15 = %s кг. A = %s / (0,5 × 0,307 × 2,7) = %s м². Mrel для порту рахує HVACSSP; приклад показує порядок величин.' % (f2(MM15), fmt(RT), fmt(AFULL, 0)),
         'Mmax = 0.5 × 0.307 × 2.7 × 15 = %.2f kg. A = %.1f / (0.5 × 0.307 × 2.7) = %.0f m². HVACSSP calculates Mrel per port; the example shows the order of magnitude.' % (MM15, RT, AFULL))), 'fill')

# ================================================================ 18 SV box placement and room rules
S('''%s%s<div class="grid g3 a" style="gap:24px;align-items:start">%s%s%s</div>%s''' % (
    st('r32', ('розміщення SV box', 'SV box placement')), h2('Де ставити SV box і що вважати одним приміщенням', 'Where to put the SV box and what counts as one room'),
    card('SV box у приміщенні', 'SV box indoors', [
        ('Загальна заправка Mc ≤ Mmax приміщення, де стоїть SV box: тут рахують весь заряд, бо через SV box іде вся система.', 'Total charge Mc ≤ Mmax of the room with the SV box: the whole charge counts here because the whole system passes through it.'),
        ('Висота встановлення ≥ 1,8 м; для h0 від 1,8 до 2,2 м беруть висоту приміщення.', 'Installation height ≥ 1.8 m; for h0 from 1.8 to 2.2 m use the room height.'),
        ('Якщо умова не виконується — механічна вентиляція в кожусі SV box.', 'If not met, mechanical ventilation in the SV box enclosure.')], 'sm2'),
    card('Технічне приміщення або надвір', 'Machine room or outdoors', [
        ('SV box у технічному приміщенні за IEC 60335-2-40 — без додаткових заходів.', 'SV box in a machinery room per IEC 60335-2-40: no extra measures.'),
        ('Надворі — захист від снігу і природний дренаж.', 'Outdoors: snow protection and natural drainage.'),
        ('Зазвичай SV box ставлять у коридорі над стелею або в техприміщенні поверху.', 'Typically the SV box goes above the corridor ceiling or in a floor service room.')], 'sm2'),
    card('Одне приміщення — це…', 'One room means…', [
        ('Простори, з’єднані лише підвісною стелею або повітроводами, — різні приміщення.', 'Spaces linked only by a suspended ceiling or ducts are separate rooms.'),
        ('Перегородки до 1,6 м при блоках вище 1,8 м — одне приміщення.', 'Partitions up to 1.6 m with units above 1.8 m count as one room.'),
        ('Сусідні кімнати — одне приміщення, якщо є постійні отвори: нижній ≥ 0,012 м² (≤ 300 мм від підлоги) і верхній ≥ 50 % (≥ 1,5 м).', 'Adjacent rooms count as one with permanent openings: low ≥ 0.012 m² (≤ 300 mm from the floor) and high ≥ 50 % (≥ 1.5 m).')], 'sm2'),
    note('TM, розділ 2.2.1 і блок-схема підбору (крок 5). При перевищенні концентрації — механічна вентиляція з датчиком витоку, мінімум 240 м³/год.',
         'TM, section 2.2.1 and selection flowchart (step 5). If the concentration is exceeded: mechanical ventilation with a leak sensor, at least 240 m³/h.')), 'fill')

# ================================================================ 19 Combination ratio
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:36px;align-items:start"><div>%s%s</div><div>%s</div></div>''' % (
    st('des', ('коефіцієнт під’єднання', 'combination ratio')), h2('Коефіцієнт під’єднання і кількість внутрішніх блоків', 'Combination ratio and number of indoor units'),
    table([('Склад ВБ', 'Indoor units'), ('Мін.', 'Min'), ('Макс.', 'Max')],
          [[('Лише стандартні ВБ, один модуль', 'Standard IDUs only, single module'), '50 %', '!200 %'], [('Лише стандартні ВБ, два модулі', 'Standard IDUs only, two modules'), '50 %', '130 %'],
           [('Лише блоки свіжого повітря', 'Fresh air units only'), '50 %', '100 %'], [('Свіже повітря + стандартні', 'Fresh air + standard'), '50 %', '100 %']], 'gl c'),
    note('TM, табл. 1-5.1. 200 % — лише якщо всі ВБ мають теплообмінник із трубкою Ø5 мм і траса від першого рефнета до найдальшого ВБ < 40 м. Блоки свіжого повітря разом зі стандартними — не більше 30 % потужності ЗБ.',
         'TM, tab. 1-5.1. 200 % only if all IDUs have Ø5 mm tube coils and the run from the first branch to the farthest IDU is < 40 m. Fresh air units mixed with standard ones: no more than 30 % of ODU capacity.'),
    card('Що враховувати', 'What to consider', [
        ('Коефіцієнт = сума індексів ВБ / індекс ЗБ (індекс = кВт × 10).', 'Ratio = sum of IDU indexes / ODU index (index = kW × 10).'),
        ('Макс. кількість ВБ: від 13 (8 HP) до 53 (32 HP).', 'Max number of IDUs: from 13 (8 HP) to 53 (32 HP).'),
        ('Висока завантаженість ВБ одночасно (≥ 130 %) вмикає обмеження перевантаження.', 'High simultaneous IDU load (≥ 130 %) triggers overload control.'),
        ('Внутрішні блоки V8 позначені N18 (R410A і R32) — вони ж працюють з V9; у тій самій лінійці HRV і блоки свіжого повітря.', 'V8 indoor units marked N18 (R410A and R32) also work with V9; HRV and fresh air units are in the same range.')], 'sm2')), 'fill')

# ================================================================ 20 Piping limits
S('''%s%s<div class="split" style="grid-template-columns:1.05fr .95fr;gap:34px;align-items:start"><div>%s</div><div>%s%s</div></div>''' % (
    st('des', ('траси', 'piping')), h2('Допустимі довжини трас і перепади висот', 'Permitted piping lengths and level differences'),
    DOC('doc_pipe', 'TM, рис. 3-3.7: схема системи з SV box (цифри — за таблицею праворуч)', 'TM, fig. 3-3.7: system layout with SV boxes (figures per the table on the right)', 560),
    table([('Параметр', 'Parameter'), ('м', 'm')],
          [[('Загальна (рефнет — SV box × 2)', 'Total (branch–SV box × 2)'), '1200'], [('До найдальшого ВБ, факт. / екв.', 'To farthest IDU, actual / equiv.'), '220 / 260'],
           [('Перший рефнет — найдальший ВБ', 'First branch to farthest IDU'), '40 (120*)'], [('Від SV box до найдальшого ВБ', 'SV box to the farthest IDU'), '!40'],
           [('Перепад ЗБ — ВБ', 'ODU–IDU level difference'), '110'], [('Перепад між ВБ', 'Between IDUs'), '40']], 'gl'),
    note('* До 120 м: кожна гілка до ВБ < 40 м, різниця найдальший / найближчий ВБ ≤ 40 м, труби рефнет — SV box на типорозмір більші. ЗБ вище на 20+ м — петля кожні 10 м; нижче на 40+ м — рідина на типорозмір більша.',
         '* Up to 120 m: every IDU branch < 40 m, farthest/nearest IDU difference ≤ 40 m, branch–SV box pipes one size up. ODU 20+ m above: trap every 10 m; 40+ m below: liquid one size up.')), 'fill')

# ================================================================ 21 Pipe sizes
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:34px;align-items:start"><div>%s%s</div><div>%s%s</div></div>''' % (
    st('des', ('діаметри', 'pipe sizes')), h2('Діаметри основної труби і гілок', 'Main pipe and branch sizes'),
    table([('ЗБ', 'ODU'), ('< 90 м', '< 90 m'), ('Рефнет', 'Joint'), ('≥ 90 м', '≥ 90 m')],
          [['8 HP', '19,1 / 9,52', 'FQZHN-01D', '22,2 / 12,7'], ['10 HP', '22,2 / 9,52', 'FQZHN-02D', '25,4 / 12,7'], ['12–14 HP', '25,4 / 12,7', 'FQZHN-02D', '28,6 / 15,9'],
           ['16 HP', '28,6 / 12,7', 'FQZHN-03D', '31,8 / 15,9'], ['18 HP', '28,6 / 15,9', 'FQZHN-03D', '31,8 / 15,9'], ['20–24 HP', '28,6 / 15,9', 'FQZHN-03D', '31,8 / 19,1'],
           ['26–32 HP', '31,8 / 19,1', 'FQZHN-03D', '38,1 / 22,2']], 'gl c sm nw'),
    note('TM, табл. 3-4.5: L1 за еквівалентною довжиною до найдальшого ВБ. Перепад > 50 м (ЗБ вище) або > 40 м (нижче) — рідина як для ≥ 90 м.',
         'TM, tab. 3-4.5: L1 by equivalent length to the farthest IDU. Level difference > 50 m (ODU above) or > 40 m (below): liquid as for ≥ 90 m.'),
    table([('Індекси ВБ далі', 'IDU index downstream'), ('Газ / рідина', 'Gas / liquid'), ('Рефнет', 'Joint')],
          [['< 168', '15,9 / 9,52', 'FQZHN-01D'], ['168–223', '19,1 / 9,52', 'FQZHN-01D'], ['224–329', '22,2 / 9,52', 'FQZHN-02D'], ['330–469', '28,6 / 12,7', 'FQZHN-03D'],
           ['470–709', '28,6 / 15,9', 'FQZHN-03D'], ['710–1039', '31,8 / 19,1', 'FQZHN-03D']], 'gl c sm nw'),
    note('TM, табл. 3-4.6. Гілка не може бути більшою за основну трубу L1. Від рефнета до ВБ: ≤ 5,6 кВт — 12,7 / 6,35 мм; більші — за інструкцією ВБ.',
         'TM, tab. 3-4.6. A branch may not be larger than the main pipe L1. Joint to IDU: ≤ 5.6 kW 12.7 / 6.35 mm; larger per the IDU manual.')), 'fill')

# ================================================================ 22 Additional charge
rows = [[('Ø' + d, 'Ø' + d.replace(',', '.')), ('%.3f' % k).replace('.', ','), str(l), ('+' + f2(k * l), '+%.2f' % (k * l))] for d, k, l in EXL]
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:36px;align-items:start"><div>%s%s</div><div class="kp a">%s%s%s%s</div></div>''' % (
    st('des', ('дозаправка', 'additional charge')), h2('Дозаправка R32: труби, SV box, контроль ліміту', 'R32 additional charge: pipes, SV boxes, limit check'),
    '<div class="formula a sm">R = R1 (труби) + R2 (ЗБ = 0) + R3 (0,5 кг × SV box)</div>',
    table([('Рідина', 'Liquid'), ('кг/м', 'kg/m'), ('м (приклад)', 'm (example)'), ('кг', 'kg')], rows + [[('Разом R1', 'Total R1'), '', '', ('+' + f2(R1), '+%.2f' % R1)]], 'gl c'),
    kpi('%s кг' % f2(R3), '%d SV box × 0,5 кг' % NSV, '%d SV boxes × 0.5 kg' % NSV),
    kpi('%s кг' % f2(RADD), 'дозаправка; максимум для 32 HP — 62,82 кг', 'additional charge; the 32 HP maximum is 62.82 kg'),
    kpi('%s кг' % f2(RT), 'загалом: 17 кг заводської + дозаправка, менше 79,82 кг', 'total: 17 kg factory charge + additional, below 79.82 kg'),
    kpi(('рідина', 'liquid'), 'заправляють рідиною з перевернутого балона, на вагах, після вакуумування', 'charge liquid from an inverted cylinder, on scales, after vacuum drying')), 'fill')

# ================================================================ 23 Outdoor installation
S('''%s%s<div class="grid g3 a" style="gap:24px;align-items:start">%s%s%s</div>''' % (
    st('ins', ('зовнішній блок', 'outdoor unit')), h2('Встановлення зовнішніх блоків', 'Outdoor unit installation'),
    card('Два модулі', 'Two modules', [
        ('Більший модуль — головний, на першому рефнеті: W1 ≥ W2.', 'The larger module is the master, on the first branch: W1 ≥ W2.'),
        ('Труби між модулями горизонтально, не вище виходів, ухил рефнета 0–15°.', 'Pipes between modules horizontal, not above the outlets, branch slope 0–15°.'),
        ('Відстань між модулями ≥ 2 м — масляна петля на газовій трубі.', 'Modules ≥ 2 m apart: oil trap on the gas pipe.')], 'sm2'),
    card('Вентилятор і повітропроводи', 'Fan and ducting', [
        ('Заводський вільний тиск — 0 Па; без захисної сітки і з повітропроводом < 3 м — до 20 Па.', 'Factory ESP is 0 Pa; without the mesh guard and with a duct < 3 m up to 20 Pa.'),
        ('Понад 20 Па — лише спецвиконання на замовлення.', 'Above 20 Pa only as a custom option.'),
        ('Кожному модулю — окремий повітропровід, не більше одного повороту; жалюзі — кут ≤ 15°, живий переріз > 90 %.', 'Each module has its own duct with no more than one bend; louvres ≤ 15°, free area > 90 %.')], 'sm2'),
    card('Пуск', 'Commissioning', [
        ('Опресування азотом, промивання, вакуумування, потім заправка.', 'Nitrogen pressure test, flushing, vacuum drying, then charging.'),
        ('Живлення за 12 год до пуску; усі модулі під напругою.', 'Power on 12 h before start-up; all modules energised.'),
        ('Після тестового пуску система сама прив’язує адреси ВБ до портів SV box; вручну — меню N11 = 12 або MDT ≥ 2.1.1.5.', 'After the test run the system binds IDU addresses to SV box ports automatically; manually via menu N11 = 12 or MDT ≥ 2.1.1.5.')], 'sm2')), 'fill')

# ================================================================ 24 Communication and power
S('''%s%s<div class="grid g2 a" style="gap:30px;align-items:start"><div>%s%s</div><div>%s%s</div></div>''' % (
    st('ins', ('зв’язок і живлення', 'communication and power')), h2('Зв’язок будь-якої топології і гнучке живлення ВБ', 'Any-topology communication and flexible IDU power'),
    DOC('doc_topo', 'Брошура: шлейф, дерево, зірка, кільце; кільце працює і при обриві', 'Brochure: daisy chain, tree, star, ring; the ring keeps working after a break', 260),
    card('HyperLink', 'HyperLink', [
        ('Лінію зв’язку можна вести шлейфом, деревом, зіркою або кільцем: менше кабелю і немає помилки підключення.', 'The bus can run as a daisy chain, tree, star or ring: less cable and no wrong connection.'),
        ('Зв’язок ЗБ — SV box: кабель ≥ 1,5 мм², не довше 200 м (інакше помилка C2A).', 'ODU–SV box link: cable ≥ 1.5 mm², no longer than 200 m (otherwise error C2A).')], 'sm2'),
    DOC('doc_power', 'Брошура: живлення ВБ спільне, індивідуальне або зонами', 'Brochure: IDU power common, individual or by zones', 200),
    card('Для ТРЦ', 'For malls', [
        ('Кожен орендар може вимикати живлення своїх ВБ, а система працює далі.', 'Each tenant can switch off power to their own IDUs while the system keeps running.'),
        ('Сухі контакти ЗБ: примусовий холод / тепло / стоп, сигнал аварії або витоку, лічильник електроенергії.', 'ODU dry contacts: forced cooling / heating / stop, alarm or leak signal, electricity meter.')], 'sm2')), 'fill')

# ================================================================ 25 Indoor units and controls
S('''%s%s<div class="grid g2 a" style="gap:30px;align-items:start"><div>%s%s</div><div>%s%s</div></div>''' % (
    st('ins', ('ВБ і керування', 'IDUs and controls')), h2('Внутрішні блоки і пульти', 'Indoor units and controllers'),
    DOC('doc_idus', 'Брошура: внутрішні блоки V9 R32: касети, канальні, настінні, підлогові, свіже повітря, HRV', 'Brochure: V9 R32 indoor units: cassettes, ducted, wall, floor, fresh air, HRV', 330),
    card('Внутрішні блоки', 'Indoor units', [
        ('1,5–56 кВт, 11 типів: касети 1-, 2-, 4-потокові, канальні низько-, середньо- і високонапірні, настінні, підлогово-стельові, підлогові.', '1.5–56 kW, 11 types: 1-, 2- and 4-way cassettes, low-, medium- and high-static ducts, wall, ceiling-floor, floor units.'),
        ('Блоки свіжого повітря 9–56 кВт і рекуператори HRV 200–2000 м³/год (урок 7).', 'Fresh air units 9–56 kW and HRV recuperators 200–2000 m³/h (lesson 7).')], 'sm2'),
    DOC('doc_ctrls', 'Брошура: пульти, центральні контролери, шлюзи BMS, IMMPro II, Bluetooth', 'Brochure: controllers, central controllers, BMS gateways, IMMPro II, Bluetooth', 330),
    card('Керування', 'Controls', [
        ('Пульти бездротові і дротові WDC3, центральні TC3-7 / TC3-10.1, шлюзи Modbus, BACnet, KNX, ПЗ IMMPro II, модуль Bluetooth MA3-BK.', 'Wireless and WDC3 wired controllers, TC3-7 / TC3-10.1 central controllers, Modbus, BACnet and KNX gateways, IMMPro II software, MA3-BK Bluetooth module.')], 'sm2')), 'fill')

# ================================================================ 26 Applications
S('''%s%s<div class="grid g3 a" style="gap:24px;align-items:start">%s%s%s</div>%s''' % (
    st('fin', ('застосування', 'applications')), h2('Де V9 доречний', 'Where V9 fits'),
    '<div><img class="ph12" src="%s">' % PH['p1'] + card('ТРЦ і офіси', 'Malls and offices', [
        ('Великі відкриті зони приймають більше фреону, кабінети закривають порти SV box.', 'Large open areas accept more refrigerant, small rooms are covered by SV box ports.'),
        ('Окреме живлення ВБ орендарів, обмеження потужності.', 'Separate tenant IDU power, power limit.')], 'sm2') + '</div>',
    '<div><img class="ph12" src="%s">' % PH['p2'] + card('Лікарні, готелі', 'Hospitals, hotels', [
        ('Багато малих приміщень: SV box типу 04A–08A у коридорах, відсічення «один до одного», щоб не зупиняти всю систему.', 'Many small rooms: 04A–08A SV boxes in corridors, one-to-one cut-off so the whole system does not stop.')], 'sm2') + '</div>',
    '<div><img class="ph12" src="%s">' % PH['q3'] + card('Море, пил, спека', 'Sea, dust, heat', [
        ('Щит IP68, охолодження електроніки хладагентом, робота до +55 °C. Прибережні об’єкти і пилові виробництва.', 'IP68 box, refrigerant-cooled electronics, operation up to +55 °C. Coastal sites and dusty plants.')], 'sm2') + '</div>',
    warn('Перед вибором V9 перевірте найменші приміщення: Mmax кожного порту SV box. Якщо площі малі, а ВБ на порту великі, система може не пройти — тоді V8 PRO на R410A.',
         'Before choosing V9 check the smallest rooms: Mmax of every SV box port. If rooms are small and port IDUs large, the system may fail the check: then V8 PRO on R410A.')), 'fill')

# ================================================================ 27 Checklist
chk = [('Потужність ≤ 90 кВт на систему (2 модулі), коефіцієнт 50–130 % (до 200 % для одного модуля за умов)', 'Capacity ≤ 90 kW per system (2 modules), ratio 50–130 % (up to 200 % for a single module under conditions)'),
       ('Розбивка ВБ на порти SV box: ≤ 5 ВБ і ≤ 16 кВт на порт, > 16 кВт — два порти', 'IDUs split over SV box ports: ≤ 5 IDUs and ≤ 16 kW per port, > 16 kW on two ports'),
       ('Для кожного порту Mrel ≤ Mmax найменшого приміщення (HVACSSP)', 'For every port Mrel ≤ Mmax of the smallest room (HVACSSP)'),
       ('SV box: де стоїть і чи виконується Mc ≤ Mmax, висота ≥ 1,8 м, траса до найдальшого ВБ ≤ 40 м', 'SV box: location and Mc ≤ Mmax, height ≥ 1.8 m, run to the farthest IDU ≤ 40 m'),
       ('Датчики витоку на 1,5 м, ВБ не нижче 1,8 м, схема відсічення (усі порти або N33)', 'Leak sensors at 1.5 m, IDUs no lower than 1.8 m, cut-off scheme (all ports or N33)'),
       ('Траси: 1200 / 220 (260) / 40 (120) м, перепади 110 і 40 м, діаметри за таблицями', 'Piping: 1200 / 220 (260) / 40 (120) m, level differences 110 and 40 m, sizes per tables'),
       ('Дозаправка = труби + 0,5 кг на SV box; загальна < 79,82 кг', 'Additional charge = pipes + 0.5 kg per SV box; total < 79.82 kg'),
       ('Місце на даху: модулі 960 × 840 мм, повітропроводи до 20 Па, поправка на іній в обігріві', 'Roof space: 960 × 840 mm modules, ducts up to 20 Pa, frost factor in heating')]
S('%s%s<div class="tk a">%s</div>' % (st('fin', ('чек-лист', 'checklist')), h2('Чек-лист проєктувальника V9', 'V9 designer checklist'),
    ''.join('<div class="ti"><em>✓</em><p>%s</p></div>' % T(u, e) for u, e in chk)), 'fill')

# ================================================================ 28 Takeaways
take = [('V9 — модульний VRF на R32: 25–90 кВт, до 2 модулів і 53 ВБ, обігрів до −30 °C, охолодження до +55 °C.', 'V9 is a modular R32 VRF: 25–90 kW, up to 2 modules and 53 IDUs, heating to −30 °C, cooling to +55 °C.'),
        ('SEER 8,0–8,6 і SCOP 4,8–4,9: на 17–39 % і 11–17 % краще за V8 PRO такої ж потужності.', 'SEER 8.0–8.6 and SCOP 4.8–4.9: 17–39 % and 11–17 % better than V8 PRO of the same capacity.'),
        ('Теплообмінник 310°, щит ShieldBox II IP68 і охолодження електроніки хладагентом — для спеки, пилу і моря.', 'The 310° coil, ShieldBox II IP68 box and refrigerant-cooled electronics suit heat, dust and seaside sites.'),
        ('R32 (A2L): кількість фреону, що може потрапити в приміщення, обмежена Mmax = 0,5 × 0,307 × Hr × A.', 'R32 (A2L): the refrigerant that may enter a room is limited by Mmax = 0.5 × 0.307 × Hr × A.'),
        ('SV box з клапанами на кожному порту і датчики витоку роблять R32 можливим у малих приміщеннях.', 'SV boxes with valves on every port and leak sensors make R32 possible in small rooms.'),
        ('Проєкт: порти SV box, Mrel ≤ Mmax, траса SV box — ВБ ≤ 40 м, дозаправка +0,5 кг на SV box, система < 79,82 кг.', 'Design: SV box ports, Mrel ≤ Mmax, SV box–IDU run ≤ 40 m, +0.5 kg per SV box, system < 79.82 kg.')]
S('%s%s<div class="tk a">%s</div>' % (tag('Висновки', 'Conclusions'), h2('Ключові висновки', 'Key takeaways'),
    ''.join('<div class="ti"><em>%d</em><p>%s</p></div>' % (i + 1, T(u, e)) for i, (u, e) in enumerate(take))))

# ================================================================ 29 Q&A
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('30 хвилин', '30 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім тест на 12 запитань.', 'First your questions, then a 12-question test.')), 'divider')

# ================================================================ 30 Thanks
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:60px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('Technical Manual і Service Manual V9, BIM і CAD-моделі — у техвідділі і у вашого менеджера Ромстал.',
                                  'V9 Technical and Service Manuals, BIM and CAD models are available from the technical department and your Romstal manager.'), LOGO), 'divider')

CSS = ''.join(open(os.path.join(HERE, f)).read() for f in ('deck.css', 'lesson0.css', 'lesson3.css', 'lesson5.css', 'lesson6.css', 'lesson7.css', 'lesson9.css', 'lesson11.css', 'lesson12.css'))
JS = open(os.path.join(HERE, 'deck.js')).read().replace(
    '<span class="l-uk">Урок 0 · Що таке VRF-система</span><span class="l-en">Lesson 0 · What is a VRF system</span>',
    '<span class="l-uk">Урок 5 · Midea V9 VRF</span><span class="l-en">Lesson 5 · Midea V9 VRF</span>')
assert 'Урок 5' in JS
html = '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Урок 5. Midea V9 VRF на R32</title>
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
print('slides', len(slides), 'bytes', len(html), 'R1', round(R1, 2), 'Radd', round(RADD, 2), 'Rt', round(RT, 2), 'Mmax15', round(MM15, 2), 'Afull', round(AFULL, 1), 'gain', [round(g) for g in GAIN])
