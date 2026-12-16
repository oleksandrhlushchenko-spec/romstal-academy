#!/usr/bin/env python3
"""Урок 11 · Обв'язка теплових насосів EcoHeat до 16 кВт: розділювальний теплообмінник, його режими, буфер і розворот потоків.
Запуск: python3 build.py [out.html]
Джерела:
  • Типові схеми техвідділу Ромстал «Каталог обв'язки теплового насосу» (Drive, папка 1uqiAIRHitI3bzFPlt5CDg_9F3au8LSK9):
    моноблок R290 12 кВт (1anxEE8cSApUoJT5k87USA61x7464e-WX) і спліт 12 кВт (1IuQMQP8OmB0-MCdNzoxR-FmP8QEFYolK) -> img/doc_*.webp.
  • Каталог Romstal EcoHeat 2026 (1V1zrFW9UAtG8ttLOBG50AeYJ6dI7AW7M): моделі, COP, ТО 73B 2002/2004/2006, насоси вторинного контуру,
    буфери BCE, триходові клапани (HRE3 без режиму охолодження), AquaLink.
  • Техдані Midea R290 M thermal Arctic HT Mono (1GuITVWmvkgLKjnkMdgiogm8QTPYXGtEN): діапазони витрати води, насос 9 м, бак 8 л, діапазони уставок.
  • Сервісна інструкція Arctic HT (1UCuzO0Df9-Hr0uVEwizfthsEFeHKmYUl): 5.7 захист від замерзання, 6.2 відтайка, 7.3.18 Tbt / Pump_O / Glycol.
  • 3-трубне під'єднання буфера: J. Siegenthaler, PM Engineer «Combining heat pumps with buffer tanks» (практика проєктування).
Alex (2026-12-14): гідрострілки не розглядаємо, замість них буфери для ТН; тільки ТН до 16 кВт; додати 3-трубну схему під'єднання бака.
Генератор і стиль з уроку 2 (deck.css + deck.js + lesson0/3/5/6/7.css), додатки в lesson9.css."""
import base64, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, 'assets')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lesson9-hp-piping.html')


def b64(path, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())


LOGO = b64('/mnt/project-files/brand/romstal-logo.png', 'image/png')
FONT = open(os.path.join(A, 'font.css')).read()
IMG = {k: b64(os.path.join(HERE, 'img', k + '.webp'), 'image/webp') for k in ('doc_mono12', 'doc_split12', 'doc_hx', 'doc_buf')}
IMG['mono'] = b64('/mnt/project-files/lesson5/src/img/mono.webp', 'image/webp')


def T(uk, en):
    return '<span class="l-uk">%s</span><span class="l-en">%s</span>' % (uk, en)


def TS(uk, en):
    return '<tspan class="l-uk">%s</tspan><tspan class="l-en">%s</tspan>' % (uk, en)


def DOC(k, uk, en_, mh=600, extra=''):
    return '<div class="docimg a" %s><img src="%s" style="max-height:%dpx"><span>%s</span></div>' % (extra, IMG[k], mh, T(uk, en_))


def tag(uk, en, cls=''):
    return '<div class="a"><span class="tag %s">%s</span></div>' % (cls, T(uk, en))


def h2(uk, en):
    return '<h2 class="a">%s</h2>' % T(uk, en)


def note(uk, en):
    return '<p class="note a">%s</p>' % T(uk, en)


def en(x):
    x = re.sub(r'(\d),(\d)', r'\1.\2', x)
    for a, b in ((' кВт', ' kW'), ('кВт', 'kW'), (' мм', ' mm'), (' м³/год', ' m³/h'), (' м²', ' m²'), (' м', ' m'), (' кг', ' kg'),
                 (' л', ' L'), (' бар', ' bar'), (' МПа', ' MPa'), (' кПа', ' kPa'), ('до ', 'to '), ('від ', 'from ')):
        x = x.replace(a, b)
    return x


def U(x):
    return x if en(x) == x else T(x, en(x))


def cell(c):
    cls = ''
    if isinstance(c, str) and c and c[0] in '!+':
        cls, c = {'!': 'hl', '+': 'okc'}[c[0]], c[1:]
    elif isinstance(c, tuple) and c[0] and c[0][0] in '!+':
        cls, c = {'!': 'hl', '+': 'okc'}[c[0][0]], (c[0][1:], c[1][1:] if c[1][:1] == c[0][0] else c[1])
    return cls, (T(*c) if isinstance(c, tuple) else U(c))


def table(head, rows, cls=''):
    h = ''.join('<th>%s</th>' % cell(c)[1] for c in head)
    body = ''.join('<tr>' + ''.join('<td class="%s">%s</td>' % cell(c) for c in r) + '</tr>' for r in rows)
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


def fmt(v, d=1):
    return ('%.*f' % (d, v)).replace('.', ',')


slides = []


def S(html, cls=''):
    slides.append('<section class="slide %s">%s</section>' % (cls, html))


SEC = {
    'in': ('Вступ', 'Introduction'),
    'hx': ('Розділювальний теплообмінник', 'Separation heat exchanger'),
    'md': ('Режими роботи ТО', 'HX operating modes'),
    'ctl': ('Керування і безпека', 'Controls and safety'),
    'buf': ('Буфер', 'Buffer tank'),
    'rev': ('Розворот потоків у буфері', 'Flow reversal in the buffer'),
    'fin': ('Практика', 'Practice'),
}


def st(k, extra=None):
    u, e = SEC[k]
    if extra:
        u, e = u + ' · ' + extra[0], e + ' · ' + extra[1]
    return tag(u, e)


# ================================================================ data
# Каталог EcoHeat 2026, Arctic Mono R290: A7W35 кВт; COP A-7W35 / A-7W55
MONO = {8: (8.4, 3.0, 2.15), 12: (12.0, 2.8, 2.15), 16: (15.0, 2.5, 2.05)}
FLOW_RANGE = {8: '0,40–1,65', 12: '0,70–2,50', 16: '0,70–3,00'}   # техдані Arctic HT Mono, м³/год
HXK = {8: '73B 2002', 12: '73B 2004', 16: '73B 2006'}
PUMP2 = {8: 'EVOSTA3 80/180X', 12: 'EVOSTA3 80/180X', 16: 'EVOPLUS 60/180 M'}
DT = 5.0
GLY = 1.05   # пропіленгліколь ~30 %: об'ємна теплоємність ≈ на 5 % нижча за воду -> витрата +5 %
FL = {k: 0.86 * v[0] / DT for k, v in MONO.items()}
assert 1.40 < FL[8] < 1.65 and 2.0 < FL[12] < 2.5 and 2.5 < FL[16] < 3.0
DCOP = (MONO[12][1] - MONO[12][2]) / 20     # COP на 1 K, 12 кВт при -7 °C
PCT = DCOP / MONO[12][1] * 100               # % на 1 K
assert abs(DCOP - 0.0325) < 1e-9


# ================================================================ SVG: two loops through the HX, per mode
def pill(x, y, t, cls, n=None):
    w = 22 + 15 * (n or len(t))
    return '<g class="pill %s"><rect x="%d" y="%d" width="%d" height="40" rx="20"/><text x="%d" y="%d">%s</text></g>' % (cls, x - w / 2, y - 28, w, x, y, t)


def temp_cls(t):
    return 't-hot' if t >= 30 else ('t-cold' if t <= 15 else 't-mid')


