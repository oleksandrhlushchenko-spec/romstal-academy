#!/usr/bin/env python3
"""Урок 13 · Фанкойли Midea (асортимент Ромстал).
Запуск: python3 build.py [out.html]
Джерела: UA-каталог «Фанкойли Midea 2026» (Drive 1pm-uObLgY1irQkXSxGcNPmjHlwvHQ6mv, 28 МБ, текст через read_file_content),
UA ТП: касетні MKA/MKD (TP_MKA-MKD_UA.pdf), підлогово-стельові MKH (TP_MKH_UA.pdf), настінні MKG (TP_MKG_UA.pdf), EN TM MKT4-F-CL.
Асортимент: 49 активних артикулів Ромстал (Midea_UA.xlsx, аркуш «Фанкойли (VCV)»). Цін не показуємо.
Генератор і стиль — з уроку 12 (lesson0–13 css), додатки в lesson14.css."""
import base64, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, 'assets')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'lesson14-midea-fancoils.html')


def b64(path, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(path, 'rb').read()).decode())


LOGO = b64('/mnt/project-files/brand/romstal-logo.png', 'image/png')
FONT = open(os.path.join(A, 'font.css')).read()
IMG = {os.path.splitext(f)[0]: b64(os.path.join(HERE, 'img', f), 'image/webp') for f in os.listdir(os.path.join(HERE, 'img')) if f.endswith('.webp')}


def T(uk, en):
    return '<span class="l-uk">%s</span><span class="l-en">%s</span>' % (uk, en)


def TS(uk, en):
    return '<tspan class="l-uk">%s</tspan><tspan class="l-en">%s</tspan>' % (uk, en)


def DOC(k, uk, en_, mh=600, extra=''):
    """a figure cut from the Midea documentation (img/doc_*.webp), with a short source line"""
    return '<div class="docimg a" %s><img src="%s" style="max-height:%dpx"><span>%s</span></div>' % (extra, IMG[k], mh, T(uk, en_))


def tag(uk, en, cls=''):
    return '<div class="a"><span class="tag %s">%s</span></div>' % (cls, T(uk, en))


def h2(uk, en):
    return '<h2 class="a">%s</h2>' % T(uk, en)


def note(uk, en):
    return '<p class="note a">%s</p>' % T(uk, en)


def en(x):
    x = re.sub(r'(\d),(\d)', r'\1.\2', x)
    for a, b in ((' кВт', ' kW'), ('кВт', 'kW'), (' мм', ' mm'), (' м³/год', ' m³/h'), (' м³', ' m³'), (' м', ' m'), (' кг', ' kg'),
                 (' Па', ' Pa'), (' Вт', ' W'), (' год', ' h'), ('до ', 'to '), ('від ', 'from '), (' В', ' V'), (' А', ' A'), (' см³', ' cm³')):
        x = x.replace(a, b)
    return x


def U(x):
    return x if en(x) == x else T(x, en(x))


def cell(c):
    """str / (uk, en); a leading '!' marks a highlighted cell, '+' a 'good' cell, '-' a 'bad' cell"""
    cls = ''
    if isinstance(c, str) and c and c[0] in '!+-' and len(c) > 1 and not (c[0] == '-' and c[1].isdigit()):
        cls, c = {'!': 'hl', '+': 'okc', '-': 'noc'}[c[0]], c[1:]
    elif isinstance(c, tuple) and c[0] and c[0][0] in '!+-' and len(c[0]) > 1 and not (c[0][0] == '-' and c[0][1].isdigit()):
        cls, c = {'!': 'hl', '+': 'okc', '-': 'noc'}[c[0][0]], (c[0][1:], c[1][1:] if c[1][:1] == c[0][0] else c[1])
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
    return '<div class="k %s"><b>%s</b><span>%s</span></div>' % (cls, T(*val) if isinstance(val, tuple) else U(val), T(uk, en_))


def warn(uk, en_):
    return '<div class="warn a"><b>!</b><p>%s</p></div>' % T(uk, en_)


def fmt(v, d=1):
    return ('%.*f' % (d, v)).replace('.', ',')


slides = []


def S(html, cls=''):
    slides.append('<section class="slide %s">%s</section>' % (cls, html))




SEC = {
    'in': ('Вступ', 'Introduction'),
    'ty': ('Фанкойл', 'Fan coil'),
    'rg': ('Лінійка Ромстал', 'Romstal range'),
    'des': ('Проєктування', 'Design'),
    'fin': ('Практика', 'Practice'),
}


def st(k, extra=None):
    u, e = SEC[k]
    if extra:
        u, e = u + ' · ' + extra[0], e + ' · ' + extra[1]
    return tag(u, e)


def img(k, h, extra=''):
    return '<img src="%s" style="max-height:%dpx;max-width:100%%;object-fit:contain;display:block;margin:0 auto" %s>' % (IMG[k], h, extra)



def f1(v):
    return fmt(v, 1) if v != int(v) else str(int(v))


def f2(v):
    return fmt(v, 2).rstrip('0').rstrip(',') if v != int(v) else str(int(v))


