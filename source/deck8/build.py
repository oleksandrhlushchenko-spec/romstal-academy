#!/usr/bin/env python3
"""Урок 8. VRF чи чилер / тепловий насос: готові слайди зі slides.html, схеми — зі спільного модуля.

    python3 source/deck8/build.py out.html
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'common'))
from deck_lib import load, page, slides  # noqa: E402
import schemes  # noqa: E402

OUT = sys.argv[1]
SCHEMES = {4: [schemes.two_systems()], 26: [schemes.recup('vrf'), schemes.recup('hydro')]}

for n, s in enumerate(load(HERE), 1):
    if n in SCHEMES:
        new = iter(SCHEMES[n])
        s = re.sub(r'<svg class="(a )?scheme.*?</svg>', lambda m: next(new).replace('<svg class="d ', '<svg class="%sd ' % (m.group(1) or ''), 1), s, flags=re.S)
    slides.append(s)

html = page(HERE, title='Урок 8. VRF чи чилер / тепловий насос',
            foot=('Урок 8 · VRF чи чилер / тепловий насос', 'Lesson 8 · VRF or chiller / heat pump'),
            css=('deck.css', 'lesson0.css', 'deck8.css'),
            n=8,
            pics=['v8pro mars70', 'office', 'v8easy v8pro', 'house1 city', 'v8wall fc-cas', 'v6r', '', 'atom mono'],
            line=[('v8pro', 260), ('v8cas', 110), ('mars70', 240), ('fc-cas', 110)])
open(OUT, 'w').write(html)
print('slides', len(slides), 'bytes', len(html))
