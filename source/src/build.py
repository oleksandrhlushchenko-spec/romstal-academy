#!/usr/bin/env python3
"""Збирає сайт платформи в ../site. Запуск: python3 build.py
Новий урок: додати запис у lessons.json (deckSrc, questionsSrc, title, desc, topics) і перезібрати."""
import json, os, re, shutil
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'site')
if os.path.isdir(OUT): shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, 'assets'))
for f in ('fonts.css', 'site.css', 'site.js'):
    shutil.copy(os.path.join(HERE, f), os.path.join(OUT, 'assets', f))
shutil.copy('/mnt/project-files/brand/romstal-logo.png', os.path.join(OUT, 'assets', 'romstal-logo.png'))
for f in ('index.html', 'lesson.html', 'test.html', 'cert.html'):
    shutil.copy(os.path.join(HERE, f), os.path.join(OUT, f))
# PDF презентацій: перезнімаються лише змінені колоди (кеш у ../pdf-cache)
import make_pdf; make_pdf.main()
lessons = json.load(open(os.path.join(HERE, 'lessons.json')))
pub = []
for l in lessons:
    l = dict(l)
    if l['status'] == 'open':
        d = os.path.join(OUT, 'lessons', 'lesson%d' % l['id']); os.makedirs(d)
        html = open(l.pop('deckSrc')).read()
        shutil.copy  # deck is self-contained
        open(os.path.join(d, 'deck.html'), 'w').write(html)
        l['deck'] = 'lessons/lesson%d/deck.html' % l['id']
        l['slides'] = len(re.findall(r'class="slide[ "]', html))
        l['questions'] = json.load(open(os.path.join(HERE, l.pop('questionsSrc'))))
        # PDF презентації (готуються make_pdf.py у ../pdf-cache)
        pdfs = {}
        for lang in ('uk', 'en'):
            src = os.path.join(HERE, '..', 'pdf-cache', 'romstal-lesson%d-%s.pdf' % (l['id'], lang))
            if os.path.exists(src):
                shutil.copy(src, os.path.join(d, os.path.basename(src)))
                pdfs[lang] = 'lessons/lesson%d/%s' % (l['id'], os.path.basename(src))
        if pdfs: l['pdf'] = pdfs
    # фото обладнання на картку уроку
    if l.get('cover'):
        imgdir = os.path.join(OUT, 'assets', 'img'); os.makedirs(imgdir, exist_ok=True)
        out = []
        for c in l.pop('cover'):
            name = os.path.basename(c)
            dst = os.path.join(imgdir, name)
            if c.endswith('.svg'):
                shutil.copy(os.path.join('/mnt/project-files', c), dst)
            elif not os.path.exists(dst):
                im = Image.open(os.path.join('/mnt/project-files', c))
                im.thumbnail((480, 320)); im.save(dst, 'WEBP', quality=88)
            out.append('assets/img/' + name)
        l['cover'] = out
    pub.append(l)
open(os.path.join(OUT, 'assets', 'lessons.js'), 'w').write('var LESSONS=' + json.dumps(pub, ensure_ascii=False) + ';\n')
print('built', OUT, [(l['id'], l.get('slides')) for l in pub])
