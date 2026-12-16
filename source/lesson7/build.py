#!/usr/bin/env python3
"""Урок 2 · Підбір і проєктування VRF Midea V8 (EasyFit і V8 PRO): розрахунковий підбір без програми. Запуск: python3 build.py [out.html]
Джерела (Alex: цифри тільки з документації; програму підбору розглянемо окремим уроком):
  • ТП Midea V8 EasyFit MVi-252…615WV2RN1, Технічні дані 2025-04-15 V4 (UA, Drive 1Tmz-SCqlpy4rseRo0SwAjjy5bTlEjMTN):
    ч.1 §4–5 коефіцієнт комбінації і порядок підбору; ч.2 §6 техдані, §8.1–8.4 таблиці продуктивності 22HP, K1, обмерзання;
    ч.3 «Проєктування й монтаж» (ст. 121+): розміщення, повітроводи, траси, діаметри, рефнети, витік R410A, дренаж, ізоляція, дозаправка, електрика.
  • ТП Midea V8/V8i PRO MV8-252…2700WV2RN1E, Сервісна інструкція 2026-06-18 V8 (UA, Drive 1SMhoLUZGZoLEQJ_F8I2yZBgfq8eo0Bvl):
    ч.1 §5 коефіцієнт комбінації (табл. 1-5.3), §6 приклад підбору MV8-560 (B = 61,02, K1 = 0,943, рис. 1-6.3 -> img/k1_pro.webp).
  • Каталог Romstal VRF V8 2026 (у /mnt/project-files): моделі в асортименті, ліміти трас V8 PRO, рефнети FQZHN/FQZHW з кодами.
  • Midea pptx «Приклад застосування… V8» (Drive 1ha3qZs-g8ZAfOJ2lzFtvtAC6hQondvIT): лише довжини рідинних труб для прикладу дозаправки (без порівняння з конкурентами).
Генератор і стиль з уроку 10 (deck.css + deck.js + lesson0/3/5/6.css), додатки в lesson7.css. Анімацій Romstal Clima тут немає."""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, 'assets')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lesson7-vrf-design.html')


def b64(path, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())


LOGO = b64('/mnt/project-files/brand/romstal-logo.png', 'image/png')
FONT = open(os.path.join(A, 'font.css')).read()
IMG = {k: b64(os.path.join(HERE, 'img', k + '.webp'), 'image/webp') for k in ('k1_pro', 'v8pro', 'v8easy')}
DOCS = ('limits', 'oiltrap', 'example', 'r500', 'rhoriz', 'leak', 'leakvent', 'base', 'snow', 'snowdir', 'fan22', 'duct', 'drainj', 'siphon', 'insul', 'comm', 'pqe')
IMG.update({k: b64(os.path.join(HERE, 'img', 'doc_' + k + '.webp'), 'image/webp') for k in DOCS})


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


SEC = {
    'in': ('Вступ', 'Introduction'),
    'idu': ('Крок 1–2 · Навантаження і ВБ', 'Steps 1–2 · Loads and IDUs'),
    'odu': ('Крок 3 · Зовнішній блок', 'Step 3 · Outdoor unit'),
    'pipe': ('Траса', 'Piping'),
    'ref': ('Холодоагент', 'Refrigerant'),
    'site': ('Розміщення ЗБ', 'ODU placement'),
    'aux': ('Інженерні мережі', 'Building services'),
}


def st(k, extra=None):
    u, e = SEC[k]
    if extra:
        u, e = u + ' · ' + extra[0], e + ' · ' + extra[1]
    return tag(u, e)


# ================================================================ data from the documents
# PRO SM tab. 1-6.1 / EasyFit TD tab. 1-6.1: room loads, kW (8 rooms, 4 hours)
ROOMS = 'ABCDEFGH'
LOADS = {'9:00': [4.8, 4.8, 3.0, 3.0, 9.1, 9.0, 2.9, 2.9], '12:00': [6.6, 7.1, 5.1, 5.1, 7.4, 6.8, 4.0, 4.0],
         '14:00': [9.0, 9.4, 4.9, 4.9, 7.3, 6.8, 4.2, 4.2], '16:00': [10.6, 10.7, 3.9, 3.9, 6.3, 6.2, 3.8, 3.8]}
PEAK = [max(v[i] for v in LOADS.values()) for i in range(8)]
SUMPEAK = round(sum(PEAK), 1)
SYSPEAK = max(round(sum(v), 1) for v in LOADS.values())
assert SYSPEAK == 50.7 and SUMPEAK == 58.0
# T2 (medium static duct) cooling table fragment: index -> TC/SC at 14,16,18,19,20,22,24 °C WB
T2 = {22: [1.5, 1.4, 1.8, 1.5, 2.1, 1.6, 2.2, 1.6, 2.3, 1.7, 2.4, 1.5, 2.4, 1.5], 28: [1.9, 1.7, 2.3, 1.9, 2.6, 2.1, 2.8, 2.1, 3.0, 2.1, 3.1, 2.0, 3.1, 1.9],
      36: [2.5, 2.1, 2.9, 2.3, 3.4, 2.5, 3.6, 2.6, 3.8, 2.7, 4.2, 2.8, 3.9, 2.3], 45: [3.1, 2.6, 3.7, 2.8, 4.2, 3.1, 4.5, 3.2, 4.8, 3.2, 4.9, 3.1, 5.1, 2.9],
      56: [3.9, 3.0, 4.6, 3.3, 5.3, 3.6, 5.6, 3.7, 5.9, 3.8, 6.2, 3.7, 6.2, 3.4], 71: [4.9, 3.9, 5.8, 4.3, 6.7, 4.7, 7.1, 4.9, 7.5, 4.8, 7.8, 4.6, 7.8, 4.3],
      80: [5.5, 4.4, 6.6, 4.9, 7.5, 5.3, 8.0, 5.5, 8.4, 5.5, 8.8, 5.2, 8.8, 4.8], 90: [6.2, 5.3, 7.3, 5.8, 8.4, 6.3, 9.0, 6.4, 9.6, 6.5, 9.9, 6.1, 9.9, 5.7],
      112: [7.7, 6.4, 9.1, 7.1, 10.5, 7.7, 11.2, 7.8, 11.9, 8.1, 12.5, 7.8, 12.5, 7.4], 140: [9.7, 7.8, 11.3, 8.6, 13.2, 9.6, 14.0, 9.8, 14.8, 9.8, 15.7, 9.7, 15.4, 8.8]}
PICK = [140, 140, 56, 56, 112, 112, 45, 45]  # selected indices (tab. 1-6.3)
TC18 = {k: v[4] for k, v in T2.items()}       # 18 °C WB column
for p, i in zip(PEAK, PICK):
    assert TC18[i] >= p
CI = sum(PICK)
assert CI == 706
# MV8-560WV2RN1E(PRO) cooling, 25.8 DB / 18 WB indoor, 33 °C outdoor (PRO SM tab. 1-6.6)
CR = CI / 560 * 100
B = 59.30 + (62.17 - 59.30) * (126 - 120) / (130 - 120)
K1 = 0.943
C = round(B, 2) * K1
assert abs(B - 61.02) < 0.01 and abs(C - 57.54) < 0.01
# EasyFit 22HP MVi-615 heating, CR 100 %, indoor 20 °C DB (TD tab. 2-8.16); frost factors tab. 2-8.19
HEAT = [('&#43;7', 69.00, 1.0), ('0', 57.97, 0.80), ('−7', 50.01, 0.94), ('−19,8', 35.14, None), ('−25', 31.62, None)]
FROST = [('−7', '0,94'), ('−5', '0,93'), ('−2', '0,89'), ('0', '0,80'), ('&#43;2', '0,83'), ('&#43;5', '0,88'), ('&#43;7', '1')]
# extra charge example (Midea pptx, V8 R410A): liquid pipe lengths by diameter
CHG = [('6,35', 0.022, 0), ('9,52', 0.057, 60), ('12,7', 0.110, 0), ('15,9', 0.170, 12), ('19,1', 0.260, 15), ('22,2', 0.360, 5), ('25,4', 0.520, 30), ('28,6', 0.680, 0)]
RTOT = sum(k * l for _, k, l in CHG)
assert abs(RTOT - 26.76) < 0.005
# leak check: EasyFit 22HP factory 8.5 kg + max extra 30 kg
QMAX = 8.5 + 30
VMIN = QMAX / 0.44

