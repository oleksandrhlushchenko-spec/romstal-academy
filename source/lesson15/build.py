#!/usr/bin/env python3
"""Урок 15 · Midea V8 Hyper Heat HR: двотрубна рекуперація і двофазні потоки. Запуск: python3 build.py [out.html]
Джерела (Alex 2026-12-31: окремий урок по мануалах Midea Hyper Heat, варіант з рекуперацією, докладно про двофазні потоки):
  • IOM — Midea VRF Heat Recovery Multi-split Outdoor Unit, Hyper Heat, R454B, 60 Hz, 2026-03-18 V1 (77 с.): траси табл. 7.2–7.11, дозаправка, коди, контур рис. 15-9…
  • MS IOM — Mode Switch Box, 2026-03-18 V1 (56 с.).
  • SM — V8 Heat Recovery Standard Series, R454B, 60 Hz, Service Manual, 2026-11-04 V4 (332 с.): контури розд. 1, схеми потоків розд. 3, керування.
    Сервісного мануала саме Hyper Heat HR у відкритому доступі немає; контур ЗБ у IOM Hyper Heat збігається з контуром SM.
  • EDB — V8 Heat Recovery Standard Series, Engineering Data Book, 2026-08-27 V4 (271 с.): MS-блоки, CR, діапазони.
  • Сторінка серії hvac.midea.com (Hyper Heat HR): теплова потужність на морозі.
  Копії PDF: Library проєкту, manuals/midea-v8-heat-recovery-r454b.
Частки пари (слайди 7, 8, 22) — власний розрахунок за властивостями R454B (CoolProp), не дані Midea: Te 6 °C, Tc 45 °C, переохолодження 5 K,
перегрів 5 K, ізоентропний ККД 0,7, без втрат тиску і ковзання фаз."""
import math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../common'))
sys.path.insert(0, HERE)
from deck_lib import b64, card, h2, LOGO, note, page, S, slides, T, tag, TECH, warn  # noqa: E402
from look import I, IC, P as PIC, pipe, pill, svg, tx  # noqa: E402
from tech import B, G, O, R, V, room  # noqa: E402
import scheme  # noqa: E402
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lesson15.html')
IMG = {k: b64(os.path.join(HERE, 'img', k + '.webp'), 'image/webp') for k in ('doc_ms', 'doc_msplan', 'doc_mc', 'doc_trace', 'doc_blank', 'doc_heat', 'doc_oil')}


def DOC(k, uk, en, mh=600):
    return '<div class="docimg a"><img src="%s" style="max-height:%dpx"><span>%s</span></div>' % (IMG[k], mh, T(uk, en))


def ans(uk, en):
    """кнопка, що показує відповіді вправи; у PDF (?static) відповіді видно одразу"""
    return '<button type="button" class="ans15 a" onclick="event.stopPropagation();this.blur();this.closest(\'.slide\').classList.toggle(\'shown\')">%s</button>' % T(uk, en)


def tc(c):
    """клітинка: рядок або (uk, en); перший символ '!' (червоне) чи '+' (зелене) виділяє"""
    if isinstance(c, str):
        m = c[:1] if c[:1] in '!+' else ''
        c = c[len(m):]
        e = re.sub(r'(\d),(\d)', r'\1.\2', c)
        h = c if e == c else T(c, e)
    else:
        m = c[0][:1] if c[0][:1] in '!+' else ''
        h = T(c[0][len(m):], c[1])
    return {'!': 'hl', '+': 'okc', '': ''}[m], h


def table(head, rows, cls='gl sm'):
    return '<table class="a %s"><tr>%s</tr>%s</table>' % (cls, ''.join('<th>%s</th>' % tc(c)[1] for c in head),
        ''.join('<tr>%s</tr>' % ''.join('<td class="%s">%s</td>' % tc(c) for c in r) for r in rows))


def kpi(v, uk, en, cls='sm'):
    return '<div class="k %s"><b>%s</b><span>%s</span></div>' % (cls, tc(v)[1], T(uk, en))


def badge(v, uk, en):
    return '<div class="bdg"><b>%s</b><small>%s</small></div>' % (tc(v)[1], T(uk, en))


def fz(k):
    """кольоровий підпис фази"""
    n = {'hot': ('гарячий газ', 'hot gas'), 'liq': ('рідина', 'liquid'), 'gas': ('пара НТ', 'LP vapour'), 'mid': ('газ + рідина', 'gas + liquid'), 'mid2': ('пара + рідина', 'vapour + liquid')}[k]
    return tuple('<span class="ph15 %s">%s</span>' % (k[:3], x) for x in n)


SEC = {'in': ('Вступ', 'Introduction'), 'ph': ('Двофазний потік', 'Two-phase flow'), 'hw': ('Будова контуру', 'Circuit layout'), 'mode': ('Режими роботи', 'Operating modes'),
       'ctl': ('Керування', 'Control'), 'des': ('Проєктування', 'Design')}


def st(k, uk=None, en=None):
    return tag(SEC[k][0] + (' · ' + uk if uk else ''), SEC[k][1] + (' · ' + en if uk else ''))


def sg(k, uk, en):
    return SEC[k][0] + ' · ' + uk, SEC[k][1] + ' · ' + en


# ================================================================ розрахунок частки пари (CoolProp, R454B.mix; значення зафіксовано)
HP = dict(P=2.562, hl=285.1, hv=472.2, rl=894.3, rv=92.06)     # Tc 45 °C
LP = dict(P=0.904, hl=215.1, hv=469.9, rl=1063.3, rv=29.35)    # Te 6 °C
H1, H2, H3 = 475.8, 525.8, 275.0                               # пара перед компресором, гарячий газ, рідина після конденсатора
XF = (H3 - LP['hl']) / (LP['hv'] - LP['hl'])                   # частка пари після ЕРВ
DOME = [(.35, 171.1, 459.5), (.427, 179.2, 461.8), (.52, 187.9, 464.1), (.634, 197.1, 466.3), (.773, 206.9, 468.4), (.942, 217.3, 470.2), (1.148, 228.6, 471.8), (1.399, 240.7, 473.1),
        (1.705, 253.9, 473.7), (2.078, 268.2, 473.6), (2.533, 284.1, 472.3), (3.088, 302.0, 469.1), (3.763, 322.9, 462.5), (4.294, 339.6, 454.6), (4.7, 356, 445), (5.0, 376, 430), (5.1, 402, 402)]


def vol(x, s):
    """об'ємна частка пари без ковзання фаз"""
    return 1 / (1 + (1 - x) / x * s['rv'] / s['rl']) if x > 0 else 0


# переважно охолодження: 40 кВт холоду + 10 кВт тепла
mh, mc = 10 / (HP['hv'] - H3), 40 / (H1 - H3)
XMC, WMC = mh / mc, mc * (H2 - H1)
OUTMC = 40 + WMC - 10
# переважно обігрів: 40 кВт тепла + 10 кВт холоду
m2, mc2 = 40 / (H2 - H3), 10 / (H1 - H3)
XMH, WMH = (mc2 + (m2 - mc2) * XF) / m2, m2 * (H2 - H1)
INMH = 40 - 10 - WMH
assert (round(XMC * 100), round(vol(XMC, HP) * 100), round(XMH * 100), round(vol(XMH, LP) * 100), round(XF * 100)) == (25, 77, 47, 97, 24), (XMC, XMH, XF)
assert (round(WMC), round(OUTMC), round(WMH), round(INMH)) == (10, 40, 8, 22)

# ================================================================ 1 Title
S('''<div class="title-grid"><div>%s<h1 class="a" style="margin-top:44px;font-size:80px">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="bdgs a" style="margin-top:40px">%s%s%s%s</div></div>
 <div class="hero h15 a">%s</div></div>''' % (
    tag('Урок 15 · Для інженерів і сервісу', 'Lesson 15 · For engineers and service', 'grad'),
    T('Midea V8 <span class="c">Hyper Heat</span>: рекуперація на двох трубах', 'Midea V8 <span class="c">Hyper Heat</span>: two-pipe heat recovery'),
    T('Як одна система одночасно гріє й холодить, коли від зовнішнього блока йдуть лише дві труби, і чому в них тече суміш газу з рідиною',
      'How one system heats and cools at the same time with only two pipes from the outdoor unit, and why a mix of gas and liquid flows in them'),
    badge('2', 'труби до MS-блока', 'pipes to the MS box'), badge('5', 'режимів роботи', 'operating modes'), badge('−30 °C', 'обігрів надворі', 'outdoor, heating'), badge('R454B', 'клас A2L', 'class A2L'),
    PIC('v8hr')), 'title')

# ================================================================ 2 Agenda
AG = [('8', 'Серія Hyper Heat HR і дві труби замість трьох', 'Hyper Heat HR series and two pipes instead of three'), ('12', 'Двофазний потік: частка пари, сепаратор', 'Two-phase flow: vapour share, separator'),
      ('14', 'Будова: зовнішній блок, міст клапанів, MS, порт', 'Layout: outdoor unit, valve bridge, MS, port'), ('5', 'Перерва', 'Break'),
      ('20', 'Режими роботи на живих схемах', 'Operating modes on live diagrams'), ('14', 'Керування, відтайка, мастило, вправа', 'Control, defrost, oil, exercise'),
      ('18', 'Траса, MS-блоки, заправка, дві вправи', 'Piping, MS boxes, charge, two exercises')]
S('%s%s<div class="agenda a">%s<div class="ag qa"><em>15\'</em>%s</div></div>%s' % (
    tag('План уроку · 1 год 45 хв', 'Lesson plan · 1 h 45 min'), h2('Що розберемо сьогодні', 'What we will cover today'),
    ''.join('<div class="ag%s"><em>%s\'</em>%s</div>' % (' pause' if u == 'Перерва' else '', m, T(u, e)) for m, u, e in AG), T('Запитання та тест', 'Q&A and test'),
    note('Скорочення: ВТ — високий тиск, НТ — низький тиск, ЗБ і ВБ — зовнішній і внутрішній блоки, MS — блок перемикання режимів, ЕРВ (EEV) — електронний розширювальний клапан.',
         'Abbreviations: HP — high pressure, LP — low pressure, ODU and IDU — outdoor and indoor units, MS — mode switch box, EEV — electronic expansion valve.')))

