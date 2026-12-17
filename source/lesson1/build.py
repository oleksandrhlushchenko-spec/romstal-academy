import base64, os, sys

SITE = '/home/claude/site/'
OUT = sys.argv[1]

def b64(path, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())

IMG = {n: b64(SITE + n + '.webp', 'image/webp') for n in ['v8pro', 'v8easy', 'atom', 'atom-hm', 'qnt-out', 'v8cas', 'v8duct', 'v8wall']}
IMG['city'] = b64(SITE + 'city.jpg', 'image/jpeg')
IMG['house'] = b64(SITE + 'house1.jpg', 'image/jpeg')
PH = {k: b64('/mnt/project-files/lesson1/src/photos/%s.jpg' % k, 'image/jpeg') for k in ['q1','q2','q3','q4','p1','p2','p3','e1','e2','e3','a1','a2','a3']}
IMG['v6r'] = b64('/mnt/project-files/lesson1/src/photos/v6r.webp', 'image/webp')
IMG['v9'] = b64('/mnt/project-files/lesson1/src/photos/v9.webp', 'image/webp')
LOGO = b64('/mnt/project-files/brand/romstal-logo.png', 'image/png')
FONT = open('/home/claude/fonts/montserrat-embed.css').read()
ANIM_UK = open(SITE + 'anim-tiles.js').read()
ANIM_EN = open(SITE + 'anim-tiles-en.js').read()


def T(uk, en):
    return '<span class="l-uk">%s</span><span class="l-en">%s</span>' % (uk, en)


def TS(uk, en):
    return '<tspan class="l-uk">%s</tspan><tspan class="l-en">%s</tspan>' % (uk, en)


def tag(uk, en, cls=''):
    return '<div class="a"><span class="tag %s">%s</span></div>' % (cls, T(uk, en))


def h2(uk, en):
    return '<h2 class="a">%s</h2>' % T(uk, en)


def badge(num, uk, en):
    return '<div class="bdg"><b>%s</b><small>%s</small></div>' % (num, T(uk, en))


def table(head, rows, cls=''):
    h = ''.join('<th>%s</th>' % (T(*c) if isinstance(c, tuple) else c) for c in head)
    body = ''
    for r in rows:
        body += '<tr>' + ''.join('<td>%s</td>' % (T(*c) if isinstance(c, tuple) else c) for c in r) + '</tr>'
    return '<table class="a %s"><tr>%s</tr>%s</table>' % (cls, h, body)


slides = []


def S(html, cls=''):
    slides.append('<section class="slide %s">%s</section>' % (cls, html))


# 1 Title
S('''
<div class="title-grid">
 <div>
  %s
  <h1 class="a" style="margin-top:60px">%s<br><span class="c">Midea VRF</span></h1>
  <p class="lead a" style="margin-top:36px">%s</p>
  <div class="grid g3 a" style="margin-top:70px">
   <div class="card"><h3>ATOM T</h3><p>%s</p></div>
   <div class="card"><h3>V8</h3><p>%s</p></div>
   <div class="card"><h3>Quantum</h3><p>%s</p></div>
  </div>
 </div>
 <div class="hero a"><img src="%s" alt="Midea V8"></div>
</div>''' % (tag('Урок 1 · Навчання Midea', 'Lesson 1 · Midea training', 'grad'),
             T('Огляд систем', 'Overview of'),
             T('Для проєктувальників: яку серію закладати в проєкт, від котеджу до бізнес-центру',
               'For design engineers: which series to specify, from a cottage to a business centre'),
             T('Mini VRF 7,2–15,5 кВт, 230 В, R32', 'Mini VRF 7.2–15.5 kW, 230 V, R32'),
             T('V8 PRO і EasyFit, 25–270 кВт', 'V8 PRO and EasyFit, 25–270 kW'),
             T('На базі EasyFit, 28–56 кВт, до 4 ВБ', 'EasyFit based, 28–56 kW, up to 4 IDUs'),
             IMG['v8pro']), 'title')

# 2 Plan
agenda = [
    ('3', 'Вступ', 'Introduction'), ('5', 'Quantum', 'Quantum'),
    ('7', 'Як працює VRF', 'How VRF works'), ('3', 'V6R і V9', 'V6R and V9'),
    ('3', 'Карта лінійки', 'Lineup map'), ('5', 'Внутрішні блоки і керування', 'Indoor units and controls'),
    ('8', 'ATOM T', 'ATOM T'), ('12', 'Технології Midea', 'Midea technologies'),
    ('12', 'V8 PRO і EasyFit', 'V8 PRO and EasyFit'), ('2', 'Як обрати серію', 'Choosing a series'),
]
ag = ''.join('<div class="ag"><em>%s\'</em>%s</div>' % (m, T(u, e)) if m else '<div></div>' for m, u, e in agenda)
S('%s%s<div class="agenda a">%s</div><div class="ag qa a" style="margin-top:26px;max-width:820px"><em>30\'</em>%s</div>' % (
    tag('План уроку · 1,5 год', 'Lesson plan · 1.5 h'), h2('Що розберемо сьогодні', 'What we will cover today'), ag,
    T('Запитання та тест', 'Q&A and test')))