# ================================================================ 1 Title
S('''
<div class="title-grid">
 <div>
  %s
  <h1 class="a" style="margin-top:50px;font-size:88px">%s</h1>
  <p class="lead a" style="margin-top:30px">%s</p>
  <div class="bdgs a" style="margin-top:40px">%s%s%s%s</div>
 </div>
 <div class="hero a duo"><img src="%s"><img src="%s"></div>
</div>''' % (tag('Урок 2 · Для проєктувальників', 'Lesson 2 · For design engineers', 'grad'),
             T('Підбір і проєктування <span class="c">VRF Midea V8</span>', 'Selecting and designing <span class="c">Midea V8 VRF</span>'),
             T('Розрахунковий підбір EasyFit і V8 PRO за техданими: навантаження, внутрішні і зовнішні блоки, поправки, траси і рефнети, дозаправка, безпека, розміщення, дренаж, ізоляція, електрика',
               'Manual selection of EasyFit and V8 PRO per the tech data: loads, indoor and outdoor units, corrections, piping and branch joints, extra charge, safety, placement, drainage, insulation, wiring'),
             badge('50–130 %', 'коеф. комбінації', 'combination ratio'), badge('K1', 'траса і перепад', 'piping & height'),
             badge('0,44', 'кг/м³ R410A', 'kg/m³ R410A'), badge('1:100', 'ухил дренажу', 'drain slope'),
             IMG['v8pro'], IMG['v8easy']), 'title')

# ================================================================ 2 Agenda
agenda = [('8', 'Порядок підбору і вихідні дані', 'Selection workflow and input data'), ('8', 'Внутрішні блоки за температурою WB', 'Indoor units by WB temperature'),
          ('14', 'Зовнішній блок: CR, таблиці, K1, обігрів', 'Outdoor unit: CR, tables, K1, heating'), ('14', 'Траса: ліміти, діаметри, рефнети', 'Piping: limits, sizes, branch joints'),
          ('8', 'Дозаправка і концентрація R410A', 'Extra charge and R410A concentration'), ('8', 'Розміщення ЗБ, дренаж, ізоляція, електрика', 'ODU placement, drainage, insulation, wiring')]
ag = ''.join('<div class="ag"><em>%s\'</em>%s</div>' % (m, T(u, e)) for m, u, e in agenda)
S('%s%s<div class="agenda a">%s</div><div class="ag qa a" style="margin-top:26px;max-width:820px"><em>30\'</em>%s</div>%s' % (
    tag('План уроку · 1,5 год', 'Lesson plan · 1.5 h'), h2('Що розберемо сьогодні', 'What we will cover today'), ag,
    T('Запитання та тест', 'Q&A and test'),
    note('Сьогодні рахуємо вручну за техданими, щоб розуміти, що робить програма підбору. Саму програму розглянемо окремим уроком. Серії: EasyFit V8 (25,2–61,5 кВт) і V8 PRO (45–270 кВт).',
         'Today we calculate by hand from the tech data, so you understand what the selection software does. The software itself is a separate lesson. Series: EasyFit V8 (25.2–61.5 kW) and V8 PRO (45–270 kW).')))

# ================================================================ 3 Workflow (flowchart from the tech data)
flow = [('1', 'Вихідні дані', 'Input data', 'Розрахункові t і вологість (у приміщенні й надворі), навантаження приміщень, пік системи, довжини трас і перепади, типи ВБ',
         'Design temperatures and humidity (indoor and outdoor), room loads, system peak, pipe lengths and heights, IDU types'),
        ('2', 'Внутрішні блоки', 'Indoor units', 'Продуктивність ВБ з поправкою на WB у приміщенні ≥ навантаження × коефіцієнт запасу',
         'IDU capacity corrected for indoor WB ≥ load × safety factor'),
        ('3', 'Зовнішній блок', 'Outdoor unit', 'Попередній вибір за коефіцієнтом комбінації і кількістю ВБ, далі поправки: t надворі і в приміщенні, CR, траса і перепад, обмерзання (тепло)',
         'First pick by combination ratio and IDU count, then corrections: outdoor and indoor t, CR, piping and height, frosting (heating)'),
        ('?', 'Перевірка', 'Check', 'Скоригована продуктивність ЗБ ≥ потрібного навантаження? Ні — наступний типорозмір і знову крок 3',
         'Corrected ODU capacity ≥ required load? No — next size and repeat step 3'),
        ('4', 'Траса і рефнети', 'Piping and joints', 'Ліміти довжин і перепадів, діаметри магістралей і відгалужень, рефнети ВБ і ЗБ',
         'Length and height limits, main and branch sizes, IDU and ODU branch joints'),
        ('5', 'Холодоагент і решта', 'Refrigerant and the rest', 'Дозаправка, концентрація в найменшому приміщенні, розміщення ЗБ, дренаж, ізоляція, живлення і зв’язок',
         'Extra charge, concentration in the smallest room, ODU placement, drainage, insulation, power and communication')]
S('%s%s<div class="flow7 a">%s</div>%s' % (
    st('in'), h2('Порядок підбору за техданими Midea', 'Selection workflow per the Midea tech data'),
    ''.join('<div class="fs7%s" style="animation-delay:%.2fs"><em>%s</em><h3>%s</h3><p>%s</p></div>' % (' q' if n == '?' else '', 0.25 + i * 0.12, n, T(a, b), T(c, d))
            for i, (n, a, b, c, d) in enumerate(flow)),
    note('Кроки 1–3 і перевірка — блок-схема «Порядок підбору» з техданих EasyFit (ч. 1, §5) і сервісної інструкції V8 PRO (ч. 1, §6). Кроки 4–5 — частина 3 техданих EasyFit «Проєктування й монтаж».',
         'Steps 1–3 and the check are the “Selection procedure” flowchart from the EasyFit tech data (part 1, §5) and the V8 PRO service manual (part 1, §6). Steps 4–5 are part 3 of the EasyFit tech data, “Design and installation”.')), 'fill')

# ================================================================ 4 Step 1: loads
lrows = []
for t, v in LOADS.items():
    s = round(sum(v), 1)
    lrows.append([t] + [('!' if x == PEAK[i] else '') + fmt(x, 1) for i, x in enumerate(v)] + [('!' if s == SYSPEAK else '') + fmt(s, 1)])
lrows.append([('Пік приміщення', 'Room peak')] + ['+' + fmt(x, 1) for x in PEAK] + ['+' + fmt(SUMPEAK, 1)])
S('''%s%s%s<div class="grid g3 a" style="gap:24px;margin-top:28px">%s%s%s</div>''' % (
    st('idu', ('крок 1', 'step 1')), h2('Крок 1: розрахункові умови і навантаження', 'Step 1: design conditions and loads'),
    table([('Час', 'Time')] + [T('Прим. ' + r, 'Room ' + r) for r in ROOMS] + [('Сума', 'Total')], lrows, 'gl c sm ld7'),
    kpi('25,8 / 18 °C', 'у приміщенні за сухим / вологим термометром; надворі 33 °C', 'indoor dry / wet bulb; 33 °C outdoors', 'sm'),
    kpi('%s кВт' % fmt(SYSPEAK, 1), 'пік системи о 14:00: на нього підбирають ЗБ', 'system peak at 14:00: the ODU is sized to it', 'sm'),
    kpi('%s кВт' % fmt(SUMPEAK, 1), 'сума піків приміщень: на неї підбирають ВБ кожного приміщення', 'sum of room peaks: each room’s IDU is sized to its own peak', 'sm')), 'fill')