# ================================================================ 3 Family and market
S('%s%s%s%s' % (st('in'), h2('Де ця серія серед VRF Midea', 'Where this series sits in the Midea VRF range'),
    table([('Серія', 'Series'), ('Що вміє', 'What it does'), ('Труби від ЗБ', 'Pipes from ODU'), ('Холодоагент', 'Refrigerant'), ('Ринок', 'Market')], [
        ['V8', ('Тепловий насос: уся система в одному режимі', 'Heat pump: the whole system in one mode'), '2', 'R410A', ('Європа, Україна (урок 2)', 'Europe, Ukraine (lesson 2)')],
        ['V6R', ('Рекуперація: холод і тепло одночасно', 'Heat recovery: cooling and heating at once'), '3', 'R410A', ('Європа, Україна (урок 6)', 'Europe, Ukraine (lesson 6)')],
        ['V8 Heat Recovery', ('Рекуперація', 'Heat recovery'), '2', 'R454B', ('Північна Америка, 60 Гц', 'North America, 60 Hz')],
        [('+V8 Heat Recovery Hyper Heat', 'V8 Heat Recovery Hyper Heat'), ('+Рекуперація і повна потужність обігріву на морозі', 'Heat recovery and full heating capacity in frost'), ('+2', '2'), '+R454B', ('+Північна Америка, 60 Гц', 'North America, 60 Hz')]]),
    warn('Обладнання з цього уроку живиться від 208/230 В або 460 В, 3 фази, <b>60 Гц</b>. Для мережі 50 Гц в Україні Midea пропонує V6R. Урок потрібен, щоб розуміти двотрубний цикл: він навчальний, не для підбору.',
         'The equipment in this lesson runs on 208/230 V or 460 V, 3-phase, <b>60 Hz</b>. For the 50 Hz grid in Ukraine Midea offers V6R. The lesson is here to explain the two-pipe cycle: it is educational, not for selection.')), 'fill')

# ================================================================ 4 Hyper Heat
bars = room(0, 0, 900, 470) + tx(30, 44, ('Теплова потужність, % від номіналу', 'Heating capacity, % of rated'), 'nm')
for i, (t, v) in enumerate((('−20 °C', 100), ('−25 °C', 85), ('−30 °C', 70))):
    x = 110 + i * 260
    bars += '<rect x="%d" y="%d" width="160" height="%d" rx="14" fill="url(#g-blue)"/>' % (x, 410 - v * 2.9, v * 2.9) + tx(x + 80, 410 - v * 2.9 - 14 if v < 100 else 410 - v * 2.9 + 46, '%d %%' % v, 'big', 'middle') + tx(x + 80, 446, t, 'nm', 'middle')
S('%s%s<div class="split" style="gap:44px"><div class="a">%s</div><div class="grid a" style="gap:18px"><div class="grid g2" style="gap:18px">%s%s%s%s</div>%s</div></div>%s' % (
    st('in'), h2('Що означає Hyper Heat', 'What Hyper Heat means'), svg(900, 470, bars),
    kpi(('21–70 кВт', '21–70 kW'), 'холод: 72–240 kBtu/h, 6–20 тонн', 'cooling: 72–240 kBtu/h, 6–20 ton'), kpi(('23–73 кВт', '23–73 kW'), 'тепло: 80–250 kBtu/h', 'heating: 80–250 kBtu/h'),
    kpi('−15…+52 °C', 'охолодження', 'cooling'), kpi('−30…+30 °C', 'обігрів', 'heating'),
    card('Звідки тепло на морозі', 'Where the heat comes from in frost', [
        ('Компресор має другий вхід: туди впорскують пару проміжного тиску (EVI).', 'The compressor has a second inlet where intermediate-pressure vapour is injected (EVI).'),
        ('Пара охолоджує стиснення, тому компресор може працювати швидше при тій самій температурі нагнітання.', 'The vapour cools the compression, so the compressor can run faster at the same discharge temperature.'),
        ('Моделі: MV8-2R72…240, закінчення V2XN10C (208/230 В) або V2ZN10C (460 В).', 'Models: MV8-2R72…240 ending in V2XN10C (208/230 V) or V2ZN10C (460 V).')], 'sm2'),
    note('Сторінка серії на hvac.midea.com; діапазони — IOM і Engineering Data Book. Змішаний режим (холод і тепло одночасно) у Data Book стандартної серії: −15…+30 °C.',
         'Series page at hvac.midea.com; ranges from the IOM and the Engineering Data Book. Mixed mode (cooling and heating at once) in the standard series Data Book: −15…+30 °C.')), 'fill')

# ================================================================ 5 Two vs three
S('''%s%s<div class="grid g2 a" style="gap:40px"><div class="card"><div class="pn15"><i class="hp"></i><i class="lp"></i><i class="lq"></i></div><h3>%s</h3><ul>%s</ul></div>
<div class="card" style="border-color:#31aee8;background:rgba(49,174,232,.1)"><div class="pn15"><i class="mx"></i><i class="ml"></i></div><h3>%s</h3><ul>%s</ul></div></div>%s''' % (
    st('in'), h2('Три труби чи дві: у чому різниця', 'Three pipes or two: what is the difference'),
    T('V6R: три труби', 'V6R: three pipes'), ''.join('<li>%s</li>' % T(*x) for x in (
        ('Кожна фаза має свою трубу: газ ВТ, пара НТ, рідина.', 'Each phase has its own pipe: HP gas, LP vapour, liquid.'),
        ('Фази розділяє зовнішній блок.', 'The outdoor unit separates the phases.'),
        ('Рідинна труба працює в обидва боки, залежно від режиму.', 'The liquid pipe works in both directions, depending on the mode.'),
        ('Головного MS немає: кожен MS під’єднують до трьох труб.', 'There is no main MS: every MS connects to the three pipes.'))),
    T('V8 HR: дві труби', 'V8 HR: two pipes'), ''.join('<li>%s</li>' % T(*x) for x in (
        ('У трубі ВТ газ і рідина можуть іти разом.', 'Gas and liquid can travel together in the HP pipe.'),
        ('Фази розділяє сепаратор у головному MS-блоці.', 'A separator in the main MS box splits the phases.'),
        ('Напрямок у кожній трубі завжди один: ВТ до MS, НТ назад.', 'Each pipe always flows one way: HP to the MS, LP back.'),
        ('Потрібен один головний MS, решта додаткові (Sub).', 'One main MS is required, the others are sub boxes.'))),
    note('Виграш двох труб — менше міді й пайки між ЗБ і головним MS. Плата за це: складніший MS-блок, а діаметри і заправку рахують з урахуванням рідини в трубі ВТ.',
         'The gain of two pipes is less copper and brazing between the ODU and the main MS. The price is a more complex MS box, and sizes and charge must allow for liquid in the HP pipe.')), 'fill')

# ================================================================ 6 Layout
b = room(0, 20, 330, 520) + I('v8hr', 40, 90, w=250) + tx(165, 500, ('Зовнішній блок', 'Outdoor unit'), 'nm', 'middle')
b += scheme.tp('M330 200 H640') + scheme.tp('M640 330 H330', False) + tx(485, 160, ('2 труби', '2 pipes'), 'big', 'middle') + tx(485, 238, ('ВТ', 'HP'), '', 'middle') + tx(485, 368, ('НТ', 'LP'), '', 'middle')
b += scheme.box(640, 130, 240, 270, B, '#17436b', 20) + tx(760, 250, ('Головний', 'Main'), 'nm', 'middle') + tx(760, 284, 'MS', 'big', 'middle') + tx(760, 330, ('адреса 1', 'address 1'), '', 'middle')
b += pipe('M880 180 H1130', 'hot') + pipe('M880 250 H1130', 'liq') + pipe('M1130 340 H880', 'gas') + tx(1005, 120, ('3 труби', '3 pipes'), 'big', 'middle')
b += tx(1005, 166, ('газ ВТ', 'HP gas'), '', 'middle') + tx(1005, 234, ('рідина ↔', 'liquid ↔'), '', 'middle') + tx(1005, 324, ('пара НТ', 'LP vapour'), '', 'middle')
b += scheme.box(1130, 130, 240, 270, '#a9c7e6', '#14294a', 20) + tx(1250, 250, ('Додатковий', 'Sub'), 'nm', 'middle') + tx(1250, 284, 'MS', 'big', 'middle') + tx(1250, 330, ('адреси 2…F', 'addresses 2…F'), '', 'middle')
for x, im in ((680, 'v8cas'), (840, 'v8wall'), (1170, 'v8duct'), (1330, 'v8cas')):
    b += pipe('M%d 400 V470' % (x - 12), 'hot' if x in (680, 1330) else 'gas', x not in (680, 1330)) + pipe('M%d 400 V470' % (x + 12), 'liq', x in (680, 1330)) + IC(im, x, 500, 140, 60)
b += tx(1420, 450, ('2 труби від кожного', '2 pipes from each')) + tx(1420, 478, ('порту до ВБ', 'port to the IDUs')) + tx(1420, 200, ('Лише в головному', 'Only the main box')) + tx(1420, 228, ('MS є сепаратор L/S', 'has the L/S separator')) + tx(1420, 256, ('і теплообмінники', 'and the heat')) + tx(1420, 284, ('PHE A, PHE B', 'exchangers PHE A, B'))
S('%s%s<div class="a">%s</div>%s' % (st('in'), h2('З чого складається система', 'What the system consists of'), svg(1700, 560, b),
    note('У системі рівно один головний MS. Рідинна труба між MS працює в обидва боки: в охолодженні несе рідину до додаткового MS, в обігріві повертає з нього конденсат.',
         'A system has exactly one main MS. The liquid pipe between MS boxes works both ways: in cooling it feeds the sub MS, in heating it returns condensate from it.')), 'fill')

# ================================================================ 7 p-h
E3 = [(None, ('1 → 2 Стиснення', '1 → 2 Compression'), ('одна фаза: пара', 'single phase: vapour'), R, ('компресор', 'compressor')),
      (None, ('2 → 3 Конденсація', '2 → 3 Condensation'), ('пара → рідина', 'vapour → liquid'), O, ('ВБ, який гріє, або ЗБ', 'heating IDU or ODU')),
      (None, ('3 → 4 Дроселювання', '3 → 4 Expansion'), ('закипає 24 % маси', '24 % by mass flashes'), V, ('ЕРВ', 'EEV')),
      (None, ('4 → 1 Кипіння', '4 → 1 Evaporation'), ('рідина → пара', 'liquid → vapour'), B, ('ВБ, який холодить, або ЗБ', 'cooling IDU or ODU'))]
