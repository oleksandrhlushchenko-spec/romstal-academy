#!/usr/bin/env python3
"""Урок 10 · Romstal EcoHeat 500 Mars: комерційні теплові насоси R290 35–70 кВт. Запуск: python3 build.py [out.html]
Джерела (Alex: цифри з техданих на Google Drive; басейн не включаємо):
  • ТП Midea R290 Mars MHC-V26…40WD2RN7, Технічні дані (UA, Drive 1G0QPu9yi-WNpFW5vGtXmnGke9iQ4YWYM): Mars 35 кВт = Romstal RHC-V35WD2RN7 (81PC1037).
  • ТП Midea R290 Mars Large MHS-SVC50-70-RN7TL-C, Технічні дані (UA, Drive 1EbxtnnR0nm9XJEnNuu_zRgXVxEo0BXbW): 50 / 70 кВт = Romstal 81PC0141 / 81PC0142.
  • Брошури Mars Large UA (Drive 1qTuF3EcejIGAWxZ660B8GxSbjZY5CdR0) і двостінний ПТО (1OEQHxGv_CAJGe0VHjJiViZdPR0q3RpGT): безпека R290, каскад, опції.
  • Каталог Romstal EcoHeat 2026 (1V1zrFW9UAtG8ttLOBG50AeYJ6dI7AW7M): коди товарів, лінійка, буфери Vision.
  • EVI у Mars 35 підтвердив Alex (2026-12-14).
Графіки: таблиці теплопродуктивності EN 14511 з техданих (Mars 35: стовпець «Максимум»; Mars Large: «навантаження 100 %»), див. curves в коді.
Генератор і стиль з уроку 9 (deck.css + deck.js + lesson0.css + lesson3.css + lesson5.css), додатки в lesson6.css.
Анімації Romstal Clima (assets/anim-*.js): evihp, rp, wt85, hr43.
Фото: img/large.webp (Mars 50/70, з уроку 8) і img/m35.webp (Mars 35, якщо є; інакше SVG-ілюстрація)."""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, 'assets')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lesson6-ecoheat-mars.html')


def b64(path, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())


LOGO = b64('/mnt/project-files/brand/romstal-logo.png', 'image/png')
FONT = open(os.path.join(A, 'font.css')).read()
ANIM_UK = open(os.path.join(A, 'anim-uk.js')).read()
ANIM_EN = open(os.path.join(A, 'anim-en.js')).read()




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
    for a, b in ((' кВт', ' kW'), ('кВт', 'kW'), (' мм', ' mm'), (' м³/год', ' m³/h'), (' м²', ' m²'), (' м', ' m'), (' кг', ' kg'),
                 (' л', ' L'), (' бар', ' bar'), (' дБА', ' dBA'), (' В', ' V'), (' Гц', ' Hz'), ('до ', 'to '), (' ф', ' ph')):
        x = x.replace(a, b)
    return x


def U(x):
    return x if en(x) == x else T(x, en(x))


def cell(c):
    return T(*c) if isinstance(c, tuple) else U(c)


def card(h_uk, h_en, items, cls=''):
    li = ''.join('<li>%s</li>' % T(a, b) for a, b in items)
    return '<div class="card %s"><h3>%s</h3><ul>%s</ul></div>' % (cls, T(h_uk, h_en), li)


def table(head, rows, cls=''):
    h = ''.join('<th>%s</th>' % cell(c) for c in head)
    body = ''.join('<tr>' + ''.join('<td>%s</td>' % cell(c) for c in r) + '</tr>' for r in rows)
    return '<table class="a %s"><tr>%s</tr>%s</table>' % (cls, h, body)


def badge(num, uk, en_):
    return '<div class="bdg"><b>%s</b><small>%s</small></div>' % (U(num), T(uk, en_))


def kpi(val, uk, en_, cls=''):
    return '<div class="k %s"><b>%s</b><span>%s</span></div>' % (cls, U(val), T(uk, en_))



# ---------------------------------------------------------------- product pictures
def unit_svg(kind):
    """fallback illustration: Mars 35 (tall unit, two fans one above the other)"""
    fan = lambda cx, cy: ('<circle cx="%d" cy="%d" r="150" class="u-g"/>' % (cx, cy) +
                          ''.join('<path d="M%d %d L%d %d" class="u-bl"/>' % (cx, cy, cx + 138 * c, cy + 138 * s) for c, s in ((1, 0), (-.5, .87), (-.5, -.87))) +
                          '<circle cx="%d" cy="%d" r="24" class="u-h"/>' % (cx, cy))
    body = ('<rect x="20" y="10" width="480" height="620" rx="22" class="u-b"/><rect x="40" y="30" width="440" height="580" rx="14" class="u-f"/>' +
            fan(260, 175) + fan(260, 465))
    return '<svg class="unit" viewBox="0 0 520 640">%s</svg>' % body


def prod(kind, h, cu, ce):
    p = os.path.join(HERE, 'img', kind + '.webp')
    inner = '<img src="%s" alt="">' % b64(p, 'image/webp') if os.path.exists(p) else unit_svg(kind)
    return '<div class="pfig a" style="height:%dpx">%s<span class="fc">%s</span></div>' % (h, inner, T(cu, ce))


slides = []


def S(html, cls=''):
    slides.append('<section class="slide %s">%s</section>' % (cls, html))


SEC = {
    'in': ('Вступ', 'Introduction'),
    'line': ('Модельний ряд', 'Lineup'),
    'm35': ('Mars 35 кВт', 'Mars 35 kW'),
    'ml': ('Mars Large 50 / 70 кВт', 'Mars Large 50 / 70 kW'),
    'perf': ('Продуктивність', 'Performance'),
    'des': ('Підбір', 'Selection'),
    'hyd': ('Гідравліка і каскад', 'Hydronics and cascade'),
    'el': ('Електрика і керування', 'Wiring and controls'),
}


def st(k, extra=None):
    u, e = SEC[k]
    if extra:
        u, e = u + ' · ' + extra[0], e + ' · ' + extra[1]
    return tag(u, e)


def anim(sec, extra, k, u, e):
    S('%s%s<div class="ascheme a" data-anim-inline="%s"></div>' % (st(sec, extra), h2(u, e), k), 'tech')


def warn(uk, en_):
    return '<div class="warn a"><b>!</b><p>%s</p></div>' % T(uk, en_)


# ---------------------------------------------------------------- heating capacity from the tech data tables (EN 14511)
# Mars 35 (MHC-V35WD2RN7): column «Максимум»; Mars Large (MHS-SVC50/70-RN7TL-C): «навантаження 100 %». kW.
DB = [-25, -20, -15, -10, -7, -5, 0, 2, 5, 7, 10, 15]
CAP55 = {
    'M35': [22.75, 25.82, 27.02, 35.01, 30.90, 31.50, 31.90, 33.20, 34.90, 37.85, 38.25, 40.85],
    'L50': [38.43, 46.07, 53.51, 53.90, 50.00, 52.60, 53.31, 50.00, 52.76, 50.00, 52.05, 52.27],
    'L70': [40.43, 48.46, 56.29, 64.82, 60.00, 62.42, 63.25, 60.00, 65.42, 70.00, 72.13, 74.99],
}
COP55 = {
    'M35': [1.33, 1.58, 1.76, 1.95, 1.77, 2.05, 2.16, 2.29, 2.48, 2.85, 3.19, 3.54],
    'L50': [1.20, 1.37, 1.56, 1.99, 2.25, 1.99, 2.16, 2.50, 2.50, 3.30, 3.40, 3.76],
    'L70': [1.17, 1.34, 1.52, 1.86, 1.80, 1.84, 2.00, 2.30, 2.27, 2.95, 2.94, 3.21],
}


