#!/usr/bin/env python3
"""Урок 14: готує скриншоти Romstal Selector -> src/img/*.webp (обрізка, приховування ПІБ у шапці).
Джерело: /mnt/project-files/lesson8/shots/ (знято 2026-12-14 з romstal-selector.pages.dev, версія 0.1.220;
03–06, 62, 72 — кадри з відеоінструкцій на Google Диску)."""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'shots')
DST = os.path.join(HERE, 'img')
os.makedirs(DST, exist_ok=True)
BG = (238, 242, 245)
SIDE = 205  # ширина лівої панелі навігації сайту

# key: (file, crop box or None, hide-name)
CROPS = {
    'main': ('01-main.jpg', (0, 0, 1240, 744), True),
    'search': ('02-search.jpg', (575, 0, 1200, 698), True),
    'role': ('03-role.jpg', None, False),
    'client': ('04-client-form.jpg', (0, 0, 1152, 900), False),
    'login': ('05-specialist-login.jpg', (0, 0, 800, 540), False),
    'reg': ('06-specialist-register.jpg', None, False),
    'acsplit': ('10-ac-split.jpg', (SIDE, 0, 1552, 450), False),
    'acatom': ('11-ac-atom-vs-multi.jpg', (SIDE, 0, 1552, 744), False),
    'acspec': ('12-ac-atom-spec.jpg', (SIDE, 0, 1552, 744), False),
    'acvrf': ('13-ac-vrf-easyfit.jpg', (SIDE, 0, 1552, 698), False),
    'acinstr': ('14-ac-instr.png', None, False),
    'fan': ('20-fancoil.jpg', (SIDE, 0, 1552, 698), False),
    'hploss': ('30-hp-heatloss.jpg', (SIDE, 0, 1552, 698), False),
    'hpbiv': ('31-hp-bivalent.jpg', (SIDE, 0, 1552, 698), False),
    'hpenergy': ('32-hp-energy.jpg', (1136, 125, 1552, 530), False),
    'hpspec': ('33-hp-fullspec.jpg', (1136, 150, 1552, 698), False),
    'pool': ('34-hp-pool.jpg', (SIDE, 0, 1552, 698), False),
    'boilel': ('40-boiler-electric.jpg', (SIDE, 0, 1552, 470), False),
    'boilgas': ('41-boiler-gas-cascade.jpg', (SIDE, 0, 1552, 698), False),
    'floor': ('42-floor.jpg', (SIDE, 0, 1552, 698), False),
    'floorrt': ('43-floor-routing.jpg', (638, 160, 1120, 690), False),
    'vent': ('50-vent.jpg', (SIDE, 0, 1552, 698), False),
    'ventst': ('51-vent-stabile.jpg', (1136, 60, 1552, 698), False),
    'ventrm': ('52-vent-rooms.jpg', (SIDE, 0, 1552, 698), False),
    'invadv': ('60-inv-advanced.jpg', (SIDE, 0, 1552, 698), False),
    'invcons': ('62-inv-consumers.jpg', None, False),
    'plan': ('70-house-plan.jpg', None, False),
    'project': ('71-project.jpg', (555, 133, 1013, 565), False),
    'pdf': ('72-pdf-report.jpg', None, False),
    'settings': ('80-settings.jpg', (575, 0, 1195, 455), False),
    'setcalc': ('81-settings-calc.jpg', (575, 0, 1195, 698), False),
}


def prep():
    for k, (f, box, hide) in CROPS.items():
        im = Image.open(os.path.join(SRC, f)).convert('RGB')
        if hide:  # «ПІБ · менеджер» у шапці головного екрана
            ImageDraw.Draw(im).rectangle((585, 90, 860, 116), fill=BG)
        if box:
            im = im.crop(box)
        im.save(os.path.join(DST, k + '.webp'), 'WEBP', quality=86, method=4)
    return {k: (f, box) for k, (f, box, h) in CROPS.items()}


if __name__ == '__main__':
    prep()
    print('ok', len(CROPS))