TECH('ph', sg('ph', 'цикл', 'cycle'), ('Де в циклі виникає двофазний потік', 'Where two-phase flow appears in the cycle'), fn=scheme.ph,
     src=('Розрахунок для R454B: кипіння 6 °C, конденсація 45 °C. Це приклад для розуміння, не дані Midea.', 'Calculated for R454B: evaporation 6 °C, condensation 45 °C. An example for understanding, not Midea data.'),
     dome=DOME, cyc=[(LP['P'], H1), (HP['P'], H2), (HP['P'], H3), (LP['P'], H3)],
     cards=E3, k=dict(Hl=HP['hl'], Hv=HP['hv'], Ll=LP['hl'], Lv=LP['hv'], xf=XF, rh=HP['rv'] / HP['rl'], rl=LP['rv'] / LP['rl']))

# ================================================================ 8 Mass vs volume
cx, cy = lambda x: 90 + x * 760, lambda v: 480 - v * 430
curve = lambda s: 'M' + ' L'.join('%.1f %.1f' % (cx(i / 100), cy(vol(i / 100, s))) for i in range(101))
g = ''.join('<path d="M90 %.0f H850" stroke="rgba(169,199,230,.2)" stroke-width="2"/>' % cy(v / 4) + tx(78, cy(v / 4) + 7, '%d %%' % (v * 25), '', 'end') + tx(cx(v / 4), 512, '%d %%' % (v * 25), '', 'middle') for v in range(5))
g += '<path d="%s" fill="none" stroke="%s" stroke-width="7"/><path d="%s" fill="none" stroke="%s" stroke-width="7"/>' % (curve(HP), R, curve(LP), B)
g += tx(470, 548, ('частка пари за масою', 'vapour share by mass'), '', 'middle') + tx(100, 30, ('частка за об’ємом', 'share by volume'))
for x, s, c, n, dy in ((XMC, HP, R, ('труба ВТ: 25 % маси, 77 % об’єму', 'HP pipe: 25 % by mass, 77 % by volume'), 112), (XMH, LP, B, ('труба НТ: 47 % маси, 97 % об’єму', 'LP pipe: 47 % by mass, 97 % by volume'), 88)):
    X, Y = cx(x), cy(vol(x, s))
    g += '<path d="M%.0f %.0f V%.0f" stroke="#fff" stroke-width="2.5" stroke-dasharray="6 6"/><circle cx="%.0f" cy="%.0f" r="11" fill="%s" stroke="#fff" stroke-width="4"/>' % (X, Y, Y + dy - 26, X, Y, c) + tx(X + 8, Y + dy, n, 'nm', '', font_size='22px')
S('%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:50px"><div class="a">%s</div><div class="grid a" style="gap:20px">%s%s%s</div></div>%s' % (
    st('ph', 'маса й об’єм', 'mass and volume'), h2('Чому 25 % газу за масою займають 77 % труби', 'Why 25 % of gas by mass fills 77 % of the pipe'), svg(880, 560, g),
    table([('R454B', 'R454B'), ('Рідина, кг/м³', 'Liquid, kg/m³'), ('Пара, кг/м³', 'Vapour, kg/m³'), ('Різниця', 'Ratio')], [
        [('ВТ, 45 °C', 'HP, 45 °C'), '894', '92', ('у 10 разів', '10 times')], [('НТ, 6 °C', 'LP, 6 °C'), '1063', '29', ('у 36 разів', '36 times')]]),
    card('Що це дає на практиці', 'What it means in practice', [
        ('Трохи пари вже сильно збільшує втрати тиску.', 'Even a little vapour raises pressure loss a lot.'),
        ('Тому труба НТ товща: пара займає майже весь об’єм.', 'So the LP pipe is larger: vapour takes almost all the volume.'),
        ('Рідина в трубі ВТ важка, тому її рахують у дозаправці окремо.', 'Liquid in the HP pipe is heavy, so it is counted separately in the extra charge.')], 'sm2'),
    card('Чому важливе розділення', 'Why separation matters', [
        ('Газ у рідинному клапані: ВБ слабо холодить, клапан шумить.', 'Gas in a liquid valve: weak cooling and noise.'),
        ('Рідина у всмоктуванні компресора загрожує гідроударом.', 'Liquid in the compressor suction can cause slugging.')], 'sm2'),
    note('Розрахунок без ковзання фаз (газ і рідина рухаються з однією швидкістю). Точки відповідають прикладам 40 кВт + 10 кВт зі слайда «Баланс».',
         'Calculated without phase slip (gas and liquid move at the same speed). The points match the 40 kW + 10 kW examples on the “Balance” slide.')), 'fill')

# ================================================================ 9 Separator
TECH('sep', sg('ph', 'сепаратор', 'separator'), ('Сепаратор L/S: як суміш знову стає двома потоками', 'L/S separator: how the mix becomes two flows again'), fn=scheme.separator, lg=True)

# ================================================================ 10 ODU components
S('%s%s<div class="grid g2 a" style="gap:40px">%s%s</div>%s' % (st('hw', 'зовнішній блок', 'outdoor unit'), h2('Зовнішній блок: що за що відповідає', 'Outdoor unit: what each part does'),
    table([('Вузол', 'Part'), ('Робота', 'Function')], [
        [('ST0, ST1', 'ST0, ST1'), ('4-ходові клапани: теплообмінник стає конденсатором або випарником', '4-way valves: make the heat exchanger a condenser or an evaporator')],
        ['EEVA, EEVB', ('ЕРВ верхньої і нижньої частин теплообмінника', 'EEVs of the upper and lower heat exchanger sections')],
        [('+EEVE', 'EEVE'), ('+Газовий байпас: додає газ у трубу ВТ або відводить пару повз випарник', 'Gas bypass: adds gas to the HP pipe or takes vapour past the evaporator')],
        [('+L/S', 'L/S'), ('+Сепаратор: ділить потік, що повернувся трубою НТ', 'Separator: splits the flow returning by the LP pipe')],
        [('+Міст клапанів', 'Valve bridge'), ('+4 зворотні клапани: тримають напрямок у двох трубах', '4 check valves: keep the direction in the two pipes')]]),
    table([('Вузол', 'Part'), ('Робота', 'Function')], [
        [('PHE + EEVC', 'PHE + EEVC'), ('Економайзер: пара на впорскування в компресор', 'Economizer: vapour for injection into the compressor')],
        ['SV5 + EEVD', ('Охолодження плати керування холодоагентом', 'Refrigerant cooling of the control box')],
        ['O/S, SV4', ('Масловідділювач і повернення мастила', 'Oil separator and oil return')],
        ['ACC', ('Відділювач рідини перед компресором', 'Accumulator before the compressor')],
        ['SV7', ('Скидання високого тиску на низький бік', 'High pressure bypass to the low side')]])
    , note('Назви за Service Manual V8 HR, розд. 1. У ЗБ 72K один компресор, у Hyper Heat 96K і 120K їх два; решта контуру така сама.',
           'Names from the V8 HR Service Manual, ch. 1. The 72K ODU has one compressor, Hyper Heat 96K and 120K have two; the rest of the circuit is the same.')), 'fill')

# ================================================================ 11 Bridge
TECH('bridge', sg('hw', 'міст зворотних клапанів', 'check valve bridge'), ('Чому напрямок у двох трубах ніколи не змінюється', 'Why the flow direction in the two pipes never changes'), fn=scheme.bridge, lg=True)

# ================================================================ 12 Main MS
S('%s%s<div class="split" style="grid-template-columns:.95fr 1.05fr;gap:44px"><div>%s</div><div class="grid a" style="gap:20px">%s%s</div></div>' % (
    st('hw', 'головний MS-блок', 'main MS box'), h2('Головний MS-блок: шлях рідини зверху вниз', 'Main MS box: the liquid path from top to bottom'),
    DOC('doc_ms', 'Main MS box, 4 порти з 16. Service Manual V8 HR, розд. 1.5', 'Main MS box, 4 of 16 ports. V8 HR Service Manual, ch. 1.5', 690),
    table([('По порядку', 'In order'), ('Що відбувається', 'What happens')], [
        ['L/S', ('Газ іде вгору, у газову лінію портів. Рідина йде вниз.', 'Gas goes up to the port gas line. Liquid goes down.')],
        ['PHE A', ('Перше переохолодження рідини', 'First liquid subcooling')],
        ['EEV1 / SVMC1', ('Знижує тиск рідини, щоб зайшов конденсат', 'Drops the liquid pressure to let condensate in')],
        [('Після EEV1', 'After EEV1'), ('Сюди приходить конденсат від ВБ, які гріють', 'Condensate from the heating IDUs joins here')],
        ['PHE B', ('Друге переохолодження вже спільного потоку', 'Second subcooling of the combined flow')],
        ['EEV2', ('Охолодження: частина рідини кипить у PHE B і PHE A', 'Cooling: part of the liquid boils in PHE B and PHE A')],
        ['EEV3', ('Обігрів: пропускає в трубу НТ увесь конденсат; у «переважно обігрів» — лише зайвий', 'Heating: passes all condensate to the LP pipe; in mainly heating only the surplus')]]),
    card('Датчики', 'Sensors', [('PS1, PS2 — тиск до і після EEV1. PS3 — тиск у трубі НТ.', 'PS1, PS2 — pressure before and after EEV1. PS3 — LP pipe pressure.'),
                                ('Tm1, Tm2, Tm4 — температури біля PHE A і B. Tm3 є лише в додатковому MS.', 'Tm1, Tm2, Tm4 — temperatures at PHE A and B. Tm3 is only in the sub MS.')], 'sm2')), 'fill')

# ================================================================ 13 Port
TECH('port', sg('hw', 'порт', 'port'), ('Порт MS-блока: чотири лінії і два клапани', 'MS box port: four lines and two valves'), fn=scheme.port, lg=True)

