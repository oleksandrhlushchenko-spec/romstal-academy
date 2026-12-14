#!/usr/bin/env python3
"""Урок 4 · Midea Quantum: великі приміщення і промислові об'єкти. Запуск: python3 build.py [out.html]
Джерела: pptx "UA Quantum" (Drive 17OeX46MhiyrNKIFj2x6yEk3vDuX5KqYg, картинки з нього в img/) і українські техдані
з Drive (Quantum/Інструкції/Переклад): брошура R32+R410A, ЗБ MOUG-68…120 і 140…192 (техдані + сервісні), MHG-28…192.
Стиль і навігація як в уроках 0–3 (deck.css + deck.js + lesson0.css + lesson3.css), додатки в lesson4.css.
Анімації технологій: Romstal Clima (assets/anim-uk.js / anim-en.js), ключі inv, evi, rng, vs, espef, qp, qf."""
import base64, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, 'assets')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lesson4-quantum.html')


def b64(path, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())


_IMG = {}


def img(n):
    if n not in _IMG:
        _IMG[n] = b64(os.path.join(HERE, 'img', n + '.webp'), 'image/webp')
    return _IMG[n]


PH = {k: b64(os.path.join(HERE, 'photos', k + '.jpg'), 'image/jpeg') for k in ('q1', 'q2', 'q3', 'q4')}
LOGO = b64('/mnt/project-files/brand/romstal-logo.png', 'image/png')
FONT = open(os.path.join(A, 'font.css')).read()
ANIM_UK = open(os.path.join(A, 'anim-uk.js')).read()
ANIM_EN = open(os.path.join(A, 'anim-en.js')).read()
# Romstal Clima animations are written for V8: relabel the ones used here for Quantum
for a, b in (("textContent='ЗБ V8'", "textContent='ЗБ Quantum'"), ("textContent='ЗБ EasyFit'", "textContent='ЗБ Quantum'"),
             ('Дані сервісної інструкції V8 PRO і каталогу 2026', 'Дані техданих Quantum 40–56 кВт'),
             ('Умовна ілюстрація, дані каталогу V8 EasyFit', 'Умовна ілюстрація, дані техданих Quantum'),
             ('До 19 датчиків у ЗБ і 4 у кожному ВБ', 'Датчики в ЗБ і по 4 в кожному ВБ'),
             ('>до 19 датчиків</span><span class=\\"cap\\">у кожному ЗБ<', '>усі датчики</span><span class=\\"cap\\">ЗБ і ВБ<')):
    assert a in ANIM_UK, a
    ANIM_UK = ANIM_UK.replace(a, b)
for a, b in (("textContent='V8 ODU'", "textContent='Quantum ODU'"), ("textContent='ODU EasyFit'", "textContent='ODU Quantum'"),
             ('Data from the V8 PRO service manual and the 2026 catalogue', 'Quantum 40–56 kW technical data'),
             ('Illustrative, V8 EasyFit catalogue data', 'Illustrative, Quantum technical data'),
             ('Up to 19 sensors in the ODU and 4 in each IDU', 'Sensors in the ODU and 4 in each IDU'),
             ('>up to 19 sensors</span><span class=\\"cap\\">in each ODU<', '>all sensors</span><span class=\\"cap\\">ODU and IDU<')):
    assert a in ANIM_EN, a
    ANIM_EN = ANIM_EN.replace(a, b)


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
    """auto EN for numbers with units: decimal comma, units"""
    x = re.sub(r'(\d),(\d)', r'\1.\2', x)
    for a, b in ((' кВт', ' kW'), ('кВт', 'kW'), (' мм', ' mm'), (' м³/год', ' m³/h'), (' м', ' m'), (' кг', ' kg'),
                 (' Па', ' Pa'), (' дБА', ' dBA'), (' В', ' V'), (' Гц', ' Hz'), (' год', ' h'), ('до ', 'to ')):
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


def fig(name, cu='', ce='', cls='', h=None):
    st = ' style="height:%dpx"' % h if h else ''
    cap = '<span class="fc">%s</span>' % T(cu, ce) if cu else ''
    return '<div class="fig %s"%s><img src="%s" alt="">%s</div>' % (cls, st, img(name), cap)


def badge(num, uk, en_):
    return '<div class="bdg"><b>%s</b><small>%s</small></div>' % (U(num), T(uk, en_))


def kpi(val, uk, en_, cls=''):
    return '<div class="k %s"><b>%s</b><span>%s</span></div>' % (cls, U(val), T(uk, en_))


slides = []


def S(html, cls=''):
    slides.append('<section class="slide %s">%s</section>' % (cls, html))


SEC = {
    'in': ('Вступ', 'Introduction'),
    'what': ('Що таке Quantum', 'What is Quantum'),
    'line': ('Модельний ряд', 'Lineup'),
    'tech': ('Технології', 'Technologies'),
    'mhg': ('Канальний блок MHG', 'MHG ducted unit'),
    'des': ('Проєктування', 'Design'),
    'app': ('Застосування', 'Applications'),
}


def st(k, extra=None):
    u, e = SEC[k]
    if extra:
        u, e = u + ' · ' + extra[0], e + ' · ' + extra[1]
    return tag(u, e)


# ================================================================ 1 Title
S('''
<div class="title-grid">
 <div>
  %s
  <h1 class="a" style="margin-top:50px">Midea Quantum<br><span class="c" style="font-size:.62em;line-height:1.15;display:inline-block;margin-top:14px">%s</span></h1>
  <p class="lead a" style="margin-top:30px">%s</p>
  <div class="bdgs a" style="margin-top:40px">%s%s%s%s</div>
 </div>
 <div class="hero a"><img src="%s" alt="Midea Quantum"></div>
</div>''' % (tag('Урок 4 · Навчання Midea', 'Lesson 4 · Midea training', 'grad'),
             T('великі приміщення і промислові об’єкти', 'large spaces and industrial sites'),
             T('Один зовнішній блок, до 4 внутрішніх і високонапірні канальні блоки до 400 Па: як підібрати й спроєктувати систему для цеху, складу чи торгового залу',
               'One outdoor unit, up to 4 indoor units and high static ducted units up to 400 Pa: how to select and design a system for a production hall, warehouse or sales floor'),
             badge('28–56', 'кВт', 'kW'), badge('до 4', 'вн. блоки', 'indoor units'), badge('400 Па', 'тиск каналу', 'duct ESP'),
             badge('−30°C', 'обігрів', 'heating'), img('odu_t')), 'title')

