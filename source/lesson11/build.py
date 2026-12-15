#!/usr/bin/env python3
"""Урок 11 · Вентиляція з Midea VRF: рекуператори Midea HRV DC (V8 HRV) і AHU Kit для DX-установок. Запуск: python3 build.py [out.html]
Джерела (усі PDF лежать поруч у src/):
  • Technical Manual Midea VRF V8 HRV 50Hz, 2026-09 V9 (EN, Drive 1Rhor48oOEquckJ1A_TR1ZafNNILNiFvJ): табл. 1.1–1.2 характеристики, розміри,
    розміщення і сервісні зазори, основні вузли, електрика, шум, криві вентиляторів (G4) -> img/doc_*.webp.
  • Service Manual Midea V8 HRV DC 50Hz, 2024-03 V1 (EN, Drive 154Ri29K2N9xre-tsQziRSEIJeywCmDTm): сумісність, порти плати, керування
    вентиляторами, режими, авто-швидкість за CO₂ / PM2.5 / формальдегідом / T4, захисти від холодного і гарячого повітря, коди помилок.
  • Прайс Romstal «Вентмашини — прайс Romstal з рекуператорами Midea» (Drive 1EoXVtaFRw0ilRwNXXXz8mC9MzybhTIMUcAXl5XTrhL4): моделі і коди
    81MD7000–7008 (без цін).
  • ТП Midea V8 AHU Kit AHUKZ-00F…04F, технічні дані 2026-08-19 V7 (UA, Drive 1KmCNaagiokCdN90yzOy_BdCtzayX8rRi): схеми, сумісність,
    підбір за DIP-індексом, витрата повітря, об’єм теплообмінника, монтаж, керування, DIP.
  • Midea VRF + DX AHU Solution catalogue 2024-07 (EN, Drive 1dyB0BYUVt_-WGZJR34Y65O-HndrZvrhS): застосування, варіанти керування, DX AHU.
Alex (2026-12-15): урок = рекуператори HRV + блок AHU Kit / DX, 1,5 год (60 + 30). Генератор і стиль з уроку 9, додатки в lesson11.css."""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, 'assets')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lesson11-midea-ventilation.html')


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
    'hrv': ('Рекуператори HRV', 'HRV units'),
    'ctl': ('HRV · керування', 'HRV · controls'),
    'des': ('HRV · проєктування', 'HRV · design'),
    'ahu': ('AHU Kit', 'AHU Kit'),
    'dx': ('DX-установки', 'DX air handling units'),
    'fin': ('Практика', 'Practice'),
}


def st(k, extra=None):
    u, e = SEC[k]
    if extra:
        u, e = u + ' · ' + extra[0], e + ' · ' + extra[1]
    return tag(u, e)


# ================================================================ data: V8 HRV (TM tab. 1.1–1.2, price list Romstal)
# model: code, m3/h, ESP H+G4 Pa, W H/M/L, temp eff G4 H/M/L, enth eff G4 H/M/L, dB(A) H/M/L, L×W×H, net kg, duct, MCA, MFA
HRV = [
    ('D200', '81MD7000', 200, 100, (70, 45, 25), (79.5, 81.1, 83.5), (75.0, 77.5, 79.6), (33, 29.5, 25.5), '1195×784×272', 51, 'Ø144', 1.3, 10),
    ('D300', '81MD7001', 300, 90, (100, 55, 35), (75.5, 78.8, 82.5), (72.1, 75.0, 79.3), (36.5, 33.5, 30), '1195×898×272', 57, 'Ø144', 1.7, 10),
    ('D400', '81MD7002', 400, 100, (110, 70, 40), (77.7, 79.0, 81.3), (73.5, 75.3, 78.0), (36.5, 32, 28), '1276×1189×272', 72, 'Ø198', 2.0, 10),
    ('D500', '81MD7003', 500, 90, (150, 95, 50), (80.6, 82.2, 85.5), (74.0, 76.6, 80.5), (36, 30.5, 24.5), '1311×1090×390', 62, 'Ø244', 2.5, 16),
    ('D800', '81MD7004', 800, 140, (320, 170, 80), (78.7, 82.1, 86.8), (72.3, 75.4, 79.0), (42, 39, 34), '1311×1270×390', 77, 'Ø244', 5.0, 16),
    ('D1000', '81MD7005', 1000, 160, (380, 210, 100), (82.8, 84.0, 87.4), (76.0, 76.0, 80.1), (44, 39, 33.5), '1311×1510×390', 85, 'Ø244', 6.0, 16),
    ('D1500', '81MD7006', 1500, 180, (680, 320, 200), (75.5, 78.6, 80.2), (69.4, 71.2, 74.8), (51.5, 46.5, 41.5), '1740×1344×615', 168, '346×326', 8.0, 30),
    ('D2000', '81MD7007', 2000, 200, (950, 500, 230), (77.2, 79.5, 83.4), (74.7, 77.0, 80.6), (53, 48.5, 42.5), '1811×1545×685', 195, '346×326', 10.0, 30),
]
H = {r[0]: r for r in HRV}
assert [r[2] for r in HRV] == [200, 300, 400, 500, 800, 1000, 1500, 2000]
# ESP of D1000 by filter set (TM tab. 1.2): fresh-air side / discharge side
ESP1000 = {'G4': (160, 160), 'F7+M5': (110, 145), '(F8+F6)+F6': (105, 135), 'F8 / F6': (125, 135)}

# worked example: office, 1000 m³/h, room 22 °C, outdoor -7 °C (last temperature before the anti-cold stop logic), D1000 at H
RC = 1.2 * 1.005 / 3.6           # W·h/(m³·K): volumetric heat capacity of air
VOL, TIN, TOUT = 1000, 22.0, -7.0
ETA = H['D1000'][5][0] / 100      # 0.828 temperature efficiency, H speed, G4
TSUP = TOUT + ETA * (TIN - TOUT)
TEXH = TIN - ETA * (TIN - TOUT)
QREC = RC * VOL * (TSUP - TOUT) / 1000          # kW recovered
QFULL = RC * VOL * (TIN - TOUT) / 1000          # kW to heat fresh air from TOUT to TIN without recovery
PFAN = H['D1000'][4][0] / 1000
COPR = QREC / PFAN
assert abs(TSUP - 17.0) < 0.1 and abs(QREC - 8.04) < 0.05 and abs(QFULL - 9.71) < 0.05
# pre-heater example (illustrative): from -22 °C to -5 °C, so the HRV intake stays above the -7/-8 °C anti-cold limits
TPRE0, TPRE1 = -22.0, -5.0
QPRE = RC * VOL * (TPRE1 - TPRE0) / 1000
assert abs(QPRE - 5.7) < 0.05

# ================================================================ data: AHU Kit (TM UA tab. 6-1.1, 11.4)
KIT = [('AHUKZ-00F', '1,8–9', 'Ø8 / Ø8', '6,2'), ('AHUKZ-01F', '9–20', 'Ø8 / Ø8', '6,2'), ('AHUKZ-02F', '20–36', 'Ø12,7 / Ø12,7', '6,4'),
       ('AHUKZ-03F', '36–56', 'Ø12,7 / Ø12,7', '6,4'), ('AHUKZ-04F', '56–168', 'Ø12,7 / Ø12,7', '6,6')]
# DIP index rows for the worked example (AHUKZ-02F): HP, cool min-max kW, heat min-max kW, coil volume cm³ min-max, airflow return min-max, supply min-max
DIP02 = [(7, '20–22', '22–25', '4420–6310', '3136–4312', '1568–2352'), (8, '22–25', '25–30', '5490–7600', '3584–4928', '1792–2688'),
         (10, '25–30', '30–36', '6070–8380', '4480–6160', '2240–3360'), (12, '30–36', '36–40', '6200–10050', '5376–7392', '2688–4032')]


# ================================================================ SVG: HRV airflow scheme (heat exchange / bypass)
def air_cls(t):
    return 't-hot' if t >= 20 else ('t-cold' if t <= 5 else 't-mid')


def pill(x, y, t, cls, n=None):
    w = 22 + 15 * (n or 6)
    return '<g class="pill %s"><rect x="%d" y="%d" width="%d" height="40" rx="20"/><text x="%d" y="%d">%s</text></g>' % (cls, x - w / 2, y - 28, w, x, y, t)


def tf(v):
    return tf0(v).replace('>-', '>−')


def tf0(v):
    return TS(fmt(v, 0) + ' °C', fmt(v, 0) + ' °C') if v == int(v) else TS(fmt(v) + ' °C', fmt(v).replace(',', '.') + ' °C')


def fanc(cx, cy):
    return ('<circle cx="%d" cy="%d" r="34" class="hfan"/><g class="hbl" style="transform-origin:%dpx %dpx">'
            '<path d="M%d %d l0 -26 M%d %d l22 13 M%d %d l-22 13" class="hbld"/></g><circle cx="%d" cy="%d" r="7" class="hhub"/>') % (
        cx, cy, cx, cy, cx, cy, cx, cy, cx, cy, cx, cy)