def hx_svg(mode):
    # temperatures: primary supply (unit -> HX, top), primary return (HX -> unit, bottom), secondary supply (HX -> consumer, top), secondary return
    M = {'heat': (45, 40, 43, 38, 1), 'cool': (5, 10, 7, 12, -1), 'dhw': (58, 53, 55, 50, 1), 'def': (15, 20, 25, 30, -1)}
    ps, pr, ss, sr, d = M[mode]
    cons = {'heat': ('Тепла підлога, радіатори', 'Underfloor, radiators'), 'cool': ('Фанкойли', 'Fan coils'),
            'dhw': ('Бойлер Vision D1', 'Vision D1 DHW tank'), 'def': ('Опалення будинку', 'House heating')}[mode]
    o = []
    # zones
    o.append('<text x="60" y="56" class="zn">%s</text><text x="450" y="56" class="zn">%s</text>' % (TS('НАДВОРІ', 'OUTDOORS'), TS('У БУДИНКУ', 'INDOORS')))
    o.append('<rect x="380" y="30" width="34" height="470" class="wall"/>')
    # outdoor unit
    o.append('<rect x="40" y="130" width="270" height="320" rx="18" class="odu"/><circle cx="150" cy="290" r="88" class="fan"/>'
             '<path d="M150 290 L230 290 M150 290 L110 220 M150 290 L110 360" class="blade"/><circle cx="150" cy="290" r="14" class="hub"/>')
    o.append('<text x="175" y="112" class="ut">%s</text>' % TS('Моноблок R290', 'R290 monoblock'))
    o.append('<circle cx="275" cy="390" r="20" class="pmp"/><path d="M265 380 L289 390 L265 400Z" class="pmpa"/><text x="275" y="482" class="tsm">Pump_I</text>')
    # pipes (glycol casing + pipe)
    P1 = 'M310 210 H640'
    P2 = 'M640 390 H310'
    S1 = 'M720 210 H990'
    S2 = 'M990 390 H720'
    S3 = 'M1090 210 H1230'
    S4 = 'M1230 390 H1090'
    for p in (P1, P2):
        o.append('<path d="%s" class="gc"/>' % p)
    o.append('<path d="%s" class="pq %s"/><path d="%s" class="pq %s"/>' % (P1, temp_cls(ps), P2, temp_cls(pr)))
    o.append('<path d="%s" class="pq %s"/><path d="%s" class="pq %s"/>' % (S1, temp_cls(ss), S2, temp_cls(sr)))
    o.append('<path d="%s" class="pq %s"/><path d="%s" class="pq %s"/>' % (S3, temp_cls(ss), S4, temp_cls(sr)))
    if mode == 'dhw':
        S1, S2, S3, S4 = 'M720 210 H1230', 'M1230 390 H720', '', ''
        o[-2:] = []
        o.append('<path d="%s" class="pq %s"/><path d="%s" class="pq %s"/>' % (S1, temp_cls(ss), S2, temp_cls(sr)))
        o.append('<text x="1050" y="306" class="tsm">%s</text>' % TS('SV1 → бойлер, буфер в обхід', 'SV1 → tank, buffer bypassed'))
    else:
      o.append('<rect x="990" y="160" width="100" height="280" rx="34" class="tank" fill="url(#hxt%s)"/><text x="1040" y="476" class="ut tsm2">%s</text>' % (mode, TS('буфер BCE (3)', 'BCE buffer (3)')))
    if mode != 'dhw':
      o.append('<defs><linearGradient id="hxt%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>' % (
        mode, '#ed1d24' if mode in ('heat', 'dhw', 'def') else '#31aee8', '#b07cd8' if mode in ('heat', 'dhw', 'def') else '#7fd0f5'))
    for p in [x for x in (P1, P2, S1, S2, S3, S4) if x]:
        o.append('<path d="%s" class="flw"/>' % p)
    # HX
    o.append('<rect x="640" y="170" width="80" height="260" rx="10" class="hxb"/>' +
             ''.join('<path d="M%d 186 V414" class="hxp"/>' % x for x in range(652, 712, 10)))
    o.append('<text x="680" y="462" class="ut tsm2">%s</text>' % TS('ТО (31)', 'HX (31)'))
    # heat arrow
    if d > 0:
        o.append('<path d="M600 128 H748" class="harr"/><path d="M748 116 L772 128 L748 140Z" class="harrh"/>')
    else:
        o.append('<path d="M760 128 H612" class="harr"/><path d="M612 116 L588 128 L612 140Z" class="harrh"/>')
    o.append('<text x="680" y="104" class="hlb">%s</text>' % TS('тепло', 'heat'))
    # secondary pump 32 on return
    o.append('<circle cx="900" cy="390" r="22" class="pmp"/><path d="M911 379 L887 390 L911 401Z" class="pmpa"/><text x="900" y="444" class="tsm">32</text>')
    # T1 sensor on secondary supply
    o.append('<circle cx="1200" cy="210" r="15" class="sens"/><text x="1200" y="216" class="sst">T1</text>')
    # consumer
    o.append('<rect x="1230" y="150" width="330" height="300" rx="18" class="cons"/>')
    o.append('<text x="1395" y="290" class="cnt">%s</text>' % TS(*cons))
    icon = {'heat': ''.join('<path d="M%d 330 q20 -26 40 0 t40 0 t40 0 t40 0" class="ico"/>' % 1315 for _ in [0]) +
                    '<path d="M1315 360 q20 -26 40 0 t40 0 t40 0 t40 0" class="ico"/>',
            'cool': '<rect x="1325" y="320" width="140" height="56" rx="10" class="ico2"/><path d="M1340 360 H1450" class="ico"/>',
            'dhw': '<rect x="1355" y="310" width="80" height="110" rx="30" class="ico2"/><path d="M1370 370 q12 -14 25 0 t25 0" class="ico"/>',
            'def': '<path d="M1315 330 q20 -26 40 0 t40 0 t40 0 t40 0" class="ico"/><path d="M1315 360 q20 -26 40 0 t40 0 t40 0 t40 0" class="ico"/>'}[mode]
    o.append(icon)
    # temperatures
    o.append(pill(475, 194, '%d °C' % ps, temp_cls(ps)) + pill(475, 374, '%d °C' % pr, temp_cls(pr)))
    o.append(pill(860, 194, '%d °C' % ss, temp_cls(ss)) + pill(1160, 374, '%d °C' % sr, temp_cls(sr)))
    # legend
    o.append('<path d="M60 540 H130" class="gc"/><path d="M60 540 H130" class="pq t-mid"/><text x="146" y="548" class="lgd">%s</text>' % TS('гліколь (первинний контур)', 'glycol (primary loop)'))
    o.append('<path d="M640 540 H710" class="pq t-mid"/><text x="726" y="548" class="lgd">%s</text>' % TS('вода (вторинний контур)', 'water (secondary loop)'))
    o.append('<path d="M1110 540 H1180" class="pq t-mid"/><path d="M1110 540 H1180" class="flw"/><text x="1196" y="548" class="lgd">%s</text>' % TS('напрям потоку', 'flow direction'))
    return '<svg class="hxs" viewBox="20 30 1560 530">%s</svg>' % ''.join(o)