def fmt(v, d=1):
    return ('%.*f' % (d, v)).replace('.', ',')


# ================================================================ 1 Title
S('''
<div class="title-grid">
 <div>
  %s
  <h1 class="a" style="margin-top:50px;font-size:84px">Romstal EcoHeat 500 Mars<br><span class="c" style="font-size:.56em;line-height:1.15;display:inline-block;margin-top:14px">%s</span></h1>
  <p class="lead a" style="margin-top:30px">%s</p>
  <div class="bdgs a" style="margin-top:40px">%s%s%s%s</div>
 </div>
 <div class="hero a">%s</div>
</div>''' % (tag('Урок 10 · Теплові насоси', 'Lesson 10 · Heat pumps', 'grad'),
             T('комерційні теплові насоси R290 35–70 кВт', 'commercial R290 heat pumps 35–70 kW'),
             T('Mars 35 кВт і Mars Large 50 / 70 кВт: характеристики за техданими, безпека R290, підбір з точкою бівалентності, буфер, гідравліка і каскад до 560 кВт',
               'Mars 35 kW and Mars Large 50 / 70 kW: tech-data ratings, R290 safety, sizing with the bivalent point, buffer, hydronics and cascades up to 560 kW'),
             badge('35–70', 'кВт', 'kW'), badge('+85°C', 'вода', 'water'), badge('×8', 'каскад', 'cascade'), badge('R290', 'GWP 0,02', 'GWP 0.02'),
             prod('large', 560, 'EcoHeat 500 Mars Large 50 / 70 кВт', 'EcoHeat 500 Mars Large 50 / 70 kW')), 'title')

# ================================================================ 2 Agenda
agenda = [('4', 'Місце Mars у лінійці EcoHeat', 'Where Mars sits in the EcoHeat range'), ('7', 'Mars 35 кВт з EVI', 'Mars 35 kW with EVI'),
          ('9', 'Mars Large 50 / 70 кВт і безпека R290', 'Mars Large 50 / 70 kW and R290 safety'), ('7', 'Продуктивність у мороз за техданими', 'Frost performance per tech data'),
          ('9', 'Підбір: бівалентність і буфер', 'Sizing: bivalent point and buffer'), ('9', 'Гідравліка, каскад, електрика', 'Hydronics, cascade, wiring')]
ag = ''.join('<div class="ag"><em>%s\'</em>%s</div>' % (m, T(u, e)) for m, u, e in agenda)
S('%s%s<div class="agenda a">%s</div><div class="ag qa a" style="margin-top:26px;max-width:820px"><em>15\'</em>%s</div>' % (
    tag('План уроку · 1 год', 'Lesson plan · 1 h'), h2('Що розберемо сьогодні', 'What we will cover today'), ag,
    T('Запитання та тест', 'Q&A and test')))

# ================================================================ 3 Lineup ladder
lineup = [
    ('Arctic Split R32 / Arctic Mono R290', 'Arctic Split R32 / Arctic Mono R290', ('побутові, урок 9', 'residential, lesson 9'), '8–16', '65 / 75', ('приватні будинки', 'private houses')),
    ('Arctic Mono R32', 'Arctic Mono R32', ('комерційний моноблок', 'commercial monoblock'), '26', '65', ('81PC1060 · каскад до 8', '81PC1060 · cascade up to 8')),
    ('Mars R290', 'Mars R290', ('моноблок з EVI', 'monoblock with EVI'), '35', '85', ('81PC1037 · RHC-V35WD2RN7', '81PC1037 · RHC-V35WD2RN7')),
    ('Mars Large R290', 'Mars Large R290', ('два компресори, два контури', 'two compressors, two circuits'), '50 · 70', '85', ('81PC0141 / 0142 · каскад 8 × 70 = 560 кВт', '81PC0141 / 0142 · cascade 8 × 70 = 560 kW')),
]
cards = ''
for i, (u, e, (du, de), kw, t, (cu, ce)) in enumerate(lineup):
    cards += '<div class="ln%s" style="animation-delay:%.2fs"><h3>%s</h3><p>%s</p><div class="lnk"><div><b>%s</b><span>%s</span></div><div><b>+%s °C</b><span>%s</span></div></div><small>%s</small></div>' % (
        ' on' if i >= 2 else ' off', 0.3 + i * 0.15, T(u, e), T(du, de), U(kw), T('кВт', 'kW'), t, T('макс. вода', 'max water'), T(cu, ce))
S('''%s%s<div class="split" style="grid-template-columns:1.3fr .7fr;gap:40px;align-items:center">
<div class="lns a">%s</div>
<div class="grid a" style="gap:20px">%s%s</div></div>%s''' % (
    st('line'), h2('Mars у лінійці Romstal EcoHeat 500', 'Mars in the Romstal EcoHeat 500 range'), cards,
    prod('m35', 300, 'Mars 35 кВт', 'Mars 35 kW'), prod('large', 230, 'Mars Large 50 / 70 кВт', 'Mars Large 50 / 70 kW'),
    note('Сьогодні: Mars 35 і Mars Large 50 / 70 кВт. Усі — моноблоки «повітря–вода» на R290: опалення, охолодження і ГВП, вода до +85 °C, живлення 380–415 В.',
         'Today: Mars 35 and Mars Large 50 / 70 kW. All are R290 air-to-water monoblocks: heating, cooling and DHW, water up to +85 °C, 380–415 V supply.')))

# ================================================================ 4 Model codes
def code(parts):
    return '<div class="mcode a">%s</div>' % ''.join('<div class="mc"><b>%s</b><span>%s</span></div>' % (p, T(u, e)) for p, u, e in parts)


S('''%s%s%s%s%s%s''' % (
    st('line', ('маркування', 'model codes')), h2('Як читати код моделі', 'How to read the model code'),
    '<h3 class="mch a">Mars 35 · RHC-V35WD2RN7 <small>%s</small></h3>' % T('(у техданих Midea MHC-…)', '(MHC-… in the Midea tech data)'),
    code([('RH', 'бренд, тепловий насос', 'brand, heat pump'), ('C', 'моноблок', 'monoblock'), ('V', 'інвертор', 'inverter'), ('35', 'кВт', 'kW'),
          ('W', 'повітряне охолодження', 'air-cooled'), ('D2', 'DC компресор і вентилятор', 'DC compressor and fan'), ('R', '3 фази 380–415 В', '3 phase 380–415 V'), ('N7', 'R290', 'R290')]),
    '<h3 class="mch a">Mars Large · RHS-SVC70-RN7TL-B <small>%s</small></h3>' % T('(у техданих Midea MHS-…)', '(MHS-… in the Midea tech data)'),
    code([('RH', 'бренд, тепловий насос', 'brand, heat pump'), ('S', 'опалення / охолодження', 'heating / cooling'), ('VC', 'інверторні компресор і вентилятор', 'inverter compressor and fan'),
          ('70', 'кВт; немає (M) — без гідромодуля', 'kW; no (M) — without hydro module'), ('R', '380–415 В / 3N', '380–415 V / 3N'), ('N7', 'R290', 'R290'),
          ('T', 'виконання T3', 'T3 version'), ('L', 'низькотемп. охолодження', 'low-temp cooling'), ('B', 'серія розробки', 'design series')])), 'fill')

