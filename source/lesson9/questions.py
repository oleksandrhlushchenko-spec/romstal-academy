import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q = [
 ("Навіщо моноблоку R290 у типовій схемі Ромстал розділювальний теплообмінник?", "Why does the R290 monoblock have a separation heat exchanger in the Romstal typical scheme?",
  ["Щоб підвищити температуру води до 85 °C", "Щоб у трасі до блока був антифриз, а в будинку — вода", "Щоб не ставити буфер", "Його вимагає спліт-система"],
  ["To raise water temperature to 85 °C", "So the line to the unit carries antifreeze and the house carries water", "To avoid a buffer tank", "A split system requires it"], 1),
 ("Чи потрібен розділювальний ТО спліт-системі Arctic Split R32?", "Does an Arctic Split R32 system need a separation HX?",
  ["Так, завжди", "Так, якщо є охолодження", "Ні: надворі лише фреонопровід, вода не виходить на вулицю", "Лише для 16,5 кВт"],
  ["Yes, always", "Yes, if there is cooling", "No: only refrigerant pipes go outdoors, water never leaves the house", "Only for 16.5 kW"], 2),
 ("На який недогрів (approach) підбирають розділювальний ТО в розрахунковому режимі?", "What approach is the separation HX sized for at design conditions?",
  ["0,5 K", "2–3 K", "8–10 K", "Не має значення"], ["0.5 K", "2–3 K", "8–10 K", "It does not matter"], 1),
 ("Яка витрата води для моноблока 12 кВт при ΔT 5 K (G = 0,86 · Q / ΔT)?", "What water flow does a 12 kW monoblock need at ΔT 5 K (G = 0.86 · Q / ΔT)?",
  ["≈ 0,6 м³/год", "≈ 1,2 м³/год", "≈ 2,1 м³/год", "≈ 4,1 м³/год"], ["≈ 0.6 m³/h", "≈ 1.2 m³/h", "≈ 2.1 m³/h", "≈ 4.1 m³/h"], 2),
 ("Що відбувається в ТО під час відтайки моноблока?", "What happens in the HX while the monoblock defrosts?",
  ["Нічого, насоси зупиняються", "Тепло береться з води будинку через ТО, насос вторинного контуру має працювати", "ТО відключається клапаном", "Гліколь нагрівається електронагрівачем"],
  ["Nothing, the pumps stop", "Heat is taken from the house water through the HX, the secondary pump must run", "A valve isolates the HX", "An electric heater warms the glycol"], 1),
 ("Чому в режимі охолодження з ТО треба тримати недогрів малим?", "Why must the HX approach stay small in cooling mode?",
  ["Щоб фанкойли не шуміли", "Блок має дати холоднішу воду, а захист від замерзання зупиняє компресор, коли вода нижче 4 °C", "Через обмеження насоса 9 м", "Бо ТО не працює на холод"],
  ["So the fan coils stay quiet", "The unit must supply colder water, and freeze protection stops the compressor below 4 °C", "Because of the 9 m pump limit", "Because the HX does not work for cooling"], 1),
 ("Як правильно підживлювати контури схеми з ТО?", "How should the loops of an HX scheme be topped up?",
  ["Обидва контури з водопроводу через автопідживлення", "Автопідживлення лише у водяний контур, гліколевий — тільки гліколем потрібної концентрації", "Тільки гліколевий контур з водопроводу", "Підживлення не потрібне"],
  ["Both loops from the mains via auto fill", "Auto fill only on the water loop; the glycol loop only with glycol of the right concentration", "Only the glycol loop from the mains", "No topping up is needed"], 1),
 ("Що таке розворот потоків у 4-трубному буфері?", "What is flow reversal in a 4-pipe buffer?",
  ["Q1 > Q2: надлишок іде вниз через бак", "Q1 < Q2: зворотка піднімається через бак і змішується з подачею споживачам", "Зміна напрямку насоса", "Відтайка ТН"],
  ["Q1 > Q2: surplus flows down through the tank", "Q1 < Q2: return water rises through the tank and mixes into the load supply", "A pump reversing direction", "HP defrost"], 1),
 ("ТН дає 45 °C при Q1 = 2,0 м³/год, зворотка 40 °C, споживачі беруть Q2 = 3,0 м³/год. Яка температура подачі споживачам?", "The HP supplies 45 °C at Q1 = 2.0 m³/h, return is 40 °C, loads draw Q2 = 3.0 m³/h. What is the load supply temperature?",
  ["45,0 °C", "44,5 °C", "43,3 °C", "40,0 °C"], ["45.0 °C", "44.5 °C", "43.3 °C", "40.0 °C"], 2),
 ("Чим 3-трубне під’єднання буфера краще за 4-трубне?", "Why is a 3-pipe buffer connection better than a 4-pipe one?",
  ["Не потребує насосів", "При нестачі витрати споживачі беруть гарячу воду з верху бака, а не холодну зворотку", "Бак можна взяти меншим за 25 л", "Не потрібен датчик T1"],
  ["It needs no pumps", "When flow is short, loads take hot water from the tank top, not cold return", "The tank can be smaller than 25 L", "No T1 sensor is needed"], 1),
]
def _mv(q, new):
    a, b, ou, oe, k = q
    ou, oe = ou[:], oe[:]
    ou[k], ou[new] = ou[new], ou[k]; oe[k], oe[new] = oe[new], oe[k]
    return (a, b, ou, oe, new)
