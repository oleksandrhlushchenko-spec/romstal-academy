#!/usr/bin/env python3
"""Урок 14 · Romstal Selector: підбір обладнання онлайн. Запуск: python3 prep.py && python3 build.py [out.html]
Джерела:
  • Сайт romstal-selector.pages.dev, вхід фахівця (Alex), версія 0.1.220, база номенклатури 10.11.2026 — скриншоти 2026-12-14 (shots/, prep.py).
  • Вбудована «Інструкція» застосунку (Кондиціонування, Важливо знати) — тексти алгоритму і обмежень.
  • Репозиторій oleksandrhlushchenko-spec/hp-selector-app: README, docs/TZ.md, docs/ALGORITHMS.md (принципи, розділи, методики).
  • Відеоінструкції Romstal Selector на Google Диску (папка 1YKuHspvJl7MXuEPwhoxJpS1DINC6E0jg): кадри входу і звіту PDF.
Alex: уся програма приблизно порівну, лише справжні скриншоти. Генератор і стиль з уроку 2, додатки в lesson8.css."""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from prep import CROPS  # noqa: E402

A = os.path.join(HERE, 'assets')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lesson8-romstal-selector.html')
URL = 'romstal-selector.pages.dev'


def b64(path, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())


LOGO = b64('/mnt/project-files/brand/romstal-logo.png', 'image/png')
FONT = open(os.path.join(A, 'font.css')).read()
IMG, SIZE = {}, {}
for k, (f, box, hide) in CROPS.items():
    p = os.path.join(HERE, 'img', k + '.webp')
    IMG[k] = b64(p, 'image/webp')
    from PIL import Image
    SIZE[k] = Image.open(p).size


def T(uk, en):
    return '<span class="l-uk">%s</span><span class="l-en">%s</span>' % (uk, en)


def tag(uk, en, cls=''):
    return '<div class="a"><span class="tag %s">%s</span></div>' % (cls, T(uk, en))


def h2(uk, en):
    return '<h2 class="a">%s</h2>' % T(uk, en)


def note(uk, en):
    return '<p class="note a">%s</p>' % T(uk, en)


def card(h_uk, h_en, items, cls=''):
    li = ''.join('<li>%s</li>' % T(a, b) for a, b in items)
    return '<div class="card %s"><h3>%s</h3><ul>%s</ul></div>' % (cls, T(h_uk, h_en), li)


def badge(num, uk, en_):
    return '<div class="bdg"><b>%s</b><small>%s</small></div>' % (num, T(uk, en_))


def SHOT(k, maxw, maxh, marks=(), boxes=(), bar=True, cap=None, delay=0.5):
    """real screenshot k scaled into maxw x maxh; marks = [(n, x, y)] and boxes = [(x0, y0, x1, y1)] in ORIGINAL screenshot pixels"""
    w, h = SIZE[k]
    s = min(maxw / w, (maxh - (34 if bar else 0)) / h)
    W, H = round(w * s), round(h * s)
    box = CROPS[k][1] or (0, 0, w, h)
    bx, by = box[0], box[1]
    m = ''
    for i, (n, x, y) in enumerate(marks):
        m += '<b class="mk" style="left:%.2f%%;top:%.2f%%;animation-delay:%.2fs">%s</b>' % ((x - bx) * 100 / w, (y - by) * 100 / h, delay + i * 0.18, n)
    for i, (x0, y0, x1, y1) in enumerate(boxes):
        m += '<i class="mkbox" style="left:%.2f%%;top:%.2f%%;width:%.2f%%;height:%.2f%%;animation-delay:%.2fs"></i>' % (
            (x0 - bx) * 100 / w, (y0 - by) * 100 / h, (x1 - x0) * 100 / w, (y1 - y0) * 100 / h, delay + 0.3 + i * 0.2)
    b = '<div class="bar"><i></i><i></i><i></i><span>%s</span></div>' % URL if bar else ''
    c = '<p class="cap">%s</p>' % T(*cap) if cap else ''
    return '<div class="shotcol a"><div class="shot" style="width:%dpx">%s<div class="sw"><img src="%s" width="%d" height="%d">%s</div></div>%s</div>' % (
        W, b, IMG[k], W, H, m, c)


def pts(items, cls='', start=0.35):
    """numbered points: items = [(n, uk, en)]; n = '' gives a blue bullet"""
    out = ''
    for i, (n, u, e) in enumerate(items):
        out += '<div class="pt %s" style="animation-delay:%.2fs"><em>%s</em><p>%s</p></div>' % ('' if n else 'n', start + i * 0.12, n or '•', T(u, e))
    return '<div class="pts %s">%s</div>' % (cls, out)


slides = []


def S(html, cls=''):
    slides.append('<section class="slide %s">%s</section>' % (cls, html))


SEC = {'in': ('Знайомство', 'Getting started'), 'hp': ('Тепловий насос', 'Heat pump'), 'ht': ('Системи опалення', 'Heating systems'),
       'ac': ('Кондиціонування', 'Air conditioning'), 'vt': ('Вентиляція', 'Ventilation'), 'iv': ('Інвертори та АКБ', 'Inverters and batteries'),
       'pr': ('Проєкт і звіт', 'Project and report')}


def st(k, extra=None):
    u, e = SEC[k]
    if extra:
        u, e = u + ' · ' + extra[0], e + ' · ' + extra[1]
    return tag(u, e)


def SS(sec, extra, hu, he, body, cls=''):
    """standard screenshot slide: section tag + title + body"""
    S('%s%s%s' % (st(sec, extra), h2(hu, he), body), 'sl8 ' + cls)


def split(left, right, cols='1.42fr .58fr', gap=34, align='start'):
    return '<div class="split" style="grid-template-columns:%s;gap:%dpx;align-items:%s">%s<div>%s</div></div>' % (cols, gap, align, left, right)


