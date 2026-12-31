"""Анімовані схеми двотрубної рекуперації Midea V8 HR для уроку 15 (викликаються через TECH(..., fn=...)).

Контур намальовано за схемами потоків Service Manual V8 Heat Recovery 60Hz (розд. 3, 6 Ton) спрощено: без масловідділювача,
сервісних клапанів і охолодження плати керування. Кольори: гарячий газ — червоний, рідина — помаранчевий,
пара низького тиску — синій; двофазна суміш — точки двох кольорів у фіолетовій трубі.
"""
from look import IC, coil, dot, pill, pipe, svg, tx
from tech import B, O, R, V, dyn, f, room

DK = '#0c2140'


def halo(d, w=26):
    return '<path d="%s" stroke="%s" stroke-width="%d" fill="none"/>' % (d, DK, w)


def tp(d, hp=True):
    """двофазна суміш: через одну точки пари (червоні або сині) і рідини (помаранчеві)"""
    c = 'hot' if hp else 'gas'
    return '<path class="tb mid" d="%s"/><path class="fl %s" d="%s"/><path class="fl liq f2" d="%s"/>' % (d, c, d, d)


def seg(d, c, h=False):
    """c: hot liq gas mid(пара після впорскування) tph tpl; порожньо — без потоку"""
    b = halo(d) if h else ''
    if not c:
        return b + '<path class="tb off" d="%s"/>' % d
    if c in ('tph', 'tpl'):
        return b + f('a', tp(d, c == 'tph'))
    return b + f('a', pipe(d, c))


def val(x, y, on=True, v=False, k=1.0):
    """електронний розширювальний клапан (коло з хрестом, як у Midea)"""
    c = O if on else '#54708f'
    r = 17 * k
    a = r * .7
    return '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="4"/><path d="M%.1f %.1f L%.1f %.1f M%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width="3.5"/>' % (
        x, y, r, DK, c, x - a, y - a, x + a, y + a, x - a, y + a, x + a, y - a, c)


def chk(x, y, ang, on=True):
    """зворотний клапан: трикутник показує дозволений напрямок"""
    return '<g transform="translate(%s %s) rotate(%s)"><path d="M-13 -14 L13 0 L-13 14 Z" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/><path d="M14 -15 V15" stroke="%s" stroke-width="5"/></g>' % (
        x, y, ang, '#fff' if on else '#33475f', DK, '#fff' if on else '#54708f')


def lab(x, y, t, a='middle', c=None, s=17):
    k = dict(font_size='%dpx' % s)
    if c:
        k['fill'] = c
    return tx(x, y, t, '', a, **k)


def box(x, y, w, h, c='#a9c7e6', fill='#14294a', r=12):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="3"/>' % (x, y, w, h, r, fill, c)


def num(k, x, y):
    return '<g class="kp st15" data-k="%d"><circle cx="%s" cy="%s" r="17" class="bd"/><text x="%s" y="%s" text-anchor="middle" class="bt">%d</text></g>' % (k, x, y, x, y + 7, k)


def comp(x, y, r=46):
    return '<circle cx="%d" cy="%d" r="%d" fill="#14294a" stroke="#a9c7e6" stroke-width="4"/><g data-g="rot"><path d="M%d %d v%d M%d %d h%d" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>' % (
        x, y, r, x, y - r * .55, r * 1.1, x - r * .55, y, r * 1.1)


JSC = "F('a',1);var g=$('[data-g=rot]');if(g)g.setAttribute('transform','rotate('+(t*220%360).toFixed(1)+' '+g.dataset.c+')');Q('.kp').forEach(function(e){e.classList.toggle('on',+e.dataset.k===p+1)})"

PHASE = {'hot': (R, ('гарячий газ', 'hot gas')), 'liq': ('#d9822b', ('рідина', 'liquid')), 'gas': ('#1d8fd0', ('пара', 'vapour')),
         'tph': ('#8e4fb8', ('газ + рідина', 'gas + liquid')), 'tpl': ('#8e4fb8', ('пара + рідина', 'vapour + liquid')), 'liqr': ('#d9822b', ('рідина', 'liquid'))}


