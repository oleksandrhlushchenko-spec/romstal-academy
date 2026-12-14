#!/usr/bin/env python3
"""Урок 3 · Midea ATOM T: монтаж і пусконалагодження. Запуск: python3 build.py [out.html]
Джерело: "UA Atom-T монтаж та пусконаладка.pptx" (Drive 1qN6aufjn5fqM7RSfCHnh3dmRFySHxrv3), картинки з нього в img/.
Стиль і навігація — як в уроках 0–2 (deck.css + deck.js + lesson0.css), додатки — lesson3.css."""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, 'assets')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lesson3-atom-t-install.html')


def b64(path, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())


_IMG = {}


def img(n):
    if n not in _IMG:
        _IMG[n] = b64(os.path.join(HERE, 'img', n + '.webp'), 'image/webp')
    return _IMG[n]


ATOM = b64(os.path.join(A, 'atom.webp'), 'image/webp')
LOGO = b64('/mnt/project-files/brand/romstal-logo.png', 'image/png')
FONT = open(os.path.join(A, 'font.css')).read()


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
    """auto EN for numbers with units: decimal comma, м, кВт, В, Гц, год"""
    x = re.sub(r'(\d),(\d)', r'\1.\2', x)
    for a, b in ((' кВт', ' kW'), ('кВт', 'kW'), (' м', ' m'), (' В', ' V'), (' Гц', ' Hz'), (' год', ' h')):
        x = x.replace(a, b)
    return x


def U(x):
    return x if en(x) == x else T(x, en(x))


def cell(c):
    return T(*c) if isinstance(c, tuple) else U(c)


def card(h_uk, h_en, items, cls=''):
    li = ''.join('<li>%s</li>' % T(a, b) for a, b in items)
    return '<div class="card %s"><h3>%s</h3><ul>%s</ul></div>' % (cls, T(h_uk, h_en), li)


def ul(items, cls=''):
    return '<div class="card %s"><ul>%s</ul></div>' % (cls, ''.join('<li>%s</li>' % T(a, b) for a, b in items))


def table(head, rows, cls=''):
    h = ''.join('<th>%s</th>' % cell(c) for c in head)
    body = ''.join('<tr>' + ''.join('<td>%s</td>' % cell(c) for c in r) + '</tr>' for r in rows)
    return '<table class="a %s"><tr>%s</tr>%s</table>' % (cls, h, body)


def fig(name, cu='', ce='', mark='', cls='', h=None):
    """white panel with a picture from the source deck; mark: ok | bad"""
    st = ' style="height:%dpx"' % h if h else ''
    m = '<i class="mk %s">%s</i>' % (mark, '✓' if mark == 'ok' else '✕') if mark else ''
    cap = '<span class="fc">%s</span>' % T(cu, ce) if cu else ''
    return '<div class="fig %s %s"%s><img src="%s" alt="">%s%s</div>' % (cls, mark, st, img(name), m, cap)


REFNET = '''<svg class="refnet" viewBox="0 0 520 300">
<defs><linearGradient id="cu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2b48a"/><stop offset=".45" stop-color="#c8743f"/><stop offset="1" stop-color="#8a4a22"/></linearGradient></defs>
<g fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M30 110 H170 C230 110 250 60 330 60 H490" stroke="url(#cu)" stroke-width="30"/>
<path d="M170 110 C230 110 250 160 330 160 H490" stroke="url(#cu)" stroke-width="30"/>
<path d="M30 230 H190 C240 230 255 200 330 200 H490" stroke="url(#cu)" stroke-width="16"/>
<path d="M190 230 C240 230 255 262 330 262 H490" stroke="url(#cu)" stroke-width="16"/>
</g>
<g class="lb"><text x="30" y="80">%s</text><text x="30" y="290">%s</text></g></svg>''' % (TS('газ', 'gas'), TS('рідина', 'liquid'))


slides = []


def S(html, cls=''):
    slides.append('<section class="slide %s">%s</section>' % (cls, html))


SEC = {  # section tags
    'pre': ('Перед монтажем', 'Before installation'),
    'pl': ('Розміщення', 'Placement'),
    'pipe': ('Трубопроводи', 'Refrigerant piping'),
    'mnt': ('Монтаж блоків', 'Unit installation'),
    'work': ('Роботи з трубами', 'Pipe work'),
    'el': ('Електрика і зв’язок', 'Wiring and communication'),
    'com': ('Пусконалагодження', 'Commissioning'),
}


def st(k):
    return tag(*SEC[k])


# ================================================================ 1 Title
S('''
<div class="title-grid">
 <div>
  %s
  <h1 class="a" style="margin-top:60px">Midea ATOM T<br><span class="c">%s</span></h1>
  <p class="lead a" style="margin-top:36px">%s</p>
  <div class="bdgs a" style="margin-top:56px">
   <div class="bdg"><b>8–16</b><small>%s</small></div><div class="bdg"><b>%s</b><small>%s</small></div>
   <div class="bdg"><b>R32</b><small>%s</small></div><div class="bdg"><b>%s</b><small>%s</small></div>
  </div>
 </div>
 <div class="hero a"><img src="%s" alt="Midea ATOM T"></div>
</div>''' % (tag('Урок 3 · Навчання Midea', 'Lesson 3 · Midea training', 'grad'),
             T('монтаж і пусконалагодження', 'installation and commissioning'),
             T('Як правильно спроєктувати трасу, змонтувати й запустити міні-VRF ATOM T: від розвантаження до звіту про введення в експлуатацію',
               'How to design the piping, install and start up the ATOM T mini VRF correctly: from unloading to the commissioning report'),
             T('кВт', 'kW'), U('220 В'), T('1 фаза', '1 phase'), T('холодоагент', 'refrigerant'), U('100 м'), T('траса макс.', 'max piping'), ATOM), 'title')

# ================================================================ 2 Plan
agenda = [('5', 'Порядок монтажу і R32', 'Installation order and R32'), ('12', 'Перед монтажем: вага, габарити, сумісність', 'Before installation: weight, size, compatibility'),
          ('6', 'Розміщення блоків', 'Unit placement'), ('12', 'Проєктування трубопроводів', 'Refrigerant piping design'),
          ('7', 'Монтаж ODU та IDU', 'Installing ODU and IDU'), ('8', 'Пайка, опресування, вакуум', 'Brazing, pressure test, vacuum'),
          ('5', 'Електрика і зв’язок', 'Wiring and communication'), ('5', 'Пусконалагодження', 'Commissioning')]
ag = ''.join('<div class="ag"><em>%s\'</em>%s</div>' % (m, T(u, e)) for m, u, e in agenda)
S('%s%s<div class="agenda a">%s</div><div class="ag qa a" style="margin-top:26px;max-width:820px"><em>30\'</em>%s</div>' % (
    tag('План уроку · 1,5 год', 'Lesson plan · 1.5 h'), h2('Що розберемо сьогодні', 'What we will cover today'), ag,
    T('Запитання та тест', 'Q&A and test')))

# ================================================================ 3 Flow chart
main = [('Підтвердити проєкт', 'Confirm the design'), ('Перевірити креслення', 'Check the drawings'), ('Встановити IDU', 'Install IDUs'),
        ('Встановити ODU', 'Install the ODU'), ('Прокласти труби', 'Run the pipes'), ('Пайка з азотом', 'Brazing with nitrogen'),
        ('Продувка', 'Purging'), ('Опресування', 'Pressure test'), ('Ізоляція', 'Insulation'), ('Вакуумування', 'Evacuation'),
        ('Дозаправка', 'Additional charge'), ('Пробний пуск', 'Test run')]