# ================================================================ 1 Title
S('''
<div class="title-grid" style="grid-template-columns:1fr 1fr">
 <div>
  %s
  <h1 class="a" style="margin-top:46px;font-size:92px">%s</h1>
  <p class="lead a" style="margin-top:28px">%s</p>
  <div class="bdgs a" style="margin-top:38px">%s%s%s%s</div>
 </div>
 <div>%s</div>
</div>''' % (tag('Урок 14 · Для проєктувальників', 'Lesson 14 · For design engineers', 'grad'),
             T('Romstal <span class="c">Selector</span>', 'Romstal <span class="c">Selector</span>'),
             T('Онлайн-підбір обладнання Romstal: теплові насоси, котли й тепла підлога, кондиціонування і фанкойли, вентиляція, інвертори. Специфікація з артикулами, проєкт і звіт PDF',
               'Online selection of Romstal equipment: heat pumps, boilers and underfloor heating, air conditioning and fan coils, ventilation, inverters. Specification with item codes, project and PDF report'),
             badge('5', 'розділів підбору', 'selection sections'), badge('0 ₴', 'ціни не показуються', 'no prices shown'),
             badge('PDF', 'звіт і проєкт', 'report and project'), badge('UA · EN', 'мова інтерфейсу', 'interface language'),
             SHOT('main', 860, 640, delay=0.9)), 'title')

# ================================================================ 2 Agenda
agenda = [('5', 'Що це за програма, вхід, головний екран', 'What the app is, sign-in, main screen'),
          ('8', 'Тепловий насос: тепловтрати, бівалентність, басейн', 'Heat pump: heat loss, bivalent point, pool'),
          ('6', 'Котли і тепла підлога', 'Boilers and underfloor heating'),
          ('10', 'Кондиціонування: спліт, ATOM T, VRF, фанкойли', 'Air conditioning: split, ATOM T, VRF, fan coils'),
          ('5', 'Вентиляція з рекуперацією', 'Ventilation with heat recovery'),
          ('3', 'Інвертори та АКБ', 'Inverters and batteries'),
          ('8', 'Проєкт, звіт PDF, обмеження', 'Project, PDF report, limitations')]
ag = ''.join('<div class="ag"><em>%s\'</em>%s</div>' % (m, T(u, e)) for m, u, e in agenda)
S('%s%s<div class="agenda a">%s</div><div class="ag qa a" style="margin-top:22px;max-width:820px"><em>15\'</em>%s</div>%s' % (
    tag('План уроку · 1 год', 'Lesson plan · 1 h'), h2('Що розберемо сьогодні', 'What we will cover today'), ag,
    T('Запитання та тест', 'Q&A and test'),
    note('Урок 2 був про ручний розрахунок VRF за техданими. Сьогодні — як те саме і більше робить програма, і що після неї лишається проєктувальнику. Усі скриншоти — з робочої версії сайту.',
         'Lesson 2 covered manual VRF calculation from the tech data. Today: how the software does that and more, and what is still left to the designer. All screenshots are from the live website.')))

# ================================================================ 3 What it is
secs = [('hp', 'Тепловий насос', 'Heat pump', 'Тепловтрати і підбір, за потужністю, басейн', 'Heat loss and selection, by capacity, pool'),
        ('ht', 'Системи опалення', 'Heating systems', 'Котли електро і газ, каскади; тепла підлога', 'Electric and gas boilers, cascades; underfloor heating'),
        ('ac', 'Кондиціонування', 'Air conditioning', 'Спліт, мульти-спліт, ATOM T, VRF V8, Quantum; фанкойли', 'Split, multi-split, ATOM T, V8 VRF, Quantum; fan coils'),
        ('vt', 'Вентиляція', 'Ventilation', 'Установки з рекуперацією, повітроводи Stabile, стінові', 'Heat recovery units, Stabile ducts, wall units'),
        ('iv', 'Інвертори та АКБ', 'Inverters and batteries', 'Резервне живлення, збірки за брендами, сонячні панелі', 'Backup power, kits by brand, solar panels'),
        ('pr', 'Проєкт', 'Project', 'План будинку, проєкт з кількох підборів, PDF, Excel', 'House plan, multi-selection project, PDF, Excel')]
S('''%s%s<div class="split" style="grid-template-columns:.9fr 1.1fr;gap:44px;align-items:start">
<div class="grid a" style="gap:20px">%s%s</div>
<div><div class="secs">%s</div>
<div class="a" style="margin-top:28px"><p class="lead" style="font-size:24px">%s</p><span class="url">%s</span></div></div></div>''' % (
    st('in'), h2('Що таке Romstal Selector', 'What Romstal Selector is'),
    card('Принципи', 'Principles', [('<b>Попередній підбір</b> обладнання Romstal зі специфікацією з артикулами. Це не проєкт.', '<b>Preliminary selection</b> of Romstal equipment with an item-code specification. It is not a design.'),
                                    ('<b>Без цін</b> — ні в програмі, ні в специфікаціях, ні в PDF.', '<b>No prices</b> — not in the app, the specifications or the PDF.'),
                                    ('Потужності — з технічних мануалів виробника, артикули й назви — з прайсу і romstal.ua, обв’язка ТН — за альманахом Romstal 2026.', 'Capacities come from the manufacturer’s technical manuals, codes and names from the price list and romstal.ua, heat pump piping from the Romstal 2026 almanac.'),
                                    ('Методика кожного розрахунку — коротко за кнопкою «i» у розділі.', 'Each calculation method is summarised behind the “i” button in its section.')], 'sm2'),
    card('Де працює', 'Where it runs', [('Сайт у браузері: ПК, планшет, телефон. Введені дані зберігаються в браузері між запусками.', 'Website in a browser: PC, tablet, phone. Inputs are kept in the browser between sessions.'),
                                        ('Веб-архів для ПК без інтернету і MCP-сервер, щоб підбирати через ІІ-асистента.', 'An offline web archive for PCs and an MCP server for selection via an AI assistant.')], 'sm2'),
    ''.join('<div class="sc %s" style="animation-delay:%.2fs"><h3>%s</h3><p>%s</p></div>' % (c, 0.3 + i * 0.1, T(a, b), T(d, e)) for i, (c, a, b, d, e) in enumerate(secs)),
    T('Адреса сайту:', 'Website address:'), URL), 'sl8')