# ================================================================ SVG: buffer tank with 4 ports, 3 regimes
def buf4_svg(reg):
    R = {'eq': (2.0, 2.0, 45, 40, 45, 40), 'sur': (2.0, 1.2, 45, 40.2, 45, 37), 'rev': (2.0, 3.0, 45, 40, 43.3, 40)}
    q1, q2, t1s, t1r, t2s, t2r = R[reg]
    o = []
    o.append('<rect x="40" y="150" width="250" height="300" rx="18" class="cons"/><text x="165" y="292" class="cnt">%s</text><text x="165" y="330" class="cnt tsm3">%s</text>'
             % (TS('ТН + ТО', 'HP + HX'), TS('насос 32: Q1', 'pump 32: Q1')))
    o.append('<rect x="1310" y="150" width="250" height="300" rx="18" class="cons"/><text x="1435" y="292" class="cnt">%s</text><text x="1435" y="330" class="cnt tsm3">%s</text>'
             % (TS('Споживачі', 'Loads'), TS('насоси груп: Q2', 'group pumps: Q2')))
    # tank
    grad = {'eq': 'tkg', 'sur': 'tkg', 'rev': 'tkm'}[reg]
    o.append('<rect x="690" y="90" width="220" height="420" rx="60" class="tank" fill="url(#%s%s)"/>' % (grad, reg))
    # pipes
    pipes = [('M290 190 H690', t1s), ('M690 410 H290', t1r), ('M910 190 H1310', t2s), ('M1310 410 H910', t2r)]
    for p, t in pipes:
        o.append('<path d="%s" class="pq %s"/><path d="%s" class="flw"/>' % (p, temp_cls(t), p))
    # internal flow
    if reg == 'eq':
        o.append('<path d="M700 190 H900" class="inf"/><path d="M900 410 H700" class="inf"/>')
        o.append('<text x="800" y="310" class="tkl">%s</text>' % TS('транзит', 'straight through'))
    elif reg == 'sur':
        o.append('<path d="M700 190 H900" class="inf"/><path d="M760 210 V380" class="inf bg2"/><path d="M742 378 L760 404 L778 378Z" class="ahd"/><path d="M900 410 H700" class="inf"/>')
        o.append('<text x="842" y="290" class="tkl">Q1−Q2</text><text x="842" y="324" class="tkl tsm3">%s</text>' % TS('униз', 'down'))
    else:
        o.append('<path d="M700 190 H900" class="inf"/><path d="M840 390 V222" class="inf bg2 rv"/><path d="M822 224 L840 198 L858 224Z" class="ahd"/><path d="M900 410 H700" class="inf"/>')
        o.append('<text x="762" y="290" class="tkl">Q2−Q1</text><text x="762" y="324" class="tkl tsm3">%s</text>' % TS('угору', 'up'))
    # pumps
    o.append('<circle cx="350" cy="410" r="20" class="pmp"/><path d="M360 400 L338 410 L360 420Z" class="pmpa"/>')
    o.append('<circle cx="1250" cy="190" r="20" class="pmp"/><path d="M1240 180 L1262 190 L1240 200Z" class="pmpa"/>')
    # labels
    tf = lambda v: TS(fmt(v) + ' °C', fmt(v).replace(',', '.') + ' °C')
    o.append('<text x="490" y="140" class="ql">%s</text>' % TS('Q1 = %s м³/год' % fmt(q1), 'Q1 = %s m³/h' % fmt(q1).replace(',', '.')))
    o.append('<text x="1110" y="140" class="ql">%s</text>' % TS('Q2 = %s м³/год' % fmt(q2), 'Q2 = %s m³/h' % fmt(q2).replace(',', '.')))
    o.append(pill(520, 254, tf(t1s), temp_cls(t1s), 7) + pill(520, 474, tf(t1r), temp_cls(t1r), 7))
    o.append(pill(1080, 254, tf(t2s), 't-warn' if reg == 'rev' else temp_cls(t2s), 7) + pill(1080, 474, tf(t2r), temp_cls(t2r), 7))
    defs = ('<defs><linearGradient id="tkg%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ed1d24"/><stop offset=".55" stop-color="#8e4fb8"/>'
            '<stop offset="1" stop-color="#31aee8"/></linearGradient><linearGradient id="tkm%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c2405a"/>'
            '<stop offset="1" stop-color="#5a6fc8"/></linearGradient></defs>') % (reg, reg)
    return '<svg class="bfs" viewBox="20 80 1560 440">%s%s</svg>' % (defs, ''.join(o))


# ================================================================ SVG: 2-, 3-, 4-pipe connection (mini)
def mini(kind):
    o = ['<rect x="20" y="60" width="110" height="150" rx="12" class="cons"/><text x="75" y="143" class="cnt tsm3">%s</text>' % TS('ТН', 'HP'),
         '<rect x="390" y="60" width="110" height="150" rx="12" class="cons"/><text x="445" y="143" class="cnt tsm3">%s</text>' % TS('Спож.', 'Loads')]
    if kind == 2:
        o.append('<rect x="215" y="140" width="90" height="150" rx="26" class="tank" fill="url(#mg%d)"/>' % kind)
        o += ['<path d="M130 90 H390" class="pq t-hot"/>', '<path d="M390 180 H340 V125 H260 V140" class="pq t-cold"/>', '<path d="M260 290 V300 H170 V180 H130" class="pq t-cold"/>']
        flows = ['M130 90 H390', 'M390 180 H340 V125 H260 V140', 'M260 290 V300 H170 V180 H130']
    elif kind == 3:
        o.append('<rect x="215" y="120" width="90" height="170" rx="26" class="tank" fill="url(#mg%d)"/>' % kind)
        o += ['<path d="M130 90 H390" class="pq t-hot"/>', '<path d="M260 90 V120" class="pq t-hot"/>', '<circle cx="260" cy="90" r="7" class="tee"/>',
              '<path d="M390 180 H340 V270 H305" class="pq t-cold"/>', '<path d="M215 270 H170 V180 H130" class="pq t-cold"/>']
        flows = ['M130 90 H390', 'M390 180 H340 V270 H305', 'M215 270 H170 V180 H130']
    else:
        o.append('<rect x="215" y="70" width="90" height="220" rx="26" class="tank" fill="url(#mg%d)"/>' % kind)
        o += ['<path d="M130 100 H215" class="pq t-hot"/>', '<path d="M305 100 H390" class="pq t-hot"/>',
              '<path d="M390 180 H350 V260 H305" class="pq t-cold"/>', '<path d="M215 260 H170 V180 H130" class="pq t-cold"/>']
        flows = ['M130 100 H215', 'M305 100 H390', 'M390 180 H350 V260 H305', 'M215 260 H170 V180 H130']
    o += ['<path d="%s" class="flw fsm"/>' % f for f in flows]
    defs = ('<defs><linearGradient id="mg%d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ed1d24"/><stop offset="1" stop-color="#31aee8"/></linearGradient></defs>' % kind)
    return '<svg class="mini" viewBox="0 0 520 310">%s%s</svg>' % (defs, ''.join(o))


# ================================================================ SVG: 3-pipe behaviour, two panels
def three_svg():
    def panel(x0, reg):
        o = ['<rect x="%d" y="110" width="150" height="220" rx="14" class="cons"/><text x="%d" y="226" class="cnt tsm3">%s</text>' % (x0, x0 + 75, TS('ТН + ТО', 'HP + HX')),
             '<rect x="%d" y="110" width="150" height="220" rx="14" class="cons"/><text x="%d" y="226" class="cnt tsm3">%s</text>' % (x0 + 560, x0 + 635, TS('Спож.', 'Loads')),
             '<rect x="%d" y="200" width="130" height="300" rx="40" class="tank" fill="url(#mg3p)"/>' % (x0 + 290)]
        sup = 'M%d 150 H%d' % (x0 + 150, x0 + 560)
        o.append('<path d="%s" class="pq t-hot"/><path d="%s" class="flw"/>' % (sup, sup))
        o.append('<path d="M%d 150 V200" class="pq t-hot"/><circle cx="%d" cy="150" r="9" class="tee"/>' % (x0 + 355, x0 + 355))
        lr = 'M%d 290 H%d V470 H%d' % (x0 + 560, x0 + 480, x0 + 420)
        hr = 'M%d 470 H%d V290 H%d' % (x0 + 290, x0 + 230, x0 + 150)
        o.append('<path d="%s" class="pq t-cold"/><path d="%s" class="flw"/><path d="%s" class="pq t-cold"/><path d="%s" class="flw"/>' % (lr, lr, hr, hr))
        if reg == 'ch':
            o.append('<path d="M%d 160 V230" class="inf"/><path d="M%d 250 V430" class="inf bg2"/><path d="M%d 428 L%d 454 L%d 428Z" class="ahd"/>' % (x0 + 355, x0 + 355, x0 + 337, x0 + 355, x0 + 373))
            cap = TS('Q1 &gt; Q2: надлишок іде в бак згори, холодна вода знизу — до ТН', 'Q1 &gt; Q2: surplus enters the top, cold water from the bottom goes to the HP')
            hd = TS('Заряд бака', 'Charging')
        else:
            o.append('<path d="M%d 230 V160" class="inf"/><path d="M%d 440 V262" class="inf bg2 rv"/><path d="M%d 264 L%d 238 L%d 264Z" class="ahd"/>' % (x0 + 355, x0 + 355, x0 + 337, x0 + 355, x0 + 373))
            cap = TS('Q1 &lt; Q2 або відтайка: нестача береться з гарячого верху бака', 'Q1 &lt; Q2 or defrost: the shortfall comes from the hot tank top')
            hd = TS('Розряд бака', 'Discharging')
        o.append('<text x="%d" y="60" class="phd">%s</text><text x="%d" y="560" class="pcap">%s</text>' % (x0 + 355, hd, x0 + 355, cap))
        return ''.join(o)
    defs = ('<defs><linearGradient id="mg3p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ed1d24"/><stop offset=".6" stop-color="#8e4fb8"/>'
            '<stop offset="1" stop-color="#31aee8"/></linearGradient></defs>')
    return '<svg class="thr" viewBox="0 0 1600 590">%s%s%s<path d="M800 30 V560" class="sep"/></svg>' % (defs, panel(40, 'ch'), panel(850, 'dis'))


