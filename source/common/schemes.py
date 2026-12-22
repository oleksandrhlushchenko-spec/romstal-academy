"""Схеми окремих уроків: фото техніки, труби з рухомими точками, короткі підписи.

Кожна функція повертає готовий <svg>. Елементи беруться з look.py.
Схеми з етапами, якими керує TK, лежать у tech.py.
"""
import math

from look import IC, air, coil, dot, fins, pill, pipe, pump, room, svg, tx, valve

R, O, B, V, G, T = '#ff6f59', '#f2a04e', '#5cc8ff', '#c79bea', '#5fd6a4', '#39b8a6'
BG = '#0f2747'


def off(d):
    return '<path class="tb off" d="%s"/>' % d


def bridge(d, c, rev=False):
    """труба, що проходить над іншою"""
    return '<path d="%s" fill="none" stroke="%s" stroke-width="26"/>' % (d, BG) + pipe(d, c, rev)


def deg(v):
    v = round(v, 1)
    return ('−' if v < 0 else '') + ('%g' % abs(v)).replace('.', ',') + ' °C', ('−' if v < 0 else '') + '%g °C' % abs(v)


def tcls(t):
    """клас труби і колір підпису за температурою води"""
    return ('hot', '#d5492f') if t >= 40 else ('warm', '#c97a22') if t >= 30 else ('gas', '#1d8fd0') if t <= 15 else ('mid', '#8a5fc0')


def tpill(x, y, v, c=None):
    return pill(x, y, deg(v), c or tcls(v)[1], w=118, size=22)


def rads(x, y, n=1, h=84):
    return ''.join('<rect x="%d" y="%d" width="15" height="%d" rx="6" fill="#e8f1fa"/>' % (x + j * 130 + i * 20, y, h) for j in range(n) for i in range(5))


def floor(x, y, w, h, c='warm', n=4):
    """змійовик теплої підлоги: вхід зліва згори, вихід зліва знизу"""
    s = w / (2 * n)
    d = 'M%d %d ' % (x, y) + ' '.join('h%.0f v%d h%.0f v-%d' % (s, h, s, h) for _ in range(n))
    return pipe(d + ' v%d H%d' % (h + 26, x), c)


# ---------------------------------------------------------------- урок 4
def quantum_lineup(rows, ticks):
    """rows: (фото, назва, від, до, підпис кВт, колір, пояснення)"""
    x0, w = 560, 1120
    X = lambda k: x0 + w * math.log(k / 5) / math.log(300 / 5)
    b = ''
    for i, (im, n, a, z, lab, c, sub) in enumerate(rows):
        y = i * 142
        b += room(0, y, 1700, 126, 'style="stroke:#5cc8ff;fill:rgba(49,174,232,.14)"' if n == 'Quantum' else '') + IC(im, 90, y + 63, 130, 108)
        b += tx(185, y + 56, n, 'big') + tx(185, y + 92, sub) + '<rect x="%d" y="%d" width="%d" height="52" rx="26" fill="rgba(169,199,230,.12)"/>' % (x0, y + 37, w)
        b += '<rect x="%.0f" y="%d" width="%.0f" height="52" rx="26" fill="%s"/>' % (X(a), y + 37, X(z) - X(a), c) + tx('%.0f' % ((X(a) + X(z)) / 2), y + 71, (lab + ' кВт', lab.replace(',', '.') + ' kW'), 'nm', 'middle', fill='#0b1f3a' if c != '#d5492f' else '#fff')
    y = len(rows) * 142
    b += ''.join('<path d="M%.0f %d V%d" stroke="rgba(169,199,230,.35)" stroke-width="2" stroke-dasharray="4 8"/>' % (X(k), 8, y) + tx('%.0f' % X(k), y + 26, str(k), '', 'middle') for k in ticks)
    return svg(1700, y + 40, b, 'a')


def quantum_hall():
    b = room(5, 10, 890, 320) + tx(34, 52, ('Цех · склад · торговий зал', 'Hall · warehouse · sales floor'), 'nm') + '<path d="M450 80 V318" stroke="rgba(169,199,230,.4)" stroke-width="3" stroke-dasharray="10 10"/>'
    p = ''
    for i, x in enumerate((30, 480)):
        b += '<rect x="%d" y="112" width="250" height="48" rx="8" fill="rgba(169,199,230,.12)" stroke="#a9c7e6" stroke-width="3"/>' % (x + 150) + '<path class="fl gas" d="M%d 136 H%d"/>' % (x + 165, x + 392)
        for g in (200, 280, 360):
            b += '<rect x="%d" y="160" width="46" height="12" rx="3" fill="#fff"/>' % (x + g - 23) + air(x + g - 24, 182, 48, 6)
        b += tx(x + (402 if i else 408), 306, (('зона 1: своя мережа', 'zone 1: own duct network'), ('зона 2: своя мережа', 'zone 2: own duct network'))[i], '', 'end')
        p += pipe('M%d 180 V410 H450' % (x + 60), 'liq')
        b += ''
    b += p + pipe('M450 410 V470', 'liq') + dot(450, 410) + ''.join(IC('qnt-duct', x + 78, 136, 170, 110) + tx(x + 78, 236, 'MHG', 'nm') for x in (30, 480))
    b += IC('qnt-out', 450, 545, 200, 180) + tx(530, 540, ('Зовнішній блок', 'Outdoor unit'), 'nm') + tx(530, 572, ('MOUG · 380 В', 'MOUG · 380 V')) + tx(474, 444, 'FQZHN', 'nm')
    return svg(900, 640, b, style='max-height:560px')


def quantum_trace():
    b = ''.join(room(80, 90 + i * 92, 290, 84) for i in range(5)) + '<path d="M70 82 H380" stroke="#a9c7e6" stroke-width="7" stroke-linecap="round"/>'
    b += pipe('M425 130 V160 H455 V505 H230', 'liq') + IC('qnt-out', 425, 70, 120, 130) + IC('qnt-duct', 210, 500, 170, 80)
    b += '<path d="M36 70 V500 M22 70 h28 M22 500 h28" stroke="%s" stroke-width="4"/>' % B
    b += '<g transform="rotate(-90 22 285)">%s</g>' % tx(22, 281, ('перепад ≤ 30 м', 'height ≤ 30 m'), 'nm', 'middle', fill=B) + '<g transform="rotate(90 484 330)">%s</g>' % tx(484, 334, ('траса ≤ 60 м', 'piping ≤ 60 m'), 'nm', 'middle', fill=O)
    return svg(520, 560, b)


