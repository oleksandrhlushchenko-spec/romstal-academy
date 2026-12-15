import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q = [
 ("Чим VRF з рекуперацією (V6R) відрізняється від VRF теплового насоса?", "How does a heat recovery VRF (V6R) differ from a heat pump VRF?",
  ["Працює лише на охолодження", "Різні ВБ однієї системи можуть одночасно охолоджувати й гріти", "Не потребує зовнішнього блока", "Працює на воді замість холодоагенту"],
  ["It only cools", "Different IDUs of one system can cool and heat at the same time", "It needs no outdoor unit", "It runs on water instead of refrigerant"], 1),
 ("Які три труби прокладають у системі V6R?", "Which three pipes run in a V6R system?",
  ["Подача, зворотка, дренаж", "Газ високого тиску, газ низького тиску, рідина", "Дві рідинні й одна газова", "Холодоагент, вода, повітря"],
  ["Supply, return, drain", "High pressure gas, low pressure gas, liquid", "Two liquid pipes and one gas pipe", "Refrigerant, water, air"], 1),
 ("Яку функцію виконує MS-блок?", "What does the MS box do?",
  ["Розподіляє електроживлення ВБ", "З’єднує газову трубу ВБ з лінією високого або низького тиску, задаючи режим тепла чи холоду", "Збирає конденсат", "Заміняє зовнішній блок"],
  ["Distributes power to the IDUs", "Connects the IDU gas pipe to the high or low pressure line, setting heating or cooling", "Collects condensate", "Replaces the outdoor unit"], 1),
 ("Режим «переважно охолодження»: як працює теплообмінник зовнішнього блока?", "“Mainly cooling” mode: how does the outdoor unit heat exchanger work?",
  ["Як випарник", "Як конденсатор: скидає надлишок тепла назовні", "Вимкнений повністю", "Як гідромодуль"],
  ["As an evaporator", "As a condenser: it rejects the surplus heat outdoors", "Completely off", "As a hydro module"], 1),
 ("Який максимальний коефіцієнт комбінації для одного модуля V6R лише з ВБ?", "What is the maximum combination ratio for a single V6R module with IDUs only?",
  ["100 %", "130 %", "150 %", "200 %"], ["100 %", "130 %", "150 %", "200 %"], 3),
 ("Скільки ВБ і якої сумарної потужності можна підключити до одного порту MS04–MS12?", "How many IDUs of what total capacity can be connected to one MS04–MS12 port?",
  ["До 5 ВБ, до 16 кВт", "До 8 ВБ, до 32 кВт", "До 3 ВБ, до 10 кВт", "До 47 ВБ, до 85 кВт"],
  ["Up to 5 IDUs, up to 16 kW", "Up to 8 IDUs, up to 32 kW", "Up to 3 IDUs, up to 10 kW", "Up to 47 IDUs, up to 85 kW"], 0),
 ("Як підключити ВБ потужністю 22,4 кВт до MS08?", "How do you connect a 22.4 kW IDU to an MS08?",
  ["До будь-яких двох сусідніх портів", "До двох портів, об’єднаних рефнетом FQZHN-09A, лише парою 1+2, 3+4 тощо", "До одного порту напряму", "Такий ВБ не можна підключити до V6R"],
  ["To any two adjacent ports", "To two ports merged with an FQZHN-09A joint, only as a pair 1+2, 3+4 etc.", "Directly to one port", "Such an IDU cannot be used with V6R"], 1),
 ("Серверна має охолоджуватися взимку при −12 °C надворі. Що обрати?", "A server room must be cooled in winter at −12 °C outdoors. What do you choose?",
  ["Будь-який порт MS12", "MS01: охолодження від −15 °C доступне лише через нього", "Гідромодуль", "Це неможливо для V6R"],
  ["Any MS12 port", "MS01: cooling from −15 °C is only available through it", "A hydro module", "This is impossible for V6R"], 1),
 ("Куди можна підключати високотемпературний гідромодуль?", "Where can the high temperature hydro module be connected?",
  ["Лише до порту MS-блока", "Лише до рефнетів, ніколи до MS-блока чи колектора", "До колектора DXFQT8", "Напряму до зовнішнього блока окремою трасою"],
  ["Only to an MS box port", "Only to branch joints, never to an MS box or a header", "To a DXFQT8 header", "Directly to the outdoor unit with a separate line"], 1),
 ("Яка максимальна загальна довжина траси V6R лише з ВБ і як рахують магістралі від першого рефнета до MS?", "What is the maximum total V6R piping length with IDUs only, and how are the mains from the first joint to the MS counted?",
  ["560 м, як є", "1000 м, магістралі до MS рахують подвійно", "1000 м, магістралі до MS не рахують", "600 м, магістралі до MS рахують подвійно"],
  ["560 m, as they are", "1000 m, mains to the MS are counted twice", "1000 m, mains to the MS are not counted", "600 m, mains to the MS are counted twice"], 1),
]
POS = [1, 3, 2, 0, 3, 0, 2, 1, 3, 2]
def mv(q, p):
    a, b, c, d, k = q
    c, d = list(c), list(d)
    c[k], c[p] = c[p], c[k]; d[k], d[p] = d[p], d[k]
    return (a, b, c, d, p)