def hrv_svg(mode):
    """mode 'hx': winter recovery -7 / 22 °C; 'bp': summer night bypass 18 / 25 °C"""
    if mode == 'hx':
        oa, sa, ra, ea = TOUT, TSUP, TIN, TEXH
    else:
        oa, sa, ra, ea = 18.0, 18.0, 25.0, 25.0
    o = []
    o.append('<text x="150" y="50" class="zn">%s</text><text x="1450" y="50" class="zn">%s</text>' % (TS('НАДВОРІ', 'OUTDOORS'), TS('ПРИМІЩЕННЯ', 'ROOM')))
    # unit casing
    o.append('<rect x="330" y="70" width="940" height="440" rx="22" class="hcase"/>')
    o.append('<text x="800" y="545" class="ut tsm2">%s</text>' % TS('Midea HRV-D(C)', 'Midea HRV-D(C)'))
    # core (cross-flow, enthalpy)
    o.append('<g class="core"><rect x="700" y="130" width="200" height="320" rx="10"/>' +
             ''.join('<path d="M%d 140 V440"/>' % x for x in range(715, 900, 15)) + '</g>')
    o.append('<text x="800" y="480" class="hlb2">%s</text>' % TS('ентальпійний теплообмінник', 'enthalpy core'))
    # filters
    o.append('<rect x="430" y="160" width="20" height="60" class="filt"/><rect x="1150" y="360" width="20" height="60" class="filt"/>')
    o.append('<text x="440" y="250" class="tsm">G4</text><text x="1160" y="350" class="tsm">G4</text>')
    # streams: fresh (top, left->right) and extract (bottom, right->left)
    y1, y2 = 190, 390
    if mode == 'hx':
        oa_p = 'M40 %d H700' % y1
        sa_p = 'M900 %d H1560' % y1
        thr1 = '<path d="M700 %d H900" class="pq %s thin"/><path d="M700 %d H900" class="flw"/>' % (y1, air_cls((oa + sa) / 2), y1)
    else:
        oa_p = 'M40 %d H600 V100 H1000 V%d H1560' % (y1, y1)
        sa_p = ''
        thr1 = '<rect x="600" y="86" width="400" height="28" rx="14" class="bpc"/><text x="800" y="77" class="hlb2 bp">%s</text>' % TS('байпас: свіже повітря в обхід теплообмінника', 'bypass: fresh air goes around the core')
    ra_p = 'M1560 %d H900' % y2
    ea_p = 'M700 %d H40' % y2
    thr2 = '<path d="M900 %d H700" class="pq %s thin"/><path d="M900 %d H700" class="flw"/>' % (y2, air_cls((ra + ea) / 2), y2)
    if mode == 'hx':
        o.append('<path d="%s" class="pq %s"/><path d="%s" class="pq %s"/>' % (oa_p, air_cls(oa), sa_p, air_cls(sa)))
    else:
        o.append('<path d="%s" class="pq %s"/>' % (oa_p, air_cls(oa)))
    o.append(thr1)
    o.append('<path d="%s" class="pq %s"/><path d="%s" class="pq %s"/>%s' % (ra_p, air_cls(ra), ea_p, air_cls(ea), thr2))
    for p in [x for x in (oa_p, sa_p, ra_p, ea_p) if x]:
        o.append('<path d="%s" class="flw"/>' % p)
    # damper
    o.append('<g class="dmp %s"><circle cx="600" cy="%d" r="9"/><path d="M600 %d l%s"/></g>' % (mode, y1, y1, '0 -34' if mode == 'bp' else '34 0'))
    # heat arrow inside core
    if mode == 'hx':
        o.append('<path d="M800 %d V%d" class="harr"/><path d="M786 %d L800 %d L814 %d Z" class="harrh"/>' % (y2 - 30, y1 + 46, y1 + 48, y1 + 24, y1 + 48))
        o.append('<text x="800" y="%d" class="tkl">%s</text>' % ((y1 + y2) // 2 + 8, TS('тепло + волога', 'heat + moisture')))
    # fans
    o.append(fanc(1060, y1) + fanc(540, y2))
    o.append('<text x="1060" y="%d" class="tsm">%s</text><text x="540" y="%d" class="tsm">%s</text>' % (y1 - 48, TS('приплив', 'supply fan'), y2 + 62, TS('витяжка', 'exhaust fan')))
    # labels
    lab = [(110, y1 - 40, TS('свіже OA', 'fresh air OA')), (1490, y1 - 40, TS('приплив SA', 'supply SA')),
           (1490, y2 + 66, TS('витяжне RA', 'return RA')), (110, y2 + 66, TS('викид EA', 'exhaust EA'))]
    o += ['<text x="%d" y="%d" class="slb">%s</text>' % l for l in lab]
    o.append(pill(200, y1 + 6, tf(oa), air_cls(oa)) + pill(1400, y1 + 6, tf(sa), air_cls(sa)))
    o.append(pill(1400, y2 + 6, tf(ra), air_cls(ra)) + pill(200, y2 + 6, tf(ea), air_cls(ea)))
    # sensors T4 (fresh intake) and T1 (return)
    o.append('<circle cx="380" cy="%d" r="17" class="sens"/><text x="380" y="%d" class="sst">T4</text>' % (y1, y1 + 6))
    o.append('<circle cx="1220" cy="%d" r="17" class="sens"/><text x="1220" y="%d" class="sst">T1</text>' % (y2, y2 + 6))
    return '<svg class="hrvs" viewBox="0 20 1600 545">%s</svg>' % ''.join(o)


# ================================================================ SVG: anti-cold / anti-hot ladder (SM 3.2.3)
def ladder_svg():
    # x axis: T4 from -12 to 50 °C
    x0, x1, t0, t1 = 80, 1520, -12.0, 50.0
    X = lambda t: x0 + (t - t0) / (t1 - t0) * (x1 - x0)
    zones = [(-12, -8, 'z0', ('стоп', 'stop')), (-8, -3, 'z1', ('швидк. 1', 'speed 1')), (-3, 2, 'z2', ('швидк. 2', 'speed 2')),
             (2, 39, 'z3', ('звичайна робота', 'normal control')), (39, 45, 'z1', ('швидк. 1', 'speed 1')), (45, 50, 'z0', ('стоп', 'stop'))]
    o = []
    for a, b, c, (u, e) in zones:
        o.append('<rect x="%.0f" y="90" width="%.0f" height="110" class="lz %s"/>' % (X(a), X(b) - X(a), c))
        o.append('<text x="%.0f" y="153" class="lzt">%s</text>' % ((X(a) + X(b)) / 2, TS(u, e)))
    for t in (-8, -3, 2, 39, 45):
        o.append('<path d="M%.0f 80 V230" class="ltk"/><text x="%.0f" y="262" class="ltl">%s</text>' % (X(t), X(t), TS(('%d °C' % t).replace('-', '−'), ('%d °C' % t).replace('-', '−'))))
    o.append('<path d="M%d 230 H%d" class="lax"/><text x="%d" y="300" class="ltl2">%s</text>' % (x0, x1, (x0 + x1) // 2, TS('температура свіжого повітря на вході T4 (пороги з гістерезисом 1 K)', 'fresh intake air temperature T4 (thresholds with 1 K hysteresis)')))
    o.append('<text x="%.0f" y="62" class="ltl3">%s</text><text x="%.0f" y="62" class="ltl3">%s</text>' % (
        X(-5), TS('захист від холодного повітря', 'anti-cold air restriction'), X(44), TS('від гарячого', 'anti-hot')))
    return '<svg class="lad" viewBox="40 30 1520 290">%s</svg>' % ''.join(o)


# ================================================================ 1 Title
S('''
<div class="title-grid">
 <div>
  %s
  <h1 class="a" style="margin-top:46px;font-size:80px">%s</h1>
  <p class="lead a" style="margin-top:28px">%s</p>
  <div class="bdgs a" style="margin-top:38px">%s%s%s%s</div>
 </div>
 <div class="hero a" style="background:#fff;border-radius:26px;padding:24px"><img src="%s"><img src="%s" style="margin-top:18px;max-height:170px"></div>
</div>''' % (tag('Урок 11 · Для проєктувальників', 'Lesson 11 · For design engineers', 'grad'),
             T('Вентиляція з <span class="c">Midea VRF</span>', 'Ventilation with <span class="c">Midea VRF</span>'),
             T('Рекуператори Midea HRV DC: принцип, лінійка, режими, автоматика і підбір. AHU Kit: як підключити припливну DX-установку до зовнішнього блока VRF',
               'Midea HRV DC recuperators: principle, range, modes, controls and selection. AHU Kit: how to connect a DX air handling unit to a VRF outdoor unit'),
             badge('200–2000', 'м³/год, 8 моделей HRV', 'm³/h, 8 HRV models'), badge('до 83 %', 'температурний ККД (H)', 'temperature efficiency (H)'),
             badge('1,8–168', 'кВт на один AHU Kit', 'kW per AHU Kit'), badge('0–10 В', 'керування від DDC', 'DDC control'),
             IMG['doc_hrv'], IMG['doc_chain']), 'title')

# ================================================================ 2 Agenda
agenda = [('5', 'Навіщо рекуператор у проєкті з VRF', 'Why a recuperator in a VRF project'), ('12', 'Midea HRV: принцип, лінійка, конструкція, фільтри', 'Midea HRV: principle, range, design, filters'),
          ('10', 'Режими, авто-швидкість, захисти, інтеграція у VRF', 'Modes, auto speed, protections, VRF integration'), ('8', 'Підбір, приклад розрахунку, монтаж', 'Selection, worked example, installation'),
          ('20', 'AHU Kit: схеми, сумісність, підбір, керування, монтаж', 'AHU Kit: schemes, compatibility, selection, controls, installation'), ('5', 'DX-установки Midea і чек-лист', 'Midea DX AHUs and checklist')]
ag = ''.join('<div class="ag"><em>%s\'</em>%s</div>' % (m, T(u, e)) for m, u, e in agenda)
S('%s%s<div class="agenda a">%s</div><div class="ag qa a" style="margin-top:22px;max-width:820px"><em>30\'</em>%s</div>%s' % (
    tag('План уроку · 1,5 год', 'Lesson plan · 1.5 h'), h2('Що розберемо сьогодні', 'What we will cover today'), ag, T('Запитання та тест', 'Q&A and test'),
    note('Цифри — з технічної документації Midea: V8 HRV Technical Manual 2026 і Service Manual 2024, технічні дані AHU Kit 2026 (UA), каталог VRF + DX AHU 2024. Коди — з прайсу Ромстал.',
         'Figures come from Midea documentation: V8 HRV Technical Manual 2026 and Service Manual 2024, AHU Kit technical data 2026 (UA), VRF + DX AHU catalogue 2024. Codes come from the Romstal price list.')))

# ================================================================ 3 Why
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:36px;align-items:start"><div class="kp a">%s%s%s</div><div>%s%s</div></div>''' % (
    st('in'), h2('VRF не подає свіже повітря', 'VRF does not supply fresh air'),
    kpi('0 м³/год', 'внутрішні блоки VRF лише перемішують повітря приміщення: CO₂ і вологу треба видаляти окремо', 'VRF indoor units only recirculate room air: CO₂ and moisture must be removed separately'),
    kpi('%s кВт' % fmt(QFULL), 'стільки треба, щоб нагріти 1000 м³/год свіжого повітря з −7 до 22 °C без рекуперації', 'needed to heat 1000 m³/h of fresh air from −7 to 22 °C without recovery'),
    kpi('%s кВт' % fmt(QREC), 'з них поверне рекуператор HRV-D1000(C) на швидкості H (ККД %s %%)' % fmt(ETA * 100), 'of which an HRV-D1000(C) returns at H speed (efficiency %s %%)' % fmt(ETA * 100).replace(',', '.')),
    card('Що дає рекуператор', 'What a recuperator does', [
        ('Подає свіже повітря і видаляє відпрацьоване збалансовано: приплив ≈ витяжці.', 'Supplies fresh air and removes stale air in balance: supply ≈ exhaust.'),
        ('Ентальпійний теплообмінник повертає тепло і частину вологи: взимку повітря менше пересушене, влітку менше вологи надходить у приміщення.', 'The enthalpy core returns heat and part of the moisture: less dry air in winter, less humidity entering in summer.'),
        ('Навантаження на VRF від свіжого повітря падає в кілька разів, тому менше і зовнішній блок.', 'The fresh-air load on the VRF drops several times, so the outdoor unit gets smaller.'),
        ('Підключається до лінії зв’язку VRF і керується з тих самих пультів і BMS.', 'Connects to the VRF communication bus and is controlled from the same controllers and BMS.')], 'sm2'),
    note('Розрахунок: Q = 0,335 · L · Δt, Вт (L у м³/год). Приклад на −7 °C, бо нижче вмикається захист від холодного повітря (далі в уроці).',
         'Calculation: Q = 0.335 · L · Δt, W (L in m³/h). The example uses −7 °C because below that the anti-cold protection acts (later in this lesson).')), 'fill')

# ================================================================ 4 Principle (animated)
S('%s%s<div class="a card svgc">%s</div><div class="grid g3 a" style="gap:22px;margin-top:18px">%s%s%s</div>' % (
    st('hrv', ('принцип', 'principle')), h2('Принцип: два потоки через один теплообмінник', 'Principle: two airflows through one core'), hrv_svg('hx'),
    card('Потоки не змішуються', 'Airflows do not mix', [('Свіже і витяжне повітря проходять сусідніми каналами пластин; тепло і волога переходять крізь стінку.', 'Fresh and extract air pass through adjacent plate channels; heat and moisture cross the wall.')], 'sm2'),
    card('Що на схемі', 'What the scheme shows', [('−7 °C надворі, 22 °C у приміщенні, D1000 на H: приплив %s °C, викид %s °C.' % (fmt(TSUP), fmt(TEXH)),
                                                  '−7 °C outdoors, 22 °C indoors, D1000 at H: supply %s °C, exhaust %s °C.' % (fmt(TSUP).replace(',', '.'), fmt(TEXH).replace(',', '.')))], 'sm2'),
    card('Два вентилятори DC', 'Two DC fans', [('Припливний і витяжний, 3 швидкості. Фільтри на вході свіжого і витяжного повітря.', 'Supply and exhaust, 3 speeds. Filters on the fresh and extract air inlets.')], 'sm2')), 'fill md9')

# ================================================================ 5 Range
rows = [[('HRV-%s(C)' % m, 'HRV-%s(C)' % m), c, str(q), str(p), str(w[0]), d, str(kg), du] for m, c, q, p, w, _, _, _, d, kg, du, _, _ in HRV]
S('%s%s%s%s' % (
    st('hrv', ('лінійка', 'range')), h2('Midea HRV DC: 8 моделей у прайсі Ромстал', 'Midea HRV DC: 8 models at Romstal'),
    table([('Модель', 'Model'), ('Код Ромстал', 'Romstal code'), ('м³/год', 'm³/h'), ('Тиск, Па', 'ESP, Pa'), ('Вт (H)', 'W (H)'), ('Габарити L×W×H, мм', 'L×W×H, mm'), ('кг', 'kg'), ('Повітропровід', 'Duct')],
          rows, 'gl c'),
    note('Тиск і потужність — для швидкості H з фільтрами G4. Живлення 1~220–240 В. Пульт WDC3-86S2 — код 81MD7008.',
         'ESP and power at H speed with G4 filters. Power supply 1~220–240 V. WDC3-86S2 wired controller: code 81MD7008.')), 'fill')

# ================================================================ 6 Efficiency and noise
rows = [[r[0], '/'.join(fmt(v) for v in r[5]), '/'.join(fmt(v) for v in r[6]), '/'.join(fmt(v) if v != int(v) else str(int(v)) for v in r[7]),
         '/'.join(str(v) for v in r[4])] for r in HRV]
S('''%s%s<div class="split" style="grid-template-columns:1.25fr .75fr;gap:34px;align-items:start"><div>%s</div><div class="kp a">%s%s%s</div></div>''' % (
    st('hrv', ('ККД і шум', 'efficiency and noise')), h2('ККД, шум і споживання на трьох швидкостях', 'Efficiency, noise and power at three speeds'),
    table([('Модель', 'Model'), ('ККД за t, % H/M/L', 'Temp. eff., % H/M/L'), ('ККД за ентальпією, %', 'Enthalpy eff., %'), ('дБ(А) H/M/L', 'dB(A) H/M/L'), ('Вт H/M/L', 'W H/M/L')], rows, 'gl c sm nw'),
    kpi('75–83 %', 'температурний ККД на H; на L — до 87 %: що менша витрата, то довше повітря в теплообміннику', 'temperature efficiency at H; at L up to 87 %: the lower the flow, the longer the air stays in the core'),
    kpi(('33–53 дБ(А)', '33–53 dB(A)'), 'на швидкості H, 1,5 м під блоком у безлунній камері; на об’єкті буде вище', 'at H speed, 1.5 m below the unit in an anechoic room; on site it will be higher'),
    kpi('×3 L→H', 'потужність вентиляторів зростає втричі і більше від L до H', 'fan power grows three times or more from L to H')), 'fill')

# ================================================================ 7 Construction
S('''%s%s<div class="grid g3 a" style="gap:22px;align-items:start">%s%s%s</div>%s''' % (
    st('hrv', ('конструкція', 'design')), h2('Три типи корпусу', 'Three casing types'),
    DOC('doc_parts_s', 'HRV-D200…D400(C): повітроводи всередині з пінопласту, датчик тиску — опція', 'HRV-D200…D400(C): foam air ducts inside, pressure sensor optional', 330),
    DOC('doc_parts_m', 'HRV-D500…D1000(C): металеві канали, круглі патрубки Ø244', 'HRV-D500…D1000(C): sheet-metal ducts, Ø244 round spigots', 330),
    DOC('doc_parts_l', 'HRV-D1500…D2000(C): великий корпус 615–685 мм, прямокутні патрубки', 'HRV-D1500…D2000(C): large 615–685 mm casing, rectangular spigots', 330),
    '<div class="grid g3 a" style="gap:22px;margin-top:20px">%s%s%s</div>' % (
        card('Що всередині', 'What is inside', [('Ентальпійний теплообмінник, 2 фільтри, 2 DC-вентилятори, заслінка байпасу, щит керування.', 'Enthalpy core, 2 filters, 2 DC fans, bypass damper, control box.')], 'sm2'),
        card('Доступ', 'Access', [('Фільтри і теплообмінник виймаються через бічні дверцята: під ними потрібен ревізійний люк 450×450 мм.', 'Filters and core come out through the side door: a 450×450 mm access hatch is needed beneath it.')], 'sm2'),
        card('Висота', 'Height', [('272 мм (200–400), 390 мм (500–1000): поміщаються в звичайну підвісну стелю.', '272 mm (200–400), 390 mm (500–1000): they fit an ordinary suspended ceiling.')], 'sm2'))), 'fill')

# ================================================================ 8 Filters
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:34px;align-items:start"><div>%s%s</div><div>%s</div></div>''' % (
    st('hrv', ('фільтри', 'filters')), h2('Фільтри: штатні G4 і опції тонкого очищення', 'Filters: standard G4 and fine-filter options'),
    table([('Комплект фільтрів', 'Filter set'), ('Свіже повітря', 'Fresh air'), ('Приплив у приміщення', 'Supply to room')],
          [[('G4 (штатно)', 'G4 (standard)'), '160 Па', '160 Па'], ['F7 + M5', '110 Па', '145 Па'], [('F8 (свіже) / F6 (приплив)', 'F8 (fresh) / F6 (supply)'), '125 Па', '135 Па'], ['(F8 + F6) + F6', '105 Па', '135 Па']], 'gl c'),
    note('Вільний тиск HRV-D1000(C) на швидкості H (TM, табл. 1.2). Для решти моделей картина та сама: тонкі фільтри забирають 30–60 Па.',
         'HRV-D1000(C) external static pressure at H speed (TM, tab. 1.2). Other models behave the same: fine filters take 30–60 Pa.'),
    card('Як вибрати', 'How to choose', [
        ('G4 — базовий захист теплообмінника і вентиляторів від пилу.', 'G4: basic protection of the core and fans from dust.'),
        ('F7 + M5 — місто, офіси, школи: затримують дрібний пил і пилок.', 'F7 + M5: city, offices, schools: catch fine dust and pollen.'),
        ('F8 + F6 — підвищені вимоги до чистоти повітря, PM2.5.', 'F8 + F6: higher air cleanliness requirements, PM2.5.'),
        ('Потужність вентиляторів з тонкими фільтрами не змінюється — падає вільний тиск. Мережу повітроводів перевіряйте за кривими саме для вибраних фільтрів.', 'Fan power does not change with fine filters, the available pressure drops. Check the duct network against the curves for the chosen filters.'),
        ('Забруднення фільтрів контролює реле перепаду тиску (порт CN5) — опція.', 'Filter clogging is monitored by a differential pressure switch (port CN5), optional.')], 'sm2')), 'fill')

