"""Тест уроку 13 (10 запитань): генерує lesson14-questions.json, ../lesson14-test.html (з шаблону тесту уроку 11) і ../lesson14-test-key.md"""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q = [
 ("Що таке фанкойл?", "What is a fan coil?",
  ["Внутрішній блок VRF на фреоні", "Кінцевий прилад водяної системи: теплообмінник з вентилятором, через який іде вода від чилера чи теплового насоса", "Припливна установка з рекуперацією", "Електричний конвектор"],
  ["A VRF indoor unit on refrigerant", "A water-system terminal unit: a coil with a fan, fed with water from a chiller or heat pump", "A supply air unit with heat recovery", "An electric convector"], 1),
 ("Чим 4-трубна система відрізняється від 2-трубної?", "How does a 4-pipe system differ from a 2-pipe one?",
  ["Має вдвічі більший діаметр труб", "Кожна кімната може одночасно з іншими обрати холод або тепло: у фанкойлі два теплообмінники", "Працює без насоса", "Лише для настінних фанкойлів"],
  ["It has twice the pipe diameter", "Each room can choose cooling or heating at the same time as others: the unit has two coils", "It runs without a pump", "Only for wall units"], 1),
 ("Що означає літера V у назві MKA-V600F-CA?", "What does the letter V mean in MKA-V600F-CA?",
  ["4-трубне виконання", "Двигун постійного струму (DC)", "Вертикальний монтаж", "Версія з електронагрівачем"],
  ["4-pipe version", "Direct-current (DC) motor", "Vertical mounting", "Version with an electric heater"], 1),
 ("Що означає число 600 у назві MKT3-600G30-CL?", "What does 600 mean in MKT3-600G30-CL?",
  ["Холодопродуктивність 6,00 кВт", "Номінальна витрата повітря 600 CFM (близько 1020 м³/год)", "Ширина корпусу 600 мм", "Статичний тиск 600 Па"],
  ["Cooling capacity 6.00 kW", "Rated air flow 600 CFM (about 1020 m³/h)", "Body width 600 mm", "600 Pa static pressure"], 1),
 ("Скільки споживає двигун вентилятора MKA-V600F-CA (DC) порівняно з MKA-600RA (AC) при ~1000 м³/год?", "How much does the MKA-V600F-CA (DC) fan motor draw compared with MKA-600RA (AC) at ~1000 m³/h?",
  ["Однаково, 125 Вт", "40 Вт проти 125 Вт — приблизно втричі менше", "200 Вт проти 125 Вт", "10 Вт проти 125 Вт"],
  ["The same, 125 W", "40 W vs 125 W, about three times less", "200 W vs 125 W", "10 W vs 125 W"], 1),
 ("Скільки тепла дає MKA-600RA при воді на вході 45 °C від теплового насоса (Δt 6 K), якщо в каталозі (вода 50 °C) — 9,66 кВт?", "How much heat does MKA-600RA give at 45 °C entering water from a heat pump (Δt 6 K) if the catalogue (50 °C water) says 9.66 kW?",
  ["Ті самі 9,66 кВт", "Близько 7,9 кВт", "Близько 12 кВт", "Близько 2 кВт"],
  ["The same 9.66 kW", "About 7.9 kW", "About 12 kW", "About 2 kW"], 1),
 ("Чому при порівнянні фанкойлів різних серій треба дивитися умови тепла в примітках?", "Why must you read the heating conditions in the notes when comparing series?",
  ["Умови однакові для всіх, це формальність", "Серії рейтингують при різних температурах води: 45/40, 50, 60 або 65/55 °C", "Тепло завжди дають при 70 °C", "Через різну напругу живлення"],
  ["Conditions are the same for all, it is a formality", "Series are rated at different water temperatures: 45/40, 50, 60 or 65/55 °C", "Heating is always rated at 70 °C", "Because of different supply voltage"], 1),
 ("Що відбувається, якщо подати у фанкойл воду 13 °C замість 7 °C (повітря 27/19 °C)?", "What happens if a fan coil gets 13 °C water instead of 7 °C (air 27/19 °C)?",
  ["Потужність зросте", "Повна потужність майже вдвічі менша і дорівнює явній: фанкойл майже не осушує повітря", "Нічого не зміниться", "Фанкойл почне гріти"],
  ["Capacity rises", "Total capacity almost halves and equals sensible: the unit hardly dehumidifies", "Nothing changes", "The unit starts heating"], 1),
 ("На якій швидкості вентилятора рекомендують підбирати фанкойл і чому?", "At which fan speed is it advisable to select a fan coil and why?",
  ["На високій, щоб взяти менший блок", "На середній: запас на пікові дні і тихіша робота", "На низькій, бо так написано в каталозі", "Швидкість не має значення"],
  ["High, to take a smaller unit", "Medium: reserve for peak days and quieter operation", "Low, because the catalogue says so", "Speed does not matter"], 1),
 ("Чим 2-ходовий клапан на фанкойлах відрізняється від 3-ходового для системи?", "How does a 2-way valve on fan coils differ from a 3-way one for the system?",
  ["Нічим", "З 2-ходовими витрата в мережі змінюється — потрібен насос з частотним регулюванням і перепуск або буфер", "2-ходовий клапан не потребує керування", "3-ходовий клапан зменшує потужність фанкойла вдвічі"],
  ["No difference", "With 2-way valves network flow varies: you need a variable-speed pump and a bypass or buffer", "A 2-way valve needs no control", "A 3-way valve halves the unit capacity"], 1),
]