par = [('Електропроводка і зв’язок', 'Power and communication wiring'), ('Дренаж', 'Drainage'), ('Повітропроводи', 'Air ducts')]
fl = ''.join('<div class="fs" style="animation-delay:%.2fs"><em>%d</em><span>%s</span></div>' % (0.3 + i * 0.14, i + 1, T(u, e)) for i, (u, e) in enumerate(main))
pr = ''.join('<div class="fs p" style="animation-delay:%.2fs"><span>%s</span></div>' % (2.1 + i * 0.15, T(u, e)) for i, (u, e) in enumerate(par))
S('%s%s<div class="flow a">%s</div><div class="par a"><b>%s</b>%s</div>%s' % (
    st('pre'), h2('Порядок монтажу', 'Installation sequence'), fl, T('Паралельно з трубами:', 'In parallel with piping:'), pr,
    note('Кожен етап трубних робіт закінчується перевіркою: продувка → опресування → вакуум. Пропуск будь-якого з них — найчастіша причина відмов компресора.',
         'Every pipe-work stage ends with a check: purging → pressure test → vacuum. Skipping any of them is the most common cause of compressor failure.')))

# ================================================================ 4 R32
r32 = [('🌬', 'Добре провітрюване місце', 'Well-ventilated area', 'Роботи з контуром тільки при вентиляції приміщення.', 'Work on the circuit only with the room ventilated.'),
       ('🔥', 'Без джерел займання', 'No ignition sources', 'Не курити, без відкритого вогню поруч із місцем робіт.', 'No smoking or open flame near the work area.'),
       ('🧯', 'Вогнегасник поруч', 'Extinguisher nearby', 'Порошковий або CO₂-вогнегасник у зоні робіт.', 'A powder or CO₂ extinguisher in the work zone.'),
       ('⚡', 'Без статичних розрядів', 'Avoid static discharge', 'Антистатичний одяг і рукавиці.', 'Anti-static clothing and gloves.'),
       ('▭', 'Рівна підлога', 'Level floor', 'Блок і балон стоять стійко.', 'The unit and the cylinder stand firmly.'),
       ('🛠', 'Інструмент для R32', 'R32 tools', 'Манометри, насос і детектор витоків, допущені для R32.', 'Gauges, pump and leak detector approved for R32.')]
S('%s%s<div class="grid g3 a r32" style="gap:24px">%s</div>%s' % (
    st('pre'), h2('R32 — слабкогорючий холодоагент (A2L)', 'R32 is a mildly flammable refrigerant (A2L)'),
    ''.join('<div class="card adv"><em>%s</em><h3>%s</h3><p>%s</p></div>' % (ic, T(a, b), T(c, d)) for ic, a, b, c, d in r32),
    note('Знак «Caution: risk of fire» на блоці — вимога IEC 60335-2-40. Пайку виконують тільки на звільненому від холодоагенту контурі.',
         'The "Caution: risk of fire" sign on the unit is required by IEC 60335-2-40. Brazing is done only on a circuit emptied of refrigerant.')))

# ================================================================ 5 Transport
S('''%s%s<div class="split" style="grid-template-columns:.8fr 1.2fr;gap:50px"><div>%s%s</div>
<div class="grid g3 a" style="gap:18px">%s%s%s</div></div>''' % (
    st('pre'), h2('Транспортування і такелаж', 'Transport and rigging'),
    table([('Модель, кВт', 'Model, kW'), ('Вага, кг', 'Weight, kg'), ('Заводська заправка, кг', 'Factory charge, kg')],
          [['8', '53', '1,4'], ['10', '56,5', '1,8'], ['12', '73', '2,2'], ['14', '88', '2,4'], ['16', '88', '2,4']], 'gl'),
    ul([('Під час підйому не знімайте пакування', 'Do not remove the packing when lifting'),
        ('Ремені шириною від 20 мм, розраховані на вагу блока', 'Straps at least 20 mm wide, rated for the unit weight'),
        ('Тримайте рівновагу: центр ваги зміщений', 'Keep it balanced: the centre of gravity is offset'),
        ('Навантажувач: вила в отвори знизу', 'Forklift: forks into the bottom openings')], 'a sm2'),
    fig('lift', 'Підйом в упаковці', 'Lifting in the packing', 'ok', h=520), fig('fork', 'Вилочний навантажувач', 'Forklift', h=520),
    fig('cog', 'Отвори під вила і центр ваги', 'Fork openings and centre of gravity', h=520)))

# ================================================================ 6 Dimensions
S('%s%s<div class="grid g3 a" style="gap:24px;grid-template-columns:1fr 1fr 1.25fr">%s%s%s</div>%s' % (
    st('pre'), h2('Габарити ODU і гідромодуля', 'ODU and hydraulic module dimensions'),
    fig('dim8', 'ODU 8 / 10 кВт · 910 мм', 'ODU 8 / 10 kW · 910 mm', h=600), fig('dim12', 'ODU 12 / 14 / 16 кВт · 950 мм', 'ODU 12 / 14 / 16 kW · 950 mm', h=600),
    fig('hm', 'Гідромодуль: газ Φ15,9, рідина Φ9,52, вода R1"', 'Hydraulic module: gas Φ15.9, liquid Φ9.52, water R1"', h=600),
    note('Гідромодуль кріпиться на настінний кронштейн, вага близько 50 кг: монтують двоє.',
         'The hydraulic module hangs on a wall bracket and weighs about 50 kg: two people install it.')))

# ================================================================ 7 IDU types
types = [('Компактні касетні 4-потокові', 'Compact 4-way cassette', '1,5–6,3 кВт', '1.5–6.3 kW'),
         ('Настінні', 'Wall-mounted', '1,5–8 кВт', '1.5–8 kW'),
         ('Канальні', 'Ducted', '1,5–14 кВт', '1.5–14 kW'),
         ('Гідромодуль', 'Hydraulic module', '16 кВт', '16 kW'),
         ('Гідромодуль з баком ГВП', 'Hydraulic module with DHW tank', '10 / 16 кВт', '10 / 16 kW'),
         ('Комплект ГВП (DHW Kit) + бак', 'DHW Kit + tank', '12,3 кВт', '12.3 kW')]
S('%s%s<div class="tys a">%s</div><div class="warn okb a"><b>+</b><p>%s</p></div>' % (
    st('pre'), h2('Що можна підключити до ATOM T', 'What can be connected to ATOM T'),
    ''.join('<div class="ty" style="animation-delay:%.2fs"><h3>%s</h3><span>%s</span></div>' % (0.3 + i * 0.1, T(a, b), T(c, d)) for i, (a, b, c, d) in enumerate(types)),
    T('ATOM T також працює з <b>комплектом AHU Kit</b> для припливної установки. Схему і потужність AHU перевіряйте в Selecta.',
      'ATOM T also works with an <b>AHU Kit</b> for an air handling unit. Check the layout and AHU capacity in Selecta.')), 'big')