def pill(x, y, t, cls, w=220):
    return '<g class="pill %s"><rect x="%d" y="%d" width="%d" height="40" rx="20"/><text x="%d" y="%d">%s</text></g>' % (cls, x - w // 2, y - 20, w, x, y + 8, t)


def wimg(k, h, cap=None):
    """product picture on a white plate"""
    c = '<p class="cap">%s</p>' % T(*cap) if cap else ''
    return '<div class="a card wbg2 pim">%s%s</div>' % (img(k, h), c)


# ================================================================ data (UA ТП / UA catalogue 2026), high fan speed
# cassettes 2-pipe AC: model, air m3/h, cool kW, heat kW (water in 50 °C), W, dB(A) H, body mm
MKD = [('MKD-300A', 510, 3.0, 4.0, 50, 36), ('MKD-400A', 680, 3.7, 5.1, 70, 42), ('MKD-500A', 850, 4.5, 6.0, 95, 45)]
MKA = [('MKA-600RA', 1000, 5.7, 9.66, 125, 45), ('MKA-750RA', 1250, 7.0, 11.55, 130, 46), ('MKA-850RA', 1400, 7.27, 12.42, 150, 47),
       ('MKA-950RA', 1600, 8.22, 13.85, 155, 48), ('MKA-1200RA', 2000, 10.39, 17.58, 190, 49), ('MKA-1500RA', 2550, 12.9, 17.6, 190, 50)]
# cassettes 4-pipe DC (3rd gen, V8 control): model, air H, cool kW, heat kW (65/55), W H, dB(A) H
MKAV = [('MKA-V600F-CA', 1020, 4.4, 6.0, 40, 34.2), ('MKA-V700F-CA', 1190, 5.0, 7.0, 45, 37.4), ('MKA-V800F-CA', 1360, 5.5, 7.5, 60, 41.2),
        ('MKA-V1000F-CA', 1700, 8.0, 8.5, None, 46.9), ('MKA-V1200F-CA', 2040, 9.0, 9.3, None, 51.3)]
# duct 2-pipe 3-row: model, air, ESP Pa, cool, heat (water in 60 °C), W H
MKT3 = [('MKT3-200G30-CL', 340, 30, 2.5, 4.1, 42), ('MKT3-300G30-CL', 510, 30, 3.4, 5.67, 57), ('MKT3-400G30-CL', 680, 30, 4.41, 7.35, 70),
        ('MKT3-500G30-CL', 850, 30, 5.0, 8.6, 83), ('MKT3-600G30-CL', 1020, 30, 6.0, 9.98, 102),
        ('MKT3-800G50-CL', 1360, 50, 8.03, 13.6, 169), ('MKT3-1000G50-CL', 1700, 50, 9.27, 16.0, 204), ('MKT3-1200G50-CL', 2040, 50, 11.2, 19.2, 243), ('MKT3-1400G50-CL', 2380, 50, 13.0, 22.16, 291)]
# duct 4-pipe 4-row (3+1): model, air, cool, heat (65/55), W cool, dB(A) H
MKT4 = [('MKT4-200FG30-CL', 330, 2.25, 2.4, 40, 38), ('MKT4-300FG30-CL', 510, 3.28, 3.85, 57, 40.5), ('MKT4-400FG30-CL', 680, 4.15, 4.74, 70, 41.5),
        ('MKT4-500FG30-CL', None, 4.97, 5.55, 93, 45), ('MKT4-600FG30-CL', None, 5.6, 6.2, 106, 45), ('MKT4-800FG30-CL', None, 7.32, 9.72, 139, 44.5),
        ('MKT4-1000FG30-CL', None, 8.4, 10.85, 158, 47.5), ('MKT4-1200FG30-CL', None, 9.85, 10.5, 187, 48), ('MKT4-1400FG30-CL', None, 11.9, 12.85, 250, 49.5)]
# floor-ceiling 2nd gen, 2-pipe 3-row (heat 45/40): model, air, cool total, sensible, heat, W, dB(A), W×H mm
MKH2 = [('MKH2-150-R3', 255, 1.65, 1.25, 1.85, 35, 35, '790×495'), ('MKH2-250-R3', 400, 2.65, 2.05, 3.05, 47, 34, '1020×495'),
        ('MKH2-350-R3', 595, 3.85, 2.91, 4.10, 51, 39, '1240×495'), ('MKH2-500-R3', 790, 4.65, 3.58, 5.20, 91, 48, '1240×495'),
        ('MKH2-700-R3', 1190, 6.00, 4.83, 6.15, 123, 50, '1360×495'), ('MKH2-800-R3', 1300, 7.35, 5.63, 8.20, 123, 51, '1360×591')]
# floor-ceiling 4-pipe (cool 3 rows + heat 1 row, heat 65/55): model, cool, heat
MKH2F = [('MKH2-150F-R4', 1.95, 1.69), ('MKH2-250F-R4', 2.89, 2.45), ('MKH2-350F-R4', 4.09, 2.95), ('MKH2-500F-R4', 5.05, 3.64), ('MKH2-700F-R4', 6.40, 4.65), ('MKH2-800F-R4', 7.65, 7.30)]
# wall, panel A: model, air, cool, heat (water in 50 °C), W, dB(A), W×H×D
MKG = [('MKG-250-C', 435, 1.94, 2.34, 35, 30), ('MKG-300-C', 523, 2.64, 2.90, 47, 35), ('MKG-400-C', 660, 2.94, 3.46, 54, 37),
       ('MKG-500-C', 841, 4.01, 4.39, 60, 39), ('MKG-600-C', 915, 4.61, 4.55, 72, 40)]
# MKA-600(E) heating table (TP MKA-MKD p.34), air 20 °C, Δt = 6 K: water in °C -> kW
HEAT600 = [(35, 4.2), (40, 6.1), (45, 7.9), (50, 9.9), (55, 11.7), (60, 13.6), (65, 15.3), (70, 17.3)]
# MKA-600(E) cooling table (TP p.24), air 27/19 °C, Δt = 5 K: water in °C -> total, sensible
COOL600 = [(5, 6.55, 4.29), (7, 5.70, 3.92), (9, 4.80, 3.59), (11, 3.79, 3.31), (13, 2.96, 2.96)]
# speed factors (TP p.29): model -> (TC M, SC M, TC L, SC L), heating M/L
SPD = {'600': (0.83, 0.80, 0.69, 0.65, 0.79, 0.64), '750': (0.80, 0.78, 0.67, 0.64, 0.78, 0.65)}

# ================================================================ worked example: office room
LQ, LS, LH = 4.5, 3.5, 4.0          # total cooling, sensible, heating (kW)
A600 = (5.70, 3.92)                  # MKA-600 at 7 °C, Δt 5, 27/19 (table)
A750 = (7.00, 4.82)                  # MKA-750 same conditions (table)
A750M = (A750[0] * SPD['750'][0], A750[1] * SPD['750'][1])
A600M = (A600[0] * SPD['600'][0], A600[1] * SPD['600'][1])
H750_45 = 9.5 * SPD['750'][4]        # MKA-750 heating, water in 45 °C, Δt 6 (table), medium speed
GW = A750M[0] * 3600 / (4.187 * 5 * 1000)


# ================================================================ SVG: system chiller / HP -> fan coils
def sys_svg():
    o = ['<svg class="hxs fsys" viewBox="0 0 1700 470" xmlns="http://www.w3.org/2000/svg">']
    SUP, RET = 'M330 120 H1640', 'M1640 400 H330'
    o.append('<path d="%s" class="pq t-cold"/><path d="%s" class="flw"/>' % (SUP, SUP))
    o.append('<path d="%s" class="pq t-mid"/><path d="%s" class="flw"/>' % (RET, RET))
    o.append('<rect x="20" y="70" width="300" height="380" rx="22" class="srcb"/>')
    o.append('<image href="%s" x="40" y="80" width="260" height="270" preserveAspectRatio="xMidYMid meet"/>' % IMG['chiller'])
    o.append('<text x="170" y="390" class="tt">%s</text><text x="170" y="424" class="tsm">%s</text>' % (TS('Чилер / тепловий насос', 'Chiller / heat pump'), TS('вода, а не фреон', 'water, not refrigerant')))
    o.append('<circle cx="420" cy="120" r="26" class="pmp"/><path d="M408 108 L436 120 L408 132 Z" class="pmpa"/>')
    names = [('касетний', 'cassette'), ('канальний', 'ducted'), ('підлоговий', 'floor'), ('настінний', 'wall')]
    for i, x in enumerate((620, 880, 1140, 1400)):
        o.append('<path d="M%d 120 V200" class="pq sm t-cold"/><path d="M%d 200 V120" class="flw fsm"/>' % (x - 40, x - 40))
        o.append('<path d="M%d 350 V400" class="pq sm t-mid"/><path d="M%d 350 V400" class="flw fsm"/>' % (x + 40, x + 40))
        o.append('<rect x="%d" y="200" width="200" height="150" rx="16" class="term"/>' % (x - 100))
        o.append('<path d="M%d 222 l20 16 l-20 16 l20 16 l-20 16 l20 16" class="coilb"/>' % (x - 72))
        o.append('<g class="fan" style="transform-origin:%dpx 262px"><circle cx="%d" cy="262" r="30" class="fanc"/><path d="M%d 262 l0 -26 M%d 262 l22 13 M%d 262 l-22 13" class="fanb"/></g>' % (x + 40, x + 40, x + 40, x + 40, x + 40))
        o.append('<text x="%d" y="334" class="tsm">%s</text>' % (x, TS(*names[i])))
        o.append('<path d="M%d 186 v-26 M%d 186 l-8 -12 M%d 186 l8 -12" class="airb"/>' % (x + 40, x + 40, x + 40))
    o.append(pill(1000, 72, TS('подача: 7 °C влітку · 35–50 °C взимку', 'supply: 7 °C in summer · 35–50 °C in winter'), 't-cold', 640))
    o.append(pill(1000, 448, TS('зворотна: 12 °C влітку', 'return: 12 °C in summer'), 't-mid', 380))
    o.append('</svg>')
    return ''.join(o)


# ================================================================ SVG: 2-pipe vs 4-pipe (3 modes, 12 s)
def fc_box(x, y, coils):
    o = ['<rect x="%d" y="%d" width="190" height="130" rx="16" class="term"/>' % (x - 95, y)]
    for i, c in enumerate(coils):
        cx = x - 70 + i * 34
        o.append('<path d="M%d %d l18 15 l-18 15 l18 15 l-18 15 l18 15" class="coilb %s"/>' % (cx, y + 28, c))
    o.append('<circle cx="%d" cy="%d" r="28" class="fanc"/><path d="M%d %d l0 -24 M%d %d l20 12 M%d %d l-20 12" class="fanb"/>' % (x + 46, y + 64, x + 46, y + 64, x + 46, y + 64, x + 46, y + 64))
    return ''.join(o)


def pipes_svg():
    o = ['<svg class="hxs hps p24" viewBox="0 20 1700 550" xmlns="http://www.w3.org/2000/svg">']
    # ---- 2-pipe (left)
    S2, R2 = 'M250 170 H800', 'M800 240 H250'
    b2 = []
    for x in (450, 690):
        b2 += ['M%d 170 V330' % (x - 30), 'M%d 330 V240' % (x + 30)]
    # ---- 4-pipe (right)
    CS, CR, HS, HR = 'M1080 140 H1650', 'M1650 185 H1080', 'M1080 245 H1650', 'M1650 290 H1080'
    c1 = ['M%d 140 V360' % 1255, 'M%d 360 V185' % 1290]   # room A: cooling coil
    h2_ = ['M%d 245 V360' % 1525, 'M%d 360 V290' % 1560]   # room B: heating coil
    for d in [S2, R2, CS, CR, HS, HR] + b2 + c1 + h2_ + ['M1495 245 V360', 'M1325 140 V360']:
        o.append('<path d="%s" class="pq sm t-off"/>' % d)
    o.append('<path d="M850 60 V560" class="sepl"/>')
    o.append('<text x="420" y="58" class="hdl">%s</text><text x="1300" y="58" class="hdl">%s</text>' % (TS('2-трубна система', '2-pipe system'), TS('4-трубна система', '4-pipe system')))
    o.append('<rect x="40" y="130" width="210" height="150" rx="18" class="srcb"/><text x="145" y="198" class="tt">%s</text><text x="145" y="230" class="tsm">%s</text>' % (TS('джерело', 'source'), TS('чилер або ТН', 'chiller or HP')))
    o.append('<rect x="880" y="112" width="200" height="96" rx="16" class="srcb c"/><text x="980" y="168" class="tt">%s</text>' % TS('чилер', 'chiller'))
    o.append('<rect x="880" y="222" width="200" height="96" rx="16" class="srcb h"/><text x="980" y="270" class="tt">%s</text><text x="980" y="298" class="tsm">%s</text>' % (TS('тепло', 'heat'), TS('ТН / котел', 'HP / boiler')))
    for x in (450, 690):
        o.append(fc_box(x, 330, ['']))
    o.append(fc_box(1290, 360, ['c', 'h']))
    o.append(fc_box(1530, 360, ['c', 'h']))
    o.append('<text x="1290" y="530" class="tsm">%s</text><text x="1530" y="530" class="tsm">%s</text>' % (TS('кімната A: холод', 'room A: cooling'), TS('кімната B: тепло', 'room B: heating')))
    o.append('<text x="570" y="500" class="tsm">%s</text>' % TS('усі кімнати в одному режимі', 'all rooms in one mode'))

    def grp(cls, segs, pl, lab):
        g = ['<g class="mm %s">' % cls]
        for d, c in segs:
            g.append('<path d="%s" class="pq sm %s"/><path d="%s" class="flw fsm"/>' % (d, c, d))
        g.append(pl + lab + '</g>')
        return ''.join(g)
    m1 = [(S2, 't-cold'), (R2, 't-mid')] + [(d, 't-cold' if i % 2 == 0 else 't-mid') for i, d in enumerate(b2)]
    m2 = [(S2, 't-hot'), (R2, 't-mid')] + [(d, 't-hot' if i % 2 == 0 else 't-mid') for i, d in enumerate(b2)]
    m3 = [(CS, 't-cold'), (CR, 't-mid'), (HS, 't-hot'), (HR, 't-mid'), (c1[0], 't-cold'), (c1[1], 't-mid'), (h2_[0], 't-hot'), (h2_[1], 't-mid')]
    o.append(grp('m1', m1, pill(525, 120, TS('літо: 7 / 12 °C', 'summer: 7 / 12 °C'), 't-cold', 300), ''))
    o.append(grp('m2', m2, pill(525, 120, TS('зима: 45 / 40 °C', 'winter: 45 / 40 °C'), 't-hot', 300), ''))
    o.append(grp('m3', m3, pill(1365, 110, TS('холод і тепло одночасно', 'cooling and heating at once'), 't-warn', 440), ''))
    o.append('</svg>')
    return ''.join(o)


# ================================================================ 1 Title
S('''
<div class="title-grid">
 <div>
  %s
  <h1 class="a" style="margin-top:46px;font-size:88px">%s</h1>
  <p class="lead a" style="margin-top:28px">%s</p>
  <div class="bdgs a" style="margin-top:38px">%s%s%s%s</div>
 </div>
 <div class="hero a">%s</div>
</div>''' % (tag('Урок 13 · Для проєктувальників', 'Lesson 13 · For design engineers', 'grad'),
             T('Фанкойли <span class="c">Midea</span>', '<span class="c">Midea</span> fan coils'),
             T('Касетні, канальні, підлогово-стельові й настінні фанкойли з асортименту Ромстал: будова, 2- і 4-трубні системи, AC і DC, підбір за реальними таблицями Midea, керування і монтаж',
               'Cassette, ducted, floor-ceiling and wall fan coils from the Romstal range: design, 2- and 4-pipe systems, AC and DC, selection from real Midea tables, controls and installation'),
             badge('6', 'серій у Ромстал', 'series at Romstal'), badge('1,7–13', 'кВт холоду', 'kW cooling'),
             badge('2 / 4', 'труби', 'pipes'), badge('DC', '7 швидкостей', '7 speeds'),
             img('cas4', 560)), 'title')

# ================================================================ 2 Agenda
agenda = [('7', 'Що таке фанкойл, будова, 2- і 4-трубні системи, AC і DC', 'What a fan coil is, its parts, 2- and 4-pipe systems, AC and DC'),
          ('15', 'Лінійка Ромстал: касетні, канальні, підлогово-стельові, настінні', 'The Romstal range: cassette, ducted, floor-ceiling, wall'),
          ('15', 'Підбір: умови каталогу, температура води, явна потужність, шум, приклад', 'Selection: catalogue conditions, water temperature, sensible capacity, noise, example'),
          ('8', 'Гідравліка, керування, монтаж і чек-лист', 'Hydraulics, controls, installation and checklist')]
ag = ''.join('<div class="ag"><em>%s\'</em>%s</div>' % (m, T(u, e)) for m, u, e in agenda)
S('%s%s<div class="agenda a">%s</div><div class="ag qa a" style="margin-top:22px;max-width:820px"><em>15\'</em>%s</div>%s' % (
    tag('План уроку · 1 год', 'Lesson plan · 1 h'), h2('Що розберемо сьогодні', 'What we will cover today'), ag, T('Запитання та тест', 'Q&A and test'),
    note('Цифри — з UA-каталогу «Фанкойли Midea 2026» і перекладених технічних посібників Midea (касетні MKA/MKD, підлогово-стельові MKH, настінні MKG) та TM канальних MKT4. Моделі — поточний асортимент Ромстал.',
         'Figures come from the UA “Midea fan coils 2026” catalogue and translated Midea technical manuals (MKA/MKD cassettes, MKH floor-ceiling, MKG wall) and the MKT4 duct TM. Models are the current Romstal range.')))

# ================================================================ 3 What is a fan coil
S('''%s%s<div class="a card svgc">%s</div><div class="grid g3 a" style="gap:20px;margin-top:18px">%s%s%s</div>''' % (
    st('ty', ('принцип', 'principle')), h2('Фанкойл = теплообмінник + вентилятор на воді', 'A fan coil = a coil + a fan on water'), sys_svg(),
    card('Що це', 'What it is', [('Кінцевий прилад водяної системи: вода від чилера чи теплового насоса йде через теплообмінник, вентилятор продуває крізь нього повітря кімнати.', 'The terminal unit of a water system: water from a chiller or heat pump flows through the coil, the fan blows room air across it.')], 'sm2'),
    card('Чим відрізняється від VRF', 'How it differs from VRF', [('У будівлі лише вода: немає фреону в кімнатах і обмежень за довжиною фреонових трас. Зате потрібні насоси, балансування і буфер.', 'Only water inside the building: no refrigerant in rooms and no refrigerant piping limits. But pumps, balancing and a buffer are needed.')], 'sm2'),
    card('Де застосовують', 'Where it is used', [('Офіси, готелі, ТРЦ, лікарні, житлові комплекси з центральним чилером або тепловими насосами повітря–вода.', 'Offices, hotels, malls, hospitals, residential complexes with a central chiller or air-to-water heat pumps.')], 'sm2')), 'fill md9')

# ================================================================ 4 Anatomy
S('''%s%s<div class="split" style="grid-template-columns:.62fr 1.38fr;gap:30px;align-items:start"><div>%s%s</div><div class="grid g3 anat" style="gap:16px">%s%s%s%s%s%s</div></div>''' % (
    st('ty', ('будова', 'design')), h2('Що всередині фанкойла', 'What is inside a fan coil'),
    wimg('duct', 230, ('Канальний MKT4 без корпусу (TM Midea)', 'MKT4 ducted unit without casing (Midea TM)')),
    wimg('cas4', 200, ('4-потокова касета MKA (ТП Midea)', 'MKA 4-way cassette (Midea TP)')),
    card('Теплообмінник', 'Coil', [('Мідні трубки Φ7 (Φ7,94 у MKH), гідрофільні алюмінієві ребра; 2–4 ряди; робочий тиск до 1,6 МПа.', 'Copper tubes Φ7 (Φ7.94 in MKH), hydrophilic aluminium fins; 2–4 rows; up to 1.6 MPa.')], 'sm2'),
    card('Вентилятор', 'Fan', [('Відцентровий з лопатями, загнутими вперед; у настінних — тангенціальний.', 'Forward-curved centrifugal; tangential in wall units.')], 'sm2'),
    card('Двигун', 'Motor', [('AC: 3–4 фіксовані швидкості. DC: 7 швидкостей або 0–10 В, споживання в рази менше.', 'AC: 3–4 fixed speeds. DC: 7 speeds or 0–10 V, several times less power.')], 'sm2'),
    card('Піддон і насос', 'Pan and pump', [('Конденсат у піддон; у касетах вбудований дренажний насос: 500 мм (MKD), 750 мм (MKA), 1200 мм (MKA-V).', 'Condensate into the pan; cassettes have a built-in pump: 500 mm (MKD), 750 mm (MKA), 1200 mm (MKA-V).')], 'sm2'),
    card('Клапан', 'Valve', [('2- або 3-ходовий на воді: плата відкриває його за температурою в кімнаті. У MKG 3-ходовий вбудований.', '2- or 3-way water valve opened by the board on room temperature. Built into MKG.')], 'sm2'),
    card('Плата і пульт', 'Board and controller', [('ІЧ або дротовий пульт, порт XYE на центральний контролер, Modbus — опція.', 'IR or wired controller, XYE port to a central controller, Modbus as an option.')], 'sm2')), 'fill')

# ================================================================ 5 2-pipe vs 4-pipe animation
steps5 = [('2 труби · літо', '2-pipe · summer', 'холодна вода 7 / 12 °C у всі фанкойли', 'chilled water 7 / 12 °C to every fan coil', 'cold'),
          ('2 труби · зима', '2-pipe · winter', 'та сама мережа, гаряча вода (перемикання сезону)', 'same network, hot water (seasonal changeover)', 'hot'),
          ('4 труби', '4-pipe', 'два ТО у фанкойлі: кожна кімната обирає холод чи тепло', 'two coils per unit: each room chooses cooling or heating', 'hot')]
S('%s%s<div class="a card svgc">%s</div><div class="st13 a">%s</div>' % (
    st('ty', ('системи', 'systems')), h2('2-трубна і 4-трубна система', '2-pipe and 4-pipe systems'), pipes_svg(),
    ''.join('<div class="s%d"><em>%d</em><h3>%s</h3><span class="%s">%s</span></div>' % (i + 1, i + 1, T(a, b), c, T(u, e)) for i, (a, b, u, e, c) in enumerate(steps5))), 'tech tech4')

# ================================================================ 6 AC vs DC
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:34px;align-items:start"><div>%s</div><div class="kp a">%s%s%s</div></div>''' % (
    st('ty', ('AC і DC', 'AC and DC')), h2('Двигун AC чи DC: що отримує замовник', 'AC or DC motor: what the client gets'),
    table(['', 'MKA-600RA · AC', 'MKA-V600F-CA · DC'], [
        [('Повітря, висока шв.', 'Air, high speed'), '1000 м³/год', '1020 м³/год'],
        [('Споживання двигуна', 'Motor power'), '125 Вт', '!40 Вт'],
        [('Швидкостей', 'Speeds'), '4 (одна резервна)', ('!7 + 0–10 В (опція)', '!7 + 0–10 V (option)')],
        [('Шум, висока шв.', 'Noise, high speed'), '45 дБ(А)', '!34,2 дБ(А)'],
        [('Система', 'System'), ('2 труби, 2 ряди', '2-pipe, 2 rows'), ('4 труби, 3 ряди', '4-pipe, 3 rows')],
        [('Керування', 'Control'), ('ІЧ-пульт, XYE', 'IR controller, XYE'), ('пульти V8, XYE, Modbus', 'V8 controllers, XYE, Modbus')]], 'gl sm'),
    kpi(('у ~3 рази', '~3 times'), 'менше електрики на вентилятор при тій самій витраті повітря', 'less fan electricity at the same air flow'),
    kpi(('7 швидкостей', '7 speeds'), 'точніше тримає температуру, більшість часу працює на низьких і тихих швидкостях', 'holds temperature more precisely and runs mostly at low, quiet speeds', 'sm'),
    kpi(('−10 дБ(А)', '−10 dB(A)'), 'на максимумі: важливо для готелів, переговорних, спалень', 'at maximum: matters for hotels, meeting rooms, bedrooms', 'sm')) +
    note('Дані — ТП касет MKA (2025-09) і каталог 2026 (MKA-V…F-CA, 3-тє покоління з керуванням V8). Блоки відрізняються трубністю і кількістю рядів, тому порівнюємо саме вентилятор і керування.',
         'Data: MKA cassette TP (2025-09) and the 2026 catalogue (MKA-V…F-CA, 3rd gen with V8 control). The units differ in pipes and rows, so compare the fan and controls only.'), 'fill')

