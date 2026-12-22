"""Спільна частина колод уроків: розмітка UA/EN, картки, слайди і готова HTML-сторінка.

Урок (lessonN/build.py) імпортує звідси функції, додає слайди через S(...) і в кінці викликає page(...).
Файл стилю чи скрипту береться з папки уроку, а якщо там його немає, з цієї папки (common/).
Відмінності, які потрібні лише одному уроку, лежать у його папці під тим самим іменем (напр. lesson3/src/lesson3.css).
"""
import base64, os

COMMON = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(COMMON, '..', '..')
DECK0_FOOT = '<span class="l-uk">Урок 0 · Що таке VRF-система</span><span class="l-en">Lesson 0 · What is a VRF system</span>'
# рядок deck.js, який запускає анімації Romstal Clima; у колоді без анімацій (anim=None) він зайвий
ANIM_RUN = ("var s=document.getElementById('anim-'+(lang==='en'?'en':'uk'));var sc=document.createElement('script');"
            "sc.text=s.textContent;document.body.appendChild(sc);")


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


def S(html, cls=''):
    slides.append('<section class="slide %s">%s</section>' % (cls, html))


def page(here, title, foot, css, anim=('', '')):
    """Готова колода одним файлом: стилі, шрифт, логотип і скрипти вшиті."""
    js = read(here, 'deck.js')
    assert DECK0_FOOT in js and ANIM_RUN in js
    js = js.replace(DECK0_FOOT, T(*foot))
    scripts = ''
    if anim is None:
        js = js.replace(ANIM_RUN, '')
    else:
        scripts = ''.join('<script type="text/plain" id="anim-%s">%s</script>\n' % x for x in zip(('uk', 'en'), anim))
    return '''<!DOCTYPE html>
<html lang="uk" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title>
<style>%s</style><style>%s</style></head><body>
<div id="stage">%s</div>
<div id="ui"><button id="lang" type="button" title="UA / EN"><span class="l-uk">UA · <b>EN</b></span><span class="l-en"><b>UA</b> · EN</span></button></div>
<div id="nav"><button id="prev" type="button" aria-label="Back">&#9664;</button><input id="seek" type="range" min="1" value="1" aria-label="Slide"><span id="pg"></span><button id="next" type="button" aria-label="Next">&#9654;</button></div><div id="progress"></div><div id="counter"></div>
<script>var LOGO="%s";</script>
%s<script>%s</script>
</body></html>''' % (title, read(here, 'font.css'), ''.join(read(here, f) for f in css), '\n'.join(slides), LOGO, scripts, js)
