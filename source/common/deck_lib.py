"""Спільна частина колод уроків: розмітка UA/EN, картки, слайди і готова HTML-сторінка.

Урок (lessonN/build.py) імпортує звідси функції, додає слайди через S(...) і в кінці викликає page(...).
Файл стилю чи скрипту береться з папки уроку, а якщо там його немає, з цієї папки (common/).
Відмінності, які потрібні лише одному уроку, лежать у його папці під тим самим іменем (напр. lesson3/src/lesson3.css).
"""
import base64, hashlib, json, os, re

import look
import tech

COMMON = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(COMMON, '..', '..')
DECK0_FOOT = '<span class="l-uk">Урок 0 · Що таке VRF-система</span><span class="l-en">Lesson 0 · What is a VRF system</span>'


def b64(path, mime):
    with open(path, 'rb') as f:
        return 'data:%s;base64,%s' % (mime, base64.b64encode(f.read()).decode())


def read(here, name):
    """Текст файла з папки уроку (або її assets/), інакше зі спільної."""
    for d in (here, os.path.join(here, 'assets'), COMMON):
        p = os.path.join(d, name)
        if os.path.exists(p):
            with open(p, encoding='utf-8') as f:
                return f.read()
    raise FileNotFoundError(name)


LOGO = b64(os.path.join(ROOT, 'assets', 'romstal-logo.png'), 'image/png')


def T(uk, en):
    return '<span class="l-uk">%s</span><span class="l-en">%s</span>' % (uk, en)


def TS(uk, en):
    return '<tspan class="l-uk">%s</tspan><tspan class="l-en">%s</tspan>' % (uk, en)


def tag(uk, en, cls=''):
    return '<div class="a"><span class="tag %s">%s</span></div>' % (cls, T(uk, en))


def h2(uk, en):
    return '<h2 class="a">%s</h2>' % T(uk, en)


def note(uk, en):
    return '<p class="note a">%s</p>' % T(uk, en)


def card(h_uk, h_en, items, cls=''):
    li = ''.join('<li>%s</li>' % T(a, b) for a, b in items)
    return '<div class="card %s"><h3>%s</h3><ul>%s</ul></div>' % (cls, T(h_uk, h_en), li)


def warn(uk, en):
    return '<div class="warn a"><b>!</b><p>%s</p></div>' % T(uk, en)


slides = []


def TECH(key, tag, h, **o):
    slides.append(tech.slide(key, tag, h, **o))


def load(here):
    """Слайди уроків 0 і 8 лежать готовою розміткою в slides.html: {{файл}} — картинка з img/, {{logo}} — логотип."""
    def pic(m):
        f = m.group(1)
        if f == 'logo':
            return LOGO
        return b64(os.path.join(here, 'img', f), 'image/' + {'jpg': 'jpeg'}.get(f.split('.')[-1], f.split('.')[-1]))
    return re.findall(r'<section.*?</section>', re.sub(r'\{\{([\w.]+)\}\}', pic, read(here, 'slides.html')), re.S)


def S(html, cls=''):
    slides.append('<section class="slide %s">%s</section>' % (cls, html))


def line_art(html):
    """Креслення (перелік у line.json, рахує source/lineart.py) показуємо світлими лініями на темному."""
    art = set(json.loads(read(COMMON, 'line.json')))
    return re.sub(r'<div class="(docimg|fig)([^"]*)"([^>]*)>(\s*(?:<i[^>]*>.*?</i>)?\s*)<img src="([^"]+)"', lambda m: '<div class="%s%s%s"%s>%s<img src="%s"' % (
        m[1], ' line' if hashlib.md5(m[5].encode()).hexdigest()[:12] in art else '', m[2], m[3], m[4], m[5]), html, flags=re.S)


def page(here, title, foot, css, n, pics=(), line=()):
    """Готова колода одним файлом: стилі, шрифт, логотип і скрипти вшиті.

    n — номер уроку (масштаб тексту з fit.json), pics — фото плиток плану, line — фото на слайді «Запитання і тест».
    """
    fit = json.loads(read(COMMON, 'fit.json')).get(str(n), {})
    body = line_art('\n'.join(look.apply(slides, dict(pics=pics, line=line), fit)))
    tk = '<script>%s%s</script>\n' % (read(COMMON, 'tk.js'), '\n'.join(tech.JS)) if tech.JS else ''
    js = read(here, 'deck.js')
    assert DECK0_FOOT in js
    js = js.replace(DECK0_FOOT, T(*foot))
    return '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title>
<style>%s</style><style>%s</style></head><body>
%s<div id="stage">%s</div>
<div id="ui"><button id="lang" type="button" title="UA / EN"><span class="l-uk">UA · <b>EN</b></span><span class="l-en"><b>UA</b> · EN</span></button></div>
<div id="nav"><button id="prev" type="button" aria-label="Back">&#9664;</button><input id="seek" type="range" min="1" value="1" aria-label="Slide"><span id="pg"></span><button id="next" type="button" aria-label="Next">&#9654;</button></div><div id="progress"></div><div id="counter"></div>
<script>var LOGO="%s";</script>
<script>%s</script>
%s</body></html>''' % (title, read(here, 'font.css'), ''.join(read(here, f) for f in css) + read(here, 'look.css'), look.sprite(body), body, LOGO, js, tk)