# 3 VRF principle with animated schematic
S('''%s%s
<div class="split">
 <div>
  <p class="lead a">%s</p>
  <p class="lead a" style="margin-top:22px">%s</p>
  <div class="bdgs a">%s%s%s%s</div>
 </div>
 <svg class="a scheme" viewBox="0 0 900 560">
  <defs><linearGradient id="gp" x1="0" x2="1"><stop offset="0" stop-color="#31aee8"/><stop offset="1" stop-color="#5cc8ff"/></linearGradient></defs>
  <rect x="40" y="220" width="150" height="190" rx="14" fill="#fff"/><rect x="58" y="240" width="114" height="60" rx="6" fill="#d7e3ef"/>
  <circle cx="115" cy="350" r="34" fill="none" stroke="#9fb3c8" stroke-width="6"/><text x="115" y="450" class="sl">%s</text>
  <path class="pipe" d="M190 300 H330 V120 H820 M330 300 H820 M330 300 V480 H820 M520 120 V120 M520 300 V300"/>
  <path class="flow liq" d="M190 300 H330 V120 H820 M330 300 H820 M330 300 V480 H820"/>
  <g class="idu"><rect x="760" y="80" width="110" height="60" rx="10"/><rect x="760" y="270" width="110" height="60" rx="10"/><rect x="760" y="450" width="110" height="60" rx="10"/></g>
  <g class="idu"><rect x="560" y="80" width="110" height="60" rx="10"/><rect x="560" y="270" width="110" height="60" rx="10"/><rect x="560" y="450" width="110" height="60" rx="10"/></g>
  <circle cx="330" cy="300" r="12" class="ref"/><text x="346" y="284" class="sl" style="text-anchor:start">%s</text>
  <text x="715" y="40" class="sl">%s</text>
 </svg>
</div>''' % (tag('Основи', 'Basics'), h2('Як працює VRF', 'How VRF works'),
             T('VRF (Variable Refrigerant Flow) — один зовнішній блок і багато внутрішніх, з’єднаних однією фреоновою трасою. Кожен внутрішній блок має електронний клапан і сам дозує холодоагент під своє приміщення.',
               'VRF (Variable Refrigerant Flow) is one outdoor unit and many indoor units on a single refrigerant line. Each indoor unit has an electronic expansion valve and meters refrigerant for its own room.'),
             T('Інверторні компресори плавно змінюють продуктивність під сумарне навантаження: працює стільки, скільки потрібно зараз, без циклів увімкнення-вимкнення.',
               'Inverter compressors smoothly follow the total load: the system delivers exactly what is needed now, without on/off cycling.'),
             badge('64', 'вн. блоки', 'indoor units'), badge('−30°C', 'обігрів', 'heating'), badge('1100', 'м траси', 'm piping'), badge('R410A', 'V8', 'V8'),
             TS('Зовнішній блок', 'Outdoor unit'), TS('рефнет', 'branch joint'), TS('Внутрішні блоки', 'Indoor units')))

# 4 VRF vs others
S('%s%s%s' % (tag('Основи', 'Basics'), h2('VRF проти інших рішень', 'VRF vs other solutions'), table(
    ['', ('Спліти', 'Splits'), ('Мультиспліт', 'Multi-split'), ('Чилер + фанкойли', 'Chiller + fan coils'), '<span class="c">VRF</span>'],
    [[('Зовнішніх блоків на будівлю', 'Outdoor units per building'), ('Багато', 'Many'), ('Кілька', 'Several'), ('Один + техзона', 'One + plant room'), ('Мінімум, на даху чи балконі', 'Minimum, on roof or balcony')],
     [('Траси', 'Piping'), ('Пара на кожен блок', 'A pair per unit'), ('Пучок від блока', 'Bundle from unit'), ('Вода, насоси', 'Water, pumps'), ('Одна магістраль з рефнетами', 'One main line with branch joints')],
     [('Реакція на навантаження', 'Response to load'), ('Окремо', 'Per unit'), ('Обмежена', 'Limited'), ('Повільна (інерція води)', 'Slow (water inertia)'), ('Швидка, плавна', 'Fast, smooth')],
     [('Обслуговування', 'Maintenance'), ('Просте', 'Simple'), ('Просте', 'Simple'), ('Потрібен оператор', 'Needs an operator'), ('Без оператора', 'No operator')],
     [('Поетапний монтаж', 'Phased installation'), ('Так', 'Yes'), ('Ні', 'No'), ('Складно', 'Difficult'), ('Так, з розширенням', 'Yes, expandable')]], 'vs')))

# 5 Lineup map (log scale 5..300 kW)
import math
def pos(kw):
    return 100 * math.log(kw / 5) / math.log(300 / 5)
bars = [('ATOM T', 7.2, 15.5, '7,2–15,5', '#0aa5c9', 'Mini VRF, 230 В, R32', 'Mini VRF, 230 V, R32'),
        ('EasyFit V8', 25.2, 61.5, '25,2–61,5', '#3d7fd8', 'VRF, один модуль, 380 В', 'VRF, single module, 380 V'),
        ('Quantum', 28, 56, '28–56', '#8e4fb8', 'На базі EasyFit, до 4 канальних блоків', 'EasyFit based, up to 4 ducted units'),
        ('V8 PRO', 45, 270, '45–270', '#31aee8', 'VRF, каскад до 3 модулів', 'VRF, cascade of up to 3 modules'),
        ('V9', 25.2, 90, '25,2–90', '#2fb98a', 'VRF на R32, до 2 модулів', 'VRF on R32, up to 2 modules'),
        ('V6R', 22.4, 150, '22,4–150', '#e0703a', 'Рекуперація тепла, 3 труби', 'Heat recovery, 3-pipe')]