def _mv(q, new):
    a, b, ou, oe, k = q
    ou, oe = ou[:], oe[:]
    ou[k], ou[new] = ou[new], ou[k]; oe[k], oe[new] = oe[new], oe[k]
    return (a, b, ou, oe, new)


for _i, _n in ((0, 2), (1, 3), (2, 0), (3, 2), (4, 3), (5, 0), (7, 3), (9, 2)):
    Q[_i] = _mv(Q[_i], _n)
out = [{"uk": a, "en": b, "ou": c, "oe": d, "k": k} for a, b, c, d, k in Q]
J = json.dumps(out, ensure_ascii=False)
open(os.path.join(HERE, 'lesson14-questions.json'), 'w').write(J)

t = open('/mnt/project-files/lesson9/lesson9-test.html').read()
t = re.sub(r'var Q=\[.*?\];', lambda m: 'var Q=' + J + ';', t, count=1, flags=re.S)
t = t.replace('<title>Тест · Урок 11 · Обв’язка теплових насосів до 16 кВт</title>', '<title>Тест · Урок 13 · Фанкойли Midea</title>')
t = t.replace('<span class="l-uk">Урок 11 · Тест</span><span class="l-en">Lesson 11 · Test</span>', '<span class="l-uk">Урок 13 · Тест</span><span class="l-en">Lesson 13 · Test</span>')
t = re.sub(r'<h1><span class="l-uk">.*?</h1>', '<h1><span class="l-uk">Фанкойли <span class="c">Midea</span></span><span class="l-en"><span class="c">Midea</span> fan coils</span></h1>', t, count=1, flags=re.S)
assert 'Урок 13 · Тест' in t and 'MKA-V600F-CA' in t and 'Урок 11' not in t, [m.start() for m in re.finditer('Урок 11', t)]
open(os.path.join(HERE, '..', 'lesson14-test.html'), 'w').write(t)

key = '# Тест урок 13: ключ відповідей\n\n' + ''.join('%d. %s **%s**\n' % (i + 1, q['uk'], q['ou'][q['k']]) for i, q in enumerate(out))
open(os.path.join(HERE, '..', 'lesson14-test-key.md'), 'w').write(key)
print('questions', len(out), 'keys', [q['k'] for q in out])