# ---------------------------------------------------------------- урок 6: три труби
def v6r(idu):
    """idu: [(режим c/h, частка)]; роль теплообмінника зовнішнього блока випливає з балансу"""
    XS, YH, YL, YQ, X0 = (640, 1060, 1480), 96, 176, 256, 330
    cool, heat = sum(v for m, v in idu if m == 'c'), sum(v for m, v in idu if m == 'h')
    cond = cool > heat
    seg = lambda d, c, f: pipe(d, c, f < 0) if f else off(d)
    b, q, xs = '', cool - heat, (X0,) + XS
    for k in range(3):
        b += seg('M%d %d H%d' % (xs[k], YH, xs[k + 1] - 60), 'hot', any(m == 'h' for m, _ in idu[k:])) if k == 0 else seg('M%d %d H%d' % (xs[k] - 60, YH, xs[k + 1] - 60), 'hot', any(m == 'h' for m, _ in idu[k:]))
        b += seg('M%d %d H%d' % (xs[k], YL, xs[k + 1]), 'gas', -any(m == 'c' for m, _ in idu[k:]))
        b += seg('M%d %d H%d' % (xs[k] + (60 if k else 0), YQ, xs[k + 1] + 60), 'liq', 1 if q > 1e-9 else -1 if q < -1e-9 else 0)
        q += -idu[k][1] if idu[k][0] == 'c' else idu[k][1]
    for (y, t, c) in ((YH, ('Газ високого тиску', 'High pressure gas'), R), (YL, ('Газ низького тиску', 'Low pressure gas'), B), (YQ, ('Рідина', 'Liquid'), O)):
        b += tx(X0 + 14, y - 16, t, '', '', fill=c)
    for k, (m, v) in enumerate(idu):
        c, h = XS[k], m == 'h'
        for x, y, cl, act, fl in ((c - 60, YH, 'hot', h, 1), (c, YL, 'gas', not h, -1), (c + 60, YQ, 'liq', True, -1 if h else 1)):
            d = 'M%d %d V350' % (x, y)
            b += '<path d="M%d %d V340" stroke="%s" stroke-width="24"/>' % (x, y + 14, BG) + seg(d, cl, fl if act else 0) + dot(x, y, 8, {'hot': '#ff6f59', 'gas': '#5cc8ff', 'liq': '#f2a04e'}[cl] if act else '#54708f')
            if not act:
                b += '<path d="M%d 312 l24 24 m0 -24 l-24 24" stroke="#ff6f59" stroke-width="5" stroke-linecap="round"/>' % (x - 12)
        b += seg('M%d 420 V520' % (c - 40), 'hot' if h else 'gas', 1 if h else -1) + seg('M%d 420 V520' % (c + 40), 'liq', -1 if h else 1)
        b += '<rect x="%d" y="348" width="210" height="76" rx="14" fill="#e8f1fa"/>' % (c - 105) + tx(c, 396, 'MS', 'big', 'middle', fill='#0b1f3a')
        b += room(c - 170, 480, 340, 200, 'style="fill:%s;stroke:%s"' % (('rgba(255,111,89,.13)', 'rgba(255,111,89,.5)') if h else ('rgba(92,200,255,.12)', 'rgba(92,200,255,.45)')))
        b += IC(('v8cas', 'v8wall', 'v8duct')[k], c, 552, 220, 100) + air(c - 80, 612, 160, 10, warm=h) + tx(c - 146, 660, ('ВБ %d' % (k + 1), 'IDU %d' % (k + 1)))
        b += tx(c + 146, 660, ('Обігрів', 'Heating') if h else ('Охолодження', 'Cooling'), 'nm', 'end', fill=R if h else B)
    b += air(80, 96, 180, 14, warm=cond, up=cond) + IC('v6r', 170, 300, 300, 330) + tx(170, 506, ('Зовнішній блок', 'Outdoor unit'), 'nm', 'middle')
    b += tx(170, 542, ('його теплообмінник:', 'its heat exchanger:'), '', 'middle') + tx(170, 580, ('конденсатор', 'condenser') if cond else ('випарник', 'evaporator'), 'big', 'middle', fill=R if cond else B, font_size='32px')
    b += tx(170, 616, ('тепло йде назовні', 'heat goes outdoors') if cond else ('тепло береться з вулиці', 'heat comes from outdoors'), '', 'middle')
    return svg(1700, 634, b).replace('viewBox="0 0', 'viewBox="0 56')


def v6r_defrost():
    b = ''
    for i, x in enumerate((190, 570)):
        b += '<g class="m%d">' % (i + 1) + room(x - 170, 6, 340, 330) + tx(x, 48, ('Модуль %d' % (i + 1), 'Module %d' % (i + 1)), 'nm', 'middle') + IC('v6r', x, 168, 200, 210)
        for cl, on in (('sa', i == 0), ('sb', i == 1)):
            b += '<g class="%s">%s</g>' % (cl, tx(x, 316, ('відтайка', 'defrost') if on else ('обігрів', 'heating'), 'nm', 'middle', fill=B if on else R, font_size='30px'))
        b += '</g>'
    b += pipe('M40 372 H720', 'hot') + tx(380, 418, ('Подача тепла у ВБ не переривається', 'Heat supply to the IDUs never stops'), 'nm', 'middle')
    return svg(760, 430, b, 'df10')