for _i, _n in ((0, 3), (4, 0), (6, 2), (9, 3), (7, 0)):
    Q[_i] = _mv(Q[_i], _n)
out = [{"uk": a, "en": b, "ou": c, "oe": d, "k": k} for a, b, c, d, k in Q]
json.dump(out, open(os.path.join(HERE, 'lesson9-questions.json'), 'w'), ensure_ascii=False)
key = '# Тест урок 11: ключ відповідей\n\n' + '\n'.join('%d. %s **%s**' % (i + 1, q[0], q[2][q[4]]) for i, q in enumerate(Q)) + '\n'
open(os.path.join(HERE, '..', 'lesson9-test-key.md'), 'w').write(key)
t = open('/mnt/project-files/lesson1/lesson1-test.html').read()
t = t.replace('<title>Тест · Урок 1 · Midea VRF</title>', '<title>Тест · Урок 11 · Обв’язка теплових насосів до 16 кВт</title>')
t = t.replace('<span class="l-uk">Урок 1 · Тест</span><span class="l-en">Lesson 1 · Test</span>', '<span class="l-uk">Урок 11 · Тест</span><span class="l-en">Lesson 11 · Test</span>')
t = t.replace('<h1><span class="l-uk">Огляд систем <span class="c">Midea VRF</span></span><span class="l-en"><span class="c">Midea VRF</span> overview</span></h1>',
              '<h1><span class="l-uk">Обв’язка <span class="c">теплових насосів</span> до 16 кВт</span><span class="l-en">Piping <span class="c">heat pumps</span> up to 16 kW</span></h1>')
t = t.replace('15 запитань, одна правильна відповідь у кожному. Приблизно 10 хвилин.', '10 запитань, одна правильна відповідь у кожному. Приблизно 7 хвилин.')
t = t.replace('15 questions, one correct answer each. About 10 minutes.', '10 questions, one correct answer each. About 7 minutes.')
t = t.replace('Ви добре знаєте лінійку Midea VRF.', 'Ви знаєте, як правильно обв’язати тепловий насос.').replace('You know the Midea VRF lineup well.', 'You know how to pipe a heat pump correctly.')
t = re.sub(r'var Q=\[.*?\]\s*;', lambda m: 'var Q=' + json.dumps(out, ensure_ascii=False) + ';', t, count=1, flags=re.S)
assert 'Урок 11 · Тест' in t and 'теплових насосів</span> до 16' in t and 'розворот' in t.lower()
open(os.path.join(HERE, '..', 'lesson9-test.html'), 'w').write(t)
print('ok', len(out))