bh = ''
for i, (n, a, b, lab, col, u, e) in enumerate(bars):
    bh += '<div class="row"><div class="rl"><b>%s</b><small>%s</small></div><div class="track"><div class="rng" style="left:%.1f%%;--w:%.1f%%;background:%s;animation-delay:%.1fs"><span>%s %s</span></div></div></div>' % (
        n, T(u, e), pos(a), pos(b) - pos(a), col, 0.4 + i * 0.25, lab, T('кВт', 'kW'))
ticks = ''.join('<span style="left:%.1f%%">%s</span>' % (pos(k), k) for k in [5, 10, 20, 50, 100, 200, 300])
S('%s%s<div class="map a">%s<div class="row"><div class="rl"></div><div class="ticks">%s</div></div></div><p class="note a">%s</p>' % (
    tag('Лінійка Midea VRF', 'Midea VRF lineup'), h2('Карта лінійки: потужність, кВт', 'Lineup map: capacity, kW'), bh, ticks,
    T('Логарифмічна шкала. Потужність охолодження зовнішнього блока або системи. V9 і V6R детально — в уроках 5 і 6. Quantum побудований на зовнішньому блоці EasyFit, але з обмеженням до 4 внутрішніх блоків (високонапірні канальні MHG).',
      'Logarithmic scale. Cooling capacity of the outdoor unit or system. V9 and V6R are covered in detail in lessons 5 and 6. Quantum is built on the EasyFit outdoor unit, limited to 4 indoor units (MHG high static ducted).')))

# 6 ATOM T overview
S('''%s%s<div class="split r">
<div>
 <p class="lead a">%s</p>
 <div class="bdgs a">%s%s%s%s%s</div>
 %s
</div>
<div class="prod a"><img src="%s"></div></div>''' % (
    tag('ATOM T · Mini VRF', 'ATOM T · Mini VRF'), h2('ATOM T: VRF для квартири і будинку', 'ATOM T: VRF for flats and houses'),
    T('Однофазна mini VRF на R32. Один зовнішній блок — до 9 внутрішніх: касетних, канальних, настінних. Моделі 12 і 16 кВт працюють ще й з гідромодулем.',
      'Single-phase mini VRF on R32. One outdoor unit serves up to 9 indoor units: cassette, ducted, wall. The 12 and 16 kW models also work with a hydronic module.'),
    badge('7,2–15,5', 'кВт', 'kW'), badge('до 9', 'вн. блоків', 'indoor units'), badge('230 В', '1 фаза', 'single phase'), badge('R32', 'холодоагент', 'refrigerant'), badge('−20°C', 'обігрів', 'heating'),
    table([('Модель', 'Model'), '8', '10', '12', '16'],
          [[('Охол. / обігрів, кВт', 'Cool / heat, kW'), '7,2 / 7,2', '9,0 / 9,0', '12,3 / 12,3', '15,5 / 15,5'],
           [('SEER / SCOP', 'SEER / SCOP'), '5,7 / 4,0', '5,7 / 3,95', '7,5 / 4,4', '6,6 / 4,4'],
           [('Макс. вн. блоків', 'Max indoor units'), '4', '6', '7', '9'],
           [('Ш × В × Г, мм', 'W × H × D, mm'), '910×712×426', '910×712×426', '950×840×440', '950×840×440']], 'sm'),
    IMG['atom']))

# 7 ATOM T system & hydronic module
S('''%s%s<div class="split r">
<div class="grid g2 a" style="margin-top:20px">
 <div class="card"><h3>%s</h3><ul><li>%s</li><li>%s</li><li>%s</li></ul></div>
 <div class="card"><h3>%s</h3><ul><li>%s</li><li>%s</li><li>%s</li></ul></div>
 <div class="card"><h3>%s</h3><ul><li>%s</li><li>%s</li></ul></div>
 <div class="card"><h3>%s</h3><ul><li>%s</li><li>%s</li></ul></div>
</div>
<div class="prod a" style="max-height:640px"><img src="%s" style="max-height:620px"></div></div>''' % (
    tag('ATOM T · Склад системи', 'ATOM T · System'), h2('Повітря і вода від одного блока', 'Air and water from one unit'),
    T('Внутрішні блоки V8 Atom (At)', 'V8 Atom (At) indoor units'), T('Касетні, канальні, настінні', 'Cassette, ducted, wall'),
    T('Тільки з позначкою (At)', 'Only units marked (At)'), T('50–130 % від ЗБ', '50–130 % of ODU'),
    T('Гідромодуль SMK-D160N8(At)', 'SMK-D160N8(At) hydronic module'), T('Лише з ATOM T 12 і 16 кВт, один на систему', 'Only with ATOM T 12 and 16 kW, one per system'),
    T('Вода 25–60 °C: тепла підлога, радіатори, ГВП', 'Water 25–60 °C: underfloor, radiators, DHW'), T('З гідромодулем 50–100 %', 'With hydronic module 50–100 %'),
    T('Тепло при воді 35 °C', 'Heating at 35 °C water'), T('12,3 кВт / COP 3,9 (ATOM T 12)', '12.3 kW / COP 3.9 (ATOM T 12)'), T('15,5 кВт / COP 4,0 (ATOM T 16)', '15.5 kW / COP 4.0 (ATOM T 16)'),
    T('Монтаж', 'Installation'), T('Рефнет-колектори DXFQT на 2–6 контурів', 'DXFQT header joints, 2–6 circuits'), T('Насос 9 м і бак 8 л уже вбудовані', '9 m pump and 8 l tank built in'),
    IMG['atom-hm']))