# ---------------------------------------------------------------- урок 7: рекуператор
def hrv(oa, sa, ra, ea):
    W = lambda t: tcls(t)[0] if t > 12 else 'gas'
    b = tx(150, 40, ('НАДВОРІ', 'OUTDOORS'), 'nm', 'middle') + tx(1550, 40, ('ПРИМІЩЕННЯ', 'ROOM'), 'nm', 'middle') + room(340, 14, 1020, 440)
    b += '<rect x="740" y="54" width="220" height="360" rx="14" fill="#14294a" stroke="#a9c7e6" stroke-width="3"/>' + fins(758, 68, 190, 332, 16, 'rgba(169,199,230,.35)')
    b += pipe('M20 140 H740', 'gas') + '<path class="fl gas" d="M740 140 H850"/><path class="fl warm" d="M850 140 H960"/>' + pipe('M960 140 H1680', 'mid')
    b += pipe('M1680 330 H960', 'warm') + '<path class="fl warm" d="M960 330 H850"/><path class="fl gas" d="M850 330 H740"/>' + pipe('M740 330 H20', 'gas')
    b += ''.join('<path d="M%d 292 V180 m-14 20 l14 -24 l14 24" stroke="#f2a04e" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' % x for x in (776, 924)) + tx(850, 246, ('тепло', 'heat'), 'nm', 'middle') + tx(850, 274, ('+ волога', '+ moisture'), '', 'middle')
    for x, y, t in ((460, 140, 'G4'), (1240, 330, 'G4')):
        b += '<rect x="%d" y="%d" width="26" height="84" rx="6" fill="#e8f1fa"/>' % (x - 13, y - 42) + tx(x, y + 70, t, 'nm', 'middle')
    b += fan(1130, 140) + fan(600, 330) + tx(1130, 76, ('приплив', 'supply fan'), '', 'middle') + tx(600, 400, ('витяжка', 'exhaust fan'), '', 'middle')
    for x, y, n, t in ((170, 140, ('свіже повітря, OA', 'fresh air, OA'), oa), (1530, 140, ('приплив, SA', 'supply, SA'), sa), (1530, 330, ('витяжне, RA', 'return, RA'), ra), (170, 330, ('викид, EA', 'exhaust, EA'), ea)):
        b += tx(x, y - 44, n, '', 'middle') + pill(x, y, t if isinstance(t, tuple) else deg(t), '#1d8fd0' if x < 800 else '#c97a22' if y > 200 else '#8a5fc0', w=140, size=25)
    b += sens(380, 140, 'T4') + sens(1310, 330, 'T1') + IC('hrv-d', 690, 506, 170, 90) + tx(800, 502, 'Midea HRV-D(C)', 'nm') + tx(800, 530, ('ентальпійний теплообмінник', 'enthalpy core'))
    return svg(1700, 556, b, style='max-height:490px')


def fan(x, y, r=38):
    return ('<circle cx="%d" cy="%d" r="%d" fill="#0c2140" stroke="#fff" stroke-width="4"/><g><animateTransform attributeName="transform" type="rotate" from="0 %d %d" to="360 %d %d" dur="2.4s" repeatCount="indefinite"/>' % (x, y, r, x, y, x, y)
            + ''.join('<ellipse cx="%d" cy="%.0f" rx="%.0f" ry="%.0f" fill="#a9c7e6" transform="rotate(%d %d %d)"/>' % (x, y - r * .5, r * .24, r * .38, a, x, y) for a in (0, 120, 240)) + '</g><circle cx="%d" cy="%d" r="6" fill="#fff"/>' % (x, y))


def sens(x, y, t):
    return '<circle cx="%d" cy="%d" r="24" fill="#12385c" stroke="#5fd6a4" stroke-width="4"/>' % (x, y) + tx(x, y + 8, t, 'nm', 'middle', font_size='22px')


# ---------------------------------------------------------------- урок 9
def hp_cycle():
    b = room(0, 0, 400, 540) + tx(200, 44, ('Надворі', 'Outdoors'), 'nm', 'middle') + room(1280, 0, 420, 540) + tx(1490, 44, ('У будинку', 'Indoors'), 'nm', 'middle')
    b += IC('mono', 175, 170, 290, 200) + tx(175, 318, ('тепло повітря', 'heat of the air'), 'nm', 'middle') + tx(175, 350, '−25…+43 °C', '', 'middle')
    b += ''.join('<path class="fl gas" d="M30 %d H340"/>' % y for y in (400, 440, 480))
    b += pipe('M380 130 H620 V80 H790', 'gas') + pipe('M890 80 H1060 V130 H1240', 'hot') + pipe('M1240 410 H1060 V460 H890', 'liq') + pipe('M790 460 H620 V410 H380', 'gas')
    b += coil(340, 90, 76, 360) + tx(378, 490, ('випарник', 'evaporator'), '', 'middle') + coil(1204, 90, 76, 360) + tx(1242, 490, ('конденсатор', 'condenser'), '', 'middle')
    b += '<circle cx="840" cy="80" r="58" fill="#14294a" stroke="#a9c7e6" stroke-width="3"/><g><animateTransform attributeName="transform" type="rotate" from="0 840 80" to="360 840 80" dur="2.4s" repeatCount="indefinite"/><path d="M840 44 V116 M804 80 H876" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g>'
    b += tx(840, 172, ('компресор', 'compressor'), 'nm', 'middle') + pill(840, 206, ('⚡ електрика', '⚡ electricity'), '#d5492f') + '<circle cx="840" cy="460" r="44" fill="#14294a" stroke="#a9c7e6" stroke-width="3"/>' + valve(840, 460) + tx(840, 532, ('ЕРВ', 'EEV'), 'nm', 'middle')
    b += tx(840, 300, ('холодоагент', 'refrigerant'), 'big', 'middle') + tx(840, 336, 'R32 · R290', 'nm', 'middle', fill=B)
    b += pipe('M1280 150 H1360 V200', 'warm') + pipe('M1360 330 V390 H1280', 'mid') + rads(1380, 180, 2, 130) + pipe('M1360 200 H1650 V330 H1360', 'warm') + tx(1490, 430, ('опалення · ГВП', 'heating · DHW'), 'nm', 'middle') + tx(1490, 464, '35…75 °C', 'nm', 'middle', fill=O)
    return svg(1700, 546, b)