# ================================================================ 5 Mars 35 overview
S('''%s%s<div class="split" style="grid-template-columns:.8fr 1.2fr;gap:44px;align-items:center">
%s
<div><div class="kp a">%s%s%s%s</div></div></div>%s''' % (
    st('m35'), h2('Mars 35 кВт: моноблок R290 з EVI', 'Mars 35 kW: R290 monoblock with EVI'),
    prod('m35', 600, 'EcoHeat 500 Mars R290 35 кВт', 'EcoHeat 500 Mars R290 35 kW'),
    kpi('EVI', 'впорскування пари в компресор: більше тепла в мороз', 'vapour injection into the compressor: more heat in frost'),
    kpi('+85 °C', 'вода на опалення 25–85 °C, ГВП 20–75 °C, холод 5–25 °C', 'heating water 25–85 °C, DHW 20–75 °C, cooling 5–25 °C'),
    kpi('A+++ / A++', 'SCOP 4,48 при 35 °C і 3,63 при 55 °C (помірний клімат)', 'SCOP 4.48 at 35 °C and 3.63 at 55 °C (average climate)'),
    kpi('12 м', 'вбудований насос, розширювальний бак 5 л, реле протоку', 'built-in pump, 5 L expansion tank, flow switch'),
    note('Усе в одному блоці: спіральний компресор, два DC-вентилятори, пластинчастий теплообмінник, 2,9 кг R290. Блок 1384 × 1816 × 523 мм (Ш × В × Г), 260 кг.',
         'All in one unit: scroll compressor, two DC fans, plate heat exchanger, 2.9 kg of R290. Unit 1384 × 1816 × 523 mm (W × H × D), 260 kg.')))

# ================================================================ 6 Mars 35 specs
S('%s%s<div class="split" style="grid-template-columns:1.15fr .85fr;gap:36px;align-items:start">%s%s</div>%s' % (
    st('m35', ('техдані', 'tech data')), h2('Mars 35 кВт: технічні характеристики', 'Mars 35 kW: specifications'),
    table([('Точка', 'Rating point'), ('Потужність, кВт', 'Capacity, kW'), 'COP / EER'],
          [['A7W35', '35', '4,17'], ['A7W45', '35', '3,48'], ['A7W55', '35', '2,98'], ['A7W65', '35', '2,40'],
           ['A2W35', '30,4', '3,19'], ['A−7W35', '28,2', '2,54'], ['A−7W55', '24,8', '2,08'],
           [('Холод A35W18', 'Cooling A35W18'), '35', '4,12'], [('Холод A35W7', 'Cooling A35W7'), '32', '2,67']], 'gl sm c'),
    table([('Параметр', 'Parameter'), ('Значення', 'Value')],
          [[('Код Romstal', 'Romstal code'), '81PC1037'],
           [('Живлення', 'Power supply'), '380–415 В / 3N / 50 Гц'],
           [('MCA / MFA', 'MCA / MFA'), ('32 / 40 А', '32 / 40 A')],
           [('Витрата води', 'Water flow'), '1,2–7,2 м³/год'],
           [('Під’єднання', 'Connection'), ('DN32, різьба', 'DN32, threaded')],
           [('Діапазон повітря', 'Outdoor range'), ('тепло і ГВП −25…+43 °C, холод −15…+48 °C', 'heat & DHW −25…+43 °C, cool −15…+48 °C')],
           [('Шум (ErP / 1 м)', 'Noise (ErP / 1 m)'), ('75 / 61,7 дБА, тихий режим 48,1', '75 / 61.7 dBA, silent mode 48.1')],
           [('SEER W7 / W18', 'SEER W7 / W18'), '4,82 / 6,43']], 'gl sm lim'),
    note('Дані: техдані Midea R290 Mars MHC-V26…40WD2RN7 (UA), стандарт EN 14511. На A7W35…A7W65 блок тримає 35 кВт, змінюється лише COP.',
         'Source: Midea R290 Mars MHC-V26…40WD2RN7 tech data (UA), EN 14511. From A7W35 to A7W65 the unit holds 35 kW, only the COP changes.')), 'fill')

# ================================================================ 7 EVI animation
anim('m35', ('EVI', 'EVI'), 'evihp', 'Впорскування пари: потужність у мороз', 'Vapour injection: capacity in frost')

# ================================================================ 8 Mars Large overview
S('''%s%s<div class="split" style="grid-template-columns:.95fr 1.05fr;gap:44px;align-items:center">
%s
<div><div class="kp a">%s%s%s%s</div></div></div>%s''' % (
    st('ml'), h2('Mars Large 50 / 70 кВт: два контури в одному блоці', 'Mars Large 50 / 70 kW: two circuits in one unit'),
    prod('large', 560, 'Mars Large 50 / 70 кВт', 'Mars Large 50 / 70 kW'),
    kpi('2 × 2', 'два спіральні компресори і два контури R290 по 2,8 кг: резерв потужності', 'two scroll compressors and two R290 circuits of 2.8 kg: capacity backup'),
    kpi('14–130 об/с', 'інверторні компресори; два DC-вентилятори, 28 670 м³/год', 'inverter compressors; two DC fans, 28,670 m³/h'),
    kpi('+85 °C', 'опалення 25–85 °C, бак ГВП 20–80 °C, холод −5…+25 °C', 'heating 25–85 °C, DHW tank 20–80 °C, cooling −5…+25 °C'),
    kpi('A+++', 'SCOP 4,70 (50) і 4,50 (70) при 35 °C; 3,90 / 3,76 при 55 °C', 'SCOP 4.70 (50) and 4.50 (70) at 35 °C; 3.90 / 3.76 at 55 °C'),
    note('2000 × 960 × 1880 мм (Ш × Г × В), 560 кг, площа 1,92 м². Чотири бічні панелі знімаються для сервісу, ПЗ оновлюється через USB.',
         '2000 × 960 × 1880 mm (W × D × H), 560 kg, 1.92 m² footprint. All four side panels come off for service, firmware updates via USB.')))