# ================================================================ 7 Divider range
S('<div class="center">%s<h1 class="a" style="margin-top:46px">%s</h1><p class="lead a" style="margin-top:28px">%s</p><div class="a dvim">%s%s%s%s</div></div>' % (
    tag('Частина 1', 'Part 1', 'grad'), T('Лінійка <span class="c">Ромстал</span>', 'The <span class="c">Romstal</span> range'),
    T('Шість серій, 49 артикулів: від 1,7 до 13 кВт холоду', 'Six series, 49 items: from 1.7 to 13 kW of cooling'),
    wimg('cas4', 170), wimg('duct', 170), wimg('mkh2', 170), wimg('wall', 120)), 'divider')

# ================================================================ 8 Range overview
def rc(k, h, name, kw, txt):
    return '<div class="card lc"><div class="lci wbg">%s</div><h3>%s</h3><b class="lkw">%s</b><p>%s</p></div>' % (img(k, h), name, U(kw), T(*txt))


S('%s%s<div class="grid g3 a rgrid">%s%s%s%s%s%s</div>' % (
    st('rg'), h2('Що є в Ромстал', 'What Romstal stocks'),
    rc('casc', 104, 'MKD-300…500A', '3–4,5 кВт', ('Компактна касета 600×600 під стелю «Армстронг», 2 труби, AC.', 'Compact 600×600 cassette for grid ceilings, 2-pipe, AC.')),
    rc('cas4', 104, 'MKA-600…1500RA', '5,7–12,9 кВт', ('4-потокова касета 840×840, 2 труби, AC, 6 типорозмірів.', '4-way 840×840 cassette, 2-pipe, AC, 6 sizes.')),
    rc('cas4', 104, 'MKA-V600…V1200F-CA', '4,4–9 кВт', ('4-потокова касета, 4 труби, DC, 3-тє покоління з керуванням V8.', '4-way cassette, 4-pipe, DC, 3rd gen with V8 control.')),
    rc('duct', 104, 'MKT3 · MKT4', '2,3–13 кВт', ('Канальні 241 мм заввишки: MKT3 — 2 труби, 30/50 Па; MKT4…F — 4 труби.', 'Ducted, 241 mm high: MKT3 2-pipe, 30/50 Pa; MKT4…F 4-pipe.')),
    rc('mkh2', 104, 'MKH2-150…800', '1,7–7,7 кВт', ('Підлогово-стельові в корпусі: R3 — 2 труби, F-R4 — 4 труби.', 'Floor-ceiling cabinets: R3 2-pipe, F-R4 4-pipe.')),
    rc('wall', 80, 'MKG-250…600-C', '1,9–4,6 кВт', ('Настінні, 2 труби, вбудований 3-ходовий клапан, ІЧ-пульт.', 'Wall-mounted, 2-pipe, built-in 3-way valve, IR remote.'))) +
    note('Холод на високій швидкості, вода 7/12 °C, повітря 27/19 °C. Інші серії каталогу Midea — під замовлення.', 'Cooling at high speed, 7/12 °C water, 27/19 °C air. Other Midea catalogue series on request.'), 'fill')