# ================================================================ 9 Modes (bypass scheme)
S('%s%s<div class="a card svgc">%s</div><div class="grid g4 a" style="gap:18px;margin-top:16px">%s%s%s%s</div>' % (
    st('ctl', ('режими', 'modes')), h2('Режими: рекуперація, байпас, Auto, Free cooling', 'Modes: heat exchange, bypass, Auto, free cooling'), hrv_svg('bp'),
    card('Рекуперація', 'Heat exchange', [('Обидва потоки через теплообмінник. Єдиний режим для блоків без заслінки байпасу.', 'Both flows through the core. The only mode for units without a bypass damper.')], 'sm2'),
    card('Байпас', 'Bypass', [('Свіже повітря йде в обхід теплообмінника — без нагріву і охолодження.', 'Fresh air goes around the core: no heating or cooling.')], 'sm2'),
    card('Auto', 'Auto', [('|T1 − T4| > 5 K — рекуперація; менше 5 K — байпас: рекуперувати нічого.', '|T1 − T4| > 5 K: heat exchange; under 5 K: bypass, nothing to recover.')], 'sm2'),
    card('Free cooling', 'Free cooling', [('T1 > T4 — байпас: прохолодне зовнішнє повітря охолоджує приміщення. T1 ≤ T4 — рекуперація холоду.', 'T1 > T4: bypass, cool outdoor air cools the room. T1 ≤ T4: cooling recovery.')], 'sm2')), 'fill md9')