# ================================================================ 1 Title
S('''
<div class="title-grid">
 <div>
  %s
  <h1 class="a" style="margin-top:50px;font-size:86px">%s</h1>
  <p class="lead a" style="margin-top:30px">%s</p>
  <div class="bdgs a" style="margin-top:40px">%s%s%s%s</div>
 </div>
 <div class="hero a"><img src="%s"></div>
</div>''' % (tag('Урок 11 · Для проєктувальників', 'Lesson 11 · For design engineers', 'grad'),
             T('Обв’язка <span class="c">теплових насосів</span> до 16 кВт', 'Piping <span class="c">heat pumps</span> up to 16 kW'),
             T('Розділювальний теплообмінник моноблока: навіщо, як підібрати, як він працює в опаленні, охолодженні, ГВП і відтайці. Буфер: 2-, 3- і 4-трубне під’єднання, розворот потоків і як його уникнути',
               'The monoblock separation heat exchanger: why, how to size it, how it behaves in heating, cooling, DHW and defrost. Buffer tank: 2-, 3- and 4-pipe connection, flow reversal and how to avoid it'),
             badge('2–3 K', 'недогрів ТО', 'HX approach'), badge('Q1 ≥ Q2', 'без розвороту', 'no reversal'),
             badge('4 °C', 'захист від замерзання', 'freeze protection'), badge('BCE', 'буфер 60 / 120 л', 'buffer 60 / 120 L'),
             IMG['mono']), 'title')

# ================================================================ 2 Agenda
agenda = [('5', 'Типова схема техвідділу Ромстал', 'Romstal typical piping scheme'), ('12', 'Розділювальний ТО: навіщо і як підібрати', 'Separation HX: why and how to size it'),
          ('10', 'Режими ТО: опалення, холод, ГВП, відтайка', 'HX modes: heating, cooling, DHW, defrost'), ('5', 'Керування, тиск, заповнення', 'Controls, pressure, filling'),
          ('13', 'Буфер: схеми під’єднання і розворот потоків', 'Buffer: connection schemes and flow reversal')]
ag = ''.join('<div class="ag"><em>%s\'</em>%s</div>' % (m, T(u, e)) for m, u, e in agenda)
S('%s%s<div class="agenda a">%s</div><div class="ag qa a" style="margin-top:26px;max-width:820px"><em>15\'</em>%s</div>%s' % (
    tag('План уроку · 1 год', 'Lesson plan · 1 h'), h2('Що розберемо сьогодні', 'What we will cover today'), ag, T('Запитання та тест', 'Q&A and test'),
    note('Обладнання: Romstal EcoHeat 500 Arctic Mono R290 8 / 12 / 16 кВт і Arctic Split R32 8,5 / 12 / 16,5 кВт. Схеми і коди — з типових рішень техвідділу Ромстал і каталогу EcoHeat 2026.',
         'Equipment: Romstal EcoHeat 500 Arctic Mono R290 8 / 12 / 16 kW and Arctic Split R32 8.5 / 12 / 16.5 kW. Schemes and codes come from the Romstal technical department typical solutions and the EcoHeat 2026 catalogue.')))

# ================================================================ 3 Split vs mono
S('''%s%s<div class="grid g2 a" style="gap:28px">%s%s</div><div class="grid g2 a" style="gap:28px;margin-top:22px">%s%s</div>''' % (
    st('in'), h2('Спліт чи моноблок: де вода виходить надвір', 'Split or monoblock: where water goes outdoors'),
    DOC('doc_split12', 'Спліт R32 12 кВт: надворі лише фреонові труби, гідравліка в будинку', 'Split R32 12 kW: only refrigerant lines outdoors, hydronics indoors', 330),
    DOC('doc_mono12', 'Моноблок R290 12 кВт: теплоносій іде до блока надворі, тому є ТО', 'Monoblock R290 12 kW: the heat transfer fluid goes outdoors, hence the HX', 330),
    card('Arctic Split R32', 'Arctic Split R32', [('Блоки з’єднані фреонопроводом, вода надворі не циркулює.', 'Units are linked by refrigerant pipes, no water circulates outdoors.'),
                                                  ('Відключили світло взимку — замерзати нічому. Розділювальний ТО не потрібен.', 'Power cut in winter: nothing can freeze. No separation HX needed.')], 'sm2'),
    card('Arctic Mono R290', 'Arctic Mono R290', [('Весь R290 надворі, у будинок іде лише теплоносій. Але труба до блока — на морозі.', 'All the R290 stays outdoors, only the heat transfer fluid enters the house. But the pipe to the unit is in frost.'),
                                                  ('Рішення техвідділу: гліколь у трасі до блока + пластинчастий ТО, у будинку — вода.', 'Technical department solution: glycol in the line to the unit + a plate HX, water in the house.')], 'sm2')), 'fill')

# ================================================================ 4 Full typical scheme
S('%s%s%s' % (st('in', ('типова схема', 'typical scheme')), h2('Типова схема: моноблок R290 12 кВт', 'Typical scheme: R290 monoblock 12 kW'),
              DOC('doc_mono12', 'Техвідділ Ромстал, «Каталог обв’язки теплового насосу моноблок EcoHeat 2026 12 кВт»: опалення / охолодження, бойлер ГВП, резервний котел, тепла підлога і фанкойли',
                  'Romstal technical department, “EcoHeat 2026 monoblock 12 kW piping catalogue”: heating / cooling, DHW tank, backup boiler, underfloor and fan coils', 690)), 'fill')

# ================================================================ 5 HX zone positions
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:34px;align-items:start">%s%s</div>''' % (
    st('in', ('позиції', 'positions')), h2('Вузол розділювального ТО: що в специфікації', 'Separation HX assembly: what is in the bill of materials'),
    DOC('doc_hx', 'Фрагмент схеми 12 кВт: зліва гліколь (зелений), справа вода', 'Fragment of the 12 kW scheme: glycol on the left (green), water on the right', 640),
    table([('Поз.', 'Pos.'), ('Що це', 'What it is'), ('Код', 'Code')],
          [['31', ('ТО SWEP 12 кВт, тепло / холод, ізоляція 13 мм', 'SWEP HX 12 kW, heat / cool, 13 mm insulation'), '73B 2004'],
           ['32', ('Насос вторинного контуру DAB EVOSTA3 80/180X, окремий автомат, працює постійно', 'Secondary pump DAB EVOSTA3 80/180X, own breaker, runs constantly'), '73P 1649'],
           ['30', ('Антивібраційні вставки DN32', 'Anti-vibration joints DN32'), '40ZT0001'],
           ['6 · 7', ('Розширювальний бак 12 л, 3 бар + клапан під’єднання', 'Expansion tank 12 L, 3 bar + connection valve'), '41VE0012'],
           ['14 · 33', ('Запобіжні клапани 3 бар (гліколь і вода)', 'Safety valves 3 bar (glycol and water)'), '40220447'],
           ['20 · 23', ('Зворотний клапан 1 1/4″, фільтр', 'Check valve 1 1/4″, strainer'), '40G40442'],
           ['15', ('Автопідживлення — лише вторинний контур', 'Auto fill valve — secondary loop only'), '40M 0449'],
           ['28', ('Термометри на подачі і зворотці', 'Thermometers on supply and return'), '39LS0021']], 'gl sm')), 'fill')