# 8 ATOM T piping
S('%s%s%s<p class="note a">%s</p>' % (tag('ATOM T · Проєктування', 'ATOM T · Design'), h2('Допустимі довжини трас і перепади, м', 'Allowable pipe lengths and height differences, m'),
    table([('Модель', 'Model'), '8 кВт', '10 кВт', '12 кВт', '16 кВт'],
          [[('Загальна довжина трас', 'Total piping length'), '60', '80', '80', '100'],
           [('До найвіддаленішого: факт. / екв.', 'To farthest unit: actual / equiv.'), '35 / 40', '35 / 40', '35 / 40', '45 / 50'],
           [('Від першого рефнета', 'From first branch'), '20', '20', '20', '20'],
           [('Перепад: ЗБ вище / нижче', 'Height: ODU above / below'), '10 / 10', '20 / 10', '20 / 10', '30 / 20'],
           [('Між внутрішніми блоками', 'Between indoor units'), '10', '10', '10', '10'],
           [('Від рефнета до гідромодуля', 'Branch to hydronic module'), '—', '—', '5', '5']]),
    T('Труби рідина / газ для всіх моделей: 9,52 / 15,9 мм. Обігрів від −20 °C; охолодження до +55 °C для 12 і 16 кВт, до +46 °C для 8 і 10 кВт.',
      'Liquid / gas pipes for all models: 9.52 / 15.9 mm. Heating from −20 °C; cooling up to +55 °C for 12 and 16 kW, up to +46 °C for 8 and 10 kW.')))

# 9 V8 PRO
S('''%s%s<div class="split r">
<div>
 <p class="lead a">%s</p>
 <div class="bdgs a">%s%s%s%s%s</div>
 %s
</div>
<div class="prod a"><img src="%s"></div></div>''' % (
    tag('V8 PRO · Модульні', 'V8 PRO · Modular'), h2('V8 PRO: офіси, готелі, ТРЦ', 'V8 PRO: offices, hotels, malls'),
    T('Модуль 45–90 кВт, два або три модулі — одна система до 270 кВт. До 53 внутрішніх блоків на модуль, до 64 на каскад.',
      'Module 45–90 kW; two or three modules form one system up to 270 kW. Up to 53 indoor units per module, 64 per cascade.'),
    badge('270', 'кВт макс.', 'kW max'), badge('64', 'вн. блоки', 'indoor units'), badge('−30°C', 'обігрів', 'heating'), badge('+55°C', 'охолодж.', 'cooling'), badge('6,83', 'SEER', 'SEER'),
    table([('Модуль, кВт', 'Module, kW'), '45', '56', '67', '85', '90'],
          [[('EER / COP', 'EER / COP'), '2,45 / 3,53', '2,54 / 3,56', '2,14 / 3,50', '2,25 / 3,39', '2,05 / 3,24'],
           [('Обігрів макс., кВт', 'Max heating, kW'), '50', '63', '75', '95', '100'],
           [('SEER / SCOP', 'SEER / SCOP'), '6,83 / 4,27', '6,63 / 4,20', '6,14 / 4,32', '5,93 / 4,20', '5,78 / 4,20'],
           [('Макс. вн. блоків', 'Max indoor units'), '26', '33', '39', '50', '53'],
           [('Рідина / газ, мм', 'Liquid / gas, mm'), '15,9 / 28,6', '15,9 / 28,6', '15,9 / 28,6', '22,2 / 34,9', '22,2 / 34,9'],
           [('Ш, мм / маса, кг', 'W, mm / mass, kg'), '940 / 215', '1340 / 295', '1340 / 315', '1880 / 396', '1880 / 396']], 'sm'),
    IMG['v8pro']))

# 10 V8 PRO cascades
S('%s%s%s<p class="note a">%s</p>' % (tag('V8 PRO · Каскади', 'V8 PRO · Cascades'), h2('Каскад до трьох модулів', 'Cascade of up to three modules'),
    table([('Система, кВт', 'System, kW'), ('Модулі, кВт', 'Modules, kW'), ('Макс. вн. блоків', 'Max indoor units'), ('Рефнет ЗБ', 'ODU branch joint')],
          [['101', '56 + 45', '59', 'FQZHW-02N1E'], ['146', '90 + 56', '64', 'FQZHW-02N1E'], ['180', '90 + 90', '64', 'FQZHW-02N1G'],
           ['202', '90 + 67 + 45', '64', 'FQZHW-03N1E'], ['236', '90 + 90 + 56', '64', 'FQZHW-03N1E'], ['270', '90 + 90 + 90', '64', 'FQZHW-03N1E']]),
    T('Комбінації рекомендовані Midea (EDB V8 PRO, табл. 1-3.1). Найбільший модуль ставлять на перший рефнет і призначають ведучим; траса від кожного модуля до рефнета до 10 м.',
      'Combinations recommended by Midea (EDB V8 PRO, table 1-3.1). The largest module goes on the first branch and is the master; pipe from each module to the joint is up to 10 m.')))