# ================================================================ 9 Mars Large specs
S('%s%s%s%s' % (
    st('ml', ('техдані', 'tech data')), h2('Mars Large: технічні характеристики', 'Mars Large: specifications'), table(
        [('Параметр', 'Parameter'), '50 кВт', '70 кВт'],
        [[('Код Romstal', 'Romstal code'), '81PC0141 · RHS-SVC50-RN7TL-B', '81PC0142 · RHS-SVC70-RN7TL-B'],
         [('Тепло, кВт (COP) A7W35 / A7W55', 'Heating, kW (COP) A7W35 / A7W55'), '50 (4,70) / 50 (3,30)', '70 (4,00) / 70 (2,95)'],
         [('Тепло, кВт (COP) A2W35', 'Heating, kW (COP) A2W35'), '50 (3,50)', '60 (3,15)'],
         [('Тепло, кВт (COP) A−7W35 / A−7W55', 'Heating, kW (COP) A−7W35 / A−7W55'), '50 (2,65) / 50 (2,25)', '60 (2,30) / 60 (1,80)'],
         [('Холод, кВт (EER) A35W7 / A35W18', 'Cooling, kW (EER) A35W7 / A35W18'), '50 (3,30) / 50 (4,80)', '65 (2,80) / 70 (4,15)'],
         [('SCOP W35 / W55, клас', 'SCOP W35 / W55, class'), '4,70 / 3,90 · A+++ / A+++', '4,50 / 3,76 · A+++ / A++'],
         [('Витрата води, м³/год', 'Water flow, m³/h'), '1,8–10,3', '1,8–14,4'],
         [('MCA / MFA', 'MCA / MFA'), ('60 / 80 А', '60 / 80 A'), ('64 / 80 А', '64 / 80 A')],
         [('Звукова потужність / тиск 1 м, A7W35', 'Sound power / pressure 1 m, A7W35'), '79,4 / 62,4 дБА', '86,4 / 69,5 дБА']], 'gl sm c'),
    note('Дані: техдані Midea R290 Mars Large MHS-SVC50-70-RN7TL-C (UA), EN 14511. Під’єднання води 2″ хомутове, запобіжний клапан 0,6 МПа, реле протоку 1,2 м³/год.',
         'Source: Midea R290 Mars Large MHS-SVC50-70-RN7TL-C tech data (UA), EN 14511. 2″ grooved water connections, 0.6 MPa safety valve, 1.2 m³/h flow switch.')), 'fill')

# ================================================================ 10 R290 safety
S('''%s%s<div class="grid g2 a" style="gap:24px">%s%s%s%s</div>''' % (
    st('ml', ('безпека R290', 'R290 safety')), h2('Безпека R290: що вбудовано в Mars Large', 'R290 safety: what is built into Mars Large'),
    card('Мікробульбашковий клапан', 'Micro-bubble valve', [('Стоїть на вихідній трубі води і відокремлює R290, якщо холодоагент потрапив у воду через теплообмінник.', 'Sits on the water outlet and separates R290 if refrigerant gets into the water through the heat exchanger.'),
                                                           ('Пропан не дійде до будівлі по трубах опалення.', 'Propane cannot travel into the building through the heating pipes.')]),
    card('Датчик холодоагенту', 'Refrigerant sensor', [('Під електроблоком контролює концентрацію R290.', 'Under the electrical box, monitors R290 concentration.'),
                                                       ('При ризику займання зупиняє блок і вмикає примусову вентиляцію.', 'At ignition risk it stops the unit and runs forced ventilation.')]),
    card('Потрійний вибухозахист', 'Triple explosion protection', [('Герметичний електроблок, вибухозахищені корпус і проводка.', 'Sealed electrical box, explosion-proof housing and wiring.'),
                                                                   ('Ключові компоненти плати (варистори, реле) вибухозахищені, сертифікація CE.', 'Key board components (varistors, relays) are explosion-proof, CE certified.')], 'sm2'),
    card('Двостінний теплообмінник', 'Double-wall heat exchanger', [('Опція виробника (P2): холодоагент не контактує з водою напряму навіть при протіканні.', 'Manufacturer option (P2): refrigerant never touches the water directly, even with a leak.'),
                                                                    ('Заправка 3,2 × 2 кг, маса 630 кг. Наявність уточнюйте у менеджера Ромстал.', 'Charge 3.2 × 2 kg, weight 630 kg. Check availability with your Romstal manager.')], 'sm2')), 'fill')

# ================================================================ 11–13 animations
anim('ml', ('холодоагент', 'refrigerant'), 'rp', 'R290: природний холодоагент', 'R290: a natural refrigerant')
anim('ml', ('до +85 °C', 'up to +85 °C'), 'wt85', 'Вода до +85 °C: модернізація котелень', 'Water up to +85 °C: boiler-room retrofit')
anim('ml', ('робочий діапазон', 'operating range'), 'hr43', 'Робочий діапазон −25…+43 °C', 'Operating range −25…+43 °C')

# ================================================================ 14 Capacity in frost (chart, tech data)
X0, X1, Y0, Y1 = 90, 860, 470, 40


def xp(t):  # −25..+15
    return X0 + (t + 25) / 40 * (X1 - X0)


def yp(q):  # 0..80 kW
    return Y0 - q / 80 * (Y0 - Y1)


COL = {'M35': '#2fbf71', 'L50': '#31aee8', 'L70': '#ed1d24'}
grid = ''.join('<path d="M%.0f %d V%d" class="gx"/><text x="%.0f" y="%d" class="tx">%d</text>' % (xp(t), Y1, Y0, xp(t), Y0 + 34, t) for t in range(-25, 16, 5))
grid += ''.join('<path d="M%d %.0f H%d" class="gx"/><text x="%d" y="%.0f" class="ty">%d</text>' % (X0, yp(q), X1, X0 - 14, yp(q) + 8, q) for q in range(0, 81, 20))
lines = ''
for k in ('M35', 'L50', 'L70'):
    d = 'M' + ' L'.join('%.0f %.0f' % (xp(t), yp(q)) for t, q in zip(DB, CAP55[k]))
    lines += '<path d="%s" class="cv" style="stroke:%s"/>' % (d, COL[k])
    lines += ''.join('<circle cx="%.0f" cy="%.0f" r="5" style="fill:%s" class="cd"/>' % (xp(t), yp(q), COL[k]) for t, q in zip(DB, CAP55[k]))
lab = '<text x="%.0f" y="%.0f" class="lt" style="fill:%s">Mars Large 70</text><text x="%.0f" y="%.0f" class="lt" style="fill:%s">Mars Large 50</text><text x="%.0f" y="%.0f" class="lt" style="fill:%s">Mars 35</text>' % (
    xp(-14), yp(68), COL['L70'], xp(4), yp(44), COL['L50'], xp(4), yp(28), COL['M35'])