# ================================================================ повний контур
def circuit(mode, idu, badges, still=2):
    """mode: c mc h mh; idu: рядок з c/h/s (холод, тепло, очікування); badges: [(етап, x, y)]"""
    heat = mode in ('h', 'mh')
    mix = mode in ('mc', 'mh')
    anyh, anyc = 'h' in idu, 'c' in idu
    b = '<rect class="room" x="6" y="8" width="744" height="558" rx="18"/><rect class="room" x="880" y="8" width="540" height="558" rx="18"/>'
    # ---- зовнішній блок
    gas_top = mix                                   # EEVE відкритий
    vp = 'gas' if heat else 'hot'
    # газовий бік теплообмінника <-> 4-ходовий клапан
    b += seg('M190 160 H112 V270' if heat else 'M112 270 V160 H190', vp)
    # байпас EEVE
    if mode == 'mc':
        b += seg('M150 160 V40 H580 V125', 'hot')
    elif mode == 'mh':
        b += seg('M580 125 V40 H150 V160', 'gas')
    else:
        b += seg('M150 150 V40 H580 V125', '')
    # рідинний бік: теплообмінник, EEVA/B, PHE, сепаратор L/S
    liq = 'M580 195 V235 H470 V160 H456' if heat else 'M420 160 H470 V235 H580 V195'
    b += seg(liq, 'liq') + (seg('M430 160 H420', 'tpl') if heat else '')
    # впорскування пари
    inj = mode == 'h'
    b += (seg('M470 235 V276', 'liq') if inj else '') + seg('M470 304 V318 H512 V222 H542 V545 H90 V508' if inj else 'M470 250 V318 H512 V222 H542 V545 H90 V508', 'mid' if inj else '')
    # лінія «4-ходовий — міст клапанів»
    ln = 'M160 300 H200 V345 H630' if heat else 'M630 345 H200 V300 H160'
    b += seg(ln, 'hot' if heat else 'gas', True)
    # всмоктування і нагнітання
    b += seg('M134 330 V392 H300 V420', 'gas') + seg('M260 470 H138', 'gas') + seg('M90 414 V330', 'hot')
    # L/S <-> міст
    ls = 'tpl' if mode == 'mh' else 'liq'
    b += seg('M630 160 H598' if heat else 'M598 160 H630', ls if heat else ('tph' if mode == 'mc' else 'liq'))
    hp = 'hot' if heat else ('tph' if mode == 'mc' else 'liq')
    lp = 'gas' if not heat else ('tpl' if mode == 'mh' else 'liq')
    # міст зворотних клапанів
    X1, X2, Y1, Y2 = 630, 714, 160, 345
    dn, up = 'M%d %d L%d %d' % (X1, Y2, X2, Y1), 'M%d %d L%d %d' % (X2, Y2, X1, Y1)
    b += (seg('M%d %d H%d' % (X1, Y1, X2), '') + seg('M%d %d H%d' % (X2, Y2, X1), '') + seg(up, lp) + seg(dn, hp, True) if heat
          else seg(up, '') + seg(dn, '') + seg('M%d %d H%d' % (X1, Y1, X2), hp) + seg('M%d %d H%d' % (X2, Y2, X1), lp))
    b += chk(672, Y1, 0, not heat) + chk(672, Y2, 180, not heat) + chk(655, 290, -65, heat) + chk(655, 215, -115, heat)
    # апарати ЗБ
    b += coil(190, 115, 230, 90) + val(442, 160)
    b += lab(305, 232, ('теплообмінник: ', 'heat exchanger: ')) + tx(305, 262, ('випарник', 'evaporator') if heat else ('конденсатор', 'condenser'), 'nm', 'middle', fill=B if heat else R)
    b += lab(430, 134, 'EEVA/B', 'start') + val(365, 40, mix) + lab(365, 82, 'EEVE')
    b += box(492, 208, 70, 54) + lab(527, 241, 'PHE', 'middle') + val(470, 290, inj, k=.85) + lab(448, 296, 'EEVC', 'end')
    b += box(560, 122, 40, 76, r=18) + lab(536, 158, 'L/S', 'middle')
    b += box(60, 268, 104, 64) + lab(112, 306, ('4-ход.', '4-way'), c='#fff', s=20)
    b += comp(90, 460).replace('data-g="rot"', 'data-g="rot" data-c="90 460"') + lab(150, 526, ('компресор', 'compressor'), 'start')
    b += box(260, 418, 80, 104, r=22) + lab(354, 476, ('відділювач', 'accumulator'), 'start') + (lab(354, 498, ('рідини', ''), 'start'))
    b += tx(738, 516, ('Зовнішній блок', 'Outdoor unit'), 'nm', 'end')
    # ---- дві труби
    b += seg('M%d %d H955' % (X2, Y1), hp) + seg('M900 530 H815 V345 H%d' % X2, lp) + seg('M1150 530 H%d' % (900 if anyc else 918), 'gas' if anyc else '')
    for y, n, k in ((160, ('Труба ВТ', 'HP pipe'), hp), (345, ('Труба НТ', 'LP pipe'), lp)):
        c, t = PHASE[k]
        b += tx(815, y - 58, n, 'nm', 'middle') + pill(815, y - 34, t, c, w=128, size=15)
    # ---- головний MS
    top, bot = hp in ('hot', 'tph'), hp in ('liq', 'tph')
    b += seg('M975 125 V38 H1090', 'hot' if top else '')
    b += seg('M975 195 V345', 'liq' if bot else '')
    b += seg('M975 345 V470', 'liq')
    # EEV2/EEV3: до клапана рідина; після нього в охолодженні суміш, що докипає в PHE B і PHE A до пари
    low = 'liq' if mode == 'h' else 'tpl'
    b += seg('M975 470 V505 H930 V480', 'liq') + seg('M930 446 V246', low) + seg('M930 228 V212 H900 V530', low if heat else 'gas')
    ys = (85, 235, 385)
    # стояки
    def riser(x, y0, ys_, c, inv=False):
        yy = [y for y in ys_]
        if not yy:
            return ''
        far = max(yy, key=lambda y: abs(y - y0))
        return seg('M%d %d V%d' % ((x, far, y0) if inv else (x, y0, far)), c)
    hs = [y for y, m in zip(ys, idu) if m == 'h']
    cs = [y for y, m in zip(ys, idu) if m == 'c']
    b += '<path class="tb off" d="M1090 38 V323"/><path class="tb off" d="M1150 62 V530"/><path class="tb off" d="M1210 108 V408"/><path class="tb off" d="M1270 132 V470"/>'
    b += riser(1090, 38, [y - 47 for y in hs], 'hot') + riser(1150, 530, [y - 23 for y in cs], 'gas', True)
    if hs:
        b += seg('M1210 345 H975', 'liq', True) + riser(1210, 345, [y + 23 for y in hs if y + 23 < 345], 'liq', True) + riser(1210, 345, [y + 23 for y in hs if y + 23 > 345], 'liq', True)
    else:
        b += seg('M1210 345 H990', '', True)
    if cs:
        b += seg('M975 470 H1270', 'liq', True) + riser(1270, 470, [y + 47 for y in cs], 'liq')
    else:
        b += seg('M990 470 H1270', '', True)
    # порти
    for i, (y, m) in enumerate(zip(ys, idu)):
        h, c = m == 'h', m == 'c'
        g1, g2, l1, l2 = y - 47, y - 23, y + 23, y + 47
        gy, ly = y - 35, y + 35
        b += seg('M1090 %d H1330 L1350 %d' % (g1, gy), 'hot' if h else '', True) + seg('M1350 %d L1330 %d H1150' % (gy, g2), 'gas' if c else '', True)
        b += seg('M1322 %d L1302 %d H1210' % (ly, l1), 'liq' if h else '', True) + seg('M1270 %d H1302 L1322 %d' % (l2, ly), 'liq' if c else '', i < 2)
        b += seg('M1350 %d H1454' % gy if h else 'M1454 %d H1350' % gy, 'hot' if h else 'gas' if c else '')
        b += (seg('M1454 %d H1322' % ly, 'liq') if h else seg('M1322 %d H1454' % ly, 'liq') if c else seg('M1322 %d H1454' % ly, ''))
        for x, yy, on, cc in ((1090, g1, h, R), (1150, g2, c, B), (1210, l1, h, O), (1270, l2, c, O)):
            b += dot(x, yy, 7, cc if on else '#54708f')
        b += '<circle cx="1350" cy="%d" r="15" fill="%s" stroke="%s" stroke-width="4"/>' % (gy, DK, R if h else B if c else '#54708f') + val(1378, ly, m != 's', k=.88)
        b += room(1452, y - 68, 242, 136, 'style="fill:%s;stroke:%s"' % (('rgba(255,111,89,.16)', 'rgba(255,111,89,.6)') if h else ('rgba(92,200,255,.14)', 'rgba(92,200,255,.55)') if c else ('rgba(169,199,230,.06)', 'rgba(169,199,230,.35)')))
        b += IC(('v8cas', 'v8wall', 'v8duct')[i], 1573, y - 12, 170, 74) + tx(1573, y + 54, ('Обігрів', 'Heating') if h else ('Охолодження', 'Cooling') if c else ('Очікування', 'Standby'), 'nm', 'middle', fill=R if h else B if c else '#a9c7e6')
    b += lab(1350, 96, 'D') + lab(1408, 152, 'C')
    # апарати MS
    b += box(955, 122, 40, 76, r=18) + lab(1004, 168, 'L/S', 'start')
    b += box(914, 228, 78, 36) + lab(1002, 253, 'PHE A', 'start') + val(975, 304, bot) + lab(1000, 311, 'EEV1', 'start')
    b += box(914, 384, 78, 36) + lab(1002, 409, 'PHE B', 'start') + val(930, 462) + lab(990, 508, 'EEV3' if heat else 'EEV2', 'start')
    b += dot(975, 345, 7, O) + dot(900, 530, 7, O if mode == 'h' else B) + tx(1408, 552, ('Головний MS', 'Main MS box'), 'nm', 'end')
    b += ''.join(num(*z) for z in badges)
    return None, None, b, JSC, 6 * len(badges), still