# ================================================================ 9 Designation
S('''%s%s%s%s''' % (
    st('rg', ('маркування', 'designation')), h2('Як читати назву моделі', 'How to read the model name'),
    table([('Частина', 'Part'), ('Значення', 'Meaning'), ('Приклад', 'Example')], [
        ['MK', ('фанкойл Midea на воді', 'Midea chilled-water fan coil'), 'MK…'],
        [('Тип', 'Type'), ('A — 4-потокова касета, D — компактна касета, T — канальний, H — підлогово-стельовий, G — настінний', 'A 4-way cassette, D compact cassette, T ducted, H floor-ceiling, G wall'), 'MK<b>A</b>-600RA'],
        [('Ряди (канальні, MKH)', 'Rows (ducted, MKH)'), ('T3 / R3 — 3 ряди, T4 / R4 — 4 ряди', 'T3 / R3: 3 rows, T4 / R4: 4 rows'), 'MKT<b>3</b>, MKH2-…-<b>R3</b>'],
        ['V', ('DC-двигун (без літери — AC)', 'DC motor (no letter: AC)'), 'MKA-<b>V</b>600F-CA'],
        [('Число', 'Number'), ('номінальна витрата повітря, CFM (1 CFM ≈ 1,7 м³/год)', 'rated air flow, CFM (1 CFM ≈ 1.7 m³/h)'), 'MKT3-<b>600</b>G30'],
        ['F', ('4-трубне виконання', '4-pipe version'), 'MKT4-600<b>F</b>G30'],
        ['G30 / G50', ('зовнішній статичний тиск каналу, Па', 'duct external static pressure, Pa'), 'MKT3-800<b>G50</b>'],
        ['R, E', ('R — ІЧ-пульт; E — з електронагрівачем', 'R IR remote; E with electric heater'), 'MKA-600<b>R</b>A']], 'gl sm'),
    note('<b>MKH1 / MKH2 / MKH3</b>: корпус із забором збоку / корпус із забором знизу (у Ромстал) / без корпусу. <b>MKG-…-B / C / D</b>: тип панелі S / A (у Ромстал) / P.',
         '<b>MKH1 / MKH2 / MKH3</b>: cabinet with side intake / cabinet with bottom intake (at Romstal) / no cabinet. <b>MKG-…-B / C / D</b>: panel type S / A (at Romstal) / P.')), 'fill')