# ================================================================ 5 Capacity index
idx = [('1,5', '15'), ('2,2', '22'), ('2,8', '28'), ('3,6', '36'), ('4,5', '45'), ('5,6', '56'), ('7,1', '71'), ('9,0', '90'), ('11,2', '112'), ('14,0', '140'), ('16,0', '160'), ('22,4', '224'), ('28,0', '280'), ('56,0', '560')]
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:44px;align-items:start">
<div><div class="idx a">%s</div>%s%s</div>
<div>%s</div></div>''' % (
    st('idu', ('індекс', 'index')), h2('Індекс продуктивності: мова підбору', 'Capacity index: the language of selection'),
    ''.join('<div class="ix" style="animation-delay:%.2fs"><b>%s</b><span>%s</span></div>' % (0.2 + i * 0.04, ci, U(kw + ' кВт')) for i, (kw, ci) in enumerate(idx)),
    note('Індекс ≈ номінальна холодопродуктивність × 10. Внутрішні блоки V8: від 15 до 560 (найбільший — високонапірний канальний T1, 56 кВт).',
         'Index ≈ rated cooling capacity × 10. V8 indoor units: 15 to 560 (the largest is the T1 high static duct, 56 kW).'),
    card('Навіщо індекс', 'Why the index', [('Коефіцієнт комбінації рахують в індексах: сума індексів ВБ / індекс ЗБ.', 'The combination ratio is counted in indices: sum of IDU indices / ODU index.'),
                                            ('Рефнети і діаметри внутрішніх магістралей теж обирають за сумою індексів ВБ після них.', 'Branch joints and inner main sizes are also chosen by the sum of IDU indices downstream.')], 'sm2'),
    table([('Зовнішній блок Romstal', 'Romstal outdoor unit'), ('Індекс', 'Index'), ('Макс. ВБ', 'Max IDUs')],
          [['EasyFit 25,2 · 33,5 кВт', '252 · 335', '13 · 19'], ['EasyFit 45 · 50 · 61,5 кВт', '450 · 500 · 615', '26 · 29 · 36'],
           ['V8 PRO 45 · 56 · 67 кВт', '450 · 560 · 670', '26 · 33 · 39'], ['V8 PRO 85 · 90 кВт', '850 · 900', '50 · 53'],
           [('V8 PRO каскад 101–270 кВт', 'V8 PRO cascade 101–270 kW'), '1010–2700', '59–64']], 'gl sm c')), 'fill')

# ================================================================ 6 Step 2: IDU by WB
WB = ['14', '16', '18', '19', '20', '22', '24']
DBc = ['20', '23', '26', '27', '28', '30', '32']
rows = []
for k in (45, 56, 71, 90, 112, 140):
    v = T2[k]
    rows.append(['T2 %d' % k] + [('!' if (j == 2 and k in PICK) else '') + fmt(v[2 * j], 1) + ' / ' + fmt(v[2 * j + 1], 1) for j in range(1, 5)])
sel = [[('Пікове навантаження', 'Peak load')] + [fmt(p, 1) for p in PEAK], [('Вибраний ВБ', 'Selected IDU')] + ['T2 %d' % i for i in PICK],
       [('TC при 18 °C WB', 'TC at 18 °C WB')] + ['+' + fmt(TC18[i], 1) for i in PICK]]
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:36px;align-items:start">
<div>%s%s</div>
<div>%s%s</div></div>''' % (
    st('idu', ('крок 2', 'step 2')), h2('Крок 2: внутрішні блоки за температурою WB', 'Step 2: indoor units by WB temperature'),
    table([('Індекс', 'Index')] + ['%s WB / %s DB' % (WB[j], DBc[j]) for j in range(1, 5)], rows, 'gl c sm'),
    note('Фрагмент таблиці холодопродуктивності середньонапірного канального T2, TC / SC, кВт. TC — повна, SC — явна продуктивність. Між колонками — інтерполяція.',
         'Excerpt of the T2 medium static duct cooling table, TC / SC, kW. TC — total, SC — sensible capacity. Interpolate between columns.'),
    table([''] + [T('Пр. ' + r, 'Rm ' + r) for r in ROOMS], sel, 'gl c sm sel7'),
    card('Правила кроку 2', 'Step 2 rules', [('ВБ підбирають за таблицею при розрахунковій WB у приміщенні, а не за номіналом.', 'Pick the IDU from its table at the indoor design WB, not by its nominal rating.'),
                                             ('Приміщення A: 10,6 кВт. T2 112 дає 10,5 — мало, тому T2 140 (13,2).', 'Room A: 10.6 kW. T2 112 gives 10.5 — not enough, so T2 140 (13.2).'),
                                             ('Коефіцієнт запасу задає проєктувальник; у прикладі Midea він 1. Якщо важлива волога — перевіряйте ще й SC.', 'The designer sets the safety factor; it is 1 in the Midea example. Where humidity matters, check SC too.')], 'sm2')), 'fill')

# ================================================================ 7 Combination ratio rules
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:40px;align-items:start">
<div><div class="crf a">CR = <span class="frac"><b>%s</b><i>%s</i></span> × 100 %%</div>%s</div>
<div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('odu', ('CR', 'CR')), h2('Коефіцієнт комбінації: межі за техданими', 'Combination ratio: limits per the tech data'),
    T('сума індексів ВБ', 'sum of IDU indices'), T('індекс ЗБ', 'ODU index'),
    table([('Що підключено', 'What is connected'), 'Min', 'Max'],
          [[('Лише стандартні ВБ', 'Standard IDUs only'), '50 %', ('!130 % (200 % — опція)', '!130 % (200 % — option)')],
           [('Лише блоки обробки свіжого повітря', 'Fresh air units only'), '50 %', '100 %'],
           [('Свіже повітря + стандартні ВБ', 'Fresh air + standard IDUs'), '50 %', ('100 %, свіже повітря ≤ 30 % ЗБ', '100 %, fresh air ≤ 30 % of ODU')],
           [('V8 PRO, каскад з 2–3 модулів', 'V8 PRO, 2–3 module cascade'), '50 %', '130 %']], 'gl sm crt'),
    card('CR понад 130 % (до 200 %)', 'CR above 130 % (up to 200 %)', [('Лише як опція на замовлення і лише для одиночного ЗБ.', 'Only as a factory option and only for a single ODU.'),
                                                                       ('Усі ВБ — з теплообмінником із труб ø5 мм.', 'All IDUs must have ø5 mm tube heat exchangers.'),
                                                                       ('Від першого рефнета до найдальшого ВБ — менше 40 м.', 'First branch joint to the farthest IDU — under 40 m.')], 'sm2'),
    card('Що означає CR > 100 %', 'What CR > 100 % means', [('ВБ рідко працюють на піку одночасно, тому ЗБ може бути меншим за суму ВБ.', 'IDUs rarely peak at the same time, so the ODU can be smaller than the IDU sum.'),
                                                            ('Але продуктивність ЗБ при цьому беруть з таблиці при фактичному CR.', 'But then the ODU capacity is taken from its table at the actual CR.')], 'sm2')), 'fill')

# ================================================================ 8 Step 3a: preliminary ODU pick
cand = [('PRO 56', 560, 33, True), ('PRO 67', 670, 39, False), ('EasyFit 61,5', 615, 36, False)]
crow = [[n, str(ci), '%d %%' % round(CI / ci * 100), '%s–%s' % (fmt(ci * 0.5, 1).replace(',0', ''), fmt(ci * 1.3, 1).replace(',0', '')), '8 ≤ %d' % mx, ('+✓ старт', '+✓ start') if ok else '✓'] for n, ci, mx, ok in cand]
S('''%s%s<div class="split" style="grid-template-columns:.62fr 1.38fr;gap:40px;align-items:center">
<div class="cisum a">%s<div class="cis">%s</div></div>
<div>%s%s</div></div>''' % (
    st('odu', ('попередній вибір', 'first pick')), h2('Крок 3: попередній вибір зовнішнього блока', 'Step 3: first pick of the outdoor unit'),
    ''.join('<div class="cir" style="animation-delay:%.2fs"><span>2 × T2 %d</span><b>%d</b></div>' % (0.3 + i * 0.15, k, 2 * k) for i, k in enumerate((140, 112, 56, 45))),
    T('Σ індексів ВБ = <b>%d</b>' % CI, 'Σ IDU indices = <b>%d</b>' % CI),
    table([('ЗБ, кВт', 'ODU, kW'), ('Індекс', 'Index'), 'CR', ('Діапазон Σ ВБ', 'Σ IDU range'), ('ВБ', 'IDUs'), ''], crow, 'gl c nw'),
    note('Сума 706 вкладається в межі 50–130 % для ЗБ від 20 HP. За порядком Midea починають з найменшого придатного: V8 PRO 56 кВт (MV8-560WV2RN1E(PRO)), CR = 706 / 560 = 126 %%. 8 ВБ при максимумі 33.',
         'A total of 706 fits the 50–130 %% window for ODUs from 20 HP. Midea’s procedure starts with the smallest suitable one: V8 PRO 56 kW (MV8-560WV2RN1E(PRO)), CR = 706 / 560 = 126 %%. 8 IDUs against a maximum of 33.').replace('%%', '%')), 'fill')

