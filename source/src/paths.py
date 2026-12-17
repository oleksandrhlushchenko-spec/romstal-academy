"""Шляхи збірки. Усе, що залежить від машини, задається змінними середовища:
  ACADEMY_SRC_ROOT  корінь джерел (колоди уроків, логотип, обкладинки); за замовчуванням /mnt/project-files
  ACADEMY_OUT       куди класти зібраний сайт; за замовчуванням ../site
  ACADEMY_PDF_CACHE готові PDF презентацій; за замовчуванням ../pdf-cache
  CHROME_PATH       Chrome/Chromium для PDF; за замовчуванням /usr/bin/google-chrome
Шляхи в lessons.json (deckSrc, cover) пишуться відносно ACADEMY_SRC_ROOT;
старий запис з префіксом /mnt/project-files/ теж розуміється."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
SRC_ROOT = os.environ.get('ACADEMY_SRC_ROOT', '/mnt/project-files')
OUT = os.environ.get('ACADEMY_OUT', os.path.join(HERE, '..', 'site'))
PDF_CACHE = os.environ.get('ACADEMY_PDF_CACHE', os.path.join(HERE, '..', 'pdf-cache'))
CHROME = os.environ.get('CHROME_PATH', '/usr/bin/google-chrome')
_OLD = '/mnt/project-files/'

def src(p):
    """Повний шлях до файла джерел за записом з lessons.json."""
    if p.startswith(_OLD):
        p = p[len(_OLD):]
    return p if os.path.isabs(p) else os.path.join(SRC_ROOT, p)