# ================================================================ 14 Break
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('5 хвилин', '5 minutes', 'grad'), T('Перерва', 'Break'), T('Далі режими: що тече в кожній трубі, крок за кроком.', 'Next, the modes: what flows in each pipe, step by step.')), 'divider')

# ================================================================ 15–18 Modes
SRC = lambda n: ('Спрощено за схемою %s, Service Manual V8 HR. Не показано: масловідділювач, охолодження плати (SV5, EEVD), додатковий MS.' % n, 'Simplified from diagram %s, V8 HR Service Manual. Not shown: oil separator, board cooling (SV5, EEVD), sub MS.' % n)
TECH('mcool', sg('mode', '1 з 4', '1 of 4'), ('Охолодження: усі внутрішні блоки холодять', 'Cooling: all indoor units cool'), fn=scheme.circuit, lg=True, src=SRC('3.1.1'), mode='c', idu='ccc', still=2,
     badges=[(1, 112, 215), (2, 755, 160), (3, 1045, 470), (4, 1425, 120), (5, 815, 440)], cards=[
        ('1', ('Конденсація', 'Condensation'), ('у ЗБ', 'in the ODU'), R, ('весь гарячий газ стає рідиною в теплообміннику ЗБ', 'all hot gas becomes liquid in the ODU heat exchanger')),
        ('2', ('Труба ВТ', 'HP pipe'), ('рідина', 'liquid'), O, ('EEVE зазвичай закритий, газу в трубі немає', 'EEVE is normally closed, no gas in the pipe')),
        ('3', ('Головний MS', 'Main MS'), ('переохолодження', 'subcooling'), O, ('частина рідини через EEV2 охолоджує решту', 'part of the liquid through EEV2 cools the rest')),
        ('4', ('ВБ', 'IDUs'), ('кипіння', 'evaporation'), B, ('ЕРВ у самому ВБ знижує тиск, рідина кипить і холодить', 'the EEV inside the IDU drops the pressure, liquid boils and cools')),
        ('5', ('Труба НТ', 'LP pipe'), ('пара', 'vapour'), B, ('повертається у відділювач і компресор', 'returns to the accumulator and compressor'))])
TECH('mmc', sg('mode', '2 з 4', '2 of 4'), ('Переважно охолодження: суміш у трубі ВТ', 'Mainly cooling: a mix in the HP pipe'), fn=scheme.circuit, lg=True, src=SRC('3.1.2'), mode='mc', idu='hcc', still=2,
     badges=[(1, 250, 40), (2, 755, 160), (3, 975, 82), (4, 1045, 345), (5, 815, 440)], cards=[
        ('1', ('Два шляхи газу', 'Two gas paths'), ('EEVE відкритий', 'EEVE open'), R, ('частина газу конденсується в ЗБ, частина йде повз', 'part of the gas condenses in the ODU, part goes past it')),
        ('2', ('Труба ВТ', 'HP pipe'), ('газ + рідина', 'gas + liquid'), V, ('газ з EEVE і рідина з теплообмінника сходяться в L/S зовнішнього блока', 'gas from EEVE and liquid from the coil meet in the outdoor unit L/S')),
        ('3', ('L/S у MS', 'L/S in the MS'), ('розділення', 'separation'), R, ('газ угору, до ВБ, який гріє; рідина вниз', 'gas up to the heating IDU; liquid down')),
        ('4', ('Конденсат', 'Condensate'), ('рекуперація', 'heat recovery'), O, ('рідина від ВБ обігріву йде до ВБ, які холодять', 'liquid from the heating IDU feeds the cooling IDUs')),
        ('5', ('Труба НТ', 'LP pipe'), ('пара', 'vapour'), B, ('від ВБ, які холодять, і з PHE', 'from the cooling IDUs and the PHEs'))])
TECH('mheat', sg('mode', '3 з 4', '3 of 4'), ('Обігрів із впорскуванням: труба НТ несе рідину', 'Heating with injection: the LP pipe carries liquid'), fn=scheme.circuit, lg=True, src=SRC('3.1.3'), mode='h', idu='hhh', still=2,
     badges=[(1, 330, 345), (2, 1090, 190), (3, 1045, 345), (4, 815, 440), (5, 542, 420)], cards=[
        ('1', ('Труба ВТ', 'HP pipe'), ('гарячий газ', 'hot gas'), R, ('газ одразу йде до MS, повз теплообмінник ЗБ', 'gas goes straight to the MS, past the ODU heat exchanger')),
        ('2', ('ВБ', 'IDUs'), ('конденсація', 'condensation'), R, ('газ віддає тепло приміщенням', 'gas gives its heat to the rooms')),
        ('3', ('Конденсат', 'Condensate'), ('через PHE B і EEV3', 'via PHE B and EEV3'), O, ('MS збирає рідину і віддає її в трубу НТ', 'the MS collects liquid and sends it to the LP pipe')),
        ('4', ('Труба НТ', 'LP pipe'), ('рідина', 'liquid'), O, ('у ЗБ вона кипить і бере тепло з вулиці', 'in the ODU it boils and takes heat from outdoors')),
        ('5', ('Впорскування', 'Injection'), ('EEVC відкритий', 'EEVC open'), V, ('пара з PHE йде в компресор; без впорскування в трубі НТ іде суміш', 'vapour from the PHE goes to the compressor; without it the LP pipe carries a mix'))])
TECH('mmh', sg('mode', '4 з 4', '4 of 4'), ('Переважно обігрів: суміш у трубі НТ', 'Mainly heating: a mix in the LP pipe'), fn=scheme.circuit, lg=True, src=SRC('3.1.5'), mode='mh', idu='hhc', still=2,
     badges=[(1, 755, 160), (2, 1045, 470), (3, 815, 440), (4, 250, 40), (5, 470, 205)], cards=[
        ('1', ('Труба ВТ', 'HP pipe'), ('гарячий газ', 'hot gas'), R, ('увесь газ іде до ВБ, які гріють', 'all gas goes to the heating IDUs')),
        ('2', ('Рідина', 'Liquid'), ('рекуперація', 'heat recovery'), O, ('частина конденсату кипить у ВБ, який холодить', 'part of the condensate boils in the cooling IDU')),
        ('3', ('Труба НТ', 'LP pipe'), ('пара + рідина', 'vapour + liquid'), V, ('пара від холоду і зайва рідина з EEV3', 'vapour from cooling and spare liquid from EEV3')),
        ('4', ('L/S і EEVE', 'L/S and EEVE'), ('пара повз випарник', 'vapour past the coil'), B, ('готова пара не займає теплообмінник', 'ready vapour does not load the heat exchanger')),
        ('5', ('EEVA/B', 'EEVA/B'), ('рідина у випарник', 'liquid to the coil'), O, ('ЗБ добирає з вулиці лише нестачу тепла', 'the ODU takes only the missing heat from outdoors'))])

# ================================================================ 19 EVI
TECH('evi', sg('mode', 'впорскування пари', 'vapour injection'), ('Обігрів на морозі: як працює EEVC і PHE', 'Heating in frost: how EEVC and the PHE work'), fn=scheme.injection,
     src=('Спрощено за схемою 3.1.3, Service Manual V8 HR. Без впорскування (схема 3.1.4) EEVC закритий, тиск знижує вже EEV3, і трубою НТ іде пара + рідина.', 'Simplified from diagram 3.1.3, V8 HR Service Manual. Without injection (diagram 3.1.4) EEVC is closed, EEV3 already drops the pressure and the LP pipe carries vapour + liquid.'))

# ================================================================ 20 What flows where
S('%s%s%s%s' % (st('mode', 'підсумок', 'summary'), h2('Що тече в двох трубах у кожному режимі', 'What flows in the two pipes in each mode'),
    table([('Режим', 'Mode'), ('Теплообмінник ЗБ', 'ODU heat exchanger'), ('Труба ВТ → MS', 'HP pipe → MS'), ('Труба НТ → ЗБ', 'LP pipe → ODU'), 'EEVE', 'EEVC'], [
        [('Охолодження', 'Cooling'), ('конденсатор', 'condenser'), fz('liq'), fz('gas'), ('зазвичай закритий', 'normally closed'), ('закритий', 'closed')],
        [('Переважно охолодження', 'Mainly cooling'), ('конденсатор', 'condenser'), fz('mid'), fz('gas'), ('+газ до L/S', 'gas to the L/S'), ('закритий', 'closed')],
        [('Обігрів із впорскуванням', 'Heating with injection'), ('випарник', 'evaporator'), fz('hot'), fz('liq'), ('закритий', 'closed'), ('+впорскування', 'injection')],
        [('Обігрів без впорскування', 'Heating without injection'), ('випарник', 'evaporator'), fz('hot'), fz('mid2'), ('закритий', 'closed'), ('закритий', 'closed')],
        [('Переважно обігрів', 'Mainly heating'), ('випарник', 'evaporator'), fz('hot'), fz('mid2'), ('+пара від L/S', 'vapour from the L/S'), ('закритий', 'closed')]], 'gl c'),
    warn('Назви «ВТ» і «НТ» означають тиск, не фазу. В обігріві труба НТ несе рідину (з впорскуванням) або пару з рідиною (без нього). Через це за температурою труби не можна судити, що система «переплутала» труби.',
         'The names “HP” and “LP” mean pressure, not phase. In heating the LP pipe carries liquid (with injection) or vapour with liquid (without it). So pipe temperature alone does not prove the pipes are swapped.')), 'fill')

# ================================================================ 21 Pressure in the two pipes
TECH('press', sg('mode', 'тиск у трубах', 'pressure in the pipes'), ('Що покаже манометр на двох трубах', 'What a gauge shows on the two pipes'), fn=scheme.pressure, lg=True)


# ================================================================ 21 Balance
def bal(t, rows, cards):
    o = '<h3 style="font-size:32px;margin-bottom:14px">%s</h3>' % T(*t)
    for n, seg in rows:
        o += '<h4>%s</h4><div class="b">%s</div>' % (T(*n), ''.join('<i style="flex:%s;background:%s">%s</i>' % (v, c, T(*x)) for v, c, x in seg))
    return '<div class="card bal15">%s<div class="grid g2" style="gap:16px">%s</div></div>' % (o, cards)