# ================================================================ 2 Agenda
agenda = [('3', 'Вступ', 'Introduction'), ('5', 'Що таке Quantum', 'What is Quantum'),
          ('7', 'Модельний ряд і комбінації', 'Lineup and combinations'), ('10', 'Технології зовнішнього блока', 'Outdoor unit technologies'),
          ('8', 'Канальний блок MHG', 'MHG ducted unit'), ('8', 'Проєктування і монтаж', 'Design and installation'),
          ('4', 'Застосування і підсумок', 'Applications and summary'), ('', '', '')]
ag = ''.join('<div class="ag"><em>%s\'</em>%s</div>' % (m, T(u, e)) if m else '<div></div>' for m, u, e in agenda)
S('%s%s<div class="agenda a">%s</div><div class="ag qa a" style="margin-top:26px;max-width:820px"><em>15\'</em>%s</div>' % (
    tag('План уроку · 1 год', 'Lesson plan · 1 h'), h2('Що розберемо сьогодні', 'What we will cover today'), ag,
    T('Запитання та тест', 'Q&A and test')))


# ================================================================ 3 Lineup map
def pos(kw):
    return 100 * math.log(kw / 5) / math.log(300 / 5)


bars = [('ATOM T', 7.2, 15.5, '7,2–15,5', '#0aa5c9', 'Mini VRF, 230 В, R32', 'Mini VRF, 230 V, R32', ''),
        ('EasyFit V8', 25.2, 61.5, '25,2–61,5', '#3d7fd8', 'VRF, до 36 внутрішніх блоків', 'VRF, up to 36 indoor units', ''),
        ('Quantum', 28, 56, '28–56', 'linear-gradient(90deg,#ed1d24,#8e4fb8)', 'До 4 внутрішніх блоків, R410A', 'Up to 4 indoor units, R410A', ' hl'),
        ('V8 PRO', 45, 270, '45–270', '#31aee8', 'VRF, каскад до 3 модулів', 'VRF, cascade of up to 3 modules', '')]
bh = ''
for i, (n, a, b, lab, col, u, e, hl) in enumerate(bars):
    bh += '<div class="row%s"><div class="rl"><b>%s</b><small>%s</small></div><div class="track"><div class="rng" style="left:%.1f%%;--w:%.1f%%;background:%s;animation-delay:%.1fs"><span>%s %s</span></div></div></div>' % (
        hl, n, T(u, e), pos(a), pos(b) - pos(a), col, 0.4 + i * 0.25, lab, T('кВт', 'kW'))
ticks = ''.join('<span style="left:%.1f%%">%s</span>' % (pos(k), k) for k in [5, 10, 20, 50, 100, 200, 300])
S('%s%s<div class="map a">%s<div class="row"><div class="rl"></div><div class="ticks">%s</div></div></div>%s' % (
    st('in'), h2('Місце Quantum у лінійці Ромстал', 'Where Quantum fits in the Romstal lineup'), bh, ticks,
    note('Логарифмічна шкала, холодопродуктивність зовнішнього блока. Quantum закриває той самий діапазон, що й EasyFit, але для іншої задачі: одне велике приміщення, кілька потужних канальних блоків, довгі повітропроводи.',
         'Logarithmic scale, outdoor unit cooling capacity. Quantum covers the same range as EasyFit but for a different task: one large space, a few powerful ducted units, long duct runs.')))

# ================================================================ 4 What is Quantum (concept scheme)
GR = [215, 290, 365, 645, 720, 795]
CONCEPT = '''<svg class="qsys" viewBox="0 0 900 600">
<rect x="20" y="40" width="860" height="250" rx="18" class="hall"/>
<text x="44" y="78" class="hl">%s</text>
<path d="M440 96 V280" class="zone"/>
<g class="duct"><rect x="160" y="120" width="250" height="34" rx="6"/><rect x="590" y="120" width="250" height="34" rx="6"/></g>
<g class="grills">%s</g>
<g class="flow">%s</g>
<g class="idu"><rect x="40" y="100" width="130" height="74" rx="10"/><rect x="470" y="100" width="130" height="74" rx="10"/>
<text x="105" y="145">MHG</text><text x="535" y="145">MHG</text></g>
<text x="190" y="265" class="lb sm">%s</text><text x="620" y="265" class="lb sm">%s</text>
<path class="pipe" d="M105 174 V420 H320 V470 M535 174 V420 H320"/>
<circle cx="320" cy="420" r="9" class="brn"/>
<g class="odu"><rect x="265" y="470" width="110" height="120" rx="10"/><circle cx="320" cy="505" r="24"/><circle cx="320" cy="560" r="24"/></g>
<text x="400" y="540" class="lb">%s</text><text x="400" y="572" class="lb sm">MOUG · 380 В</text>
<text x="335" y="410" class="lb sm">FQZHN</text>
</svg>''' % (TS('Цех · склад · торговий зал', 'Hall · warehouse · sales floor'),
             ''.join('<rect x="%d" y="154" width="44" height="14" rx="3"/>' % (x - 22) for x in GR),
             ''.join('<path d="M%d 172 v60" style="animation-delay:%.2fs"/>' % (x, i * 0.15) for i, x in enumerate(GR)),
             TS('зона 1: своя мережа', 'zone 1: own duct network'), TS('зона 2: своя мережа', 'zone 2: own duct network'),
             TS('Зовнішній блок', 'Outdoor unit'))