Q = [mv(q, p) for q, p in zip(Q, POS)]
out = [{"uk": a, "en": b, "ou": c, "oe": d, "k": k} for a, b, c, d, k in Q]
json.dump(out, open(os.path.join(HERE, 'lesson10-questions.json'), 'w'), ensure_ascii=False)
key = '# Тест урок 10: ключ відповідей\n\n' + '\n'.join('%d. %s **%s**' % (i + 1, q[0], q[2][q[4]]) for i, q in enumerate(Q)) + '\n'
open(os.path.join(HERE, '..', 'lesson10-test-key.md'), 'w').write(key)
t = open('/mnt/project-files/lesson1/lesson1-test.html').read()
t = t.replace('<title>Тест · Урок 1 · Midea VRF</title>', '<title>Тест · Урок 10 · Midea V6R: VRF з рекуперацією теплоти</title>')
t = t.replace('<span class="l-uk">Урок 1 · Тест</span><span class="l-en">Lesson 1 · Test</span>', '<span class="l-uk">Урок 10 · Тест</span><span class="l-en">Lesson 10 · Test</span>')
t = t.replace('<h1><span class="l-uk">Огляд систем <span class="c">Midea VRF</span></span><span class="l-en"><span class="c">Midea VRF</span> overview</span></h1>',
              '<h1><span class="l-uk">Midea <span class="c">V6R</span>: VRF з рекуперацією теплоти</span><span class="l-en">Midea <span class="c">V6R</span>: heat recovery VRF</span></h1>')
t = t.replace('15 запитань, одна правильна відповідь у кожному. Приблизно 10 хвилин.', '10 запитань, одна правильна відповідь у кожному. Приблизно 7 хвилин.')
t = t.replace('15 questions, one correct answer each. About 10 minutes.', '10 questions, one correct answer each. About 7 minutes.')
t = t.replace('Ви добре знаєте лінійку Midea VRF.', 'Ви розумієте, як працює і як проєктується VRF Midea V6R з рекуперацією.').replace('You know the Midea VRF lineup well.', 'You understand how the Midea V6R heat recovery VRF works and how to design it.')
t = re.sub(r'var Q=\[.*?\]\s*;', lambda m: 'var Q=' + json.dumps(out, ensure_ascii=False) + ';', t, count=1, flags=re.S)
assert 'Урок 10 · Тест' in t and 'V6R</span>: VRF' in t and 'FQZHN-09A' in t
open(os.path.join(HERE, '..', 'lesson10-test.html'), 'w').write(t)
print('ok', len(out))