# ================================================================ 4 Sign-in
S('''%s%s<div class="grid a" style="grid-template-columns:.95fr 1.05fr .95fr;gap:30px;align-items:start">
<div>%s%s</div><div>%s</div><div>%s</div></div>''' % (
    st('in', ('вхід', 'sign-in')), h2('Вхід: клієнт або фахівець', 'Sign-in: client or specialist'),
    SHOT('role', 540, 220, marks=[('1', 40, 140), ('2', 40, 235)], bar=False),
    pts([('1', '<b>«Я клієнт»</b> — коротка анкета: ім’я і телефон обов’язкові, область і email за бажанням. Меню спрощене: розрахунки і налаштування.',
          '<b>“I am a client”</b> — a short form: name and phone required, region and email optional. A simplified menu: calculations and settings.'),
         ('2', '<b>«Фахівець Romstal»</b> — вхід за робочим email і паролем. Доступно все: проєкт будинку, друк, специфікації.',
          '<b>“Romstal specialist”</b> — sign in with a work email and password. Everything is available: house project, printing, specifications.')], 'sm', 0.6),
    SHOT('client', 560, 560, bar=False, cap=('Анкета клієнта: дані йдуть менеджеру Romstal разом з підбором, коли клієнт натисне «Надіслати менеджеру».',
                                               'Client form: the data goes to a Romstal manager with the selection when the client presses “Send to manager”.')),
    SHOT('login', 520, 380, bar=False, cap=('Немає облікового запису — «Зареєструватися»: інженер чи менеджер подає заявку, доступ відкриває адміністратор після перевірки. Пароль зберігається лише як хеш.',
                                              'No account — “Register”: an engineer or manager applies, the administrator opens access after a check. The password is stored only as a hash.'))), 'sl8')

# ================================================================ 5 Main screen and search
SS('in', ('головний екран', 'main screen'), 'Головний екран і пошук за артикулом', 'Main screen and search by item code',
   split(SHOT('main', 1040, 700, marks=[('1', 196, 270), ('2', 592, 159), ('3', 592, 330), ('4', 196, 466), ('5', 196, 578)]),
         pts([('1', 'Розділи — ліворуч і плитками в центрі; кожен має свій колір, він же в PDF.', 'Sections — on the left and as tiles in the centre; each has its own colour, also used in the PDF.'),
              ('2', '<b>Пошук</b> за артикулом або назвою по всій номенклатурі програми: знайдену позицію — «Додати в проєкт».', '<b>Search</b> by code or name across the whole catalogue: add a found item to the project.'),
              ('3', 'Введені дані в розділах зберігаються; «Новий розрахунок» скидає розділ.', 'Section inputs are kept; “New calculation” resets the section.'),
              ('4', 'Проєкт будинку, проєкт «друк і PDF», налаштування.', 'House project, “print and PDF” project, settings.'),
              ('5', 'Мова інтерфейсу і звіту: українська або англійська.', 'Interface and report language: Ukrainian or English.')], 'sm'), '1.2fr .8fr'))

# ================================================================ 6 Settings
SS('in', ('налаштування', 'settings'), 'Налаштування: регіон, запас труб, тарифи', 'Settings: region, pipe margin, tariffs',
   split('<div class="shots2" style="grid-template-columns:1fr 1fr">%s%s</div>' % (
       SHOT('settings', 560, 470, marks=[('1', 592, 230)]),
       SHOT('setcalc', 560, 700, marks=[('2', 592, 96), ('3', 592, 316), ('4', 592, 520)], delay=0.8)),
         pts([('', '<b>Інтерфейс</b> — мова і тема; <b>Менеджер</b> — ПІБ і телефон, вони друкуються в PDF.', '<b>Interface</b> — language and theme; <b>Manager</b> — name and phone, printed in the PDF.'),
              ('1', '<b>Розрахунки</b> — спільні умови для всіх розділів.', '<b>Calculations</b> — common conditions for all sections.'),
              ('2', '<b>Кліматичний регіон</b>: Україна −23 / +37 °C або Північ, Центр, Схід, Захід, Південь. Від нього — тепловтрати, сезон ТН, догрів вентиляції.', '<b>Climate region</b>: Ukraine −23 / +37 °C or North, Centre, East, West, South. It drives heat loss, the heat pump season and ventilation reheat.'),
              ('3', '<b>Запас на труби</b> 0–20 %, за замовчуванням 10 %: до всіх довжин труб у специфікаціях.', '<b>Pipe margin</b> 0–20 %, 10 % by default: added to all pipe lengths in specifications.'),
              ('4', '<b>Тарифи</b> для річних витрат: електроенергія, газ, двозонний лічильник.', '<b>Tariffs</b> for annual costs: electricity, gas, two-zone meter.'),
              ('', '<b>Дані</b> — резервна копія і відновлення; <b>Інструкція</b> — 12 тем зі схемами.', '<b>Data</b> — backup and restore; <b>Guide</b> — 12 topics with diagrams.')], 'sm'), '1.18fr .82fr'))

# ================================================================ 7 HP heat loss
SS('hp', ('тепловтрати', 'heat loss'), 'Тепловий насос: розрахунок тепловтрат', 'Heat pump: heat loss calculation',
   split(SHOT('hploss', 1080, 700, marks=[('1', 214, 153), ('2', 214, 318), ('3', 214, 470), ('4', 630, 175), ('5', 630, 330), ('6', 1128, 269)]),
         pts([('1', 'Три режими: <b>Тепловтрати</b>, <b>Потужність</b> (навантаження відоме), <b>Басейн</b>.', 'Three modes: <b>Heat loss</b>, <b>Capacity</b> (load known), <b>Pool</b>.'),
              ('2', 'Будинок або квартира, площа, люди для ГВП; далі поверхи, утеплення, вікна, вентиляція.', 'House or flat, area, people for DHW; then floors, insulation, windows, ventilation.'),
              ('3', 'Опалювальні прилади задають подачу: тепла підлога 35, фанкойли 45, радіатори 55 / 65 °C. Тип ТН.', 'Emitters set the flow temperature: underfloor 35, fan coils 45, radiators 55 / 65 °C. Heat pump type.'),
              ('4', 'Потрібна потужність = тепловтрати при −23 °C (спрощено за ДСТУ EN 12831) + ГВП.', 'Required capacity = heat loss at −23 °C (simplified EN 12831) + DHW.'),
              ('5', 'Порівняння типів ТН з річними витратами: натисніть рядок, щоб обрати.', 'Heat pump types compared with annual costs: click a row to choose.'),
              ('6', 'Специфікація: спрощена або повна з обв’язкою.', 'Specification: simplified or full with piping.')], 'sm'), '1.3fr .7fr'))