S('''%s%s<div class="split" style="grid-template-columns:1.05fr .95fr;gap:50px;align-items:center">
<div class="a card" style="padding:18px">%s</div>
<div class="kp a">%s%s%s%s</div></div>%s''' % (
    st('what'), h2('Quantum: один зовнішній блок на велике приміщення', 'Quantum: one outdoor unit for a large space'), CONCEPT,
    kpi('до 4', 'внутрішніх блоків на один зовнішній: 1–2 канальні MHG або до 4 касет', 'indoor units per outdoor unit: 1–2 MHG ducted or up to 4 cassettes'),
    kpi('400 Па', 'вільний тиск канального блока: повітря доходить до дальніх решіток', 'ducted unit external static pressure: air reaches the farthest grilles'),
    kpi('R410A', 'зовнішній блок на 380 В, 3 фази, Full DC Inverter', 'outdoor unit 380 V, 3 phase, Full DC Inverter'),
    kpi('1 ЗБ', 'зовнішні блоки Quantum між собою не комбінуються', 'Quantum outdoor units are not combined with each other'),
    note('Це не класичний спліт 1:1 і не повноцінний VRF на десятки блоків. Це компактна система для одного великого об’єму, де потрібні потужність, тиск і простий монтаж.',
         'It is neither a classic 1:1 split nor a full VRF for dozens of units. It is a compact system for one large volume that needs capacity, pressure and simple installation.')))

# ================================================================ 5 ODU lineup
S('''%s%s<div class="split" style="grid-template-columns:.55fr 1.45fr;gap:40px;align-items:start">
<div class="grid a" style="gap:18px;grid-template-columns:1fr 1fr">%s%s</div>
<div>%s%s</div></div>''' % (
    st('line'), h2('Зовнішні блоки MOUG: 28–56 кВт', 'MOUG outdoor units: 28–56 kW'),
    fig('odu_s', '28–33,5 кВт', '28–33.5 kW', h=440), fig('odu_b', '40–56 кВт', '40–56 kW', h=440),
    table([('Модель', 'Model'), 'MOUG-96', 'MOUG-120', 'MOUG-140', 'MOUG-192'],
          [[('Холод / тепло, кВт', 'Cooling / heating, kW'), '28 / 28', '33,5 / 33,5', '40 / 40', '56 / 56'],
           [('EER / COP', 'EER / COP'), '2,33 / 3,71', '2,19 / 3,30', '2,54 / 3,42', '2,45 / 3,62'],
           [('SEER / SCOP', 'SEER / SCOP'), '6,35 / 4,56', '6,42 / 3,96', '6,65 / 4,15', '6,30 / 4,07'],
           [('Охолодження, °C', 'Cooling, °C'), '−5…+55', '−5…+55', '−15…+55', '−15…+55'],
           [('Обігрів, °C', 'Heating, °C'), '−20…+27', '−20…+27', '<b>−30…+30</b>', '<b>−30…+30</b>'],
           [('Рідина / газ, мм', 'Liquid / gas, mm'), '12,7 / 22,2', '12,7 / 22,2', '12,7 / 25,4', '15,9 / 28,6'],
           [('Шум, дБА', 'Noise, dBA'), '60', '61', '59', '61'],
           [('Ш×В×Г, мм', 'W×H×D, mm'), '1120×1558×528', '1120×1558×528', '1130×1760×580', '1250×1760×580'],
           [('Маса, кг', 'Weight, kg'), '144', '157', '187', '234']], 'gl sm c'),
    note('Живлення 380–415 В, 3N, 50 Гц. Компресор DC-інверторний (28–33,5 кВт ротаційний), плавний пуск. Дані: техдані Quantum, номінальні умови, еквівалентна траса 7,5 м.',
         'Power supply 380–415 V, 3N, 50 Hz. DC inverter compressor (rotary on 28–33.5 kW), soft start. Data: Quantum technical data, nominal conditions, equivalent piping 7.5 m.')))

# ================================================================ 6 MHG lineup
S('''%s%s<div class="split" style="grid-template-columns:.5fr 1.5fr;gap:40px;align-items:start">
<div class="grid a" style="gap:18px">%s%s</div>
<div>%s%s</div></div>''' % (
    st('line'), h2('Високонапірні канальні блоки MHG', 'MHG high static ducted units'),
    fig('duct_s', 'MHG-96 / 120', 'MHG-96 / 120', h=250), fig('duct_b', 'MHG-140 / 192', 'MHG-140 / 192', h=250),
    table([('Модель', 'Model'), 'MHG-96', 'MHG-120', 'MHG-140', 'MHG-192'],
          [[('Холод / тепло, кВт', 'Cooling / heating, kW'), '28 / 31,5', '33,5 / 38', '40 / 45', '56 / 63'],
           [('Витрата повітря, м³/год', 'Airflow, m³/h'), '4700', '4700', '7500', '8400'],
           [('Тиск: номінал (діапазон), Па', 'ESP: nominal (range), Pa'), '200 (0–400)', '200 (0–400)', '300 (0–400)', '300 (0–400)'],
           [('Швидкості вентилятора', 'Fan speeds'), '7', '7', '7', '7'],
           [('Шум, дБА', 'Noise, dBA'), '42–51', '43–52', '48–58', '49–59'],
           [('Ш×В×Г, мм', 'W×H×D, mm'), '1300×580×900', '1300×580×900', '1850×580×900', '1850×580×900'],
           [('Маса, кг', 'Weight, kg'), '125', '128', '166', '170'],
           [('Рідина / газ / дренаж, мм', 'Liquid / gas / drain, mm'), '12,7 / 25,4 / 32', '12,7 / 25,4 / 32', '12,7 / 25,4 / 32', '15,9 / 28,6 / 32']], 'gl sm c'),
    note('Живлення внутрішнього блока окреме: 220–240 В, 1 фаза. DC-двигун вентилятора, ЕРВ у блоці, 4 датчики температури. Шум виміряно на 1,4 м під блоком.',
         'The indoor unit has its own power supply: 220–240 V, 1 phase. DC fan motor, EEV in the unit, 4 temperature sensors. Noise measured 1.4 m below the unit.')))