# 11 EasyFit
S('''%s%s<div class="split r">
<div>
 <p class="lead a">%s</p>
 <div class="bdgs a">%s%s%s%s%s</div>
 %s
</div>
<div class="prod a"><img src="%s"></div></div>''' % (
    tag('EasyFit V8 · Індивідуальні', 'EasyFit V8 · Individual'), h2('EasyFit V8: компактний VRF', 'EasyFit V8: compact VRF'),
    T('25,2–61,5 кВт для офісів, магазинів, ресторанів і котеджів. Глибина 580 мм: блок стає на балкон, вузький дах чи біля стіни. Кожен блок — окрема система, без каскаду.',
      '25.2–61.5 kW for offices, shops, restaurants and cottages. 580 mm deep: fits a balcony, narrow roof or wall side. Each unit is a separate system, no cascading.'),
    badge('580', 'мм глиб.', 'mm deep'), badge('36', 'вн. блоки', 'indoor units'), badge('560', 'м траси', 'm piping'), badge('80 Па', 'на замовл.', 'on request'), badge('7,25', 'SEER', 'SEER'),
    table([('Модель, кВт', 'Model, kW'), '25,2', '33,5', '45', '50', '61,5'],
          [[('EER / COP', 'EER / COP'), '3,30 / 4,10', '2,90 / 3,68', '2,82 / 3,68', '2,57 / 3,65', '2,00 / 3,46'],
           [('SEER / SCOP', 'SEER / SCOP'), '7,25 / 4,15', '6,91 / 4,11', '6,77 / 4,23', '6,47 / 4,17', '6,15 / 4,00'],
           [('Макс. вн. блоків', 'Max indoor units'), '13', '19', '26', '29', '36'],
           [('Рідина / газ, мм', 'Liquid / gas, mm'), '12,7 / 25,4', '12,7 / 25,4', '15,9 / 28,6', '15,9 / 28,6', '15,9 / 28,6'],
           [('Шум, дБ(А) / маса, кг', 'Noise, dB(A) / kg'), '56 / 182', '58 / 185', '60 / 214', '61 / 214', '62 / 234']], 'sm'),
    IMG['v8easy']))

# 12 Pipe limits PRO vs EasyFit
S('%s%s%s<p class="note a">%s</p>' % (tag('V8 · Проєктування', 'V8 · Design'), h2('Допустимі довжини трас і перепади, м', 'Allowable pipe lengths and height differences, m'),
    table([('Параметр', 'Parameter'), 'V8 PRO', 'EasyFit V8'],
          [[('Загальна довжина трубопроводів', 'Total piping length'), '1100', '560'],
           [('До найвіддаленішого блока, факт. / екв.', 'To farthest unit, actual / equiv.'), '220 / 260', '150 / 175'],
           [('Від першого рефнета до найвіддаленішого', 'First branch to farthest unit'), ('40 (до 120*)', '40 (up to 120*)'), ('40 (до 90*)', '40 (up to 90*)')],
           [('Перепад ЗБ — ВБ', 'Height ODU — IDU'), '110', '50 / 40**'],
           [('Перепад між ВБ', 'Height between IDUs'), '40', '30'],
           [('Від ЗБ до рефнета ЗБ', 'ODU to ODU branch joint'), '10', '—']]),
    T('* Якщо кожна гілка до ВБ ≤ 40 м, різниця довжин від першого рефнета до найближчого і найдальшого блока ≤ 40 м, а основні труби збільшені на типорозмір. ** ЗБ вище / нижче; якщо ЗБ вище більш ніж на 20 м — маслопідйомна петля на газовій трубі кожні 10 м.',
      '* If each branch to an IDU ≤ 40 m, the length difference from the first branch to the nearest and farthest unit ≤ 40 m, and main pipes are upsized one step. ** ODU above / below; if the ODU is more than 20 m above, add an oil trap on the gas pipe every 10 m.')))

# 13 Quantum
S('''%s%s<div class="split r">
<div>
 <p class="lead a">%s</p>
 <div class="bdgs a">%s%s%s%s%s</div>
 %s
</div>
<div class="prod a"><img src="%s"></div></div>''' % (
    tag('Quantum · На базі EasyFit', 'Quantum · EasyFit based'), h2('Quantum: EasyFit для великих приміщень', 'Quantum: EasyFit for large spaces'),
    T('Той самий EasyFit, але до 4 внутрішніх блоків: високонапірні канальні MHG, 28–56 кВт, R410A. Для промислові об’єкти, виробничі цехи, склади, а також магазини і ресторани.',
      'The same EasyFit, but with up to 4 indoor units: MHG high static ducted, 28–56 kW, R410A. For industrial sites, production halls, warehouses, as well as shops and restaurants.'),
    badge('28–56', 'кВт', 'kW'), badge('до 4', 'вн. блоки', 'indoor units'), badge('400 Па', 'тиск', 'static'), badge('8400', 'м³/год', 'm³/h'), badge('−30°C', '40–56 кВт', '40–56 kW'),
    table([('Модель, кВт', 'Model, kW'), '28', '33,5', '40', '56'],
          [[('Зовнішній блок', 'Outdoor unit'), 'MOUG-96', 'MOUG-120', 'MOUG-140', 'MOUG-192'],
           [('SEER / SCOP', 'SEER / SCOP'), '6,35 / 4,56', '6,42 / 3,96', '6,65 / 4,15', '6,30 / 4,07'],
           [('Обігрів до', 'Heating down to'), '−20 °C', '−20 °C', '−30 °C', '−30 °C'],
           [('Канальний блок', 'Ducted unit'), 'MHG-96', 'MHG-120', 'MHG-140', 'MHG-192'],
           [('Витрата, м³/год / тиск, Па', 'Airflow, m³/h / ESP, Pa'), '4700 / 200', '4700 / 200', '7500 / 300', '8400 / 300'],
           [('Рідина / газ, мм', 'Liquid / gas, mm'), '12,7 / 22,2', '12,7 / 22,2', '12,7 / 25,4', '15,9 / 28,6']], 'sm'),
    IMG['qnt-out']))

