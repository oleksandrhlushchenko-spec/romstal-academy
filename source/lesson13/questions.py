"""Тест уроку 12 (10 запитань): генерує lesson13-questions.json, ../lesson13-test.html (з шаблону тесту уроку 11) і ../lesson13-test-key.md"""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q = [
 ("Яку максимальну теплопродуктивність (A7W45) має одна група Aqua thermal Super з одним пультом?", "What is the maximum heating capacity (A7W45) of one Aqua thermal Super group with one controller?",
  ["560 кВт", "1120 кВт", "2240 кВт (16 × 140 кВт)", "5000 кВт"], ["560 kW", "1120 kW", "2240 kW (16 × 140 kW)", "5000 kW"], 2),
 ("Що дає парова інжекція (EVI) у Super?", "What does vapour injection (EVI) give Super?",
  ["Дозволяє працювати без інвертора", "Воду до 65 °C при −10 °C зовні і обігрів до −25 °C", "Зменшує заправку фреону вдвічі", "Підвищує температуру води до 85 °C без ТЕНа"],
  ["It lets the unit run without an inverter", "Water up to 65 °C at −10 °C outdoors and heating down to −25 °C", "It halves the refrigerant charge", "It raises water to 85 °C without a heater"], 1),
 ("Що входить у гідромодуль M-версії Super?", "What is inside the hydro module of a Super M version?",
  ["Лише фільтр", "Інверторний насос, розширювальний бак, запобіжний клапан, повітровідвідник, реле протоку", "Буферний бак на 500 л", "Газовий котел резерву"],
  ["Only a strainer", "Inverter pump, expansion tank, safety valve, air vent, flow switch", "A 500 L buffer tank", "A back-up gas boiler"], 1),
 ("Навіщо в групі Super почергова відтайка?", "Why does a Super group use alternate defrost?",
  ["Щоб усі блоки відтавали одночасно за таймером", "Блоки відтаюють не всі разом, тому температура подачі групи майже не просідає", "Відтайки немає, бо є EVI", "Щоб вимкнути насос"],
  ["So all units defrost together on a timer", "Units do not defrost all at once, so the group supply temperature barely dips", "There is no defrost because of EVI", "To switch the pump off"], 1),
 ("Як змінюється COP MH-SU140 при A7, якщо вода на виході зростає з 35 до 65 °C?", "How does MH-SU140 COP at A7 change when leaving water rises from 35 to 65 °C?",
  ["Не змінюється", "Падає приблизно з 3,7 до 2,2 (в 1,7 раза)", "Зростає вдвічі", "Падає до 1,0"],
  ["It does not change", "It falls from about 3.7 to 2.2 (1.7 times)", "It doubles", "It falls to 1.0"], 1),
 ("Коли в охолодженні Super потрібен антифриз?", "When does Super cooling need antifreeze?",
  ["Завжди", "Якщо вода на виході знижується до 5 °C і нижче", "Лише при повітрі вище 40 °C", "Ніколи, є захист від замерзання"],
  ["Always", "If leaving water drops to 5 °C or below", "Only above 40 °C air", "Never, there is freeze protection"], 1),
 ("Скільки блоків Super можна підключити до BMS по Modbus?", "How many Super units can be connected to a BMS over Modbus?",
  ["16", "64", "128", "256 (до 16 пультів по 16 блоків)"], ["16", "64", "128", "256 (up to 16 controllers × 16 units)"], 3),
 ("Яка максимальна температура ГВП від Super з ТЕНом у баку?", "What is the maximum Super DHW temperature with a tank heater?",
  ["55 °C", "62 °C", "70 °C", "85 °C"], ["55 °C", "62 °C", "70 °C", "85 °C"], 2),
 ("Яка витрата води потрібна через MH-SU140 в опаленні A7W45 (140 кВт) при Δt = 5 K?", "What water flow does an MH-SU140 need heating at A7W45 (140 kW) with Δt = 5 K?",
  ["Близько 6 м³/год", "Близько 12 м³/год", "Близько 24 м³/год", "Близько 48 м³/год"], ["About 6 m³/h", "About 12 m³/h", "About 24 m³/h", "About 48 m³/h"], 2),
 ("Навіщо зворотну лінію до колектора блоків підводять з протилежного кінця (Тіхельман)?", "Why is the return fed to the unit header from the opposite end (reverse return)?",
  ["Щоб зменшити діаметр труб", "Щоб довжина контуру через кожен блок була однакова і витрата розподілялася рівно", "Щоб обійтися без насоса", "Так вимагає Modbus"],
  ["To reduce pipe diameter", "So every unit sees the same loop length and flow is shared evenly", "To do without a pump", "Modbus requires it"], 1),
]


def _mv(q, new):
    a, b, ou, oe, k = q
    ou, oe = ou[:], oe[:]
    ou[k], ou[new] = ou[new], ou[k]; oe[k], oe[new] = oe[new], oe[k]
    return (a, b, ou, oe, new)


for _i, _n in ((1, 3), (2, 0), (3, 2), (4, 3), (5, 0), (7, 1), (9, 2)):
    Q[_i] = _mv(Q[_i], _n)
out = [{"uk": a, "en": b, "ou": c, "oe": d, "k": k} for a, b, c, d, k in Q]
J = json.dumps(out, ensure_ascii=False)
open(os.path.join(HERE, 'lesson13-questions.json'), 'w').write(J)

t = open('/mnt/project-files/lesson9/lesson9-test.html').read()
t = re.sub(r'var Q=\[.*?\];', lambda m: 'var Q=' + J + ';', t, count=1, flags=re.S)
t = t.replace('<title>Тест · Урок 11 · Обв’язка теплових насосів до 16 кВт</title>', '<title>Тест · Урок 12 · Великі чилери Midea</title>')
t = t.replace('<span class="l-uk">Урок 11 · Тест</span><span class="l-en">Lesson 11 · Test</span>', '<span class="l-uk">Урок 12 · Тест</span><span class="l-en">Lesson 12 · Test</span>')
t = re.sub(r'<h1><span class="l-uk">.*?</h1>', '<h1><span class="l-uk">Великі чилери <span class="c">Midea</span></span><span class="l-en">Large <span class="c">Midea</span> chillers</span></h1>', t, count=1, flags=re.S)
assert 'Урок 12 · Тест' in t and 'MH-SU' in t and 'Урок 11' not in t, [m.start() for m in re.finditer('Урок 11', t)]
open(os.path.join(HERE, '..', 'lesson13-test.html'), 'w').write(t)

key = '# Тест урок 12: ключ відповідей\n\n' + ''.join('%d. %s **%s**\n' % (i + 1, q['uk'], q['ou'][q['k']]) for i, q in enumerate(out))
open(os.path.join(HERE, '..', 'lesson13-test-key.md'), 'w').write(key)
print('questions', len(out), 'keys', [q['k'] for q in out])