# ================================================================ 7 Combinations
S('''%s%s%s<div class="grid g3 a" style="gap:24px;margin-top:30px">%s%s%s</div>''' % (
    st('line'), h2('Таблиця комбінацій: що підключати до зовнішнього блока', 'Combination table: what to connect to the outdoor unit'),
    table([('Зовнішній блок', 'Outdoor unit'), ('1 канальний блок', '1 ducted unit'), ('2 канальні блоки', '2 ducted units'), ('4-поточні касети MQ4G', '4-way cassettes MQ4G')],
          [['MOUG-96 · 28 кВт', 'MHG-96', '—', ('2 × MQ4G-48 або 3 × MQ4G-36', '2 × MQ4G-48 or 3 × MQ4G-36')],
           ['MOUG-120 · 33,5 кВт', 'MHG-120', '—', '—'],
           ['MOUG-140 · 40 кВт', 'MHG-140', ('2 × MHG-68 (FQZHN-02D)', '2 × MHG-68 (FQZHN-02D)'), ('3 × MQ4G-48 або 4 × MQ4G-36', '3 × MQ4G-48 or 4 × MQ4G-36')],
           ['MOUG-192 · 56 кВт', 'MHG-192', ('2 × MHG-96 (FQZHN-03D)', '2 × MHG-96 (FQZHN-03D)'), '4 × MQ4G-48']], 'gl c'),
    card('Рекомендована пара', 'Recommended pair', [('Один канальний блок тієї ж потужності: найпростіша схема без розгалужувачів.', 'One ducted unit of the same capacity: the simplest layout, no branch joints.')]),
    card('Менший блок', 'Smaller unit', [('Таблиця дозволяє і менший канальний блок, наприклад MOUG-192 з MHG-140. Перевіряйте по таблиці комбінацій техданих.', 'The table also allows a smaller ducted unit, e.g. MOUG-192 with MHG-140. Check against the combination table in the technical data.')]),
    card('Касети', 'Cassettes', [('До 4 касет через розгалужувачі FQZHN. Труби до блоків розподіляйте рівномірно.', 'Up to 4 cassettes via FQZHN branch joints. Distribute the pipes to the units evenly.')])))

# ================================================================ 8–12 Tech animations
TECH = [
    ('inv', ('Quantum · Full DC Inverter', 'Quantum · Full DC Inverter'), 'DC Inverter: потужність під навантаження', 'DC Inverter: capacity follows the load'),
    ('evi', ('Quantum 40–56 кВт', 'Quantum 40–56 kW'), 'Впорскування пари (EVI): тепло в мороз', 'Vapour injection (EVI): heat in frost'),
    ('rng', ('Quantum 40–56 кВт · 28–33,5 кВт: обігрів до −20 °C', 'Quantum 40–56 kW · 28–33.5 kW: heating down to −20 °C'), 'Робочий діапазон: обігрів до −30 °C', 'Operating range: heating down to −30 °C'),
    ('vs', ('Quantum 40–56 кВт', 'Quantum 40–56 kW'), 'Резервна робота датчиків: без зупинки', 'Sensor backup operation: no shutdown'),
    ('espef', ('Quantum 40–56 кВт · на замовлення', 'Quantum 40–56 kW · to order'), 'До 80 Па: зовнішній блок за фасадом', 'Up to 80 Pa: outdoor unit behind the facade'),
]
for k, (tu, te), u, e in TECH:
    S('%s%s<div class="ascheme a" data-anim-inline="%s"></div>' % (st('tech', (tu, te)), h2(u, e), k), 'tech')

# ================================================================ 13 Compact / balcony / lift
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:40px">
<div class="grid a" style="gap:20px">%s%s</div>
<div><div class="kp a">%s%s%s%s</div></div></div>''' % (
    st('tech'), h2('Компактний зовнішній блок: балкон, ліфт, один поверх', 'Compact outdoor unit: balcony, lift, one floor'),
    fig('balc', 'Блок на балконі: менше місця на даху', 'Unit on a balcony: less roof space used', h=330),
    fig('lift', 'Блок 28–33,5 кВт заходить у ліфт', 'The 28–33.5 kW unit fits in a lift', h=330),
    kpi('528 мм', 'глибина блока 28–33,5 кВт (580 мм для 40–56 кВт)', 'depth of the 28–33.5 kW unit (580 mm for 40–56 kW)'),
    kpi('144–234 кг', 'маса нетто: без крана в багатьох випадках', 'net weight: often no crane needed'),
    kpi('4 сторони', 'вивід труб праворуч, вперед, назад або вниз', 'piping can exit to the right, front, back or bottom'),
    kpi('80 Па', 'повітровід на викиді, якщо блок стоїть у ніші чи за жалюзі (40–56 кВт)', 'discharge duct when the unit stands in a niche or behind louvres (40–56 kW)')))

# ================================================================ 14 qp animation
S('%s%s<div class="ascheme a" data-anim-inline="qp"></div>' % (st('mhg', ('до 400 Па', 'up to 400 Pa')), h2('До 400 Па: довгі повітропроводи', 'Up to 400 Pa: long duct runs')), 'tech')

# ================================================================ 15 ESP levels
lv = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 120, 140, 170, 200, 240, 280, 300, 360, 400]
bars_h = ''
for i, p in enumerate(lv):
    cls = ' d1' if i == 14 else (' d2' if i == 17 else '')
    bars_h += '<div class="lvb%s" style="--h:%.1f%%;animation-delay:%.2fs"><i></i><b>%d</b><span>%02d</span></div>' % (cls, max(p, 4) / 400 * 100, 0.2 + i * 0.05, p, i)
S('''%s%s<div class="split" style="grid-template-columns:1.35fr .65fr;gap:44px;align-items:start">
<div class="a card" style="padding:26px 30px"><div class="lvls">%s</div><p class="lvcap">%s</p></div>
<div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('mhg'), h2('Тиск налаштовується з пульта: 20 ступенів 0–400 Па', 'ESP is set from the controller: 20 levels 0–400 Pa'), bars_h,
    T('Ступінь (меню N00) і тиск, Па. <b class="c1">Ступінь 14 = 200 Па</b>: заводське для 20–33,5 кВт. <b class="c2">Ступінь 17 = 300 Па</b>: заводське для 40–56 кВт.',
      'Level (menu N00) and pressure, Pa. <b class="c1">Level 14 = 200 Pa</b>: factory setting for 20–33.5 kW. <b class="c2">Level 17 = 300 Pa</b>: factory setting for 40–56 kW.'),
    card('Як підібрати', 'How to select', [('Порахуйте опір мережі: повітропроводи, решітки, фільтр, клапани.', 'Calculate the network resistance: ducts, grilles, filter, dampers.'),
                                            ('Виставте найближчий більший ступінь тиску під час пусконалагодження.', 'Set the nearest higher pressure level during commissioning.'),
                                            ('Тиск поза оптимальним діапазоном: більше шуму і менше повітря.', 'Pressure outside the optimum range: more noise, less air.')]),
    card('Два режими вентилятора', 'Two fan modes', [('Постійна швидкість: тиск задаєте вручну (N00).', 'Constant speed: ESP is set manually (N00).'),
                                                     ('Постійна витрата: блок сам тримає витрату повітря (N30).', 'Constant airflow: the unit keeps the airflow itself (N30).')], 'sm2')))