# ================================================================ цикл у координатах p-h
def ph(dome, cyc, k):
    """dome: [(P, h', h'')], cyc: точки 1-4 (P, h), k: межі фаз і співвідношення густин; тиск у логарифмічній шкалі"""
    import math
    px = lambda h: 90 + (h - 150) * 2.25
    py = lambda P: 520 - math.log(P / .35) / math.log(6 / .35) * 480
    b = room(0, 0, 1010, 566)
    lq = ' L'.join('%.1f %.1f' % (px(a), py(P)) for P, a, _ in dome)
    vp = ' L'.join('%.1f %.1f' % (px(c), py(P)) for P, _, c in reversed(dome))
    b += '<path d="M%s L%s Z" fill="rgba(142,79,184,.22)" stroke="#c79bea" stroke-width="4" stroke-linejoin="round"/>' % (lq, vp)
    b += '<path d="M60 20 V530 H990" fill="none" stroke="rgba(169,199,230,.6)" stroke-width="3"/>' + tx(76, 36, ('тиск p', 'pressure p')) + tx(984, 556, ('ентальпія h, кДж/кг', 'enthalpy h, kJ/kg'), '', 'end')
    p1, p2, p3, p4 = [(px(h), py(P)) for P, h in cyc]
    s = lambda a, c, col: '<path d="M%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width="9" stroke-linecap="round"/>' % (a + c + (col,))
    b += s(p1, p2, R) + s(p2, p3, O) + s(p3, p4, V) + s(p4, p1, B)
    b += tx(118, p2[1] + 60, ('рідина', 'liquid'), 'nm', fill=O) + tx(990, 450, ('пара', 'vapour'), 'nm', 'end', fill=B) + tx(560, p2[1] + 105, ('двофазна зона', 'two-phase zone'), 'nm', 'middle', fill=V)
    for (x, y), n, dx, dy in ((p1, 1, 34, 24), (p2, 2, 36, -8), (p3, 3, -36, -14), (p4, 4, -36, 26)):
        b += dot(x, y, 10, '#fff') + tx(x + dx, y + dy, str(n), 'nm', 'middle')
    b += '<circle data-o="mk" r="15" fill="#ed1d24" stroke="#fff" stroke-width="5"/>'
    # труба: частка пари за масою і об'ємом
    b += room(1040, 0, 660, 566) + tx(1070, 46, ('Що зараз у трубі', 'What is in the pipe now'), 'nm')
    b += '<rect x="1070" y="74" width="600" height="150" rx="75" fill="#0c2140" stroke="#a9c7e6" stroke-width="5"/>'
    b += '<clipPath id="ph15"><rect x="1076" y="80" width="588" height="138" rx="69"/></clipPath><g clip-path="url(#ph15)"><rect x="1076" y="80" width="588" height="138" fill="rgba(92,200,255,.35)"/><rect data-g="lq" x="1076" y="150" width="588" height="138" fill="#f2a04e"/></g>'
    b += tx(1070, 290, ('Частка пари за масою, x', 'Vapour share by mass, x')) + dyn(1670, 292, 'x', 'big', 'end') + '<rect x="1070" y="308" width="600" height="16" rx="8" fill="rgba(169,199,230,.18)"/><rect data-b="x" x="1070" y="308" width="600" height="16" rx="8" fill="%s"/>' % V
    b += tx(1070, 386, ('Частка пари за об’ємом', 'Vapour share by volume')) + dyn(1670, 388, 'v', 'big', 'end') + '<rect x="1070" y="404" width="600" height="16" rx="8" fill="rgba(169,199,230,.18)"/><rect data-b="v" x="1070" y="404" width="600" height="16" rx="8" fill="%s"/>' % B
    b += dyn(1370, 490, 's', 'nm', 'middle') + dyn(1370, 526, 's2', '', 'middle')
    pts = '[' + ','.join('[%.1f,%.1f]' % q for q in (p1, p2, p3, p4, p1)) + ']'
    js = '''var P4=%s,a=P4[p],z=P4[p+1],X0=a[0]+(z[0]-a[0])*u,Y0=a[1]+(z[1]-a[1])*u,m=$('[data-o=mk]');m.setAttribute('cx',X0);m.setAttribute('cy',Y0);
var h=150+(X0-90)/2.25,xh=(h-%.1f)/%.1f,xl=(h-%.1f)/%.1f,x=p===0?1:p===1?xh:p===2?%.4f*u:xl,rr=p===1?%.5f:p===2?%.5f+(%.5f-%.5f)*u:%.5f;
var q=Math.max(0,Math.min(1,x)),v=q<=0?0:1/(1+(1-q)/q*rr);X('x',Math.round(q*100)+' %%');X('v',Math.round(v*100)+' %%');W('x',q);W('v',v);
$('[data-g=lq]').setAttribute('y',(218-138*(1-v)).toFixed(1));
X('s',p===0?L('стиснення пари','vapour compression'):p===2?L('клапан: частина рідини закипає','valve: part of the liquid flashes'):q>=1?(p===1?L('охолодження гарячого газу','hot gas cools down'):L('пара перегрівається','vapour is superheated')):q<=0?L('рідина переохолоджується','liquid is subcooled'):p===1?L('газ стає рідиною, тепло йде в кімнату','gas turns to liquid, heat goes to the room'):L('рідина кипить і забирає тепло','liquid boils and takes heat'));
X('s2',q>0&&q<1?L('двофазна суміш','two-phase mixture'):L('одна фаза','single phase'))'''
    js = js % (pts, k['Hl'], k['Hv'] - k['Hl'], k['Ll'], k['Lv'] - k['Ll'], k['xf'], k['rh'], k['rh'], k['rl'], k['rh'], k['rl'])
    return None, None, b, js, 28, 12


