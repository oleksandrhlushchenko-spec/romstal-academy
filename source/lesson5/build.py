#!/usr/bin/env python3
"""Урок 9 · Romstal EcoHeat 500 до 16 кВт: побутові теплові насоси повітря–вода. Запуск: python3 build.py [out.html]
Джерела: оглядовий каталог «Теплові насоси Romstal EcoHeat 2026» (Drive 1V1zrFW9UAtG8ttLOBG50AeYJ6dI7AW7M) — усі цифри моделей,
кодів, обв'язки й типової схеми; уточнення з українських техданих Midea: Arctic Split MHA-V4-16W (траса 2–30 м, перепад 20 м,
заправка R32, буфер ≥25/40 л, LWT приладів, конфігурації, T5stop) і R290 Arctic HT Mono (заправка R290, насос 9 м, бак 8 л, діапазони).
Стиль і навігація як в уроках 0–4 (deck.css + deck.js + lesson0.css + lesson3.css), додатки в lesson5.css.
Анімації — TECH(...) зі спільного tech.py.
Фото: img/split.webp і img/mono.webp (рендери Romstal EcoHeat 500); якщо їх немає, ставиться SVG-ілюстрація."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../common'))
from deck_lib import b64, card, h2, LOGO, note, page, S, slides, T, tag, TECH, TS  # noqa: E402
import schemes  # noqa: E402
import tech  # noqa: E402
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lesson5-ecoheat-16.html')


def en(x):
    if x.startswith('до '):
        x = 'up to ' + x[3:]
    x = re.sub(r'(\d),(\d)', r'\1.\2', x)
    for a, b in ((' кВт', ' kW'), ('кВт', 'kW'), (' мм', ' mm'), (' м³/год', ' m³/h'), (' м²', ' m²'), (' м', ' m'), (' кг', ' kg'),
                 (' л', ' L'), (' бар', ' bar'), (' дБА', ' dBA'), (' В', ' V'), (' Гц', ' Hz'), ('до ', 'to '), (' ф', ' ph')):
        x = x.replace(a, b)
    return x


def U(x):
    return x if en(x) == x else T(x, en(x))


def cell(c):
    return T(*c) if isinstance(c, tuple) else U(c)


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
    """fallback illustration of an outdoor unit (split / mono)"""
    if kind == 'split':
        body = ('<rect x="20" y="40" width="440" height="330" rx="22" class="u-b"/><rect x="40" y="62" width="400" height="286" rx="14" class="u-f"/>'
                '<circle cx="210" cy="205" r="118" class="u-g"/>' + ''.join('<path d="M210 205 L%d %d" class="u-bl"/>' % (210 + 110 * c, 205 + 110 * s) for c, s in ((1, 0), (-.5, .87), (-.5, -.87))) +
                '<circle cx="210" cy="205" r="20" class="u-h"/><rect x="360" y="90" width="56" height="230" rx="8" class="u-s"/>'
                '<rect x="200" y="378" width="80" height="14" rx="4" class="u-l"/>'
                '<rect x="510" y="70" width="190" height="290" rx="18" class="u-b"/><rect x="540" y="110" width="130" height="60" rx="8" class="u-d"/>'
                '<text x="605" y="148" class="u-t">65°C</text><text x="605" y="330" class="u-t sm">HB-A</text>')
        vb = '0 0 720 400'
    else:
        body = ('<rect x="20" y="30" width="660" height="340" rx="22" class="u-b"/><rect x="40" y="52" width="440" height="296" rx="14" class="u-f"/>'
                '<circle cx="260" cy="200" r="122" class="u-g"/>' + ''.join('<path d="M260 200 L%d %d" class="u-bl"/>' % (260 + 112 * c, 200 + 112 * s) for c, s in ((1, 0), (-.5, .87), (-.5, -.87))) +
                '<circle cx="260" cy="200" r="20" class="u-h"/><rect x="510" y="70" width="140" height="80" rx="10" class="u-d"/>'
                '<text x="580" y="122" class="u-t">75°C</text><text x="580" y="300" class="u-t sm">R290</text>')
        vb = '0 0 700 400'
    return '<svg class="unit" viewBox="%s">%s</svg>' % (vb, body)


def prod(kind, h, cu, ce):
    p = os.path.join(HERE, 'img', kind + '.webp')
    inner = '<img src="%s" alt="">' % b64(p, 'image/webp') if os.path.exists(p) else unit_svg(kind)
    return '<div class="pfig a" style="height:%dpx">%s<span class="fc">%s</span></div>' % (h, inner, T(cu, ce))


SEC = {
    'in': ('Вступ', 'Introduction'),
    'base': ('Основи', 'Basics'),
    'line': ('Модельний ряд', 'Lineup'),
    'sp': ('Arctic Split R32', 'Arctic Split R32'),
    'mo': ('Arctic Mono R290', 'Arctic Mono R290'),
    'des': ('Підбір', 'Selection'),
    'hyd': ('Обв’язка', 'Hydronics'),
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
  <h1 class="a" style="margin-top:50px;font-size:84px">Romstal EcoHeat 500<br><span class="c" style="font-size:.56em;line-height:1.15;display:inline-block;margin-top:14px">%s</span></h1>
  <p class="lead a" style="margin-top:30px">%s</p>
  <div class="bdgs a" style="margin-top:40px">%s%s%s%s</div>
 </div>
 <div class="hero a">%s</div>
</div>''' % (tag('Урок 9 · Теплові насоси', 'Lesson 9 · Heat pumps', 'grad'),
             T('теплові насоси повітря–вода до 16 кВт', 'air-to-water heat pumps up to 16 kW'),
             T('Arctic Split R32 і Arctic Mono R290 для приватних будинків: як читати характеристики, чим відрізняються спліт і моноблок, як підібрати насос і що потрібно для обв’язки',
               'Arctic Split R32 and Arctic Mono R290 for private houses: how to read the ratings, how split and monoblock differ, how to size the heat pump and what the hydronics need'),
             badge('8–16', 'кВт', 'kW'), badge('+75°C', 'вода', 'water'), badge('−25°C', 'обігрів', 'heating'), badge('A+++', 'при 35 °C', 'at 35 °C'),
             prod('mono', 560, 'EcoHeat 500 Arctic Mono R290', 'EcoHeat 500 Arctic Mono R290')), 'title')

# ================================================================ 2 Agenda
agenda = [('5', 'Як працює і як читати паспорт', 'How it works and how to read ratings'), ('5', 'Лінійка до 16 кВт: спліт чи моноблок', 'Lineup up to 16 kW: split or monoblock'),
          ('9', 'Arctic Split R32', 'Arctic Split R32'), ('9', 'Arctic Mono R290', 'Arctic Mono R290'),
          ('8', 'Підбір і гаряча вода', 'Sizing and hot water'), ('9', 'Обв’язка, AquaLink, типова схема', 'Hydronics, AquaLink, typical layout')]
ag = ''.join('<div class="ag"><em>%s\'</em>%s</div>' % (m, T(u, e)) for m, u, e in agenda)
S('%s%s<div class="agenda a">%s</div><div class="ag qa a" style="margin-top:26px;max-width:820px"><em>15\'</em>%s</div>' % (
    tag('План уроку · 1 год', 'Lesson plan · 1 h'), h2('Що розберемо сьогодні', 'What we will cover today'), ag,
    T('Запитання та тест', 'Q&A and test')))

# ================================================================ 3 How an air-to-water heat pump works
S('''%s%s<div class="a">%s</div>
<div class="grid g3 a" style="gap:22px;margin-top:24px">%s%s%s</div>''' % (
    st('base'), h2('Як працює тепловий насос повітря–вода', 'How an air-to-water heat pump works'), schemes.hp_cycle(),
    kpi('1 → 3–5', 'кВт електрики дають 3–5 кВт тепла: решту насос бере з повітря', 'kW of electricity give 3–5 kW of heat: the rest comes from the air'),
    kpi('COP', 'миттєва ефективність у конкретній точці, наприклад A7W35', 'instant efficiency at a given point, e.g. A7W35'),
    kpi('SCOP', 'сезонна ефективність за весь опалювальний сезон, з неї клас A+++', 'seasonal efficiency over the whole heating season, gives the A+++ class')), 'sch')

# ================================================================ 4 How to read ratings
pts = [('A7W35', '+7 °C', '35 °C', 8.4, 5.0), ('A2W35', '+2 °C', '35 °C', 7.1, 3.85), ('A−7W35', '−7 °C', '35 °C', 7.0, 3.0), ('A−7W55', '−7 °C', '55 °C', 6.9, 2.15)]
bars = ''
for i, (p, a, w, q, c) in enumerate(pts):
    bars += ('<div class="rb" style="animation-delay:%.2fs"><div class="rq"><i style="--h:%.1f%%"></i><b>%s</b></div><div class="rc"><i style="--h:%.1f%%"></i><b>%s</b></div>'
             '<em>%s</em><small>%s</small></div>') % (0.3 + i * 0.15, q / 9 * 100, U(('%.1f' % q).replace('.', ',') + ' кВт'), c / 5.5 * 100,
                                                      ('COP %s' % ('%.2f' % c).rstrip('0').rstrip('.')).replace('.', ','), p, T('повітря %s, вода %s' % (a, w), 'air %s, water %s' % (a, w)))
S('''%s%s<div class="split" style="grid-template-columns:1.15fr .85fr;gap:44px;align-items:start">
<div class="a card" style="padding:26px 30px"><div class="rbs">%s</div><p class="lvcap">%s</p></div>
<div class="grid a" style="gap:20px">%s%s%s</div></div>''' % (
    st('base'), h2('Як читати паспорт: A7W35, A−7W55, A35W18', 'How to read ratings: A7W35, A−7W55, A35W18'), bars,
    T('<b class="c1">Потужність</b> і <b class="c2">COP</b> Arctic Mono R290 8 кВт за каталогом EcoHeat 2026.', '<b class="c1">Capacity</b> and <b class="c2">COP</b> of Arctic Mono R290 8 kW per the EcoHeat 2026 catalogue.'),
    card('A = повітря, W = вода', 'A = air, W = water', [('A7W35: надворі +7 °C, вода на виході 35 °C (тепла підлога).', 'A7W35: +7 °C outdoors, 35 °C leaving water (underfloor).'),
                                                       ('A−7W55: мороз −7 °C і вода 55 °C (радіатори) — найважча точка в каталозі.', 'A−7W55: −7 °C frost and 55 °C water (radiators): the hardest point in the catalogue.')], 'sm2'),
    card('Що це означає', 'What it means', [('Чим холодніше надворі і гарячіша вода, тим менший COP.', 'The colder outside and the hotter the water, the lower the COP.'),
                                            ('Порівнюйте моделі тільки в однакових точках.', 'Compare models only at the same rating points.')], 'sm2'),
    card('Охолодження', 'Cooling', [('A35W7: вода 7 °C для фанкойлів. A35W18: 18 °C для підлоги, EER вищий.', 'A35W7: 7 °C water for fan coils. A35W18: 18 °C for the floor, higher EER.')], 'sm2')), 'fill rd')

# ================================================================ 5 Lineup up to 16 kW
lineup = [
    ('Arctic Split R32', 'Arctic Split R32', ('настінний гідромодуль', 'wall-mounted hydro module'), '8,5 · 12 · 12 (3 ф) · 16,5', '65', ('81PC1012–1015', '81PC1012–1015')),
    ('Arctic Split R32 All-in-One', 'Arctic Split R32 All-in-One', ('підлоговий модуль з бойлером 190 / 240 л', 'floor-standing module with a 190 / 240 L tank'), '10 · 16', '65', ('81PC1027–1028', '81PC1027–1028')),
    ('Arctic Mono R290', 'Arctic Mono R290', ('моноблок, уся гідравліка в зовнішньому блоці', 'monoblock, all hydronics in the outdoor unit'), '8 · 12 · 16', '75', ('81PC1034–1036', '81PC1034–1036')),
]
cards = ''
for i, (u, e, (du, de), kw, t, (cu, ce)) in enumerate(lineup):
    cards += '<div class="ln" style="animation-delay:%.2fs"><h3>%s</h3><p>%s</p><div class="lnk"><div><b>%s</b><span>%s</span></div><div><b>+%s °C</b><span>%s</span></div></div><small>%s</small></div>' % (
        0.3 + i * 0.15, T(u, e), T(du, de), U(kw), T('кВт', 'kW'), t, T('макс. вода', 'max water'), T('Коди ' + cu, 'Codes ' + ce))
S('''%s%s<div class="split" style="grid-template-columns:1.25fr .75fr;gap:40px;align-items:center">
<div class="lns a">%s</div>
<div class="grid a" style="gap:20px">%s%s</div></div>%s''' % (
    st('line'), h2('Лінійка EcoHeat 500 до 16 кВт', 'EcoHeat 500 lineup up to 16 kW'), cards,
    prod('split', 250, 'Arctic Split R32', 'Arctic Split R32'), prod('mono', 250, 'Arctic Mono R290', 'Arctic Mono R290'),
    note('Усі моделі: опалення, охолодження і ГВП, обігрів до −25 °C, клас A+++ при 35 °C. Живлення 8–12 кВт 220–240 В, 12 (3 ф) і 16 кВт 380–400 В; Mono 12 і 16 кВт тільки 380–400 В.',
         'All models: heating, cooling and DHW, heating down to −25 °C, A+++ class at 35 °C. Power 8–12 kW 220–240 V, 12 (3 ph) and 16 kW 380–400 V; Mono 12 and 16 kW 380–400 V only.')))

# ================================================================ 6 Split vs Mono
S('%s%s%s%s' % (st('line'), h2('Спліт чи моноблок: що обрати', 'Split or monoblock: which to choose'), table(
    [('Параметр', 'Parameter'), 'Arctic Split R32', 'Arctic Mono R290'],
    [[('Що йде між блоками', 'What runs between the units'), ('Фреонова траса 3/8″ + 5/8″', 'Refrigerant piping 3/8″ + 5/8″'), ('Вода або антифриз, фреон тільки надворі', 'Water or antifreeze, refrigerant stays outdoors')],
     [('Замерзання при відключенні світла', 'Freezing during a power cut'), ('Не загрожує: води надворі немає', 'No risk: no water outdoors'), ('Потрібен захист: антифриз або теплообмінник', 'Protection needed: antifreeze or a plate heat exchanger')],
     [('Макс. температура води', 'Max water temperature'), '+65 °C', ('<b>+75 °C</b> (при −10 °C надворі)', '<b>+75 °C</b> (at −10 °C outdoors)')],
     [('Холодоагент', 'Refrigerant'), ('R32, GWP 675', 'R32, GWP 675'), ('R290 (пропан), GWP 3', 'R290 (propane), GWP 3')],
     [('Монтаж', 'Installation'), ('Холодильник: вальцювання, вакуум, траса 2–30 м', 'Refrigeration tech: flaring, vacuum, piping 2–30 m'), ('Сантехнік: тільки гідравліка і електрика', 'Plumber: only hydronics and wiring')],
     [('У будинку', 'Indoors'), ('Гідромодуль на стіні або All-in-One з бойлером', 'Wall hydro module or All-in-One with tank'), ('Нічого, або гідромодуль AquaLink', 'Nothing, or an AquaLink hydro module')],
     [('Коли обирати', 'When to choose'), ('Нові будинки, де важливий захист від замерзання', 'New houses where freeze safety matters'), ('Заміна котла, старі радіатори, швидкий монтаж', 'Boiler replacement, old radiators, quick installation')]], 'vs2 gl'),
    note('Обидва типи працюють з теплою підлогою, радіаторами, фанкойлами і бойлером ГВП. Вирішують температура системи, хто монтує і чи можливе тривале відключення електрики.',
         'Both types work with underfloor heating, radiators, fan coils and a DHW tank. The decision comes down to system temperature, who installs it and whether long power cuts are likely.')), 'fill')

# ================================================================ 7 R290 vs R32
TECH('gwp', (SEC['line'][0] + ' · холодоагент', SEC['line'][1] + ' · refrigerant'), ('R32 і R290: вплив на клімат', 'R32 and R290: climate impact'))

# ================================================================ 8 Arctic Split: overview
S('''%s%s<div class="split" style="grid-template-columns:.9fr 1.1fr;gap:44px;align-items:center">
%s
<div><div class="kp a">%s%s%s%s</div></div></div>%s''' % (
    st('sp'), h2('Arctic Split R32: між блоками тільки фреон', 'Arctic Split R32: only refrigerant between the units'),
    prod('split', 560, 'Зовнішній блок Arctic Split R32', 'Arctic Split R32 outdoor unit'),
    kpi('All DC', 'інверторні компресор, вентилятор і циркуляційний насос', 'inverter compressor, fan and circulation pump'),
    kpi('+65 °C', 'вода на виході; обігрів до −25 °C надворі', 'leaving water; heating down to −25 °C outdoors'),
    kpi('A+++ / A++', 'клас енергоефективності при воді 35 °C / 50 °C', 'energy class at 35 °C / 50 °C water'),
    kpi('SmartHome', 'застосунок, Modbus, дистанційне оновлення ПЗ, дві зони опалення', 'app, Modbus, remote firmware update, two heating zones'),
    note('Компресор з рідинним впорскуванням розроблений для R32: тримає потужність у мороз. Керування з пульта: сенсорні кнопки, коди помилок, багатомовне меню, FAQ.',
         'The liquid-injection compressor is designed for R32 and holds its capacity in frost. Controller: touch buttons, error codes, multilingual menu, FAQ.')))

# ================================================================ 9 Split table (wall hydro module)
S('%s%s%s%s' % (st('sp', ('настінний гідромодуль', 'wall hydro module')), h2('Arctic Split R32 з настінним гідромодулем', 'Arctic Split R32 with wall-mounted hydro module'), table(
    [('Модифікація', 'Version'), '8,5 кВт', '12 кВт', '12 кВт · 3 ф', '16,5 кВт'],
    [[('Код товару', 'Item code'), '81PC1012', '81PC1013', '81PC1014', '81PC1015'],
     [('Тепло, кВт (COP) A7W35', 'Heating, kW (COP) A7W35'), '8,3 (5,2)', '14,6 (4,69)', '14,6 (4,69)', '16,8 (4,43)'],
     [('Тепло, кВт (COP) A2W35', 'Heating, kW (COP) A2W35'), '8,49 (3,77)', '12 (3,48)', '12 (3,48)', '14,3 (3,34)'],
     [('Тепло, кВт (COP) A−7W35', 'Heating, kW (COP) A−7W35'), '7,27 (3,21)', '11 (2,83)', '11 (2,83)', '13,9 (2,67)'],
     [('Тепло, кВт (COP) A−7W55', 'Heating, kW (COP) A−7W55'), '6,22 (2,03)', '10,6 (2,02)', '10,6 (2,02)', '12,6 (2)'],
     [('Холод, кВт (EER) A35W7 / A35W18', 'Cooling, kW (EER) A35W7 / A35W18'), '7,4 (3,38) / 8,4 (5,05)', '11,6 (2,75) / 12 (4)', '11,6 (2,75) / 12 (4)', '14 (2,45) / 14,9 (3,4)'],
     [('Живлення, В', 'Power supply, V'), '220–240', '220–240', '380–400', '380–400'],
     [('Електронагрівач, кВт', 'Backup heater, kW'), '3', '3', '9', '9'],
     [('Зовн. блок В×Ш×Г, мм / кг', 'Outdoor unit H×W×D, mm / kg'), '1118×865×523 / 75', '1118×865×523 / 97', '1118×865×523 / 112', '1118×865×523 / 112'],
     [('Гідромодуль В×Ш×Г, мм / кг', 'Hydro module H×W×D, mm / kg'), '420×790×270 / 37', '420×790×270 / 37', '420×790×270 / 39', '420×790×270 / 39']], 'gl sm c'),
    note('Дані каталогу EcoHeat 2026. Макс. вода +65 °C, робочий діапазон −25…+43 °C.', 'EcoHeat 2026 catalogue data. Max water +65 °C, operating range −25…+43 °C.')), 'fill')

# ================================================================ 10 All-in-One
S('''%s%s<div class="split" style="grid-template-columns:1.2fr .8fr;gap:44px;align-items:start">
<div>%s</div>
<div class="grid a" style="gap:22px">%s%s</div></div>''' % (
    st('sp', ('All-in-One', 'All-in-One')), h2('All-in-One: гідромодуль і бойлер в одному корпусі', 'All-in-One: hydro module and DHW tank in one cabinet'), table(
        [('Модифікація', 'Version'), '10 кВт', '16 кВт'],
        [[('Код товару', 'Item code'), '81PC1027', '81PC1028'],
         [('Тепло, кВт (COP) A7W35', 'Heating, kW (COP) A7W35'), '10,3 (4,93)', '16,8 (4,43)'],
         [('Тепло, кВт (COP) A−7W35', 'Heating, kW (COP) A−7W35'), '8,31 (3,11)', '13,9 (2,67)'],
         [('Тепло, кВт (COP) A−7W55', 'Heating, kW (COP) A−7W55'), '7,05 (1,97)', '12,6 (2)'],
         [('Холод, кВт (EER) A35W7', 'Cooling, kW (EER) A35W7'), '8,2 (3,3)', '14 (2,45)'],
         [('Живлення, В', 'Power supply, V'), '220–240', '380–400'],
         [('Об’єм бойлера, л', 'Tank volume, L'), '<b>190</b>', '<b>240</b>'],
         [('Внутр. модуль В×Ш×Г, мм', 'Indoor module H×W×D, mm'), '600×1683×600', '600×1943×600'],
         [('Маса внутр. / зовн., кг', 'Weight indoor / outdoor, kg'), '140 / 75', '159 / 97']], 'gl c'),
    card('Коли це найкраще рішення', 'When it is the best choice', [('Новий будинок, де під котельню є 0,4 м² підлоги.', 'A new house with 0.4 m² of floor space for the plant room.'),
                                                                     ('Не треба окремо підбирати й обв’язувати бойлер ГВП.', 'No separate DHW tank to select and pipe.'),
                                                                     ('Монтаж швидший: гідравліка зібрана на заводі.', 'Faster installation: hydronics are factory-assembled.')]),
    card('Що врахувати', 'What to consider', [('Висота 1,7–1,9 м і маса 140–159 кг без води.', 'Height 1.7–1.9 m, weight 140–159 kg empty.'),
                                              ('Коли гарячої води треба більше 240 л, беріть настінний модуль і окремий бойлер Vision.', 'If more than 240 L of hot water is needed, use the wall module and a separate Vision tank.')], 'sm2')), 'fill')

# ================================================================ 11–13 Split animations
TECH('modes3', (SEC['sp'][0] + ' · три режими', SEC['sp'][1] + ' · three modes'), ('Три режими: опалення, гаряча вода, охолодження', 'Three modes: heating, hot water, cooling'))
TECH('lqi', (SEC['sp'][0] + ' · компресор', SEC['sp'][1] + ' · compressor'), ('Рідинне впорскування: потужність у мороз', 'Liquid injection: capacity in frost'))
TECH('water', (SEC['sp'][0] + ' · до +65 °C', SEC['sp'][1] + ' · up to +65 °C'), ('Температура подачі до +65 °C', 'Supply temperature up to +65 °C'), mx=65, odu='mono')

# ================================================================ 14 Split installation
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:44px;align-items:start">
<div>%s<div class="grid g2 a" style="gap:20px;margin-top:24px">%s%s</div></div>
<div class="grid a" style="gap:22px">%s%s</div></div>''' % (
    st('sp', ('монтаж', 'installation')), h2('Монтаж спліта: траса, заправка, гідромодуль', 'Split installation: piping, charge, hydro module'),
    table([('Параметр', 'Parameter'), '8 кВт', '12–16 кВт'],
          [[('Рідина / газ, мм', 'Liquid / gas, mm'), '9,52 / 15,9', '9,52 / 15,9'],
           [('Довжина траси, м', 'Piping length, m'), '2–30', '2–30'],
           [('Перепад висот, м', 'Height difference, m'), '20', '20'],
           [('Заводська заправка R32, кг', 'Factory R32 charge, kg'), '1,65', '1,84'],
           [('Мін. буфер (техдані), л', 'Min. buffer (tech data), L'), '≥ 25', '≥ 40']], 'gl lim'),
    kpi('9 м', 'напір насоса гідромодуля', 'hydro module pump head', 'sm'), kpi('8 л', 'вбудований розширювальний бак', 'built-in expansion tank', 'sm'),
    card('Комплектуючі Romstal', 'Romstal accessories', [('Мідні труби в ізоляції: 3/8″ (40TC9902, бухта 50 м) і 5/8″ (40TC9904, бухта 25 м).', 'Insulated copper pipe: 3/8″ (40TC9902, 50 m coil) and 5/8″ (40TC9904, 25 m coil).'),
                                                         ('Підставка під зовнішній блок до 150 кг: 73TG5043.', 'Outdoor unit stand up to 150 kg: 73TG5043.'),
                                                         ('Триходовий клапан з приводом на бойлер ГВП: DN25 для 8 кВт, DN32 для 12–16 кВт.', 'Motorised 3-way valve to the DHW tank: DN25 for 8 kW, DN32 for 12–16 kW.')]),
    card('Для проєктувальника', 'For the designer', [('Довга траса і перепад висот зменшують потужність: перевіряйте за таблицями техданих.', 'Long piping and height difference reduce capacity: check with the tech data tables.'),
                                                     ('Між блоками тільки фреон, тож при відключенні світла зовнішній контур не замерзне.', 'Only refrigerant runs between the units, so the outdoor circuit cannot freeze during a power cut.')], 'sm2')), 'fill')

# ================================================================ 15 Arctic Mono: overview
S('''%s%s<div class="split" style="grid-template-columns:.9fr 1.1fr;gap:44px;align-items:center">
%s
<div><div class="kp a">%s%s%s%s</div></div></div>%s''' % (
    st('mo'), h2('Arctic Mono R290: усе в одному зовнішньому блоці', 'Arctic Mono R290: everything in one outdoor unit'),
    prod('mono', 560, 'Моноблок 8 / 12 / 16 кВт', 'Monoblock 8 / 12 / 16 kW'),
    kpi('+75 °C', 'вода при −10 °C надворі, +55 °C при −25 °C', 'water at −10 °C outdoors, +55 °C at −25 °C'),
    kpi('R290', 'природний холодоагент: GWP 3, ODP 0', 'natural refrigerant: GWP 3, ODP 0'),
    kpi('A+++ / A++', 'клас енергоефективності при воді 35 °C / 55 °C', 'energy class at 35 °C / 55 °C water'),
    kpi('Wi-Fi', 'вбудований, Modbus, копіювання налаштувань через USB', 'built-in, Modbus, settings copy via USB'),
    note('Передня сервісна панель і висувний інверторний блок керування спрощують діагностику. Захист від замерзання і перегрівання при недостатній циркуляції.',
         'A front service panel and a pull-out inverter control box make diagnostics easier. Protection against freezing and overheating at low flow.')))

# ================================================================ 16 Mono table
S('%s%s%s%s' % (st('mo'), h2('Arctic Mono R290: технічні характеристики', 'Arctic Mono R290: specifications'), table(
    [('Модифікація', 'Version'), '8 кВт', '12 кВт', '16 кВт'],
    [[('Код товару', 'Item code'), '81PC1034', '81PC1035', '81PC1036'],
     [('Код виробника', 'Manufacturer code'), 'RHC-V8WD2N7-E30', 'RHC-V12WD2RN7-ER90', 'RHC-V16WD2RN7-ER90'],
     [('Тепло, кВт (COP) A7W35', 'Heating, kW (COP) A7W35'), '8,4 (5)', '12 (4,8)', '15 (4,4)'],
     [('Тепло, кВт (COP) A2W35', 'Heating, kW (COP) A2W35'), '7,1 (3,85)', '9,1 (3,8)', '12,8 (3,2)'],
     [('Тепло, кВт (COP) A−7W35', 'Heating, kW (COP) A−7W35'), '7 (3)', '10 (2,8)', '12,7 (2,5)'],
     [('Тепло, кВт (COP) A−7W55', 'Heating, kW (COP) A−7W55'), '6,9 (2,15)', '10,4 (2,15)', '12,4 (2,05)'],
     [('Холод, кВт (EER) A35W7 / A35W18', 'Cooling, kW (EER) A35W7 / A35W18'), '7,5 (3,45) / 8,5 (5,15)', '11,5 (3,05) / 12 (4,5)', '14 (2,75) / 16 (3,9)'],
     [('Живлення, В', 'Power supply, V'), '220–240', '380–400', '380–400'],
     [('Електронагрівач, кВт', 'Backup heater, kW'), '3', '9', '9'],
     [('В×Ш×Г, мм / маса, кг', 'H×W×D, mm / weight, kg'), '1385×865×523 / 117', '1385×865×523 / 142', '1385×865×523 / 142']], 'gl sm c'),
    note('Дані каталогу EcoHeat 2026. Макс. вода +75 °C. Заправка R290 за техданими: близько 1,1 кг (8 кВт) і 1,25 кг (12–16 кВт), увесь контур у зовнішньому блоці.',
         'EcoHeat 2026 catalogue data. Max water +75 °C. R290 charge per tech data: about 1.1 kg (8 kW) and 1.25 kg (12–16 kW), the whole circuit is inside the outdoor unit.')), 'fill')

# ================================================================ 17–18 Mono animations
TECH('water', (SEC['mo'][0] + ' · до +75 °C', SEC['mo'][1] + ' · up to +75 °C'), ('Температура подачі до +75 °C: заміна котла', 'Supply temperature up to +75 °C: boiler replacement'), mx=75, odu='mono', note=('при −10 °C надворі', 'at −10 °C outdoors'))
TECH('rng', (SEC['mo'][0] + ' · робочий діапазон', SEC['mo'][1] + ' · operating range'), ('Робочий діапазон −25…+46 °C', 'Operating range −25…+46 °C'),
     modes=[(tech.OPAL, -25, 43), (tech.DHW, -25, 46), (tech.COOL, -5, 46)], both=(-5, 43, ('усі три режими', 'all three modes')), ticks=(-25, -5, 43),
     cards=[(('Мороз', 'Frost'), ('Опалення до −25 °C', 'Heating down to −25 °C'), '−25 °C', tech.B, ('мінімум в опаленні та ГВП', 'minimum in heating and DHW')),
            (('Міжсезоння', 'Mid-season'), ('Усі три режими', 'All three modes'), '−5…+43 °C', tech.O, ''),
            (('Спека', 'Heat'), ('Охолодження до +46 °C', 'Cooling up to +46 °C'), '+46 °C', tech.R, ('максимум в охолодженні та ГВП', 'maximum in cooling and DHW'))],
     src=('Дані каталогу EcoHeat 2026', 'EcoHeat 2026 catalogue data'), odu='mono', name=('тепловий насос', 'heat pump'))

# ================================================================ 19 Mono installation
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:44px;align-items:start">
<div class="grid a" style="gap:22px">%s%s</div>
<div class="grid a" style="gap:22px">%s%s</div></div>''' % (
    st('mo', ('монтаж', 'installation')), h2('Монтаж моноблока: захист від замерзання', 'Monoblock installation: freeze protection'),
    card('Що підключають', 'What gets connected', [('Тільки воду, живлення і керування. Фреонових трас немає, холодильник на об’єкті не потрібен.', 'Only water, power and control. No refrigerant piping, no refrigeration tech needed on site.'),
                                                   ('Підключення по воді G1 1/4″, у блоці насос з напором 9 м і розширювальний бак 8 л.', 'Water connection G1 1/4″, a pump with 9 m head and an 8 L expansion tank inside the unit.'),
                                                   ('Підставка під зовнішній блок до 260 кг: 73TG5186.', 'Outdoor unit stand up to 260 kg: 73TG5186.')]),
    card('Пропан залишається надворі', 'Propane stays outdoors', [('Увесь контур R290 заправлений на заводі і не заходить у будинок.', 'The whole R290 circuit is factory-charged and never enters the house.'),
                                                                    ('Місце встановлення і відстані до вікон, дверей і приямків — за інструкцією з монтажу.', 'Location and clearances to windows, doors and pits per the installation manual.')], 'sm2'),
    '<div class="warn"><b>!</b><p>%s</p></div>' % (
        T('Якщо взимку зникне світло, насос зупиниться, і вода в блоці та трубах на вулиці замерзне. Тому контур моноблока заповнюють антифризом або відділяють від будинку пластинчастим теплообмінником.',
          'If power is lost in winter, the pump stops and the water in the unit and the outdoor pipes freezes. So the monoblock loop is filled with antifreeze or separated from the house by a plate heat exchanger.')),
    table([('Теплообмінник Romstal', 'Romstal heat exchanger'), '8 кВт', '12 кВт', '16 кВт'],
          [[('Код', 'Code'), '73B 2002', '73B 2004', '73B 2006'],
           [('Насос вторинного контуру', 'Secondary pump'), 'EVOSTA3 80/180X', 'EVOSTA3 80/180X', 'EVOPLUS 60/180 M'],
           [('Режим', 'Mode'), ('тепло і холод', 'heat and cool'), ('тепло і холод', 'heat and cool'), ('тепло і холод', 'heat and cool')]], 'gl c sm')), 'fill')

# ================================================================ 20 Selection workflow
steps = [('Тепловтрати', 'Heat loss', 'Розрахунок будинку при розрахунковій температурі надворі', 'Building calculation at the design outdoor temperature'),
         ('Температура води', 'Water temperature', 'Підлога 30–35 °C, фанкойли 30–45 °C, НТ-радіатори 40–50 °C. Беріть найвищу з потрібних', 'Underfloor 30–35 °C, fan coils 30–45 °C, LT radiators 40–50 °C. Take the highest needed'),
         ('Конфігурація', 'Configuration', 'Тільки ТН, ТН + електронагрівач або ТН + котел', 'HP only, HP + backup heater or HP + boiler'),
         ('Попередній вибір', 'First pick', 'Модель за номінальною потужністю', 'Model by nominal capacity'),
         ('Поправки', 'Corrections', 'Потужність при морозі і температурі води: точки A−7W35, A−7W55', 'Capacity at frost and water temperature: A−7W35, A−7W55 points'),
         ('Перевірка', 'Check', 'Скоригована потужність ≥ навантаження? Ні — більша модель або догрів', 'Corrected capacity ≥ load? If not, a larger model or backup heat'),
         ('ГВП', 'DHW', 'Бойлер з великим змійовиком і ТЕН для догріву', 'Tank with a large coil and an immersion heater'),
         ('Обв’язка', 'Hydronics', 'Буфер, клапани, насосні групи, захист від замерзання', 'Buffer, valves, pump groups, freeze protection')]
S('%s%s<div class="steps a">%s</div>%s' % (
    st('des'), h2('Порядок підбору теплового насоса', 'Heat pump sizing workflow'),
    ''.join('<div class="stp" style="animation-delay:%.2fs"><em>%d</em><h3>%s</h3><p>%s</p></div>' % (0.3 + i * 0.1, i + 1, T(a, b), T(c, d)) for i, (a, b, c, d) in enumerate(steps)),
    note('За техданими Midea Arctic: що нижча температура води, то вищий COP. Тому прилади підбирають так, щоб насос працював з якомога холоднішою водою, а погодозалежну криву налаштовують під будинок.',
         'Per Midea Arctic tech data: the lower the water temperature, the higher the COP. So emitters are chosen for the coldest possible water, and the weather curve is tuned to the house.')), 'big')

# ================================================================ 21 Bivalent point (chart + example)
X0, X1, Y0, Y1 = 90, 860, 470, 40   # plot box


def xp(t):  # outdoor temp −25..+15
    return X0 + (t + 25) / 40 * (X1 - X0)


def yp(q):  # kW 0..16
    return Y0 - q / 16 * (Y0 - Y1)


load = [(-22, 11.5), (15, 0)]                  # illustrative house: 11.5 kW at −22 °C
# Mono 12 kW, LWT 55 °C, "Максимум" HC from R290 M thermal Mono tech data (EN14511 tables)
cap = [(-25, 6.36), (-20, 7.93), (-15, 9.62), (-10, 10.82), (-7, 11.30), (-5, 11.02), (-2, 11.74), (0, 12.14), (2, 12.62), (5, 13.18), (7, 13.61), (10, 14.25), (12, 14.54), (15, 13.74)]
lp = 'M%.0f %.0f L%.0f %.0f' % (xp(load[0][0]), yp(load[0][1]), xp(load[1][0]), yp(load[1][1]))
cp = 'M' + ' L'.join('%.0f %.0f' % (xp(t), yp(q)) for t, q in cap)


def capf(t):
    for (t0, q0), (t1, q1) in zip(cap, cap[1:]):
        if t0 <= t <= t1:
            return q0 + (q1 - q0) * (t - t0) / (t1 - t0)


bt = None
for t10 in range(-250, 150):
    t = t10 / 10
    if capf(t) >= 11.5 * (15 - t) / 37:
        bt = t
        break
grid = ''.join('<path d="M%.0f %d V%d" class="gx"/><text x="%.0f" y="%d" class="tx">%d</text>' % (xp(t), Y1, Y0, xp(t), Y0 + 34, t) for t in range(-25, 16, 5))
grid += ''.join('<path d="M%d %.0f H%d" class="gx"/><text x="%d" y="%.0f" class="ty">%d</text>' % (X0, yp(q), X1, X0 - 14, yp(q) + 8, q) for q in range(0, 17, 4))
area = 'M%.0f %.0f L%.0f %.0f ' % (xp(-22), yp(11.5), xp(bt), yp(11.5 * (15 - bt) / 37)) + ' '.join('L%.0f %.0f' % (xp(t), yp(q)) for t, q in [(bt, capf(bt))] + [c for c in cap[::-1] if -22 < c[0] < bt] + [(-22, capf(-22))]) + ' Z'
BIV = '''<svg class="biv" viewBox="0 0 900 540">%s
<path d="%s" class="bk"/>
<path d="%s" class="ld"/><path d="%s" class="cp"/>
<circle cx="%.0f" cy="%.0f" r="11" class="bp"/>
<text x="%.0f" y="%.0f" class="bl">%s</text>
<text x="%.0f" y="%.0f" class="lt ld">%s</text><text x="%.0f" y="%.0f" class="lt cp">%s</text>
<text x="%.0f" y="%.0f" class="lt bk">%s</text>
<text x="%d" y="525" class="ax">%s</text><text x="30" y="30" class="ax">%s</text>
</svg>''' % (grid, area, lp, cp, xp(bt), yp(11.5 * (15 - bt) / 37), xp(-24.5), yp(15),
             TS('точка бівалентності ≈ −%d °C' % round(-bt), 'bivalent point ≈ −%d °C' % round(-bt)),
             xp(1), yp(6.6), TS('тепловтрати будинку', 'house heat loss'), xp(-6), yp(9.9), TS('Mono 12 кВт, вода 55 °C (макс.)', 'Mono 12 kW, 55 °C water (max)'),
             xp(-24.5), yp(12.4), TS('догрів', 'backup'), (X0 + X1) // 2 - 80, TS('температура надворі, °C', 'outdoor temperature, °C'), TS('кВт', 'kW'))
S('''%s%s<div class="split" style="grid-template-columns:1.15fr .85fr;gap:40px;align-items:start">
<div class="a">%s</div>
<div class="grid a" style="gap:20px">%s%s</div></div>%s''' % (
    st('des', ('приклад', 'example')), h2('Точка бівалентності: коли потрібен догрів', 'Bivalent point: when backup heat is needed'), BIV,
    card('Приклад', 'Example', [('Будинок з тепловтратами 11,5 кВт при −22 °C, радіатори 55 °C.', 'A house with 11.5 kW heat loss at −22 °C, 55 °C radiators.'),
                                                     ('Mono R290 12 кВт, вода 55 °C (техмануал): 11,3 кВт при −7 °C, 9,6 при −15 °C, 7,9 при −20 °C.', 'Mono R290 12 kW, 55 °C water (tech manual): 11.3 kW at −7 °C, 9.6 at −15 °C, 7.9 at −20 °C.'),
                                                     ('Нижче точки бівалентності різницю покриває ТЕН 9 кВт або котел.', 'Below the bivalent point the gap is covered by the 9 kW heater or a boiler.')], 'sm2'),
    card('Три конфігурації', 'Three configurations', [('<b>Тільки ТН</b>: більша модель, вищі інвестиції.', '<b>HP only</b>: larger model, higher investment.'),
                                                      ('<b>ТН + електронагрівач</b>: найнижча вартість життєвого циклу.', '<b>HP + backup heater</b>: lowest life-cycle cost.'),
                                                      ('<b>ТН + котел</b>: модернізація, котел вмикається нижче заданої температури.', '<b>HP + boiler</b>: retrofit, the boiler starts below a set temperature.')], 'sm2'),
    note('Крива потужності: максимальна теплопродуктивність Mono 12 кВт при воді 55 °C з таблиць техмануалу (EN 14511). Тепловтрати будинку умовні.',
         'Capacity curve: maximum heating capacity of Mono 12 kW at 55 °C water from the tech manual tables (EN 14511). House heat loss is illustrative.')), 'fill')

# ================================================================ 22 DHW: T5stop + boilers
t5 = [('< −20', 35), ('−20…−15', 40), ('−15…−10', 45), ('−10…−5', 48), ('−5…0', 52), ('0…5', 55), ('5…10', 56), ('10…15', 57), ('15…20', 56), ('20…25', 55), ('25…30', 52)]
tb = ''.join('<div class="t5" style="animation-delay:%.2fs"><i style="--h:%.0f%%"></i><b>%d</b><span>%s</span></div>' % (0.2 + i * 0.06, (v - 25) / 35 * 100, v, U(t)) for i, (t, v) in enumerate(t5))
S('''%s%s<div class="split" style="grid-template-columns:1.05fr .95fr;gap:40px;align-items:start">
<div class="a card" style="padding:24px 28px"><div class="t5s">%s</div><p class="lvcap">%s</p></div>
<div>%s%s</div></div>''' % (
    st('des', ('гаряча вода', 'hot water')), h2('Гаряча вода: бойлер з великим змійовиком і ТЕН', 'Hot water: a large-coil tank and an immersion heater'), tb,
    T('Найвища температура бака ГВП, яку Arctic Split дає <b>тільки тепловим насосом</b> (T5stop, °C), залежно від температури надворі. Вище цього бойлер догріває ТЕН; він же виконує дезінфекцію бака.',
      'The highest DHW tank temperature Arctic Split reaches <b>with the heat pump alone</b> (T5stop, °C) depending on outdoor temperature. Above that the tank heater tops up; it also runs tank disinfection.'),
    table([('Vision D1, один змійовик', 'Vision D1, one coil'), '200 л', '300 л', '500 л'],
          [[('Код', 'Code'), '81BE1220', '81BE1230', '81BE1250'],
           [('Площа змійовика, м²', 'Coil area, m²'), '2,07', '3,11', '5,06'],
           [('Потужність змійовика, кВт', 'Coil output, kW'), '36', '47', '65'],
           [('ТЕН, кВт', 'Immersion heater, kW'), '3', '3 / 6 / 9', '3 / 6 / 9']], 'gl c sm'),
    card('Чому не звичайний бойлер', 'Why not a standard tank', [('ТН гріє воду 50–55 °C, а не 80 °C як котел. Щоб передати ту саму потужність, змійовик має бути більшим.', 'A HP heats water to 50–55 °C, not 80 °C like a boiler. To transfer the same power the coil must be larger.'),
                                                                 ('Vision D2 має два змійовики: тепловий насос і сонячні колектори.', 'Vision D2 has two coils: heat pump and solar collectors.')], 'sm2')), 'fill')

# ================================================================ 23 Hydronics: buffers, valves, pump groups
S('''%s%s<div class="grid g3 a" style="gap:24px">%s%s%s</div>%s''' % (
    st('hyd'), h2('Обв’язка: буфер, триходові клапани, насосні групи', 'Hydronics: buffer, 3-way valves, pump groups'),
    card('Буфер Romstal Vision BCE', 'Romstal Vision BCE buffer', [('60 і 120 л (81BE1260, 81BE1290): підлога або стіна, працюють і на охолодження.', '60 and 120 L (81BE1260, 81BE1290): floor or wall, also for cooling.'),
                                                                   ('Менше пусків компресора і запас тепла на відтайку.', 'Fewer compressor starts and stored heat for defrost.'),
                                                                   ('У деяких схемах замінює гідрострілку.', 'In some layouts it replaces the hydraulic separator.'),
                                                                   ('Техдані спліта: буфер ≥ 25 л (8 кВт), ≥ 40 л (12–16 кВт).', 'Split tech data: buffer ≥ 25 L (8 kW), ≥ 40 L (12–16 kW).')]),
    card('Триходові клапани з приводом', 'Motorised 3-way valves', [('Перемикають нагрів між опаленням і бойлером ГВП, а також режим охолодження.', 'Switch heating between space heating and the DHW tank, and the cooling mode.'),
                                                                     ('DN25 (1″) для 8 кВт, DN32 (1 1/4″) для 12–16 кВт.', 'DN25 (1″) for 8 kW, DN32 (1 1/4″) for 12–16 kW.'),
                                                                     ('Кульовий BVQ і поворотний VRB 3 підходять для охолодження, HRE3 — тільки для опалення.', 'BVQ ball and VRB 3 rotary valves suit cooling, HRE3 is heating only.')]),
    card('Насосні групи Romstal', 'Romstal pump groups', [('Пряма D.25/130: радіатори, фанкойли, бойлер.', 'Direct D.25/130: radiators, fan coils, tank.'),
                                                          ('Змішувальна M.25/130: тепла підлога.', 'Mixing M.25/130: underfloor heating.'),
                                                          ('До 40 кВт при ΔT 20 °C, рекомендований насос DAB EVOSTA 2 40-70/130.', 'Up to 40 kW at ΔT 20 °C, recommended pump DAB EVOSTA 2 40-70/130.'),
                                                          ('Колектори M.2.1 / M.3.2 і гідрострілки H.25 / H.32 для кількох контурів.', 'M.2.1 / M.3.2 manifolds and H.25 / H.32 separators for several circuits.')]),
    note('Усі позиції є в каталозі EcoHeat 2026 разом з кодами. Байпасний клапан обов’язковий: він тримає циркуляцію, коли закриті всі термостатичні клапани.',
         'All items are in the EcoHeat 2026 catalogue with codes. A bypass valve is mandatory: it keeps circulation when all thermostatic valves are closed.')), 'fill')

# ================================================================ 24 AquaLink
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:40px;align-items:start">
<div>%s<div class="grid g2 a" style="gap:18px;margin-top:22px">%s%s</div></div>
<div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('hyd', ('AquaLink', 'AquaLink')), h2('Гідромодуль AquaLink для моноблоків R290', 'AquaLink hydro module for R290 monoblocks'),
    table([('Параметр', 'Parameter'), 'HB-CP50', 'HB-CP'],
          [[('Буфер, л', 'Buffer, L'), '50', ('зовнішній', 'external')],
           [('Ш×Г×В, мм / маса, кг', 'W×D×H, mm / weight, kg'), '600×580×1100 / 90,5', '600×580×580 / 58,5'],
           [('Вода: нагрів / охолодження / ГВП, °C', 'Water: heating / cooling / DHW, °C'), '12–73 / 7–30 / 12–70', '12–73 / 7–30 / 12–70'],
           [('Насоси I / O: напір, м', 'Pumps I / O: head, m'), '9 / 8', '9 / 8'],
           [('Розширювальні баки, л', 'Expansion tanks, L'), '8 + 12', '8'],
           [('Живлення', 'Power'), '230 В, 0,18 кВт', '230 В, 0,18 кВт']], 'gl c sm'),
    kpi(T('2 зони', '2 zones'), 'опалення; зона 2 зі змішувачем — опція', 'heating zones; zone 2 mixer is an option', 'sm'), kpi('SG', 'більше тепла при надлишку енергії СЕС', 'more heat when solar PV has surplus', 'sm'),
    card('Що всередині', 'What is inside', [('Пластинчастий теплообмінник: антифриз тільки в трасі до моноблока.', 'Plate heat exchanger: antifreeze only in the line to the monoblock.'),
                                           ('Інверторний первинний насос, 3-ходовий клапан ГВП, магнітний фільтр, розширювальні баки, запобіжна арматура.', 'Inverter primary pump, DHW 3-way valve, magnetic filter, expansion tanks, safety fittings.'),
                                           ('Монтаж за кілька годин: обв’язка вже зібрана.', 'Installed in a few hours: the hydronics come pre-assembled.')]),
    card('Сумісність', 'Compatibility', [('Тільки з Arctic Mono R290 8 / 12 / 16 кВт. Керування з пульта теплового насоса, DIP S2-1 на зовнішньому блоці в положення MH-KIT.', 'Only with Arctic Mono R290 8 / 12 / 16 kW. Controlled from the heat pump controller, DIP S2-1 on the outdoor unit set to MH-KIT.')], 'sm2')), 'fill')

TECH('aql', (SEC['hyd'][0] + ' · AquaLink HB-CP50', SEC['hyd'][1] + ' · AquaLink HB-CP50'), ('AquaLink: як працює гідравліка', 'AquaLink: how the hydronics work'))

# ================================================================ 26 Typical layout (Romstal technical department)
PAIRS = [('M260 290 H420', 'M420 340 H260'), ('M640 290 H720', 'M720 340 H640'),
         ('M900 250 H930 V120 H990', 'M990 185 H955 V280 H900'), ('M900 310 H990', 'M990 360 H900'),
         ('M1085 460 V400', 'M1115 400 V460'), ('M1210 305 H1300', 'M1300 355 H1210'),
         ('M1470 280 H1500 V180 H1550', 'M1550 235 H1525 V305 H1470'), ('M1470 380 H1500 V480 H1550', 'M1550 425 H1525 V355 H1470')]
S('''%s%s<div class="a">%s</div>%s''' % (
    st('hyd', ('типова схема', 'typical layout')), h2('Типове рішення техвідділу Ромстал: моноблок 8 кВт', 'Romstal technical department layout: 8 kW monoblock'), schemes.mono_house(),
    note('Опалення, охолодження і ГВП. Теплообмінник відділяє антифриз моноблока від системи будинку, котел — резервне джерело. Спрощено за схемою з каталогу EcoHeat 2026.',
         'Heating, cooling and DHW. The heat exchanger separates the monoblock antifreeze from the house system, the boiler is the backup. Simplified from the EcoHeat 2026 catalogue drawing.')), 'sch')

# ================================================================ 27 Takeaways
take = [('Лінійка до 16 кВт: Arctic Split R32 (8,5–16,5 кВт і All-in-One 10 / 16 кВт) та Arctic Mono R290 (8 / 12 / 16 кВт).', 'Up to 16 kW: Arctic Split R32 (8.5–16.5 kW and All-in-One 10 / 16 kW) and Arctic Mono R290 (8 / 12 / 16 kW).'),
        ('Спліт: між блоками фреон, нічого не замерзне, вода до +65 °C. Моноблок: тільки гідравліка, вода до +75 °C, R290 з GWP 3.', 'Split: refrigerant between units, nothing freezes, water up to +65 °C. Monoblock: hydronics only, water up to +75 °C, R290 with GWP 3.'),
        ('Порівнюйте моделі в однакових точках: A7W35 для підлоги, A−7W55 для радіаторів у мороз.', 'Compare models at the same points: A7W35 for underfloor, A−7W55 for radiators in frost.'),
        ('Підбір: тепловтрати, найнижча можлива температура води, конфігурація з догрівом, поправка на мороз.', 'Sizing: heat loss, lowest possible water temperature, configuration with backup, frost correction.'),
        ('Моноблок захищають від замерзання: антифриз, теплообмінник 73B 200x або гідромодуль AquaLink.', 'Protect the monoblock from freezing: antifreeze, 73B 200x heat exchanger or AquaLink hydro module.'),
        ('Обв’язка з каталогу EcoHeat: буфер BCE, бойлер Vision D1 / D2, триходові клапани DN25 / DN32, насосні групи Romstal.', 'Hydronics from the EcoHeat catalogue: BCE buffer, Vision D1 / D2 tank, DN25 / DN32 3-way valves, Romstal pump groups.')]
S('%s%s<div class="tk a">%s</div>' % (tag('Висновки', 'Conclusions'), h2('Ключові висновки', 'Key takeaways'),
    ''.join('<div class="ti"><em>%d</em><p>%s</p></div>' % (i + 1, T(u, e)) for i, (u, e) in enumerate(take))))

# ================================================================ 28 Q&A
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('15 хвилин', '15 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім короткий тест на 10 запитань.', 'First your questions, then a short 10-question test.')), 'divider')

# ================================================================ 29 Thanks
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:60px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('Каталог EcoHeat 2026, техдані, типові схеми і підбір обладнання — у вашого менеджера Ромстал.',
                                  'The EcoHeat 2026 catalogue, tech data, typical layouts and equipment selection are available from your Romstal manager.'), LOGO), 'divider')

html = page(HERE, title='Урок 9. Romstal EcoHeat 500: теплові насоси повітря–вода до 16 кВт',
            foot=('Урок 9 · Romstal EcoHeat 500 до 16 кВт', 'Lesson 9 · Romstal EcoHeat 500 up to 16 kW'),
            css=('deck.css', 'lesson0.css', 'lesson3.css', 'lesson5.css'),
            n=9,
            pics=['mono', 'hp', 'hp', 'mono', 'acc-vision-d1', 'aqualink', 'mono'],
            line=[('hp', 230), ('mono', 210), ('hpaio', 240), ('acc-aqualink', 230), ('acc-vision-d1', 240)])
open(OUT, 'w').write(html)
print('slides', len(slides), 'bytes', len(html), 'bivalent', bt)
