#!/usr/bin/env python3
"""Перезбирає колоди уроків з джерел і порівнює з опублікованими lessons/lessonN/deck.html байт у байт.

    python3 source/check.py            # лише перевірка (код 1, якщо щось відрізняється)
    python3 source/check.py --write    # записати перезібрані колоди в lessons/

Папки джерел названі за старою нумерацією уроків, тому відповідність задана таблицею DECKS.
Уроки 0 і 8 — deck0 і deck8. Урок 1 тут не збирається: його джерело — сам deck.html.
"""
import concurrent.futures, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DECKS = {0: 'deck0', 2: 'lesson7', 3: 'lesson3/src', 4: 'lesson4/src', 5: 'lesson12', 6: 'lesson10', 7: 'lesson11', 8: 'deck8',
         9: 'lesson5', 10: 'lesson6', 11: 'lesson9', 12: 'lesson13', 13: 'lesson14', 14: 'lesson8', 15: 'lesson15'}


def check(n, folder, tmp, write):
    out = os.path.join(tmp, '%d.html' % n)
    r = subprocess.run([sys.executable, '-B', os.path.join(HERE, folder, 'build.py'), out], capture_output=True, text=True)
    if r.returncode:
        return 'помилка збірки: ' + r.stderr.strip().split('\n')[-1]
    deck = os.path.join(HERE, '..', 'lessons', 'lesson%d' % n, 'deck.html')
    with open(out, 'rb') as a, open(deck, 'rb') as b:
        new, old = a.read(), b.read()
    if new == old:
        return ''
    if write:
        with open(deck, 'wb') as f:
            f.write(new)
        return ''
    return 'відрізняється від опублікованої (%d і %d байт)' % (len(new), len(old))


def check_site():
    """Сторінки сайту лежать двічі: у корені (публікується) і в source/src (джерело). Мають збігатися."""
    bad = 0
    for f in ('index.html', 'lesson.html', 'test.html', 'cert.html', 'assets/config.js', 'assets/fonts.css', 'assets/site.css', 'assets/site.js'):
        with open(os.path.join(HERE, '..', f), 'rb') as a, open(os.path.join(HERE, 'src', os.path.basename(f)), 'rb') as b:
            if a.read() != b.read():
                bad += 1
                print('%s: корінь і source/src відрізняються' % f)
    return bad


def main():
    write = '--write' in sys.argv[1:]
    bad = check_site()
    with tempfile.TemporaryDirectory() as tmp, concurrent.futures.ThreadPoolExecutor() as ex:
        jobs = {n: ex.submit(check, n, d, tmp, write) for n, d in DECKS.items()}
        for n, j in jobs.items():
            err = j.result()
            bad += bool(err)
            print('Урок %2d (source/%s): %s' % (n, DECKS[n], err or 'OK'))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