# ================================================================ сепаратор L/S
def separator():
    b = room(0, 0, 1700, 566)
    b += seg('M60 290 H560', 'tph') + seg('M700 130 V60 H1430', 'hot') + seg('M700 450 V510 H1430', 'liq')
    b += '<rect x="570" y="100" width="260" height="370" rx="120" fill="#14294a" stroke="#a9c7e6" stroke-width="6"/><clipPath id="sep15"><rect x="576" y="106" width="248" height="358" rx="116"/></clipPath>'
    b += '<g clip-path="url(#sep15)"><rect x="576" y="340" width="248" height="130" fill="rgba(242,160,78,.55)"/><path d="M576 340 H824" stroke="#f2a04e" stroke-width="4"/></g>'
    b += '<g class="up15">' + ''.join('<circle cx="%d" cy="330" r="7" fill="#ff6f59" style="animation-delay:-%.2fs"/>' % (620 + (i * 47) % 170, i * .27) for i in range(9)) + '</g>'
    b += '<g class="dn15">' + ''.join('<circle cx="%d" cy="210" r="7" fill="#f2a04e" style="animation-delay:-%.2fs"/>' % (630 + (i * 61) % 150, i * .31) for i in range(6)) + '</g>'
    b += tx(60, 236, ('Суміш газу й рідини', 'Gas and liquid mixture'), 'nm') + tx(60, 340, ('з труби високого тиску', 'from the HP pipe')) + tx(700, 425, 'L/S', 'big', 'middle')
    b += tx(870, 110, ('Газ легший: іде вгору, до обігріву', 'Gas is lighter: goes up, to heating'), 'nm', fill=R)
    b += tx(870, 470, ('Рідина важча: іде вниз, до охолодження', 'Liquid is heavier: goes down, to cooling'), 'nm', fill=O)
    b += IC('v8cas', 1560, 78, 260, 120) + IC('v8duct', 1560, 500, 260, 90) + tx(870, 290, ('Швидкість потоку в корпусі падає,', 'The flow slows down in the shell,')) + tx(870, 318, ('і фази розділяє сила тяжіння', 'and gravity separates the phases'))
    b += num(1, 320, 290) + num(2, 860, 60) + num(3, 860, 510) + num(4, 790, 150)
    cards = [(None, ('Вхід', 'Inlet'), ('двофазний потік', 'two-phase flow'), V, ('однією трубою разом ідуть газ і рідина', 'gas and liquid travel together in one pipe')),
             (None, ('Верх', 'Top'), ('газ', 'gas'), R, ('у газову лінію портів, які гріють', 'to the gas line of the heating ports')),
             (None, ('Низ', 'Bottom'), ('рідина', 'liquid'), O, ('через PHE A і EEV1 до портів, які холодять', 'via PHE A and EEV1 to the cooling ports')),
             (None, ('У зовнішньому блоці', 'In the outdoor unit'), ('змішує або ділить', 'mixes or splits'), B, ('переважно охолодження: змішує газ і рідину; переважно обігрів: ділить потік із труби НТ', 'mainly cooling: mixes gas and liquid; mainly heating: splits the LP pipe flow'))]
    return cards, ('Сепаратор L/S є і в головному MS-блоці, і в зовнішньому блоці. Service Manual V8 HR, розд. 1.5 і 3.', 'There is an L/S separator both in the main MS box and in the outdoor unit. V8 HR Service Manual, ch. 1.5 and 3.'), b, JSC, 24, 2