# ================================================================ 8 HP bivalent
SS('hp', ('результат', 'result'), 'Результат: точка бівалентності і догрів', 'Result: bivalent point and backup heat',
   split(SHOT('hpbiv', 1080, 700, marks=[('1', 630, 265), ('2', 630, 360), ('3', 630, 415), ('4', 630, 552)], boxes=[(640, 160, 1120, 625)]),
         pts([('1', 'Потужність ТН у точці підбору: <b>12,9 кВт при −7 °C</b>, покриття навантаження 118 %.', 'Heat pump capacity at the selection point: <b>12.9 kW at −7 °C</b>, 118 % load coverage.'),
              ('2', 'Точка бівалентності −9 °C, частка енергії від ТН за сезон 95 %.', 'Bivalent point −9 °C, heat pump share of seasonal energy 95 %.'),
              ('3', 'Догрів 333 год за сезон від зовнішнього джерела 14 кВт — за годинами стояння температур регіону.', 'Backup for 333 h per season from a 14 kW external source — by the region’s temperature-hour bins.'),
              ('4', 'Якщо точки немає в мануалі, значення екстраполюється і програма попереджає.', 'If a point is missing in the manual, it is extrapolated and the app warns.'),
              ('', 'Режим: ТН + ТЕН або бівалентна точка −7 / +2 / +7 °C. Додаткове джерело — котел Romstal, газ або електро, «нестача» чи «повний резерв».', 'Mode: heat pump + heater or bivalent point −7 / +2 / +7 °C. Backup — a Romstal boiler, gas or electric, “shortfall” or “full backup”.')], 'sm'), '1.3fr .7fr'))

# ================================================================ 9 HP energy + full spec
SS('hp', ('енергія і специфікація', 'energy and specification'), 'Енергія за рік і повна специфікація', 'Annual energy and the full specification',
   '<div class="grid a" style="grid-template-columns:auto auto 1fr;gap:34px;align-items:start">%s%s%s</div>' % (
       SHOT('hpenergy', 600, 600, bar=False, boxes=[(1143, 300, 1545, 460)]),
       SHOT('hpspec', 520, 700, bar=False, boxes=[(1143, 196, 1545, 230)], delay=0.8),
       pts([('', 'Тепло на опалення <b>26 141</b> і ГВП <b>2 865 кВт·год</b>; ТН споживає <b>10 561 кВт·год</b>, SCOP системи 2,7.', 'Heating <b>26,141</b> and DHW <b>2,865 kWh</b>; the heat pump uses <b>10,561 kWh</b>, system SCOP 2.7.'),
            ('', 'Витрати за рік: ТН проти газового котла й електрокотла за тарифами з налаштувань. Тут газ дешевший, електрокотел — набагато дорожчий.', 'Annual cost: heat pump vs gas and electric boilers at the tariffs from settings. Here gas is cheaper, an electric boiler far more expensive.'),
            ('', '<b>Повна</b> специфікація — за модулями обв’язки альманаху Romstal: буферна ємність, бойлер ГВП, датчик, розширювальний бак, клапани, групи.', 'The <b>full</b> specification follows the Romstal almanac piping modules: buffer tank, DHW cylinder, sensor, expansion vessel, valves, pump groups.'),
            ('', 'Котел із комплектом димоходу підставляється замість позиції «резервне джерело». Однакові артикули — одним рядком.', 'The boiler with its flue kit replaces the “backup source” line. Identical codes are merged into one row.')], 'sm')))

# ================================================================ 10 Pool
SS('hp', ('басейн', 'pool'), 'Басейн: потужність підігріву', 'Pool: heating capacity',
   split(SHOT('pool', 1080, 700, marks=[('1', 214, 169), ('2', 214, 290), ('3', 214, 505), ('4', 752, 150), ('5', 752, 260), ('6', 752, 615)]),
         pts([('1', 'Відкритий або в приміщенні.', 'Outdoor or indoor.'),
              ('2', 'Розміри, середня глибина, температура води, призначення.', 'Size, mean depth, water temperature, use.'),
              ('3', 'Сезон, вітер, накриття, температура заповнення, час розігріву; тарифи для порівняння.', 'Season, wind, cover, fill temperature, heat-up time; tariffs for comparison.'),
              ('4', 'Потрібна потужність ТН — більше з двох: підтримання температури або розігрів.', 'Required capacity — the larger of maintaining temperature or heating up.'),
              ('5', 'Приклад 8 × 4 × 1,5 м, 28 °C: підтримання 10,1, розігрів за 72 год 14,8 кВт.', 'Example 8 × 4 × 1.5 m, 28 °C: maintaining 10.1, heat-up in 72 h 14.8 kW.'),
              ('6', 'Підбір Midea Poolseidon, каскадом, якщо одного мало.', 'Midea Poolseidon selected, in a cascade if one is not enough.')], 'sm'), '1.3fr .7fr'))

# ================================================================ 11 Boilers
SS('ht', ('котли', 'boilers'), 'Котли: електричні, газові, каскад', 'Boilers: electric, gas, cascade',
   split('<div class="shots2">%s%s</div>' % (
       SHOT('boilel', 1000, 290, marks=[('1', 214, 169), ('2', 214, 296)]),
       SHOT('boilgas', 1000, 440, marks=[('3', 752, 220), ('4', 752, 370), ('5', 752, 495)], delay=0.9)),
         pts([('1', 'Тип котла і потрібна потужність — підбір <b>без запасу</b>.', 'Boiler type and required capacity — selection <b>without margin</b>.'),
              ('2', 'Живлення 230 В або 3 × 400 В: електрокотли Romstal Habitat 6–36 кВт. ГВП: без, проточна, бойлер.', 'Supply 230 V or 3 × 400 V: Romstal Habitat electric boilers 6–36 kW. DHW: none, instantaneous, cylinder.'),
              ('3', 'Газові конденсаційні EcoHeat 500. 150 кВт + бойлер → каскад 2 × 90K (170 кВт), другий варіант 4 × 50K.', 'EcoHeat 500 gas condensing. 150 kW + cylinder → cascade 2 × 90K (170 kW), alternative 4 × 50K.'),
              ('4', 'Специфікація: котли, комплект димоходу на кожен, датчик бойлера.', 'Specification: boilers, a flue kit for each, cylinder sensor.'),
              ('5', 'Примітки: ГВП з пріоритетом не додається до опалення; каскадний регулятор, гідрострілка, каскадний димохід — за проєктом.', 'Notes: priority DHW is not added to heating; cascade controller, low-loss header, cascade flue — per design.')], 'sm'), '1.25fr .75fr'))

