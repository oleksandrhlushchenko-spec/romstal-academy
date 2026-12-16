"""Тест уроку 5 (12 запитань): генерує lesson12-questions.json, ../lesson12-test.html (з шаблону тесту уроку 9) і ../lesson12-test-key.md"""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q = [
 ("Який діапазон потужностей і скільки модулів максимум у системі Midea V9?", "What capacity range and how many modules at most does a Midea V9 system have?",
  ["25,2–90 кВт, до 2 модулів", "45–270 кВт, до 3 модулів", "8–16 кВт, 1 модуль", "25–61 кВт, до 4 модулів"],
  ["25.2–90 kW, up to 2 modules", "45–270 kW, up to 3 modules", "8–16 kW, 1 module", "25–61 kW, up to 4 modules"], 0),
 ("Який хладагент використовує V9 і до якого класу безпеки він належить?", "Which refrigerant does V9 use and what safety class is it?",
  ["R410A, клас A1", "R32, клас A2L (слабко горючий)", "R290, клас A3", "R32, клас A1 (негорючий)"],
  ["R410A, class A1", "R32, class A2L (mildly flammable)", "R290, class A3", "R32, class A1 (non-flammable)"], 1),
 ("Як змінюється сезонна ефективність V9 порівняно з V8 PRO такої ж потужності?", "How does V9 seasonal efficiency compare with a V8 PRO of the same capacity?",
  ["SEER на 17–39 % вищий, SCOP на 11–17 % вищий", "Однакова", "SEER нижчий, бо R32", "Лише SCOP вищий, SEER однаковий"],
  ["SEER 17–39 % higher, SCOP 11–17 % higher", "The same", "SEER is lower because of R32", "Only SCOP is higher, SEER is the same"], 0),
 ("Який робочий діапазон V9 в режимі обігріву за зовнішньою температурою?", "What is the V9 heating operating range by outdoor temperature?",
  ["−15…+24 °C", "−20…+15 °C", "−30…+30 °C", "−25…+19 °C"], ["−15…+24 °C", "−20…+15 °C", "−30…+30 °C", "−25…+19 °C"], 2),
 ("Як охолоджується інверторна електроніка у щиті ShieldBox II?", "How is the inverter electronics in the ShieldBox II cooled?",
  ["Окремим вентилятором щита", "Хладагентом, що кипить в охолоджувальній пластині (фазоперехідне охолодження)", "Водяним контуром", "Не охолоджується, бо щит IP68"],
  ["By a separate box fan", "By refrigerant boiling in a cold plate (phase-change cooling)", "By a water circuit", "It is not cooled because the box is IP68"], 1),
 ("Для чого потрібен SV box у системі V9?", "What is the SV box for in a V9 system?",
  ["Для перемикання режимів охолодження й обігріву, як у V6R", "Для відсічення фреону: при витоку закриває клапани порту і зменшує кількість фреону, що може потрапити в приміщення", "Для збору конденсату з ВБ", "Для підключення HRV"],
  ["To switch cooling and heating modes, as in V6R", "To cut off refrigerant: on a leak it closes the port valves and reduces the refrigerant that can reach the room", "To collect condensate from IDUs", "To connect an HRV"], 1),
 ("Скільки внутрішніх блоків і яку потужність можна під’єднати до одного порту SV box N8SV-04A?", "How many indoor units and what capacity can one port of an N8SV-04A SV box take?",
  ["До 9 ВБ і 33,5 кВт", "До 5 ВБ і 16 кВт", "До 8 ВБ і 28 кВт", "До 2 ВБ і 5,6 кВт"], ["Up to 9 IDUs and 33.5 kW", "Up to 5 IDUs and 16 kW", "Up to 8 IDUs and 28 kW", "Up to 2 IDUs and 5.6 kW"], 1),
 ("За якою формулою TM визначає допустиму кількість R32 для приміщення?", "Which formula does the TM use for the allowed R32 amount for a room?",
  ["Mmax = 0,44 × V", "Mmax = 0,5 × 0,307 × Hr × A", "Mmax = 2,5 × A", "Mmax = 0,307 × A²"], ["Mmax = 0.44 × V", "Mmax = 0.5 × 0.307 × Hr × A", "Mmax = 2.5 × A", "Mmax = 0.307 × A²"], 1),
 ("Кабінет 15 м², касета на висоті 2,7 м. Який приблизно Mmax?", "A 15 m² room, cassette at 2.7 m. What is Mmax, approximately?",
  ["1,2 кг", "6,2 кг", "17 кг", "38 кг"], ["1.2 kg", "6.2 kg", "17 kg", "38 kg"], 1),
 ("Яка найбільша довжина траси від SV box до найдальшого внутрішнього блока?", "What is the maximum run from the SV box to the farthest indoor unit?",
  ["40 м", "90 м", "120 м", "220 м"], ["40 m", "90 m", "120 m", "220 m"], 0),
 ("Як рахують додаткову заправку R32 для V9?", "How is the additional R32 charge calculated for V9?",
  ["Лише за довжиною газових труб", "Рідинні труби за діаметрами + 0,5 кг на кожен SV box; для ЗБ — 0", "Фіксовано 10 кг на систему", "1 кг на кожен внутрішній блок"],
  ["By gas pipe length only", "Liquid pipes by diameter + 0.5 kg per SV box; 0 for the ODU", "A fixed 10 kg per system", "1 kg per indoor unit"], 1),
 ("Що робить система за замовчуванням, коли датчик виявив витік в одному внутрішньому блоці?", "What does the system do by default when a sensor detects a leak in one indoor unit?",
  ["Нічого, лише показує код на пульті", "Закриває всі порти SV box і зупиняється; варіант «один до одного» (N33) закриває лише порт цього ВБ", "Переходить в обігрів", "Відкриває всі клапани для скидання тиску"],
  ["Nothing, it only shows a code on the controller", "Closes all SV box ports and stops; the one-to-one option (N33) closes only that IDU’s port", "Switches to heating", "Opens all valves to release pressure"], 1),
]