# ================================================================ 10 Fan speed and air quality
S('''%s%s<div class="split" style="grid-template-columns:1.15fr .85fr;gap:34px;align-items:start"><div>%s%s</div><div>%s%s</div></div>''' % (
    st('ctl', ('швидкість', 'fan speed')), h2('Швидкість вентиляторів: вручну, за якістю повітря або за T4', 'Fan speed: manual, by air quality or by T4'),
    table([('Датчик (опція)', 'Sensor (option)'), ('Швидкість 1 від', 'Speed 1 from'), ('Швидкість 2 від', 'Speed 2 from'), ('Швидкість 3 від', 'Speed 3 from'), ('Стоп нижче', 'Stop below')],
          [['CO₂, ppm', '550', '800', '1000', '450'], [('PM2.5, мкг/м³', 'PM2.5, µg/m³'), '25', '50', '75', '15'], [('Формальдегід, мг/м³', 'Formaldehyde, mg/m³'), '0,030', '0,065', '0,10', '0,015']], 'gl c'),
    note('Сервісна інструкція, 3.2.2: пороги на підвищення; знижується швидкість на нижчих значеннях (гістерезис), наприклад CO₂ 900 / 700 / 450 ppm. Обирається найвищий запит з трьох датчиків.',
         'Service manual, 3.2.2: thresholds on the way up; speed drops at lower values (hysteresis), e.g. CO₂ 900 / 700 / 450 ppm. The highest demand of the three sensors wins.'),
    card('Режими вентиляторів', 'Fan modes', [
        ('Підпір: витяжка на одну швидкість нижча за приплив. Для чистих зон.', 'Positive pressure: exhaust one speed below supply. For clean zones.'),
        ('Розрідження: навпаки. Для санвузлів, курилень. Тихий режим — швидкість 1.', 'Negative pressure: the reverse. For toilets, smoking rooms. Silent mode: speed 1.'),
        ], 'sm2'),
    card('Auto без датчиків', 'Auto without sensors', [
        ('Швидкість за T4: у мороз і спеку — нижча, щоб не навантажувати VRF.', 'Speed follows T4: lower in frost and heat to spare the VRF.'),
        ('З датчиками: після 1 год простою — 6 хв на швидкості 1 для перевірки повітря.', 'With sensors: after 1 h off, 6 min at speed 1 to re-check the air.')], 'sm2')), 'fill')

# ================================================================ 11 Protections
S('''%s%s<div class="a card svgc">%s</div><div class="split" style="grid-template-columns:1fr 1fr;gap:28px;margin-top:20px;align-items:start">%s%s</div>''' % (
    st('ctl', ('захисти', 'protections')), h2('Захист від холодного і гарячого повітря', 'Anti-cold and anti-hot air restriction'), ladder_svg(),
    card('Що це означає для України', 'What it means for Ukraine', [
        ('Нижче −8 °C на вході свіжого повітря вентилятори зупиняються: блок не подає мороз у приміщення і не перевантажує VRF.', 'Below −8 °C at the fresh-air intake the fans stop: the unit does not blow frost into the room or overload the VRF.'),
        ('Від −8 до 2 °C витрата знижується до швидкості 1–2.', 'From −8 to 2 °C airflow is reduced to speed 1–2.'),
        ('Якщо вентиляція потрібна і в розрахунковий мороз, це треба вирішити в проєкті: попередній підігрів свіжого повітря перед рекуператором.', 'If ventilation is needed at design frost too, solve it in the project: pre-heat the fresh air before the recuperator.')], 'sm2'),
    card('Оцінка підігрівача (приклад)', 'Pre-heater estimate (example)', [
        ('1000 м³/год з −22 до −5 °C: 0,335 · 1000 · 17 = %s кВт.' % fmt(QPRE), '1000 m³/h from −22 to −5 °C: 0.335 · 1000 · 17 = %s kW.' % fmt(QPRE).replace(',', '.')),
        ('Тип підігрівача, його автоматика і захист від замерзання — рішення проєкту; у документації HRV його немає.', 'Pre-heater type, controls and freeze protection are a project decision; the HRV documentation has none.'),
        ('Для порівняння: каталог Midea DX AHU вимагає секцію попереднього підігріву до понад 0 °C для установок свіжого повітря в обігріві нижче 0 °C.', 'For comparison: the Midea DX AHU catalogue requires a pre-heat section to above 0 °C for fresh-air units heating below 0 °C.')], 'sm2')), 'fill')