CAPSVG = '<svg class="biv capc" viewBox="0 0 900 540">%s%s%s<text x="%d" y="525" class="ax">%s</text><text x="30" y="30" class="ax">%s</text></svg>' % (
    grid, lines, lab, (X0 + X1) // 2 - 80, TS('температура надворі, °C', 'outdoor temperature, °C'), TS('кВт, вода 55 °C', 'kW, 55 °C water'))
pick = [(-7, 4), (-15, 2), (-20, 1), (-25, 0)]
rows = [[('%d °C' % t).replace('-', '−')] + ['%s (%s)' % (fmt(CAP55[k][i]), fmt(COP55[k][i], 2)) for k in ('M35', 'L50', 'L70')] for t, i in pick]
S('''%s%s<div class="split" style="grid-template-columns:1.15fr .85fr;gap:36px;align-items:start">
<div class="a card" style="padding:18px 22px">%s</div>
<div>%s%s</div></div>%s''' % (
    st('perf'), h2('Теплопродуктивність у мороз, вода 55 °C', 'Heating capacity in frost, 55 °C water'), CAPSVG,
    table([('Надворі', 'Outdoors'), 'Mars 35', 'Large 50', 'Large 70'], rows, 'gl c sm'),
    card('Як читати', 'How to read it', [('Значення — кВт (COP) з таблиць EN 14511 для води 55 °C.', 'Values are kW (COP) from the EN 14511 tables for 55 °C water.'),
                                          ('Зубці на −7 і +2 °C: це точки з відтайкою, у них потужність фіксована.', 'The dips at −7 and +2 °C are the defrost rating points where capacity is fixed.'),
                                          ('При −25 °C Large 70 дає 40 кВт: близько 58 % номіналу.', 'At −25 °C Large 70 delivers 40 kW: about 58 % of nominal.')], 'sm2'),
    note('Mars 35: стовпець «Максимум» техданих; Mars Large: «навантаження 100 %». Для інших температур води беріть свою таблицю техданих.',
         'Mars 35: the tech data “Maximum” column; Mars Large: “100 % load”. For other water temperatures use the matching tech data table.')), 'fill')

# ================================================================ 15 Efficiency at rating points
pts = [('A7W35', 4.17, 4.70, 4.00), ('A7W55', 2.98, 3.30, 2.95), ('A−7W35', 2.54, 2.65, 2.30), ('A−7W55', 2.08, 2.25, 1.80)]
bars = ''
for i, (p, a, b, c) in enumerate(pts):
    bars += '<div class="cb" style="animation-delay:%.2fs"><div class="cbs">%s</div><em>%s</em></div>' % (
        0.3 + i * 0.15, ''.join('<div class="c%d"><b>%s</b><i style="--h:%.1f%%"></i></div>' % (j, fmt(v, 2), v / 5 * 100) for j, v in enumerate((a, b, c))), p)
S('''%s%s<div class="split" style="grid-template-columns:1.2fr .8fr;gap:40px;align-items:start">
<div class="a card" style="padding:26px 30px"><div class="cbw">%s</div><p class="lvcap">%s</p></div>
<div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('perf', ('ефективність', 'efficiency')), h2('COP у точках паспорта і сезонна ефективність', 'COP at rating points and seasonal efficiency'), bars,
    T('COP за техданими: <b class="g">Mars 35</b>, <b class="c1">Mars Large 50</b>, <b class="c2">Mars Large 70</b>.', 'COP per tech data: <b class="g">Mars 35</b>, <b class="c1">Mars Large 50</b>, <b class="c2">Mars Large 70</b>.'),
    table([('SCOP, помірний клімат', 'SCOP, average climate'), '35', '50', '70'],
          [[('Вода 35 °C', 'Water 35 °C'), '4,48', '4,70', '4,50'], [('Вода 55 °C', 'Water 55 °C'), '3,63', '3,90', '3,76'],
           [('Клас 35 / 55 °C', 'Class 35 / 55 °C'), 'A+++ / A++', 'A+++ / A+++', 'A+++ / A++']], 'gl c sm'),
    card('Висновок для проєкту', 'Design takeaway', [('Кожні 20 °C води знімають близько третини COP: 4,17 → 2,98 у Mars 35.', 'Every 20 °C of water costs about a third of the COP: 4.17 → 2.98 for Mars 35.'),
                                                     ('Тому прилади підбирають на найнижчу можливу температуру, а +85 °C лишають для старих систем і ГВП.', 'So emitters are sized for the lowest possible temperature, and +85 °C is kept for old systems and DHW.')], 'sm2')), 'fill rd')

# ================================================================ 16 Selection workflow
steps = [('Навантаження', 'Load', 'Тепловтрати і холод будівлі, ГВП, технологічне тепло', 'Building heat loss and cooling, DHW, process heat'),
         ('Температура води', 'Water temperature', 'Mars Large: підлога 35–45 °C, фанкойли 40–45 °C, НТ-радіатори 40–50 °C', 'Mars Large: underfloor 35–45 °C, fan coils 40–45 °C, LT radiators 40–50 °C'),
         ('Конфігурація', 'Configuration', 'Тільки ТН, ТН + електронагрівач або ТН + котел (AHS)', 'HP only, HP + electric heater or HP + boiler (AHS)'),
         ('Попередній вибір', 'First pick', 'Модель і кількість блоків каскаду за номіналом', 'Model and number of cascade units by nominal capacity'),
         ('Поправки', 'Corrections', 'Мороз, вологість, температура води, висота, антифриз', 'Frost, humidity, water temperature, altitude, antifreeze'),
         ('Перевірка', 'Check', 'Скоригована потужність ≥ навантаження, і на тепло, і на холод', 'Corrected capacity ≥ load, for both heating and cooling'),
         ('Буфер', 'Buffer', 'Мінімальний об’єм води за відтайкою і за охолодженням', 'Minimum water volume for defrost and for cooling'),
         ('Гідравліка', 'Hydronics', 'Насос, захист від замерзання, байпас, дренаж', 'Pump, freeze protection, bypass, drainage')]
S('%s%s<div class="steps a">%s</div>%s' % (
    st('des'), h2('Порядок підбору за техданими Mars', 'Sizing workflow per the Mars tech data'),
    ''.join('<div class="stp" style="animation-delay:%.2fs"><em>%d</em><h3>%s</h3><p>%s</p></div>' % (0.3 + i * 0.1, i + 1, T(a, b), T(c, d)) for i, (a, b, c, d) in enumerate(steps)),
    note('Якщо прилади потребують різних температур, температуру на виході Mars задають за найвищою. Між рядками таблиць продуктивності — інтерполяція. Онлайн-підбір: midea-hpselection.com.',
         'If emitters need different temperatures, set the Mars leaving water to the highest one. Interpolate between performance table rows. Online selection: midea-hpselection.com.')), 'big')

# ================================================================ 17 Bivalent point: 1 vs 2 × Mars Large 70, Kyiv bins
# EN 14825 «холодніший» клімат (як в уроці 2: Київ, −22 °C, 6 446 год опалення), бін-години −22…+15 °C
BIN_T = list(range(-22, 16))
BIN_H = [1, 6, 13, 17, 19, 26, 39, 41, 35, 52, 37, 41, 43, 54, 90, 125, 169, 195, 278, 306, 454, 385, 490, 533, 380, 228, 261, 279, 229, 269, 233, 230, 243, 191, 146, 150, 97, 61]
assert sum(BIN_H) == 6446
DES_T, DES_Q, T0 = -22, 120.0, 16   # навантаження: 0 при +16 °C → 120 кВт при −22 °C


def ld(t):
    return DES_Q * (T0 - t) / (T0 - DES_T)


def cap1(t):
    for (t0, q0), (t1, q1) in zip(zip(DB, CAP55['L70']), list(zip(DB, CAP55['L70']))[1:]):
        if t0 <= t <= t1:
            return q0 + (q1 - q0) * (t - t0) / (t1 - t0)


def stats(n):
    b_ = next(t / 10 for t in range(-250, 160) if n * cap1(t / 10) >= ld(t / 10))
    hrs = sum(x for t, x in zip(BIN_T, BIN_H) if n * cap1(t) >= ld(t))
    e_all = sum(x * ld(t) for t, x in zip(BIN_T, BIN_H))
    e_hp = sum(x * min(ld(t), n * cap1(t)) for t, x in zip(BIN_T, BIN_H))
    return b_, hrs, e_hp / e_all * 100, ld(DES_T) - n * cap1(DES_T)


ST = {n: stats(n) for n in (1, 2)}
bt, b1 = ST[2][0], ST[1][0]


def yq(q):  # 0..160 kW
    return Y0 - q / 160 * (Y0 - Y1)


def neg(t):
    return '−%d' % round(-t)


g2 = ''.join('<path d="M%.0f %d V%d" class="gx"/><text x="%.0f" y="%d" class="tx">%d</text>' % (xp(t), Y1, Y0, xp(t), Y0 + 34, t) for t in range(-25, 16, 5))
g2 += ''.join('<path d="M%d %.0f H%d" class="gx"/><text x="%d" y="%.0f" class="ty">%d</text>' % (X0, yq(q), X1, X0 - 14, yq(q) + 8, q) for q in range(0, 161, 40))
cpath2 = 'M' + ' L'.join('%.0f %.0f' % (xp(t), yq(2 * q)) for t, q in zip(DB, CAP55['L70']))
cpath1 = 'M' + ' L'.join('%.0f %.0f' % (xp(t), yq(q)) for t, q in zip(DB, CAP55['L70']))
lpath = 'M%.0f %.0f L%.0f %.0f' % (xp(DES_T), yq(DES_Q), xp(15), yq(ld(15)))
BIV = '''<svg class="biv" viewBox="0 0 900 540">%s
<path d="%s" class="ld"/><path d="%s" class="cp"/><path d="%s" class="cp one"/>
<circle cx="%.0f" cy="%.0f" r="11" class="bp"/><circle cx="%.0f" cy="%.0f" r="11" class="bp one"/>
<text x="%.0f" y="%.0f" class="bl">%s</text><text x="%.0f" y="%.0f" class="bl">%s</text>
<text x="%.0f" y="%.0f" class="lt ld">%s</text><text x="%.0f" y="%.0f" class="lt cp">%s</text><text x="%.0f" y="%.0f" class="lt one">%s</text>
<text x="%d" y="525" class="ax">%s</text><text x="30" y="30" class="ax">%s</text>
</svg>''' % (g2, lpath, cpath2, cpath1,
             xp(bt), yq(ld(bt)), xp(b1), yq(ld(b1)),
             xp(bt) + 14, yq(ld(bt)) + 72, TS('≈ %s °C' % neg(bt), '≈ %s °C' % neg(bt)),
             xp(b1) + 22, yq(ld(b1)) - 22, TS('≈ %s °C' % neg(b1), '≈ %s °C' % neg(b1)),
             xp(6), yq(52), TS('тепловтрати', 'heat loss'),
             xp(-24), yq(152), TS('2 × Mars Large 70', '2 × Mars Large 70'),
             xp(-24), yq(22), TS('1 × Mars Large 70', '1 × Mars Large 70'),
             (X0 + X1) // 2 - 80, TS('температура надворі, °C', 'outdoor temperature, °C'), TS('кВт, вода 55 °C', 'kW, 55 °C water'))


def hrs(h):
    return '{:,}'.format(h).replace(',', ' ')


def row(n):
    b_, h_, e_, gap = ST[n]
    return ['%d × 70' % n, neg(b_) + ' °C', '%s (%d %%)' % (hrs(h_), round(h_ / 64.46)), '%s %%' % fmt(e_, 1 if e_ > 99 else 0), U('%d кВт' % round(gap))]


S('''%s%s<div class="split" style="grid-template-columns:1.05fr .95fr;gap:36px;align-items:start">
<div class="a card" style="padding:18px 22px">%s</div>
<div class="grid a" style="gap:20px">%s%s</div></div>%s''' % (
    st('des', ('приклад', 'example')), h2('Точка бівалентності: один чи два Mars Large 70', 'Bivalent point: one or two Mars Large 70'), BIV,
    table([('Каскад', 'Cascade'), ('Бівалентна', 'Bivalent'), ('Години без догріву', 'Hours without backup'), ('Тепла від ТН', 'Heat from HP'), ('Догрів при −22 °C', 'Backup at −22 °C')],
          [row(1), row(2)], 'gl c sm bvt'),
    card('Що це означає', 'What it means', [
        ('Будівля: 120 кВт тепловтрат при −22 °C, радіатори 55 °C, Київ: 6 446 годин опалення за сезон.',
         'Building: 120 kW heat loss at −22 °C, 55 °C radiators, Kyiv: 6,446 heating hours per season.'),
        ('Один блок сам гріє %d %% годин і дає %s %% тепла за сезон: морозних годин мало.' % (round(ST[1][1] / 64.46), fmt(ST[1][2], 0)),
         'One unit alone heats %d %% of the hours and gives %s %% of the season\'s heat: frosty hours are few.' % (round(ST[1][1] / 64.46), fmt(ST[1][2], 0))),
        ('Решту дає котел як AHS або електронагрівач. Другий блок ставлять, коли догрів небажаний або потрібен резерв.',
         'The rest comes from a boiler as AHS or an electric heater. A second unit is for when backup is unwanted or redundancy is needed.')], 'sm2'),
    note('Крива: Mars Large 70, вода 55 °C, навантаження 100 % (таблиці техданих). Години: бін-метод EN 14825, холодний клімат (як в уроці 8), навантаження від 0 при +16 °C. Тепловтрати умовні.',
         'Curve: Mars Large 70, 55 °C water, 100 % load (tech data tables). Hours: EN 14825 bin method, colder climate (as in lesson 8), load from 0 at +16 °C. Heat loss is illustrative.')), 'fill rd')

# ================================================================ 18 Buffer tank
MH = 70 * 0.5 * 240 / (4.18 * 3)
MC = 65 * 1.6 * 0.3 * 300 / (4.18 * 4)
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:40px;align-items:start">
<div class="grid a" style="gap:20px">%s%s</div>
<div class="grid a" style="gap:20px">%s%s</div></div>%s''' % (
    st('des', ('буфер', 'buffer')), h2('Буферний бак: розрахунок за техданими Mars Large', 'Buffer tank: sizing per the Mars Large tech data'),
    '<div class="fx"><h3>%s</h3><p class="fm">V<sub>H</sub> = Q<sub>h</sub> × H<sub>min</sub> × T<sub>H</sub> / (C × ΔT<sub>H</sub>)</p><p>%s</p><p class="res">70 × 0,5 × 240 / (4,18 × 3) = <b>%d %s</b></p></div>' % (
        T('Опалення: вистачити на відтайку', 'Heating: enough for defrost'),
        T('Відтайка до 4 хв (240 с), продуктивність під час неї 50 %, вода падає не більше ніж на 3 °C.', 'Defrost up to 4 min (240 s), 50 % capacity meanwhile, water drops by no more than 3 °C.'),
        round(MH), T('л', 'L')),
    '<div class="fx"><h3>%s</h3><p class="fm">V<sub>C</sub> = Q<sub>c</sub> × 1,6 × 0,3 × T<sub>C</sub> / (C × ΔT<sub>C</sub>)</p><p>%s</p><p class="res">65 × 1,6 × 0,3 × 300 / (4,18 × 4) = <b>%d %s</b></p></div>' % (
        T('Охолодження: не менше 5 хв роботи', 'Cooling: at least 5 min of run time'),
        T('Інвертор: мінімум 30 % потужності, коефіцієнт малого навантаження 1,6, диференціал 4 °C.', 'Inverter: 30 % minimum capacity, low-load factor 1.6, 4 °C differential.'),
        round(MC), T('л', 'L')),
    card('Результат для одного Mars Large 70', 'Result for one Mars Large 70', [('Береться більше: %d л мінус вода в трубах і постійно відкритих приладах.' % round(MH), 'Take the larger: %d L minus the water in pipes and always-open emitters.' % round(MH)),
                                                                               ('Емпірично для реконструкції: Q × 10 л/кВт = 700 л (комфорт), Q × 15 = 1050 л (технологія).', 'Rule of thumb for retrofits: Q × 10 L/kW = 700 L (comfort), Q × 15 = 1050 L (process).'),
                                                                               ('Для кількох блоків у каскаді рахують за сумарною потужністю.', 'For several cascade units, calculate with the total capacity.')], 'sm2'),
    table([('Буфер Vision (Італія)', 'Vision buffer (Italy)'), '500 л', '800 л', '1000 л'],
          [[('Код', 'Code'), '81BC0030', '81BC0031', '81BC0032'], [('Корисний об’єм, л', 'Useful volume, L'), '478', '718', '910'],
           [('Макс. температура / тиск', 'Max temperature / pressure'), ('99 °C / 3 бар', '99 °C / 3 bar'), ('99 °C / 3 бар', '99 °C / 3 bar'), ('99 °C / 3 бар', '99 °C / 3 bar')]], 'gl c sm'),
    note('Тепла підлога або велика водяна система можуть обійтися без буфера, але більший бак зменшує кількість пусків і робить відтайку непомітною для приміщень.',
         'Underfloor heating or a large water system may do without a buffer, but a bigger tank cuts the number of starts and makes defrost unnoticeable indoors.')), 'fill')

# ================================================================ 19 Hydronics
S('%s%s%s<div class="grid g2 a" style="gap:22px;margin-top:24px">%s%s</div>' % (
    st('hyd'), h2('Гідравліка: що в блоці, а що на об’єкті', 'Hydronics: what is in the unit and what is on site'),
    table([('Параметр', 'Parameter'), 'Mars 35', ('Mars Large 50 / 70 (без M)', 'Mars Large 50 / 70 (no M)')],
          [[('Циркуляційний насос', 'Circulation pump'), ('вбудований, напір 12 м', 'built-in, 12 m head'), ('на об’єкті, інверторний', 'on site, inverter')],
           [('Розширювальний бак', 'Expansion tank'), ('5 л, у блоці', '5 L, in the unit'), ('на об’єкті', 'on site')],
           [('Витрата води, м³/год', 'Water flow, m³/h'), '1,2–7,2', '1,8–10,3 / 1,8–14,4'],
           [('Реле протоку, м³/год', 'Flow switch, m³/h'), '0,87', '1,2'],
           [('Запобіжний клапан', 'Safety valve'), ('3 бар', '3 bar'), ('0,6 МПа', '0.6 MPa')],
           [('Під’єднання', 'Connection'), ('DN32, різьба', 'DN32, threaded'), ('2″, хомутове', '2″, grooved')]], 'gl c sm'),
    card('Захист від замерзання і антифриз', 'Freeze protection and antifreeze', [('Вода на холод нижче +5 °C або низькотемп. режим: антифриз ≥ 30 % об’єму, точка замерзання нижче мінімуму на об’єкті на 5,5 °C, DIP S1-2 у ON.', 'Cooling water below +5 °C or low-temp mode: antifreeze ≥ 30 % by volume, freezing point 5.5 °C below the site minimum, DIP S1-2 ON.'),
                                                                                  ('Нижче −15 °C надворі замовляйте модуль централізованого дренажу; піддон має електропідігрів.', 'Below −15 °C outdoors order the central drain module; the base pan is electrically heated.')], 'sm2'),
    card('Правила обв’язки', 'Piping rules', [('Байпасний клапан обов’язковий: циркуляція має бути, коли закриті всі прилади.', 'A bypass valve is mandatory: flow must continue when all emitters are closed.'),
                                              ('Двоходових клапанів на приладах не більше, ніж триходових, інакше спрацює захист за витратою.', 'No more 2-way valves on emitters than 3-way ones, or the flow protection trips.'),
                                              ('Фільтр на вході, зворотний клапан на вході води в бак ГВП.', 'A strainer on the inlet, a check valve on the DHW tank water inlet.')], 'sm2')), 'fill hy')

# ================================================================ 21 Cascade of Mars Large
units = ''.join('<div class="cu%s" style="animation-delay:%.2fs"><b>%s</b><span>%s</span></div>' % (' m' if i == 0 else '', 0.2 + i * 0.08, '%d#' % i, '70 ' + T('кВт', 'kW')) for i in range(8))
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:40px;align-items:start">
<div><div class="cas a">%s</div><div class="grid g3 a" style="gap:18px;margin-top:26px">%s%s%s</div></div>
<div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('hyd', ('каскад Mars Large', 'Mars Large cascade')), h2('Каскад Mars Large: до 8 блоків, до 560 кВт', 'Mars Large cascade: up to 8 units, up to 560 kW'), units,
    kpi('8', 'блоків паралельно', 'units in parallel', 'sm'), kpi('560', 'кВт: 8 × 70', 'kW: 8 × 70', 'sm'), kpi('16', 'незалежних систем', 'independent systems', 'sm'),
    card('Як підключається', 'How it connects', [('Блоки 50 і 70 кВт вільно комбінуються в одну систему.', '50 and 70 kW units can be freely combined in one system.'),
                                                 ('Датчик Tw блока 0# ставлять на загальну подавальну трубу.', 'The Tw sensor of unit 0# goes on the common supply pipe.'),
                                                 ('Бак і насос ГВП: порт CN125 (220 В) на платі блока 0#, продуктивність насоса — CN108 (0–10 В).', 'DHW tank and pump: port CN125 (220 V) on the unit 0# board, pump speed via CN108 (0–10 V).')], 'sm2'),
    card('Що це дає', 'What it gives', [('Резерв: два компресори в кожному блоці і кілька блоків у системі.', 'Redundancy: two compressors per unit and several units per system.'),
                                        ('У режимі кількох насосів підблоки можуть готувати ГВП незалежно.', 'In multi-pump mode sub-units can make DHW independently.'),
                                        ('Шлюз M1 і Modbus для диспетчеризації, оновлення OTA.', 'M1 gateway and Modbus for BMS, OTA updates.')], 'sm2')), 'fill')