def mono_house():
    b = '<path d="M306 0 V600" stroke="rgba(169,199,230,.35)" stroke-width="16"/>' + tx(150, 40, ('надворі', 'outdoors'), 'nm', 'middle') + tx(346, 40, ('у будинку', 'indoors'), 'nm')
    # подача / зворотка
    b += pipe('M270 260 H440', 'gly') + pipe('M440 340 H270', 'gly') + pipe('M510 260 H690', 'warm') + pipe('M960 480 H760 V340 H510', 'mid')
    b += pipe('M690 260 V110 H900', 'warm') + pipe('M900 180 H760 V340', 'mid') + pipe('M690 260 H900', 'warm') + pipe('M1050 260 H1240', 'warm') + pipe('M1430 480 H1010', 'mid')
    b += pipe('M1240 260 V120 H1370', 'warm') + pipe('M1240 260 V400 H1370', 'warm') + pipe('M1400 190 H1320 V480', 'mid') + pipe('M1430 440 V480', 'mid')
    b += IC('mono', 145, 300, 270, 200) + tx(145, 440, 'Arctic Mono R290', 'nm', 'middle') + tx(145, 470, ('8 кВт · 73TG5186', '8 kW · 73TG5186'), '', 'middle')
    b += tx(372, 230, ('антифриз', 'antifreeze'), '', 'middle') + tx(372, 376, ('L &lt; 5 м', 'L &lt; 5 m'), '', 'middle') + coil(440, 220, 70, 160) + tx(475, 420, ('Теплообмінник', 'Heat exchanger'), 'nm', 'middle') + tx(475, 448, '73B 2002', '', 'middle')
    b += valve(690, 260, '#fff') + tx(674, 312, 'SV1', 'nm', 'end') + tx(672, 206, ('ГВП / опалення', 'DHW / heating'), '', 'end')
    b += IC('acc-vision-d1', 950, 116, 130, 200) + tx(1030, 100, ('Бойлер Vision D1', 'Vision D1 tank'), 'nm') + tx(1030, 130, ('200 л', '200 L'))
    b += '<rect x="900" y="236" width="150" height="190" rx="46" fill="#e8f1fa"/><rect x="900" y="250" width="150" height="100" rx="40" fill="#f2a04e" opacity=".75"/>' + tx(975, 330, ('Буфер', 'Buffer'), 'nm', 'middle', fill='#0b1f3a') + tx(975, 360, 'BCE 60', '', 'middle', fill='#0b1f3a') + tx(975, 388, '81BE1260', '', 'middle', fill='#0b1f3a')
    b += pipe('M960 426 V480', 'mid') + pipe('M1010 426 V480', 'mid')
    b += pipe('M860 560 V300 H900', 'hot') + '<rect x="770" y="530" width="180" height="70" rx="14" fill="#14294a" stroke="#ff6f59" stroke-width="3" stroke-dasharray="9 7"/>' + tx(860, 560, ('Котел (резерв)', 'Boiler (backup)'), '', 'middle', fill='#fff') + tx(860, 586, 'AHS', '', 'middle')
    b += valve(1240, 260, '#fff') + tx(1224, 312, 'SV2', 'nm', 'end') + tx(1222, 232, ('тепло / холод', 'heat / cool'), '', 'end')
    b += floor(1370, 120, 240, 60) + tx(1400, 84, ('Тепла підлога', 'Underfloor'), 'nm') + tx(1690, 84, 'M.25/130', '', 'end') + IC('fc-wall', 1480, 400, 220, 90) + air(1400, 440, 160, 9) + tx(1400, 340, ('Фанкойли', 'Fan coils'), 'nm') + tx(1690, 340, 'D.25/130', '', 'end')
    b += pipe('M1080 570 H1150', 'warm') + tx(1166, 577, ('подача', 'supply')) + pipe('M1310 570 H1380', 'mid') + tx(1396, 577, ('зворотна', 'return'))
    return svg(1700, 606, b)


# ---------------------------------------------------------------- урок 11
def two_loops(mode):
    ps, pr, ss, sr, d = {'heat': (45, 40, 43, 38, 1), 'cool': (5, 10, 7, 12, -1), 'dhw': (58, 53, 55, 50, 1), 'def': (15, 20, 25, 30, -1)}[mode]
    c1, c2 = tcls(ss)[0], tcls(sr)[0] if mode != 'heat' else 'mid'
    b = '<path d="M400 0 V520" stroke="rgba(169,199,230,.35)" stroke-width="22"/>' + tx(170, 34, ('НАДВОРІ', 'OUTDOORS'), 'nm', 'middle') + tx(440, 34, ('У БУДИНКУ', 'INDOORS'), 'nm')
    b += pipe('M310 170 H680', 'gly') + pipe('M680 370 H310', 'gly') + IC('mono', 165, 270, 330, 260) + tx(165, 112, ('Моноблок R290', 'R290 monoblock'), 'nm', 'middle')
    b += pump(352, 370) + tx(378, 420, 'Pump_I', '', 'end') + coil(680, 120, 90, 300) + tx(725, 460, ('ТО (31)', 'HX (31)'), 'nm', 'middle')
    ax = 'M640 76 H800 m-22 -14 l24 14 l-24 14' if d > 0 else 'M810 76 H650 m22 -14 l-24 14 l24 14'
    b += '<path d="%s" stroke="#f2a04e" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' % ax + tx(725, 52, ('тепло', 'heat'), 'nm', 'middle', fill=O)
    if mode == 'dhw':
        b += pipe('M770 170 H1330', c1) + pipe('M1330 370 H770', c2) + tx(1100, 268, ('SV1 → бойлер, буфер в обхід', 'SV1 → tank, buffer bypassed'), 'nm', 'middle') + valve(1100, 170, '#fff')
    else:
        b += pipe('M770 170 H1040', c1) + pipe('M1040 370 H770', c2) + pipe('M1160 170 H1330', c1) + pipe('M1330 370 H1160', c2)
        b += '<rect x="1040" y="130" width="120" height="290" rx="44" fill="#e8f1fa"/><rect x="1040" y="146" width="120" height="%d" rx="40" fill="%s"/>' % (230 if mode == 'heat' else 150 if mode == 'def' else 230, '#5cc8ff' if mode == 'cool' else '#f2a04e') + tx(1100, 460, ('буфер BCE (3)', 'BCE buffer (3)'), 'nm', 'middle')
    b += pump(930, 370) + tx(930, 420, ('насос 32', 'pump 32'), '', 'middle') + sens(1262, 170, 'T1')
    b += room(1330, 90, 370, 370) + tx(1515, 132, {'heat': ('Підлога, радіатори', 'Floor, radiators'), 'cool': ('Фанкойли', 'Fan coils'), 'dhw': ('Бойлер Vision D1', 'Vision D1 DHW tank'), 'def': ('Опалення будинку', 'House heating')}[mode], 'nm', 'middle')
    if mode == 'dhw':
        b += pipe('M1330 170 H1430', c1) + pipe('M1430 370 H1330', c2) + IC('acc-vision-d1', 1515, 296, 190, 290)
    elif mode == 'cool':
        b += pipe('M1330 170 H1386 V214 H1420', c1) + pipe('M1420 262 H1386 V370 H1330', c2) + IC('fc-cas', 1530, 240, 260, 150) + air(1440, 324, 190, 14)
    else:
        b += pipe('M1330 170 H1660 V260 H1380 V370 H1330', c1 if mode == 'heat' else 'mid') + rads(1410, 190, 2, 62) + pipe('M1430 300 h40 v60 h40 v-60 h40 v60 h40 v-60 h40 v60', c1 if mode == 'heat' else 'mid')
    b += tpill(510, 170, ps, '#1f8d7e') + tpill(510, 370, pr, '#1f8d7e') + tpill(870, 170, ss) + tpill(1240, 370, sr)
    b += pipe('M440 506 H510', 'gly') + tx(526, 513, ('гліколь, первинний контур', 'glycol, primary loop')) + pipe('M960 506 H1030', c1) + tx(1046, 513, ('вода, вторинний контур', 'water, secondary loop'))
    return svg(1700, 522, b, style='max-height:450px')