# ================================================================ 6 Why HX + catalogue kit
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:34px;align-items:start">
<div class="kp a">%s%s%s%s</div><div>%s%s</div></div>''' % (
    st('hx'), h2('Навіщо моноблоку розділювальний ТО', 'Why a monoblock needs a separation HX'),
    kpi('−25 °C', 'блок працює до −25 °C: вода в трасі при зупинці насоса замерзне за години', 'the unit runs down to −25 °C: water in the line freezes within hours if the pump stops'),
    kpi('гліколь', 'антифриз лише в короткому контурі блок — ТО: менше гліколю, дешевше і безпечніше', 'antifreeze only in the short unit-to-HX loop: less glycol, cheaper and safer'),
    kpi('вода', 'у будинку вода: менша в’язкість, менші насоси, звичайні радіатори і підлога', 'water in the house: lower viscosity, smaller pumps, standard radiators and underfloor'),
    kpi('2 контури', 'ТО ділить тиск і об’єм: у кожного контуру свій бак і запобіжний клапан', 'the HX splits pressure and volume: each loop has its own tank and safety valve'),
    table([('Arctic Mono R290', 'Arctic Mono R290'), ('ТО (тепло / холод)', 'HX (heat / cool)'), ('Насос вторинного контуру', 'Secondary pump')],
          [['%d кВт' % k, HXK[k], PUMP2[k]] for k in (8, 12, 16)], 'gl c'),
    note('Каталог EcoHeat 2026: «Теплообмінник відокремлює контур моноблока, заповнений антифризом, від системи опалення будинку». Усі три ТО з ізоляцією 13 мм.',
         'EcoHeat 2026 catalogue: “The HX separates the antifreeze-filled monoblock loop from the house heating system.” All three HXs have 13 mm insulation.')))

# ================================================================ 7 Heating mode (two loops)
S('%s%s<div class="a card svgc">%s</div><div class="grid g3 a" style="gap:22px;margin-top:20px">%s%s%s</div>' % (
    st('md', ('опалення', 'heating')), h2('Опалення: тепло йде з гліколю у воду', 'Heating: heat flows from glycol to water'), hx_svg('heat'),
    card('Два насоси — два контури', 'Two pumps, two loops', [('Pump_I блока крутить гліколь, насос 32 — воду. Витрати підбирають окремо.', 'The unit’s Pump_I moves the glycol, pump 32 the water. Flows are sized separately.')], 'sm2'),
    card('Недогрів (approach)', 'Approach', [('Вода виходить на 2 K холоднішою за гліколь: 45 → 43 °C.', 'Water leaves 2 K colder than the glycol: 45 → 43 °C.')], 'sm2'),
    card('Хто кого «бачить»', 'Who sees what', [('Блок бачить лише гліколь. Будинок отримує воду після ТО — її і треба контролювати датчиком T1.', 'The unit only sees glycol. The house gets water after the HX, so control it with the T1 sensor.')], 'sm2')), 'fill md9')

# ================================================================ 8 Sizing
rows = []
for k in (8, 12, 16):
    rows.append(['%d кВт' % k, fmt(MONO[k][0]), fmt(FL[k], 2), fmt(FL[k] * GLY, 2), FLOW_RANGE[k]])
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:34px;align-items:start"><div>
<div class="crf a">G = 0,86 · Q / ΔT <small style="font-size:22px;font-weight:600;color:#c4d8ee;margin-left:14px">%s</small></div>%s%s</div><div>%s</div></div>''' % (
    st('hx', ('підбір', 'sizing')), h2('Підбір ТО: витрати, недогрів, опір', 'Sizing the HX: flows, approach, pressure drop'),
    T('м³/год, Q у кВт, ΔT у K', 'm³/h, Q in kW, ΔT in K'),
    table(['', ('Q A7W35, кВт', 'Q A7W35, kW'), ('Вода ΔT 5 K', 'Water ΔT 5 K'), ('Гліколь ~30 %', 'Glycol ~30 %'), ('Діапазон блока', 'Unit range')], rows, 'gl c nw'),
    note('Витрати в м³/год. Пропіленгліколь ~30 % має приблизно на 5 % меншу об’ємну теплоємність, тому його витрата на ~5 % більша. Діапазон витрати — з техданих Arctic HT Mono.',
         'Flows in m³/h. Propylene glycol ~30 % has about 5 % lower volumetric heat capacity, so its flow is ~5 % higher. Flow range is from the Arctic HT Mono tech data.'),
    card('Критерії підбору', 'Selection criteria', [
        ('Недогрів у розрахунковому режимі 2–3 K, не більше.', 'Approach at design conditions 2–3 K, no more.'),
        ('Перевірка в обох режимах: опалення 45/40 і охолодження 7/12.', 'Check both modes: heating 45/40 and cooling 7/12.'),
        ('Опір ТО з боку гліколю + траса + фільтр — у межах вільного напору насоса блока (макс. 9 м).', 'HX glycol-side drop + line + strainer must fit the unit pump’s available head (max 9 m).'),
        ('Насос 32 підбирають на опір ТО з боку води + трубопроводи до буфера.', 'Pump 32 is sized for the HX water-side drop + piping to the buffer.'),
        ('Готовий комплект: ТО і насос з каталогу під 8 / 12 / 16 кВт.', 'Ready kit: HX and pump from the catalogue for 8 / 12 / 16 kW.')], 'sm2')), 'fill')

# ================================================================ 9 Cost of approach
bars = ''
for i, k in enumerate(range(0, 5)):
    cop = MONO[12][1] - DCOP * k
    bars += '<div class="ab" style="animation-delay:%.2fs"><b>%s</b><i style="--h:%.1f%%"></i><em>%d K</em><small>−%s %%</small></div>' % (
        0.3 + i * 0.12, U(fmt(cop, 2)), (cop - 2.4) / 0.45 * 100, k, U('−%s %%' % fmt(PCT * k, 1)) if k else '0 %')
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:40px;align-items:start">
<div class="a card" style="padding:26px 30px"><div class="abw">%s</div><p class="lvcap">%s</p></div>
<div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('hx', ('ціна недогріву', 'cost of approach')), h2('Кожен кельвін недогріву — мінус COP', 'Every kelvin of approach costs COP'), bars,
    T('COP моноблока 12 кВт при −7 °C залежно від недогріву ТО (нахил з каталогу: W35 → W55 = 2,80 → 2,15).', 'COP of the 12 kW monoblock at −7 °C versus HX approach (slope from the catalogue: W35 → W55 = 2.80 → 2.15).'),
    kpi('≈ %s %%' % fmt(PCT, 1), 'COP на кожен 1 K температури води (каталог, 12 кВт при −7 °C)', 'COP per 1 K of water temperature (catalogue, 12 kW at −7 °C)'),
    card('Що з цього випливає', 'What follows', [('ТО з недогрівом 2 K забирає ~2,3 % COP, 4 K — уже ~4,6 %.', 'A 2 K-approach HX takes ~2.3 % of COP, 4 K already ~4.6 %.'),
                                                  ('Заощадити на ТО — значить платити за електрику весь термін служби.', 'Saving on the HX means paying for electricity for the whole service life.'),
                                                  ('Недогрів ТО складається з втратами в буфері (розворот, далі в уроці).', 'HX approach adds to buffer losses (reversal, later in this lesson).')], 'sm2')), 'fill rd')

# ================================================================ 10 Cooling
S('%s%s<div class="a card svgc">%s</div><div class="grid g3 a" style="gap:22px;margin-top:20px">%s%s%s</div>' % (
    st('md', ('охолодження', 'cooling')), h2('Охолодження: тепловий потік розвертається', 'Cooling: the heat flow reverses'), hx_svg('cool'),
    card('Холодніше на виході блока', 'Colder at the unit outlet', [('Щоб фанкойли отримали 7 °C, блок має дати ~5 °C. Нижня межа уставки охолодження — 5 °C.', 'For 7 °C at the fan coils the unit must supply ~5 °C. The lowest cooling setpoint is 5 °C.')], 'sm2'),
    card('Захист від замерзання', 'Freeze protection', [('В охолодженні блок зупиняє компресор, якщо вода на вході / виході / T1 нижче 4 °C (код Pb). Робота біля межі — часті зупинки.', 'In cooling the unit stops the compressor if inlet / outlet / T1 water is below 4 °C (code Pb). Running near the limit means frequent stops.')], 'sm2'),
    card('Конденсат і клапани', 'Condensate and valves', [('ТО і труби холоду — в ізоляції. Перемикальні клапани з режимом охолодження: BVQ або VRB 3 (HRE3 — лише тепло).', 'Insulate the HX and chilled pipes. Changeover valves rated for cooling: BVQ or VRB 3 (HRE3 is heating only).')], 'sm2')), 'fill md9')

# ================================================================ 11 DHW
S('%s%s<div class="a card svgc">%s</div><div class="grid g3 a" style="gap:22px;margin-top:20px">%s%s%s</div>' % (
    st('md', ('ГВП', 'DHW')), h2('ГВП: найвища температура — найдорожчий недогрів', 'DHW: highest temperature, most expensive approach'), hx_svg('dhw'),
    card('SV1 перемикає потік', 'SV1 diverts the flow', [('Триходовий клапан SV1 (поз. 11) після ТО направляє воду на змійовик бойлера, датчик T5 — у бойлері.', 'The SV1 3-way valve (pos. 11) after the HX sends water to the tank coil, the T5 sensor is in the tank.')], 'sm2'),
    card('Стеля температури', 'Temperature ceiling', [('Моноблок R290 дає до 75 °C (ГВП-уставка 20–70 °C). Після ТО з недогрівом 3 K на змійовик прийде максимум ~72 °C.', 'The R290 monoblock delivers up to 75 °C (DHW setpoint 20–70 °C). After a 3 K approach the coil gets ~72 °C at most.')], 'sm2'),
    card('Змійовик бойлера', 'Tank coil', [('Vision D1 200 л — змійовик 2,07 м², 300 л — 3,11 м²: велика площа дозволяє гріти ГВП нижчою температурою.', 'Vision D1 200 L has a 2.07 m² coil, 300 L 3.11 m²: the large area allows DHW at a lower water temperature.')], 'sm2')), 'fill md9')