# ================================================================ 22 Wiring and controls
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:40px;align-items:start">
<div>%s%s</div>
<div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('el'), h2('Живлення, кабелі і керування', 'Power supply, cables and controls'),
    table([('Модель', 'Model'), 'MCA, А', 'TOCA, А', 'MFA, А', ('Кабель, мм²', 'Cable, mm²')],
          [['Mars 35', '32', '35', '40', '—'], ['Mars Large 50', '60', '70', '80', '10–25'], ['Mars Large 70', '64', '70', '80', '25–35']], 'gl c'),
    note('Усі моделі 380–415 В / 3N / 50 Гц. MCA визначає переріз кабелю, MFA — автомат. Перекіс фаз не більше 2 %, лінія живлення Mars Large коротша за 20 м, захисний провідник не менше 10 мм².',
         'All models 380–415 V / 3N / 50 Hz. MCA sets the cable size, MFA the breaker. Phase imbalance under 2 %, Mars Large supply line under 20 m, protective conductor at least 10 mm².'),
    card('Дротовий пульт', 'Wired controller', [('Рівні доступу: користувач, сервіс, монтаж. Температура води з точністю 0,1 °C.', 'Access levels: user, service, installer. Water temperature to 0.1 °C.'),
                                                ('Таймери, тихий режим, режим «Відпустка», дезінфекція ГВП, обмеження потужності.', 'Timers, silent mode, holiday mode, DHW disinfection, power limit.')], 'sm2'),
    card('Інтеграція', 'Integration', [('Modbus для BMS, кімнатні термостати (низьковольтні) для 1 або 2 зон.', 'Modbus for BMS, low-voltage room thermostats for 1 or 2 zones.'),
                                       ('Керування котлом (AHS), ТЕНом бака (TBH) і сонячним контуром.', 'Control of a boiler (AHS), tank heater (TBH) and solar loop.')], 'sm2')), 'fill')