# ================================================================ 8 Combination ratio
S('''%s%s<div class="grid g2 a" style="gap:40px">
<div><h3 class="th">%s</h3>%s</div><div><h3 class="th">%s</h3>%s</div></div>
<div class="grid g2 a" style="gap:40px;margin-top:26px"><div class="warn"><b>!</b><p>%s</p></div><div class="card sm"><p>%s</p></div></div>''' % (
    st('pre'), h2('Кількість IDU і коефіцієнт підключення', 'Number of IDUs and combination ratio'),
    T('Тільки VRF IDU', 'VRF IDUs only'),
    table([('ODU, кВт', 'ODU, kW'), 'HP', ('IDU, шт.', 'IDUs'), ('Коефіцієнт', 'Ratio')],
          [['8', '3,0', '1–4', '50–130 %'], ['10', '3,6', '1–6', '50–130 %'], ['12', '4,5', '1–7', '50–130 %'], ['14', '5,0', '1–8', '50–130 %'], ['16', '6,0', '1–9', '50–130 %']], 'gl c'),
    T('VRF IDU + гідромодуль (1 шт.), ODU від 12 кВт', 'VRF IDUs + hydraulic module (1 pc), ODU from 12 kW'),
    table([('ODU, кВт', 'ODU, kW'), 'HP', ('IDU, шт.', 'IDUs'), ('Коефіцієнт VRF', 'VRF ratio')],
          [['12', '4,5', '2–7', '50–100 %'], ['14', '5,0', '2–8', '50–100 %'], ['16', '6,0', '2–9', '50–100 %']], 'gl c'),
    T('Комплект ГВП (DHW Kit) <b>не підключають окремо</b>, тільки разом з VRF IDU (ODU 12 кВт, 2–7 IDU): інакше блоку нема звідки брати тепло на відтайку.',
      'A DHW Kit is <b>never connected alone</b>, only together with VRF IDUs (12 kW ODU, 2–7 IDUs): otherwise the unit has no heat source for defrosting.'),
    T('Гідромодуль підключають <b>тільки до ODU 12, 14 і 16 кВт</b>: разом з VRF IDU або самостійно, один гідромодуль на систему. До 8 і 10 кВт — ні.',
      'A hydraulic module connects <b>only to 12, 14 and 16 kW ODUs</b>: with VRF IDUs or alone, one module per system. Not to 8 or 10 kW.')))

# ================================================================ 9 Where not to install
avoid = [('Можливий витік горючих газів', 'Possible flammable gas leaks'), ('Масляні випари, моторна олива', 'Oil vapour, engine oil'),
         ('Солоне повітря, узбережжя', 'Salty air, seaside'), ('Їдкі гази, сполуки сірки', 'Corrosive gases, sulphur compounds'),
         ('Гаряче повітря і шум у вікна сусідів', 'Hot air and noise towards neighbours’ windows'), ('Слабка основа, нерівна поверхня', 'Weak base, uneven surface'),
         ('Погана вентиляція', 'Poor ventilation'), ('Поруч генератори ВЧ-перешкод', 'Near sources of HF interference'),
         ('Ближче 1 м до ТВ і радіо', 'Closer than 1 m to TV or radio'), ('Немає місця для сервісу', 'No room for service')]
S('%s%s<div class="avd a">%s</div>' % (st('pl'), h2('Де не можна встановлювати блоки', 'Where units must not be installed'),
    ''.join('<div class="av" style="animation-delay:%.2fs"><i>✕</i>%s</div>' % (0.25 + i * 0.07, T(u, e)) for i, (u, e) in enumerate(avoid))), 'big')

# ================================================================ 10 Clearances
S('%s%s<div class="grid g3 a" style="gap:24px">%s%s%s</div>%s' % (
    st('pl'), h2('Місце для одного блока', 'Space for a single unit'),
    fig('clear', 'Зазори: 300 ззаду, 600 збоку, 2000 спереду', 'Clearances: 300 rear, 600 side, 2000 front', h=520),
    fig('wind', 'Захист від сильного вітру', 'Protection from strong wind', h=520),
    fig('snow', 'Навіс і основа ≥150 мм від снігу', 'Canopy and base ≥150 mm against snow', h=520),
    note('Вихід повітря не спрямовуйте проти пануючого вітру: вентилятор втрачає витрату, а взимку гірша відтайка.',
         'Do not point the air outlet into the prevailing wind: airflow drops and winter defrost gets worse.')))

# ================================================================ 11 Parallel / multi-row
S('%s%s<div class="grid a" style="gap:30px">%s%s</div>%s' % (
    st('pl'), h2('Паралельний і багаторядний монтаж', 'Side-by-side and multi-row installation'),
    fig('par', 'Паралельно: 300 мм до стіни ззаду, 600 мм між блоками, 2000 мм спереду', 'Side by side: 300 mm to the rear wall, 600 mm between units, 2000 mm in front', h=300),
    fig('multi', 'Ряди: 2000 мм між фронтом і задньою стінкою наступного ряду, 3000 мм між фронтами', 'Rows: 2000 mm from a front to the next row’s back, 3000 mm between facing fronts', h=300),
    note('Головне правило — не допустити рециркуляції: гаряче повітря одного блока не повинно потрапляти на вхід іншого.',
         'The main rule is to avoid recirculation: hot air from one unit must not reach the intake of another.')))

# ================================================================ 12 Hydro module placement
S('%s%s<div class="split" style="grid-template-columns:1.25fr .75fr;gap:46px"><div class="grid g2 a" style="gap:22px">%s%s</div>%s</div>' % (
    st('pl'), h2('Встановлення гідромодуля', 'Installing the hydraulic module'),
    fig('hmsp', 'Сервісні зазори: ≥300 мм з боків, ≥500 мм знизу', 'Service clearance: ≥300 mm sides, ≥500 mm below', h=600),
    fig('hm2p', 'Близько 50 кг: піднімають двоє', 'About 50 kg: lifted by two people', h=600),
    ul([('Тільки в приміщенні, на міцній стіні', 'Indoors only, on a strong wall'),
        ('Не беріться за блок керування і труби', 'Do not hold it by the control box or pipes'),
        ('Відстань до рефнету ≤ 5 м', 'Distance to the branch joint ≤ 5 m'),
        ('Залиште доступ до фільтра і клапанів', 'Leave access to the filter and valves')], 'a sm2')))

# ================================================================ 13 Tools & accessories
tools = [('t_cut', 'Труборіз', 'Pipe cutter'), ('t_bend', 'Трубогиб', 'Pipe bender'), ('t_flare', 'Вальцювальний інструмент', 'Flaring tool'),
         ('t_exp', 'Розширювач труб', 'Pipe expander'), ('t_gauge', 'Манометричний колектор', 'Manifold gauge'), ('t_vac', 'Вакуумний насос, 2-ступеневий', '2-stage vacuum pump'),
         ('t_anem', 'Анемометр', 'Anemometer'), ('t_noise', 'Шумомір', 'Sound level meter'), ('t_therm', 'Термометр (пірометр)', 'Thermometer (IR)'),
         ('t_clamp', 'Струмові кліщі', 'Clamp meter'), ('t_press', 'Прес для наконечників', 'Crimping press'), ('t_drill', 'Дриль', 'Drill')]
acc = [('Інструкції ODU', 'ODU manuals'), ('Штуцер зливу води', 'Water outlet connector'), ('Кабельна втулка', 'Cable grommet'),
       ('Узгоджувальний резистор мережі', 'Network matching resistor'), ('Перехідна труба (14/16 кВт)', 'Connecting pipe (14/16 kW)'), ('Магнітне кільце', 'Magnetic ring')]
S('%s%s<div class="split" style="grid-template-columns:1.4fr .6fr;gap:44px"><div><h3 class="th a">%s</h3><div class="tools a">%s</div><p class="note a" style="margin-top:14px">%s</p></div><div><h3 class="th a">%s</h3><div class="chips a acc">%s</div>%s</div></div>' % (
    st('pre'), h2('Інструмент і комплект поставки', 'Tools and supplied accessories'),
    T('Інструмент монтажника (на місці)', 'Installer tools (on site)'),
    ''.join('<div class="tool" style="animation-delay:%.2fs"><img src="%s" alt=""><span>%s</span></div>' % (0.2 + i * 0.06, img(n), T(u, e)) for i, (n, u, e) in enumerate(tools)),
    T('Також потрібні: динамометричний ключ, мегаомметр 500 В, рівень, виск.', 'Also needed: torque wrench, 500 V megger, spirit level, plumb line.'),
    T('У коробці з ODU', 'In the ODU box'), ''.join('<span>%s</span>' % T(u, e) for u, e in acc),
    note('Гідромодуль має власний комплект: датчики, кронштейн, гайки, Y-фільтр. Звірте комплектність до початку робіт.',
         'The hydraulic module has its own kit: sensors, bracket, nuts, Y-filter. Check it before starting.')), 'big')