def _mv(q, new):
    a, b, ou, oe, k = q
    ou, oe = ou[:], oe[:]
    ou[k], ou[new] = ou[new], ou[k]; oe[k], oe[new] = oe[new], oe[k]
    return (a, b, ou, oe, new)


for _i, _n in ((0, 2), (1, 3), (2, 1), (5, 0), (6, 2), (7, 3), (9, 1), (10, 2), (11, 3)):
    Q[_i] = _mv(Q[_i], _n)
out = [{"uk": a, "en": b, "ou": c, "oe": d, "k": k} for a, b, c, d, k in Q]
J = json.dumps(out, ensure_ascii=False)
open(os.path.join(HERE, 'lesson12-questions.json'), 'w').write(J)

t = open('/mnt/project-files/lesson9/lesson9-test.html').read()
t = re.sub(r'var Q=\[.*?\];', lambda m: 'var Q=' + J + ';', t, count=1, flags=re.S)
t = t.replace('<title>Тест · Урок 11 · Обв’язка теплових насосів до 16 кВт</title>', '<title>Тест · Урок 5 · Midea V9 VRF</title>')
t = t.replace('<span class="l-uk">Урок 11 · Тест</span><span class="l-en">Lesson 11 · Test</span>', '<span class="l-uk">Урок 5 · Тест</span><span class="l-en">Lesson 5 · Test</span>')
t = re.sub(r'<h1><span class="l-uk">.*?</h1>', '<h1><span class="l-uk">Midea <span class="c">V9 VRF</span> на R32</span><span class="l-en">Midea <span class="c">V9 VRF</span> on R32</span></h1>', t, count=1, flags=re.S)
t = t.replace('10 запитань', '12 запитань').replace('10 questions', '12 questions').replace('Приблизно 7 хвилин', 'Приблизно 8 хвилин').replace('About 7 minutes', 'About 8 minutes')
assert 'Урок 5 · Тест' in t and 'SV box' in t and 'Урок 11' not in t, [m.start() for m in re.finditer('Урок 11', t)]
open(os.path.join(HERE, '..', 'lesson12-test.html'), 'w').write(t)

key = '# Тест урок 5: ключ відповідей\n\n' + ''.join('%d. %s **%s**\n' % (i + 1, q['uk'], q['ou'][q['k']]) for i, q in enumerate(out))
open(os.path.join(HERE, '..', 'lesson12-test-key.md'), 'w').write(key)
print('questions', len(out), 'keys', [q['k'] for q in out])