# ================================================================ 23 Applications
S('''%s%s<div class="grid g3 a" style="gap:24px">%s%s%s</div>%s''' % (
    st('des', ('застосування', 'applications')), h2('Де працює Mars', 'Where Mars fits'),
    card('Комерційні об’єкти', 'Commercial buildings', [('Офіси, магазини, готелі, школи: опалення і холод від фанкойлів, ГВП.', 'Offices, shops, hotels, schools: heating and fan-coil cooling, DHW.'),
                                                         ('Mars 35 — одиничний блок або невеликий каскад; Mars Large — від 50 до 560 кВт.', 'Mars 35 as a single unit or a small cascade; Mars Large from 50 to 560 kW.')]),
    card('Модернізація котелень', 'Boiler-room retrofit', [('Вода до +85 °C: старі радіатори лишаються.', 'Water up to +85 °C: the old radiators stay.'),
                                                           ('Котел лишається як AHS нижче точки бівалентності.', 'The boiler stays as AHS below the bivalent point.')]),
    card('Великі будинки і ГВП', 'Large houses and DHW', [('Mars 35 з вбудованим насосом — найпростіший монтаж.', 'Mars 35 with its built-in pump is the simplest installation.'),
                                                          ('Бак ГВП до 75 °C (Mars 35) і 80 °C (Mars Large); бойлер Vision D1 500 л має змійовик 65 кВт.', 'DHW tank up to 75 °C (Mars 35) and 80 °C (Mars Large); the Vision D1 500 L tank has a 65 kW coil.')]),
    note('Romstal EcoHeat: Mars з гідромодулем AquaLink не використовуються. Обв’язку підбирають за проєктом: буфер Vision, бойлер Vision D1 / D2, насоси, арматура.',
         'Romstal EcoHeat: Mars units are not used with the AquaLink hydro module. Hydronics are designed per project: Vision buffer, Vision D1 / D2 tank, pumps, fittings.')), 'fill')