# ================================================================ 14 Piping scheme
S('%s%s<div class="split" style="grid-template-columns:1.3fr .7fr;gap:46px">%s<div class="kp a">%s</div></div>' % (
    st('pipe'), h2('Схема трубопроводів', 'Piping layout'),
    fig('refnet', 'L1 — магістраль, L2…L5 — між рефнетами, a…f — відводи до IDU', 'L1 main pipe, L2…L5 between branch joints, a…f IDU branches', 'a', h=720),
    ''.join('<div class="k"><b>%s</b><span>%s</span></div>' % (U(a), T(b, c)) for a, b, c in [
        ('100 м', 'загальна довжина (14/16 кВт)', 'total length (14/16 kW)'), ('50 м', 'еквівалентна довжина траси до найдальшого IDU', 'equivalent pipe length to the farthest IDU'),
        ('20 м', 'від першого рефнету до найдальшого IDU', 'from the first branch joint to the farthest IDU'), ('30 м', 'перепад, ODU вище', 'height difference, ODU above'),
        ('0,5 м', 'еквівалент одного рефнету', 'equivalent length of one branch joint')])))

# ================================================================ 15 Limits table
S('%s%s%s%s' % (
    st('pipe'), h2('Допустимі довжини і перепади висот', 'Permitted lengths and height differences'),
    table([('Параметр', 'Parameter'), '8 кВт', '10 / 12 кВт', '14 / 16 кВт', ('Ділянка', 'Section')],
          [[('Загальна фактична довжина', 'Total actual length'), '≤ 60 м', '≤ 80 м', '≤ 100 м', 'L1+L2+…+a+b+…+f'],
           [('Найдовша траса, фактична', 'Longest run, actual'), '≤ 35 м', '≤ 35 м', '≤ 45 м', 'L1+L2+max(a,b)…'],
           [('Найдовша траса, еквівалентна', 'Longest run, equivalent'), '≤ 40 м', '≤ 40 м', '≤ 50 м', ''],
           [('Від 1-го рефнету до найдальшого IDU', 'First branch joint to farthest IDU'), '≤ 20 м', '≤ 20 м', '≤ 20 м', 'L2+max(a…d)'],
           [('Рефнет → гідромодуль або DHW Kit', 'Branch joint → hydraulic module or DHW Kit'), '≤ 5 м', '≤ 5 м', '≤ 5 м', 'a'],
           [('Перепад ODU–IDU, ODU вище', 'ODU–IDU height, ODU above'), '≤ 10 м', '≤ 20 м', '≤ 30 м', ''],
           [('Перепад ODU–IDU, ODU нижче', 'ODU–IDU height, ODU below'), '≤ 10 м', '≤ 10 м', '≤ 20 м', ''],
           [('Перепад між IDU', 'Height between IDUs'), '≤ 10 м', '≤ 10 м', '≤ 10 м', '']], 'gl lim'),
    note('Для конкретної схеми довжини перевіряє програма підбору Selecta: вона ж формує звіт із рефнетами і дозаправкою.',
         'For a specific layout the lengths are checked in the Selecta selection software, which also produces the report with branch joints and additional charge.')))

# ================================================================ 16 Pipe sizes
S('''%s%s<div class="grid g2 a" style="gap:40px"><div><h3 class="th">%s</h3>%s</div><div><h3 class="th">%s</h3>%s</div></div>
<div class="grid g2 a" style="gap:40px;margin-top:30px"><div><h3 class="th">%s</h3>%s</div><div class="kp one"><div class="k rf"><div>%s</div><b>FQZHN-01D</b><span>%s</span></div></div></div>''' % (
    st('pipe'), h2('Діаметри труб і рефнет', 'Pipe sizes and branch joint'),
    T('Магістраль L1 (газ / рідина), мм', 'Main pipe L1 (gas / liquid), mm'),
    table([('ODU, кВт', 'ODU, kW'), ('Екв. довжина < 90 м', 'Equiv. length < 90 m'), ('≥ 90 м', '≥ 90 m')],
          [['8–10', 'Φ15,9 / Φ9,52', 'Φ15,9 / Φ9,52'], ['12–16', 'Φ15,9 / Φ9,52', '<b>Φ19,1</b> / Φ9,52']], 'gl c'),
    T('Між рефнетами — за сумою IDU після нього', 'Between joints: by downstream IDU capacity'),
    table([('IDU після рефнету', 'Downstream IDUs'), ('Газ / рідина, мм', 'Gas / liquid, mm')],
          [['A < 6,3 кВт', 'Φ12,7 / Φ6,35'], ['6,3 ≤ A ≤ 16 кВт', 'Φ15,9 / Φ9,52'], ['A > 16 кВт', 'Φ19,1 / Φ9,52']], 'gl c'),
    T('Відвід до блока (a…f)', 'Unit branch (a…f)'),
    table([('Блок', 'Unit'), ('Газ / рідина, мм', 'Gas / liquid, mm')],
          [[('VRF IDU < 6,3 кВт', 'VRF IDU < 6.3 kW'), 'Φ12,7 / Φ6,35'], [('VRF IDU 6,3–16 кВт', 'VRF IDU 6.3–16 kW'), 'Φ15,9 / Φ9,52'],
           ['DHW Kit', 'Φ12,7 / Φ6,35'], [('Гідромодуль', 'Hydraulic module'), 'Φ15,9 / Φ9,52']], 'gl c sm'),
    REFNET, T('Єдиний тип рефнету для всієї серії ATOM T. Запірні вентилі ODU: газ Φ15,9, рідина Φ9,52 для всіх моделей.',
      'The only branch joint type for the whole ATOM T range. ODU stop valves: gas Φ15.9, liquid Φ9.52 on all models.')))

# ================================================================ 17 500 mm rule + supports
rule = '''<svg class="scheme rule" viewBox="0 0 900 330">%s
<path class="pipe" d="M40 250 V110 H860"/><path class="flow" d="M40 250 V110 H860"/>
<path class="pipe" d="M330 110 V230" /><path class="pipe" d="M620 110 V230"/>
<rect class="rj" x="315" y="96" width="30" height="28" rx="6"/><rect class="rj" x="605" y="96" width="30" height="28" rx="6"/>
<rect x="290" y="230" width="80" height="60" rx="8" fill="#fff"/><rect x="580" y="230" width="80" height="60" rx="8" fill="#fff"/>
<g class="dim"><path d="M40 70 H330"/><path d="M330 70 H620"/><path d="M345 170 V230"/></g>
<text class="sl big" x="185" y="56">≥ 500 %s</text><text class="sl big" x="475" y="56">≥ 500 %s</text><text class="sl" x="360" y="205" text-anchor="start" style="text-anchor:start">≥ 500 %s</text>
<text class="sl" x="330" y="318">IDU</text><text class="sl" x="620" y="318">IDU</text></svg>''' % (
    '<defs><linearGradient id="gp" x1="0" x2="1"><stop offset="0" stop-color="#31aee8"/><stop offset="1" stop-color="#5cc8ff"/></linearGradient></defs>',
    TS('мм', 'mm'), TS('мм', 'mm'), TS('мм прямо', 'mm straight'))