# ================================================================ 12 VRF integration
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:34px;align-items:start"><div>%s%s</div><div>%s</div></div>''' % (
    st('ctl', ('інтеграція у VRF', 'VRF integration')), h2('HRV — внутрішній блок системи VRF', 'HRV is an indoor unit of the VRF system'),
    table([('Зовнішні блоки', 'Outdoor units'), ('V8 HRV', 'V8 HRV')],
          [[('V8, V8i, V8S, V8 Mini (R410A і R32)', 'V8, V8i, V8S, V8 Mini (R410A and R32)'), ('+так', '+yes')], ['V6, V6i, VX, VXi, V6R, VC Pro, VCi, Mini C', ('+так', '+yes')], ['V4+, V4+W, V5X, Mini VRF', ('-ні', 'no')]], 'gl'),
    note('Сервісна інструкція V8 HRV, розділ 1. HRV не має фреонового контуру: він займає адресу в лінії зв’язку, а не продуктивність зовнішнього блока.',
         'V8 HRV service manual, section 1. The HRV has no refrigerant circuit: it takes an address on the communication bus, not outdoor unit capacity.'),
    card('Підключення і керування', 'Wiring and control', [
        ('Зв’язок з ЗБ: PQE або M1M2 (HyperLink) — лише один із двох, однакові порти з обох боків.', 'Link to the ODU: PQE or M1M2 (HyperLink): only one of the two, same ports on both ends.'),
        ('D1D2 — групове керування шлейфом і центральний контролер; пульт групи — на X1X2 одного з блоків.', 'D1D2: daisy-chained group control and central controller; the group controller goes on X1X2 of one unit.'),
        ('Пульт WDC3-86S2, центральні контролери і шлюзи BMS Midea.', 'WDC3-86S2 wired controller, Midea central controllers and BMS gateways.'),
        ('CN55 — сухий контакт дистанційного вимкнення (затримка — параметр N39), вихід аварії; опційна плата розширення #1 — 220 В вхід.', 'CN55: remote off dry contact (delay: parameter N39), alarm output; optional expansion board #1 has a 220 V input.'),
        ('Пуск можна прив’язати до якості повітря, температури T4 або до роботи компресора системи.', 'Start can follow air quality, T4 temperature or the system compressor signal.'),
        ('Пульт має стояти в тому ж приміщенні, що й блок, інакше змініть точку вимірювання температури.', 'Keep the wired controller in the same space as the unit, otherwise change the temperature sampling point.')], 'sm2')), 'fill')

# ================================================================ 13 Selection
S('''%s%s<div class="split" style="grid-template-columns:.95fr 1.05fr;gap:34px;align-items:start"><div>%s%s</div><div>%s</div></div>''' % (
    st('des', ('підбір', 'selection')), h2('Підбір: витрата і тиск мережі за кривою вентилятора', 'Selection: airflow and pressure on the fan curve'),
    DOC('doc_f1000', 'TM, рис. 8.6: HRV-D1000(C), фільтри G4. По горизонталі вільний тиск, Па; по вертикалі витрата, м³/год', 'TM, fig. 8.6: HRV-D1000(C), G4 filters. Horizontal: static pressure, Pa; vertical: airflow, m³/h', 420),
    note('Криві для фільтрів F7+M5 і F8+F6 — на с. 15–17 Technical Manual.', 'Curves for F7+M5 and F8+F6 filters are on pp. 15–17 of the Technical Manual.'),
    card('Порядок і приклад', 'Procedure and example', [
        ('1. Витрата — за нормами для об’єкта. Приклад: офіс, 25 осіб × 40 м³/год = 1000 м³/год (норму беріть з чинних ДБН для вашого об’єкта).', '1. Airflow per the applicable standards. Example: office, 25 people × 40 m³/h = 1000 m³/h (take the rate from the standards for your building).'),
        ('2. Опір мережі: повітроводи, решітки, клапани, зовнішні решітки. Приклад: 120 Па на найгіршій гілці.', '2. Network pressure drop: ducts, grilles, dampers, louvres. Example: 120 Pa on the worst branch.'),
        ('3. Точка 1000 м³/год / 120 Па: HRV-D800(C) не дотягує (на H дає 800 м³/год при 140 Па і ~1000 м³/год лише при ~50 Па).', '3. Point 1000 m³/h / 120 Pa: HRV-D800(C) falls short (at H it gives 800 m³/h at 140 Pa and ~1000 m³/h only at ~50 Pa).'),
        ('4. HRV-D1000(C) на H дає ~1100 м³/год при 120 Па — підходить; запас знімаємо регулюванням.', '4. HRV-D1000(C) at H gives ~1100 m³/h at 120 Pa: it fits; trim the margin when balancing.'),
        ('5. З фільтрами F7+M5 перевірте точку за кривою для F7+M5.', '5. With F7+M5 filters, re-check the point on the F7+M5 curve.'),
        ('6. Більше 2000 м³/год — кілька блоків або DX-установка з AHU Kit (друга частина уроку).', '6. Above 2000 m³/h: several units or a DX AHU with an AHU Kit (second part of the lesson).')], 'sm2')), 'fill')

# ================================================================ 14 Energy example
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:34px;align-items:start"><div class="kp a">%s%s%s%s</div><div>%s%s</div></div>''' % (
    st('des', ('розрахунок', 'calculation')), h2('Скільки тепла повертає HRV-D1000(C)', 'How much heat an HRV-D1000(C) returns'),
    kpi('%s °C' % fmt(TSUP), 'температура припливу: −7 + 0,828 · (22 − (−7))', 'supply temperature: −7 + 0.828 · (22 − (−7))'),
    kpi('%s кВт' % fmt(QREC), 'повернуте тепло: 0,335 · 1000 · (17,0 − (−7)) / 1000', 'recovered heat: 0.335 · 1000 · (17.0 − (−7)) / 1000'),
    kpi('%s кВт' % fmt(PFAN, 2), 'споживання двох вентиляторів на H (G4)', 'two fans at H (G4)'),
    kpi('≈ %d' % round(COPR), 'кВт тепла на 1 кВт електрики вентиляторів', 'kW of heat per 1 kW of fan power'),
    table(['', ('Без рекуперації', 'No recovery'), ('HRV-D1000(C)', 'HRV-D1000(C)')],
          [[('Догріти свіже повітря до 22 °C', 'Heat fresh air to 22 °C'), '%s кВт' % fmt(QFULL), '%s кВт' % fmt(QFULL - QREC)],
           [('Температура перед VRF', 'Temperature reaching the VRF'), '−7 °C', '%s °C' % fmt(TSUP)]], 'gl c'),
    note('Збалансовані потоки, швидкість H, фільтри G4, ККД з табл. 1.2 TM. Залишок %s кВт добирає VRF або підігрівач. Влітку той самий теплообмінник повертає холод і частину вологи.' % fmt(QFULL - QREC),
         'Balanced flows, H speed, G4 filters, efficiency from TM tab. 1.2. The remaining %s kW is covered by the VRF or a heater. In summer the same core recovers cooling and part of the moisture.' % fmt(QFULL - QREC).replace(',', '.'))), 'fill')

# ================================================================ 15 Installation
S('''%s%s<div class="split" style="grid-template-columns:.8fr 1.2fr;gap:34px;align-items:start"><div>%s</div><div class="grid g2" style="gap:20px">%s%s%s%s</div></div>''' % (
    st('des', ('монтаж', 'installation')), h2('Розміщення і монтаж', 'Placement and installation'),
    DOC('doc_space', 'TM, 3.2: сервісний простір — люк 450×450 мм під щитом керування, 400 і 1000 мм від стін', 'TM, 3.2: service space: 450×450 mm hatch below the control box, 400 and 1000 mm from walls', 470),
    card('Не можна', 'Do not install', [('Кухні з масляним туманом, корозійні і горючі гази, морське узбережжя, вибухонебезпечні зони, мережі з великими стрибками напруги.', 'Kitchens with oil mist, corrosive and flammable gases, sea coast, explosive areas, grids with large voltage swings.')], 'sm2'),
    card('Кріплення', 'Mounting', [('Рівна міцна стеля, не на несучі балки і колони. Блоки 1500–2000 важать 168–195 кг — перевірте конструкцію.', 'Level, strong ceiling, not on load-bearing beams and columns. Units 1500–2000 weigh 168–195 kg: check the structure.')], 'sm2'),
    card('Повітроводи', 'Ducts', [('Забір і викид на фасаді рознести; повітроводи свіжого і викидного повітря в теплому об’ємі — з тепло- і пароізоляцією, щоб не було конденсату.', 'Separate intake and exhaust on the façade; insulate fresh-air and exhaust ducts inside the warm space against condensation.')], 'sm2'),
    card('Шум', 'Noise', [('Не ставте над робочими місцями і спальнями; гнучкі вставки і шумоглушники на припливі для 1500–2000 (51–53 дБ(А)).', 'Do not place above desks and bedrooms; flexible connectors and supply silencers for 1500–2000 (51–53 dB(A)).')], 'sm2')), 'fill')