# 13b V9 and V6R
def xcard(img, name, sub_u, sub_e, badges, items, ref_u, ref_e):
    li = ''.join('<li>%s</li>' % T(a, b) for a, b in items)
    return '<div class="card xc"><div class="xh"><img src="%s"><div><h3>%s</h3><p class="pw">%s</p><div class="bdgs sm">%s</div></div></div><ul>%s</ul><p class="xref">%s</p></div>' % (
        img, name, T(sub_u, sub_e), badges, li, T(ref_u, ref_e))
S('%s%s<div class="grid g2 a" style="gap:34px">%s%s</div>' % (
    tag('Також у лінійці Midea', 'Also in the Midea lineup'), h2('V9 і V6R: нове покоління і рекуперація тепла', 'V9 and V6R: new generation and heat recovery'),
    xcard(IMG['v9'], 'Midea V9', 'Нове покоління VRF на R32', 'New-generation VRF on R32',
          badge('R32', 'GWP 675', 'GWP 675') + badge('25–90', 'кВт', 'kW') + badge('53', 'вн. блоки', 'indoor units') + badge('8,58', 'SEER макс.', 'SEER max'),
          [('Модулі 8–16 HP, комбінація з двох до 32 HP', '8–16 HP modules, two combined up to 32 HP'),
           ('Траси до 1200 м, до найдальшого ВБ 220 м, перепад 110 м', 'Piping up to 1200 m, farthest IDU 220 m, height 110 m'),
           ('Охолодження −15…+55 °C, обігрів до −30 °C', 'Cooling −15…+55 °C, heating down to −30 °C'),
           ('R32 (A2L): SV-бокси відсікають витік, заправка обмежена площею приміщень', 'R32 (A2L): SV boxes isolate a leak, charge limited by room area')],
          'Детально — урок 5. Дані: Midea V9 Engineering Data Book (EU, R32, 2026).', 'In detail — lesson 5. Data: Midea V9 Engineering Data Book (EU, R32, 2026).'),
    xcard(IMG['v6r'], 'Midea V6R', 'Тритрубна VRF з рекуперацією тепла', '3-pipe heat recovery VRF',
          badge('3', 'труби', 'pipes') + badge(T('до 150', '≤150'), 'кВт', 'kW') + badge('64', 'вн. блоки', 'indoor units') + badge('7,8', 'EER одночасно', 'simult. EER'),
          [('Одні приміщення охолоджуються, інші одночасно гріються', 'Some rooms cool while others heat at the same time'),
           ('Модулі 8–18 HP (22,4–50 кВт), до 3 модулів у системі', '8–18 HP modules (22.4–50 kW), up to 3 per system'),
           ('MS-блоки перемикають режим кожного ВБ', 'MS boxes switch the mode of each IDU'),
           ('Траси до 1000 м, перепад ЗБ–ВБ 110 м; ГВП до 80 °C через гідромодуль', 'Piping up to 1000 m, ODU–IDU height 110 m; DHW up to 80 °C via hydro module')],
          'Детально — урок 6. Дані: Midea V6R Engineering Data Book (EU, 2022).', 'In detail — lesson 6. Data: Midea V6R Engineering Data Book (EU, 2022).')))

# 14 Indoor units
S('''%s%s<div class="grid g3 a">
<div class="card iu"><img src="%s"><h3>%s</h3><ul><li>%s</li><li>%s</li><li>%s</li></ul></div>
<div class="card iu"><img src="%s"><h3>%s</h3><ul><li>%s</li><li>%s</li><li>%s</li></ul></div>
<div class="card iu"><img src="%s"><h3>%s</h3><ul><li>%s</li><li>%s</li><li>%s</li></ul></div>
</div><p class="note a">%s</p>''' % (
    tag('Внутрішні блоки V8', 'V8 indoor units'), h2('Внутрішні блоки: три базові типи', 'Indoor units: three core types'),
    IMG['v8cas'], T('Касетні 4-потокові', '4-way cassettes'), T('Компактні 5,6–6,3 кВт, панель 620×620', 'Compact 5.6–6.3 kW, 620×620 panel'),
    T('Повнорозмірні 7,1–14 кВт, панель 950×950', 'Full size 7.1–14 kW, 950×950 panel'), T('Подача на 360°, без протягів', '360° airflow, no drafts'),
    IMG['v8duct'], T('Канальні середньонапірні', 'Medium static ducted'), T('5,6–16 кВт, висота 245 мм', '5.6–16 kW, 245 mm high'),
    T('Тиск 10–160 Па під мережу повітропроводів', '10–160 Pa ESP for any duct network'), T('Від 25 дБ(А) на мін. швидкості', 'From 25 dB(A) at min speed'),
    IMG['v8wall'], T('Настінні', 'Wall-mounted'), T('2,2–7,1 кВт, шість типорозмірів', '2.2–7.1 kW, six sizes'),
    T('Від 27 дБ(А): спальні, кабінети, номери', 'From 27 dB(A): bedrooms, studies, hotel rooms'), T('Не потрібна підвісна стеля', 'No suspended ceiling needed'),
    T('У кожному блоці: DC-двигун вентилятора на 7 швидкостей і власний електронний розширювальний клапан. Живлення 220–240 В.',
      'Every unit has a 7-speed DC fan motor and its own electronic expansion valve. Power supply 220–240 V.')))