# ================================================================ міст зворотних клапанів
def bridge():
    b = ''
    for k, (x0, t) in enumerate((((0, ('Охолодження і переважно охолодження', 'Cooling and mainly cooling'))), ((870, ('Обігрів і переважно обігрів', 'Heating and mainly heating'))))):
        heat = k == 1
        X1, X2, Y1, Y2 = x0 + 300, x0 + 520, 180, 420
        g = room(x0, 0, 830, 566) + tx(x0 + 30, 46, t, 'nm', fill=R if heat else B)
        hp, lp = ('hot', 'liq') if heat else ('liq', 'gas')
        g += (seg('M%d %d H%d' % (X1, Y1, X2), '') + seg('M%d %d H%d' % (X1, Y2, X2), '') + seg('M%d %d L%d %d' % (X2, Y2, X1, Y1), lp) + seg('M%d %d L%d %d' % (X1, Y2, X2, Y1), hp, True) if heat else
              seg('M%d %d L%d %d' % (X2, Y2, X1, Y1), '') + seg('M%d %d L%d %d' % (X1, Y2, X2, Y1), '') + seg('M%d %d H%d' % (X1, Y1, X2), hp) + seg('M%d %d H%d' % (X2, Y2, X1), lp))
        g += seg('M%d %d H%d' % ((X1, Y1, x0 + 175) if heat else (x0 + 175, Y1, X1)), lp if heat else hp) + seg('M%d %d H%d' % ((x0 + 175, Y2, X1) if heat else (X1, Y2, x0 + 175)), hp if heat else lp)
        g += seg('M%d %d H%d' % (X2, Y1, x0 + 800), hp) + seg('M%d %d H%d' % (x0 + 800, Y2, X2), lp)
        g += chk(x0 + 410, Y1, 0, not heat) + chk(x0 + 410, Y2, 180, not heat) + chk(x0 + 355, 360, -47, heat) + chk(x0 + 355, 240, -133, heat)
        g += box(x0 + 30, Y1 - 45, 150, 90) + tx(x0 + 105, Y1 - 4, ('Теплообм.', 'Heat exch.'), '', 'middle', fill='#fff') + tx(x0 + 105, Y1 + 24, ('рідинний бік', 'liquid side'), '', 'middle', font_size='17px')
        g += box(x0 + 30, Y2 - 45, 150, 90) + tx(x0 + 105, Y2 - 4, ('4-ходовий', '4-way'), '', 'middle', fill='#fff') + tx(x0 + 105, Y2 + 24, ('клапан', 'valve'), '', 'middle', font_size='17px')
        ph = (('гарячий газ', 'hot gas'), ('рідина або пара + рідина', 'liquid or vapour + liquid')) if heat else (('рідина або газ + рідина', 'liquid or gas + liquid'), ('пара', 'vapour'))
        g += tx(x0 + 800, Y1 - 62, ('Труба ВТ: завжди до MS', 'HP pipe: always to the MS'), 'nm', 'end') + tx(x0 + 800, Y1 - 30, ph[0], '', 'end', fill=PHASE[hp][0] if hp != 'liq' else O)
        g += tx(x0 + 800, Y2 + 52, ('Труба НТ: завжди назад', 'LP pipe: always back'), 'nm', 'end') + tx(x0 + 800, Y2 + 84, ph[1], '', 'end', fill=B if lp == 'gas' else O)
        b += '<g data-o="s%d">%s</g>' % (k, g)
    cards = [(None, ('Зовнішній блок холодить', 'The outdoor unit cools'), ('відкриті прямі клапани', 'straight valves open'), B, ('рідина (або газ + рідина) виходить у трубу ВТ, пара повертається трубою НТ', 'liquid (or gas + liquid) leaves by the HP pipe, vapour returns by the LP pipe')),
             (None, ('Зовнішній блок гріє', 'The outdoor unit heats'), ('відкриті перехресні клапани', 'crossed valves open'), R, ('гарячий газ виходить у ту саму трубу ВТ, рідина (або пара + рідина) повертається трубою НТ', 'hot gas leaves by the same HP pipe, liquid (or vapour + liquid) returns by the LP pipe'))]
    js = "F('a',1);A('s0',p===0?1:.35);A('s1',p===1?1:.35);if(/static/.test(location.search)){A('s0',1);A('s1',1)}"
    return cards, ('Чотири зворотні клапани працюють від різниці тисків, без електрики. Service Manual V8 HR, розд. 3.', 'Four check valves work from the pressure difference, without electricity. V8 HR Service Manual, ch. 3.'), b, js, 20, 1