C1, C2, C3, C4 = '#1d8fd0', '#c9503c', '#6b7f99', '#8e4fb8'
S('%s%s<div class="grid g2 a" style="gap:36px">%s%s</div>%s' % (st('mode', 'баланс', 'balance'), h2('Баланс: скільки тепла переходить між кімнатами', 'Balance: how much heat moves between rooms'),
    bal(('Переважно охолодження: 40 кВт холоду, 10 кВт тепла', 'Mainly cooling: 40 kW cooling, 10 kW heating'), [
        (('Забрали', 'Taken'), [(40, C1, ('40 кВт із кімнат', '40 kW from rooms')), (10, C3, ('10 комп.', '10 comp.'))]), (('Віддали', 'Given'), [(10, C2, ('10 кВт', '10 kW')), (40, C3, ('40 кВт на вулицю', '40 kW outdoors'))])],
        kpi('25 %', 'газу за масою в трубі ВТ', 'gas by mass in the HP pipe') + kpi('77 %', 'об’єму труби займає газ', 'of the pipe volume is gas')),
    bal(('Переважно обігрів: 40 кВт тепла, 10 кВт холоду', 'Mainly heating: 40 kW heating, 10 kW cooling'), [
        (('Забрали', 'Taken'), [(10, C1, ('10 кВт', '10 kW')), (22, C3, ('22 кВт з вулиці', '22 kW outdoors')), (8, C3 + ';filter:brightness(.8)', ('8 комп.', '8 comp.'))]), (('Віддали', 'Given'), [(40, C2, ('40 кВт у кімнати', '40 kW to rooms'))])],
        kpi('47 %', 'пари за масою в трубі НТ', 'vapour by mass in the LP pipe') + kpi('97 %', 'об’єму труби займає пара', 'of the pipe volume is vapour')),
    note('Розрахунок для R454B: кипіння 6 °C, конденсація 45 °C, переохолодження й перегрів по 5 K, ККД стиснення 0,7, без втрат тиску. Обидва випарники при 6 °C, тобто надворі тепло. Це приклад, а не паспортні дані Midea. Без рекуперації 10 кВт обігріву в першому прикладі довелося б отримати окремо.',
         'Calculated for R454B: evaporation 6 °C, condensation 45 °C, 5 K subcooling and superheat, compression efficiency 0.7, no pressure losses. Both evaporators at 6 °C, so it is mild outdoors. An example, not Midea rated data. Without heat recovery the 10 kW of heating in the first example would need a separate source.')), 'fill')

# ================================================================ 22 Subcooling
S('%s%s<div class="grid g3 a" style="gap:28px">%s%s%s</div>%s' % (st('ctl', 'переохолодження', 'subcooling'), h2('Навіщо в MS-блоках теплообмінники PHE A, B і C', 'Why the MS boxes need PHE A, PHE B and PHE C'),
    card('PHE A · головний MS', 'PHE A · main MS', [('Стоїть одразу після L/S.', 'Sits right after the L/S.'), ('Рідина з сепаратора на межі кипіння: найменша втрата тиску дає бульбашки.', 'Liquid from the separator is at boiling point: the slightest pressure loss makes bubbles.'),
                                        ('PHE A забирає цей ризик перед EEV1.', 'PHE A removes this risk before EEV1.')]),
    card('PHE B · головний MS', 'PHE B · main MS', [('Стоїть після точки, де додався конденсат від ВБ.', 'Sits after the point where IDU condensate joins.'), ('Охолоджує спільний потік перед лінією до портів.', 'Cools the combined flow before the line to the ports.'),
                                        ('В обігріві через нього йде конденсат до EEV3.', 'In heating, condensate passes through it to EEV3.')]),
    card('PHE C · додатковий MS', 'PHE C · sub MS', [('Рідина для додаткового MS відходить перед PHE B, тож іде без другого переохолодження.', 'Liquid for the sub MS branches off before PHE B, so it skips the second subcooling.'), ('PHE C з власним EEV2 повертає переохолодження.', 'PHE C with its own EEV2 restores subcooling.'),
                                        ('Сепаратора в додатковому MS немає: газ і рідина приходять уже окремо.', 'The sub MS has no separator: gas and liquid arrive already apart.')]),
    note('В охолодженні холод для всіх трьох теплообмінників дає сам холодоагент: частина рідини проходить через клапан, кипить з іншого боку пластин і йде в лінію НТ. Service Manual V8 HR, розд. 1.5, 1.6 і 3.',
         'In cooling the refrigerant itself cools all three: part of the liquid passes a valve, boils on the other side of the plates and goes to the LP line. V8 HR Service Manual, ch. 1.5, 1.6 and 3.')), 'fill')

# ================================================================ 23 Control
S('%s%s%s%s' % (st('ctl', 'автоматика', 'automation'), h2('Що чим керує: тиски, температури, клапани', 'What controls what: pressures, temperatures, valves'),
    table([('Вузол', 'Part'), ('Охолодження', 'Cooling'), ('Обігрів', 'Heating'), ('Одночасно', 'Both at once')], [
        [('Компресор', 'Compressor'), ('тримає Te: авто 6 °C, вибір −3…+11 °C', 'holds Te: auto 6 °C, range −3…+11 °C'), ('тримає Tc: завод 48 °C, вибір 41–51 °C', 'holds Tc: factory 48 °C, range 41–51 °C'), ('+стежить за обома', 'tracks both')],
        ['EEVA/B', ('переохолодження після конденсатора', 'subcooling after the condenser'), ('перегрів T8 − Te; без впорскування — перегрів нагнітання', 'superheat T8 − Te; without injection, discharge superheat'), ('за роллю теплообмінника', 'by the heat exchanger role')],
        ['EEVC', ('закритий', 'closed'), ('перегрів нагнітання, ціль 22 або 30 °C', 'discharge superheat, target 22 or 30 °C'), ('закритий', 'closed')],
        ['EEVE', ('закритий; відкриває захист від високого тиску', 'closed; opens for high pressure control'), ('закритий', 'closed'), ('+газ для ВБ обігріву або пара повз випарник', 'gas for heating IDUs or vapour past the evaporator')],
        [('ЕРВ у ВБ', 'EEV inside the IDU'), ('перегрів ВБ', 'IDU superheat'), ('переохолодження ВБ', 'IDU subcooling'), ('за режимом свого порту', 'by the mode of its port')],
        ['EEVD', ('відкритий, 480 імпульсів', 'open, 480 pulses'), ('температура плати, ціль 70 °C', 'board temperature, target 70 °C'), ('за роллю теплообмінника', 'by the heat exchanger role')]], 'gl sm'),
    note('Te — температура кипіння, Tc — температура конденсації. EEVn-C і EEVn-D у MS — запірні клапани порту. Захист: Pc ≥ 3,85 МПа — P12, Pe < 0,07 МПа — P22, нагнітання ≥ 120 °C — F72. Service Manual V8 HR, розд. «Control».',
         'Te is evaporating temperature, Tc is condensing temperature. EEVn-C and EEVn-D in the MS are port shut-off valves. Protections: Pc ≥ 3.85 MPa — P12, Pe < 0.07 MPa — P22, discharge ≥ 120 °C — F72. V8 HR Service Manual, Control part.')), 'fill')

# ================================================================ 24 Defrost and oil
S('%s%s<div class="grid g2 a" style="gap:36px">%s%s</div>%s' % (st('ctl', 'спеціальні режими', 'special modes'), h2('Відтайка і повернення мастила', 'Defrost and oil return'),
    card('Відтайка, на дисплеї df', 'Defrost, display shows df', [
        ('Цикл зворотний: теплообмінник ЗБ стає конденсатором і розтоплює лід.', 'Reverse cycle: the ODU heat exchanger becomes a condenser and melts the ice.'),
        ('Умови входу: Te нижче −2 °C і надворі нижче +20 °C.', 'Entry conditions: Te below −2 °C and outdoors below +20 °C.'),
        ('Триває від 135 секунд до 9 хвилин. Завершення: Pc ≥ 3,0 МПа або теплообмінник прогрівся.', 'Lasts from 135 seconds to 9 minutes. Ends when Pc ≥ 3.0 MPa or the heat exchanger has warmed up.'),
        ('Вентилятори ВБ у цей час стоять, щоб не дути холодним.', 'IDU fans stop meanwhile so they do not blow cold air.')]),
    card('Повернення мастила, на дисплеї d0', 'Oil return, display shows d0', [
        ('Мастило, яке винесло в трасу, повертають збільшеною швидкістю потоку.', 'Oil carried into the piping is brought back by a higher flow velocity.'),
        ('Перший раз через 2 години роботи, далі кожні 8 годин або за розрахунком винесення.', 'First after 2 hours of operation, then every 8 hours or by calculated carry-over.'),
        ('В обігріві цикл такий самий, як при відтайці.', 'In heating the cycle is the same as in defrost.')]),
    warn('Коли труба НТ довго несе суміш, рідина й мастило стікають у нижні точки. Тому пастки мастила ставлять кожні 20 м підйому, якщо ЗБ вищий за ВБ більш ніж на 20 м.',
         'When the LP pipe carries a mix for a long time, liquid and oil drain to low points. So oil traps are fitted every 20 m of rise when the ODU is more than 20 m above the IDUs.')), 'fill')

# ================================================================ Oil between two ODUs
S('%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:40px">%s<div class="grid a" style="gap:20px">%s%s</div></div>' % (
    st('ctl', 'мастило', 'oil'), h2('Два зовнішні блоки: мастило в трубі', 'Two outdoor units: oil in the pipe'),
    DOC('doc_oil', 'IOM Hyper Heat HR, рис. 7-8 і 7-10', 'Hyper Heat HR IOM, fig. 7-8 and 7-10', 640),
    card('Як прокладати', 'How to route the pipes', [
        ('Труби між ЗБ ідуть рівно або з невеликим підйомом, до 15°.', 'Pipes between the ODUs run level or slightly upward, up to 15°.'),
        ('Труба і рефнет не вищі за патрубки блока.', 'The pipe and branch joint are not higher than the unit connections.'),
        ('Між ЗБ 2 м або більше: на трубі НТ роблять петлю для мастила, висота від 200 мм.', 'With 2 m or more between ODUs the LP pipe gets an oil trap, at least 200 mm high.')], 'sm2'),
    card('Навіщо', 'Why', [
        ('Мастило стікає в найнижче місце. Якщо труба опущена до блока, який стоїть, воно збирається там.', 'Oil drains to the lowest point. If the pipe slopes down to an idle unit, oil collects there.'),
        ('Тоді іншому компресору мастила бракує.', 'Then the other compressor runs short of oil.')], 'sm2')), 'fill')