# ================================================================ 16 Electrical and errors
rows = [[('HRV-%s(C)' % r[0], 'HRV-%s(C)' % r[0]), fmt(r[11]), str(r[12])] for r in HRV]
S('''%s%s<div class="split" style="grid-template-columns:.7fr 1.3fr;gap:34px;align-items:start"><div>%s%s</div><div>%s</div></div>''' % (
    st('des', ('електрика і коди', 'electrics and codes')), h2('Електроживлення і основні коди помилок', 'Power supply and main error codes'),
    table([('Модель', 'Model'), ('MCA, А', 'MCA, A'), ('MFA, А', 'MFA, A')], rows, 'gl c sm'),
    note('1~220–240 В, допуск 198–264 В; кабель живлення 3 × 2,5 мм².', '1~220–240 V, tolerance 198–264 V; supply cable 3 × 2.5 mm².'),
    table([('Код', 'Code'), ('Що означає', 'Meaning'), ('Що перевірити', 'What to check')],
          [['C21', ('немає зв’язку внутрішній — зовнішній блок', 'no IDU–ODU communication'), ('PQE / M1M2, однакові порти, адреса', 'PQE / M1M2, matching ports, address')],
           ['U38 · C11', ('адресу не задано / дубль адреси', 'address not set / duplicate address'), ('задати адресу з пульта', 'set the address from the controller')],
           ['U12', ('не задано код продуктивності', 'capacity code not set'), ('налаштування плати', 'board settings')],
           ['E21 · E24 · E81', ('датчик T0 / T1 / TA: обрив або КЗ', 'T0 / T1 / TA sensor open or short'), ('роз’єми CN81 / CN82, опір датчика', 'connectors CN81 / CN82, sensor resistance')],
           ['dE0 · dE2 · dE4', ('датчик CO₂ / PM2.5 / формальдегіду', 'CO₂ / PM2.5 / formaldehyde sensor'), ('CN30, живлення 5 В', 'CN30, 5 V supply')],
           ['C41 · J…', ('зв’язок з платою вентиляторів, захисти двигуна', 'fan board link, motor protections'), ('кабель CN4 / CN8, заклинювання крильчатки', 'CN4 / CN8 cable, impeller jam')],
           ['d61 · d51', ('статус: дистанційне вимкнення / визначення тиску', 'status: remote off / static pressure detection'), ('не помилка: вхід CN55 / іде автоналаштування', 'not a fault: CN55 input / auto-adjust running')]], 'gl sm')), 'fill')

# ================================================================ 17 Divider AHU Kit
S('<div class="center">%s<h1 class="a" style="margin-top:46px">%s</h1><p class="lead a" style="margin-top:28px">%s</p><div class="a" style="margin-top:44px;background:#fff;border-radius:22px;padding:22px;display:inline-block"><img src="%s" style="max-height:230px"></div></div>' % (
    tag('Частина 2', 'Part 2', 'grad'), T('AHU Kit: <span class="c">DX-установка</span> на VRF', 'AHU Kit: a <span class="c">DX air handler</span> on VRF'),
    T('Коли потрібно більше 2000 м³/год, підготовка свіжого повітря з охолодженням і нагрівом або точне підтримання температури — центральна установка з фреоновим теплообмінником, підключена до зовнішнього блока Midea через AHU Kit.',
      'When you need more than 2000 m³/h, fresh air treated with cooling and heating, or tight temperature control: a central air handler with a DX coil connected to a Midea outdoor unit through an AHU Kit.'),
    IMG['doc_chain']), 'divider')

# ================================================================ 18 What is an AHU Kit
S('''%s%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:28px;margin-top:18px;align-items:start">%s%s</div>''' % (
    st('ahu'), h2('Що таке AHU Kit', 'What an AHU Kit is'),
    DOC('doc_ahuprin', 'Технічні дані AHU Kit, рис. 3-1.1: зовнішній блок VRF — AHU Kit — DX-установка; поруч звичайні внутрішні блоки. Керування: пульт Midea або сторонній DDC', 'AHU Kit technical data, fig. 3-1.1: VRF outdoor unit, AHU Kit, DX air handler; standard indoor units alongside. Control: Midea controller or third-party DDC', 260),
    card('У комплекті', 'In the box', [
        ('Плата керування, електронний розширювальний клапан (ЕРВ) з котушкою, фільтри.', 'Control board, electronic expansion valve (EEV) with coil, strainers.'),
        ('Шість датчиків: T0, T1, TA — повітря; T2A, T2, T2B — труби теплообмінника; подовжувачі 9 м. Дротовий пульт і плата індикації.', 'Six sensors: T0, T1, TA on air; T2A, T2, T2B on the coil pipes; 9 m extensions. Wired controller and display board.'),
        ], 'sm2'),
    card('Що постачає проєкт', 'What the project supplies', [
        ('DX-установку з повітряним охолодженням прямого випаровування — Midea або іншого виробника.', 'An air-cooled direct-expansion AHU, Midea or another make.'),
        ('Фреонопроводи ЗБ — Kit — AHU, живлення Kit (окреме від ЗБ), кабелі зв’язку.', 'Refrigerant piping ODU–Kit–AHU, Kit power supply (separate from the ODU), communication cables.'),
        ('За потреби — DDC-контролер (наприклад, SIEMENS): уставки і продуктивність сигналом 0–10 В або по Modbus.', 'If needed, a DDC controller (e.g. SIEMENS): setpoints and capacity by a 0–10 V signal or Modbus.')], 'sm2')), 'fill')

# ================================================================ 19 Range
S('''%s%s<div class="split" style="grid-template-columns:1.25fr .75fr;gap:34px;align-items:start"><div>%s%s</div><div>%s</div></div>''' % (
    st('ahu', ('моделі', 'models')), h2('П’ять моделей AHUKZ-F: від 1,8 до 168 кВт', 'Five AHUKZ-F models: 1.8 to 168 kW'),
    table([('Модель', 'Model'), ('Теплообмінник AHU, кВт', 'AHU coil, kW'), ('Труби вхід / вихід, мм', 'Pipes in / out, mm'), ('Маса, кг', 'Weight, kg')],
          [[m, U(c + ' кВт'), U(p), U(w)] for m, c, p, w in KIT], 'gl c nw'),
    note('Усі моделі: 220–240 В, 50/60 Гц, IPX4, корпус 479×384×134 мм. Працюють з R410A і R32. Цифра в назві — індекс продуктивності під’єднаної AHU.',
         'All models: 220–240 V, 50/60 Hz, IPX4, 479×384×134 mm casing. Work with R410A and R32. The number in the name is the connected AHU capacity index.'),
    DOC('doc_kit', 'AHU Kit Midea (каталог VRF + DX AHU)', 'Midea AHU Kit (VRF + DX AHU catalogue)', 330)), 'fill')

# ================================================================ 20 Schemes
S('''%s%s<div class="grid g2 a" style="gap:26px;align-items:start">%s%s</div><div class="grid g3 a" style="gap:20px;margin-top:18px">%s%s%s</div>''' % (
    st('ahu', ('схеми', 'schemes')), h2('Типові схеми: паралельні Kit і змішана система', 'Typical schemes: parallel Kits and a mixed system'),
    DOC('doc_ahupar', 'Рис. 5-1.2: до 4 Kit паралельно на одну AHU — ведучий і ведені, кожен на свою секцію теплообмінника', 'Fig. 5-1.2: up to 4 Kits in parallel on one AHU: master and slaves, each on its own coil section', 330),
    DOC('doc_ahumix', 'Рис. 5-1.3: AHU і внутрішні блоки VRF в одній фреоновій системі', 'Fig. 5-1.3: AHU and VRF indoor units in one refrigerant system', 330),
    card('До 4 Kit на AHU', 'Up to 4 Kits per AHU', [('Великі установки: Kit з’єднують паралельно на спільний або на окремі теплообмінники. Із ЗБ говорить лише ведучий Kit.', 'Large AHUs: Kits are paralleled onto a common or separate coils. Only the master Kit talks to the ODU.')], 'sm2'),
    card('Правило сусідніх моделей', 'Adjacent models rule', [('Найбільша і найменша модель у групі — сусідні: 04F + 03F можна, 04F + 02F — ні; 00F + 01F + 01F можна.', 'The largest and smallest model in a group must be adjacent: 04F + 03F yes, 04F + 02F no; 00F + 01F + 01F yes.')], 'sm2'),
    card('Змішана система', 'Mixed system', [('AHU разом із внутрішніми блоками — лише при керуванні за зворотним повітрям. Блоки свіжого повітря і гідромодулі в таку систему не входять.', 'AHU together with indoor units: return-air control only. Fresh-air units and hydro modules are not part of such a system.')], 'sm2')), 'fill')

