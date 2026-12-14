#!/usr/bin/env python3
"""PDF презентацій уроків (альбомна орієнтація 16:9), українською та англійською.

Кожен слайд знімається в headless Chrome у статичному режимі (?static) 1920×1080,
керування колоди (кнопки, лічильник, перемикач мови) приховується.
Результат кешується в ../pdf-cache за хешем файлу колоди, тож перезйомка йде
лише для змінених уроків.

Запуск: python3 make_pdf.py            (усі відкриті уроки)
        python3 make_pdf.py 1 3        (лише уроки 1 і 3)
"""
import hashlib, io, json, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, '..', 'pdf-cache')
CHROME = '/usr/bin/google-chrome'
HIDE = '#ui,#nav,#progress,#counter{display:none!important}'
W, H = 1920, 1080


def pdf_name(lesson_id, lang):
    return 'romstal-lesson%d-%s.pdf' % (lesson_id, lang)


def deck_hash(path):
    return hashlib.sha1(open(path, 'rb').read()).hexdigest()[:12]


def render(browser, deck, lang, out):
    pg = browser.new_page(viewport={'width': W, 'height': H})
    pg.goto('file://%s?static&lang=%s#1' % (deck, lang))
    pg.add_style_tag(content=HIDE)
    pg.wait_for_timeout(1500)
    n = pg.evaluate("document.querySelectorAll('.slide').length")
    frames = []
    for i in range(1, n + 1):
        pg.evaluate("location.hash='#%d'" % i)
        pg.wait_for_timeout(1100)  # анімовані схеми встигають домалюватися
        frames.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=85))).convert('RGB'))
    pg.close()
    # 1920 px = 13.33 in при 144 dpi -> сторінка 16:9, альбомна
    frames[0].save(out, 'PDF', save_all=True, append_images=frames[1:], resolution=144.0)
    return n


def main(only=None):
    os.makedirs(CACHE, exist_ok=True)
    lessons = [l for l in json.load(open(os.path.join(HERE, 'lessons.json'))) if l['status'] == 'open']
    if only:
        lessons = [l for l in lessons if l['id'] in only]
    todo = [l for l in lessons for lang in ('uk', 'en') if not (os.path.exists(os.path.join(CACHE, pdf_name(l['id'], lang)) + '.sha') and open(os.path.join(CACHE, pdf_name(l['id'], lang)) + '.sha').read() == deck_hash(l['deckSrc']))]
    if not todo:
        return
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = None
        for l in lessons:
            h = deck_hash(l['deckSrc'])
            for lang in ('uk', 'en'):
                out = os.path.join(CACHE, pdf_name(l['id'], lang))
                stamp = out + '.sha'
                if os.path.exists(out) and os.path.exists(stamp) and open(stamp).read() == h:
                    continue
                browser = browser or p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
                n = render(browser, l['deckSrc'], lang, out)
                open(stamp, 'w').write(h)
                print('lesson %d %s: %d slides, %.1f MB' % (l['id'], lang, n, os.path.getsize(out) / 1e6))
        if browser:
            browser.close()


if __name__ == '__main__':
    main([int(a) for a in sys.argv[1:]] or None)
