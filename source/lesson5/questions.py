import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q = [
 ("Що означає позначення A−7W55 у характеристиках теплового насоса?", "What does A−7W55 mean in heat pump ratings?",
  ["Потужність 7 кВт при 55 % вологості", "Повітря надворі −7 °C, вода на виході 55 °C", "Вода на вході −7 °C, на виході 55 °C", "Клас енергоефективності A при 55 дБА"],
  ["7 kW capacity at 55 % humidity", "Outdoor air −7 °C, leaving water 55 °C", "Water in −7 °C, water out 55 °C", "Energy class A at 55 dBA"], 1),
 ("Яка максимальна температура води в Arctic Mono R290?", "What is the maximum water temperature of Arctic Mono R290?",
  ["+55 °C", "+65 °C", "+75 °C", "+85 °C"], ["+55 °C", "+65 °C", "+75 °C", "+85 °C"], 2),
 ("Яка максимальна температура води в Arctic Split R32?", "What is the maximum water temperature of Arctic Split R32?",
  ["+55 °C", "+65 °C", "+75 °C", "+85 °C"], ["+55 °C", "+65 °C", "+75 °C", "+85 °C"], 1),
 ("Чому спліт-систему Arctic Split не загрожує замерзання при відключенні світла взимку?", "Why is Arctic Split not at risk of freezing during a winter power cut?",
  ["Між блоками йде фреон, а вода є тільки в будинку", "У зовнішньому блоці стоїть ТЕН з акумулятором", "Контур завжди заповнений антифризом", "Блок сам зливає воду"],
  ["Refrigerant runs between the units, water is only inside the house", "The outdoor unit has a battery-powered heater", "The loop is always filled with antifreeze", "The unit drains itself"], 0),
 ("Що з переліченого захищає моноблок Arctic Mono від замерзання?", "Which of these protects the Arctic Mono monoblock from freezing?",
  ["Довша фреонова траса", "Антифриз у контурі моноблока або пластинчастий теплообмінник", "Більший бойлер ГВП", "Режим тихої роботи"],
  ["A longer refrigerant line", "Antifreeze in the monoblock loop or a plate heat exchanger", "A larger DHW tank", "Silent mode"], 1),
 ("Який потенціал глобального потепління (GWP) у холодоагенту R290?", "What is the global warming potential (GWP) of R290?",
  ["3", "675", "2088", "3922"], ["3", "675", "2088", "3922"], 0),
 ("Яка допустима довжина фреонової траси Arctic Split R32 за техданими?", "What refrigerant piping length does Arctic Split R32 allow per tech data?",
  ["2–15 м", "2–30 м", "5–50 м", "до 100 м"], ["2–15 m", "2–30 m", "5–50 m", "up to 100 m"], 1),
 ("Будинок втрачає більше тепла, ніж дає тепловий насос, нижче певної температури надворі. Як називається ця точка?", "Below a certain outdoor temperature the house loses more heat than the heat pump delivers. What is this point called?",
  ["Точка роси", "Точка бівалентності", "Точка відтайки", "Номінальна точка A7W35"], ["Dew point", "Bivalent point", "Defrost point", "A7W35 rating point"], 1),
 ("Навіщо бойлеру ГВП для теплового насоса збільшений змійовик?", "Why does a heat pump DHW tank need a larger coil?",
  ["Щоб зменшити тиск у баку", "Тепловий насос гріє воду до 50–55 °C, і для тієї самої потужності потрібна більша площа", "Щоб бойлер можна було ставити на вулиці", "Щоб не ставити ТЕН"],
  ["To reduce tank pressure", "A heat pump heats water to 50–55 °C, so the same power needs a larger area", "So the tank can stand outdoors", "To avoid an immersion heater"], 1),
 ("З якими тепловими насосами працює гідромодуль AquaLink HB-CP50?", "Which heat pumps work with the AquaLink HB-CP50 hydro module?",
  ["Arctic Split R32 8–16 кВт", "Arctic Mono R290 8 / 12 / 16 кВт", "Mars R290 35–70 кВт", "З усіма моделями EcoHeat"],
  ["Arctic Split R32 8–16 kW", "Arctic Mono R290 8 / 12 / 16 kW", "Mars R290 35–70 kW", "All EcoHeat models"], 1),
]
out = [{"uk": a, "en": b, "ou": c, "oe": d, "k": k} for a, b, c, d, k in Q]
json.dump(out, open(os.path.join(HERE, 'lesson5-questions.json'), 'w'), ensure_ascii=False)
key = '# Тест урок 5: ключ відповідей\n\n' + '\n'.join('%d. %s **%s**' % (i + 1, q[0], q[2][q[4]]) for i, q in enumerate(Q)) + '\n'
open(os.path.join(HERE, '..', 'lesson5-test-key.md'), 'w').write(key)
t = open('/mnt/project-files/lesson1/lesson1-test.html').read()
t = t.replace('<title>Тест · Урок 1 · Midea VRF</title>', '<title>Тест · Урок 5 · Romstal EcoHeat 500 до 16 кВт</title>')
t = t.replace('<span class="l-uk">Урок 1 · Тест</span><span class="l-en">Lesson 1 · Test</span>', '<span class="l-uk">Урок 5 · Тест</span><span class="l-en">Lesson 5 · Test</span>')
t = t.replace('<h1><span class="l-uk">Огляд систем <span class="c">Midea VRF</span></span><span class="l-en"><span class="c">Midea VRF</span> overview</span></h1>',
              '<h1><span class="l-uk">Теплові насоси <span class="c">EcoHeat 500</span> до 16 кВт</span><span class="l-en"><span class="c">EcoHeat 500</span> heat pumps up to 16 kW</span></h1>')
t = t.replace('15 запитань, одна правильна відповідь у кожному. Приблизно 10 хвилин.', '10 запитань, одна правильна відповідь у кожному. Приблизно 7 хвилин.')
t = t.replace('15 questions, one correct answer each. About 10 minutes.', '10 questions, one correct answer each. About 7 minutes.')
t = t.replace('Ви добре знаєте лінійку Midea VRF.', 'Ви знаєте, як підібрати тепловий насос EcoHeat до 16 кВт.').replace('You know the Midea VRF lineup well.', 'You know how to select an EcoHeat heat pump up to 16 kW.')
t = re.sub(r'var Q=\[.*?\]\s*;', lambda m: 'var Q=' + json.dumps(out, ensure_ascii=False) + ';', t, count=1, flags=re.S)
assert 'Урок 5 · Тест' in t and 'EcoHeat 500</span> до 16' in t and 'AquaLink HB-CP50' in t
open(os.path.join(HERE, '..', 'lesson5-test.html'), 'w').write(t)
print('ok', len(out))