def grad(i, *st):
    return '<defs><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1">%s</linearGradient></defs>' % (i, ''.join('<stop offset="%s" stop-color="%s"/>' % s for s in st))


TANK = ((0, '#ff6f59'), (.5, '#9a5fc0'), (1, '#3f8fe0'))


def tank(x, y, w, h, i, st=TANK):
    return grad(i, *st) + '<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="url(#%s)" stroke="#e8f1fa" stroke-width="5"/>' % (x, y, w, h, w * .32, i)


def arrow(x, y1, y2, c='#fff'):
    s = 1 if y2 > y1 else -1
    return '<path d="M%d %d V%d m-16 %d l16 %d l16 %d" stroke="%s" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' % (x, y1, y2, -20 * s, 22 * s, -22 * s, c)


def buffer4(reg):
    q1, q2, a, z, c, e = {'eq': (2.0, 2.0, 45, 40, 45, 40), 'sur': (2.0, 1.2, 45, 40.2, 45, 37), 'rev': (2.0, 3.0, 45, 40, 43.3, 40)}[reg]
    n1 = lambda v: ('%.1f' % v).replace('.', ',')
    t1 = lambda v: (n1(v) + ' °C', '%.1f °C' % v)
    b = room(0, 60, 330, 380) + room(1370, 60, 330, 380) + pipe('M330 130 H700', 'hot') + pipe('M700 390 H330', 'mid') + pipe('M1000 130 H1370', 'hot' if reg != 'rev' else 'warm') + pipe('M1370 390 H1000', 'mid')
    b += tank(700, 20, 300, 480, 'tk' + reg, TANK if reg != 'rev' else ((0, '#e08a4a'), (.5, '#8f5fc0'), (1, '#4a86d8')))
    b += '<path class="fl" style="stroke:#fff" d="M714 130 H986"/><path class="fl" style="stroke:#fff" d="M986 390 H714"/>'
    b += {'eq': tx(850, 270, ('транзит', 'transit'), 'big', 'middle'), 'sur': arrow(770, 180, 340) + tx(890, 256, 'Q1−Q2', 'big', 'middle') + tx(890, 292, ('униз', 'down'), 'nm', 'middle'),
          'rev': arrow(930, 350, 180) + tx(810, 256, 'Q2−Q1', 'big', 'middle') + tx(810, 292, ('угору', 'up'), 'nm', 'middle')}[reg]
    b += IC('mono', 165, 190, 260, 170) + tx(165, 336, ('ТН + ТО', 'HP + HX'), 'big', 'middle') + tx(165, 372, ('насос 32: Q1', 'pump 32: Q1'), '', 'middle')
    b += rads(1420, 110, 2, 110) + tx(1535, 336, ('Споживачі', 'Loads'), 'big', 'middle') + tx(1535, 372, ('насоси груп: Q2', 'group pumps: Q2'), '', 'middle') + pump(390, 390, 24) + pump(1310, 130, 24)
    b += tx(515, 70, ('Q1 = %s м³/год' % n1(q1), 'Q1 = %.1f m³/h' % q1), 'nm', 'middle') + tx(1185, 70, ('Q2 = %s м³/год' % n1(q2), 'Q2 = %.1f m³/h' % q2), 'nm', 'middle')
    b += pill(515, 186, t1(a), '#d5492f', w=140, size=25) + pill(515, 446, t1(z), '#8a5fc0', w=140, size=25) + pill(1185, 186, t1(c), '#d5492f' if reg != 'rev' else '#c97a22', w=140, size=25) + pill(1185, 446, t1(e), '#8a5fc0', w=140, size=25)
    return svg(1700, 510, b, style='max-height:440px')


def buffer_mini(k):
    b = room(0, 50, 130, 190) + room(430, 50, 130, 190) + IC('mono', 65, 116, 118, 90) + tx(65, 210, ('ТН', 'HP'), 'nm', 'middle') + rads(449, 78, 1, 80) + tx(495, 210, ('Спож.', 'Loads'), 'nm', 'middle')
    if k == 2:
        b += pipe('M130 84 H430', 'hot') + pipe('M430 200 H380 V130 H280 V160', 'gas') + pipe('M280 300 V326 H180 V200 H130', 'gas') + tank(225, 152, 110, 156, 'mg2')
    elif k == 3:
        b += pipe('M130 84 H430', 'hot') + pipe('M280 84 V130', 'hot') + dot(280, 84) + pipe('M430 200 H380 V290 H335', 'gas') + pipe('M225 290 H180 V200 H130', 'gas') + tank(225, 124, 110, 200, 'mg3')
    else:
        b += pipe('M130 84 H225', 'hot') + pipe('M335 84 H430', 'hot') + pipe('M430 200 H380 V290 H335', 'gas') + pipe('M225 290 H180 V200 H130', 'gas') + tank(225, 40, 110, 284, 'mg4')
    return svg(560, 340, b)