S('''%s%s<div class="split" style="grid-template-columns:1.05fr .95fr;gap:50px"><div><div class="a card" style="padding:20px 26px">%s</div>%s</div>
<div>%s%s</div></div>''' % (
    st('pipe'), h2('Рефнети, опори і прямі ділянки', 'Branch joints, supports and straight sections'), rule,
    ul([('Від коліна 90° до рефнету — понад 500 мм', 'From a 90° bend to a branch joint: over 500 mm'),
        ('Між двома рефнетами — понад 500 мм', 'Between two branch joints: over 500 mm'),
        ('Пряма ділянка до IDU після рефнету — понад 500 мм', 'Straight section after the joint towards the IDU: over 500 mm')], 'a sm2'),
    table([('Труба, мм', 'Pipe, mm'), ('Крок опор гориз., м', 'Support pitch horiz., m'), ('Верт., м', 'Vert., m')],
          [['< Φ20', '1,0', '1,5'], ['Φ20–40', '1,5', '2,0'], ['> Φ40', '2,0', '2,5']], 'gl c'),
    fig('brerr', 'Помилки: коліно впритул до рефнету, два рефнети поруч', 'Mistakes: bend right at the joint, two joints too close', 'bad', h=330)))

# ================================================================ 18 Foundation & drainage
S('%s%s<div class="grid g3 a" style="gap:24px;grid-template-columns:1fr 1fr .9fr">%s%s%s</div>%s' % (
    st('mnt'), h2('Фундамент і дренаж ODU', 'ODU foundation and drainage'),
    fig('found', 'Бетонна основа, 4 анкери M12', 'Concrete base, 4 × M12 anchors', h=470),
    fig('drain', 'Нахил назад не більше 1°', 'Tilt backwards no more than 1°', h=470),
    fig('found2', 'Гайки з полімерними шайбами', 'Nuts with polymer washers', h=470),
    '<div class="grid g3 a" style="gap:20px;margin-top:22px">%s%s%s</div>' % (
        '<div class="card sm"><p>%s</p></div>' % T('Болт виступає над основою на <b>20 мм</b>.', 'The bolt protrudes <b>20 mm</b> above the base.'),
        '<div class="card sm"><p>%s</p></div>' % T('Якщо злив перекритий основою — підніміть блок на <b>≥150 мм</b>.', 'If the base blocks the drain, raise the unit by <b>≥150 mm</b>.'),
        '<div class="card sm"><p>%s</p></div>' % T('Не горизонтально — тільки з нахилом у бік задньої стінки (α < 1°).', 'If not level, tilt only towards the back (α < 1°).'))))

# ================================================================ 19 ODU piping directions
S('%s%s<div class="split" style="grid-template-columns:1.2fr .8fr;gap:46px"><div class="grid g2 a" style="gap:22px">%s%s</div><div>%s%s</div></div>' % (
    st('mnt'), h2('Підключення труб до ODU', 'Pipe connection at the ODU'),
    fig('side', 'Бічне підключення', 'Side connection', h=760), fig('valves', 'Запірні вентилі: газ і рідина', 'Stop valves: gas and liquid', h=760),
    '<div class="dirs a">%s</div>' % ''.join('<span>%s</span>' % T(u, e) for u, e in [('Переднє', 'Front'), ('Бічне', 'Side'), ('Нижнє', 'Bottom'), ('Заднє', 'Back')]),
    ul([('8/10 і 12/14/16 кВт — вальцьовані з’єднання на вентилях', '8/10 and 12/14/16 kW: flare connections at the valves'),
        ('Виламайте заглушку тільки там, де йдуть труби', 'Knock out only the cover where pipes pass'),
        ('Отвори після прокладки закрийте від гризунів і води', 'Seal the openings against rodents and water')], 'a sm2')))

# ================================================================ 20 IDU hanging
S('%s%s<div class="grid a" style="grid-template-columns:repeat(4,1fr);gap:20px">%s%s%s%s</div>%s' % (
    st('mnt'), h2('Підвіс внутрішнього блока', 'Hanging the indoor unit'),
    fig('plumb', 'Місце — за виском', 'Locate with a plumb line', h=420),
    fig('hooks', 'Шпильки з повною різьбою ≥ M10', 'Full-thread rods ≥ M10', h=420),
    fig('nut2', 'Дві гайки на кожній шпильці', 'Two nuts on each rod', 'ok', h=420),
    fig('nut1', 'Одна гайка — не можна', 'One nut is not allowed', 'bad', h=420),
    '<div class="grid g2 a" style="gap:20px;margin-top:22px">%s%s</div>' % (
        fig('level', 'Рівень: блок горизонтально — менше шуму, конденсат не витікає', 'Level: a horizontal unit is quieter and does not drip', h=260),
        fig('bag', 'Після монтажу накрийте блок плівкою від пилу', 'After hanging, cover the unit with film against dust', h=260))))

# ================================================================ 21 IDU mistakes
S('%s%s<div class="grid a" style="grid-template-columns:repeat(4,1fr);gap:20px">%s%s%s%s</div><div class="grid g2 a" style="gap:20px;margin-top:22px;grid-template-columns:1.2fr .8fr">%s<div class="card sm"><p>%s</p></div></div>' % (
    st('mnt'), h2('Типові помилки монтажу IDU', 'Typical IDU installation mistakes'),
    fig('err1', 'Вихід повітря впритул до стіни', 'Air outlet too close to a wall', 'bad', h=420),
    fig('err2', 'Шпильки не вертикальні', 'Rods not vertical', 'bad', h=420),
    fig('err3', 'Неправильне підключення повітропроводу', 'Wrong duct connection', 'bad', h=420),
    fig('err4', 'Замалий вихідний отвір', 'Outlet opening too small', 'bad', h=420),
    fig('hatch', 'Ревізійний люк: без нього — без сервісу', 'Access hatch: no hatch, no service', h=250),
    T('Для канальних і касетних блоків закладіть у проєкт <b>ревізійний люк</b> біля блока керування і дренажного насоса.',
      'For ducted and cassette units, include an <b>access hatch</b> near the control box and the drain pump in the design.')))

# ================================================================ 22 Connection requirements
S('''%s%s<div class="grid g3 a" style="gap:30px"><div><h3 class="th">%s</h3>%s</div><div><h3 class="th">%s</h3>%s</div><div><h3 class="th">%s</h3>%s</div></div>%s''' % (
    st('work'), h2('Вимоги до з’єднань і ізоляції', 'Connection and insulation requirements'),
    T('Момент затягування вальцовки', 'Flare nut torque'),
    table([('Труба', 'Pipe'), ('Н·м', 'N·m')], [['Φ9,52', '32,7–39,9'], ['Φ15,9', '61,8–75,4']], 'gl c'),
    T('Товщина стінки міді', 'Copper wall thickness'),
    table([('Труба', 'Pipe'), ('мм', 'mm')], [['Φ6,35 / Φ9,52', '0,8'], ['Φ12,7 / Φ15,9 / Φ19,1', '1,0'], ['Φ22,2 (Y2)', '1,0']], 'gl c'),
    T('Товщина ізоляції', 'Insulation thickness'),
    table([('Труба', 'Pipe'), ('RH < 80 %', 'RH < 80 %'), ('RH ≥ 80 %', 'RH ≥ 80 %')], [['Φ6,35–12,7', '≥ 15', '≥ 20'], ['Φ15,9–38,1', '≥ 20', '≥ 25']], 'gl c'),
    '<h3 class="th a" style="margin-top:40px">%s</h3><div class="flow f5 a">%s</div>' % (T('Порядок підключення', 'Connection procedure'), ''.join('<div class="fs" style="animation-delay:%.2fs"><em>%d</em><span>%s</span></div>' % (0.4 + i * 0.15, i + 1, T(u, e)) for i, (u, e) in enumerate([
        ('Труба чиста і суха', 'Pipe clean and dry'), ('Вальцювати й затягнути ключем', 'Flare and torque'), ('Опресування сухим азотом', 'Pressure test with dry N₂'),
        ('Вакуум −0,1 МПа ≥ 2 год, тиск не росте', 'Vacuum −0.1 MPa ≥ 2 h, no rise'), ('Дозаправка за потреби', 'Additional charge if needed')]))) +
    note('Газову і рідинну труби ізолюють окремо. Вальцовані з’єднання розташовують так, щоб до них був доступ для перевірки.',
         'Gas and liquid pipes are insulated separately. Place flare joints where they can be accessed for inspection.')))