# ================================================================ 25 Original diagram
S('%s%s<div class="split" style="grid-template-columns:1.2fr .8fr;gap:40px">%s<div class="grid a" style="gap:20px">%s%s</div></div>' % (
    st('ctl', 'читаємо схему', 'reading the diagram'), h2('Оригінальна схема Midea: переважно охолодження', 'The original Midea diagram: mainly cooling'),
    DOC('doc_mc', '6 Ton main cooling operation. Service Manual V8 HR, розд. 3.1.2', '6 Ton main cooling operation. V8 HR Service Manual, ch. 3.1.2', 690),
    card('Як читати', 'How to read it', [
        ('Червоний — гарячий газ, жовтий — рідина, синій — пара НТ.', 'Red is hot gas, yellow is liquid, blue is LP vapour.'),
        ('На червоній трубі ВТ стоїть жовта стрілка: разом із газом іде рідина, це двофазний потік.', 'The red HP pipe carries a yellow arrow: liquid travels with the gas, this is the two-phase flow.'),
        ('Cond — ВБ гріє, Evap — ВБ холодить, Standby — ВБ чекає.', 'Cond — the IDU heats, Evap — the IDU cools, Standby — the IDU waits.')], 'sm2'),
    card('Вправа для групи', 'Group exercise', [
        ('Знайдіть EEVE і покажіть, де газ зустрічається з рідиною.', 'Find EEVE and show where gas meets liquid.'),
        ('Простежте конденсат першого ВБ до ВБ, який холодить.', 'Trace the condensate of the first IDU to a cooling IDU.'),
        ('Покажіть, де в додатковому MS рідину ще раз переохолоджують.', 'Show where liquid is subcooled again in the sub MS.')], 'sm2')), 'fill')

# ================================================================ Exercise 1
S('%s%s<div class="split ex15" style="grid-template-columns:1.5fr .7fr;gap:36px"><div class="sw15 a">%s%s</div><div class="grid" style="gap:20px">%s%s</div></div>' % (
    st('ctl', 'вправа 1', 'exercise 1'), h2('Вправа 1: розфарбуйте обігрів із впорскуванням', 'Exercise 1: colour heating with injection'),
    DOC('doc_blank', 'Схема 3.1.3, Service Manual V8 HR. Кольори прибрано для вправи, стрілки лишилися.', 'Diagram 3.1.3, V8 HR Service Manual. Colours removed for the exercise, arrows kept.', 660),
    DOC('doc_heat', 'Відповідь: оригінальна схема 3.1.3. Червоний — газ, жовтий — рідина, синій — низький тиск.', 'Answer: original diagram 3.1.3. Red is gas, yellow is liquid, blue is low pressure.', 660).replace('docimg a', 'docimg an15'),
    card('Завдання', 'Tasks', [
        ('Розфарбуйте трубу ВТ і трубу НТ від ЗБ до MS.', 'Colour the HP and LP pipes from the ODU to the MS.'),
        ('Позначте два відкриті зворотні клапани мосту.', 'Mark the two open check valves of the bridge.'),
        ('Знайдіть, де рідина стає низьким тиском.', 'Find where liquid becomes low pressure.'),
        ('Покажіть лінії, у яких потоку немає.', 'Show the lines with no flow.')], 'sm2'),
    ans('Відповідь', 'Answer')), 'fill')

# ================================================================ 26 Piping limits
S('%s%s<div class="split" style="grid-template-columns:.95fr 1.05fr;gap:40px"><div>%s%s</div>%s</div>' % (
    st('des', 'траса', 'piping'), h2('Довжини і перепади висот', 'Pipe lengths and height differences'),
    DOC('doc_trace', 'IOM Hyper Heat HR, рис. 7-1', 'Hyper Heat HR IOM, fig. 7-1', 470),
    note('Рефнет і коліно — по 0,5 м екв. довжини. 60 і 90 м дозволені за графіками рис. 7-3 і 7-4; у заштрихованій зоні 7-4 трубу ВТ і рідинну між MS беруть на розмір більшими.', 'A joint and a bend are 0.5 m equivalent each. 60 and 90 m are allowed per charts 7-3 and 7-4; in the shaded area of 7-4 the HP and liquid pipes between MS boxes go up one size.'),
    table([('Ділянка', 'Section'), ('Межа, м', 'Limit, m')], [
        [('Уся траса; ділянки між MS рахують двічі', 'Total; sections between MS boxes count twice'), '≤ 1000'], [('ЗБ — найдальший ВБ, факт. / екв.', 'ODU to the farthest IDU, actual / equiv.'), '≤ 165 / 190'],
        [('ЗБ — головний MS (L1)', 'ODU to main MS (L1)'), '+≤ 110'], [('ЗБ — рефнет ЗБ', 'ODU to ODU branch joint'), '≤ 10'],
        [('ВБ — свій MS; для ВБ 72K і 96K', 'IDU to its MS; for 72K and 96K IDUs'), '≤ 60; 40'], [('ВБ — головний MS через додатковий', 'IDU to main MS via a sub box'), '≤ 90'],
        [('ЗБ вище / нижче ВБ', 'ODU above / below IDUs'), '≤ 50 / 40'], [('Висота MS — ВБ; для ВБ 72K і 96K', 'Height MS to IDU; for 72K and 96K IDUs'), '≤ 15; 10'],
        [('Висота між ВБ; для ВБ 72K і 96K', 'Height between IDUs; for 72K and 96K'), '≤ 30; 20'], [('Висота між MS', 'Height between MS boxes'), '≤ 15']], 'gl sm')), 'fill')

# ================================================================ 27 Diameters
S('%s%s<div class="grid g2 a" style="gap:40px">%s%s</div>%s' % (st('des', 'діаметри', 'sizes'), h2('Діаметри труб, мм', 'Pipe sizes, mm'),
    table([('ЗБ, kBtu/h', 'ODU, kBtu/h'), ('ВТ, L < 50 м', 'HP, L < 50 m'), ('НТ, L < 50 м', 'LP, L < 50 m'), ('ВТ, L ≥ 50 м', 'HP, L ≥ 50 m'), ('НТ, L ≥ 50 м', 'LP, L ≥ 50 m')], [
        ['72', '15,88', '19,05', '+19,05', '+28,6 *'], ['96', '19,05', '22,2', '+22,2', '22,2 *'], ['120', '19,05', '28,6', '+22,2', '28,6'], ['144–192', '22,2', '28,6', '22,2', '28,6'], ['216', '28,6', '28,6', '28,6', '+34,9'], ['240', '28,6', '34,9', '28,6', '34,9']], 'gl sm nw'),
    table([('ВБ за MS, kBtu/h', 'IDUs after, kBtu/h'), ('Газ ВТ', 'HP gas'), ('Рідина', 'Liquid'), ('Пара НТ', 'LP vapour')], [
        ['≤ 72', '15,88', '9,52', '19,05'], ['73–108', '19,05', '9,52', '22,2'], ['109–126', '19,05', '12,7', '28,6'], ['127–144', '22,2', '12,7', '28,6'], ['145–216', '22,2', '15,88', '28,6'],
        ['217–234', '28,6', '15,88', '28,6'], ['235–264', '28,6', '15,88', '34,9'], ['265–336', '28,6', '19,05', '34,9'], ['337–384', '28,6', '19,05', '41,3']], 'gl sm nw'),
    note('Ліворуч: дві труби ЗБ — головний MS (табл. 7.4 і 7.5, L — еквівалентна довжина труби ВТ, 164 фути; виділено, що зросло). Праворуч: три труби між MS (табл. 7.6). MS — ВБ, рідина / газ: до 18K 6,35 (9,52 від 15 м) / 12,7; 24–54K 9,52 / 15,88; 72K 9,52 / 19,05; 96K 9,52 / 22,2. * У IOM стандартної серії навпаки: 72 — 22,2, 96 — 28,6. Перед монтажем уточніть у Midea.',
         'Left: the two pipes from ODU to main MS (tables 7.4 and 7.5, L is the equivalent HP pipe length, 164 ft; increases are highlighted). Right: three pipes between MS boxes (table 7.6). MS to IDU, liquid / gas: up to 18K 6.35 (9.52 from 15 m) / 12.7; 24–54K 9.52 / 15.88; 72K 9.52 / 19.05; 96K 9.52 / 22.2. * The standard series IOM has them the other way round: 72 — 22.2, 96 — 28.6. Check with Midea before installation.')), 'fill')

# ================================================================ 28 MS boxes
S('%s%s<div class="split" style="grid-template-columns:.8fr 1.2fr;gap:44px">%s<div class="grid a" style="gap:20px">%s<div class="grid g2" style="gap:20px">%s%s</div></div></div>%s' % (
    st('des', 'MS-блоки', 'MS boxes'), h2('Підбір MS-блоків: порти і потужність', 'Selecting MS boxes: ports and capacity'),
    DOC('doc_msplan', 'Main MS box, 16 портів, вигляд зверху. Service Manual V8 HR, розд. 1.5', 'Main MS box, 16 ports, top view. V8 HR Service Manual, ch. 1.5', 430),
    table([('Модель', 'Model'), ('Порти', 'Ports'), ('Макс. ВБ, kBtu/h (кВт)', 'Max IDUs, kBtu/h (kW)'), ('Ш × В × Г, мм', 'W × H × D, mm')], [
        ['MDC04N10', '4', '216 (63,3)', '870 × 300 × 654'], ['MDC06N10', '6', '324 (95)', '870 × 300 × 654'], ['MDC08N10', '8', '432 (126,6)', '870 × 300 × 654'],
        ['MDC12N10', '12', '576 (168,8)', '1270 × 300 × 654'], ['MDC16N10', '16', '576 (168,8)', '1270 × 300 × 654']], 'gl sm nw'),
    card('Порт', 'Port', [('До 5 ВБ і до 54 kBtu/h (15,8 кВт).', 'Up to 5 IDUs and 54 kBtu/h (15.8 kW).'), ('Усі ВБ одного порту працюють в одному режимі.', 'All IDUs on one port run in the same mode.'), ('ВБ 72K і 96K — на два порти через комплект FQZHN-10A.', '72K and 96K IDUs use two ports with the FQZHN-10A kit.')], 'sm2'),
    card('Блок', 'Box', [('Закінчення -M — головний, -V — додатковий.', 'Suffix -M is main, -V is sub.'), ('Є дренаж 25 мм: клапани і PHE холодні.', 'There is a 25 mm drain: valves and PHEs are cold.'), ('Живлення 208/230 В, 1 фаза.', 'Power 208/230 V, single phase.')], 'sm2'),
    note('Engineering Data Book, табл. 2-1.9…2-1.12. Сума індексів ВБ — 50–150 % від ЗБ для звичайних ВБ (табл. 1-5.1).', 'Engineering Data Book, tables 2-1.9…2-1.12. IDU index total is 50–150 % of the ODU for standard IDUs (table 1-5.1).')), 'fill')