# ================================================================ 10 Cassettes 2-pipe AC
rows = [[m, U('%d м³/год' % a), U(f2(c)), U(f2(h)), U('%d Вт' % w), str(n), U(dim)] for (m, a, c, h, w, n), dim in zip(MKD + MKA, ['575×261×575'] * 3 + ['840×230×840'] * 2 + ['840×300×840'] * 4)]
S('''%s%s<div class="split" style="grid-template-columns:1.4fr .6fr;gap:26px;align-items:start"><div>%s</div><div>%s%s%s</div></div>''' % (
    st('rg', ('касетні 2-трубні', '2-pipe cassettes')), h2('Касети MKD і MKA: 2 труби, двигун AC', 'MKD and MKA cassettes: 2-pipe, AC motor'),
    table([('Модель', 'Model'), ('Повітря', 'Air'), ('Холод, кВт', 'Cool, kW'), ('Тепло, кВт', 'Heat, kW'), ('Двигун', 'Motor'), ('дБ(А)', 'dB(A)'), ('Корпус, мм', 'Body, mm')], rows, 'gl c sm nw'),
    wimg('casc', 105, ('MKD: панель 360°, 647×647 мм', 'MKD: 360° panel, 647×647 mm')),
    wimg('cas4', 105, ('MKA: 4-потокова панель 950×950 мм', 'MKA: 4-way panel, 950×950 mm')),
    card('Важливо', 'Note', [('Насос конденсату: MKD 500 мм, MKA 750 мм. Панель — окремо.', 'Condensate pump: MKD 500 mm, MKA 750 mm. Panel ordered separately.')], 'sm2')) +
    note('Висока швидкість. Холод: вода на вході 7 °C, Δt 5 K, повітря 27/19 °C. Тепло: вода на вході <b>50 °C</b>, повітря 20 °C. Шум — звуковий тиск у безлунній камері. Джерело: ТП касет MKA/MKD (2025-09, V2).',
         'High speed. Cooling: 7 °C entering water, Δt 5 K, 27/19 °C air. Heating: <b>50 °C</b> entering water, 20 °C air. Noise: sound pressure in an anechoic room. Source: MKA/MKD cassette TP (2025-09, V2).'), 'fill')

# ================================================================ 11 Cassettes 4-pipe DC
rows = [[m, U('%d м³/год' % a), U(f2(c)), U(f2(h)), U('%d Вт' % w) if w else '—', U(fmt(n, 1))] for m, a, c, h, w, n in MKAV]
S('''%s%s<div class="split" style="grid-template-columns:1.2fr .8fr;gap:30px;align-items:start"><div>%s%s</div><div class="grid g2" style="gap:16px">%s%s%s%s</div></div>''' % (
    st('rg', ('касетні 4-трубні DC', '4-pipe DC cassettes')), h2('MKA-V…F-CA: 4 труби, DC, керування V8', 'MKA-V…F-CA: 4-pipe, DC, V8 control'),
    table([('Модель', 'Model'), ('Повітря', 'Air'), ('Холод, кВт', 'Cool, kW'), ('Тепло, кВт', 'Heat, kW'), ('Двигун', 'Motor'), ('дБ(А)', 'dB(A)')], rows, 'gl c sm nw'),
    note('Холод 7/12 °C, 27/19 °C; тепло <b>65/55 °C</b>, 20 °C (умови Eurovent, каталог 2026). Корпус 840×288×840 мм (V600–V800), 950×300×950 (V1000–V1200).',
         'Cooling 7/12 °C, 27/19 °C; heating <b>65/55 °C</b>, 20 °C (Eurovent, 2026 catalogue). Body 840×288×840 mm (V600–V800), 950×300×950 (V1000–V1200).'),
    card('7 швидкостей', '7 speeds', [('DC-двигун: від 20,6 до 34,2 дБ(А) у V600.', 'DC motor: 20.6 to 34.2 dB(A) on V600.')], 'sm2'),
    card('Пульти V8', 'V8 controllers', [('RM12F1, WDC3-86S — як у VRF Midea V8.', 'RM12F1, WDC3-86S, same as Midea V8 VRF.')], 'sm2'),
    card('Висота стелі', 'Ceiling height', [('Подача повітря до 4,5 м; насос конденсату 1200 мм.', 'Air throw for ceilings up to 4.5 m; 1200 mm condensate pump.')], 'sm2'),
    card('Опції', 'Options', [('Датчик присутності, фільтрація, 0–10 В, Modbus (PQE).', 'Presence sensor, filtration, 0–10 V, Modbus (PQE).')], 'sm2')), 'fill')

# ================================================================ 12 Duct 2-pipe MKT3
rows = [[m, U('%d м³/год' % a), U('%d Па' % p), U(f2(c)), U(f2(h)), U('%d Вт' % w)] for m, a, p, c, h, w in MKT3]
S('''%s%s<div class="split" style="grid-template-columns:1.25fr .75fr;gap:30px;align-items:start"><div>%s</div><div>%s%s</div></div>''' % (
    st('rg', ('канальні 2-трубні', '2-pipe ducted')), h2('Канальні MKT3: 2 труби, 3 ряди', 'MKT3 ducted: 2-pipe, 3 rows'),
    table([('Модель', 'Model'), ('Повітря', 'Air'), ('Тиск', 'ESP'), ('Холод, кВт', 'Cool, kW'), ('Тепло, кВт', 'Heat, kW'), ('Двигун', 'Motor')], rows, 'gl c sm nw'),
    wimg('duct', 120, ('Висота корпусу 241 мм', 'Body height 241 mm')),
    card('Особливості', 'Features', [                                     ('Сторону підключення можна змінити на місці; тоді продуктивність × 0,9.', 'Connection side can be changed on site; capacity is then × 0.9.'),
                                     ('Стандарт — 30 Па; 12 і 50 Па на замовлення. Ромстал тримає G30 (200–600) і G50 (800–1400).', 'Standard is 30 Pa; 12 and 50 Pa on order. Romstal stocks G30 (200–600) and G50 (800–1400).'),
                                     ('FCU KIT — вихід на BMS (Modbus RTU).', 'FCU KIT connects to BMS (Modbus RTU).')], 'sm2')) +
    note('Висока швидкість при номінальному тиску. Холод 7/12 °C, 27/19,5 °C; тепло — вода на вході <b>60 °C</b>, 21 °C. Каталог Midea 2026.',
         'High speed at rated ESP. Cooling 7/12 °C, 27/19.5 °C; heating: <b>60 °C</b> entering water, 21 °C. Midea catalogue 2026.'), 'fill')

# ================================================================ 13 Duct 4-pipe MKT4
rows = [[m, U(f2(c)), U(f2(h)), U('%d Вт' % w), U(fmt(n, 1))] for m, a, c, h, w, n in MKT4]
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:30px;align-items:start"><div>%s</div><div>%s%s</div></div>''' % (
    st('rg', ('канальні 4-трубні', '4-pipe ducted')), h2('Канальні MKT4…FG30: 4 труби', 'MKT4…FG30 ducted: 4-pipe'),
    table([('Модель', 'Model'), ('Холод, кВт', 'Cool, kW'), ('Тепло, кВт', 'Heat, kW'), ('Двигун', 'Motor'), ('дБ(А)', 'dB(A)')], rows, 'gl c sm nw'),
    card('Як влаштований', 'How it is built', [('4 ряди: 3 на холодну воду і 1 на гарячу. Тому тепло рахують при 65/55 °C — 1 ряд не розрахований на низьку температуру.', '4 rows: 3 for chilled water and 1 for hot. Heating is rated at 65/55 °C because one row is not meant for low temperature.'),
                                               ('Корпус 243 мм заввишки, 30 Па стандарт, 50 Па на замовлення.', 'Body 243 mm high, 30 Pa standard, 50 Pa on order.')], 'sm2'),
    warn('Від теплового насоса з водою 45 °C 4-трубний фанкойл дасть значно менше тепла, ніж у таблиці. Таке тепло — від котла або високотемпературного ТН; для низьких температур краще 2-трубний з перемиканням сезону.',
         'From a heat pump at 45 °C a 4-pipe unit gives much less heat than the table. That heat comes from a boiler or high-temperature HP; for low temperatures a 2-pipe changeover unit is better.')) +
    note('Висока швидкість, 30 Па. Холод 7/12 °C, 27/19 °C; тепло <b>65/55 °C</b>, 20 °C. Джерело: TM Midea MKT4-xxxF-CL (2025-04, V5).',
         'High speed, 30 Pa. Cooling 7/12 °C, 27/19 °C; heating <b>65/55 °C</b>, 20 °C. Source: Midea TM MKT4-xxxF-CL (2025-04, V5).'), 'fill')

# ================================================================ 14 Floor-ceiling MKH2
rows = [[m, U('%d м³/год' % a), U(f2(c)), U(f2(s)), U(f2(h)), U('%d Вт' % w), str(n)] + [U(f2(x[1])) + ' / ' + U(f2(x[2]))] for (m, a, c, s, h, w, n, d), x in zip(MKH2, MKH2F)]
S('''%s%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:26px;align-items:start;margin-top:20px">%s</div>''' % (
    st('rg', ('підлогово-стельові', 'floor-ceiling')), h2('MKH2: підлога, стеля або в ніші', 'MKH2: floor, ceiling or concealed'),
    table([('Модель R3', 'Model R3'), ('Повітря', 'Air'), ('Холод', 'Cool'), ('Явний', 'Sens.'), ('Тепло 45/40', 'Heat 45/40'), ('Двигун', 'Motor'), ('дБ(А)', 'dB(A)'), ('F-R4: холод / тепло 65/55', 'F-R4: cool / heat 65/55')], rows, 'gl c sm nw'),
    '<div class="a card wbg2 pim"><div class="mrow">%s%s%s</div><p class="cap">%s</p></div>' % (img('mkh_ceil', 95), img('mkh_floor', 130), img('mkh_hid', 95),
        T('Монтаж на стелю, на підлогу, прихований (ТП MKH)', 'Ceiling, floor or concealed mounting (MKH TP)')) +
    card('Особливості', 'Features', [('Корпус 200 мм завглибшки, висота 495 мм — під вікно.', 'Body 200 mm deep and 495 mm high: fits under a window.'),
                                     ('Тепло R3 рахують при 45/40 °C — зручно для теплових насосів.', 'R3 heating is rated at 45/40 °C: handy for heat pumps.'),
                                     ('3-ходовий клапан купують окремо.', 'The 3-way valve is bought separately.')], 'sm2')) +
    note('кВт, висока швидкість. Холод 7/12 °C, 27/19 °C. Джерела: ТП MKH (2025-12, V4), каталог 2026.',
         'kW, high speed. Cooling 7/12 °C, 27/19 °C. Sources: MKH TP (2025-12, V4), 2026 catalogue.'), 'fill')