# ================================================================ 23 Cutting & insulation
S('%s%s<div class="grid a" style="grid-template-columns:repeat(4,1fr);gap:20px">%s%s%s%s</div><div class="grid a" style="grid-template-columns:repeat(4,1fr);gap:20px;margin-top:20px">%s%s%s%s</div>' % (
    st('work'), h2('Різка труб та ізоляція', 'Cutting and insulating pipes'),
    fig('cut1', 'Точно виміряти', 'Measure accurately', h=290), fig('cut2', 'Різати труборізом', 'Cut with a pipe cutter', h=290),
    fig('cut3', 'Зняти задирки римером', 'Deburr with a reamer', h=290),
    fig('ins2', 'Кінець труби закритий', 'Pipe end sealed', 'ok', h=290),
    fig('ins1', 'Відкрита труба: пил всередині', 'Open pipe: dust gets in', 'bad', h=290),
    fig('gap1', 'Зазор між ізоляцією', 'Gap in insulation', 'bad', h=290),
    fig('gap2', 'Стик закритий додатковою ізоляцією', 'Joint covered with extra insulation', 'ok', h=290),
    '<div class="card sm" style="display:flex;align-items:center"><p>%s</p></div>' % T('Ізолюють <b>кожну</b> ділянку, включно з рефнетами і вентилями. Неізольований стик = конденсат на стелі.',
                                                                                    'Insulate <b>every</b> section, including joints and valves. An uninsulated joint means condensate on the ceiling.')))

# ================================================================ 24 Brazing
S('%s%s<div class="split" style="grid-template-columns:.55fr 1.45fr;gap:40px">%s<div>%s%s</div></div>' % (
    st('work'), h2('Пайка тільки з азотом', 'Brazing only with nitrogen'),
    fig('oxide', 'Без азоту — окалина всередині труби', 'Without nitrogen: oxide scale inside the pipe', 'bad', h=700),
    '<div class="bdgs a"><div class="bdg wide"><b>%s</b><small>%s</small></div><div class="bdg"><b>N₂</b><small>%s</small></div></div>' % (
        U('0,02–0,03'), T('МПа азоту', 'MPa nitrogen'), T('до охолодження', 'until cool')),
    '%s%s' % (ul([('Азот через редуктор подають до початку пайки', 'Nitrogen is fed through a regulator before brazing starts'),
                  ('Потік не зупиняють до повного охолодження міді', 'The flow continues until the copper has fully cooled'),
                  ('Азот подають з короткого боку труби', 'Feed nitrogen from the short side of the pipe'),
                  ('Окалина забиває ЕРВ і фільтри, руйнує компресор', 'Scale clogs EEVs and filters and destroys the compressor')], 'a sm2'),
              fig('braze', 'Схема: мідь, місце пайки, азот, вентиль, редуктор', 'Layout: copper, brazed joint, nitrogen, valve, regulator', cls='a', h=200))))

# ================================================================ 25 Purge
S('%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:46px"><div>%s%s</div><div class="grid a" style="gap:20px">%s%s</div></div>' % (
    st('work'), h2('Продувка трубопроводів', 'Purging the piping'),
    '<div class="bdgs a"><div class="bdg"><b>%s</b><small>%s</small></div><div class="bdg"><b>N₂</b><small>%s</small></div></div>' % (U('0,5'), T('МПа', 'MPa'), T('тільки азот', 'nitrogen only')),
    ul([('Мета: прибрати пил, частинки і вологу', 'Goal: remove dust, particles and moisture'),
        ('Після монтажу всіх з’єднань, але до підключення IDU', 'After all joints are made, but before connecting IDUs'),
        ('Від найдальшого відводу до ODU: 1 → 2 → 3 …', 'From the farthest branch towards the ODU: 1 → 2 → 3 …'),
        ('Тиск різко скидають рукою з торця труби', 'Pressure is released sharply by hand at the pipe end')], 'a sm2'),
    fig('purge', 'Послідовність продувки — у бік ODU', 'Purge sequence towards the ODU', h=270),
    fig('purgeph', 'IDU не підключені під час продувки', 'IDUs are not connected during purging', 'bad', h=420)))

# ================================================================ 26 Pressure test (animated chart)
def ptest():
    X0, Y0, W, H = 90, 600, 1080, 520  # y: 0..45 bar
    y = lambda b: Y0 - b / 45 * H
    pts = [(0, -1), (60, -1), (90, 3), (210, 3), (240, 15), (360, 15), (400, 40), (900, 40), (940, 6.5), (1000, 6.5)]
    d = 'M' + ' L'.join('%d %.1f' % (X0 + x, y(p)) for x, p in pts)
    grid = ''.join('<path class="gl2" d="M%d %.1f H%d"/><text class="ax" x="%d" y="%.1f">%s</text>' % (X0, y(b), X0 + W, X0 - 14, y(b) + 7, b) for b in (0, 3, 15, 40))
    lab = [(150, 3, 'значні витоки', 'major leaks', '3 хв', '3 min'), (300, 15, 'незначні витоки', 'minor leaks', '3 хв', '3 min'),
           (650, 40, 'мікровитоки', 'micro leaks', '24 год', '24 h')]
    ls = ''.join('<g class="pl" style="animation-delay:%.1fs"><text class="sl big" x="%d" y="%.1f">%s</text><text class="sl" x="%d" y="%.1f">%s</text></g>' % (
        0.8 + i * 0.9, X0 + x, y(b) - 44, TS(a, b2), X0 + x, y(b) - 14, TS(t, t2)) for i, (x, b, a, b2, t, t2) in enumerate(lab))
    return '''<svg class="scheme chart pt" viewBox="0 0 1220 680">%s
<path class="draw ch" pathLength="1" d="%s"/>
<g class="pl" style="animation-delay:3.4s"><text class="sl" x="%d" y="%.1f">%s</text></g>
<g class="pl" style="animation-delay:.3s"><text class="sl" x="%d" y="%.1f">%s</text></g>
<text class="ax" x="%d" y="%d" text-anchor="end">%s</text>%s</svg>''' % (
        grid, d, X0 + 960, y(6.5) + 46, TS('скид до 5–8 бар', 'release to 5–8 bar'), X0 + 30, y(-1) + 40, TS('вакуум −1 бар', 'vacuum −1 bar'),
        X0 + W, Y0 + 60, TS('час →', 'time →'), ls)


S('%s%s<div class="split" style="grid-template-columns:1.35fr .65fr;gap:40px"><div class="a card" style="padding:18px 22px">%s</div><div>%s<div class="card sm a" style="margin-top:20px"><h3>%s</h3><p>%s</p></div></div></div>' % (
    st('work'), h2('Опресування сухим азотом', 'Pressure test with dry nitrogen'), ptest(),
    ul([('Вентилі рідини і газу на ODU закриті', 'ODU liquid and gas valves closed'),
        ('Система повністю змонтована, IDU підключені', 'System fully installed, IDUs connected'),
        ('Азот подають повільно через сервісні порти обох вентилів', 'Feed nitrogen slowly through the service ports of both valves')], 'a sm2'),
    T('Поправка на температуру', 'Temperature correction'),
    T('±0,1 бар на 1 °C. Приклад: 38 бар при 24 °C, через 22 год 22 °C → норма 38 − 0,2 = 37,8 бар. Нижче — шукати витік.',
      '±0.1 bar per 1 °C. Example: 38 bar at 24 °C, after 22 h at 22 °C → expected 38 − 0.2 = 37.8 bar. Lower means a leak.')))

