import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q = [
 ("Яка максимальна температура води на виході в Mars 35 і Mars Large?", "What is the maximum leaving water temperature of Mars 35 and Mars Large?",
  ["+65 °C", "+75 °C", "+85 °C", "+95 °C"], ["+65 °C", "+75 °C", "+85 °C", "+95 °C"], 2),
 ("Скільки блоків Mars Large можна з’єднати паралельно в одну систему?", "How many Mars Large units can be connected in parallel in one system?",
  ["3", "4", "8", "16"], ["3", "4", "8", "16"], 2),
 ("Що дає технологія EVI в компресорі Mars 35?", "What does EVI technology give the Mars 35 compressor?",
  ["Тихішу роботу вентилятора", "Пара з економайзера йде в проміжний порт компресора, і в мороз тепла більше", "Можливість працювати без буферного бака", "Нагрів води до +95 °C"],
  ["Quieter fan operation", "Vapour from the economiser enters an intermediate compressor port, giving more heat in frost", "Operation without a buffer tank", "Water heating to +95 °C"], 1),
 ("Скільки компресорів і контурів холодоагенту в одному блоці Mars Large?", "How many compressors and refrigerant circuits does one Mars Large unit have?",
  ["1 компресор, 1 контур", "2 компресори, 1 контур", "2 компресори, 2 контури", "4 компресори, 2 контури"],
  ["1 compressor, 1 circuit", "2 compressors, 1 circuit", "2 compressors, 2 circuits", "4 compressors, 2 circuits"], 2),
 ("Навіщо в Mars Large мікробульбашковий клапан на вихідній трубі води?", "What is the micro-bubble valve on the Mars Large water outlet for?",
  ["Видаляє повітря при заповненні системи", "Відокремлює R290, якщо холодоагент потрапив у воду", "Підтримує тиск у розширювальному баку", "Зливає воду при морозі"],
  ["It removes air when filling the system", "It separates R290 if refrigerant gets into the water", "It keeps pressure in the expansion tank", "It drains water in frost"], 1),
 ("У якому діапазоні температур надворі Mars працює на опалення і ГВП?", "In what outdoor temperature range does Mars run heating and DHW?",
  ["−15…+48 °C", "−20…+35 °C", "−25…+43 °C", "−30…+55 °C"], ["−15…+48 °C", "−20…+35 °C", "−25…+43 °C", "−30…+55 °C"], 2),
 ("Емпірична оцінка буфера з техданих Mars Large для комфортного кондиціонування: 10 л/кВт. Який буфер для одного блока 70 кВт?", "The Mars Large tech data rule of thumb for comfort applications is 10 L/kW. What buffer suits one 70 kW unit?",
  ["70 л", "350 л", "700 л", "1400 л"], ["70 L", "350 L", "700 L", "1400 L"], 2),
 ("Хто готує ГВП у каскаді Mars 35?", "Which unit makes DHW in a Mars 35 cascade?",
  ["Усі блоки по черзі", "Тільки ведучий блок", "Тільки останній ведений блок", "ГВП у каскаді недоступна"],
  ["All units in turn", "Only the master unit", "Only the last slave unit", "DHW is not available in a cascade"], 1),
 ("Яким має бути антифриз, якщо Mars Large працює в низькотемпературному режимі?", "What antifreeze is required when Mars Large runs in low-temperature mode?",
  ["Не менше 10 % об’єму", "Не менше 30 % об’єму, точка замерзання на 5,5 °C нижче мінімуму на об’єкті", "Будь-який, головне — без води", "Антифриз заборонений"],
  ["At least 10 % by volume", "At least 30 % by volume, freezing point 5.5 °C below the site minimum", "Any, as long as there is no water", "Antifreeze is not allowed"], 1),
 ("Яка модель має вбудований циркуляційний насос (напір 12 м) і розширювальний бак?", "Which model has a built-in circulation pump (12 m head) and expansion tank?",
  ["Mars 35", "Mars Large 50 без гідромодуля", "Mars Large 70 без гідромодуля", "Жодна"],
  ["Mars 35", "Mars Large 50 without hydro module", "Mars Large 70 without hydro module", "None"], 0),
]
out = [{"uk": a, "en": b, "ou": c, "oe": d, "k": k} for a, b, c, d, k in Q]
json.dump(out, open(os.path.join(HERE, 'lesson6-questions.json'), 'w'), ensure_ascii=False)
key = '# Тест урок 10: ключ відповідей\n\n' + '\n'.join('%d. %s **%s**' % (i + 1, q[0], q[2][q[4]]) for i, q in enumerate(Q)) + '\n'
open(os.path.join(HERE, '..', 'lesson6-test-key.md'), 'w').write(key)
t = open('/mnt/project-files/lesson1/lesson1-test.html').read()
t = t.replace('<title>Тест · Урок 1 · Midea VRF</title>', '<title>Тест · Урок 10 · Romstal EcoHeat 500 Mars 35–70 кВт</title>')
t = t.replace('<span class="l-uk">Урок 1 · Тест</span><span class="l-en">Lesson 1 · Test</span>', '<span class="l-uk">Урок 10 · Тест</span><span class="l-en">Lesson 10 · Test</span>')
t = t.replace('<h1><span class="l-uk">Огляд систем <span class="c">Midea VRF</span></span><span class="l-en"><span class="c">Midea VRF</span> overview</span></h1>',
              '<h1><span class="l-uk">Теплові насоси <span class="c">EcoHeat 500 Mars</span> 35–70 кВт</span><span class="l-en"><span class="c">EcoHeat 500 Mars</span> heat pumps 35–70 kW</span></h1>')
t = t.replace('15 запитань, одна правильна відповідь у кожному. Приблизно 10 хвилин.', '10 запитань, одна правильна відповідь у кожному. Приблизно 7 хвилин.')
t = t.replace('15 questions, one correct answer each. About 10 minutes.', '10 questions, one correct answer each. About 7 minutes.')
t = t.replace('Ви добре знаєте лінійку Midea VRF.', 'Ви знаєте, як підібрати тепловий насос EcoHeat Mars.').replace('You know the Midea VRF lineup well.', 'You know how to select an EcoHeat Mars heat pump.')
t = re.sub(r'var Q=\[.*?\]\s*;', lambda m: 'var Q=' + json.dumps(out, ensure_ascii=False) + ';', t, count=1, flags=re.S)
assert 'Урок 10 · Тест' in t and 'EcoHeat 500 Mars</span> 35' in t and 'Мікробульбашковий'.lower() in t.lower()
open(os.path.join(HERE, '..', 'lesson6-test.html'), 'w').write(t)
print('ok', len(out))