# ================================================================ 12 Underfloor
SS('ht', ('тепла підлога', 'underfloor'), 'Тепла підлога: контури, колектор, трасування', 'Underfloor heating: loops, manifold, routing',
   '<div class="grid" style="grid-template-columns:auto auto;gap:30px;align-items:start;justify-content:start">%s%s</div>%s' % (
       SHOT('floor', 1000, 520, marks=[('1', 214, 245), ('2', 214, 375), ('3', 214, 455), ('4', 630, 118), ('5', 630, 352), ('6', 1128, 400)]),
       SHOT('floorrt', 440, 500, bar=False, cap=('Трасування «равликом» — орієнтовне, не робоче креслення.', 'Spiral routing — indicative, not a working drawing.'), delay=1.0),
         pts([('1', 'Кімнати: назва, призначення задає температуру (20 °C, санвузол 25 °C).', 'Rooms: name, use sets the temperature (20 °C, bathroom 25 °C).'),
              ('2', 'Розміри і тепловтрати кімнати.', 'Room size and heat loss.'),
              ('3', 'Покриття підлоги, форма (прямокутна або Г), крок — підбирається.', 'Floor finish, shape (rectangle or L), pitch — selected.'),
              ('4', 'Подача / зворот 37 / 30,6 °C, контури, довжина труби, витрата, колектор, найбільша втрата тиску.', 'Flow / return 37 / 30.6 °C, loops, pipe length, flow rate, manifold, highest pressure loss.'),
              ('5', 'Попередження: у санвузлі підлога не дає потрібного тепла при обмеженні температури поверхні 33 °C — догрів рушникосушкою.', 'Warning: the bathroom floor cannot cover the load at the 33 °C surface limit — add a towel rail.'),
              ('6', 'Специфікація: труба PE-RT, колектор, шафа, приводи, терморегулятори, ізоляція, мати.', 'Specification: PE-RT pipe, manifold, cabinet, actuators, thermostats, insulation, boards.')], 'sm c3')))

# ================================================================ 13 AC algorithm
algo = [('1', 'Навантаження = площа × 100 або 150 Вт/м², або задається в кВт.', 'Load = area × 100 or 150 W/m², or entered in kW.'),
        ('2', 'Внутрішній блок — найменший потрібного типу, що покриває навантаження; якщо одного мало — до 10 однакових.', 'Indoor unit — the smallest of the chosen type that covers the load; if one is not enough — up to 10 identical.'),
        ('3', 'Система — перша, що проходить: спліт Ecovent 500 → ATOM T (1–2 системи, до 33 кВт) → V8 EasyFit → V8 PRO (каскад 1–3 модулі).', 'System — the first that fits: Ecovent 500 split → ATOM T (1–2 systems, up to 33 kW) → V8 EasyFit → V8 PRO (1–3 module cascade).'),
        ('4', 'Приміщення, яким VRF замало, отримують Midea Quantum.', 'Rooms too big for VRF get Midea Quantum.'),
        ('5', 'Зовнішній блок: холод ≥ сумарного навантаження, кількість ВБ у межах, коефіцієнт підключення 50–120 %.', 'Outdoor unit: cooling ≥ total load, IDU count within limits, connection ratio 50–120 %.'),
        ('6', 'Кілька систем: приміщення розподіляються від найбільшого, кожне — у систему з найменшим навантаженням.', 'Several systems: rooms are allocated from the largest, each to the least loaded system.'),
        ('7', 'Альтернатива — мульти-спліт Ecovent 500: настінні й канальні, до 5 ВБ, сума ≤ 120 % ЗБ.', 'Alternative — Ecovent 500 multi-split: wall and ducted, up to 5 IDUs, total ≤ 120 % of the ODU.'),
        ('8', 'Обв’язка: мідь Foma за діаметрами і довжинами; для ATOM T перевіряються ліміти трас. V8 і Quantum — індивідуальний прорахунок.', 'Piping: Foma copper by sizes and lengths; ATOM T piping limits are checked. V8 and Quantum — individual calculation.')]
SS('ac', ('алгоритм', 'algorithm'), 'Як програма обирає систему кондиціонування', 'How the app chooses an air conditioning system',
   split(pts(algo, 'sm', 0.3), SHOT('acinstr', 640, 700, bar=False, cap=('Схеми з вбудованої «Інструкції» програми: порядок вибору системи і траса ATOM T.', 'Diagrams from the app’s built-in Guide: system choice order and ATOM T piping.'), delay=0.4),
         '1.1fr .9fr', 40))

# ================================================================ 14 AC examples 1-2
SS('ac', ('приклади 1–2', 'examples 1–2'), 'Кімната і квартира: спліт, ATOM T чи мульти-спліт', 'A room and a flat: split, ATOM T or multi-split',
   split(SHOT('acatom', 1040, 700, marks=[('3', 214, 355), ('4', 752, 230), ('5', 752, 365), ('6', 752, 640)], delay=0.9),
         SHOT('acsplit', 640, 230, marks=[('1', 214, 280), ('2', 752, 222)]) + '<div style="height:16px"></div>' +
         pts([('1', '<b>Приклад 1:</b> одна кімната 20 м² × 100 Вт/м² = 2,0 кВт, настінний блок.', '<b>Example 1:</b> one room 20 m² × 100 W/m² = 2.0 kW, wall unit.'),
              ('2', 'Побутовий спліт Romstal Ecovent 500 9000 BTU: 2,64 / 3,20 кВт, SEER / SCOP 7,0 / 4,1.', 'Romstal Ecovent 500 9000 BTU domestic split: 2.64 / 3.20 kW, SEER / SCOP 7.0 / 4.1.'),
              ('3', '<b>Приклад 2:</b> квартира 20 + 20 + 15 м² = 5,5 кВт.', '<b>Example 2:</b> flat 20 + 20 + 15 m² = 5.5 kW.'),
              ('4', 'Два варіанти на вибір. Попередження: ЗБ більший за навантаження через мінімальні типорозміри ВБ.', 'Two options to choose from. Warning: the ODU exceeds the load because of the minimum IDU sizes.'),
              ('5', 'Варіант 1 — Midea ATOM T 7,2 кВт, 3 ВБ, коефіцієнт підключення 117 %.', 'Option 1 — Midea ATOM T 7.2 kW, 3 IDUs, connection ratio 117 %.'),
              ('6', 'Варіант 2 — мульти-спліт Ecovent 500 27000 BTU, 7,91 кВт.', 'Option 2 — Ecovent 500 multi-split 27000 BTU, 7.91 kW.')], 'sm'), '1.25fr .75fr'))