# ================================================================ 27 Vacuum + charge
vs = [('Підключити насос', 'Connect the pump', 'через манометричний колектор до обох вентилів', 'via the manifold to both valves'),
      ('Досягти −1 бар', 'Reach −1 bar', 'вентилі ODU закриті', 'ODU valves closed'),
      ('Ще 2 години', '2 more hours', 'після досягнення −1 бар', 'after reaching −1 bar'),
      ('Зупинити і чекати 1 год', 'Stop and wait 1 h', 'тиск не повинен зрости', 'pressure must not rise')]
S('%s%s<div class="steps a">%s</div><div class="grid g2 a" style="gap:30px;margin-top:34px"><div class="card"><h3>%s</h3><p>%s</p></div><div class="card"><h3>%s</h3><p>%s</p></div></div>' % (
    st('work'), h2('Вакуумування і дозаправка', 'Evacuation and additional charge'),
    ''.join('<div class="stp" style="animation-delay:%.2fs"><em>%d</em><h3>%s</h3><p>%s</p></div>' % (0.3 + i * 0.25, i + 1, T(a, b), T(c, d)) for i, (a, b, c, d) in enumerate(vs)),
    T('Вакуумний насос', 'Vacuum pump'), T('2-ступеневий, продуктивність понад 4 л/с, точність 0,02 мм рт. ст. Мета — видалити вологу і неконденсовані гази.',
                                           '2-stage, over 4 l/s, 0.02 mmHg accuracy. The goal is to remove moisture and non-condensable gases.'),
    T('Дозаправка R32', 'Additional R32 charge'), T('Кількість — зі звіту Selecta за фактичною довжиною рідинної труби. Довжину фіксують під час монтажу і записують на табличці блока.',
                                                  'The amount comes from the Selecta report based on the actual liquid pipe length. Record the length during installation and write it on the unit label.')), 'big')

# ================================================================ 28 Electrical protection
S('%s%s%s<div class="grid g2 a" style="gap:30px;margin-top:26px"><div class="card sm"><p>%s</p></div><div class="card sm"><p>%s</p></div></div>' % (
    st('el'), h2('Живлення і захист', 'Power supply and protection'),
    table([('Модель, кВт', 'Model, kW'), ('Живлення', 'Supply'), ('MCA, А', 'MCA, A'), ('Макс. запобіжник, А', 'Max fuse, A'), ('Кабель, мм²', 'Cable, mm²')],
          [['8', '220–240 В, 50 Гц', '21,3', '25', '2,5–6'], ['10', '220–240 В, 50 Гц', '29,0', '32', '4–10'], ['12', '220–240 В, 50 Гц', '35,0', '40', '6–16'],
           ['14', '220–240 В, 50 Гц', '40,0', '40', '6–16'], ['16', '220–240 В, 50 Гц', '40,0', '40', '6–16']], 'gl c'),
    T('Автомат і ПЗВ обирають за MCA (мінімальний струм кола). Перерізи — довідкові, остаточно за ПУЕ і довжиною лінії.',
      'The breaker and RCD are chosen by MCA (minimum circuit ampacity). Cable sizes are for reference; final sizing per local code and line length.'),
    T('Робочий діапазон напруги 198–264 В. Обладнання відповідає IEC 61000-3-12.', 'Operating voltage range 198–264 V. Equipment complies with IEC 61000-3-12.')), 'big')

# ================================================================ 29 Wiring & communication
S('%s%s<div class="split" style="grid-template-columns:.7fr 1.3fr;gap:40px">%s<div><div class="grid a" style="gap:16px">%s%s</div>%s</div></div>' % (
    st('el'), h2('Підключення кабелів і лінія зв’язку', 'Cable connection and communication line'),
    fig('wire', 'Клеми живлення L, N і сигнальні P, Q', 'Power terminals L, N and signal P, Q', h=700),
    fig('comm2', 'VRF: L1 + L2 + … + Ln ≤ 1200 м', 'VRF: L1 + L2 + … + Ln ≤ 1200 m', h=220),
    fig('comm1', 'Гідромодуль: L1 ≤ 1200 м', 'Hydraulic module: L1 ≤ 1200 m', h=220),
    '<div class="grid g3 a" style="gap:16px;margin-top:16px">%s</div>' % ''.join('<div class="k sm"><b>%s</b><span>%s</span></div>' % (a, T(b, c)) for a, b, c in [
        ('P · Q', 'шина зв’язку, 3-жильний екранований 0,75 мм²', 'bus, 3-core shielded 0.75 mm²'),
        ('120 Ω', 'резистор на P–Q останнього IDU', 'resistor on P–Q of the last IDU'),
        ('◎', 'магнітне кільце на сигнальний кабель', 'magnetic ring on the signal cable')])))

# ================================================================ 30 SW1 / SW2 / DIP
S('%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:40px"><div class="grid a" style="gap:18px">%s%s</div><div>%s%s</div></div>' % (
    st('com'), h2('Кнопки, DIP-перемикач і дисплей', 'Buttons, DIP switch and display'),
    fig('sw', 'SW1 — пробний пуск, SW2 — перевірка', 'SW1 test run, SW2 check', h=300),
    fig('dip', 'S2: вибір пріоритету режиму', 'S2: mode priority selection', h=420),
    table([('Елемент', 'Item'), ('Функція', 'Function')],
          [['SW1', ('Пробний пуск / примусове охолодження: натиснути — увімкнути, ще раз — вийти', 'Test run / forced cooling: press to start, again to exit')],
           ['SW2', ('Перегляд параметрів системи по кроках на дисплеї', 'Step through system parameters on the display')],
           ['S2', ('Пріоритет: авто, охолодження, опалення, VIP, перший увімкнений (заводськ.)', 'Priority: auto, cooling, heating, VIP, first-on (default)')]], 'gl'),
    ul([('Черговий режим: кількість IDU на зв’язку', 'Standby: number of IDUs online'),
        ('Робота: частота компресора', 'Operation: compressor frequency'),
        ('Аварія: код помилки або захисту', 'Fault: error or protection code')], 'a sm2')))

# ================================================================ 31 Forced cooling parameters
S('%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:40px">%s<div>%s%s</div></div>' % (
    st('com'), h2('Перевірка в режимі примусового охолодження', 'Checking in forced cooling mode'),
    table([('Крок SW2', 'SW2 step'), ('Параметр', 'Parameter')],
          [['----', ('Режим роботи', 'Operating mode')], ['0', ('Швидкість вентилятора', 'Fan speed')], ['1', ('Сумарна потреба IDU, HP', 'Total IDU demand, HP')],
           ['3', ('T3 — температура конденсатора', 'T3 condenser temperature')], ['4', ('T4 — температура зовнішнього повітря', 'T4 outdoor air temperature')],
           ['5', ('T5 — температура нагнітання', 'T5 discharge temperature')], ['7', ('TL — труба охолодження холодоагентом', 'TL refrigerant cooling tube')],
           ['8', ('Відкриття ЕРВ', 'EEV opening')], ['9', ('Струм входу, струм компресора, напруга', 'Input current, compressor current, voltage')]], 'gl c sm'),
    '<div class="disp a"><b>8.8.8</b><span>%s</span></div>' % T('Дисплей на платі ODU', 'Display on the ODU board'),
    ul([('Запишіть параметри у звіт: це база для діагностики', 'Record the parameters in the report: they are the baseline for diagnostics'),
        ('Порівнюйте T5 і струм з нормою для поточної T4', 'Compare T5 and current with normal values for the current T4'),
        ('Відхилення — привід шукати нестачу R32 або засмічення', 'Deviations suggest R32 shortage or blockage')], 'a sm2')), 'big')

