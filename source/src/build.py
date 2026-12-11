#!/usr/bin/env python3
"""Збирає сайт платформи в ../site. Запуск: python3 build.py
Новий урок: додати запис у lessons.json (deckSrc, questionsSrc, title, desc, topics) і перезібрати."""
import json, os, re, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'site')
if os.path.isdir(OUT): shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, 'assets'))
for f in ('fonts.css', 'site.css', 'site.js'):
    shutil.copy(os.path.join(HERE, f), os.path.join(OUT, 'assets', f))
shutil.copy('/mnt/project-files/brand/romstal-logo.png', os.path.join(OUT, 'assets', 'romstal-logo.png'))
for f in ('index.html', 'lesson.html', 'test.html', 'cert.html'):
    shutil.copy(os.path.join(HERE, f), os.path.join(OUT, f))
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
    pub.append(l)
open(os.path.join(OUT, 'assets', 'lessons.js'), 'w').write('var LESSONS=' + json.dumps(pub, ensure_ascii=False) + ';\n')
print('built', OUT, [(l['id'], l.get('slides')) for l in pub])