# ================================================================ 16 qf animation
S('%s%s<div class="ascheme a" data-anim-inline="qf"></div>' % (st('mhg', ('постійна витрата', 'constant airflow')), h2('Постійна витрата повітря', 'Constant airflow')), 'tech')

# ================================================================ 17 Drain / pump
S('''%s%s<div class="split" style="grid-template-columns:.7fr 1.3fr;gap:44px;align-items:start">
%s
<div class="grid a" style="gap:22px">%s%s%s</div></div>''' % (
    st('mhg'), h2('Дренаж: DC-помпа з контролем протікання', 'Drainage: DC pump with leak monitoring'),
    fig('pump', 'DC-дренажна помпа з цифровим зворотним зв’язком', 'DC drain pump with digital feedback', h=560),
    card('Помпа сама себе контролює', 'The pump monitors itself', [
        ('Відстежує оберти і потік води.', 'Tracks its speed and water flow.'),
        ('Виявляє засмічення, падіння продуктивності чи поломку і заздалегідь подає сигнал, ще до протікання.', 'Detects clogging, loss of performance or failure and warns in advance, before a leak.')]),
    card('Менше стиків', 'Fewer joints', [
        ('Інтегрований дренажний вузол: 2 точки ущільнення замість 6 у традиційному рішенні.', 'Integrated drain assembly: 2 sealing points instead of 6 in a traditional design.'),
        ('Дренажний патрубок OD 32 мм (OD 25 мм для малих моделей).', 'Drain connection OD 32 mm (OD 25 mm on small models).')]),
    card('Для проєктувальника', 'For the designer', [
        ('Ухил дренажу і ізоляція не менше 10 мм, клас горючості B1.', 'Drain slope and insulation of at least 10 mm, fire class B1.'),
        ('Вихід аварійного сигналу ALARM можна вивести в диспетчеризацію.', 'The ALARM output can be wired to the BMS.')])), 'fill')

# ================================================================ 18 Expansion boards
ext = [('Зволожувач і осушувач стороннього виробника', 'Third-party humidifier and dehumidifier'),
       ('Електричний нагрівач', 'Electric heater'),
       ('Датчик витоку холодоагенту', 'Refrigerant leak sensor'),
       ('Контролер стороннього виробника', 'Third-party controller'),
       ('Дистанційне ввімкнення / вимкнення', 'Remote on / off'),
       ('Дистанційна аварійна сигналізація', 'Remote alarm signal')]
S('''%s%s<div class="split" style="grid-template-columns:.85fr 1.15fr;gap:44px;align-items:start">
<div class="grid a" style="gap:18px">%s%s</div>
<div><div class="avd one a">%s</div>%s</div></div>''' % (
    st('mhg'), h2('Плата розширення: інтеграція з інженерією будівлі', 'Expansion board: integration with building services'),
    fig('pcb', 'Плата розширення №1 або №2 (опція)', 'Expansion board No. 1 or No. 2 (option)', h=270),
    fig('board', 'Модуль комутатора (опція)', 'Switch module (option)', h=270),
    ''.join('<div class="av ok" style="animation-delay:%.2fs"><i>+</i>%s</div>' % (0.25 + i * 0.08, T(u, e)) for i, (u, e) in enumerate(ext)),
    note('Для промислових об’єктів це важливо: блок вбудовується в автоматику цеху, а аварія чи витік одразу видно на диспетчерському пульті.',
         'This matters on industrial sites: the unit becomes part of the plant automation, and a fault or leak is visible on the control room panel right away.')))

# ================================================================ 19 Clean air
S('''%s%s<div class="grid g2 a" style="gap:40px">
<div>%s%s</div><div>%s%s</div></div>''' % (
    st('mhg'), h2('Чисте повітря: УФ-лампа і фільтри F7 / H13', 'Clean air: UV lamp and F7 / H13 filters'),
    fig('uv', 'Набір Puro-air: УФ-джерело OSRAM', 'Puro-air kit: OSRAM UV source', h=400),
    card('УФ-знезараження (опція)', 'UV disinfection (option)', [('Джерело ультрафіолету OSRAM, Німеччина.', 'OSRAM ultraviolet source, Germany.'),
                                                                  ('Без озону і без витоку УФ назовні.', 'Ozone-free, no UV leakage.')], 'sm2'),
    fig('filtfx', 'Фільтр затримує дрібні частинки', 'The filter traps fine particles', h=400),
    card('Ефективний фільтр (опція)', 'High-efficiency filter (option)', [('Класи F7 або H13 (HEPA).', 'Classes F7 or H13 (HEPA).'),
                                                                          ('H13: частинки від 0,5 мкм, ефективність понад 99,95 %.', 'H13: particles from 0.5 µm, efficiency above 99.95 %.'),
                                                                          ('Фільтр додає опір: закладайте його в розрахунок тиску.', 'The filter adds resistance: include it in the ESP calculation.')], 'sm2')), 'fill')