# ================================================================ 32 Heating commissioning
hs = [('Живлення ODU за 12 год', 'Power ODU 12 h ahead', 'Підігрівач картера прогріває оливу компресора', 'The crankcase heater warms the compressor oil'),
      ('Унікальні адреси', 'Unique addresses', 'S1-2 OFF — автоадресація (заводськ.), ON — очищення адрес', 'S1-2 OFF auto addressing (default), ON clears addresses'),
      ('Зв’язок ODU–IDU', 'ODU–IDU communication', 'Кількість IDU на дисплеї = кількості змонтованих', 'IDUs on the display = IDUs installed'),
      ('Усі IDU на обігрів', 'All IDUs on heating', '30 °C, висока швидкість, вручну', '30 °C, high fan, manually'),
      ('1 година', '1 hour', 'Система виходить на стабільний режим', 'The system reaches steady state'),
      ('Параметри і звіт', 'Parameters and report', 'Записати дані, відхилення — у звіт для сервісу', 'Record data; report deviations to service')]
S('%s%s<div class="tl a">%s</div>%s' % (st('com'), h2('Пуск у режимі опалення', 'Start-up in heating mode'),
    ''.join('<div class="tp%s" style="animation-delay:%.2fs"><b>%d</b><span>%s</span><p class="tpp">%s</p></div>' % (' new' if i == 0 else '', 0.3 + i * 0.25, i + 1, T(a, b), T(c, d)) for i, (a, b, c, d) in enumerate(hs)), '<div class="grid g3 a" style="gap:26px;margin-top:70px">%s</div>' % ''.join('<div class="k"><b>%s</b><span>%s</span></div>' % (U(a), T(b, c)) for a, b, c in [
        ('12 год', 'прогрів картера перед першим пуском', 'crankcase heating before first start'), ('30 °C', 'уставка на всіх IDU, висока швидкість', 'set point on all IDUs, high fan'),
        ('1 год', 'роботи до запису параметрів', 'of running before recording parameters')])), 'hc')

# ================================================================ 33 Checklist
chk = [('Блок закріплений, без шуму і вібрацій', 'Unit secured, no noise or vibration'), ('Проводка за схемою, заземлення', 'Wiring per diagram, grounding'),
       ('Мегаомметр 500 В: ізоляція ≥ 2 МΩ', '500 V megger: insulation ≥ 2 MΩ'), ('Автомати й запобіжники за таблицею', 'Breakers and fuses per table'),
       ('Діаметри й ізоляція труб відповідають проєкту', 'Pipe sizes and insulation match the design'), ('Запірні вентилі повністю відкриті', 'Stop valves fully open'),
       ('Немає пошкоджень і витоків холодоагенту', 'No damage, no refrigerant leaks'), ('Немає витоку оливи', 'No oil leaks'),
       ('Вхід і вихід повітря вільні', 'Air inlet and outlet clear'), ('Дозаправка внесена на табличку', 'Additional charge written on the label'),
       ('Дата монтажу й налаштування записані', 'Installation date and settings recorded'), ('Звіт про введення заповнений', 'Commissioning report filled in')]
S('%s%s<div class="chk a">%s</div>%s' % (st('com'), h2('Чек-лист перед здачею', 'Hand-over checklist'),
    ''.join('<div class="ck" style="animation-delay:%.2fs"><i>✓</i>%s</div>' % (0.3 + i * 0.1, T(u, e)) for i, (u, e) in enumerate(chk)),
    note('Мегаомметр — тільки на силові клеми. Лінію зв’язку P–Q мегаомметром не перевіряють.',
         'Use the megger on power terminals only. Never test the P–Q communication line with a megger.')))

# ================================================================ 34 Takeaways
take = [('ATOM T: 8–16 кВт, 220 В, R32. Гідромодуль — тільки з ODU від 12 кВт, DHW Kit — тільки разом з VRF IDU, є AHU Kit.', 'ATOM T: 8–16 kW, 220 V, R32. Hydraulic module only with 12 kW+ ODUs, DHW Kit only with VRF IDUs, AHU Kit supported.'),
        ('Траса до 100 м (14/16 кВт), від першого рефнету ≤ 20 м, перепад ODU вище до 30 м.', 'Piping up to 100 m (14/16 kW), ≤ 20 m after the first joint, ODU above up to 30 m.'),
        ('Один рефнет на всю серію — FQZHN-01D, правило 500 мм.', 'One branch joint for the whole range: FQZHN-01D, 500 mm rule.'),
        ('Пайка з азотом 0,02–0,03 МПа, продувка 0,5 МПа.', 'Brazing with nitrogen at 0.02–0.03 MPa, purging at 0.5 MPa.'),
        ('Опресування 3 → 15 → 40 бар, 24 год, поправка 0,1 бар/°C.', 'Pressure test 3 → 15 → 40 bar, 24 h, 0.1 bar/°C correction.'),
        ('Вакуум −1 бар + 2 год, витримка 1 год; живлення ODU за 12 год до пуску.', 'Vacuum −1 bar + 2 h, hold 1 h; power the ODU 12 h before start-up.')]
S('%s%s<div class="tk a">%s</div>' % (tag('Висновки', 'Conclusions'), h2('Ключові висновки', 'Key takeaways'),
    ''.join('<div class="ti"><em>%d</em><p>%s</p></div>' % (i + 1, T(u, e)) for i, (u, e) in enumerate(take))))

# ================================================================ 35 Q&A
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('30 хвилин', '30 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім короткий тест на 12 запитань.', 'First your questions, then a short 12-question test.')), 'divider')

# ================================================================ 36 Thanks
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:60px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('Інструкції з монтажу, звіт про введення в експлуатацію і розрахунок у Selecta — у вашого менеджера Ромстал.',
                                  'Installation manuals, the commissioning report and Selecta calculations are available from your Romstal manager.'), LOGO), 'divider')

CSS = ''.join(open(os.path.join(HERE, f)).read() for f in ('deck.css', 'lesson0.css', 'lesson3.css'))
JS = open(os.path.join(HERE, 'deck.js')).read().replace(
    '<span class="l-uk">Урок 0 · Що таке VRF-система</span><span class="l-en">Lesson 0 · What is a VRF system</span>',
    '<span class="l-uk">Урок 3 · ATOM T: монтаж і пусконалагодження</span><span class="l-en">Lesson 3 · ATOM T: installation and commissioning</span>')
JS = JS.replace("var s=document.getElementById('anim-'+(lang==='en'?'en':'uk'));var sc=document.createElement('script');sc.text=s.textContent;document.body.appendChild(sc);", '')
assert 'Урок 3' in JS and 'anim-' not in JS
html = '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Урок 3. Midea ATOM T: монтаж і пусконалагодження</title>
<style>%s</style><style>%s</style></head><body>
<div id="stage">%s</div>
<div id="ui"><button id="lang" type="button" title="UA / EN"><span class="l-uk">UA · <b>EN</b></span><span class="l-en"><b>UA</b> · EN</span></button></div>
<div id="nav"><button id="prev" type="button" aria-label="Back">&#9664;</button><input id="seek" type="range" min="1" value="1" aria-label="Slide"><span id="pg"></span><button id="next" type="button" aria-label="Next">&#9654;</button></div><div id="progress"></div><div id="counter"></div>
<script>var LOGO="%s";</script>
<script>%s</script>
</body></html>''' % (FONT, CSS, '\n'.join(slides), LOGO, JS)
open(OUT, 'w').write(html)
print('slides', len(slides), 'bytes', len(html))