# ================================================================ 15 Wall MKG
rows = [[m, U('%d м³/год' % a), U(f2(c)), U(f2(h)), U('%d Вт' % w), str(n)] for m, a, c, h, w, n in MKG]
S('''%s%s<div class="split" style="grid-template-columns:1.1fr .9fr;gap:30px;align-items:start"><div>%s%s</div><div>%s%s</div></div>''' % (
    st('rg', ('настінні', 'wall')), h2('Настінні MKG-C: коли немає стелі', 'MKG-C wall units: when there is no ceiling void'),
    table([('Модель', 'Model'), ('Повітря', 'Air'), ('Холод, кВт', 'Cool, kW'), ('Тепло, кВт', 'Heat, kW'), ('Двигун', 'Motor'), ('дБ(А)', 'dB(A)')], rows, 'gl c sm nw'),
    note('Висока швидкість. Холод: вода 7 °C, Δt 5 K, 27/19 °C; тепло: вода на вході 50 °C, 20 °C. Корпус 915×290×233 мм (250–400), 1072×315×237 (500–600). ТП MKG (2024-08).',
         'High speed. Cooling: 7 °C water, Δt 5 K, 27/19 °C; heating: 50 °C entering water, 20 °C. Body 915×290×233 mm (250–400), 1072×315×237 (500–600). MKG TP (2024-08).'),
    wimg('wall', 150, ('MKG, панель типу A', 'MKG, type A panel')),
    card('Особливості', 'Features', [('Вбудований 3-ходовий клапан — менше вузлів на місці.', 'Built-in 3-way valve: fewer parts on site.'),
                                     ('Підключення труб ліворуч, праворуч або ззаду.', 'Pipes left, right or rear.'),
                                     ('Найтихіші в лінійці: 30–40 дБ(А) на максимумі.', 'The quietest in the range: 30–40 dB(A) at maximum.'),
                                     ('ІЧ-пульт R51/E у комплекті; дротовий KJR-29B і центральний CCM30 — опція.', 'R51/E IR remote included; KJR-29B wired and CCM30 central are options.')], 'sm2')), 'fill')

# ================================================================ 16 Divider design
S('<div class="center">%s<h1 class="a" style="margin-top:46px">%s</h1><p class="lead a" style="margin-top:28px">%s</p></div>' % (
    tag('Частина 2', 'Part 2', 'grad'), T('Підбір <span class="c">фанкойла</span>', 'Selecting <span class="c">a fan coil</span>'),
    T('Номінал із таблиці — лише відправна точка: перераховуємо на свої температури, швидкість і шум', 'The catalogue rating is only a starting point: recalculate for your temperatures, speed and noise')), 'divider')

# ================================================================ 17 Rating conditions
S('''%s%s%s%s''' % (
    st('des', ('умови', 'conditions')), h2('Порівнюйте фанкойли лише за однакових умов', 'Compare fan coils only under equal conditions'),
    table([('Серія', 'Series'), ('Холод', 'Cooling'), ('Тепло: вода', 'Heating: water'), ('Тепло: повітря', 'Heating: air')], [
        ['MKD, MKA-RA, MKG', '7 / 12 °C · 27 / 19 °C', ('на вході 50 °C, витрата як у холоді', '50 °C in, flow as in cooling'), '20 °C'],
        ['MKT3-CL', '7 / 12 °C · 27 / 19,5 °C', ('на вході 60 °C', '60 °C in'), '21 °C'],
        ['MKH2-R3', '7 / 12 °C · 27 / 19 °C', '!45 / 40 °C', '20 °C'],
        [('MKA-V…F, MKT4…F, MKH2…F (4 труби)', 'MKA-V…F, MKT4…F, MKH2…F (4-pipe)'), '7 / 12 °C · 27 / 19 °C', '65 / 55 °C', '20 °C']], 'gl sm'),
    '<div class="grid g3 a" style="gap:20px;margin-top:24px">%s%s%s</div>' % (
        kpi(('9,66 кВт', '9.66 kW'), 'MKA-600RA у каталозі: вода на вході 50 °C', 'MKA-600RA in the catalogue: 50 °C entering water'),
        kpi(('7,9 кВт', '7.9 kW'), 'та сама касета при воді 45 °C від теплового насоса (Δt 6 K)', 'the same cassette at 45 °C water from a heat pump (Δt 6 K)'),
        kpi(('−18 %', '−18 %'), 'різниця лише через умови, а не через блок', 'the difference is only conditions, not the unit'))) +
    note('Умови — з приміток до таблиць ТП і каталогу 2026. Охолодження у всіх серій однакове, тепло — ні: перед порівнянням перерахуйте на ваші температури за таблицями продуктивності.',
         'Conditions come from the notes to the TP and 2026 catalogue tables. Cooling is the same for all series, heating is not: recalculate to your temperatures with the performance tables first.'), 'fill')

# ================================================================ 18 Heating vs water temperature
mx = max(v for t, v in HEAT600)
bars = '<div class="abw a8">' + ''.join('<div class="ab%s"><b>%s</b><i style="--h:%d%%"></i><em>%d °C</em></div>' % (' hl' if t == 45 else '', U(f1(v)), round(v / mx * 92), t) for t, v in HEAT600) + '</div>'
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:34px;align-items:start"><div class="card"><h3>%s</h3>%s</div><div>%s%s</div></div>''' % (
    st('des', ('тепло', 'heating')), h2('Тепло фанкойла залежить від температури води', 'Fan coil heat depends strongly on water temperature'),
    T('MKA-600RA, кВт · повітря 20 °C, Δt 6 K', 'MKA-600RA, kW · air 20 °C, Δt 6 K'), bars,
    DOC('doc_heat', 'Таблиця теплопродуктивності MKA-600(E), ТП Midea, с. 34', 'MKA-600(E) heating table, Midea TP, p. 34', 220),
    card('Що це означає', 'What it means', [('Від котла (70 °C) касета дає 17,3 кВт, від теплового насоса (45 °C) — 7,9 кВт, при 35 °C — лише 4,2 кВт.', 'From a boiler (70 °C) the cassette gives 17.3 kW, from a heat pump (45 °C) 7.9 kW, at 35 °C only 4.2 kW.'),
                                             ('З ТН у 2-трубній системі розмір фанкойла часто визначає саме опалення, а не охолодження.', 'With a HP in a 2-pipe system, heating rather than cooling often sizes the fan coil.'),
                                             ('Нижча температура води — вищий COP теплового насоса (урок 12), тож шукаємо баланс.', 'Lower water temperature means a higher HP COP (lesson 12), so look for a balance.')], 'sm2')), 'fill')

# ================================================================ 19 Cooling: total vs sensible
mx = max(c for t, c, s in COOL600)
bars = '<div class="abw a5c">' + ''.join('<div class="ab%s"><b>%s</b><i style="--h:%d%%"><u style="--s:%d%%"></u></i><em>%d °C</em><small>%s</small></div>' % (
    ' hl' if t == 7 else '', U(fmt(c, 2)), round(c / mx * 92), round(s / c * 100), t, T('явна ' + fmt(s, 2), 'sens. ' + fmt(s, 2).replace(',', '.'))) for t, c, s in COOL600) + '</div>'
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:34px;align-items:start"><div class="card"><h3>%s</h3>%s</div><div>%s%s</div></div>''' % (
    st('des', ('холод', 'cooling')), h2('Холод: повна і явна потужність', 'Cooling: total and sensible capacity'),
    T('MKA-600RA, кВт · повітря 27/19 °C, Δt 5 K, вода на вході', 'MKA-600RA, kW · air 27/19 °C, Δt 5 K, entering water'), bars,
    card('Повна = явна + прихована', 'Total = sensible + latent', [('Явна потужність знижує температуру повітря, прихована — осушує (конденсат). Тепловтрати від людей, сонця, техніки — це переважно явне навантаження.', 'Sensible capacity cools the air, latent capacity dries it (condensate). Gains from people, sun and equipment are mostly sensible.'),
                                                                 ('Підбирайте фанкойл і за повною, і за явною потужністю.', 'Select the fan coil on both total and sensible capacity.')], 'sm2'),
    card('Тепліша вода', 'Warmer water', [('При 13 °C на вході повна = явна: фанкойл не осушує, конденсату майже немає. Так працюють «сухі» системи, але потужність удвічі менша.', 'At 13 °C entering water total = sensible: no dehumidification, almost no condensate. That is a “dry” system, but capacity halves.')], 'sm2')) +
    note('Світла частина стовпця — явна потужність. Дані — таблиця холодопродуктивності MKA-600R(E), ТП Midea, с. 24.', 'The light part of each bar is sensible capacity. Data: MKA-600R(E) cooling table, Midea TP, p. 24.'), 'fill')