# ================================================================ 15 ATOM T specification
SS('ac', ('специфікація', 'specification'), 'Специфікація ATOM T з обв’язкою Foma', 'ATOM T specification with Foma piping',
   split(SHOT('acspec', 1080, 700, marks=[('1', 752, 265), ('2', 752, 440), ('3', 752, 600), ('4', 214, 690)], boxes=[(775, 375, 1540, 545)]),
         pts([('1', 'Зовнішній блок, 3 внутрішні блоки ATOM T 2,8 кВт і рефнет-колектор на 3 контури.', 'Outdoor unit, 3 ATOM T 2.8 kW indoor units and a 3-way refnet collector.'),
              ('2', 'Мідні ізольовані труби Foma за діаметрами з паспорта і довжинами трас; кронштейн ЗБ — за бажанням.', 'Foma insulated copper by the datasheet sizes and route lengths; ODU bracket optional.'),
              ('3', '<b>Друк / PDF</b>, <b>Копіювати</b> (у таблицю чи лист), <b>Додати в проєкт</b>.', '<b>Print / PDF</b>, <b>Copy</b> (to a spreadsheet or email), <b>Add to project</b>.'),
              ('4', 'Траса до кожного ВБ і магістраль ATOM T до колектора задаються в блоці «Додатково».', 'The route to each IDU and the ATOM T main to the collector are set under “Additional”.')], 'sm') +
         '<div class="calc a">%s</div>' % T('<b>Перевірка:</b> 3 ВБ × 5 м = 15 м + 10 % запасу ≈ <b>17 м</b> труб 1/4" і 1/2"; магістраль 10 м + 10 % = <b>11 м</b> труб 3/8" і 5/8".',
                                              '<b>Check:</b> 3 IDUs × 5 m = 15 m + 10 % margin ≈ <b>17 m</b> of 1/4" and 1/2"; main 10 m + 10 % = <b>11 m</b> of 3/8" and 5/8".'), '1.3fr .7fr'))

# ================================================================ 16 VRF EasyFit
SS('ac', ('приклад 3 · VRF', 'example 3 · VRF'), 'Офіс 35,5 кВт: програма обирає V8 EasyFit', 'A 35.5 kW office: the app picks V8 EasyFit',
   split(SHOT('acvrf', 1080, 700, marks=[('1', 214, 300), ('2', 752, 260), ('3', 1530, 402), ('4', 752, 658)], boxes=[(775, 678, 1540, 698)]),
         pts([('1', '4 приміщення: 5 і 2,5 кВт настінні, 14 кВт касетний 840 × 840, 14 кВт канальний. Разом 35,5 кВт — більше за ліміт ATOM T 33 кВт.', '4 rooms: 5 and 2.5 kW wall, 14 kW 840 × 840 cassette, 14 kW ducted. Total 35.5 kW — above the ATOM T limit of 33 kW.'),
              ('2', 'V8 EasyFit MVi-450WV2RN1(A): 45 кВт, SEER / SCOP 6,77 / 4,23.', 'V8 EasyFit MVi-450WV2RN1(A): 45 kW, SEER / SCOP 6.77 / 4.23.'),
              ('3', 'Коефіцієнт підключення 85 %: (56 + 28 + 140 + 160) / 450.', 'Connection ratio 85 %: (56 + 28 + 140 + 160) / 450.'),
              ('4', 'Канальний на 14 кВт → MIH160T2N18 на 16 кВт: найменший канальний блок, що покриває навантаження.', 'Ducted 14 kW → MIH160T2N18, 16 kW: the smallest ducted unit covering the load.')], 'sm') +
         '<div class="calc r a">%s</div>' % T('Рядок «Рефнети та розгалужувачі — індивідуальний прорахунок»: траси, рефнети і дозаправку V8 рахуємо вручну, як в уроці 2.',
                                                'The line “Branch joints and headers — individual calculation”: V8 piping, joints and extra charge are done by hand, as in lesson 2.'), '1.3fr .7fr'))

# ================================================================ 17 Fan coils
SS('ac', ('фанкойли', 'fan coils'), 'Фанкойли: потужність від температури води', 'Fan coils: capacity vs water temperature',
   split(SHOT('fan', 1080, 700, marks=[('1', 214, 169), ('2', 214, 222), ('3', 214, 290), ('4', 630, 140), ('5', 630, 380)]),
         pts([('1', 'Режим: охолодження або нагрів.', 'Mode: cooling or heating.'),
              ('2', 'Температура води: за замовчуванням 7/12 і 45/40 °C, можна задати свою — для ТН це важливо.', 'Water temperature: 7/12 and 45/40 °C by default, or your own — important with heat pumps.'),
              ('3', 'Тип: настінний, підлоговий, касетні, 4-трубний, канальний 30 / 50 Па; потрібна потужність; пульт.', 'Type: wall, floor, cassettes, 4-pipe, ducted 30 / 50 Pa; required capacity; controller.'),
              ('4', 'Підібрано MKT3-800G50: при 55/50 °C — 19,5 кВт, запас 30 %, витрата води 3,35 м³/год.', 'Selected MKT3-800G50: 19.5 kW at 55/50 °C, 30 % margin, water flow 3.35 m³/h.'),
              ('5', 'Графік: потужність типорозмірів від подачі. Номінал з прайсу перераховується за кривими технічного мануалу.', 'Chart: capacity of each size vs flow temperature. The price-list rating is converted with the technical manual curves.')], 'sm'), '1.3fr .7fr'))