# ================================================================ 9 Step 3b: interpolation
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:44px;align-items:start">
<div>%s%s</div>
<div class="grid a" style="gap:22px">%s%s</div></div>''' % (
    st('odu', ('таблиця продуктивності', 'capacity table')), h2('Поправка на температури і CR: таблиця ЗБ', 'Correction for temperatures and CR: the ODU table'),
    table(['CR', ('t надворі, °C', 'Outdoor t, °C'), 'TC, кВт', 'PI, кВт'],
          [['130 %', '33', '!62,17', '25,48'], ['126 %', '33', '+61,02', '—'], ['120 %', '33', '!59,30', '25,67']], 'gl c'),
    note('Фрагмент таблиці холодопродуктивності MV8-560WV2RN1E(PRO): у приміщенні 25,8 °C DB / 18 °C WB. TC — продуктивність, PI — споживана потужність ЗБ.',
         'Excerpt of the MV8-560WV2RN1E(PRO) cooling table: 25.8 °C DB / 18 °C WB indoors. TC — capacity, PI — ODU power input.'),
    '<div class="fx"><h3>%s</h3><p class="fm">%s</p><p class="res">B = <b>%s</b></p></div>' % (
        T('Лінійна інтерполяція між рядками CR', 'Linear interpolation between CR rows'), U('B = 59,30 + (62,17 − 59,30) × (126 − 120) / (130 − 120)'), U(fmt(B) + ' кВт')),
    card('Що вже враховано в B', 'What B already includes', [('Температуру надворі (33 °C) і в приміщенні (WB 18 °C).', 'Outdoor (33 °C) and indoor (18 °C WB) temperatures.'),
                                                              ('Коефіцієнт комбінації 126 %: при більшому CR ЗБ віддає більше, ніж номінал 56 кВт.', 'The 126 % combination ratio: at higher CR the ODU gives more than its 56 kW rating.'),
                                                              ('Не враховано трасу і перепад висот: це наступна поправка K1.', 'Not yet included: piping and height difference — that is the next correction, K1.')], 'sm2')), 'fill')

# ================================================================ 10 K1 and check
S('''%s%s<div class="split" style="grid-template-columns:1.05fr .95fr;gap:40px;align-items:start">
<div class="docimg a"><img src="%s"><span>%s</span></div>
<div class="grid a" style="gap:22px">%s%s%s</div></div>''' % (
    st('odu', ('K1', 'K1')), h2('Поправка K1 на трасу і перепад, перевірка', 'K1 correction for piping and height, the check'),
    IMG['k1_pro'], T('V8 PRO, зміна холодопродуктивності (сервісна інструкція, рис. 1-6.3). Вісь X — еквівалентна довжина, м; вісь Y — перепад, м (+ ЗБ вище).',
                     'V8 PRO cooling capacity change (service manual, fig. 1-6.3). X — equivalent length, m; Y — height difference, m (+ ODU above).'),
    '<div class="fx"><h3>%s</h3><p class="fm">%s</p><p class="res">C = <b>%s</b> %s</p></div>' % (
        T('Траса 60 м, ЗБ вище на 40 м → K1 = 0,943', '60 m piping, ODU 40 m above → K1 = 0.943'), U('C = B × K1 = %s × 0,943' % fmt(B)), U(fmt(C) + ' кВт'), U('≥ 50,7 ✓')),
    card('Висновок прикладу', 'Example result', [('V8 PRO 56 кВт проходить: 57,54 кВт проти піку 50,7 кВт, запас 13 %.', 'V8 PRO 56 kW passes: 57.54 kW against a 50.7 kW peak, 13 % margin.'),
                                                 ('Продуктивність системи — менше з двох: сума ВБ за їхніми таблицями або скоригований ЗБ.', 'System capacity is the lower of two: the IDU sum from their tables or the corrected ODU.')], 'sm2'),
    warn('Якби ЗБ підбирали на суму піків приміщень (58,0 кВт), 56 кВт не пройшов би: 57,54 < 58,0. Тоді — наступний типорозмір і крок 3 спочатку.',
         'Had the ODU been sized to the sum of room peaks (58.0 kW), 56 kW would fail: 57.54 < 58.0. Then — the next size and step 3 again.')), 'fill')

# ================================================================ 11 Heating check
hrows = []
for t, tc, f in HEAT:
    res = fmt(tc * f, 1) if f else '—'
    hrows.append([t + ' °C', fmt(tc), U(fmt(f, 2) if f else ('', '')[0] or '—'), ('+' if f and f < 1 else '') + res])
S('''%s%s<div class="split" style="grid-template-columns:1.05fr .95fr;gap:40px;align-items:start">
<div>%s%s</div>
<div class="grid a" style="gap:20px">%s%s</div></div>%s''' % (
    st('odu', ('обігрів', 'heating')), h2('Обігрів: таблиця тепла і коефіцієнт обмерзання', 'Heating: the heating table and frosting factor'),
    table([('Надворі', 'Outdoors'), ('TC з таблиці, кВт', 'TC from table, kW'), ('Обмерзання', 'Frosting'), ('З обмерзанням, кВт', 'With frosting, kW')], hrows, 'gl c'),
    note('EasyFit 61,5 кВт (MVi-615WV2RN1(A)), CR 100 %, у приміщенні 20 °C DB. Таблиці тепла не враховують відтайку: множте на коефіцієнт обмерзання (табл. 2-8.19).',
         'EasyFit 61.5 kW (MVi-615WV2RN1(A)), CR 100 %, 20 °C DB indoors. Heating tables exclude defrost: multiply by the frosting factor (table 2-8.19).'),
    table([('t на вході ТО, °C (RH 85 %)', 'Coil inlet t, °C (RH 85 %)')] + [x for x, _ in FROST], [[('Коефіцієнт', 'Factor')] + [('!' if y == '0,80' else '') + y for _, y in FROST]], 'gl c sm fr7'),
    card('Що видно з цифр', 'What the numbers show', [('Найгірше — близько 0 °C при вологому повітрі: 57,97 × 0,80 = 46,4 кВт, менше, ніж при −7 °C (47,0).', 'The worst case is around 0 °C in humid air: 57.97 × 0.80 = 46.4 kW, less than at −7 °C (47.0).'),
                                                       ('При −19,8 °C той самий блок дає 35,1 кВт: 57 % номіналу. На опалення підбирають за розрахунковою зимовою t.', 'At −19.8 °C the same unit gives 35.1 kW: 57 % of nominal. For heating, size to the winter design t.'),
                                                       ('Поправку на трасу для тепла беруть з окремого графіка (рис. 2-8.2): до ~80 м вона 1,0.', 'The heating piping correction has its own chart (fig. 2-8.2): up to ~80 m it is 1.0.')], 'sm2'),
    note('Робочий діапазон EasyFit на обігрів: від −30 до +30 °C надворі (техдані, табл. технічних характеристик).',
         'EasyFit heating operating range: −30 to +30 °C outdoors (tech data, specification table).')), 'fill')

# ================================================================ 12 Piping limits on a scheme
S('''%s%s<div class="split" style="grid-template-columns:1.12fr .88fr;gap:30px;align-items:start">
%s
<div>%s%s</div></div>''' % (
    st('pipe', ('ліміти', 'limits')), h2('Ліміти траси: де і що вимірюють', 'Piping limits: what is measured where'),
    DOC('limits', 'Техдані EasyFit, рис. 3-4.1: допустимі довжини і перепади висот', 'EasyFit tech data, fig. 3-4.1: allowed lengths and height differences', 660),
    table([('Параметр, м', 'Parameter, m'), 'EasyFit V8', 'V8 PRO'],
          [[('Загальна довжина всіх труб', 'Total length of all pipes'), '560', '1100'],
           [('ЗБ → найдальший ВБ, факт. / екв.', 'ODU → farthest IDU, actual / equiv.'), '150 / 175', '220 / 260'],
           [('Від 1-го рефнета до найдальшого ВБ', 'First joint to farthest IDU'), ('!40 (до 90)', '!40 (up to 90)'), ('!40 (до 120)', '!40 (up to 120)')],
           [('H: перепад ЗБ — ВБ (ЗБ вище / нижче)', 'H: ODU — IDU (ODU above / below)'), '50 / 40', '110'],
           [('h: перепад між ВБ', 'h: between IDUs'), '30', '40'],
           [('ЗБ → рефнет ЗБ (каскад)', 'ODU → ODU joint (cascade)'), '—', '10']], 'gl sm c'),
    note('Еквівалентна довжина = фактична + 0,5 м на кожен рефнет і 1 м на кожен колектор. Дані: техдані EasyFit (табл. 3-4.3), каталог Romstal V8 2026 (V8 PRO).',
         'Equivalent length = actual + 0.5 m per branch joint and 1 m per header. Sources: EasyFit tech data (table 3-4.3), Romstal V8 2026 catalogue (V8 PRO).')), 'fill')

# ================================================================ 13 40 -> 90 m rule
up = [('9,52', '12,7'), ('12,7', '15,9'), ('15,9', '19,1'), ('19,1', '22,2'), ('22,2', '25,4'), ('25,4', '28,6'), ('28,6', '31,8'), ('31,8', '38,1'), ('38,1', '41,3'), ('41,3', '44,5'), ('44,5', '50,8'), ('50,8', '54,0')]
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:40px;align-items:start">
<div class="grid a" style="gap:20px">%s%s</div>
<div>%s%s</div></div>''' % (
    st('pipe', ('40 → 90 м', '40 → 90 m')), h2('Від першого рефнета довше 40 м: умови', 'More than 40 m from the first joint: conditions'),
    card('Умови (усі одночасно)', 'Conditions (all at once)', [('Кожне відгалуження від ВБ до найближчого рефнета ≤ 40 м.', 'Each branch from an IDU to its nearest joint ≤ 40 m.'),
                                                                ('Різниця: (1-й рефнет → найдальший ВБ) − (1-й рефнет → найближчий ВБ) ≤ 40 м.', 'Difference: (1st joint → farthest IDU) − (1st joint → nearest IDU) ≤ 40 m.')]),
    card('Захід', 'Measure', [('Газові труби внутрішніх магістралей (між 1-м і рештою рефнетів) збільшують на один типорозмір за таблицею.', 'Upsize the gas pipes of the inner mains (between the 1st and the other joints) by one size per the table.'),
                              ('Магістраль L1 не збільшують; внутрішні магістралі, що вже мають розмір L1, теж.', 'The L1 main is not upsized; nor are inner mains that already match L1.'),
                              ('Тоді EasyFit — до 90 м, V8 PRO — до 120 м.', 'Then EasyFit — up to 90 m, V8 PRO — up to 120 m.')]),
    table([('Стандарт, мм', 'Standard, mm'), ('Збільшений, мм', 'Upsized, mm')] * 2,
          [[up[i][0], up[i][1], up[i + 6][0], up[i + 6][1]] for i in range(6)], 'gl c sm'),
    note('Техдані EasyFit, табл. 3-4.4. Труби, більші за «збільшений» розмір, не застосовують за жодних умов.',
         'EasyFit tech data, table 3-4.4. Pipes larger than the “upsized” size must never be used.')), 'fill')