# ================================================================ порт MS-блока в трьох станах
def port():
    b = ''
    for k, (m, t) in enumerate((('h', ('Порт гріє', 'Port heats')), ('c', ('Порт холодить', 'Port cools')), ('s', ('Порт чекає (охолодження)', 'Port waits (cooling)')))):
        x0, h, c = k * 573, m == 'h', m == 'c'
        col = R if h else B if c else '#a9c7e6'
        g = room(x0, 0, 554, 566) + tx(x0 + 24, 42, t, 'nm', fill=col)
        L = [(x0 + 40, ('газ ВТ', 'HP gas'), 'hot', h, R, 90), (x0 + 95, ('пара НТ', 'LP vapour'), 'gas', c, B, 150), (x0 + 150, ('конденсат', 'condensate'), 'liq', h, O, 300), (x0 + 205, ('рідина', 'liquid'), 'liq', c, O, 360)]
        for x, n, cl, on, cc, y in L:
            g += (seg('M%d 545 V70' % x, cl) if on else '<path class="tb off" d="M%d 545 V70"/>' % x)
        gx, lx = x0 + 290, x0 + 270
        g += seg('M%d 90 H%d L%d 120' % (x0 + 40, gx - 25, gx), 'hot' if h else '', True) + seg('M%d 120 L%d 150 H%d' % (gx, gx - 25, x0 + 95), 'gas' if c else '', True)
        g += seg('M%d 330 L%d 300 H%d' % (lx, lx - 25, x0 + 150), 'liq' if h else '', True) + seg('M%d 360 H%d L%d 330' % (x0 + 205, lx - 25, lx), 'liq' if c else '', False)
        g += seg('M%d 120 H%d' % (gx, x0 + 470) if h else 'M%d 120 H%d' % (x0 + 470, gx), 'hot' if h else 'gas' if c else '')
        g += seg('M%d 330 H%d' % (x0 + 470, lx), 'liq') if h else (seg('M%d 330 H%d' % (lx, x0 + 470), 'liq') if c else seg('M%d 330 H%d' % (lx, x0 + 470), ''))
        for x, n, cl, on, cc, y in L:
            g += dot(x, y, 9, cc if on else '#54708f')
        g += '<circle cx="%d" cy="120" r="24" fill="%s" stroke="%s" stroke-width="5"/>' % (gx, DK, col) + tx(gx, 78, 'EEVn-D', '', 'middle', fill='#fff') + val(x0 + 345, 330, m != 's', k=1.35) + tx(x0 + 345, 292, 'EEVn-C', '', 'middle', fill='#fff')
        g += chk(x0 + 216, 300, 180, h) + chk(x0 + 232, 360, 0, c)
        g += box(x0 + 440, 80, 96, 290, col, '#14294a', 16) + IC(('v8cas', 'v8wall', 'v8duct')[k], x0 + 488, 225, 86, 70) + tx(x0 + 488, 120, ('ВБ', 'IDU'), 'nm', 'middle')
        for i, (x, n, cl, on, cc, y) in enumerate(L):
            g += dot(x0 + 262, 414 + i * 36, 9, cc if on else '#54708f') + tx(x0 + 282, 421 + i * 36, n, '', fill='#fff' if on else '#7f9cc0')
        b += '<g data-o="q%d">%s</g>' % (k, g)
    cards = [(None, ('Обігрів', 'Heating'), ('EEVn-D на газ ВТ', 'EEVn-D to HP gas'), R, ('EEVn-C і байпас випускають конденсат у лінію конденсату', 'EEVn-C and its bypass let the condensate out to the condensate line')),
             (None, ('Охолодження', 'Cooling'), ('EEVn-D на пару НТ', 'EEVn-D to LP vapour'), B, ('EEVn-C відкритий, рідина йде до ВБ; тиск знижує ЕРВ у самому ВБ', 'EEVn-C is open, liquid goes to the IDU; the EEV inside the IDU drops the pressure')),
             (None, ('Очікування', 'Standby'), ('клапан ВБ закритий', 'IDU valve closed'), '#a9c7e6', ('ЕРВ самого ВБ: в охолодженні 0 імпульсів, в обігріві 56 або 72, тому газ трохи тече', 'EEV inside the IDU: 0 pulses in cooling, 56 or 72 in heating, so a little gas flows'))]
    js = "F('a',1);var z=/static/.test(location.search);for(var i=0;i<3;i++)A('q'+i,z||p===i?1:.4)"
    return cards, ('n — номер порту, 0…15. На схемі MS-блока ці клапани підписані EEVD-n і EEVC-n. Service Manual V8 HR, розд. 1.5 і 3.', 'n is the port number, 0…15. The MS box diagram labels these valves EEVD-n and EEVC-n. V8 HR Service Manual, ch. 1.5 and 3.'), b, js, 21, 1


