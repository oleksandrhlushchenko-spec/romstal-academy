"""Українські версії вирізаних рисунків: замазує англійські написи (координати з fig_lines.json, отриманого з pdftotext -bbox-layout,
або вручну для растрових схем) і пише український текст шрифтом Montserrat (з assets/font.css). Результат: img/uk_<ім'я>.webp"""
import re, base64, io, sys, json
from PIL import Image, ImageDraw, ImageFont
SRC = '/mnt/project-files/lesson12/src/'
LINES = json.load(open(SRC + 'fig_lines.json'))   # text lines of each crop, pixel boxes (made from pdftotext -bbox-layout)
lines = lambda k: LINES.get(k, [])
css = open(SRC + 'assets/font.css').read()
W2 = [base64.b64decode(f) for f in re.findall(r"url\(data:font/woff2;base64,([^)]+)\)", css)]
CYR, LAT = W2[1], W2[3]
DJV = open('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 'rb').read()   # ≤ ≥ are not in the Montserrat subsets
_fc = {}
def font(data, size, wt):
    k = (id(data), size, wt)
    if k not in _fc:
        f = ImageFont.truetype(io.BytesIO(data), size)
        try: f.set_variation_by_axes([wt])
        except Exception: pass
        _fc[k] = f
    return _fc[k]
def runs(t):
    out = []
    for ch in t:
        if ch == '’': ch = "'"   # the font subsets have no U+2019
        c = CYR if 'Ѐ' <= ch <= 'ӿ' else DJV if ch in '≤≥' else LAT
        if out and out[-1][0] is c: out[-1][1] += ch
        else: out.append([c, ch])
    return out
def width(t, size, wt):
    return sum(font(c, size, wt).getlength(s) for c, s in runs(t))
def draw_text(d, x, y, t, size, wt, fill):
    for c, s in runs(t):
        f = font(c, size, wt); d.text((x, y), s, font=f, fill=fill); x += f.getlength(s)
def bgcol(im, b):
    x0, y0, x1, y1 = b; px = []
    for x in range(max(0, x0 - 3), min(im.width, x1 + 3), 2):
        for y in (max(0, y0 - 3), min(im.height - 1, y1 + 2)):
            px.append(im.getpixel((x, y)))
    px.sort(key=lambda p: sum(p)); return px[len(px) // 2]
def fgcol(im, b, bg):
    best, bd = (0, 0, 0), -1
    for x in range(max(0, b[0]), min(im.width, b[2]), 2):
        for y in range(max(0, b[1]), min(im.height, b[3]), 2):
            p = im.getpixel((x, y)); dd = sum(abs(p[i] - bg[i]) for i in range(3))
            if dd > bd: best, bd = p, dd
    return best
def put(im, d, b, t, align='l', wt=None, maxw=None, fill=None, bg=None, size=None):
    b = [int(v) for v in b]
    bg = bg or bgcol(im, b); fg = fill or fgcol(im, b, bg)
    d.rectangle((b[0] - 2, b[1] - 1, b[2] + 2, b[3] + 1), fill=bg)
    h = b[3] - b[1]; size = size or max(9, int(h * 0.78)); wt = wt or (650 if h > 34 else 500)
    room = maxw or (max(b[2] - b[0], 170) if align == 'c' else b[2] - b[0])
    while width(t, size, wt) > room * 1.25 and size > 9: size -= 1
    w = width(t, size, wt)
    if w > b[2] - b[0]:   # widen the plate if the text is longer than the original
        extra = w - (b[2] - b[0]); 
        if align == 'c': d.rectangle((b[0] - extra / 2 - 2, b[1] - 1, b[2] + extra / 2 + 2, b[3] + 1), fill=bg)
        else: d.rectangle((b[0] - 2, b[1] - 1, b[0] + w + 3, b[3] + 1), fill=bg)
    x = b[0] if align == 'l' else ((b[0] + b[2]) / 2 - w / 2 if align == 'c' else b[2] - w)
    draw_text(d, x, b[1] + (h - size * 1.2) / 2, t, size, wt, fg)

# text per figure: english line -> ukrainian (a list is used in order of appearance, top to bottom)
TR = {
 'doc_hx310': {'E-box volume': 'Об’єм щита', 'reduced': 'менший на', 'Heat exchanger': 'Теплообмінник', 'area increased': 'більший на'},
 'doc_zones': {'Function Zone:': 'Функціональна зона:', 'No environmental': 'Захист від', 'interference': 'середовища', 'Flip - up cover and inspection window': 'Відкидна кришка й оглядове віконце',
               'External wiring, easy installation': 'Зовнішні клеми, простий монтаж', 'Drive Zone:': 'Приводна зона:', 'No PCB contact': 'Плати закриті',
               'IP68 fully sealed housing': 'Герметичний корпус IP68', 'Power Zone:': 'Силова зона:', 'No wire contact': 'Дроти закриті', 'Non-neutral line, simplify the installation': 'Без нейтралі, простіший монтаж'},
 'doc_svbox': {'Refrigerant shut-off Device': 'Пристрій відсічення фреону (SV box)'},
 'doc_pcc': {'Phase-Change Refrigerant Cooling': 'Охолодження хладагентом', 'The V9 VRF adopts dual EXVs in the refrigerant heat': 'У V9 два ЕРВ на ділянці охолодження',
             'dissipation section, which enables dual precise': 'електроніки точно керують витратою', 'control over the flow rate and temperature of the': 'і температурою хладагенту,', 'cooling refrigerant.': 'що охолоджує щит.'},
 'doc_topo': {'Daisy chain connection': 'Шлейф', 'Tree connection': 'Дерево', 'Star connection': 'Зірка', 'Traditional daisy chain': 'Звичайний шлейф', 'connection': '(традиційно)',
              'Ring connection': 'Кільце', 'Continue operating': 'Працює далі', 'in case of disconnection': 'при обриві лінії', 'V9 wiring connection': 'З’єднання V9'},
 'doc_power': {'Power supply': 'Живлення', 'Breaker': 'Автомат'},
 'doc_odus': {'Outdoor': 'Зовнішній', 'Unit': 'блок'},
 'doc_idus': {'Cassette': ['Касетні', 'касета', 'касета', 'касета'], 'Duct': ['Канальні', 'канальний'], 'One-way': '1-потокова', 'Two-way': '2-потокова', 'Compact': 'Компактна', 'Four-way Cassette': '4-потокова касета',
              'Four-way': '4-потокова', 'Arc': 'Arc', 'Medium Static': 'Середньонапірний', 'High Static': 'Високонапірний', 'Pressure Duct': ['канальний', 'канальний'],
              'Wall Mounted': ['Настінні', 'Настінний'], 'Ceiling & Floor': ['Підлогово-стельові', 'Підлогово-стельовий'], 'Floor Standing': 'Підлогові', 'Fresh Air': ['Блок свіжого', 'Блок свіжого'],
              'Processing Unit': ['повітря', 'повітря'], 'Exposed type': ['Відкритий', 'Відкритий'], '(front air return)': '(забір спереду)', '(bottom air return)': '(забір знизу)', 'Concealed type': 'Прихований'},
 'doc_ctrls': {'Wireless Remote Controllers': 'Бездротові пульти', 'Wired Remote Controllers': 'Дротові пульти', 'Centralized Controllers': 'Центральні контролери', 'BMS Gateways': 'Шлюзи BMS',
               'Network Control System': 'Мережева система керування', 'Bluetooth Module': 'Модуль Bluetooth', 'IMMPro II software': 'IMMPro II: ПЗ', 'IMMPro II hardware': 'IMMPro II: обладнання'},
 'doc_cool': {'Figure 2-3.1: 8-16HP refrigerant flow during cooling operation': 'Рис. 2-3.1: потік хладагенту в модулі 8–16 HP при охолодженні', 'Note:': 'Примітка:'},
}
CENTER = {'doc_topo', 'doc_power', 'doc_idus', 'doc_ctrls', 'doc_odus'}
# raster figures / extra plates: (box, text, align)
MAN = {
 'doc_cool': [((82, 41, 310, 56), 'Високі температура і тиск, газ', 'l'), ((82, 57, 310, 73), 'Високі температура і тиск, рідина', 'l'), ((82, 73, 310, 89), 'Низькі температура і тиск, газ', 'l')],
 'doc_heat': [((0, 0, 700, 16), '', 'l'), ((0, 636, 1044, 690), '', 'l'), ((82, 25, 310, 40), 'Високі температура і тиск, газ', 'l'), ((82, 41, 310, 56), 'Високі температура і тиск, рідина', 'l'), ((82, 57, 310, 73), 'Низькі температура і тиск, газ', 'l')],
}
# multi-line labels on raster figures: box, text ('\n' = new line, leading '*' = bold line), size, align,
# optional poly (blank only inside it, e.g. a decision diamond), w (max text width), rot (90 = read bottom-up)
B = lambda box, t, sz=15, al='c', **kw: dict(box=box, t=t, sz=sz, al=al, **kw)
def dia(cx, cy, hw, hh, m=4):
    return dict(poly=_dia(cx, cy, hw, hh, m), out=_dia(cx, cy, hw, hh, 0))
def quad(pts, k=.92):   # explicit diamond corners (when its halves differ)
    cx = sum(p[0] for p in pts) / 4; cy = sum(p[1] for p in pts) / 4
    return dict(poly=[(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in pts], out=pts)
def _dia(cx, cy, hw, hh, m):   # diamond shrunk by m px perpendicular to its edges
    L = (hw * hw + hh * hh) ** .5; ix, iy = m * L / hh, m * L / hw
    return [(cx - hw + ix, cy), (cx, cy - hh + iy), (cx + hw - ix, cy), (cx, cy + hh - iy)]
BLK = {
 'doc_flow': [
  B((16, 13, 308, 69), 'Перевірка, чи відповідає\nнайменше приміщення\nвимогам'),
  B((16, 110, 308, 167), 'Розрахуйте mmax і mrel для\nкожного порту SV box\n(див. крок 2 у тексті)'),
  B((322, 206, 365, 229), 'НІ', 14), B((178, 289, 222, 305), 'ТАК', 14),
  B((412, 126, 703, 262), '1. Збільште площу найменшого\n    приміщення.\n2. Або зменште потужність\n    підключених ВБ.\n3. Або скоротіть трубопровід між SV\n    і ВБ.\n4. Або розділіть ВБ між 2 окремими\n    портами.', 15, 'l'),
  B((16, 322, 308, 364), 'Визначте додатковий заряд\nдля інших компонентів'),
  B((414, 357, 704, 402), 'Розділіть систему на менші\nнезалежні системи'),
  B((16, 407, 308, 449), 'Визначте загальний заряд\nхолодоагенту в системі'),
  B((572, 444, 610, 462), 'НІ', 14), B((322, 496, 365, 514), 'НІ', 14), B((708, 496, 755, 514), 'ТАК', 14),
  B((40, 510, 285, 545), 'Загальний заряд ≤ 79,82 кг', 15, **dia(161, 527, 151, 36)),
  B((440, 492, 680, 566), 'Чи можна встановити\nSV box у машинному\nзалі або надворі?', 14, **dia(557, 528, 152, 50)),
  B((172, 568, 214, 586), 'ТАК', 14), B((322, 608, 365, 628), 'НІ', 14), B((178, 689, 222, 706), 'ТАК', 14),
  B((30, 600, 294, 688), 'SV вище землі, площа\nприміщення SV ≥ Amin,\nвисота монтажу > 1,8 м', 13, **quad([(12, 639), (162, 589), (311, 639), (162, 697)])),
  B((16, 724, 309, 773), '*SV box:\nбез додаткових заходів безпеки', 15),
  B((410, 718, 703, 787), '*SV box:\nмеханічна вентиляція\nу корпусі приладу', 15),
  B((772, 718, 1065, 787), '*SV box:\nу машинному залі\nабо надворі', 15),
  B((20, 818, 300, 848), 'Початок монтажу', 15)],
 'doc_pipe': [
  B((180, 33, 440, 82), '*ЗОВНІШНІ БЛОКИ\n*(один або кілька блоків)', 17, 'l'),
  B((720, 62, 905, 84), '*ВНУТРІШНІ БЛОКИ', 17, 'l'),
  B((255, 97, 640, 119), 'Примітка: у дужках вказано потужність', 15, 'l'),
  B((103, 316, 323, 342), 'Перший розгалужувач', 17, 'l'),
  B((412, 364, 790, 386), 'Макс. еквівалентна довжина однієї траси', 17, 'l'),
  B((412, 394, 900, 440), 'Макс. довжина від першого розгалужувача\nдо найдальшого ВБ', 17, 'l'),
  B((106, 450, 260, 469), '*ПОЗНАЧЕННЯ', 14, 'l', bg=None),
  B((155, 480, 272, 501), 'Розгалужувач', 13, 'l', bg=None),
  B((155, 555, 272, 575), 'Внутр. блок', 13, 'l', bg=None),
  B((510, 584, 880, 632), 'Макс. довжина від SV box\nдо ВБ після нього — 40 м', 17, 'l'),
  B((4, 240, 54, 628), 'Макс. перепад висот між ВБ\nі ЗБ — 110 м', 17, rot=90),
  B((960, 196, 992, 682), 'Макс. перепад висот між ВБ', 17, rot=90)],
}
def block(im, d, s):
    x0, y0, x1, y1 = s['box']; rot = s.get('rot')
    bg = bgcol(im, s['box']) if 'bg' in s else (255, 255, 255); fg = (25, 25, 25)
    d.rectangle((x0, y0, x1, y1), fill=bg)
    if s.get('poly'):   # redraw the diamond edges, only inside the blanked box
        t = im.copy(); ImageDraw.Draw(t).polygon(s['out'], outline=(20, 20, 20), width=2); im.paste(t.crop((x0, y0, x1 + 1, y1 + 1)), (x0, y0))
    W, H = (y1 - y0, x1 - x0) if rot else (x1 - x0, y1 - y0)
    ls = s['t'].split('\n'); sz = s['sz']
    wt = lambda l: 700 if l.startswith('*') else 500
    tx = lambda l: l.lstrip('*')
    while sz > 9 and (max(width(tx(l), sz, wt(l)) for l in ls) > s.get('w', W - 4) or len(ls) * sz * 1.25 > H + 2): sz -= 1
    tile = Image.new('RGB', (W, H), bg); td = ImageDraw.Draw(tile); lh = sz * 1.25
    y = (H - lh * len(ls)) / 2
    for l in ls:
        w = width(tx(l), sz, wt(l)); x = 2 if s['al'] == 'l' else (W - w) / 2
        draw_text(td, x, y + (lh - sz * 1.2) / 2, tx(l), sz, wt(l), fg); y += lh
    if rot:
        tile = tile.rotate(90, expand=True)
    if s.get('poly'):
        m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon(s['poly'], fill=255)
        full = im.copy(); full.paste(tile, (x0, y0)); im.paste(full, (0, 0), m)
    else: im.paste(tile, (x0, y0))
def make(k):
    im = Image.open(SRC + 'img/%s.webp' % k).convert('RGBA'); base = Image.new('RGBA', im.size, 'white'); base.alpha_composite(im); im = base.convert('RGB')
    d = ImageDraw.Draw(im); tr = TR.get(k, {}); used = {}
    for b, t in sorted(lines(k), key=lambda x: (x[0][1], x[0][0])) if k in TR else []:
        if t not in tr: continue
        v = tr[t]
        if isinstance(v, list): i = used.get(t, 0); used[t] = i + 1; v = v[min(i, len(v) - 1)]
        put(im, d, b, v, 'c' if k in CENTER else 'l')
    for b, t, al in MAN.get(k, []):
        if t: put(im, d, b, t, al, fill=(30, 30, 30), bg=(255, 255, 255), wt=500)
        else: d.rectangle(b, fill='white')
    for sp in BLK.get(k, []): block(im, d, sp)
    im.save(SRC + 'img/uk_%s.webp' % k, quality=88); im.save('/tmp/v9/u/%s.png' % k)
    print(k, 'ok')
for k in (sys.argv[1:] or list(dict.fromkeys(list(TR) + list(MAN) + list(BLK)))):
    make(k)