# ================================================================ 29 Example
S('%s%s<div class="split" style="grid-template-columns:.9fr 1.1fr;gap:44px">%s%s</div>%s' % (st('des', 'приклад', 'example'), h2('Приклад з інструкції: 96K + 96K і шість ВБ', 'Manual example: 96K + 96K and six IDUs'),
    '<div class="grid a" style="gap:20px">%s%s</div>' % (
        table([('ВБ', 'IDU'), 'kBtu/h', ('Де підключений', 'Where connected')], [
            ['N1', '7', ('головний MS', 'main MS')], ['N2, N3', '18, 30', ('головний MS, один порт через рефнет', 'main MS, one port via a branch joint')], ['N4', '72', ('додатковий MS, два порти', 'sub MS, two ports')], ['N5', '48', ('додатковий MS', 'sub MS')], ['N6', '18', ('додатковий MS, труба 20 м', 'sub MS, 20 m pipe')]]),
        kpi('193 / 192', 'сума ВБ до ЗБ, kBtu/h: коефіцієнт 100 %', 'IDU total to ODU, kBtu/h: 100 % ratio')),
    table([('Ділянка', 'Section'), ('Що рахуємо', 'What we count'), ('Труби, мм', 'Pipes, mm')], [
        ['L1', ('ЗБ разом 192K', 'ODUs together 192K'), ('ВТ 22,2 / НТ 28,6', 'HP 22.2 / LP 28.6')],
        ['L2', ('ВБ далі: 72 + 48 + 18 = 138K', 'IDUs after: 72 + 48 + 18 = 138K'), ('22,2 / 12,7 / 28,6', '22.2 / 12.7 / 28.6')],
        ['L3', ('ВБ далі: 48 + 18 = 66K', 'IDUs after: 48 + 18 = 66K'), ('15,88 / 9,52 / 19,05', '15.88 / 9.52 / 19.05')],
        ['L6', ('порт N2 + N3 = 48K', 'port N2 + N3 = 48K'), ('рідина 9,52 / газ 15,88', 'liquid 9.52 / gas 15.88')],
        ['d (N4)', '72K', ('рідина 9,52 / газ 19,05', 'liquid 9.52 / gas 19.05')],
        ['f (N6)', ('18K, але труба ≥ 15 м', '18K, but the pipe is ≥ 15 m'), ('+рідина 9,52 замість 6,35 / газ 12,7', 'liquid 9.52 instead of 6.35 / gas 12.7')],
        ['G1, G2', ('кожен ЗБ 96K', 'each ODU 96K'), ('ВТ 19,05 / НТ 22,2', 'HP 19.05 / LP 22.2')]], 'gl sm'),
    note('Для L2 і L3 порядок: газ ВТ / рідина / пара НТ. Схема траси — на слайді «Довжини і перепади висот». IOM Hyper Heat HR, приклад до рис. 7-7.',
         'For L2 and L3 the order is HP gas / liquid / LP vapour. The piping layout is on the “Pipe lengths” slide. Hyper Heat HR IOM, example for fig. 7-7.')), 'fill')

# ================================================================ 30 Charge
S('%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:44px"><div class="grid a" style="gap:20px"><div class="fx"><h3>%s</h3><p class="fm">%s</p></div>%s</div><div class="grid a" style="gap:20px">%s%s</div></div>%s' % (
    st('des', 'заправка', 'charge'), h2('Дозаправка: чому рахують і трубу ВТ', 'Extra charge: why the HP pipe counts too'),
    T('Дозаправка R454B', 'R454B extra charge'), 'R = R<sub>ODU</sub> + R<sub>HP</sub> + R<sub>L</sub> + R<sub>MM</sub> + R<sub>SM</sub> + R<sub>CC</sub>',
    table([('Труба, мм', 'Pipe, mm'), ('Труба ВТ, кг/м', 'HP pipe, kg/m'), ('Рідинна, кг/м', 'Liquid, kg/m')], [
        ['6,35 / 9,52', '—', '0,020 / 0,053'], ['12,7', '—', '0,100'], ['15,88', '+0,070', '0,160'], ['19,05', '+0,120', '0,240'], ['22,2', '+0,200', '0,330'], ['28,6', '+0,300', '0,575']], 'gl sm nw'),
    table([('Складова', 'Part'), ('Скільки, кг', 'How much, kg')], [
        [('ЗБ: 72K / 96K і 120K', 'ODU: 72K / 96K and 120K'), '1,04 / 4,84'], [('Головний MS: 4 / 6 / 8 / 12 / 16 портів', 'Main MS: 4 / 6 / 8 / 12 / 16 ports'), '3,2 / 3,5 / 3,8 / 4,8 / 5,4'],
        [('Додатковий MS: ті самі порти', 'Sub MS: same ports'), '1,8 / 2,1 / 2,3 / 3,0 / 3,4'], [('Коефіцієнт 100–160 % / понад 160 %', 'Ratio 100–160 % / above 160 %'), '0,8 / 1,3']], 'gl sm'),
    card('Безпека: R454B займистий, клас A2L', 'Safety: R454B is flammable, class A2L', [
        ('Уся система — менше 76,96 кг.', 'Whole system below 76.96 kg.'), ('Низ MS і ВБ — від 1,8 м над підлогою.', 'MS and IDU bottoms at least 1.8 m above the floor.'),
        ('У разі витоку MS закриває клапани порту.', 'On a leak the MS closes the port valves.')], 'sm2'),
    note('IOM Hyper Heat HR, розд. 11.2. R<sub>HP</sub> — труба ВТ від ЗБ до головного MS, R<sub>L</sub> — усі рідинні труби (в IOM вона зветься R<sub>LP</sub>). Труба ВТ може нести рідину або суміш, тому на неї є своя норма, менша за рідинну того самого діаметра. Заводська заправка ЗБ 72K–120K — 11,96 кг.',
         'Hyper Heat HR IOM, ch. 11.2. R<sub>HP</sub> is the HP pipe from ODU to main MS, R<sub>L</sub> is all liquid piping (the IOM calls it R<sub>LP</sub>). The HP pipe may carry liquid or a mix, so it has its own rate, lower than a liquid pipe of the same size. Factory charge of 72K–120K ODUs is 11.96 kg.')), 'fill')

# ================================================================ Exercise 2
S('%s%s<div class="split ex15" style="grid-template-columns:.9fr 1.1fr;gap:44px"><div class="grid" style="gap:20px">%s%s%s</div><div class="an15">%s%s</div></div>' % (
    st('des', 'вправа 2', 'exercise 2'), h2('Вправа 2: порахуйте дозаправку', 'Exercise 2: calculate the extra charge'),
    card('Система', 'The system', [
        ('Один ЗБ 96K, головний MS на 6 портів, додаткового MS немає.', 'One 96K ODU, a 6-port main MS, no sub MS.'),
        ('Чотири ВБ по 24K: коефіцієнт 100 %.', 'Four 24K IDUs: ratio 100 %.'),
        ('Труба ВТ від ЗБ до MS: 40 м екв.', 'HP pipe from ODU to MS: 40 m equivalent.'),
        ('Рідинна труба 9,52 до кожного ВБ: 10 м екв.', '9.52 mm liquid pipe to each IDU: 10 m equivalent.')], 'sm2'),
    card('Питання', 'Questions', [
        ('Скільки R454B додати на об’єкті?', 'How much R454B to add on site?'),
        ('Що зміниться, якщо труба ВТ буде 60 м?', 'What changes if the HP pipe is 60 m long?')], 'sm2'),
    ans('Відповідь', 'Answer'),
    table([('Складова', 'Part'), ('Труба ВТ 40 м', 'HP pipe 40 m'), ('Труба ВТ 60 м', 'HP pipe 60 m')], [
        ['R<sub>ODU</sub>', '4,84', '4,84'], [('R<sub>HP</sub>: діаметр і маса', 'R<sub>HP</sub>: size and mass'), ('19,05 мм: 40 × 0,120 = 4,80', '19.05 mm: 40 × 0.120 = 4.80'), ('+22,2 мм: 60 × 0,200 = 12,00', '22.2 mm: 60 × 0.200 = 12.00')],
        [('R<sub>L</sub>: 4 × 10 м, 9,52', 'R<sub>L</sub>: 4 × 10 m, 9.52'), '40 × 0,053 = 2,12', '2,12'], ['R<sub>MM</sub>', '3,50', '3,50'], ['R<sub>SM</sub>', '0', '0'], ['R<sub>CC</sub>', '0,80', '0,80'],
        [('Разом, кг', 'Total, kg'), '+16,06', '+23,26']], 'gl sm'),
    note('Довша труба ВТ впливає двічі: більше метрів і більший діаметр (від 50 м беруть 22,2 замість 19,05). Обидва варіанти в межах: додати можна до 30,64 кг для ЗБ 96K (IOM, табл. 11.7), разом із заводськими 11,96 кг вийде 28,02 або 35,22 кг, менше 76,96 кг.',
         'A longer HP pipe counts twice: more metres and a larger size (from 50 m use 22.2 instead of 19.05). Both variants are within limits: up to 30.64 kg may be added for a 96K ODU (IOM table 11.7); with the 11.96 kg factory charge the total is 28.02 or 35.22 kg, below 76.96 kg.')), 'fill')