# ================================================================ впорскування пари: відбір рідини після PHE, як у контурі V8 HR
def injection():
    b = seg('M220 236 V80 H430', 'hot') + seg('M430 80 H880', 'hot') + seg('M880 80 H1010 V200', 'liq') + seg('M1010 200 V480 H868', 'liq')
    b += seg('M832 480 H760', 'tpl') + seg('M760 480 H400', 'tpl') + seg('M400 480 H220 V364', 'gas')
    b += seg('M1010 420 H1120 V395', 'liq') + seg('M1120 362 V150 H1215 V552 H100 V300 H156', 'mid')
    k = lambda n, g: '<g class="kp" data-k="%d">%s</g>' % (n, g)
    nn = lambda n, x, y, t: '<circle cx="%d" cy="%d" r="19" class="bd"/><text x="%d" y="%d" text-anchor="middle" class="bt">%d</text>' % (x, y, x, y + 8, n) + tx(x + 28, y + 8, t, 'nm')
    b += k(1, '<circle class="sh" cx="220" cy="300" r="64"/><g data-g="rot" data-c="220 300"><path d="M220 262 V338 M182 300 H258" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g>' + nn(1, 310, 270, ('Компресор', 'Compressor'))) + tx(1198, 530, ('пара на впорскування', 'injection vapour'), '', 'end')
    b += k(2, '<rect class="sh" x="430" y="30" width="450" height="100" rx="16" fill-opacity=".55"/>' + nn(2, 450, 164, ('ВБ: конденсація', 'IDUs: condensation'))) + tx(765, 172, ('через MS і EEV3', 'via the MS and EEV3'))
    b += k(3, '<rect class="sh" x="960" y="200" width="210" height="150" rx="16" fill-opacity=".55"/>' + nn(3, 640, 270, ('PHE: теплообмінник', 'PHE: heat exchanger'))) + val(1120, 378) + tx(1094, 386, 'EEVC', 'nm', 'end') + dot(1010, 420, 9, O)
    b += k(4, '<circle class="sh" cx="850" cy="480" r="34"/>' + nn(4, 830, 420, ('EEVA/B', 'EEVA/B'))) + val(850, 480)
    b += k(5, '<rect class="sh" x="400" y="430" width="360" height="100" rx="16" fill-opacity=".55"/>' + nn(5, 420, 402, ('Випарник ЗБ', 'ODU evaporator')))
    b += IC('v8hr', 1505, 130, 300, 250) + tx(1505, 300, ('ЗБ V8 Hyper Heat HR', 'V8 Hyper Heat HR ODU'), 'nm', 'middle')
    for i, (c, t) in enumerate([(R, ('гарячий газ', 'hot gas')), (O, ('рідина', 'liquid')), (V, ('пара проміжного тиску', 'intermediate-pressure vapour')), (B, ('низький тиск', 'low pressure'))]):
        b += dot(1362, 350 + i * 36, 8, c) + tx(1384, 357 + i * 36, t)
    cards = [('', ('Компресор', 'Compressor'), ('2 входи', '2 inlets'), R, ('всмоктування і впорскування', 'suction and injection')),
             ('', ('ВБ через MS', 'IDUs via the MS'), ('тепло в кімнати', 'heat to the rooms'), R, ('рідина вертається трубою НТ', 'liquid returns by the LP pipe')),
             ('', ('PHE і EEVC', 'PHE and EEVC'), ('рідину відбирають після PHE', 'liquid is tapped after the PHE'), V, ('вона кипить і охолоджує решту', 'it boils and cools the rest')),
             ('', ('EEVA/B', 'EEVA/B'), ('низький тиск', 'low pressure'), B, ('рідина входить холоднішою', 'liquid enters colder')),
             ('', ('Випарник', 'Evaporator'), ('до −30 °C', 'down to −30 °C'), B, ('тепло з вулиці', 'heat from outdoors'))]
    return cards, None, b, JSC, 30, 13