# ================================================================ 24 Takeaways
take = [('Mars 35 кВт (EVI, вбудований насос) і Mars Large 50 / 70 кВт (два компресори і два контури) — моноблоки R290 з водою до +85 °C.', 'Mars 35 kW (EVI, built-in pump) and Mars Large 50 / 70 kW (two compressors, two circuits) are R290 monoblocks with water up to +85 °C.'),
        ('Працюють від −25 до +43 °C на тепло і ГВП, від −15 до +48 °C на холод.', 'They run from −25 to +43 °C for heating and DHW, from −15 to +48 °C for cooling.'),
        ('Потужність у мороз беріть з таблиць техданих: Large 70 при −25 °C і воді 55 °C дає 40 кВт.', 'Take frost capacity from the tech data tables: Large 70 at −25 °C and 55 °C water gives 40 kW.'),
        ('Точка бівалентності визначає догрів: котел як AHS або електронагрівач.', 'The bivalent point defines backup heat: a boiler as AHS or an electric heater.'),
        ('Буфер за відтайкою: для Large 70 близько 670 л, емпірично 10–15 л/кВт.', 'Buffer for defrost: about 670 L for Large 70, rule of thumb 10–15 L/kW.'),
        ('Каскад до 8 блоків: Mars Large до 560 кВт, ГВП у Mars 35 готує ведучий блок.', 'Cascade up to 8 units: Mars Large up to 560 kW, in Mars 35 the master makes the DHW.')]
S('%s%s<div class="tk a">%s</div>' % (tag('Висновки', 'Conclusions'), h2('Ключові висновки', 'Key takeaways'),
    ''.join('<div class="ti"><em>%d</em><p>%s</p></div>' % (i + 1, T(u, e)) for i, (u, e) in enumerate(take))))

# ================================================================ 25 Q&A
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('15 хвилин', '15 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім короткий тест на 10 запитань.', 'First your questions, then a short 10-question test.')), 'divider')

# ================================================================ 26 Thanks
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:60px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('Техдані Mars, таблиці продуктивності, типові схеми і підбір обладнання — у вашого менеджера Ромстал.',
                                  'Mars tech data, performance tables, typical layouts and equipment selection are available from your Romstal manager.'), LOGO), 'divider')

CSS = ''.join(open(os.path.join(HERE, f)).read() for f in ('deck.css', 'lesson0.css', 'lesson3.css', 'lesson5.css', 'lesson6.css'))
JS = open(os.path.join(HERE, 'deck.js')).read().replace(
    '<span class="l-uk">Урок 0 · Що таке VRF-система</span><span class="l-en">Lesson 0 · What is a VRF system</span>',
    '<span class="l-uk">Урок 10 · Romstal EcoHeat 500 Mars 35–70 кВт</span><span class="l-en">Lesson 10 · Romstal EcoHeat 500 Mars 35–70 kW</span>')
assert 'Урок 10' in JS and 'anim-' in JS
html = '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Урок 10. Romstal EcoHeat 500 Mars: комерційні теплові насоси R290 35–70 кВт</title>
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
print('slides', len(slides), 'bytes', len(html), 'bivalent', ST, 'MH', round(MH), 'MC', round(MC))
