"""Вирізає рисунки з брошури V9, TM і SM (сторінки, відрендерені pdftoppm у /tmp/v9/pg: B-* 200 dpi, T-*/M-* 150 dpi) у img/*.webp"""
from PIL import Image, ImageChops
import os
P = '/tmp/v9/pg/'
OUT = '/mnt/project-files/lesson12/src/img/'
# 50-dpi preview coordinates scaled: brochure x4, TM/SM x3
C = {
 'doc_ip68':   ('B-2.png', 4, (70, 105, 200, 178)),
 'doc_zones':  ('B-2.png', 4, (70, 218, 360, 358)),
 'doc_svbox':  ('B-2.png', 4, (36, 455, 200, 517)),
 'doc_sensor': ('B-2.png', 4, (258, 440, 362, 528)),
 'doc_hx310':  ('B-2.png', 4, (545, 135, 776, 258)),
 'doc_pcc':    ('B-2.png', 4, (480, 380, 815, 505)),
 'doc_panel':  ('B-3.png', 4, (92, 118, 275, 222)),
 'doc_topo':   ('B-3.png', 4, (18, 276, 388, 366)),
 'doc_power':  ('B-3.png', 4, (18, 466, 388, 558)),
 'doc_odus':   ('B-3.png', 4, (438, 84, 826, 182)),
 'doc_idus':   ('B-3.png', 4, (438, 208, 826, 348)),
 'doc_ctrls':  ('B-3.png', 4, (438, 392, 826, 532)),
 'doc_flow':   ('T-106.png', 3, (20, 90, 395, 380)),
 'doc_pipe':   ('T-112.png', 3, (455, 45, 795, 300)),
 'doc_svdim':  ('T-023.png', 3, (20, 900, 395, 1145)),
 'doc_cool':   ('M-020.png', 3, (855, 650, 1215, 880)),
 'doc_heat':   ('M-020.png', 3, (855, 905, 1215, 1135)),
}
import json
BOX = {}
def trim(im):
    bg = Image.new('RGB', im.size, (255, 255, 255))
    d = ImageChops.difference(im, bg).convert('L').point(lambda v: 255 if v > 18 else 0)
    b = d.getbbox()
    if b:
        b = (max(0, b[0]-10), max(0, b[1]-10), min(im.width, b[2]+10), min(im.height, b[3]+10))
        return im.crop(b), b[:2]
    return im, (0, 0)
for k, (f, s, box) in C.items():
    im = Image.open(P + f).convert('RGB')
    x0 = 827 if f.startswith(('M', 'T')) else 0
    # M/T previews were tiled in a grid: subtract the tile origin (827 px wide, 1170/585 high tiles)
    if f.startswith('T-106'): ox, oy = 0, 0
    elif f.startswith('T-112'): ox, oy = 413, 0
    elif f.startswith('T-023'): ox, oy = 0, 585
    elif f.startswith('M-020'): ox, oy = 826, 585
    else: ox, oy = 0, 0
    b = tuple(int(v * s) for v in (box[0] - ox, box[1] - oy, box[2] - ox, box[3] - oy))
    im, off = trim(im.crop(b))
    BOX[k] = (f, b[0] + off[0], b[1] + off[1], im.width, im.height)
    im.save(OUT + k + '.webp', quality=88)
    im.save('/tmp/v9/c/' + k + '.png')
    print(k, im.size)
json.dump(BOX, open('/tmp/v9/boxes.json', 'w'))
# product photo of the outdoor unit (brochure cover image + its soft mask)
rgb = Image.open(P + 'bi-002.png').convert('RGB'); m = Image.open(P + 'bi-003.png').convert('L')
o = rgb.copy(); o.putalpha(m); o.save(OUT + 'odu.webp', quality=90); o.save('/tmp/v9/c/odu.png'); print('odu', o.size)
# the TM piping figure carries old numbers (200 m / 90 m / 30 m) that differ from TM table 3-5.2 (260 / 120 / 40 m): blank them
from PIL import ImageDraw
im = Image.open('/tmp/v9/c/doc_pipe.png').convert('RGB'); d = ImageDraw.Draw(im)
for b in ((770, 362, 845, 389), (676, 415, 750, 442), (962, 200, 990, 262)):
    d.rectangle(b, fill='white')
im.save(OUT + 'doc_pipe.webp', quality=88); im.save('/tmp/v9/c/doc_pipe.png')