# ================================================================ рівні тиску в двох трубах за режимами (якісно) і де його знижують
def pressure():
    YH, YS = 118, 480
    b = ''.join('<path d="M176 %d H1690" stroke="%s" stroke-width="3" stroke-dasharray="4 12" opacity=".55"/>' % (y, c) for y, c in ((YH, R), (YS, B)))
    b += tx(160, YH + 8, ('високий тиск', 'high pressure'), 'nm', 'end', fill=R) + tx(160, YS + 8, ('всмоктування', 'suction'), 'nm', 'end', fill=B)
    ih, ms, od = ('ЕРВ у ВБ', 'IDU EEV'), ('EEV3', 'EEV3'), ('EEVA/B', 'EEVA/B')
    # клапани на одній висоті стоять паралельно
    M = [([('Охолодження', 'Cooling')], 'liq', 'gas', YS, [ih]),
         ([('Переважно', 'Mainly'), ('охолодження', 'cooling')], 'tph', 'gas', YS, [ih]),
         ([('Обігрів', 'Heating'), ('із впорскуванням', 'with injection')], 'hot', 'liqr', 225, [od]),
         ([('Обігрів без', 'Heating without'), ('впорскування', 'injection')], 'hot', 'tpl', 392, [ms]),
         ([('Переважно', 'Mainly'), ('обігрів', 'heating')], 'hot', 'tpl', 392, [ms, ih])]
    for i, (n, hp, lp, yl, vs) in enumerate(M):
        x = 190 + i * 302
        cx = x + 143
        g = '<rect class="sh" x="%d" y="8" width="286" height="540" rx="18" fill-opacity=".35"/>' % x + tx(cx, 38, n[0], 'nm', 'middle') + (tx(cx, 66, n[1], 'nm', 'middle') if len(n) > 1 else '')
        ln = lambda d: '<path d="%s" fill="none" stroke="#54708f" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' % d
        y = 350 if vs[0] is od else 280 if len(vs) == 1 and yl == YS else 245
        if len(vs) == 1:
            g += ln('M%d %d V%d' % (cx, YH + 30, YS)) + val(cx, y, k=1.1) + tx(cx + 30, y + 7, vs[0])
        else:
            g += ln('M%d %d V185 H%d V%d H%d V%d' % (cx, YH + 30, cx - 90, 325, cx, YS)) + ln('M%d 185 H%d V325 H%d' % (cx, cx + 90, cx))
            g += val(cx - 90, y, k=1.1) + tx(cx - 62, y + 2, vs[0]) + val(cx + 90, y, k=1.1) + tx(cx + 78, y + 46, vs[1], '', 'end')
        for t, y, k in ((('Труба ВТ', 'HP pipe'), YH, hp), (('Труба НТ', 'LP pipe'), yl, lp)):
            c = {'liqr': '#d9822b'}.get(k) or PHASE[k][0]
            g += '<rect x="%d" y="%d" width="252" height="58" rx="14" fill="%s" stroke="%s" stroke-width="3"/>' % (cx - 126, y - 29, c, DK) + tx(cx, y - 3, t, 'nm', 'middle', fill='#fff') + tx(cx, y + 20, PHASE[k][1], '', 'middle', fill='#fff')
        b += '<g class="kp" data-k="%d">%s</g>' % (i + 1, g)
    cards = [(None, ('Охолодження', 'Cooling'), ('НТ = всмоктування', 'LP = suction'), B, ('манометр на трубі НТ показує тиск кипіння', 'a gauge on the LP pipe shows evaporating pressure')),
             (None, ('Переважно охолодження', 'Mainly cooling'), ('НТ = всмоктування', 'LP = suction'), B, ('у трубі ВТ суміш, а тиск усе одно високий', 'the HP pipe carries a mix, yet the pressure is high')),
             (None, ('Обігрів із впорскуванням', 'Heating with injection'), ('НТ вище за всмоктування', 'LP above suction'), O, ('рідина ще не пройшла EEVA/B у зовнішньому блоці', 'the liquid has not passed EEVA/B in the outdoor unit yet')),
             (None, ('Обігрів без впорскування', 'Heating, no injection'), ('НТ трохи вище', 'LP slightly above'), V, ('тиск уже знизив EEV3, лишилися втрати в ЗБ', 'EEV3 has dropped the pressure, only ODU losses remain')),
             (None, ('Переважно обігрів', 'Mainly heating'), ('НТ трохи вище', 'LP slightly above'), V, ('у трубу НТ сходяться потоки після EEV3 і ВБ, який холодить', 'flows after EEV3 and the cooling IDU meet in the LP pipe'))]
    return cards, ('Рівні якісні, висновок зі схем 3.1.1–3.1.5. Тиск всмоктування: датчик LP або Gauge point зовнішнього блока (IOM, рис. 15-9, 15-11).',
                   'Levels are qualitative, derived from diagrams 3.1.1–3.1.5. Suction pressure: LP sensor or outdoor unit gauge point (IOM, fig. 15-9, 15-11).'), b, JSC, 30, 13