# ================================================================ 21 Compatibility and control types
S('''%s%s<div class="split" style="grid-template-columns:1.2fr .8fr;gap:34px;align-items:start"><div>%s%s</div><div>%s</div></div>''' % (
    st('ahu', ('сумісність', 'compatibility')), h2('Сумісність і способи керування', 'Compatibility and control methods'),
    table([('Система', 'System'), 'V8', 'V6 / VX / VC', 'V6R', ('Mini C / Atom B', 'Mini C / Atom B'), 'V5X / V4+W'],
          [[('Лише AHU · за припливом (1)', 'AHU only · supply air (1)'), '+✓', '+✓', '-✕', '!✓*', '-✕'],
           [('Лише AHU · за зворотним (2)', 'AHU only · return air (2)'), '+✓', '+✓', '!✓**', '!✓*', '-✕'],
           [('Лише AHU · продуктивністю (3)', 'AHU only · capacity (3)'), '+✓', '+✓', '-✕', '-✕', '-✕'],
           [('AHU + внутрішні блоки · (2)', 'AHU + indoor units · (2)'), '+✓', '+✓', '+✓', '!✓*', '-✕']], 'gl c'),
    note('Табл. 7-1.1 технічних даних. * — з обмеженнями робочих умов; ** — потрібне спеціальне виконання. Коефіцієнт під’єднання 50–100 %. AHU Kit серії F не поєднують з блоками свіжого повітря (FAPU) і з AHU Kit серії D в одній системі.',
         'Tab. 7-1.1 of the technical data. * with operating condition limits; ** special version required. Connection ratio 50–100 %. F-series AHU Kits are not combined with fresh-air units (FAPU) or D-series AHU Kits in one system.'),
    card('Три способи керування', 'Three control methods', [
        ('1 — за температурою припливного повітря TA: AHU як установка свіжого повітря, стабільна температура подачі.', '1: by supply air temperature TA: the AHU as a fresh-air unit with stable supply temperature.'),
        ('2 — за температурою зворотного повітря T1: AHU поводиться як звичайний внутрішній блок і може стояти поруч з іншими.', '2: by return air temperature T1: the AHU behaves like a standard indoor unit and can share the system.'),
        ('3 — продуктивністю: сторонній DDC переводить ΔT = Tфакт − Tзад у сигнал 0–10 В (ступінь продуктивності або Te / Tc).', '3: by capacity: a third-party DDC converts ΔT = Tactual − Tset into a 0–10 V signal (capacity step or Te / Tc).'),
        ('Вибір T1 / TA — перемикач SW4-1; після зміни DIP вимкнути і ввімкнути живлення плати.', 'T1 / TA is chosen with SW4-1; power-cycle the board after changing DIPs.')], 'sm2')), 'fill')

# ================================================================ 22 Selection by DIP index
rows = [['!%d HP' % hp if hp == 10 else '%d HP' % hp, U(c + ' кВт'), U(h + ' кВт'), U(v + ' см³'), U(r), U(s)] for hp, c, h, v, r, s in DIP02]
S('''%s%s<div class="split" style="grid-template-columns:1.3fr .7fr;gap:30px;align-items:start"><div>%s%s</div><div>%s</div></div>''' % (
    st('ahu', ('підбір', 'selection')), h2('Підбір Kit: три діапазони для теплообмінника AHU', 'Kit selection: three ranges for the AHU coil'),
    table([('DIP-індекс', 'DIP index'), ('Холод', 'Cooling'), ('Тепло', 'Heating'), ('Об’єм труб ТО', 'Coil volume'), ('м³/год · за T1', 'm³/h · by T1'), ('м³/год · за TA', 'm³/h · by TA')], rows, 'gl c sm'),
    note('Фрагмент табл. 11.4 для AHUKZ-02F. Холод: Te = 6 °C, повітря 27 / 19 °C; тепло: Tc = 48 °C, повітря 20 / 15 °C. Повна таблиця — від 0,8 до 60 HP.',
         'Fragment of tab. 11.4 for AHUKZ-02F. Cooling: Te = 6 °C, air 27 / 19 °C; heating: Tc = 48 °C, air 20 / 15 °C. The full table runs from 0.8 to 60 HP.'),
    card('Приклад', 'Example', [
        ('AHU свіжого повітря: 28 кВт холоду, 3000 м³/год.', 'Fresh-air AHU: 28 kW cooling, 3000 m³/h.'),
        ('28 кВт → індекс 10 HP (25–30 кВт) → AHUKZ-02F.', '28 kW → index 10 HP (25–30 kW) → AHUKZ-02F.'),
        ('Керування за TA: 3000 м³/год у межах 2240–3360 — так.', 'TA control: 3000 m³/h within 2240–3360: yes.'),
        ('Об’єм труб теплообмінника від виробника AHU — 6070–8380 см³.', 'Coil tube volume from the AHU maker: 6070–8380 cm³.'),
        ('Зовнішній блок — за сумою продуктивностей, коефіцієнт під’єднання 50–100 %.', 'Outdoor unit by total capacity, connection ratio 50–100 %.'),
        ('Вийшли за межі — ресурс ЗБ, діапазон роботи і надійність падають.', 'Out of range: ODU life, operating range and reliability suffer.')], 'sm2')), 'fill')

# ================================================================ 23 Controls
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:28px;align-items:start"><div>%s%s</div><div>%s</div></div>''' % (
    st('ahu', ('керування', 'controls')), h2('Керування: пульт Midea або DDC', 'Control: Midea controller or DDC'),
    DOC('doc_ctl', 'Каталог VRF + DX AHU: заводські пульти, DDC сухими контактами та аналогом, DDC по Modbus', 'VRF + DX AHU catalogue: factory controllers, DDC by contacts and analogue, DDC by Modbus', 250),
    DOC('doc_sup', 'Керування за припливним повітрям: датчики T0, TA і T1', 'Supply air control: T0, TA and T1 sensors', 300, 'style="margin-top:16px"'),
    card('Що вміє Kit', 'What the Kit can do', [
        ('Заводські: дротовий WDC3-86S, пульт ДК 12F1 з платою індикації, центральний IMMPRO II.', 'Factory: WDC3-86S wired, 12F1 remote with display box, IMMPRO II central.'),
        ('Сторонній DDC: вхід 0–10 В — ступені продуктивності або уставка температури TS.', 'Third-party DDC: 0–10 V input for capacity steps or temperature setpoint TS.'),
        ('Режим зі стороннього контролера — сухі контакти CN56: охолодження / обігрів.', 'Mode from a third-party controller: dry contacts CN56: cooling / heating.'),
        ('Modbus RTU — для BMS.', 'Modbus RTU for BMS.'),
        ('Вентилятор AHU: виходи LOW / MIDDLE / HIGH або 0–10 В (ENC2–ENC4); навантаження виходів 2,5–3,5 А (00F–01F) і 14–15 А (02F–04F).', 'AHU fan: LOW / MIDDLE / HIGH outputs or 0–10 V (ENC2–ENC4); output load 2.5–3.5 A (00F–01F) and 14–15 A (02F–04F).'),
        ('Адресу Kit задають лише заводським пультом (U38, якщо не задано), навіть якщо керує DDC.', 'The Kit address is set only with a factory controller (U38 if missing), even when a DDC is in charge.'),
        ('Один DDC — одна AHU; при паралельних Kit DDC під’єднують лише до ведучого.', 'One DDC per AHU; with parallel Kits the DDC goes to the master only.')], 'sm2')), 'fill')