def buffer3():
    b = '<path d="M850 20 V500" stroke="rgba(169,199,230,.35)" stroke-width="3" stroke-dasharray="10 10"/>'
    for i, x in enumerate((0, 890)):
        b += tx(x + 405, 34, (('Заряд бака', 'Charging'), ('Розряд бака', 'Discharging'))[i], 'big', 'middle') + room(x, 70, 190, 250) + room(x + 620, 70, 190, 250)
        b += IC('mono', x + 95, 160, 170, 130) + tx(x + 95, 286, ('ТН + ТО', 'HP + HX'), 'nm', 'middle') + rads(x + 669, 110, 1, 100) + tx(x + 715, 286, ('Споживачі', 'Loads'), 'nm', 'middle')
        b += pipe('M%d 116 H%d' % (x + 190, x + 620), 'hot') + pipe('M%d 116 V170' % (x + 405), 'hot', i == 1) + dot(x + 405, 116, 10)
        b += pipe('M%d 270 H%d V424 H%d' % (x + 620, x + 540, x + 480), 'gas') + pipe('M%d 424 H%d V270 H%d' % (x + 330, x + 270, x + 190), 'gas') + tank(x + 330, 164, 150, 300, 'm3%d' % i)
        b += arrow(x + 405, 230, 390) if i == 0 else arrow(x + 405, 390, 230)
        b += tx(x + 405, 502, (('Q1 &gt; Q2: надлишок іде в бак згори, холодна вода знизу — до ТН', 'Q1 &gt; Q2: surplus enters the top, cold water from the bottom goes to the HP'),
                               ('Q1 &lt; Q2 або відтайка: нестача береться з гарячого верху бака', 'Q1 &lt; Q2 or defrost: the shortfall comes from the hot tank top'))[i], '', 'middle')
    return svg(1700, 516, b, style='max-height:430px')


# ---------------------------------------------------------------- урок 12
def plant():
    xs, RY, SY = (130, 430, 730, 1030), 330, 256
    b = pipe('M210 %d H1330' % SY, 'gas') + pipe('M70 %d H1090' % RY, 'mid')
    for i, x in enumerate(xs):
        xi, xo = x + 60, x + 180
        b += '<path d="M%d 150 V%d" stroke="%s" stroke-width="26"/>' % (xi, SY + 20, BG) + pipe('M%d %d V140' % (xi, RY), 'mid') + pipe('M%d 140 V%d' % (xo, SY), 'gas') + valve(xi, 200, '#fff', v=True) + valve(xo, 200, '#fff', v=True)
        b += '<path d="M%d 288 l-16 -26 h32 z" fill="#f2a04e" stroke="#0c2140" stroke-width="3"/>' % xi + IC('mars70', x + 120, 78, 230, 150) + pill(x + 120, 150, 'Super №%d' % (i + 1), '#14294a')
    b += pipe('M1430 236 H1570', 'gas') + pipe('M1640 420 V500 H70 V%d' % RY, 'mid') + pipe('M1380 420 V500', 'mid') + tank(1325, 190, 110, 236, 'pl12', ((0, '#5cc8ff'), (1, '#9a5fc0'))) + tx(1380, 316, ('бак', 'tank'), 'nm', 'middle')
    b += '<path d="M1380 190 V160" stroke="#a9c7e6" stroke-width="6"/><circle cx="1380" cy="150" r="13" fill="#0c2140" stroke="#fff" stroke-width="4"/>' + tx(1380, 122, ('повітровідвідник', 'air vent'), '', 'middle')
    b += pump(1500, 236, 24) + tx(1500, 194, ('насос 2', 'pump 2'), '', 'middle') + room(1570, 190, 130, 240) + IC('fc-cas', 1635, 262, 116, 70) + IC('fc-duct', 1635, 336, 116, 60) + tx(1635, 404, ('споживачі', 'terminals'), '', 'middle')
    b += pump(70, 420, 24) + tx(0, 546, ('насос 1 (у M-версії вбудований)', 'pump 1 (built into M versions)')) + '<path d="M210 460 V500" stroke="#a9c7e6" stroke-width="6"/><ellipse cx="210" cy="438" rx="40" ry="26" fill="#d5492f" stroke="#fff" stroke-width="3"/>' + tx(264, 446, ('розширювальний бак', 'expansion tank'))
    b += pill(1200, SY + 40, ('подача', 'supply'), '#1d8fd0') + pill(700, RY + 40, ('зворотна', 'return'), '#8a5fc0') + pill(1090, 542, ('зворотна лінія заходить з протилежного кінця (Тіхельман)', 'the return enters from the opposite end (reverse return)'), '#c97a22')
    return svg(1700, 566, b, style='max-height:440px')


# ---------------------------------------------------------------- урок 13
def fancoils():
    b = room(0, 10, 340, 470, 'style="stroke:#5cc8ff"') + IC('mars70', 170, 180, 280, 230) + tx(170, 372, ('Чилер / тепловий насос', 'Chiller / heat pump'), 'nm', 'middle', font_size='22px') + tx(170, 408, ('вода, а не фреон', 'water, not refrigerant'), '', 'middle')
    b += pipe('M340 90 H1660', 'gas') + pipe('M1660 440 H340', 'mid') + pump(410, 90, 24)
    for i, (im, n) in enumerate((('fc-cas', ('касетний', 'cassette')), ('fc-duct', ('канальний', 'ducted')), ('fc-floor', ('підлоговий', 'floor')), ('fc-wall', ('настінний', 'wall')))):
        x = 640 + i * 290
        b += pipe('M%d 90 V190' % (x - 70), 'gas') + pipe('M%d 340 V440' % (x + 70), 'mid') + dot(x - 70, 90, 8, B) + dot(x + 70, 440, 8, V) + room(x - 132, 156, 264, 226, 'style="fill:#14294a"') + IC(im, x, 230, 220, 120) + air(x - 80, 304, 160, 10) + tx(x, 364, n, 'nm', 'middle')
    b += pill(1060, 34, ('подача: 7 °C влітку · 35–50 °C взимку', 'supply: 7 °C in summer · 35–50 °C in winter'), '#1d8fd0', size=22) + pill(1060, 494, ('зворотна: 12 °C влітку', 'return: 12 °C in summer'), '#8a5fc0', size=22)
    return svg(1700, 520, b, style='max-height:470px')


# ---------------------------------------------------------------- урок 0
def heat_move():
    b = '<path d="M30 190 L300 40 L570 190" fill="none" stroke="#a9c7e6" stroke-width="5" stroke-linejoin="round"/>' + room(60, 190, 480, 330, 'style="fill:#14294a"')
    b += pipe('M440 270 H620 V400', 'gas') + pipe('M650 400 V300 H440', 'liq') + IC('v8wall', 340, 285, 250, 100) + tx(610, 236, ('холодоагент', 'refrigerant'), 'nm', 'middle')
    b += ''.join('<path class="fl warm" d="M%d 470 C %d 440 %d 410 %d 350"/>' % (x, x - 40, x + 40, 270 + i * 60) for i, x in enumerate((130, 200, 270))) + tx(300, 502, ('тепло приміщення', 'room heat'), 'nm', 'middle', fill=O)
    b += IC('ac-split', 660, 440, 260, 180) + ''.join('<path class="fl hot" d="M800 %d q22 -20 44 0 t44 0"/>' % y for y in (390, 430, 470)) + tx(690, 556, ('віддає тепло назовні', 'rejects heat outside'), 'nm', 'middle', fill=R)
    return svg(900, 570, b)