# ================================================================ 14 Oil traps
S('''%s%s<div class="split" style="grid-template-columns:.75fr 1.25fr;gap:40px;align-items:start">
%s
<div>%s%s%s</div></div>''' % (
    st('pipe', ('маслопідйомні петлі', 'oil traps')), h2('Маслопідйомні петлі на газовому стояку', 'Oil traps on the gas riser'),
    DOC('oiltrap', 'Техдані EasyFit, рис. 3-4.2', 'EasyFit tech data, fig. 3-4.2', 600),
    warn('Якщо ЗБ вище за ВБ більш ніж на 20 м, на газовій магістралі рекомендовано робити маслопідйомну петлю кожні 10 м висоти.',
         'If the ODU is more than 20 m above the IDUs, an oil trap on the gas main every 10 m of rise is recommended.'),
    table([('Діаметр газової труби D, мм', 'Gas pipe D, mm'), ('Радіус вигину R, мм', 'Bend radius R, mm'), ('Висота H, мм', 'Height H, mm')],
          [['19,1 · 22,2', '≥ 31', '≥ 300'], ['25,4 · 28,6', '≥ 45', '≥ 300'], ['31,8 · 38,1', '≥ 60', '≥ 300'], ['41,3 · 44,5', '≥ 80', '≥ 500'], ['50,8 · 54,0 · 63,5', '≥ 90', '≥ 500']], 'gl c'),
    note('Техдані EasyFit, рис. 3-4.2 і табл. 3-4.5. Петля збирає масло перед підйомом, і потік газу виносить його нагору порціями.',
         'EasyFit tech data, fig. 3-4.2 and table 3-4.5. The trap collects oil before the rise, and the gas flow carries it up in portions.')), 'fill')

# ================================================================ 15 Main L1 and first joint
S('''%s%s%s<div class="grid g2 a" style="gap:24px;margin-top:26px">%s%s</div>''' % (
    st('pipe', ('діаметри', 'sizes')), h2('Магістраль L1 і перший рефнет: за потужністю ЗБ', 'Main L1 and the first joint: by ODU capacity'),
    table([('EasyFit Romstal', 'EasyFit Romstal'), ('Екв. довжина < 90 м: газ / рідина, мм', 'Equiv. length < 90 m: gas / liquid, mm'), ('Рефнет A', 'Joint A'),
           ('Екв. довжина ≥ 90 м: газ / рідина, мм', 'Equiv. length ≥ 90 m: gas / liquid, mm'), ('Рефнет A', 'Joint A')],
          [['25,2 кВт · 8 HP', '19,1 / 9,52', 'FQZHN-01D', '!22,2 / 12,7', 'FQZHN-02D'], ['33,5 кВт · 12 HP', '25,4 / 12,7', 'FQZHN-02D', '!28,6 / 12,7', 'FQZHN-03D'],
           ['45 кВт · 16 HP', '28,6 / 12,7', 'FQZHN-03D', '!31,8 / 12,7', 'FQZHN-03D'], ['50 · 61,5 кВт · 18–22 HP', '28,6 / 15,9', 'FQZHN-03D', '!31,8 / 15,9', 'FQZHN-03D']], 'gl c sm nw'),
    card('Як читати', 'How to read it', [('L1 — від ЗБ до першого рефнета; її діаметр задає ЗБ, а не ВБ.', 'L1 runs from the ODU to the first joint; its size is set by the ODU, not the IDUs.'),
                                         ('Довга траса (екв. ≥ 90 м до найдальшого ВБ) — L1 на типорозмір більша: менші втрати тиску в газі.', 'Long run (equiv. ≥ 90 m to the farthest IDU) — L1 one size up: lower gas pressure drop.')], 'sm2'),
    card('V8 PRO', 'V8 PRO', [('Діаметри L1 і рефнети ЗБ для каскадів — за таблицями техданих V8 PRO.', 'L1 sizes and ODU joints for cascades — per the V8 PRO tech data tables.'),
                              ('Рефнети ЗБ: FQZHW-02N1E (2 модулі до 146 кВт), FQZHW-02N1G (2 модулі від 157 кВт), FQZHW-03N1E (3 модулі до 270 кВт).', 'ODU joints: FQZHW-02N1E (2 modules up to 146 kW), FQZHW-02N1G (2 modules from 157 kW), FQZHW-03N1E (3 modules up to 270 kW).')], 'sm2')), 'fill')

# ================================================================ 16 Inner mains and branches
S('''%s%s<div class="split" style="grid-template-columns:1.15fr .85fr;gap:36px;align-items:start">
<div>%s</div>
<div>%s%s</div></div>''' % (
    st('pipe', ('діаметри', 'sizes')), h2('Внутрішні магістралі і відгалуження: за ВБ', 'Inner mains and branches: by the IDUs'),
    table([('Σ індексів ВБ після рефнета', 'Σ IDU indices downstream'), ('Газ, мм', 'Gas, mm'), ('Рідина, мм', 'Liquid, mm'), ('Рефнет', 'Joint')],
          [['< 168', '15,9', '9,52', 'FQZHN-01D'], ['168–224', '19,1', '9,52', 'FQZHN-01D'], ['224–330', '22,2', '9,52', 'FQZHN-02D'], ['330–470', '28,6', '12,7', 'FQZHN-03D'],
           ['470–710', '28,6', '15,9', 'FQZHN-03D'], ['710–1040', '31,8', '19,1', 'FQZHN-03D'], ['1040–1540', '38,1', '19,1', 'FQZHN-04D'], ['1540–1900', '41,3', '19,1', 'FQZHN-05D']], 'gl c sm'),
    table([('ВБ, кВт', 'IDU, kW'), ('Відгалуження газ / рідина, мм', 'Branch gas / liquid, mm')],
          [['≤ 5,6', '12,7 / 6,35'], ['5,6–16', '15,9 / 9,52'], ['16–22,4', '19,1 / 9,52']], 'gl c sm'),
    card('Правила', 'Rules', [('Внутрішня магістраль не може бути більшою за L1: тоді беруть розмір L1.', 'An inner main may not exceed L1: use the L1 size instead.'),
                              ('Відгалуження не більше за магістраль, від якої воно йде.', 'A branch is never larger than the main it leaves.'),
                              ('Немає потрібної труби — газ на розмір більше, рідина на розмір менше, і перерахунок дозаправки.', 'Required size not available — gas one size up, liquid one size down, and recalculate the charge.')], 'sm2')), 'fill')

# ================================================================ 17 Pipe sizing example (22HP + 12 IDU)
S('''%s%s<div class="split" style="grid-template-columns:1.35fr .65fr;gap:30px;align-items:start">
%s
<div>%s%s</div></div>''' % (
    st('pipe', ('приклад', 'example')), h2('Приклад Midea: EasyFit 61,5 кВт і 12 внутрішніх блоків', 'Midea example: EasyFit 61.5 kW and 12 indoor units'),
    DOC('example', 'Техдані EasyFit, рис. 3-4.4. Діаметри: L1 31,8/15,9; L2 22,2/9,52; L5 28,6/15,9; L6 19,1/9,52; L9 28,6/12,7; L3, L4, L7, L8 15,9/9,52',
        'EasyFit tech data, fig. 3-4.4. Sizes: L1 31.8/15.9; L2 22.2/9.52; L5 28.6/15.9; L6 19.1/9.52; L9 28.6/12.7; L3, L4, L7, L8 15.9/9.52', 640),
    table([('Крок', 'Step'), ('Що обираємо', 'What we size')],
          [['1', ('Відгалуження за кВт кожного ВБ', 'Branches by each IDU’s kW')], ['2', ('Внутрішні магістралі і рефнети B–H за Σ після них', 'Inner mains and joints B–H by Σ downstream')],
           ['3', ('L1 за ЗБ (екв. > 90 м) і рефнет A за Σ 74,9 кВт', 'L1 by the ODU (equiv. > 90 m) and joint A by Σ 74.9 kW')]], 'gl sm'),
    card('Рефнети', 'Joints', [('A, E — FQZHN-03D (74,9 і 52,5 кВт).', 'A, E — FQZHN-03D (74.9 and 52.5 kW).'), ('B — FQZHN-02D (22,4 кВт).', 'B — FQZHN-02D (22.4 kW).'),
                               ('C, D, F, G, H — FQZHN-01D.', 'C, D, F, G, H — FQZHN-01D.'), ('N6–N9 — колектор: L9 за Σ 34,2 кВт.', 'N6–N9 — header: L9 by Σ 34.2 kW.')], 'sm2')), 'fill ex')