# ================================================================ 31 V6R vs V8 HR
S('%s%s%s%s' % (st('des', 'порівняння', 'comparison'), h2('V6R і V8 Hyper Heat HR поруч', 'V6R and V8 Hyper Heat HR side by side'),
    table([('Показник', 'Parameter'), ('V6R (урок 6)', 'V6R (lesson 6)'), 'V8 Hyper Heat HR'], [
        [('Труби від ЗБ', 'Pipes from the ODU'), '3', '2'], [('Де розділяють газ і рідину', 'Where gas and liquid are separated'), ('у ЗБ, фази йдуть окремо', 'in the ODU, phases travel apart'), ('у головному MS, сепаратор L/S', 'in the main MS, L/S separator')],
        [('Холодоагент', 'Refrigerant'), 'R410A', ('R454B, GWP 466, A2L', 'R454B, GWP 466, A2L')], [('Обігрів надворі до', 'Heating down to'), '−25 °C', '−30 °C'],
        [('Порт MS', 'MS port'), ('≤ 5 ВБ, 16 кВт', '≤ 5 IDUs, 16 kW'), ('≤ 5 ВБ, 15,8 кВт', '≤ 5 IDUs, 15.8 kW')], [('Найдальший ВБ, факт. / екв.', 'Farthest IDU, actual / equiv.'), ('175 / 200 м', '175 / 200 m'), ('165 / 190 м', '165 / 190 m')],
        [('Гаряча вода від системи', 'Hot water from the system'), ('гідромодуль 25–80 °C', 'hydro module 25–80 °C'), ('в IOM не описано', 'not described in the IOM')],
        [('Мережа', 'Power grid'), ('+50 Гц, підходить для України', '50 Hz, suits Ukraine'), ('!60 Гц, Північна Америка', '60 Hz, North America')]], 'gl c'),
    note('V6R: Engineering Data Book, EU, 2022. V8 Hyper Heat HR: IOM 2026-03-18 і сторінка серії.', 'V6R: Engineering Data Book, EU, 2022. V8 Hyper Heat HR: IOM 2026-03-18 and the series page.')), 'fill')

# ================================================================ 32 Errors
S('%s%s%s%s' % (st('des', 'сервіс', 'service'), h2('Коди і симптоми двотрубної системи', 'Codes and symptoms of a two-pipe system'),
    table([('Код або симптом', 'Code or symptom'), ('Що означає', 'What it means'), ('Що перевірити', 'What to check')], [
        ['!U13', ('ЗБ не бачить головного MS', 'The ODU does not see the main MS'), ('адресу 1, зв’язок ЗБ — MS, живлення MS', 'address 1, ODU to MS link, MS power')],
        ['!U54', ('MS підключено до ЗБ «тепловий насос»', 'An MS is connected to a heat pump ODU'), ('модель ЗБ: має бути серія 2R', 'the ODU model: it must be the 2R series')],
        ['A82', ('Несправність MS-блока', 'MS box fault'), ('код на платі самого MS', 'the code on the MS board')],
        ['bA1', ('HyperLink не може рухати ЕРВ MS-блока', 'HyperLink cannot move the MS box EEV'), ('живлення MS, кабель HyperLink ≥ 1,5 мм² і ≤ 200 м, клапан, плати', 'MS power, HyperLink cable ≥ 1.5 mm² and ≤ 200 m, the valve, boards')],
        ['P12, P22', ('Захист за високим і низьким тиском', 'High and low pressure protection'), ('запірні клапани, заправку, вентилятори', 'stop valves, charge, fans')],
        [('ВБ холодить слабо і шумить', 'IDU cools poorly and is noisy'), ('Газ у рідинній лінії', 'Gas in the liquid line'), ('переохолодження за Tm, заправку, діаметри', 'subcooling by Tm sensors, charge, pipe sizes')],
        [('Холодно на одному порту, коли треба тепло', 'One port is cold when heat is needed'), ('EEVn-D не перемкнувся або переплутано порт', 'EEVn-D did not switch or the port is swapped'), ('адресу ВБ і порту, роз’єм клапана', 'IDU and port address, valve connector')]], 'gl sm'),
    note('Коди — IOM Hyper Heat HR, таблиця помилок. Два останні рядки — висновок з роботи контуру, у таблиці Midea їх немає.', 'Codes are from the Hyper Heat HR IOM error table. The last two rows follow from how the circuit works; they are not in the Midea table.')), 'fill')

# ================================================================ Exercise 3
def case(n, t, q, w, c):
    return '<div class="fx cs15"><h3>%s</h3><p>%s</p><div class="an15"><b>%s</b><p>%s</p><b>%s</b><p>%s</p></div></div>' % (T('%d. %s' % (n, t[0]), '%d. %s' % (n, t[1])), T(*q), T('Чому', 'Why'), T(*w), T('Що перевірити', 'What to check'), T(*c))


S('%s%s<div class="grid g3 a ex15" style="gap:28px">%s%s%s</div><div class="rw15">%s%s</div>' % (st('des', 'вправа 3', 'exercise 3'), h2('Вправа 3: знайдіть причину', 'Exercise 3: find the cause'),
    case(1, ('Гріти нічим', 'No heat'), ('Переважно охолодження. Три ВБ холодять добре, четвертий має гріти, але дме прохолодним.', 'Mainly cooling. Three IDUs cool well, the fourth should heat but blows cool air.'),
         ('Якщо EEVE не відкрився, весь газ конденсується в ЗБ. Трубою ВТ іде лише рідина, і сепаратору нема що віддати на обігрів.', 'If EEVE did not open, all gas condenses in the ODU. The HP pipe carries only liquid and the separator has no gas for heating.'),
         ('EEVE і його роз’єм; потім EEVn-D цього порту.', 'EEVE and its connector; then EEVn-D of this port.')),
    case(2, ('Шумить дальній MS', 'Noisy far MS'), ('Охолодження. ВБ на головному MS працюють добре, на додатковому холодять слабо і шиплять.', 'Cooling. IDUs on the main MS work well, those on the sub MS cool poorly and hiss.'),
         ('Рідина закипає дорогою до додаткового MS: вона відходить перед PHE B, а PHE C її не переохолодив.', 'Liquid flashes on the way to the sub MS: it branches off before PHE B, and PHE C did not subcool it.'),
         ('EEV2 і датчики Tm додаткового MS, діаметр рідинної труби між MS, заправку.', 'EEV2 and Tm sensors of the sub MS, the liquid pipe size between MS boxes, the charge.')),
    case(3, ('«Переплутані» труби', '“Swapped” pipes'), ('Обігрів на морозі. Манометр на трубі НТ показує більше, ніж датчик LP. Монтажник хоче переварити труби.', 'Heating in frost. A gauge on the LP pipe reads higher than the LP sensor. The installer wants to swap the pipes.'),
         ('Це норма: з впорскуванням трубою НТ іде рідина, яка ще не пройшла EEVA/B.', 'This is normal: with injection the LP pipe carries liquid that has not passed EEVA/B yet.'),
         ('Тиск всмоктування за датчиком LP. Труби не чіпати.', 'Suction pressure at the LP sensor. Leave the pipes alone.')),
    ans('Відповіді', 'Answers'),
    note('Причини виведено з роботи контуру, це не таблиця несправностей Midea.', 'The causes are derived from how the circuit works; this is not a Midea fault table.')), 'fill')

# ================================================================ 33 Conclusions
take = [('Труба ВТ завжди йде до MS, труба НТ завжди назад. Це робить міст із чотирьох зворотних клапанів.', 'The HP pipe always flows to the MS, the LP pipe always back. A bridge of four check valves does it.'),
        ('«Переважно охолодження»: у трубі ВТ газ разом із рідиною, їх розділяє L/S головного MS.', 'Mainly cooling: gas and liquid share the HP pipe, the main MS L/S splits them.'),
        ('«Переважно обігрів»: суміш повертається трубою НТ, її розділяє L/S зовнішнього блока.', 'Mainly heating: the mix returns by the LP pipe, the outdoor unit L/S splits it.'),
        ('Рекуперація — це конденсат від ВБ обігріву, який живить ВБ охолодження всередині MS.', 'Heat recovery is condensate from heating IDUs feeding cooling IDUs inside the MS.'),
        ('Один головний MS на систему; порт до 5 ВБ і 15,8 кВт; ЗБ — головний MS до 110 м.', 'One main MS per system; a port takes up to 5 IDUs and 15.8 kW; ODU to main MS up to 110 m.'),
        ('Серія на 60 Гц. Для проєкту в Україні з рекуперацією беремо V6R.', 'This is a 60 Hz series. For a heat recovery project in Ukraine use V6R.')]
S('%s%s<div class="tk a">%s</div>' % (tag('Висновки', 'Conclusions'), h2('Що запам’ятати про двотрубну рекуперацію', 'What to remember about two-pipe heat recovery'),
    ''.join('<div class="ti"><em>%d</em><p>%s</p></div>' % (i + 1, T(*x)) for i, x in enumerate(take))))

# ================================================================ 34–35
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('15 хвилин', '15 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім тест на 12 запитань.', 'First your questions, then a 12-question test.')), 'divider')
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:60px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('З питань VRF з рекуперацією звертайтеся до свого менеджера Ромстал.', 'For heat recovery VRF questions contact your Romstal manager.'), LOGO), 'divider')

html = page(HERE, title='Урок 15. Midea V8 Hyper Heat: рекуперація на двох трубах',
            foot=('Урок 15 · Midea V8 Hyper Heat: рекуперація на двох трубах', 'Lesson 15 · Midea V8 Hyper Heat: two-pipe heat recovery'),
            css=('deck.css', 'lesson0.css', 'lesson3.css', 'lesson5.css', 'lesson6.css', 'lesson7.css', 'lesson15.css'), n=15,
            pics=['v8hr', 'v8ref', 'v8hr6', '', 'v8cas v8wall', 'v8hr20', 'v8duct', 'v8wdc'],
            line=[('v8hr', 290), ('v8cas', 120), ('v8duct', 70), ('v8wall', 80), ('v8wdc', 120)])
open(OUT, 'w').write(html)
print('slides', len(slides), 'bytes', len(html))
