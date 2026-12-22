#!/usr/bin/env python3
"""Знаходить у колодах креслення (темні лінії на білому) і пише їхні мітки в common/line.json.

Такі картинки deck_lib показує світлими лініями на темному фоні. Запускати після додавання нових картинок:
    python3 source/check.py --write && python3 source/lineart.py && python3 source/check.py --write
"""
import base64
import glob
import hashlib
import io
import json
import os
import re

from PIL import Image, ImageStat

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = re.compile(r'<div class="(?:docimg|fig)[^"]*"[^>]*>\s*(?:<i[^>]*>.*?</i>)?\s*<img src="(data:image/[^"]+)"', re.S)


def is_line(uri):
    if uri.startswith('data:image/svg'):
        return False
    im = Image.open(io.BytesIO(base64.b64decode(uri.split(',', 1)[1]))).convert('RGBA')
    im.thumbnail((400, 400))
    bg = Image.new('RGBA', im.size, 'white')
    bg.alpha_composite(im)
    im = bg.convert('RGB')
    white = sum(im.convert('L').histogram()[236:]) / (im.width * im.height)
    sat = ImageStat.Stat(im.convert('HSV').getchannel('S')).mean[0]
    return white > .62 and sat < 22


def main():
    art = {}
    for f in glob.glob(os.path.join(HERE, '..', 'lessons', 'lesson*', 'deck.html')):
        with open(f, encoding='utf-8') as h:
            for uri in IMG.findall(h.read()):
                key = hashlib.md5(uri.encode()).hexdigest()[:12]
                if key not in art:
                    art[key] = is_line(uri)
    with open(os.path.join(HERE, 'common', 'line.json'), 'w', encoding='utf-8') as h:
        json.dump(sorted(k for k, v in art.items() if v), h, indent=0)
    print('картинок %d, креслень %d' % (len(art), sum(art.values())))


if __name__ == '__main__':
    main()