# ================================================================ 18 Branch joints rules
S('''%s%s<div class="grid a" style="grid-template-columns:.62fr 1.38fr;gap:24px;align-items:stretch">%s%s</div>
<div class="split" style="grid-template-columns:.8fr 1.2fr;gap:24px;align-items:start;margin-top:22px">%s%s</div>''' % (
    st('pipe', ('рефнети', 'branch joints')), h2('Рефнети: правила розміщення', 'Branch joints: placement rules'),
    DOC('rhoriz', 'Рис. 3-5.8: лише U-подібні рефнети (трійники заборонені); горизонтальний — з відхиленням ≤ 10°', 'Fig. 3-5.8: U-type joints only (no tees); a horizontal one within 10°', 190),
    DOC('r500', 'Рис. 3-4.6: від рефнета до вигину, іншого рефнета і ВБ — пряма ділянка не менше 500 мм (відлік від точки приєднання)', 'Fig. 3-4.6: from a joint to a bend, another joint or an IDU — at least 500 mm of straight pipe (from the joint connection)', 190),
    card('Масло і ЗБ', 'Oil and the ODU', [('Труба між модулями V8 PRO не повинна підніматися вище виходів холодоагенту ЗБ: інакше в ЗБ накопичується масло.', 'Pipe between V8 PRO modules must not rise above the ODU refrigerant outlets, or oil collects in the ODU.'),
                                           ('Від кожного модуля до рефнета ЗБ — до 10 м.', 'Each module to the ODU joint — up to 10 m.')]),
    table([('Рефнет ВБ', 'IDU joint'), ('Код Romstal', 'Romstal code'), ('Потужність після, кВт', 'Capacity downstream, kW'), ('Рефнет ЗБ V8 PRO', 'V8 PRO ODU joint'), ('Код Romstal', 'Romstal code')],
          [['FQZHN-01D', '81MD9007', ('до 22,4', 'up to 22.4'), 'FQZHW-02N1E', '81MD9016'], ['FQZHN-02D', '81MD9008', '22,4–33', 'FQZHW-02N1G', '—'],
           ['FQZHN-03D', '81MD9009', '33–104', 'FQZHW-03N1E', '81MD9017'], ['FQZHN-04D', '81MD9010', '104–154', '', '']], 'gl c sm nw')), 'fill')

# ================================================================ 19 Extra charge formula
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:40px;align-items:start">
<div>%s%s</div>
<div>%s%s</div></div>''' % (
    st('ref', ('дозаправка', 'extra charge')), h2('Дозаправка R410A: за рідинними трубами', 'R410A extra charge: by liquid pipes'),
    '<div class="fx a"><h3>%s</h3><p class="fm">R = Σ L<sub>i</sub> × k<sub>i</sub></p><p>%s</p></div>' % (
        T('Формула з техданих (розділ 8.1)', 'Formula from the tech data (section 8.1)'),
        T('L<sub>i</sub> — еквівалентна довжина рідинної труби діаметра i, м (кожен рефнет + 0,5 м); k<sub>i</sub> — кг на метр. Газові труби в розрахунок не входять.',
          'L<sub>i</sub> — equivalent length of liquid pipe of diameter i, m (each joint + 0.5 m); k<sub>i</sub> — kg per metre. Gas pipes are not counted.')),
    table([('Рідина, мм', 'Liquid, mm')] + [d for d, _, _ in CHG], [[('кг/м', 'kg/m')] + [fmt(k, 3) for _, k, _ in CHG]], 'gl c sm'),
    table([('EasyFit Romstal', 'EasyFit Romstal'), ('Заводська заправка, кг', 'Factory charge, kg'), ('Макс. дозаправка, кг', 'Max extra charge, kg')],
          [['25,2 кВт · 8 HP', '6,1', '19'], ['33,5 кВт · 12 HP', '6,4', '23'], ['45 кВт · 16 HP', '—', '29'], ['50 кВт · 18 HP', '—', '29'], ['61,5 кВт · 22 HP', '8,5', '!30']], 'gl c sm'),
    warn('Дозаправка більша за максимум — скорочуйте траси в проєкті і рахуйте заново. Заправляти «з запасом» не можна: ризик гідроудару.',
         'Extra charge above the maximum — shorten the piping in the design and recalculate. Never overcharge: risk of liquid slugging.')), 'fill')

# ================================================================ 20 Extra charge example
mx = max(k * l for _, k, l in CHG)
bars = ''.join('<div class="cg" style="animation-delay:%.2fs"><span class="cd">Ø%s</span><div class="cgb"><i style="--w:%.1f%%"></i></div><span class="cv">%d м × %s = <b>%s кг</b></span></div>' % (
    0.3 + i * 0.12, d, k * l / mx * 100, l, fmt(k, 3), fmt(k * l)) for i, (d, k, l) in enumerate([c for c in CHG if c[2]]))
bars_en = bars.replace(' м × ', ' m × ').replace(' кг</b>', ' kg</b>')
S('''%s%s<div class="split" style="grid-template-columns:1.25fr .75fr;gap:40px;align-items:start">
<div class="a card" style="padding:26px 30px"><div class="l-uk">%s</div><div class="l-en">%s</div><p class="cgt">%s</p></div>
<div class="grid a" style="gap:20px">%s%s</div></div>%s''' % (
    st('ref', ('приклад', 'example')), h2('Приклад: дозаправка системи з 15 ВБ', 'Example: extra charge of a 15-IDU system'),
    bars.replace('.', '.').replace(',', ','), bars_en.replace(',', '.').replace('0.3', '0.3'), T('Разом R = <b>%s кг</b>' % fmt(RTOT), 'Total R = <b>%s kg</b>' % fmt(RTOT).replace(',', '.')),
    kpi('58 %', 'дозаправки дає рідинна магістраль Ø25,4 довжиною 30 м', 'of the charge comes from the 30 m Ø25.4 liquid main', 'sm'),
    card('Висновок для проєкту', 'Design takeaway', [('Короткі магістралі великого діаметра важать більше, ніж десятки метрів відгалужень Ø9,52.', 'Short large-diameter mains weigh more than dozens of metres of Ø9.52 branches.'),
                                                     ('Ставте ЗБ ближче до центру навантаження: менше заправки — легше пройти перевірку концентрації.', 'Place the ODU near the load centre: less charge makes the concentration check easier.')], 'sm2'),
    note('Довжини рідинних труб — з прикладу Midea для системи V8 R410A з 15 канальними ВБ по 16 кВт (магістраль 30 м, ділянки по 3 м). Коефіцієнти кг/м ті самі, що в техданих EasyFit.',
         'Liquid pipe lengths are from a Midea example for a V8 R410A system with 15 ducted 16 kW IDUs (30 m main, 3 m sections). The kg/m factors match the EasyFit tech data.')), 'fill')

# ================================================================ 21 Leak concentration
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:40px;align-items:start">
<div class="grid a" style="gap:20px">%s%s%s</div>
<div class="grid a" style="gap:20px">%s%s%s</div></div>''' % (
    st('ref', ('безпека', 'safety')), h2('Витік R410A: перевірка найменшого приміщення', 'R410A leak: checking the smallest room'),
    '<div class="fx"><h3>%s</h3><p class="fm">A / B &lt; %s</p><p>%s</p></div>' % (
        T('Розрахунок з техданих (розділ 4.7)', 'Calculation from the tech data (section 4.7)'), T('0,44 кг/м³', '0.44 kg/m³'),
        T('A — уся заправка (табличка + дозаправка), кг. B — об’єм найменшого приміщення, куди може потрапити холодоагент, м³.',
          'A — whole system charge (nameplate + extra), kg. B — volume of the smallest room the refrigerant can reach, m³.')),
    '<div class="fx"><h3>%s</h3><p class="fm">%s = %s</p><p class="res">B<sub>min</sub> ≈ <b>%s</b></p></div>' % (
        T('EasyFit 61,5 кВт з максимальною дозаправкою', 'EasyFit 61.5 kW at maximum extra charge'), U('(8,5 + 30) / 0,44'), T('%s м³' % fmt(VMIN, 1), '%s m³' % fmt(VMIN, 1).replace(',', '.')),
        T('%d м³ ≈ 32 м² × 2,7 м' % round(VMIN), '%d m³ ≈ 32 m² × 2.7 m' % round(VMIN))),
    DOC('leak', 'Рис. 3-4.4: можливий сценарій витоку', 'Fig. 3-4.4: a possible leak scenario', 205),
    card('Якщо A / B ≥ 0,44 кг/м³', 'If A / B ≥ 0.44 kg/m³', [('Механічна вентиляція: постійна або від датчика витоку холодоагенту.', 'Mechanical ventilation: continuous or triggered by a refrigerant leak sensor.'),
                                                             ('Або поділ на менші системи, щоб зменшити заправку.', 'Or split into smaller systems to reduce the charge.')], 'sm2'),
    warn('R410A важчий за повітря: першими перевіряйте підвали, малі кабінети, санвузли, серверні.',
         'R410A is heavier than air: check basements, small offices, toilets and server rooms first.'),
    DOC('leakvent', 'Рис. 3-4.5: вентиляція від датчика витоку', 'Fig. 3-4.5: ventilation driven by a leak sensor', 205)), 'fill')