# ================================================================ 12 Defrost
S('%s%s<div class="a card svgc">%s</div><div class="grid g3 a" style="gap:22px;margin-top:20px">%s%s%s</div>' % (
    st('md', ('відтайка', 'defrost')), h2('Відтайка: тепло забирається з будинку через ТО', 'Defrost: heat is taken from the house through the HX'), hx_svg('def'),
    card('Що робить блок', 'What the unit does', [('4-ходовий клапан ON, компресор на швидкості відтайки, вентилятор зупинено, ЕРВ відкритий повністю (сервісна інструкція, 6.2).', '4-way valve ON, compressor at defrost speed, fan off, EEV fully open (service manual, 6.2).')], 'sm2'),
    card('Звідки тепло', 'Where the heat comes from', [('Гліколь холодний, тепло для танення льоду дає вода будинку через ТО. Насос 32 у відтайці має працювати.', 'The glycol is cold, the heat to melt the ice comes from the house water through the HX. Pump 32 must run during defrost.')], 'sm2'),
    card('Роль буфера', 'Buffer role', [('Об’єм гліколевого контуру малий, тому запас тепла — у буфері BCE на вторинному боці. Інакше в підлогу піде холодна вода.', 'The glycol loop volume is small, so the heat reserve is the BCE buffer on the secondary side. Otherwise cold water goes into the floor.')], 'sm2')), 'fill md9')

# ================================================================ 13 Controls
S('''%s%s%s%s''' % (
    st('ctl'), h2('Що налаштувати в моноблоці при ТО і буфері', 'What to set in the monoblock with an HX and buffer'),
    table([('Параметр / датчик', 'Parameter / sensor'), ('Що робить', 'What it does'), ('Рекомендація для схеми з ТО', 'Recommendation with an HX')],
          [[('T1 (опція)', 'T1 (option)'), ('кінцева температура подачі; зона 1 керується за T1', 'final supply temperature; zone 1 is controlled by T1'),
            ('ставити на воді після ТО і буфера: блок сам компенсує недогрів', 'fit on the water after the HX and buffer: the unit compensates the approach itself')],
           [('Tbt (7.3.18)', 'Tbt (7.3.18)'), ('датчики буфера, Tbt1 — верхній', 'buffer sensors, Tbt1 is the top one'), ('увімкнути, датчик поз. 5 у гільзу буфера', 'enable, sensor pos. 5 in the buffer pocket')],
           [('Glycol (7.3.18.8)', 'Glycol (7.3.18.8)'), ('наявність і концентрація гліколю', 'glycol present and its concentration'), ('задати фактичну концентрацію: блок коригує витрату', 'enter the actual concentration: the unit corrects its flow')],
           [('Насос 32 / P_o', 'Pump 32 / P_o'), ('за інструкцією P_o стоїть у режимі ГВП', 'per the manual P_o stops in DHW mode'),
            ('насос 32 живлять від окремого автомата, працює постійно (опалення, ГВП, охолодження, відтайка); до P_o не підключають', 'pump 32 is fed from its own breaker and runs constantly (heating, DHW, cooling, defrost); it is not wired to P_o')],
           [('t_DELAY PUMP', 't_DELAY PUMP'), ('затримка зупинки Pump_I після компресора', 'Pump_I stop delay after the compressor'), ('не обнуляти: вирівнює температуру в ТО', 'do not set to zero: it evens out HX temperature')]], 'gl sm'),
    warn('Захист від замерзання (5.7): в охолодженні — вода < 4 °C; в опаленні / ГВП — надворі < 3 °C і вода < 4 °C, або вода на виході < 2 °C. Блок зупиняє компресор і крутить насос на максимумі.',
         'Freeze protection (5.7): in cooling, water < 4 °C; in heating / DHW, outdoor < 3 °C and water < 4 °C, or leaving water < 2 °C. The unit stops the compressor and runs the pump at maximum.')), 'fill')

# ================================================================ 14 Pressure, expansion, filling
S('''%s%s<div class="grid g3 a" style="gap:24px">%s%s%s</div>%s''' % (
    st('ctl', ('тиск і заповнення', 'pressure and filling')), h2('Тиск, розширення, заповнення: два незалежні контури', 'Pressure, expansion, filling: two independent loops'),
    card('Гліколевий контур', 'Glycol loop', [('У блоці: розширювальний бак 8 л (фактично 5 л), запобіжний клапан 0,3 МПа, реле протоку.', 'In the unit: 8 L expansion tank (5 L effective), 0.3 MPa safety valve, flow switch.'),
                                             ('У схемі додано бак 12 л (6) і клапан 3 бар (14) біля блока.', 'The scheme adds a 12 L tank (6) and a 3 bar valve (14) near the unit.')]),
    card('Водяний контур', 'Water loop', [('ТО відсікає воду від баків блока: свій бак 12 л, свій запобіжний клапан 3 бар (33).', 'The HX cuts the water off from the unit tanks: its own 12 L tank and 3 bar safety valve (33).'),
                                          ('Автопідживлення 15 з водопроводу — тільки сюди.', 'Auto fill 15 from the mains goes only here.')]),
    card('Гліколь', 'Glycol', [('Ніколи не підживлювати гліколевий контур водопровідною водою: концентрація падає, контур замерзає.', 'Never top up the glycol loop with mains water: the concentration drops and the loop freezes.'),
                               ('Пропіленгліколь, концентрацію — за мінімальною температурою, перевіряти щосезону.', 'Use propylene glycol, set the concentration by the minimum temperature, check it every season.')]),
    note('Фільтр 1 1/4″ є в комплекті блока і ставиться на вході в блок; на воді — фільтр і сепаратор бруду (10) перед насосом 32 і ТО.',
         'A 1 1/4″ strainer comes with the unit and goes on its inlet; on the water side use a strainer and a dirt separator (10) before pump 32 and the HX.')), 'fill')

# ================================================================ 15 Buffer: why + range
S('''%s%s<div class="split" style="grid-template-columns:.9fr 1.1fr;gap:36px;align-items:start"><div class="kp a">%s%s%s%s</div><div>%s%s</div></div>''' % (
    st('buf'), h2('Буфер у схемі ТН: чотири задачі', 'Buffer in a heat pump system: four jobs'),
    kpi('відтайка', 'запас тепла для розморожування без охолодження будинку', 'heat reserve for defrost without cooling the house'),
    kpi('пуски', 'довший цикл компресора при малому навантаженні', 'longer compressor cycles at part load'),
    kpi('розв’язка', 'насос 32 і насоси груп не заважають один одному', 'pump 32 and group pumps do not interfere'),
    kpi('холод', 'BCE 60 / 120 працюють і в режимі охолодження', 'BCE 60 / 120 also work in cooling mode'),
    table([('Romstal Vision BCE', 'Romstal Vision BCE'), '60 л', '120 л', '300 л', '500 л'],
          [[('Код', 'Code'), '81BE1260', '81BE1290', '81BE1262', '81BE1263'],
           [('Охолодження', 'Cooling'), ('так', 'yes'), ('так', 'yes'), '—', '—'],
           [('Монтаж', 'Mounting'), ('підлога / стіна', 'floor / wall'), ('підлога / стіна', 'floor / wall'), ('підлога', 'floor'), ('підлога', 'floor')],
           [('Тиск / ізоляція', 'Pressure / insulation'), ('6 бар', '6 bar'), ('6 бар', '6 bar'), ('6 бар · 85 мм', '6 bar · 85 mm'), ('6 бар · 80 мм', '6 bar · 80 mm')]], 'gl c sm'),
    note('Мінімальний об’єм води за техданими Arctic Split: ≥ 25 л (8 кВт), ≥ 40 л (12–16 кВт). У типових схемах техвідділу — BCE 60, як опція BCE 120.',
         'Minimum water volume per the Arctic Split tech data: ≥ 25 L (8 kW), ≥ 40 L (12–16 kW). Technical department typical schemes use BCE 60, BCE 120 as an option.')), 'fill')