# ================================================================ 20 Speed and noise
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:34px;align-items:start"><div>%s%s</div><div>%s%s</div></div>''' % (
    st('des', ('швидкість і шум', 'speed and noise')), h2('Швидкість вентилятора і шум', 'Fan speed and noise'),
    table([('MKA', 'MKA'), ('Висока', 'High'), ('Середня', 'Medium'), ('Низька', 'Low')], [
        [('600: холод повна / явна', '600: total / sensible'), '1 / 1', '0,83 / 0,80', '0,69 / 0,65'],
        [('750: холод повна / явна', '750: total / sensible'), '1 / 1', '0,80 / 0,78', '0,67 / 0,64'],
        [('600: тепло', '600: heating'), '1', '0,79', '0,64'],
        [('600: шум, дБ(А)', '600: noise, dB(A)'), '45', '41', '36'],
        [('750: шум, дБ(А)', '750: noise, dB(A)'), '46', '42', '37']], 'gl c sm'),
    note('Коефіцієнти корекції та шум — ТП касет MKA, с. 5 і 29–34.', 'Correction factors and noise: MKA cassette TP, p. 5 and 29–34.'),
    card('Практика підбору', 'Selection practice', [('Підбирайте на середній швидкості: запас на пікові дні і тихіша робота більшість часу.', 'Select at medium speed: reserve for peak days and quieter operation most of the time.'),
                                                    ('Явна потужність при зниженні швидкості падає швидше за повну.', 'Sensible capacity falls faster than total when speed drops.'),
                                                    ('Орієнтири шуму (загальна практика): спальня і номер готелю — до 30–35 дБ(А), кабінет і переговорна — до 35–40, open space — до 40–45.', 'Noise guides (general practice): bedroom and hotel room up to 30–35 dB(A), office and meeting room up to 35–40, open space up to 40–45.')], 'sm2'),
    warn('Каталожний шум — звуковий тиск у безлунній камері. У реальній кімнаті з відбиттям і решітками буде голосніше.', 'Catalogue noise is sound pressure in an anechoic room. A real room with reflections and grilles will be louder.')), 'fill')

# ================================================================ 21 Selection example
S('''%s%s<div class="split" style="grid-template-columns:1.05fr .95fr;gap:34px;align-items:start"><div>%s%s</div><div class="kp a">%s%s%s%s</div></div>''' % (
    st('fin', ('приклад', 'example')), h2('Приклад: кабінет, касета, тепловий насос', 'Example: an office, a cassette, a heat pump'),
    card('Вихідні дані', 'Input data', [('Холод: повна %s кВт, явна %s кВт; тепло %s кВт.' % (f1(LQ), f1(LS), f1(LH)), 'Cooling: total %s kW, sensible %s kW; heating %s kW.' % (f1(LQ).replace(',', '.'), f1(LS).replace(',', '.'), f1(LH).replace(',', '.'))),
                                        ('Вода від ТН: 7/12 °C влітку, 45/40 °C взимку; 2 труби; підвісна стеля, шум до 42 дБ(А).', 'HP water: 7/12 °C in summer, 45/40 °C in winter; 2-pipe; suspended ceiling, noise up to 42 dB(A).')], 'sm2'),
    table([('Варіант', 'Option'), ('Повна', 'Total'), ('Явна', 'Sens.'), ('Шум', 'Noise'), ('Висновок', 'Result')], [
        [('MKA-600RA · висока', 'MKA-600RA · high'), U(fmt(A600[0], 2)), U(fmt(A600[1], 2)), '45', ('-голосно', '-too loud')],
        [('MKA-600RA · середня', 'MKA-600RA · medium'), U(fmt(A600M[0], 2)), U(fmt(A600M[1], 2)), '41', ('-мало явної', '-low sensible')],
        [('!MKA-750RA · середня', '!MKA-750RA · medium'), '!' + fmt(A750M[0], 2), '!' + fmt(A750M[1], 2), '!42', ('+підходить', '+fits')]], 'gl c sm'),
    kpi(('%s / %s кВт' % (fmt(A750M[0], 1), fmt(A750M[1], 1)), '%s / %s kW' % (fmt(A750M[0], 1).replace(',', '.'), fmt(A750M[1], 1).replace(',', '.'))), 'холод MKA-750RA на середній: ≥ 4,5 / 3,5 кВт', 'MKA-750RA cooling at medium: ≥ 4.5 / 3.5 kW'),
    kpi(('%s кВт' % fmt(H750_45, 1), '%s kW' % fmt(H750_45, 1).replace(',', '.')), 'тепло при воді 45 °C на середній (9,5 × 0,78) ≥ 4,0 кВт', 'heating at 45 °C water, medium (9.5 × 0.78) ≥ 4.0 kW'),
    kpi(('%s м³/год' % fmt(GW, 2), '%s m³/h' % fmt(GW, 2).replace(',', '.')), 'витрата води при Δt 5 K: G = Q · 3600 / (4,187 · Δt · 1000)', 'water flow at Δt 5 K: G = Q · 3600 / (4.187 · Δt · 1000)', 'sm'),
    kpi(('42 дБ(А)', '42 dB(A)'), 'на середній швидкості — у межах вимоги', 'at medium speed, within the limit', 'sm')), 'fill')

# ================================================================ 22 Hydraulics
S('''%s%s<div class="grid g3 a" style="gap:22px;align-items:start">%s%s%s</div>''' % (
    st('des', ('гідравліка', 'hydraulics')), h2('Гідравліка фанкойльної системи', 'Fan coil system hydraulics'),
    card('Клапани', 'Valves', [('3-ходовий: вода обходить фанкойл, витрата в мережі майже постійна — простий насос без частотника.', '3-way: water bypasses the unit, network flow stays almost constant: a simple fixed-speed pump.'),
                               ('2-ходовий: витрата змінюється — потрібен насос з частотним регулюванням і перепускний клапан або буфер.', '2-way: flow varies: you need a variable-speed pump and a bypass valve or buffer.'),
                               ('Плата керує клапаном on/off, а з опцією 0–10 В — пропорційно.', 'The board drives the valve on/off, or proportionally with the 0–10 V option.')], 'sm2'),
    card('Балансування', 'Balancing', [('Без балансування ближні фанкойли «крадуть» воду в дальніх.', 'Without balancing, near units steal water from far ones.'),
                                       ('Попутна схема (Тіхельмана) або балансувальні клапани на гілках і приладах.', 'Reverse return (Tichelmann) or balancing valves on branches and units.'),
                                       ('Втрати тиску в ТО фанкойла — з таблиць (MKA-600: 23,8 кПа при номінальній витраті).', 'Unit coil pressure drop from the tables (MKA-600: 23.8 kPa at rated flow).')], 'sm2'),
    card('Обв’язка приладу', 'Unit connection', [('Запірні крани на вході і виході, фільтр на подачі, гнучкі підводки.', 'Isolation valves in and out, a strainer on the supply, flexible hoses.'),
                                                 ('Повітровідвідник і зливний кран — уже на ТО фанкойла.', 'Air vent and drain cock are already on the unit coil.'),
                                                 ('Труби і корпуси клапанів — в ізоляції від конденсату (EPDM/PE від 10 мм).', 'Insulate pipes and valve bodies against condensate (EPDM/PE, 10 mm min).')], 'sm2')) +
    warn('Холодна вода 7 °C: будь-яка неізольована ділянка труби чи клапана над стелею дає конденсат і плями на стелі.', '7 °C chilled water: any uninsulated pipe or valve above the ceiling drips condensate and stains the ceiling.') +
    note('Тип клапана, балансування і насос — загальна інженерна практика; ізоляція 10 мм, повітровідвідник і зливний кран — з ТП MKH.', 'Valve type, balancing and pump are general engineering practice; 10 mm insulation, air vent and drain cock come from the MKH TP.'), 'fill')