# 15 Controls and branch joints
S('''%s%s<div class="split">
<div class="grid a" style="margin-top:10px">
 <div class="card"><h3>%s</h3><p>%s</p></div>
 <div class="card"><h3>%s</h3><p>%s</p></div>
</div>
<div>%s<p class="note a">%s</p></div></div>''' % (
    tag('Керування і рефнети', 'Controls and branch joints'), h2('Керування і розгалуження', 'Controls and branching'),
    T('Пульт RM23A', 'RM23A remote'), T('Інфрачервоний. Режими, температура, 7 швидкостей, жалюзі, таймер, нічний і тихий режими; налаштування адреси і параметрів блока.',
                                          'Infrared. Modes, temperature, 7 fan speeds, louvres, timer, night and quiet modes; unit address and parameter setup.'),
    T('Дротовий пульт WDC3-86T', 'WDC3-86T wired controller'), T('Сенсорний, у коробку 86×86, кабель до 200 м. Тижневий розклад, журнал аварій, група до 16 блоків, застосунок MSmartHome.',
                                                                  'Touch, 86×86 box, cable up to 200 m. Weekly schedule, fault log, group of up to 16 units, MSmartHome app.'),
    table([('Рефнет', 'Branch joint'), ('Потужність після, кВт', 'Capacity after, kW')],
          [['FQZHN-01D', ('до 22,4', 'up to 22.4')], ['FQZHN-02D', '22,4–33'], ['FQZHN-03D', '33–104'], ['FQZHN-04D', '104–154']], 'sm'),
    T('Рефнет підбирають за сумарною потужністю блоків після нього. Для каскаду V8 PRO обов’язковий рефнет зовнішніх блоків FQZHW.',
      'A branch joint is sized by the total capacity of units downstream. A V8 PRO cascade requires an FQZHW outdoor branch joint.')))

# 16 Section divider
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('Частина 2', 'Part 2', 'grad'), T('Технології <span class="c">Midea VRF</span>', '<span class="c">Midea VRF</span> technologies'),
    T('Як це працює всередині: анімовані схеми', 'How it works inside: animated diagrams')), 'divider')

# Tech slides
TECH = [
    ('inv', 'V8 · ATOM T · Quantum', 'DC Inverter: потужність під навантаження', 'DC Inverter: capacity follows the load'),
    ('evi', 'V8 PRO · EasyFit · Quantum', 'Впорскування пари (EVI): тепло в мороз', 'Vapour injection (EVI): heat in frost'),
    ('rng', 'V8 PRO · EasyFit · Quantum', 'Робочий діапазон −30…+55 °C', 'Operating range −30…+55 °C'),
    ('mx', 'V8 PRO', '+11–13 %: запас тепла в мороз', '+11–13 %: heating reserve in frost'),
    ('hl', 'V8', 'HyperLink: будь-яка топологія зв’язку', 'HyperLink: any wiring topology'),
    ('adr', 'V8', 'Автоадресація внутрішніх блоків', 'Automatic addressing of indoor units'),
    ('vs', 'V8', 'Віртуальні датчики: без зупинки', 'Virtual sensors: no shutdown'),
    ('cas', 'V8 PRO', 'Каскад до 3 модулів, до 270 кВт', 'Cascade of up to 3 modules, up to 270 kW'),
    ('pipe', 'V8 PRO', 'Траси до 1100 м, перепад до 110 м', 'Piping up to 1100 m, height up to 110 m'),
    ('esp', 'V8 PRO · EasyFit', 'Тиск вентилятора ЗБ до 120 Па', 'Outdoor fan static pressure up to 120 Pa'),
    ('cref', 'V8 · ATOM T', 'Коефіцієнт комбінації 50–130 %', 'Combination ratio 50–130 %'),
    ('hmat', 'ATOM T', 'Гідромодуль: повітря і вода', 'Hydronic module: air and water'),
    ('qp', 'Quantum', 'До 400 Па: довгі повітропроводи', 'Up to 400 Pa: long duct runs'),
    ('qf', 'Quantum', 'Постійна витрата повітря', 'Constant airflow'),
]
for k, tg, u, e in TECH:
    S('%s%s<div class="ascheme a" data-anim-inline="%s"></div>' % (tag(tg, tg), h2(u, e), k), 'tech')

def appcard(name, big, s1, s2, uk, en, items):
    li = ''.join('<li>%s</li>' % T(a, b) for a, b in items)
    return '<div class="apc"><div class="ph big" style="background-image:url(%s)"></div><div class="ph2"><div class="ph" style="background-image:url(%s)"></div><div class="ph" style="background-image:url(%s)"></div></div><h3>%s</h3><p class="pw">%s</p><ul>%s</ul></div>' % (PH[big], PH[s1], PH[s2], name, T(uk, en), li)