# ================================================================ 22 ODU placement: foundation and snow
S('''%s%s<div class="grid a" style="grid-template-columns:1fr 1.25fr 1.05fr;gap:20px;align-items:stretch">%s%s%s</div>
<div class="grid g3 a" style="gap:20px;margin-top:20px">%s%s%s</div>%s''' % (
    st('site', ('основа і сніг', 'base and snow')), h2('Розміщення ЗБ: основа, сніг, обслуговування', 'ODU placement: base, snow, service'),
    DOC('base', 'Рис. 3-2.2: бетонна основа', 'Fig. 3-2.2: concrete base', 170), DOC('snow', 'Рис. 3-3.8: снігозахист, основа h0 + 200 мм', 'Fig. 3-3.8: snow hoods, base h0 + 200 mm', 170),
    DOC('snowdir', 'Рис. 3-3.9: уздовж балок — так, поперек — ні', 'Fig. 3-3.9: along the beams — yes, across — no', 170),
    card('Основа', 'Base', [('Бетон або сталева рама, строго горизонтально; опора під передніми і задніми згинами шасі.', 'Concrete or steel frame, strictly level; supports under the front and rear chassis bends.'),
                            ('Труби знизу — основа вище 200 мм. 6 анкерів M8, дренажна канавка навколо.', 'Pipes out of the bottom — base over 200 mm. 6 × M8 anchors, a drain channel around.'),
                            ('Дах: перевірте несучу здатність (EasyFit 61,5 кВт — 234 кг).', 'Roof: check the load capacity (EasyFit 61.5 kW — 234 kg).')], 'sm2'),
    card('Сніг', 'Snow', [('Основа вище за сніговий покрив (h0 + 200 мм), козирки на вхід і вихід повітря.', 'Base above the snow depth (h0 + 200 mm), hoods on the air inlet and outlet.'),
                          ('У холодних районах — поздовжній фундамент ≥ 500 мм, блок уздовж, не поперек балок: піддон має вільно зливати.', 'In cold regions — longitudinal base ≥ 500 mm, unit along, not across the beams: the base pan must drain freely.')], 'sm2'),
    card('Місце і доступ', 'Location and access', [('Добра вентиляція і дренаж, якомога ближче до ВБ, без гарячих джерел, пилу, агресивних газів.', 'Good ventilation and drainage, as close to IDUs as possible, away from heat sources, dust, aggressive gases.'),
                                                   ('Відстані — за рисунками техданих; труби ззаду — справа ≥ 250 мм.', 'Clearances per the tech data figures; rear pipe outlet — ≥ 250 mm on the right.'),
], 'sm2'),
    note('Техдані EasyFit, ч. 3, розділи 2.1, 3.4, 3.5. Не вдається витримати відстані до стін — ставте повітровід на викид (наступний слайд).',
         'EasyFit tech data, part 3, sections 2.1, 3.4, 3.5. Cannot keep the wall clearances — fit a discharge duct (next slide).')), 'fill')

# ================================================================ 23 ODU ducts and ESP
S("""%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:40px;align-items:start">
<div class="grid a" style="gap:18px">%s%s%s</div>
<div class="grid a" style="gap:20px">%s%s</div></div>""" % (
    st('site', ('повітроводи', 'ducts')), h2('Повітровід на викид і напір вентилятора ЗБ', 'Discharge duct and ODU fan pressure'),
    '<div class="kp" style="display:grid;grid-template-columns:1fr 1fr;gap:16px">%s%s</div>' % (kpi('0–35 Па', 'стандартний напір вентилятора EasyFit', 'standard EasyFit fan static pressure'),
                                    kpi('35–80 Па', 'виконання з високим напором — під замовлення', 'high static version — to order')),
    table([('EasyFit', 'EasyFit'), ('Решітка, мм', 'Grille, mm'), ('Мін. повітровід, мм', 'Min duct, mm'), ('Витрата, м³/год', 'Airflow, m³/h')],
          [['25,2–33,5 кВт · 8–14 HP', '665', '!≥ 700', '11 800–12 500'], ['45–61,5 кВт · 16–22 HP', '793', '!≥ 820', '18 500–19 000']], 'gl c sm'),
    card('Як перевірити', 'How to check', [('Порахуйте опір повітроводу і решітки на номінальній витраті.', 'Calculate the duct and grille resistance at rated airflow.'),
                                           ('До 35 Па — стандартний блок; 35–80 Па — замовляйте високонапірний; більше — змінюйте трасу повітроводу.', 'Up to 35 Pa — standard unit; 35–80 Pa — order the high static one; more — reroute the duct.')], 'sm2'),
    card('Правила повітроводу', 'Duct rules', [('Окремий повітровід на кожен вентилятор; об’єднувати викиди паралельних блоків заборонено.', 'A separate duct for every fan; joining the discharges of parallel units is forbidden.'),
                                               ('Круглий гнучкий повітровід, гнучка вставка від вібрації, 8 саморізів на передню панель.', 'Round flexible duct, flexible connector against vibration, 8 self-tapping screws to the front panel.'),
                                               ('Жалюзі небажані; якщо потрібні — кут ламелей < 15°, живий переріз > 90 %.', 'Louvres are not recommended; if needed — blade angle < 15°, free area > 90 %.')], 'sm2'),
    DOC('fan22', 'Рис. 3-3.9: вентилятор 22HP, 0–80 Па', 'Fig. 3-3.9: 22HP fan, 0–80 Pa', 300, 'style="display:flex;gap:16px;align-items:end"')), 'fill')

# ================================================================ 24 Drainage
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:36px;align-items:start">
<div>%s%s%s</div>
<div class="grid a" style="gap:18px">%s%s</div></div>''' % (
    st('aux', ('дренаж', 'drainage')), h2('Дренаж конденсату: ухил, діаметри, сифони', 'Condensate drainage: slope, sizes, traps'),
    '<div class="fx a"><h3>%s</h3><p class="fm">%s</p><p class="res">%s = <b>18 %s</b></p></div>' % (T('Витрата конденсату: 2 л на 1 HP за годину', 'Condensate flow: 2 L per 1 HP per hour'),
        U('3 × 2 × 2 + 2 × 2 × 1,5'), T('Приклад: 3 блоки по 2 HP + 2 блоки по 1,5 HP', 'Example: 3 units of 2 HP + 2 units of 1.5 HP'), T('л/год', 'L/h')),
    table([('Горизонтальна труба', 'Horizontal pipe'), ('Ухил 1:50, л/год', 'Slope 1:50, L/h'), ('Ухил 1:100, л/год', 'Slope 1:100, L/h')],
          [['PVC25*', '39', '27'], ['PVC32*', '70', '50'],
           [('!PVC40 — мін. для головної', '!PVC40 — min for the main'), '125', '88'], ['PVC50', '247', '175'], ['PVC63', '473', '334']], 'gl c sm'),
    note('* Лише для відгалужень. Техдані EasyFit, табл. 3-6.1; вертикальні труби пропускають більше: PVC40 — 730 л/год.', '* Branches only. EasyFit tech data, table 3-6.1; vertical pipes carry more: PVC40 — 730 L/h.'),
    DOC('drainj', 'Рис. 3-6.2: відгалуження — у головну трубу зверху; дві горизонтальні труби на одному рівні не зводять', 'Fig. 3-6.2: branches enter the main from above; two horizontal pipes never meet at one level', 150),
    card('Правила', 'Rules', [('Ухил від ВБ ≥ 1:100 (1 см на 1 м); кілька коротких систем.', 'Slope from the IDUs ≥ 1:100 (1 cm per 1 m); several short systems.'),
                              ('Опори: 0,8–1,0 м гориз., 1,5–2,0 м верт.; повітровідвідник угорі.', 'Supports: 0.8–1.0 m horiz., 1.5–2.0 m vert.; air vent at the top.'),
                              ('Сифон висотою H > 50 мм для ВБ з великим розрідженням на виході піддону.', 'A trap with H > 50 mm for IDUs with strong negative pressure at the pan outlet.'),
                              ('Блоки з помпами — окрема система; після підйому одразу ухил униз.', 'Units with pumps — a separate system; slope down right after the lift.'),
                              ('Не з’єднувати з каналізацією чи зливовою; ізолювати від конденсату (> 10 мм).', 'Never join sewage or rainwater lines; insulate against condensation (> 10 mm).')], 'sm2')), 'fill')

# ================================================================ 25 Insulation
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:40px;align-items:start">
<div>%s%s<div style="margin-top:18px">%s</div></div>
<div class="grid a" style="gap:20px">%s%s%s</div></div>''' % (
    st('aux', ('теплоізоляція', 'insulation')), h2('Теплоізоляція холодильних труб', 'Refrigerant pipe insulation'),
    table([('Зовн. діаметр труби, мм', 'Pipe OD, mm'), ('RH < 80 %, мм', 'RH < 80 %, mm'), ('RH ≥ 80 %, мм', 'RH ≥ 80 %, mm')],
          [['6,35–38,1', '!15', '!20'], ['41,3–54,0', '!20', '!25']], 'gl c'),
    note('Мінімальна товщина, техдані EasyFit, табл. 3-7.1. У спекотному вологому середовищі — більше.', 'Minimum thickness, EasyFit tech data, table 3-7.1. In hot humid conditions — more.'),
    DOC('insul', 'Рис. 3-7.1: ізоляція з’єднань — вставка на 50–100 мм довша за проміжок', 'Fig. 3-7.1: joint insulation — an insert 50–100 mm longer than the gap', 300),
    card('Матеріал', 'Material', [('Рідинна труба — спінений поліетилен, що витримує 70 °C.', 'Liquid pipe — foamed polyethylene rated for 70 °C.'),
                                  ('Газова труба — спінений поліетилен, що витримує 120 °C: в опаленні вона гаряча.', 'Gas pipe — foamed polyethylene rated for 120 °C: it is hot in heating mode.')]),
    card('Монтаж', 'Installation', [('Газову і рідинну труби ізолюють окремо: інакше теплообмін між ними знижує ефективність.', 'Insulate gas and liquid pipes separately: heat exchange between them cuts efficiency.'),
                                    ('Стики без щілин, стрічку не натягувати туго. З’єднання ізолюють після опресовки.', 'No gaps at joints, do not wrap the tape tight. Joints are insulated after the pressure test.')], 'sm2'),
    card('Дренаж', 'Drains', [('Трубка класу B1 понад 10 мм до самого ВБ, приклеєна до нього; у стіні можна не ізолювати.', 'B1 class tube over 10 mm right up to the IDU, glued to it; no insulation needed inside walls.')], 'sm2')), 'fill')