# ================================================================ 20 Piping limits
PIPE = '''<svg class="pbld" viewBox="0 0 520 560">
<rect x="70" y="40" width="250" height="480" class="bl"/>
%s
<g class="odu"><rect x="350" y="20" width="70" height="80" rx="8"/><circle cx="385" cy="45" r="14"/><circle cx="385" cy="78" r="14"/></g>
<rect x="110" y="440" width="120" height="34" rx="6" class="iu"/>
<path class="pipe" d="M385 100 V120 H460 V500 H170 V474"/>
<g class="dim"><path d="M40 60 V460"/><path d="M30 60 h20 M30 460 h20"/><text x="24" y="270" transform="rotate(-90 24 270)">%s</text></g>
<g class="dim l"><text x="470" y="320" transform="rotate(90 470 320)">%s</text></g>
</svg>''' % (''.join('<path d="M70 %d H320" class="fl"/>' % y for y in range(120, 520, 80)),
             TS('перепад ≤ 30 м', 'height ≤ 30 m'), TS('траса ≤ 60 м', 'piping ≤ 60 m'))
S('''%s%s<div class="split" style="grid-template-columns:.75fr 1.25fr;gap:44px;align-items:start">
<div class="a card" style="padding:16px">%s</div>
<div>%s<div class="grid g2 a" style="gap:22px;margin-top:26px">%s%s</div></div></div>''' % (
    st('des'), h2('Довжини трас і перепади висот', 'Piping lengths and height differences'), PIPE,
    table([('Допустимо, м', 'Allowed, m'), '28–33,5 кВт', '40–56 кВт'],
          [[('Загальна довжина траси (фактична)', 'Total piping length (actual)'), '50', '60'],
           [('Перепад ВБ–ЗБ, зовнішній блок вище', 'IDU–ODU height, outdoor unit above'), '25', '30'],
           [('Перепад ВБ–ЗБ, зовнішній блок нижче', 'IDU–ODU height, outdoor unit below'), '20', '20']], 'gl lim'),
    card('Поправка на трасу', 'Piping correction', [('Номінал дано для еквівалентної траси 7,5 м. На довгій трасі і з перепадом продуктивність падає: беріть коефіцієнти з техданих.', 'Ratings are for 7.5 m equivalent piping. A long run and height difference reduce capacity: use the correction factors from the technical data.')], 'sm2'),
    card('Діаметри', 'Diameters', [('Магістраль за діаметрами запірних вентилів зовнішнього блока, до внутрішніх блоків за їхніми патрубками. Розгалужувач приймається як 0,5 м.', 'Main line per the outdoor unit service valves, branches per the indoor unit connections. Each branch joint counts as 0.5 m.')], 'sm2')), 'fill')