# ================================================================ 16 2/3/4-pipe
def mcol(k, hu, he, items):
    return '<div class="mcl a"><h3>%s</h3>%s<ul>%s</ul></div>' % (T(hu, he), mini(k), ''.join('<li>%s</li>' % T(a, b) for a, b in items))


S('%s%s<div class="grid g3" style="gap:26px">%s%s%s</div>' % (
    st('buf', ('схеми під’єднання', 'connection schemes')), h2('Три способи під’єднати буфер', 'Three ways to connect a buffer'),
    mcol(2, '2-трубна', '2-pipe', [('Бак послідовно у зворотці: вхід згори, вихід знизу. Лише об’єм для відтайки.', 'Tank in series on the return: in at the top, out at the bottom. Volume for defrost only.'),
                                    ('Немає розв’язки: насоси ТН і споживачів працюють в одному контурі.', 'No decoupling: HP and load pumps share one loop.'),
                                    ('Для одного контуру без власних насосів.', 'For a single loop without its own pumps.')]),
    mcol(3, '3-трубна', '3-pipe', [('Подача ТН іде прямо до споживачів, бак — на трійнику подачі.', 'HP supply goes straight to the loads, the tank sits on a supply tee.'),
                                    ('Зворотка споживачів — у низ бака, звідти до ТН.', 'Load return enters the tank bottom and goes on to the HP.'),
                                    ('Розв’язка є, а нестача береться з гарячого верху бака.', 'Decoupled, and any shortfall comes from the hot tank top.')]),
    mcol(4, '4-трубна', '4-pipe', [('Два патрубки з боку ТН, два — з боку споживачів.', 'Two ports on the HP side, two on the load side.'),
                                    ('Повна розв’язка насосів: схема техвідділу з BCE 60.', 'Full pump decoupling: the technical department scheme with BCE 60.'),
                                    ('Чутлива до співвідношення витрат Q1 і Q2 — розворот.', 'Sensitive to the Q1 / Q2 flow ratio: reversal.')])), 'fill')

# ================================================================ 17–19 4-pipe regimes
REG = [
    ('eq', ('Q1 = Q2: транзит', 'Q1 = Q2: straight through'), ('Витрати рівні — бак лише проводить потік', 'Equal flows: the tank simply passes the flow'),
     [('Через корпус бака вертикального потоку немає.', 'There is no vertical flow through the tank body.'),
      ('Споживачі отримують 45 °C — як дає ТН.', 'Loads get 45 °C, exactly what the HP supplies.'),
      ('Ідеал, який на практиці буває рідко: витрати груп змінюються з термоголовками.', 'An ideal that is rare in practice: group flows change with thermostatic heads.')]),
    ('sur', ('Q1 > Q2: надлишок', 'Q1 > Q2: surplus'), ('Надлишок ТН іде вниз через бак', 'The HP surplus flows down through the tank'),
     [('Зайві 0,8 м³/год гарячої води йдуть униз і заряджають бак.', 'The extra 0.8 m³/h of hot water flows down and charges the tank.'),
      ('Споживачі отримують повні 45 °C, ТН бачить теплішу зворотку і знижує потужність.', 'Loads get the full 45 °C, the HP sees a warmer return and modulates down.'),
      ('Це правильний режим. Якщо надлишок великий — ТН швидко доходить до уставки і тактує.', 'This is the correct regime. If the surplus is large the HP reaches setpoint fast and cycles.')]),
    ('rev', ('Q1 < Q2: розворот', 'Q1 < Q2: reversal'), ('Розворот: зворотка піднімається і змішується з подачею', 'Reversal: return water rises and mixes into the supply'),
     [('Споживачам бракує 1,0 м³/год — вони добирають її зі зворотки через бак.', 'The loads are short of 1.0 m³/h and draw it from the return through the tank.'),
      ('Подача падає з 45 до 43,3 °C: (2 · 45 + 1 · 40) / 3.', 'Supply drops from 45 to 43.3 °C: (2 · 45 + 1 · 40) / 3.'),
      ('Якщо ТН керується за T1, він підніме температуру і втратить COP; без T1 — будинок недогрітий.', 'If the HP is controlled by T1 it raises its temperature and loses COP; without T1 the house is underheated.')]),
]
for k, (tu, te), (hu, he), items in REG:
    S('%s%s<div class="a card svgc">%s</div><div class="grid g3 a" style="gap:22px;margin-top:20px">%s</div>' % (
        st('rev', (tu, te)), h2(hu, he), buf4_svg(k), ''.join('<div class="card sm2 pt"><p>%s</p></div>' % T(a, b) for a, b in items)), 'fill' + (' revs' if k == 'rev' else ''))

# ================================================================ 20 Reversal in numbers
rr = []
for r in (1.0, 1.25, 1.5, 2.0):
    loss = DT * (1 - 1 / r)
    rr.append([fmt(r, 2), fmt(45 - loss), ('!' if loss > 1.5 else '') + fmt(45 + loss), ('−%s %%' % fmt(loss * PCT, 1)) if loss else '0 %', fmt(7 + loss), ('!' if 7 - loss < 6 else '') + fmt(7 - loss)])
S('''%s%s<div class="split" style="grid-template-columns:1.2fr .8fr;gap:36px;align-items:start"><div>%s%s</div><div class="grid a" style="gap:20px">%s%s</div></div>''' % (
    st('rev', ('у цифрах', 'in numbers')), h2('Розворот у цифрах: моноблок 12 кВт, ΔT 5 K', 'Reversal in numbers: 12 kW monoblock, ΔT 5 K'),
    table([('Q2 / Q1', 'Q2 / Q1'), ('Подача спож. при ТН 45 °C', 'Load supply, HP at 45 °C'), ('ТН має дати для 45 °C', 'HP must give for 45 °C'), ('COP', 'COP'),
           ('Холод: подача при ТН 7 °C', 'Cooling: supply, HP at 7 °C'), ('ТН має дати для 7 °C', 'HP must give for 7 °C')], rr, 'gl c sm nw'),
    note('Повне навантаження, ТН з ΔT 5 K, зворотка споживачів підмішується в подачу. COP — нахил з каталогу (≈ 1,2 % на K при −7 °C).',
         'Full load, HP at ΔT 5 K, load return mixing into the supply. COP uses the catalogue slope (≈ 1.2 % per K at −7 °C).'),
    warn('У режимі охолодження розворот не компенсувати: до потрібних 4,5–5,5 °C додається ще недогрів ТО 2 K, а захист від замерзання спрацьовує при 4 °C.',
         'In cooling mode reversal cannot be compensated: the needed 4.5–5.5 °C plus the 2 K HX approach runs into the 4 °C freeze protection.'),
    card('Правило проєктування', 'Design rule', [('Витрата насоса 32 на 10–20 % більша за суму витрат насосних груп: Q1 ≥ 1,1…1,2 · Q2.', 'Pump 32 flow 10–20 % above the sum of the pump group flows: Q1 ≥ 1.1…1.2 · Q2.'),
                                                  ('ΔT споживачів не менша за ΔT ТН: підлога 5 K, радіатори 5–10 K.', 'Load ΔT not lower than HP ΔT: underfloor 5 K, radiators 5–10 K.')], 'sm2')), 'fill')

# ================================================================ 21 3-pipe in detail
S('%s%s<div class="a card svgc">%s</div><div class="grid g3 a" style="gap:22px;margin-top:20px">%s%s%s</div>' % (
    st('buf', ('3-трубна схема', '3-pipe scheme')), h2('3-трубне під’єднання: розвороту зі зворотки немає', '3-pipe connection: no reversal from the return'), three_svg(),
    card('Як працює', 'How it works', [('Подача ТН через трійник іде до споживачів напряму, бак «висить» на подачі верхнім патрубком.', 'HP supply reaches the loads directly through a tee, the tank hangs on the supply by its top port.'),
                                       ('Зворотка споживачів — у низ бака, ТН забирає воду знизу.', 'Load return enters the bottom, the HP draws from the bottom.')], 'sm2'),
    card('Чим краща за 4-трубну', 'Why better than 4-pipe', [('При Q1 < Q2 споживачі добирають гарячу воду з верху бака, а не холодну зворотку.', 'At Q1 < Q2 the loads top up with hot water from the tank top, not cold return.'),
                                                             ('Після відтайки подача не провалюється: бак віддає запас зверху.', 'After defrost the supply does not dip: the tank gives its reserve from the top.')], 'sm2'),
    card('Умови', 'Conditions', [('Трійник подачі — біля верхнього патрубка, зворотка — в нижній. Бак має бути заряджений.', 'Supply tee close to the top port, return into the bottom port. The tank must be charged.'),
                                 ('Датчик Tbt1 — у верхню частину бака.', 'Tbt1 sensor in the upper part of the tank.')], 'sm2')), 'fill md9')

