#!/usr/bin/env python3
"""Урок 0. Що таке VRF-система: готові слайди зі slides.html, схеми і анімації — зі спільних модулів.

    python3 source/deck0/build.py out.html
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'common'))
from deck_lib import load, page, slides, TECH  # noqa: E402
import look, schemes  # noqa: E402

OUT = sys.argv[1]
SVG = re.compile(r'<svg class="a scheme.*?</svg>|<svg viewBox="0 0 420 300" class="mini">.*?</svg>', re.S)
SCHEMES = {3: [schemes.heat_move()], 4: [schemes.cycle4()], 6: [schemes.vrf_layout()], 7: [schemes.idu_inside()],
           10: [schemes.four_rooms('cool'), schemes.four_rooms('hp'), schemes.four_rooms('hr')]}
PHOTOS = {14: [('v8cas', 'height:170px'), ('v8duct', 'height:110px'), ('v8wall', 'height:130px')],
          24: [(n, '') for n in ('atom', 'v8easy', 'v8pro', 'v6r', 'v9')]}

for n, s in enumerate(load(HERE), 1):
    if n == 8:
        TECH('inv', ('Основи · Інвертор', 'Basics · Inverter'), ('DC-інвертор: потужність під навантаження', 'DC inverter: capacity follows the load'))
        continue
    if n == 21:
        TECH('cref', ('Проєктування', 'Design'), ('Коефіцієнт комбінації 50–130 %', 'Combination ratio 50–130 %'))
        continue
    if n in SCHEMES:
        new = iter(SCHEMES[n])
        s = SVG.sub(lambda m: next(new).replace('<svg class="d ', '<svg class="a d ' if n != 10 else '<svg class="d '), s)
    if n in PHOTOS:
        new = iter(PHOTOS[n])
        s = re.sub(r'<img src="[^"]*">', lambda m: look.P(*next(new)), s)
    slides.append(s)

html = page(HERE, title='Урок 0. Що таке VRF-система',
            foot=('Урок 0 · Що таке VRF-система', 'Lesson 0 · What is a VRF system'),
            css=('deck.css', 'lesson0.css', 'deck0.css'),
            n=0,
            pics=['house1', 'v6r v9', 'v8pro', 'v8cas v8duct', 'v8easy v8wdc', 'mars35', 'v8ref'],
            line=[('v8easy', 230), ('v8pro', 260), ('v9', 270), ('v8cas', 110), ('v8wall', 80)])
open(OUT, 'w').write(html)
print('slides', len(slides), 'bytes', len(html))
