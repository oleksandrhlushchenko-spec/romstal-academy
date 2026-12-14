import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q = [
 ("До яких зовнішніх блоків ATOM T можна підключити гідромодуль?", "Which ATOM T outdoor units can take a hydraulic module?",
  ["Тільки 8 і 10 кВт", "Тільки 12, 14 і 16 кВт", "До всіх моделей 8–16 кВт", "Гідромодуль не підключається до ATOM T"],
  ["Only 8 and 10 kW", "Only 12, 14 and 16 kW", "All 8–16 kW models", "A hydraulic module cannot be connected"], 1),
 ("Як можна підключити комплект ГВП (DHW Kit) до ATOM T?", "How can a DHW Kit be connected to ATOM T?",
  ["Окремо, без інших блоків", "Тільки разом з VRF IDU", "Тільки разом з AHU Kit", "Його взагалі не можна підключати"],
  ["Alone, without other units", "Only together with VRF IDUs", "Only together with an AHU Kit", "It cannot be connected at all"], 1),
 ("Яка максимальна загальна довжина трубопроводів для ATOM T 14/16 кВт?", "What is the maximum total piping length for ATOM T 14/16 kW?",
  ["40 м", "60 м", "100 м", "200 м"], ["40 m", "60 m", "100 m", "200 m"], 2),
 ("Яка максимальна довжина від першого рефнету до найдальшого IDU?", "What is the maximum length from the first branch joint to the farthest IDU?",
  ["5 м", "20 м", "40 м", "90 м"], ["5 m", "20 m", "40 m", "90 m"], 1),
 ("Який рефнет використовується в серії ATOM T?", "Which branch joint is used in the ATOM T range?",
  ["Підбирається з трьох типорозмірів", "FQZHN-01D для всіх розгалужень", "Трійник з мідної труби", "Колектор на 4 виходи"],
  ["Chosen from three sizes", "FQZHN-01D for all branches", "A copper tee", "A 4-way header"], 1),
 ("Яка мінімальна відстань від коліна 90° до рефнету?", "What is the minimum distance from a 90° bend to a branch joint?",
  ["100 мм", "250 мм", "Понад 500 мм", "Не має значення"], ["100 mm", "250 mm", "Over 500 mm", "It does not matter"], 2),
 ("Під яким тиском подають азот під час пайки?", "At what pressure is nitrogen fed during brazing?",
  ["0,02–0,03 МПа", "0,5 МПа", "1,5 МПа", "4,0 МПа"], ["0.02–0.03 MPa", "0.5 MPa", "1.5 MPa", "4.0 MPa"], 0),
 ("Коли виконують продувку трубопроводів?", "When is the piping purged?",
  ["Після підключення всіх IDU", "Після монтажу з’єднань, але до підключення IDU", "Після вакуумування", "Після заправки"],
  ["After connecting all IDUs", "After the joints are made but before connecting IDUs", "After evacuation", "After charging"], 1),
 ("Який кінцевий тиск азоту при опресуванні на мікровитоки і скільки триває витримка?", "What is the final nitrogen pressure for the micro-leak test and how long is the hold?",
  ["15 бар, 3 хв", "40 бар, 24 год", "5 бар, 1 год", "60 бар, 10 хв"], ["15 bar, 3 min", "40 bar, 24 h", "5 bar, 1 h", "60 bar, 10 min"], 1),
 ("Тиск азоту 38 бар при 24 °C. Через 22 год температура 22 °C. Який тиск нормальний?", "Nitrogen is 38 bar at 24 °C. After 22 h it is 22 °C. What pressure is normal?",
  ["38,0 бар", "37,8 бар", "36,0 бар", "34,2 бар"], ["38.0 bar", "37.8 bar", "36.0 bar", "34.2 bar"], 1),
 ("Скільки триває вакуумування після досягнення −1 бар?", "How long does evacuation continue after reaching −1 bar?",
  ["10 хвилин", "30 хвилин", "Не менше 2 годин", "24 години"], ["10 minutes", "30 minutes", "At least 2 hours", "24 hours"], 2),
 ("Що потрібно зробити перед першим пуском ATOM T?", "What must be done before the first start of ATOM T?",
  ["Подати живлення на ODU за 12 год, щоб прогріти картер", "Заправити 1 кг R32 понад норму", "Відкрити вентилі тільки наполовину", "Перевірити лінію P–Q мегаомметром"],
  ["Power the ODU 12 h ahead to warm the crankcase", "Add 1 kg of R32 above the charge", "Open the valves only halfway", "Test the P–Q line with a megger"], 0),
]
out = [{"uk": a, "en": b, "ou": c, "oe": d, "k": k} for a, b, c, d, k in Q]
json.dump(out, open(os.path.join(HERE, 'lesson3-questions.json'), 'w'), ensure_ascii=False)
key = '# Тест урок 3: ключ відповідей\n\n' + '\n'.join('%d. %s **%s**' % (i + 1, q[0], q[2][q[4]]) for i, q in enumerate(Q)) + '\n'
open(os.path.join(HERE, '..', 'lesson3-test-key.md'), 'w').write(key)
t = open('/mnt/project-files/lesson1/lesson1-test.html').read()
t = t.replace('<title>Тест · Урок 1 · Midea VRF</title>', '<title>Тест · Урок 3 · ATOM T: монтаж</title>')
t = t.replace('<span class="l-uk">Урок 1 · Тест</span><span class="l-en">Lesson 1 · Test</span>', '<span class="l-uk">Урок 3 · Тест</span><span class="l-en">Lesson 3 · Test</span>')
t = t.replace('<h1><span class="l-uk">Огляд систем <span class="c">Midea VRF</span></span><span class="l-en"><span class="c">Midea VRF</span> overview</span></h1>',
              '<h1><span class="l-uk">ATOM T: <span class="c">монтаж</span></span><span class="l-en">ATOM T: <span class="c">installation</span></span></h1>')
t = t.replace('15 запитань, одна правильна відповідь у кожному. Приблизно 10 хвилин.', '12 запитань, одна правильна відповідь у кожному. Приблизно 8 хвилин.')
t = t.replace('15 questions, one correct answer each. About 10 minutes.', '12 questions, one correct answer each. About 8 minutes.')
t = t.replace('Ви добре знаєте лінійку Midea VRF.', 'Ви знаєте правила монтажу і пуску ATOM T.').replace('You know the Midea VRF lineup well.', 'You know the ATOM T installation and start-up rules.')
t = re.sub(r'var Q=\[.*?\]\s*;', lambda m: 'var Q=' + json.dumps(out, ensure_ascii=False) + ';', t, count=1, flags=re.S)
assert 'Урок 3 · Тест' in t and 'ATOM T: <span' in t and 'FQZHN-01D' in t
open(os.path.join(HERE, '..', 'lesson3-test.html'), 'w').write(t)
print('ok', len(out))