S('%s%s<div class="grid g3 a apps">%s%s%s</div>' % (tag('Застосування', 'Applications'), h2('Типові об’єкти для кожної серії', 'Typical projects for each series'),
    appcard('ATOM T', 'a1', 'a2', 'a3', 'до 15,5 кВт', 'up to 15.5 kW', [('Квартири і котеджі', 'Flats and cottages'), ('Малі офіси', 'Small offices'), ('Будинок з теплою підлогою і ГВП', 'House with underfloor heating and DHW')]),
    appcard('EasyFit V8', 'e1', 'e2', 'e3', '25–61 кВт', '25–61 kW', [('Офіси, переговорні', 'Offices, meeting rooms'), ('Ресторани, кафе, магазини', 'Restaurants, cafés, shops'), ('Котеджі, де мало місця для ЗБ', 'Cottages with little ODU space')]),
    appcard('V8 PRO', 'p1', 'p2', 'p3', '45–270 кВт', '45–270 kW', [('Торгово-розважальні центри', 'Shopping and leisure centres'), ('Бізнес-центри, готелі', 'Business centres, hotels'), ('Кінотеатри, лікарні, школи', 'Cinemas, hospitals, schools')])))

S('''%s%s<div class="qapp a"><div class="qtext">
 <p class="lead">%s</p>
 <div class="card" style="margin-top:30px"><h3>%s</h3><ul><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ul></div>
 <p class="note">%s</p></div>
 <div class="qph"><div class="ph" style="background-image:url(%s)"><span>%s</span></div><div class="ph" style="background-image:url(%s)"><span>%s</span></div><div class="ph" style="background-image:url(%s)"><span>%s</span></div><div class="ph" style="background-image:url(%s)"><span>%s</span></div></div></div>''' % (
    tag('Застосування · Quantum', 'Applications · Quantum'), h2('Quantum на промислових об’єктах', 'Quantum for industrial sites'),
    T('Високонапірний канальний блок до 400 Па і до 8400 м³/год подає повітря довгими повітропроводами у великий простір. Обігрів до −30 °C (40 і 56 кВт).',
      'The high static ducted unit (up to 400 Pa, 8400 m³/h) pushes air through long ducts into a large space. Heating down to −30 °C (40 and 56 kW).'),
    T('Де застосовують', 'Where it is used'),
    T('<b>Промислові об’єкти і виробничі цехи</b>', '<b>Industrial sites and production halls</b>'), T('Склади і логістичні центри', 'Warehouses and logistics centres'),
    T('Магазини, супермаркети, шоуруми', 'Shops, supermarkets, showrooms'), T('Ресторани, зали, спортзали', 'Restaurants, halls, gyms'),
    T('Один зовнішній блок обслуговує до 4 канальних блоків. На великий цех ставлять кілька систем Quantum: кожна працює на свою зону, і вихід однієї з ладу не зупиняє весь об’єкт.', 'One outdoor unit serves up to 4 ducted units. A large hall gets several Quantum systems: each serves its own zone, and one failure does not stop the whole site.'),
    PH['q1'], T('Виробничий цех', 'Production hall'), PH['q2'], T('Склад', 'Warehouse'), PH['q3'], T('Промисловий об’єкт', 'Industrial site'), PH['q4'], T('Торговий зал', 'Retail space')))

# Selection guide
S('%s%s%s' % (tag('Підсумок', 'Summary'), h2('Як обрати серію під об’єкт', 'Choosing a series for the project'), table(
    [('Об’єкт', 'Project'), ('Серія', 'Series'), ('Чому', 'Why')],
    [[('Квартира, будинок, малий офіс до ~15 кВт; потрібне водяне опалення', 'Flat, house, small office up to ~15 kW; water heating needed'), '<span class="c">ATOM T</span>', ('230 В, до 9 ВБ, гідромодуль', '230 V, up to 9 IDUs, hydronic module')],
     [('Промисловий об’єкт, цех, склад; одне велике приміщення 28–56 кВт', 'Industrial site, production hall, warehouse; one large space 28–56 kW'), '<span class="c">Quantum</span>', ('EasyFit до 4 канальних блоків, до 400 Па', 'EasyFit with up to 4 ducted units, up to 400 Pa')],
     [('Офіс, магазин, котедж 25–61 кВт, мало місця', 'Office, shop, cottage 25–61 kW, little space'), '<span class="c">EasyFit V8</span>', ('Глибина 580 мм, траси 560 м, до 36 ВБ', '580 mm deep, 560 m piping, up to 36 IDUs')],
     [('Бізнес-центр, готель, ТРЦ 45–270 кВт', 'Business centre, hotel, mall 45–270 kW'), '<span class="c">V8 PRO</span>', ('Каскад, траси 1100 м, до 64 ВБ', 'Cascade, 1100 m piping, up to 64 IDUs')],
     [('Новий проєкт до 90 кВт з вимогою до низького GWP і високої сезонної ефективності', 'New project up to 90 kW needing low GWP and high seasonal efficiency'), '<span class="c">V9</span>', ('R32, SEER до 8,58, траси 1200 м', 'R32, SEER up to 8.58, 1200 m piping')],
     [('Готель, лікарня, офіс із серверною: одночасно охолодження і обігрів', 'Hotel, hospital, office with server room: cooling and heating at once'), '<span class="c">V6R</span>', ('3 труби, рекуперація тепла, до 150 кВт', '3-pipe, heat recovery, up to 150 kW')]])))

# Q&A
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('30 хвилин', '30 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім 15 хвилин на короткий тест.', 'First your questions, then a 15-minute test.')), 'divider')

# Thanks
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:60px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('Каталоги, технічні дані та підбір обладнання — у вашого менеджера Ромстал.', 'Catalogues, technical data and selection support are available from your Romstal manager.'), LOGO), 'divider')

CSS = open('/mnt/project-files/lesson1/src/deck.css').read()
JS = open('/mnt/project-files/lesson1/src/deck.js').read()
html = '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Урок 1. Огляд систем Midea VRF</title>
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