# ================================================================ 18 Ventilation
SS('vt', ('установка', 'unit'), 'Вентиляція: установка і тиск мережі Stabile', 'Ventilation: unit and Stabile network pressure',
   split(SHOT('vent', 1080, 700, marks=[('1', 214, 169), ('2', 214, 232), ('3', 630, 172), ('4', 630, 236), ('5', 1128, 150), ('6', 1128, 355)]),
         pts([('1', 'Центральна установка або стінові рекуператори.', 'Central unit or wall-mounted recuperators.'),
              ('2', 'Витрата вручну або за приміщеннями за нормами ДБН.', 'Airflow entered manually or by rooms per DBN standards.'),
              ('3', 'Повітроводи Stabile: тиск мережі розраховується, а не вводиться навмання.', 'Stabile ducts: network pressure is calculated, not guessed.'),
              ('4', 'Гнучкі d75 / d90, розподільник, монтаж клапана, довжини, забір і викид.', 'Flexible d75 / d90, terminal type, valve mounting, lengths, intake and exhaust.'),
              ('5', 'Робоча точка за кривою установки: 300 м³/год при 95 Па → Midea HRV-D300(C).', 'Duty point on the unit curve: 300 m³/h at 95 Pa → Midea HRV-D300(C).'),
              ('6', 'Рекуперація 76 %: після рекуператора при −23 °C — 9,5 °C, догрів до 18 °C — 0,87 кВт.', 'Heat recovery 76 %: 9.5 °C after the recuperator at −23 °C, reheat to 18 °C — 0.87 kW.')], 'sm'), '1.3fr .7fr'))

# ================================================================ 19 Ventilation by rooms + Stabile spec
SS('vt', ('за приміщеннями', 'by rooms'), 'Витрата за нормами і специфікація Stabile', 'Airflow by standards and the Stabile specification',
   split(SHOT('ventrm', 1000, 700, marks=[('1', 214, 450), ('2', 214, 520), ('3', 214, 655), ('4', 1128, 150)]),
         '<div class="grid" style="grid-template-columns:auto 1fr;gap:22px;align-items:start">%s%s</div>' % (
             SHOT('ventst', 330, 560, bar=False, delay=0.9),
             pts([('1', 'Тип приміщення задає норму.', 'Room type sets the rate.'),
                  ('2', 'Приплив, витяжка або обидва.', 'Supply, extract or both.'),
                  ('3', 'Площа і кількість людей.', 'Area and occupants.'),
                  ('4', 'Сума 140 м³/год → HRV-D200(C), завантаження 70 %.', 'Total 140 m³/h → HRV-D200(C), 70 % load.'),
                  ('', 'Специфікація: витрата і довжина кожної гілки, бухти, пленуми, регулятори, кришки.', 'Specification: flow and length of each branch, coils, plenums, regulators, caps.')], 'sm')),
         '1.05fr .95fr'))

# ================================================================ 20 Inverters
SS('iv', None, 'Резервне живлення: інвертор і АКБ', 'Backup power: inverter and batteries',
   '<div class="grid" style="grid-template-columns:auto auto;gap:30px;align-items:start;justify-content:start">%s%s</div>%s' % (
       SHOT('invcons', 560, 470, bar=False, marks=[('1', 30, 250), ('2', 30, 552)], cap=('Спрощений режим: споживачі — кнопками. Кадр з відеоінструкції.', 'Simple mode: consumers as buttons. A frame from the video guide.')),
       SHOT('invadv', 1000, 520, marks=[('3', 214, 340), ('4', 630, 140), ('5', 630, 470), ('6', 1128, 260)], delay=0.9),
         pts([('1', 'Тривалість відключення і «Що живимо»: холодильник, котел, насос, роутер…', 'Outage duration and “What we power”: fridge, boiler, pump, router…'),
              ('2', 'Навантаження: тривале і пускове.', 'Load: continuous and starting.'),
              ('3', 'Розширений режим: свої споживачі — Вт, кількість, години.', 'Advanced mode: your own consumers — W, quantity, hours.'),
              ('4', 'Потрібна ємність АКБ і вимоги до інвертора.', 'Required battery capacity and inverter requirements.'),
              ('5', 'Варіанти — у межах 100–150 % розрахункової ємності.', 'Options — within 100–150 % of the calculated capacity.'),
              ('6', 'Збірки за брендами (Must, Deye, GoodWe), сонячні панелі — гібридний інвертор.', 'Kits by brand (Must, Deye, GoodWe), solar panels — a hybrid inverter.')], 'sm c3')))

# ================================================================ 21 House project
SS('pr', ('проєкт будинку', 'house project'), 'Проєкт будинку: план і шари', 'House project: plan and layers',
   split(SHOT('plan', 1180, 640, marks=[('1', 45, 85), ('2', 106, 70), ('3', 566, 93), ('4', 1272, 300), ('5', 24, 681)]),
         pts([('1', 'Кімнати, Г-кімнати, вікна, двері, північ, підкладка-креслення.', 'Rooms, L-shaped rooms, windows, doors, north, a drawing underlay.'),
              ('2', 'Кроки-шари: Кімнати → Опалення → Холод → Вентиляція.', 'Layer steps: Rooms → Heating → Cooling → Ventilation.'),
              ('3', 'Поверхи, масштаб, сітка, прилипання; перевірка проблем шару.', 'Floors, zoom, grid, snapping; layer issue check.'),
              ('4', 'Список кімнат з параметрами праворуч.', 'Room list with parameters on the right.'),
              ('5', 'Підсумок: площа і тепловтрати будинку, далі — специфікація.', 'Summary: area and heat loss of the house, then the specification.')], 'sm'), '1.4fr .6fr'))