# ================================================================ 23 Controls
S('''%s%s<div class="split" style="grid-template-columns:1.15fr .85fr;gap:30px;align-items:start"><div>%s</div><div>%s%s</div></div>''' % (
    st('des', ('керування', 'controls')), h2('Керування: від пульта до BMS', 'Controls: from a remote to BMS'),
    table([('Рівень', 'Level'), ('Що використати', 'What to use'), ('Серії', 'Series')], [
        [('Пульт ДК', 'IR remote'), ('у комплекті (R51/E, ІЧ з LED-дисплеєм)', 'included (R51/E, IR with LED display)'), 'MKA-RA, MKD, MKG'],
        [('Дротовий пульт', 'Wired controller'), 'KJR-29B, KJR-18B/E, KJRP-86…', ('усі; у MKA-V — пульти V8 RM12F1, WDC3-86S', 'all; MKA-V uses V8 RM12F1, WDC3-86S')],
        [('Центральний контролер', 'Central controller'), ('порт XYE → CCM30 (до 64 блоків, лінія до 1200 м)', 'XYE port → CCM30 (up to 64 units, line up to 1200 m)'), ('касетні, MKG; канальні — через FCU KIT', 'cassettes, MKG; ducted via FCU KIT')],
        ['BMS', ('порт PQE, Modbus RTU (опція)', 'PQE port, Modbus RTU (option)'), ('MKA, MKA-V, MKT з FCU KIT', 'MKA, MKA-V, MKT with FCU KIT')],
        [('Клапан', 'Valve'), ('on/off стандарт; 0–10 В — опція', 'on/off standard; 0–10 V option'), ('MKA, MKA-V', 'MKA, MKA-V')]], 'gl sm'),
    '<div class="a card wbg2 pim"><div class="mrow">%s%s</div><p class="cap">%s</p></div>' % (img('ctl_kjr18', 190), img('ctl_kjrp86', 190), T('KJR-18B/E і KJRP-86… (ТП MKH)', 'KJR-18B/E and KJRP-86… (MKH TP)')),
    card('Функції плати', 'Board functions', [('Захист від холодного дуття взимку, автоперезапуск, «Слідуй за мною» (датчик у пульті).', 'Cold-draft protection in winter, auto-restart, Follow Me (sensor in the remote).'),
                                              ('Після досягнення уставки клапан закривається, вентилятор працює за алгоритмом.', 'At setpoint the valve closes and the fan follows its algorithm.')], 'sm2')), 'fill')

# ================================================================ 24 Installation
S('''%s%s<div class="split" style="grid-template-columns:1fr 1fr;gap:30px;align-items:start"><div>%s%s</div><div>%s%s</div></div>''' % (
    st('des', ('монтаж', 'installation')), h2('Монтаж касети: розміри, зазори, дренаж', 'Cassette installation: dimensions, clearances, drain'),
    DOC('doc_dims', 'Розміри MKA і висота стелі 4,0–2,5 м; міжстельовий простір ≥ 330 мм (ТП MKA, с. 43)', 'MKA dimensions and 4.0–2.5 m ceiling height; ceiling void ≥ 330 mm (MKA TP, p. 43)', 300),
    DOC('doc_clear', 'Відстані від стін ≥ 1000 мм; розміри A–F підключень (ТП MKA, с. 43)', 'Clearances from walls ≥ 1000 mm; connection dimensions A–F (MKA TP, p. 43)', 240),
    DOC('doc_drain', 'Дренаж: ухил ≥ 1/100, опори кожні 0,8–1,0 м, вертикальний підйом одразу біля блока (рис. 13.11–13.12, ТП MKA, с. 45)', 'Drain: slope ≥ 1/100, supports every 0.8–1.0 m, vertical lift right next to the unit (fig. 13.11–13.12, MKA TP, p. 45)', 330),
    card('Ще важливо', 'Also important', [('Труба дренажу ПВХ 32 мм (MKA), сифон перед каналізацією, перевірка проливом води.', 'PVC drain pipe 32 mm (MKA), a trap before the sewer, test by pouring water.'),
                                          ('Корпус — точно за рівнем: перекіс заважає стоку з піддона.', 'Level the body exactly: a tilt stops the pan draining.')], 'sm2')), 'fill')

# ================================================================ 25 Checklist
chk = [('Тип системи: 2 труби з перемиканням сезону чи 4 труби (одночасно холод і тепло)', 'System type: 2-pipe changeover or 4-pipe (simultaneous cooling and heating)'),
       ('Температури води від джерела: 7/12 °C влітку; 35–50 °C від ТН чи 65–70 °C від котла', 'Source water temperatures: 7/12 °C in summer; 35–50 °C from a HP or 65–70 °C from a boiler'),
       ('Повна і явна холодопродуктивність та тепло — з таблиць Midea при ваших температурах', 'Total and sensible cooling and heating from Midea tables at your temperatures'),
       ('Швидкість (середня), шум для типу приміщення, статичний тиск для канальних', 'Speed (medium), noise for the room type, static pressure for ducted units'),
       ('Тип корпусу під стелю і інтер’єр: касета, канальний, MKH, настінний', 'Casing for the ceiling and interior: cassette, ducted, MKH, wall'),
       ('Клапан 2- чи 3-ходовий, насос, балансування, втрати тиску ТО', 'Valve 2- or 3-way, pump, balancing, coil pressure drop'),
       ('Дренаж: насос, ухил, сифон; ізоляція труб і клапанів', 'Drain: pump, slope, trap; insulate pipes and valves'),
       ('Керування: пульт, CCM, Modbus/BMS, FCU KIT для канальних', 'Controls: remote, CCM, Modbus/BMS, FCU KIT for ducted units')]
S('%s%s<div class="tk a">%s</div>' % (st('fin', ('чек-лист', 'checklist')), h2('Чек-лист проєктувальника', 'Designer checklist'),
    ''.join('<div class="ti"><em>✓</em><p>%s</p></div>' % T(u, e) for u, e in chk)), 'fill')

# ================================================================ 26 Takeaways
take = [('Фанкойл — кінцевий прилад водяної системи з чилером або тепловим насосом; у будівлі лише вода.', 'A fan coil is the terminal unit of a water system with a chiller or heat pump; only water inside the building.'),
        ('У Ромстал шість серій: касети MKD, MKA, MKA-V (DC, 4 труби), канальні MKT3/MKT4, MKH2, настінні MKG.', 'Romstal has six series: MKD, MKA and MKA-V (DC, 4-pipe) cassettes, MKT3/MKT4 ducted, MKH2, MKG wall.'),
        ('2 труби — один режим на будівлю; 4 труби — кожна кімната обирає холод чи тепло.', '2-pipe: one mode per building; 4-pipe: each room chooses cooling or heating.'),
        ('DC-двигун: у ~3 рази менше електрики на вентилятор, 7 швидкостей, на 10 дБ(А) тихіше.', 'DC motor: ~3 times less fan electricity, 7 speeds, 10 dB(A) quieter.'),
        ('Тепло в каталозі дають за різних умов (45, 50, 60, 65 °C): порівнюйте лише за таблицями при своїх температурах.', 'Catalogue heating uses different conditions (45, 50, 60, 65 °C): compare only via tables at your temperatures.'),
        ('Підбір: повна і явна потужність на середній швидкості, шум, потім гідравліка, дренаж і керування.', 'Selection: total and sensible capacity at medium speed, noise, then hydraulics, drain and controls.')]
S('%s%s<div class="tk a">%s</div>' % (tag('Висновки', 'Conclusions'), h2('Ключові висновки', 'Key takeaways'),
    ''.join('<div class="ti"><em>%d</em><p>%s</p></div>' % (i + 1, T(u, e)) for i, (u, e) in enumerate(take))))

# ================================================================ 27 Q&A
S('<div class="center">%s<h1 class="a" style="margin-top:50px">%s</h1><p class="lead a" style="margin-top:30px">%s</p></div>' % (
    tag('15 хвилин', '15 minutes', 'grad'), T('Запитання <span class="c">і тест</span>', 'Questions <span class="c">and test</span>'),
    T('Спочатку відповідаємо на ваші запитання, потім тест на 10 запитань.', 'First your questions, then a 10-question test.')), 'divider')

# ================================================================ 28 Thanks
S('<div class="center"><h1 class="a">%s</h1><p class="lead a" style="margin-top:30px">%s</p><div class="a" style="margin-top:60px"><span class="logo big"><img src="%s"></span></div></div>' % (
    T('Дякуємо!', 'Thank you!'), T('Каталог фанкойлів Midea 2026, технічні посібники, BIM/CAD і підбір під ваш об’єкт — у техвідділі і у вашого менеджера Ромстал.',
                                  'The Midea fan coil catalogue 2026, technical manuals, BIM/CAD and selection for your project are available from the technical department and your Romstal manager.'), LOGO), 'divider')

CSS = ''.join(open(os.path.join(HERE, f)).read() for f in ('deck.css', 'lesson0.css', 'lesson3.css', 'lesson5.css', 'lesson6.css', 'lesson7.css', 'lesson9.css', 'lesson11.css', 'lesson13.css', 'lesson14.css'))
JS = open(os.path.join(HERE, 'deck.js')).read().replace(
    '<span class="l-uk">Урок 0 · Що таке VRF-система</span><span class="l-en">Lesson 0 · What is a VRF system</span>',
    '<span class="l-uk">Урок 13 · Фанкойли Midea</span><span class="l-en">Lesson 13 · Midea fan coils</span>')
assert 'Урок 13' in JS
html = '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Урок 13. Фанкойли Midea</title>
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
print('slides', len(slides), 'bytes', len(html), 'A750M', A750M, 'A600M', A600M, 'H750_45', H750_45, 'GW', round(GW, 3))