def cycle4():
    b = '<rect x="0" y="0" width="900" height="296" rx="18" fill="rgba(255,111,89,.07)"/><rect x="0" y="304" width="900" height="296" rx="18" fill="rgba(92,200,255,.07)"/>'
    b += tx(24, 40, ('Високий тиск', 'High pressure'), 'nm', fill=R) + tx(24, 584, ('Низький тиск', 'Low pressure'), 'nm', fill=B)
    b += pipe('M760 260 V130 H600', 'hot') + pipe('M300 130 H140 V260', 'liq') + pipe('M140 340 V470 H300', 'gas') + pipe('M600 470 H760 V340', 'gas')
    b += coil(300, 90, 300, 80) + coil(300, 430, 300, 80) + '<path class="fl hot" d="M600 130 H470"/><path class="fl liq" d="M450 130 H300"/><path class="fl gas" d="M300 470 H600"/>'
    b += ''.join('<path class="fl hot" d="M%d 76 q-14 -18 0 -36 t0 -36"/>' % x + '<path class="fl gas" d="M%d 592 q-14 -18 0 -36 t0 -30"/>' % x for x in (370, 450, 530))
    b += '<circle cx="760" cy="300" r="56" fill="#14294a" stroke="#a9c7e6" stroke-width="4"/><g><animateTransform attributeName="transform" type="rotate" from="0 760 300" to="360 760 300" dur="2.4s" repeatCount="indefinite"/><path d="M760 266 V334 M726 300 H794" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g>'
    b += '<circle cx="140" cy="300" r="46" fill="#14294a" stroke="#a9c7e6" stroke-width="4"/>' + valve(140, 300)
    for x, y, n, t, a in ((450, 212, 2, ('Конденсатор', 'Condenser'), 'middle'), (450, 406, 4, ('Випарник', 'Evaporator'), 'middle'), (688, 309, 1, ('Компресор', 'Compressor'), 'end'), (202, 309, 3, ('Дросель (ЕРВ)', 'Expansion valve (EEV)'), 'start')):
        b += tx(x, y, t, 'nm', a)
    return svg(900, 600, b, style='max-height:640px')


def num(x, y, n):
    return '<circle cx="%d" cy="%d" r="22" fill="#ed1d24" stroke="#fff" stroke-width="3"/>' % (x, y) + tx(x, y + 9, str(n), 'nm', 'middle')


def vrf_layout():
    b = ''.join(room(250, 130 + i * 164, 830, 156, 'style="fill:#14294a"') for i in range(3)) + '<path d="M236 122 H1094" stroke="#a9c7e6" stroke-width="7" stroke-linecap="round"/>'
    b += pipe('M330 100 V500', 'liq')
    for i in range(3):
        y = 172 + i * 164
        b += pipe('M330 %d H960' % y, 'liq') + ''.join(pipe('M%d %d V%d' % (x, y, y + 34), 'liq') for x in (520, 740, 960)) + ''.join(dot(x, y, 9, '#ff6f59') for x in (330, 520, 740))
        b += ''.join(IC(('v8cas', 'v8duct', 'v8wall')[(i + k) % 3], x, y + 62, 150, 70) for k, x in enumerate((520, 740, 960)))
        b += '<path class="cm" d="M300 %d H1052 V%d" fill="none" stroke="#5fd6a4" stroke-width="3" stroke-dasharray="4 9"/>' % (y - 24, y + 46) + IC('v8wdc', 1052, y + 66, 40, 50)
    b += '<path d="M300 100 V476" fill="none" stroke="#5fd6a4" stroke-width="3" stroke-dasharray="4 9"/>' + IC('v8pro', 345, 50, 190, 134) + '<path d="M300 420 H200" fill="none" stroke="#5fd6a4" stroke-width="3" stroke-dasharray="4 9"/>' + IC('v8wdc', 170, 420, 78, 90)
    for x, y, n in ((470, 40, 1), (366, 260, 2), (520, 128, 3), (880, 222, 4), (300, 336, 5), (1052, 178, 6), (170, 346, 6)):
        b += num(x, y, n)
    return svg(1100, 630, b)


def idu_inside():
    b = room(150, 110, 580, 320, 'style="fill:#14294a"') + tx(440, 400, ('внутрішній блок', 'indoor unit'), '', 'middle')
    b += ''.join('<path class="fl warm" d="M880 %d H650"/><path class="fl gas" d="M540 %d H20"/>' % (y, y) for y in (220, 270, 320))
    b += pipe('M20 500 H430', 'liq') + pipe('M490 500 H596 V400', 'gas') + pipe('M596 150 V60 H20', 'gas') + coil(560, 140, 74, 260) + '<circle cx="460" cy="500" r="36" fill="#0c2140" stroke="#a9c7e6" stroke-width="4"/>' + valve(460, 500)
    b += fan(330, 270, 66) + '<rect x="180" y="130" width="116" height="54" rx="10" fill="#1d8fd0"/>' + tx(238, 167, 'PCB', 'nm', 'middle') + '<path class="fl" style="stroke:#5fd6a4" d="M296 157 H460 V462"/>'
    b += sens(790, 270, 'T1') + sens(596, 446, '') + sens(597, 270, '') + sens(596, 90, '') + tx(632, 455, 'T2A', 'nm') + tx(644, 280, 'T2', 'nm') + tx(632, 99, 'T2B', 'nm')
    b += tx(10, 196, ('у приміщення', 'to the room')) + tx(200, 482, ('рідина', 'liquid'), '', 'middle') + tx(300, 42, ('газ', 'gas'), '', 'middle') + tx(460, 562, ('ЕРВ', 'EEV'), 'nm', 'middle')
    return svg(900, 570, b)