# ================================================================ 21 Refrigerant charge
dz = [('6,35', '0,022'), ('9,52', '0,057'), ('12,7', '0,110'), ('15,9', '0,170'), ('19,1', '0,260'), ('22,2', '0,360'), ('25,4', '0,520'), ('28,6', '0,680')]
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:44px;align-items:start">
<div><div class="formula a">%s</div>%s</div>
<div class="grid a" style="gap:20px">%s%s%s</div></div>''' % (
    st('des'), h2('Дозаправка холодоагенту R410A', 'Additional R410A charge'),
    T('R (кг) = Σ L<sub>i</sub> × k<sub>i</sub> &nbsp;·&nbsp; L — еквівалентна довжина рідинної труби кожного діаметра',
      'R (kg) = Σ L<sub>i</sub> × k<sub>i</sub> &nbsp;·&nbsp; L is the equivalent length of the liquid pipe of each diameter'),
    table([('Рідинна труба, мм', 'Liquid pipe, mm')] + [d for d, _ in dz], [[('k, кг/м', 'k, kg/m')] + [k for _, k in dz]], 'gl c sm'),
    kpi('6,5–8,5 кг', 'заводська заправка зовнішнього блока', 'factory charge of the outdoor unit', 'sm'),
    card('Приклад', 'Example', [('MOUG-192 + MHG-192, рідина Ø15,9 мм, 40 м: 40 × 0,170 = <b>6,8 кг</b>.', 'MOUG-192 + MHG-192, liquid Ø15.9 mm, 40 m: 40 × 0.170 = <b>6.8 kg</b>.')], 'sm2'),
    card('Обмеження', 'Limits', [('Максимальна дозаправка для 40 / 45 / 56 кВт: 23 / 29 / 30 кг. Якщо більше, скорочуйте трасу.', 'Maximum additional charge for 40 / 45 / 56 kW: 23 / 29 / 30 kg. If it is more, shorten the piping.'),
                                 ('Заправка тільки після опресування і вакуумування, рідиною.', 'Charge only after pressure test and evacuation, as liquid.')], 'sm2')), 'fill')

# ================================================================ 22 ODU placement
S('''%s%s<div class="grid g3 a" style="gap:24px">%s%s%s</div>%s''' % (
    st('des'), h2('Зовнішній блок: місце, основа, повітровід', 'Outdoor unit: location, base, discharge duct'),
    card('Місце і відстані', 'Location and clearances', [
        ('Не менше 200–300 мм до стін з боку входу повітря, без перешкод над блоком.', 'At least 200–300 mm to walls on the air inlet side, no obstacles above the unit.'),
        ('Якщо труби ззаду: праворуч не менше 250 мм.', 'With rear piping: at least 250 mm on the right.'),
        ('Без джерел тепла, пилу, масла, агресивних газів. Біля моря: антикорозійне виконання.', 'No heat sources, dust, oil or aggressive gases. Near the sea: anti-corrosion version.')]),
    card('Основа', 'Base', [
        ('Бетонна основа або сталева рама, строго горизонтально.', 'Concrete base or steel frame, strictly level.'),
        ('6 анкерних болтів M8, дренажна канавка навколо.', '6 M8 anchor bolts, drainage channel around.'),
        ('Вивід труб знизу: висота основи понад 200 мм. Сніг: h₀ + 200 мм і снігозахисні козирки.', 'Bottom piping exit: base higher than 200 mm. Snow: h₀ + 200 mm and snow hoods.')]),
    card('Повітровід на викиді', 'Discharge duct', [
        ('Окремий повітровід на кожен вентилятор, гнучка вставка.', 'A separate duct for each fan, flexible connector.'),
        ('Круглий гнучкий повітровід: від Ø700 мм (40 кВт) і від Ø820 мм (45–56 кВт).', 'Round flexible duct: from Ø700 mm (40 kW) and from Ø820 mm (45–56 kW).'),
        ('Жалюзі краще не ставити. Якщо треба: кут ламелей менше 15°, живий переріз понад 90 %.', 'Avoid louvres. If needed: blade angle below 15°, free area above 90 %.')]),
    note('Стандартний вентилятор зовнішнього блока дає 0–35 Па. Якщо опір повітроводу і жалюзі більший, замовляйте виконання на 80 Па (40–56 кВт).',
         'The standard outdoor fan gives 0–35 Pa. If the duct and louvres have more resistance, order the 80 Pa version (40–56 kW).')), 'fill')

# ================================================================ 23 IDU placement
S('''%s%s<div class="split" style="grid-template-columns:.65fr 1.35fr;gap:44px;align-items:start">
%s
<div class="grid g2 a" style="gap:22px">%s%s%s%s</div></div>''' % (
    st('des'), h2('Канальний блок: монтаж і доступ для сервісу', 'Ducted unit: installation and service access'),
    fig('duct_bk', 'MHG: вхід повітря і вентилятори', 'MHG: air inlet and fans', h=600),
    card('Підвіс', 'Suspension', [('Шпильки і кріплення розраховані на подвійну масу блока (125–170 кг).', 'Rods and fixings rated for twice the unit weight (125–170 kg).'),
                                  ('Відхилення від горизонталі не більше 1°.', 'No more than 1° out of level.')], 'sm2'),
    card('Сервісний доступ', 'Service access', [('Люк з боку електрокоробки, зона обслуговування від 600 мм.', 'Access hatch on the control box side, service area from 600 mm.'),
                                                ('До перекриття від 50 мм, для сервісу вентилятора зверху від 600 мм.', 'At least 50 mm to the slab, 600 mm for fan service from above.')], 'sm2'),
    card('Повітря', 'Air', [('Уникайте короткого замикання потоку між решітками.', 'Avoid air short-circuit between grilles.'),
                            ('Повітропроводи ізолюються за нормами, гнучкі вставки на вході й виході.', 'Ducts are insulated per codes, flexible connectors at inlet and outlet.')], 'sm2'),
    card('Де не ставити', 'Where not to install', [('Кухні з масляним повітрям, пральні з високою вологістю.', 'Kitchens with oily air, laundries with high humidity.'),
                                                   ('Поряд з горючими матеріалами і джерелами електромагнітних завад.', 'Near flammable materials or electromagnetic interference.')], 'sm2')), 'fill')

# ================================================================ 24 Wiring
S('''%s%s<div class="grid g3 a" style="gap:24px">%s%s%s</div>%s''' % (
    st('des'), h2('Живлення і зв’язок', 'Power supply and communication'),
    card('Живлення', 'Power supply', [('Зовнішній блок: 380–415 В, 3N, 50 Гц.', 'Outdoor unit: 380–415 V, 3N, 50 Hz.'),
                                      ('Канальний блок: окремо 220–240 В, 1 фаза.', 'Ducted unit: separate 220–240 V, 1 phase.'),
                                      ('Кабель і автомат за MCA / MFA з техданих, обов’язкове заземлення.', 'Cable and breaker per MCA / MFA from the technical data, earthing required.')]),
    card('Зв’язок ВБ–ЗБ', 'IDU–ODU communication', [('Порти PQ або M1M2: використовується один із них.', 'Ports PQ or M1M2: only one of them is used.'),
                                                   ('З’єднуйте однакові порти: PQ з PQ, M1M2 з M1M2, інакше можна пошкодити плату.', 'Connect matching ports only: PQ to PQ, M1M2 to M1M2, otherwise the board may be damaged.')]),
    card('Керування', 'Control', [('Дротовий пульт: порти X1X2.', 'Wired controller: ports X1X2.'),
                                  ('Групове керування і центральний контролер: порти D1D2.', 'Group control and central controller: ports D1D2.'),
                                  ('Вхід дистанційного вкл/викл і вихід ALARM на платі блока.', 'Remote on/off input and ALARM output on the unit board.')]),
    note('Під час пробного пуску система сама перевіряє зв’язок з усіма внутрішніми блоками, відкриття вентилів, довжину траси і кількість холодоагенту.',
         'During the test run the system itself checks communication with all indoor units, open valves, piping length and refrigerant amount.')), 'fill')

# ================================================================ 25 Service functions
srv = [('Автоматичний пробний пуск', 'Automatic test run', '8 кроків: вентилі, зв’язок, траса, кількість холодоагенту. Помилки U3x вказують, що не так.', '8 steps: valves, wiring, piping, refrigerant amount. U3x codes show what is wrong.'),
       ('14 тихих режимів', '14 silent modes', 'Обмежують оберти вентилятора і частоту компресора: для нічної роботи біля житла.', 'Limit fan speed and compressor frequency: for night operation near housing.'),
       ('Здування снігу', 'Snow blowing', 'Коли блок стоїть при T ≤ 3 °C, вентилятор періодично прокручується і не дає снігу пошкодити його.', 'When the unit is idle at T ≤ 3 °C, the fan runs periodically so snow cannot damage it.'),
       ('Резерв датчиків 1–7 діб', 'Sensor backup 1–7 days', 'При відмові датчика система працює далі, поки приїде сервіс.', 'If a sensor fails, the system keeps running until service arrives.'),
       ('Збір холодоагенту', 'Refrigerant recovery', 'Сервісний режим збору в зовнішній або внутрішній блок, вакуумування з меню.', 'Service mode to pump down into the outdoor or indoor unit, evacuation from the menu.'),
       ('Обмеження потужності', 'Capacity limit', 'Обмеження споживання, коли електрична потужність об’єкта обмежена.', 'Limits consumption when the site electrical capacity is limited.')]
S('%s%s<div class="tys a">%s</div>' % (
    st('des', ('сервіс', 'service')), h2('Налаштування і сервісні функції зовнішнього блока', 'Outdoor unit settings and service functions'),
    ''.join('<div class="ty sv" style="animation-delay:%.2fs"><h3>%s</h3><p>%s</p></div>' % (0.3 + i * 0.1, T(a, b), T(c, d)) for i, (a, b, c, d) in enumerate(srv))))

# ================================================================ 26 Applications
S('''%s%s<div class="qapp">
<div><p class="lead a">%s</p>
 <div class="card a" style="margin-top:26px"><h3>%s</h3><ul><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ul></div>
 %s</div>
 <div class="qph a"><div class="ph" style="background-image:url(%s)"><span>%s</span></div><div class="ph" style="background-image:url(%s)"><span>%s</span></div><div class="ph" style="background-image:url(%s)"><span>%s</span></div><div class="ph" style="background-image:url(%s)"><span>%s</span></div></div></div>''' % (
    st('app'), h2('Quantum на промислових об’єктах', 'Quantum for industrial sites'),
    T('Високонапірний канальний блок до 400 Па і до 8400 м³/год подає повітря довгими повітропроводами у великий простір. Обігрів до −30 °C (40–56 кВт).',
      'The high static ducted unit (up to 400 Pa, 8400 m³/h) pushes air through long ducts into a large space. Heating down to −30 °C (40–56 kW).'),
    T('Де застосовують', 'Where it is used'),
    T('<b>Промислові об’єкти і виробничі цехи</b>', '<b>Industrial sites and production halls</b>'), T('Склади і логістичні центри', 'Warehouses and logistics centres'),
    T('Магазини, шоуруми, супермаркети', 'Shops, showrooms, supermarkets'), T('Ресторани, зали, спортзали', 'Restaurants, halls, gyms'),
    note('Великий цех ділять на зони і ставлять кілька систем Quantum: кожна працює на свою зону, а вихід однієї з ладу не зупиняє весь об’єкт.',
         'A large hall is split into zones with several Quantum systems: each serves its own zone, and one failure does not stop the whole site.'),
    PH['q1'], T('Виробничий цех', 'Production hall'), PH['q2'], T('Склад', 'Warehouse'), PH['q3'], T('Промисловий об’єкт', 'Industrial site'), PH['q4'], T('Торговий зал', 'Retail space')))

# ================================================================ 27 Takeaways
take = [('Quantum: один зовнішній блок 28–56 кВт і до 4 внутрішніх блоків. Зовнішні блоки між собою не комбінуються.', 'Quantum: one 28–56 kW outdoor unit and up to 4 indoor units. Outdoor units are not combined with each other.'),
        ('Основна пара: зовнішній блок + канальний MHG тієї ж потужності; для 40 і 56 кВт можна 2 канальні блоки.', 'Main pair: outdoor unit + MHG ducted unit of the same capacity; 40 and 56 kW also allow 2 ducted units.'),
        ('MHG: 200–300 Па номінал, 0–400 Па з пульта у 20 ступенях, режим постійної витрати.', 'MHG: 200–300 Pa nominal, 0–400 Pa from the controller in 20 levels, constant airflow mode.'),
        ('40–56 кВт: обігрів до −30 °C, впорскування пари, вентилятор зовнішнього блока до 80 Па на замовлення.', '40–56 kW: heating down to −30 °C, vapour injection, outdoor fan up to 80 Pa to order.'),
        ('Траса до 50 м (28–33,5 кВт) і до 60 м (40–56 кВт), перепад до 25 / 30 м.', 'Piping up to 50 m (28–33.5 kW) and up to 60 m (40–56 kW), height up to 25 / 30 m.'),
        ('Опції для об’єкта: плата розширення, УФ OSRAM, фільтри F7 / H13, DC-помпа з контролем.', 'Site options: expansion board, OSRAM UV, F7 / H13 filters, monitored DC pump.')]
S('%s%s<div class="tk a">%s</div>' % (tag('Висновки', 'Conclusions'), h2('Ключові висновки', 'Key takeaways'),
    ''.join('<div class="ti"><em>%d</em><p>%s</p></div>' % (i + 1, T(u, e)) for i, (u, e) in enumerate(take))))

# ================================================================ 28 Q&A
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('15 хвилин', '15 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім короткий тест на 10 запитань.', 'First your questions, then a short 10-question test.')), 'divider')

# ================================================================ 29 Thanks
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:60px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('Техдані Quantum, таблиці комбінацій, CAD-моделі і підбір обладнання — у вашого менеджера Ромстал.',
                                  'Quantum technical data, combination tables, CAD models and equipment selection are available from your Romstal manager.'), LOGO), 'divider')

CSS = ''.join(open(os.path.join(HERE, f)).read() for f in ('deck.css', 'lesson0.css', 'lesson3.css', 'lesson4.css'))
JS = open(os.path.join(HERE, 'deck.js')).read().replace(
    '<span class="l-uk">Урок 0 · Що таке VRF-система</span><span class="l-en">Lesson 0 · What is a VRF system</span>',
    '<span class="l-uk">Урок 4 · Midea Quantum</span><span class="l-en">Lesson 4 · Midea Quantum</span>')
assert 'Урок 4' in JS and 'anim-' in JS
html = '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Урок 4. Midea Quantum: великі приміщення і промислові об’єкти</title>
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
print('slides', len(slides), 'bytes', len(html))