# ================================================================ 22 Project + PDF
SS('pr', ('проєкт і PDF', 'project and PDF'), 'Проєкт і звіт PDF', 'Project and PDF report',
   '<div class="grid a" style="grid-template-columns:auto auto 1fr;gap:34px;align-items:start">%s%s%s</div>' % (
       SHOT('project', 560, 560, bar=False, marks=[('1', 570, 282), ('2', 828, 417), ('3', 878, 526)]),
       SHOT('pdf', 520, 700, bar=False, cap=('Звіт PDF: шапка Romstal, параметри підбору, специфікація з артикулами, примітки.', 'PDF report: Romstal header, selection parameters, item-code specification, notes.'), delay=0.9),
       pts([('', '«Додати в проєкт» є під кожною специфікацією. Проєктів може бути кілька.', '“Add to project” sits under every specification. There can be several projects.'),
            ('1', 'Дані об’єкта: об’єкт, клієнт, адреса, менеджер, телефон.', 'Site data: site, client, address, manager, phone.'),
            ('2', '× N — кількість однакових об’єктів для кожного підбору.', '× N — the number of identical sites for each selection.'),
            ('3', 'Excel або Друк / PDF: зміст, розділи в їхніх кольорах, у межах розділу однакові артикули сумою.', 'Excel or Print / PDF: contents, sections in their colours, identical codes summed within a section.'),
            ('', 'Артикули в PDF — посилання на сторінку товару на romstal.ua.', 'Codes in the PDF link to the product page on romstal.ua.')], 'sm')))

# ================================================================ 23 Limitations
S('''%s%s<div class="grid g2 a" style="gap:30px;margin-top:10px">%s%s</div>%s''' % (
    st('pr', ('важливо знати', 'good to know')), h2('Що робить програма і що лишається вам', 'What the app does and what is left to you'),
    card('Програма робить', 'The app does', [('Попередній підбір і специфікацію з артикулами за хвилини, однаково на ПК і телефоні.', 'A preliminary selection and item-code specification in minutes, the same on PC and phone.'),
                                             ('Тепловтрати, енергію за рік, гідравліку теплої підлоги, тиск мережі Stabile, ємність АКБ.', 'Heat loss, annual energy, underfloor hydraulics, Stabile network pressure, battery capacity.'),
                                             ('Обв’язку ТН за альманахом Romstal, мідь Foma для спліт, мульти-спліт і ATOM T з перевіркою трас ATOM T.', 'Heat pump piping per the Romstal almanac, Foma copper for split, multi-split and ATOM T with ATOM T route checks.'),
                                             ('Проєкт з кількох підборів, PDF і Excel.', 'A multi-selection project, PDF and Excel.')]),
    card('Лишається проєктувальнику', 'Left to the designer', [('Траси VRF V8 і Quantum, рефнети V8, дозаправка — розрахунок за техданими (урок 2).', 'V8 and Quantum VRF piping, V8 branch joints, extra charge — calculation per the tech data (lesson 2).'),
                                                               ('Тиск Stabile — оцінка за даташитами; трасування теплої підлоги — орієнтовне.', 'Stabile pressure is a datasheet estimate; underfloor routing is indicative.'),
                                                               ('Каскадна автоматика, гідрострілки, димохід — за проєктом.', 'Cascade controls, low-loss headers, flues — per design.'),
                                                               ('Складні об’єкти — у технічний відділ Romstal.', 'Complex projects — to the Romstal technical department.')], 'sm2'),
    note('З вбудованої «Інструкції» → «Важливо знати»: «Підбір попередній і не є проєктом». Дата бази номенклатури — у «Налаштування → Про застосунок».',
         'From the built-in Guide → “Good to know”: “The selection is preliminary and is not a design”. The catalogue date is under “Settings → About”.')), 'sl8 fill')

# ================================================================ 24 Conclusions
take = [('Romstal Selector — попередній підбір обладнання Romstal зі специфікацією з артикулами, без цін.', 'Romstal Selector is a preliminary selection of Romstal equipment with an item-code specification, no prices.'),
        ('Спершу налаштування: кліматичний регіон, запас на труби, тарифи, ваші ПІБ і телефон для PDF.', 'Start with settings: climate region, pipe margin, tariffs, your name and phone for the PDF.'),
        ('ТН: тепловтрати → тип ТН → точка бівалентності і догрів → енергія за рік → повна специфікація з обв’язкою.', 'Heat pump: heat loss → type → bivalent point and backup → annual energy → full spec with piping.'),
        ('Кондиціонування: спліт → ATOM T → V8 EasyFit → V8 PRO, Quantum для великих приміщень, мульти-спліт як альтернатива.', 'Air conditioning: split → ATOM T → V8 EasyFit → V8 PRO, Quantum for large rooms, multi-split as an alternative.'),
        ('Опалення, вентиляція, фанкойли, інвертори — та сама логіка: вхідні дані, результат, специфікація.', 'Heating, ventilation, fan coils, inverters — the same logic: inputs, result, specification.'),
        ('Підбори збирайте в проєкт → PDF або Excel. Траси VRF і складні вузли — за техданими і з техвідділом Romstal.', 'Collect selections into a project → PDF or Excel. VRF piping and complex parts — per the tech data and with Romstal engineers.')]
S('%s%s<div class="tk a">%s</div>' % (tag('Висновки', 'Conclusions'), h2('Головне з уроку', 'Key takeaways'),
                                      ''.join('<div class="ti"><em>%d</em><p>%s</p></div>' % (i + 1, T(u, e)) for i, (u, e) in enumerate(take))))

# ================================================================ 25 Q&A
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('15 хвилин', '15 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім тест на 10 запитань.', 'First your questions, then a 10-question test.')), 'divider')

# ================================================================ 26 Thanks
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:34px"><span class="url">%s</span></div><div class="a" style="margin-top:50px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('Доступ до Romstal Selector і допомога з підбором — у вашого менеджера Ромстал.', 'Access to Romstal Selector and selection support are available from your Romstal manager.'), URL, LOGO), 'divider')

CSS = ''.join(open(os.path.join(HERE, f)).read() for f in ('deck.css', 'lesson0.css', 'lesson3.css', 'lesson5.css', 'lesson6.css', 'lesson7.css', 'lesson8.css'))
JS = open(os.path.join(HERE, 'deck.js')).read().replace(
    '<span class="l-uk">Урок 0 · Що таке VRF-система</span><span class="l-en">Lesson 0 · What is a VRF system</span>',
    '<span class="l-uk">Урок 14 · Romstal Selector</span><span class="l-en">Lesson 14 · Romstal Selector</span>')
assert 'Урок 14' in JS
html = '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Урок 14. Romstal Selector: підбір обладнання онлайн</title>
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