# ================================================================ 22 Diagnose on site
S('''%s%s<div class="split" style="grid-template-columns:.85fr 1.15fr;gap:34px;align-items:start">%s%s</div>''' % (
    st('fin', ('діагностика', 'diagnostics')), h2('Як побачити розворот на об’єкті', 'How to spot reversal on site'),
    DOC('doc_buf', 'Термометри 28 на подачі і зворотці біля буфера (схема 12 кВт)', 'Thermometers 28 on supply and return at the buffer (12 kW scheme)', 560),
    table([('Що бачимо', 'What we see'), ('Причина', 'Cause'), ('Що робити', 'What to do')],
          [[('Подача споживачам холодніша за подачу від ТН на > 1 K', 'Load supply > 1 K colder than HP supply'), ('розворот: Q2 > Q1', 'reversal: Q2 > Q1'),
            ('підняти швидкість насоса 32, збалансувати групи, знизити їх швидкість', 'speed up pump 32, balance the groups, slow them down')],
           [('Зворотка до ТН майже як подача, ТН тактує', 'Return to HP almost equals supply, HP cycles'), ('великий надлишок Q1 ≫ Q2', 'large surplus Q1 ≫ Q2'),
            ('знизити швидкість насоса 32, перевірити ΔT ТН', 'slow down pump 32, check HP ΔT')],
           [('Після відтайки в підлогу йде холодна вода', 'Cold water reaches the floor after defrost'), ('малий об’єм або 4-трубна схема з розворотом', 'small volume or 4-pipe scheme in reversal'),
            ('BCE 120 замість 60, 3-трубне під’єднання', 'BCE 120 instead of 60, 3-pipe connection')],
           [('Код Pb в охолодженні', 'Code Pb in cooling'), ('ТН тримає надто низьку уставку через розворот і недогрів ТО', 'HP held too low by reversal and HX approach'),
            ('прибрати розворот, підняти уставку фанкойлів', 'remove reversal, raise the fan coil setpoint')]], 'gl sm')), 'fill')

# ================================================================ 23 Typical mistakes
mist = [('Вода без гліколю в трасі моноблока без ТО', 'Plain water in the monoblock line without an HX'),
        ('ТО «на око»: недогрів 5 K і більше', 'HX sized by eye: 5 K approach or more'),
        ('Підживлення гліколевого контуру з водопроводу', 'Topping up the glycol loop from the mains'),
        ('Один розширювальний бак на обидва контури', 'One expansion tank for both loops'),
        ('Насос 32 підключено до P_o: стоїть у ГВП', 'Pump 32 wired to P_o: it stops in DHW'),
        ('T1 не встановлено: ТН не бачить воду будинку', 'No T1: the HP does not see the house water'),
        ('Насоси груп сильніші за насос 32: розворот', 'Group pumps stronger than pump 32: reversal'),
        ('HRE3 у схемі з охолодженням, ТО і труби холоду без ізоляції', 'HRE3 in a cooling scheme, HX and chilled pipes uninsulated')]
S('%s%s<div class="tk a">%s</div>' % (st('fin', ('помилки', 'mistakes')), h2('Типові помилки обв’язки', 'Typical piping mistakes'),
    ''.join('<div class="ti bad"><em>✕</em><p>%s</p></div>' % T(u, e) for u, e in mist)), 'fill')

# ================================================================ 24 Checklist
chk = [('Моноблок: гліколь у трасі, ТО і насос 32 з каталогу під потужність', 'Monoblock: glycol in the line, HX and pump 32 from the catalogue to match the size'),
       ('Недогрів ТО ≤ 2–3 K, перевірка в теплі і в холоді', 'HX approach ≤ 2–3 K, checked in heating and cooling'),
       ('Опір гліколевого контуру в межах напору насоса блока (9 м)', 'Glycol loop drop within the unit pump head (9 m)'),
       ('Свої бак і запобіжний клапан у кожного контуру, підживлення лише води', 'Own tank and safety valve per loop, mains fill on water only'),
       ('Буфер BCE 60 / 120, 3- або 4-трубне під’єднання, Tbt1 угорі', 'BCE 60 / 120 buffer, 3- or 4-pipe connection, Tbt1 at the top'),
       ('Q1 ≥ 1,1…1,2 · Q2, термометри до і після буфера', 'Q1 ≥ 1.1…1.2 · Q2, thermometers before and after the buffer'),
       ('T1 на воді після ТО, Glycol і концентрація в меню', 'T1 on the water after the HX, Glycol and concentration in the menu'),
       ('Насос 32 від окремого автомата: працює постійно, у всіх режимах', 'Pump 32 on its own breaker: runs constantly in all modes')]
S('%s%s<div class="tk a">%s</div>' % (st('fin', ('чек-лист', 'checklist')), h2('Чек-лист проєктувальника', 'Designer checklist'),
    ''.join('<div class="ti"><em>✓</em><p>%s</p></div>' % T(u, e) for u, e in chk)), 'fill')

# ================================================================ 25 Takeaways
take = [('Спліту ТО не потрібен; моноблоку R290 — так: гліколь до блока, вода в будинку.', 'A split needs no HX; an R290 monoblock does: glycol to the unit, water in the house.'),
        ('ТО підбирають на недогрів 2–3 K: кожен кельвін коштує ~1,2 % COP.', 'Size the HX for 2–3 K approach: every kelvin costs ~1.2 % COP.'),
        ('В охолодженні потік тепла розвертається, і близько межа 4 °C захисту від замерзання.', 'In cooling the heat flow reverses, and the 4 °C freeze protection limit is close.'),
        ('У відтайці тепло береться з будинку: насос 32 працює, буфер дає запас.', 'In defrost heat comes from the house: pump 32 runs, the buffer supplies the reserve.'),
        ('4-трубний буфер розвертається при Q2 > Q1: тримайте Q1 на 10–20 % більшою.', 'A 4-pipe buffer reverses at Q2 > Q1: keep Q1 10–20 % higher.'),
        ('3-трубне під’єднання прибирає змішування зі зворотки: нестача йде з верху бака.', 'A 3-pipe connection removes return mixing: the shortfall comes from the tank top.')]
S('%s%s<div class="tk a">%s</div>' % (tag('Висновки', 'Conclusions'), h2('Ключові висновки', 'Key takeaways'),
    ''.join('<div class="ti"><em>%d</em><p>%s</p></div>' % (i + 1, T(u, e)) for i, (u, e) in enumerate(take))))

# ================================================================ 26 Q&A
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('15 хвилин', '15 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім короткий тест на 10 запитань.', 'First your questions, then a short 10-question test.')), 'divider')

# ================================================================ 27 Thanks
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:60px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('Типові схеми обв’язки 8–16 кВт зі специфікаціями — у техвідділі і у вашого менеджера Ромстал.',
                                  'Typical 8–16 kW piping schemes with bills of materials are available from the technical department and your Romstal manager.'), LOGO), 'divider')

CSS = ''.join(open(os.path.join(HERE, f)).read() for f in ('deck.css', 'lesson0.css', 'lesson3.css', 'lesson5.css', 'lesson6.css', 'lesson7.css', 'lesson9.css'))
JS = open(os.path.join(HERE, 'deck.js')).read().replace(
    '<span class="l-uk">Урок 0 · Що таке VRF-система</span><span class="l-en">Lesson 0 · What is a VRF system</span>',
    '<span class="l-uk">Урок 11 · Обв’язка теплових насосів до 16 кВт</span><span class="l-en">Lesson 11 · Piping heat pumps up to 16 kW</span>')
assert 'Урок 11' in JS
html = '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Урок 11. Обв’язка теплових насосів до 16 кВт: розділювальний теплообмінник і буфер</title>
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
print('slides', len(slides), 'bytes', len(html), 'flows', {k: round(v, 2) for k, v in FL.items()}, 'pct/K', round(PCT, 2))