# ================================================================ 26 Power and communication
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:36px;align-items:start">
<div>%s%s<div style="margin-top:18px">%s</div></div>
<div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('aux', ('електрика', 'wiring')), h2('Живлення і лінії зв’язку', 'Power supply and communication'),
    table([('ВБ у системі', 'IDUs in the system'), ('Зв’язок', 'Bus'), ('Кабель, мм²', 'Cable, mm²'), ('Довжина, м', 'Length, m')],
          [[('Усі V8, спільне живлення', 'All V8, common supply'), 'M1 M2 / P Q', '2 × 0,75', '2000 / 1200'], [('Усі V8, окреме живлення', 'All V8, separate supply'), 'M1 M2', '2 × 1,5', '600'],
           [('Є ВБ або ЗБ не серії V8', 'Any non-V8 IDU or ODU'), 'P Q E', '3 × 0,75', '1200']], 'gl c sm c2nw'),
    note('Техдані EasyFit, табл. 3-9.1. P Q / P Q E — послідовно від ЗБ до останнього ВБ, на останньому резистор 120 Ом, кільце заборонене; екран заземлити. M1 M2 (HyperLink) можна замкнути назад на ЗБ, з дотриманням полярності.',
         'EasyFit tech data, table 3-9.1. P Q / P Q E — daisy chain from the ODU to the last IDU, 120 Ω resistor on the last one, no ring; earth the shield. M1 M2 (HyperLink) may loop back to the ODU, observing polarity.'),
    DOC('pqe', 'Рис. 3-9.7: P Q E послідовно, резистор на останньому ВБ, спільне живлення ВБ', 'Fig. 3-9.7: P Q E daisy chain, resistor on the last IDU, common IDU supply', 230),
    card('Живлення', 'Power supply', [('ЗБ (380–415 В, 3N) і ВБ живлять від окремих ліній.', 'ODUs (380–415 V, 3N) and IDUs are fed from separate lines.'),
                                      ('Усі ВБ однієї системи — одна лінія з одним автоматом, ПЗВ і вимикачем: вмикаються і вимикаються разом.', 'All IDUs of one system — one line with one breaker, RCD and switch: they go on and off together.'),
                                      ('Чому: знеструмлений ВБ з відкритим ЕРВ обмерзає, а рідина повертається в компресор. Окреме живлення ВБ — лише з HyperLink M1 M2.', 'Why: an unpowered IDU with an open EEV freezes and liquid returns to the compressor. Separate IDU supply — only with HyperLink M1 M2.'),
                                      ('5 і більше ЗБ — додатковий ПЗВ. Кабелі зв’язку окремо від силових: 300 мм (до 10 А), 500 мм (10–50 А).', '5 or more ODUs — an extra RCD. Keep bus cables away from power: 300 mm (up to 10 A), 500 mm (10–50 A).')], 'sm2'),
    DOC('comm', 'Рис. 3-9.5: M1 M2 з’єднують з M1 M2, P Q — з P Q; змішувати не можна', 'Fig. 3-9.5: M1 M2 to M1 M2, P Q to P Q; never mix them', 200)), 'fill')

# ================================================================ 27 Designer checklist
take = [('Навантаження по приміщеннях і пік системи: ВБ — на пік приміщення, ЗБ — на пік системи.', 'Loads per room and system peak: IDUs to the room peak, ODU to the system peak.'),
        ('ВБ — за таблицею при WB у приміщенні; ЗБ — за CR 50–130 % і кількістю ВБ.', 'IDUs from the table at indoor WB; ODU by CR 50–130 % and IDU count.'),
        ('ЗБ: таблиця при фактичних t і CR, потім × K1, для тепла ще × обмерзання.', 'ODU: table at actual t and CR, then × K1, for heating also × frosting.'),
        ('Траса: ліміти довжин і перепадів, петлі, L1 за ЗБ, решта — за Σ індексів, рефнети U-типу і 500 мм.', 'Piping: length and height limits, traps, L1 by ODU, the rest by Σ indices, U-type joints and 500 mm.'),
        ('Дозаправка ≤ максимуму; A / B < 0,44 кг/м³ у найменшому приміщенні.', 'Extra charge ≤ maximum; A / B < 0.44 kg/m³ in the smallest room.'),
        ('Основа, сніг, повітровід ≤ 35 / 80 Па; дренаж 1:100; ізоляція 15–25 мм; одна лінія живлення ВБ.', 'Base, snow, duct ≤ 35 / 80 Pa; drain 1:100; insulation 15–25 mm; one IDU supply line.')]
S('%s%s<div class="tk a">%s</div>' % (tag('Висновки', 'Conclusions'), h2('Чек-лист проєктувальника', 'Designer checklist'),
                                      ''.join('<div class="ti"><em>%d</em><p>%s</p></div>' % (i + 1, T(u, e)) for i, (u, e) in enumerate(take))))

# ================================================================ 28 Q&A
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('30 хвилин', '30 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім тест на 12 запитань.', 'First your questions, then a 12-question test.')), 'divider')

# ================================================================ 29 Thanks
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:60px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('Техдані EasyFit і V8 PRO, бібліотеки Revit / DWG і допомога з підбором — у вашого менеджера Ромстал. Програму підбору розберемо окремим уроком.',
                                  'EasyFit and V8 PRO tech data, Revit / DWG libraries and selection support are available from your Romstal manager. The selection software is covered in a separate lesson.'), LOGO), 'divider')

CSS = ''.join(open(os.path.join(HERE, f)).read() for f in ('deck.css', 'lesson0.css', 'lesson3.css', 'lesson5.css', 'lesson6.css', 'lesson7.css'))
JS = open(os.path.join(HERE, 'deck.js')).read().replace(
    '<span class="l-uk">Урок 0 · Що таке VRF-система</span><span class="l-en">Lesson 0 · What is a VRF system</span>',
    '<span class="l-uk">Урок 2 · Підбір і проєктування VRF Midea V8</span><span class="l-en">Lesson 2 · Selecting and designing Midea V8 VRF</span>')
assert 'Урок 2' in JS
html = '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Урок 2. Підбір і проєктування VRF Midea V8 (EasyFit і V8 PRO)</title>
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
print('slides', len(slides), 'bytes', len(html), 'B', round(B, 2), 'C', round(C, 2), 'R', round(RTOT, 2), 'Vmin', round(VMIN, 1))
