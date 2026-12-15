from PIL import Image, ImageChops
import sys
C = {
 'doc_hrv':   ('H-01.png', (112, 892, 1128, 1166)),
 'doc_space': ('H-08.png', (260, 1042, 980, 1538)),
 'doc_parts_s': ('H-09.png', (60, 200, 1160, 600)),
 'doc_parts_m': ('H-09.png', (60, 680, 1160, 1130)),
 'doc_parts_l': ('H-09.png', (60, 1218, 1160, 1665)),
 'doc_f1000': ('H-15.png', (670, 972, 1140, 1282)),
 'doc_fans':  ('H-15.png', (80, 320, 1160, 1600)),
 'doc_ahusys': ('A-05.png', (310, 162, 918, 708)),
 'doc_ahuprin': ('A-06.png', (62, 174, 1178, 608)),
 'doc_ahupar': ('A-07.png', (62, 670, 1160, 1310)),
 'doc_ahumix': ('A-08.png', (100, 870, 1160, 1445)),
 'doc_ctl':   ('D-10.png', (60, 290, 830, 700)),
 'doc_ret':   ('D-10.png', (980, 160, 1620, 610)),
 'doc_sup':   ('D-10.png', (980, 680, 1620, 1185)),
 'doc_chain': ('D-09.png', (1020, 200, 1680, 355)),
 'doc_dxprod': ('D-05.png', (100, 820, 730, 1135)),
}
def trim(im):
    bg = Image.new('RGB', im.size, (255, 255, 255))
    d = ImageChops.difference(im, bg).convert('L').point(lambda v: 255 if v > 18 else 0)
    b = d.getbbox()
    if b:
        b = (max(0, b[0]-12), max(0, b[1]-12), min(im.width, b[2]+12), min(im.height, b[3]+12))
        im = im.crop(b)
    return im
for k, (f, box) in C.items():
    im = Image.open(f).convert('RGB')
    if box is None:
        w, h = im.size; box = (int(w*.15), int(h*.12), int(w*.75), int(h*.24))
        # kit photo region located below
        box = (200, 380, 600, 780)
    im = trim(im.crop(box))
    im.save('/mnt/project-files/lesson11/src/img/%s.webp' % k, quality=88)
    im.save('/home/claude/l11/pg/c_%s.png' % k)
    print(k, im.size)