# ================================================================ 24 Installation
S('''%s%s<div class="split" style="grid-template-columns:.75fr 1.25fr;gap:34px;align-items:start"><div>%s</div><div class="grid g2" style="gap:20px">%s%s%s%s</div></div>''' % (
    st('ahu', ('монтаж', 'installation')), h2('Монтаж AHU Kit: шість правил', 'Installing the AHU Kit: six rules'),
    DOC('doc_ahusys', 'Рис. 2: схема системи — ЗБ (1), Kit (2), AHU (3), датчики 8–12, пульти 6, 16, 17', 'Fig. 2: system diagram: ODU (1), Kit (2), AHU (3), sensors 8–12, controllers 6, 16, 17', 400),
    card('Положення', 'Orientation', [('Kit — тільки вертикально. Винесений з корпусу ЕРВ — вертикально, не далі 5 м; тоді Kit можна й горизонтально.', 'Kit vertical only. An EEV moved out of the box stays vertical, within 5 m; then the Kit may lie flat.')], 'sm2'),
    card('Траса', 'Piping', [('Kit — AHU ≤ 8 м. Пайка з азотом 0,02–0,03 МПа. ЗБ — Kit — за інструкцією ЗБ.', 'Kit to AHU ≤ 8 m. Braze under nitrogen at 0.02–0.03 MPa. ODU–Kit per the ODU manual.')], 'sm2'),
    card('Місце', 'Location', [('−25…52 °C, без дощу і прямого сонця, не на ЗБ і не над ним.', '−25…52 °C, no rain or direct sun, not on or above the ODU.')], 'sm2'),
    card('Повітря на теплообміннику', 'Air at the coil', [('На вході ТО AHU: холод 17–43 °C, тепло 5–30 °C. Свіже повітря взимку — після підігрівача.', 'At the AHU coil inlet: cooling 17–43 °C, heating 5–30 °C. Winter fresh air after a pre-heater.')], 'sm2')) +
    warn('Kit і AHU живлять від спільного джерела, окремо від зовнішнього блока; заземлення спільне. Датчики T2A / T2 / T2B — у гільзи на трубах теплообмінника, T1 / T0 / TA — у потоці повітря.',
         'Kit and AHU share one supply, separate from the outdoor unit; common earthing. T2A / T2 / T2B go into pockets on the coil pipes, T1 / T0 / TA into the airstream.'), 'fill')

# ================================================================ 25 Midea DX AHU
S('''%s%s<div class="split" style="grid-template-columns:.9fr 1.1fr;gap:30px;align-items:start"><div>%s%s</div><div>%s%s</div></div>''' % (
    st('dx'), h2('DX-установки Midea: що є в каталозі', 'Midea DX AHUs: what the catalogue offers'),
    DOC('doc_dxprod', 'Каталог VRF + DX AHU: AHU Kit Midea і DX-установка Midea або іншого виробника', 'VRF + DX AHU catalogue: Midea AHU Kit and a Midea or third-party DX AHU', 230),
    card('Підбір у три кроки', 'Selection in three steps', [
        ('1. DX-установка: потужність, витрата, тиск, секції.', '1. DX AHU: capacity, airflow, pressure, sections.'),
        ('2. AHU Kit — за продуктивністю теплообмінника.', '2. AHU Kit by coil capacity.'),
        ('3. Зовнішній блок — за сумою потужностей, трасою і коефіцієнтом під’єднання.', '3. Outdoor unit by total capacity, piping and connection ratio.')], 'sm2'),
    table([('Тип установки Midea', 'Midea unit type'), ('м³/год', 'm³/h'), ('Холод, кВт', 'Cooling, kW')],
          [[('Постійна температура / чисті приміщення', 'Constant temperature / clean rooms'), '4 500–33 000', '25,2–202'],
           [('Свіже повітря', 'Fresh air'), '2 500–25 000', '25,2–303']], 'gl c nw'),
    card('Де застосовують', 'Where it is used', [
        ('Фармацевтика, медицина, операційні, біолабораторії, електроніка, точні прилади, харчові виробництва, готелі, кінотеатри.', 'Pharma, healthcare, operating rooms, bio labs, electronics, precision instruments, food plants, hotels, cinemas.'),
        ('Перевага проти чилера: без води, насосів і градирень, менше етапів монтажу, кожен модуль регулюється окремо.', 'Advantage over a chiller: no water, pumps or cooling towers, fewer installation steps, each module controlled separately.'),
        ('Установки свіжого повітря в обігріві нижче 0 °C — із секцією попереднього підігріву до понад 0 °C.', 'Fresh-air units heating below 0 °C need a pre-heat section to above 0 °C.')], 'sm2')), 'fill')

# ================================================================ 26 Checklist
chk = [('Витрата за нормами; до 2000 м³/год — HRV, більше — кілька HRV або DX-установка з AHU Kit', 'Airflow per standards; up to 2000 m³/h an HRV, above that several HRVs or a DX AHU with an AHU Kit'),
       ('HRV: робоча точка на кривій для вибраних фільтрів (G4 / F7+M5 / F8+F6)', 'HRV: duty point on the curve for the chosen filters (G4 / F7+M5 / F8+F6)'),
       ('Мороз нижче −8 °C: вентилятори HRV зупиняються — рішення щодо підігріву в проєкті', 'Frost below −8 °C stops the HRV fans: decide on pre-heating in the project'),
       ('HRV і ЗБ сумісні (V8, V6, VC Pro, Mini C — так; V4+, V5X — ні), зв’язок PQE або M1M2', 'HRV and ODU compatible (V8, V6, VC Pro, Mini C yes; V4+, V5X no), PQE or M1M2 link'),
       ('Люк 450×450 мм, ізоляція повітроводів свіжого і викидного повітря, рознесені решітки', '450×450 mm hatch, insulated fresh and exhaust ducts, separated louvres'),
       ('AHU Kit: DIP-індекс, витрата повітря і об’єм ТО — у межах табл. 11.4', 'AHU Kit: DIP index, airflow and coil volume within tab. 11.4'),
       ('Спосіб керування (TA / T1 / продуктивність) сумісний із серією ЗБ і складом системи', 'Control method (TA / T1 / capacity) compatible with the ODU series and the system mix'),
       ('Kit вертикально, ЕРВ ≤ 5 м, Kit — AHU ≤ 8 м, окреме живлення, адреса з заводського пульта', 'Kit vertical, EEV ≤ 5 m, Kit–AHU ≤ 8 m, separate power, address from a factory controller')]
S('%s%s<div class="tk a">%s</div>' % (st('fin', ('чек-лист', 'checklist')), h2('Чек-лист проєктувальника', 'Designer checklist'),
    ''.join('<div class="ti"><em>✓</em><p>%s</p></div>' % T(u, e) for u, e in chk)), 'fill')

# ================================================================ 27 Takeaways
take = [('HRV — внутрішній блок VRF без фреону: свіже повітря з поверненням 75–83 % тепла і частини вологи.', 'An HRV is a VRF indoor unit without refrigerant: fresh air with 75–83 % of the heat and part of the moisture returned.'),
        ('Байпас, Auto і Free cooling вмикають обхід теплообмінника, коли рекуперувати нема чого.', 'Bypass, Auto and free cooling route air around the core when there is nothing to recover.'),
        ('Швидкість — вручну, за CO₂ / PM2.5 / формальдегідом або за T4; підпір і розрідження — однією настройкою.', 'Speed is manual, by CO₂ / PM2.5 / formaldehyde or by T4; positive or negative pressure with one setting.'),
        ('Нижче −8 °C на вході HRV зупиняє вентилятори: в українському проєкті це треба врахувати.', 'Below −8 °C at the intake the HRV stops its fans: a Ukrainian project must account for this.'),
        ('AHU Kit підключає будь-яку DX-установку 1,8–168 кВт до V8 / V6; до 4 Kit паралельно.', 'The AHU Kit connects any 1.8–168 kW DX AHU to V8 / V6; up to 4 Kits in parallel.'),
        ('Kit підбирають за DIP-індексом, витратою повітря і об’ємом теплообмінника; керування — пульт Midea, 0–10 В або Modbus.', 'Size the Kit by DIP index, airflow and coil volume; control by a Midea controller, 0–10 V or Modbus.')]
S('%s%s<div class="tk a">%s</div>' % (tag('Висновки', 'Conclusions'), h2('Ключові висновки', 'Key takeaways'),
    ''.join('<div class="ti"><em>%d</em><p>%s</p></div>' % (i + 1, T(u, e)) for i, (u, e) in enumerate(take))))

# ================================================================ 28 Q&A
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('30 хвилин', '30 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім тест на 12 запитань.', 'First your questions, then a 12-question test.')), 'divider')

# ================================================================ 29 Thanks
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:60px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('Technical Manual HRV, технічні дані AHU Kit, BIM і CAD — у техвідділі і у вашого менеджера Ромстал.',
                                  'HRV Technical Manual, AHU Kit technical data, BIM and CAD files are available from the technical department and your Romstal manager.'), LOGO), 'divider')

CSS = ''.join(open(os.path.join(HERE, f)).read() for f in ('deck.css', 'lesson0.css', 'lesson3.css', 'lesson5.css', 'lesson6.css', 'lesson7.css', 'lesson9.css', 'lesson11.css'))
JS = open(os.path.join(HERE, 'deck.js')).read().replace(
    '<span class="l-uk">Урок 0 · Що таке VRF-система</span><span class="l-en">Lesson 0 · What is a VRF system</span>',
    '<span class="l-uk">Урок 11 · Вентиляція з Midea VRF</span><span class="l-en">Lesson 11 · Ventilation with Midea VRF</span>')
assert 'Урок 11' in JS
html = '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Урок 11. Вентиляція з Midea VRF: рекуператори HRV і AHU Kit</title>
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
print('slides', len(slides), 'bytes', len(html), 'Tsup', round(TSUP, 2), 'Texh', round(TEXH, 2), 'Qrec', round(QREC, 2), 'Qfull', round(QFULL, 2), 'COPr', round(COPR, 1), 'Qpre', round(QPRE, 2))