def four_rooms(kind):
    """cool: лише холод; hp: усі разом змінюють режим; hr: холод і тепло одночасно"""
    b = room(10, 10, 440, 320)
    for i, (x, y) in enumerate(((22, 22), (234, 22), (22, 174), (234, 174))):
        h = kind == 'hr' and i in (1, 2)
        b += '<rect class="room %s" x="%d" y="%d" width="204" height="144" rx="12"/>' % ('sw' if kind == 'hp' else 'heat' if h else 'cool', x, y) + IC(('v8cas', 'v8wall', 'v8duct', 'v8cas')[i], x + 102, y + 48, 130, 64)
        st = 'font-size:34px'
        b += (''.join('<text x="%d" y="%d" class="sl %s" text-anchor="middle" style="%s;fill:#fff">%s</text>' % (x + 102, y + 124, c, st, s) for c, s in (('ic1', '❄'), ('ic2', '☀'))) if kind == 'hp'
              else '<text x="%d" y="%d" class="sl" text-anchor="middle" style="%s;fill:#fff">%s</text>' % (x + 102, y + 124, st, '☀' if h else '❄'))
    if kind == 'hr':
        b += '<path class="fl warm" d="M150 140 C 200 176, 260 176, 310 140"/><path class="fl warm" d="M310 206 C 260 170, 200 170, 150 206"/>'
    return svg(460, 340, b, 'mini')


# ---------------------------------------------------------------- урок 8
def two_systems():
    b = '<path d="M850 0 V600" stroke="rgba(169,199,230,.35)" stroke-width="3" stroke-dasharray="10 10"/>'
    b += tx(400, 34, ('VRF: холодоагент до кожного блока', 'VRF: refrigerant to every unit'), 'nm', 'middle', font_size='32px') + tx(1290, 34, ('Чилер / ТН: вода до фанкойлів', 'Chiller / HP: water to fan coils'), 'nm', 'middle', font_size='32px')
    b += pipe('M170 200 V530 H640', 'liq') + pipe('M170 270 H640', 'liq') + pipe('M170 400 H640', 'liq')
    for i, y in enumerate((270, 400, 530)):
        for k, x in enumerate((400, 640)):
            b += pipe('M%d %d V%d' % (x, y, y + 24), 'liq') + IC(('v8cas', 'v8wall', 'v8duct')[(i + k) % 3], x, y + 54, 180, 76) + (dot(x, y) if k == 0 else '')
        if i < 2:
            b += dot(170, y)
    b += IC('v8pro', 170, 130, 250, 180) + tx(310, 246, ('2 мідні труби, Ø 9,5–28 мм', '2 copper pipes, Ø 9.5–28 mm'), 'nm') + tx(196, 312, ('рефнети', 'branch joints'), '')
    b += pipe('M1120 180 H1250 V530', 'gas') + pipe('M1660 530 V76 H1020 V110', 'mid')
    for i, y in enumerate((290, 410, 530)):
        b += pipe('M1250 %d H1430' % y, 'gas') + pipe('M1560 %d H1660' % y, 'mid') + valve(1340, y) + IC(('fc-cas', 'fc-duct', 'fc-wall')[i], 1495, y, 190, 96)
    b += IC('mars70', 1000, 190, 260, 200) + pump(1190, 180) + tx(1190, 238, ('насос', 'pump'), 'nm', 'middle')
    b += pipe('M900 594 H960', 'gas') + tx(976, 601, ('подача', 'supply')) + pipe('M1130 594 H1190', 'mid') + tx(1206, 601, ('зворотна', 'return')) + valve(1380, 594) + tx(1410, 601, ('клапан фанкойла', 'fan coil valve'))
    return svg(1700, 616, b)


def recup(kind):
    def box(x, y, im, t, c):
        return room(x, y, 220, 150, 'style="fill:%s;stroke:%s"' % c) + (IC(im, x + 110, y + 60, 170, 92) if im else '') + tx(x + 110, y + 134, t, 'nm', 'middle', font_size='22px')
    cold, hot, dark = ('rgba(92,200,255,.16)', '#5cc8ff'), ('rgba(255,111,89,.16)', '#ff6f59'), ('#14294a', '#a9c7e6')
    if kind == 'vrf':
        b = pipe('M220 175 H270', 'hot') + pipe('M490 175 H540', 'hot') + '<path class="fl liq" d="M380 330 V256"/>'
        b += box(0, 100, 'v8cas', ('Ядро: холод', 'Core: cooling'), cold) + box(270, 100, 'v8pro', 'V8 Pro', dark) + box(540, 100, 'v8wall', ('Периметр: тепло', 'Perimeter: heating'), hot)
        b += tx(380, 62, ('тепло ядра йде на периметр', 'core heat goes to the perimeter'), 'nm', 'middle', fill='#5fd6a4') + tx(380, 362, ('електрика компресора', 'compressor power'), '', 'middle')
    else:
        b = pipe('M220 95 H270', 'warm') + '<path class="fl hot" d="M490 95 H560"/>' + pipe('M220 285 H270', 'warm') + pipe('M490 285 H540', 'hot')
        b += box(0, 20, 'fc-cas', ('Ядро: холод', 'Core: cooling'), cold) + box(270, 20, 'mars70', ('Чилер Mars', 'Mars chiller'), dark)
        b += ''.join('<path class="fl hot" d="M580 %d q20 -14 40 0 t40 0 t40 0"/>' % y for y in (70, 95, 120)) + tx(646, 162, ('тепло на вулицю', 'heat to outdoors'), 'nm', 'middle', fill=R, font_size='22px')
        fl = lambda x, y: '<path d="M%d %d c30 34 36 50 36 66 a36 36 0 0 1 -72 0 c0 -20 14 -26 18 -44 c8 6 12 12 14 20 c6 -12 8 -24 4 -42 z" fill="#f2a04e"/>' % (x, y)
        b += box(0, 210, '', ('Газ', 'Gas'), ('rgba(242,160,78,.16)', '#f2a04e')) + fl(110, 222) + box(270, 210, '', ('Котел', 'Boiler'), dark) + '<rect x="340" y="222" width="80" height="92" rx="10" fill="#e8f1fa"/><rect x="352" y="234" width="56" height="20" rx="4" fill="#a9c7e6"/><circle cx="380" cy="284" r="14" fill="#f2a04e"/>' + box(540, 210, 'fc-floor', ('Периметр: тепло', 'Perimeter: heating'), hot)
    return svg(760, 376, b)
