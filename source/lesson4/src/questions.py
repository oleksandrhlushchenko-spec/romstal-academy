import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q = [
 ("Скільки внутрішніх блоків максимально підключається до одного зовнішнього блока Quantum?", "What is the maximum number of indoor units per Quantum outdoor unit?",
  ["1", "4", "9", "36"], ["1", "4", "9", "36"], 1),
 ("Чи можна комбінувати два зовнішні блоки Quantum в одну систему?", "Can two Quantum outdoor units be combined into one system?",
  ["Так, до 2 модулів", "Так, до 3 модулів", "Ні, зовнішні блоки Quantum не комбінуються", "Тільки моделі 56 кВт"],
  ["Yes, up to 2 modules", "Yes, up to 3 modules", "No, Quantum outdoor units are not combined", "Only the 56 kW models"], 2),
 ("У якому діапазоні налаштовується вільний тиск канального блока MHG?", "What is the adjustable external static pressure range of the MHG ducted unit?",
  ["0–35 Па", "0–80 Па", "0–250 Па", "0–400 Па"], ["0–35 Pa", "0–80 Pa", "0–250 Pa", "0–400 Pa"], 3),
 ("Яке заводське значення тиску в канального блока MHG 40–56 кВт?", "What is the factory ESP setting of the MHG 40–56 kW ducted unit?",
  ["100 Па", "200 Па", "300 Па", "400 Па"], ["100 Pa", "200 Pa", "300 Pa", "400 Pa"], 2),
 ("До якої зовнішньої температури гріють зовнішні блоки Quantum 40–56 кВт?", "Down to what outdoor temperature do Quantum 40–56 kW outdoor units heat?",
  ["−15 °C", "−20 °C", "−25 °C", "−30 °C"], ["−15 °C", "−20 °C", "−25 °C", "−30 °C"], 3),
 ("Який вільний тиск вентилятора зовнішнього блока 40–56 кВт доступний на замовлення?", "What outdoor fan external static pressure is available to order for 40–56 kW?",
  ["До 35 Па", "До 80 Па", "До 120 Па", "До 400 Па"], ["Up to 35 Pa", "Up to 80 Pa", "Up to 120 Pa", "Up to 400 Pa"], 1),
 ("Що робить режим постійної витрати повітря, коли фільтр забивається?", "What does the constant airflow mode do when the filter clogs?",
  ["Вимикає блок з аварією", "Підвищує оберти вентилятора, щоб витрата не впала", "Зменшує тиск до 0 Па", "Перемикає блок в режим вентиляції"],
  ["Stops the unit with a fault", "Raises the fan speed so the airflow does not drop", "Reduces the pressure to 0 Pa", "Switches the unit to fan-only mode"], 1),
 ("Яка максимальна загальна довжина траси для Quantum 40–56 кВт?", "What is the maximum total piping length for Quantum 40–56 kW?",
  ["30 м", "50 м", "60 м", "100 м"], ["30 m", "50 m", "60 m", "100 m"], 2),
 ("Рідинна труба Ø15,9 мм, еквівалентна довжина 30 м. Яка дозаправка R410A?", "Liquid pipe Ø15.9 mm, equivalent length 30 m. What is the additional R410A charge?",
  ["1,7 кг", "3,3 кг", "5,1 кг", "15,6 кг"], ["1.7 kg", "3.3 kg", "5.1 kg", "15.6 kg"], 2),
 ("Як живиться канальний блок MHG?", "How is the MHG ducted unit powered?",
  ["Від зовнішнього блока по кабелю зв’язку", "Окремо, 220–240 В, 1 фаза", "Окремо, 380–415 В, 3 фази", "Від плати розширення"],
  ["From the outdoor unit via the communication cable", "Separately, 220–240 V, 1 phase", "Separately, 380–415 V, 3 phase", "From the expansion board"], 1),
]
out = [{"uk": a, "en": b, "ou": c, "oe": d, "k": k} for a, b, c, d, k in Q]
json.dump(out, open(os.path.join(HERE, 'lesson4-questions.json'), 'w'), ensure_ascii=False)
key = '# Тест урок 4: ключ відповідей\n\n' + '\n'.join('%d. %s **%s**' % (i + 1, q[0], q[2][q[4]]) for i, q in enumerate(Q)) + '\n'
open(os.path.join(HERE, '..', 'lesson4-test-key.md'), 'w').write(key)
t = open('/mnt/project-files/lesson1/lesson1-test.html').read()
t = t.replace('<title>Тест · Урок 1 · Midea VRF</title>', '<title>Тест · Урок 4 · Midea Quantum</title>')
t = t.replace('<span class="l-uk">Урок 1 · Тест</span><span class="l-en">Lesson 1 · Test</span>', '<span class="l-uk">Урок 4 · Тест</span><span class="l-en">Lesson 4 · Test</span>')
t = t.replace('<h1><span class="l-uk">Огляд систем <span class="c">Midea VRF</span></span><span class="l-en"><span class="c">Midea VRF</span> overview</span></h1>',
              '<h1><span class="l-uk">Midea <span class="c">Quantum</span></span><span class="l-en">Midea <span class="c">Quantum</span></span></h1>')
t = t.replace('15 запитань, одна правильна відповідь у кожному. Приблизно 10 хвилин.', '10 запитань, одна правильна відповідь у кожному. Приблизно 7 хвилин.')
t = t.replace('15 questions, one correct answer each. About 10 minutes.', '10 questions, one correct answer each. About 7 minutes.')
t = t.replace('Ви добре знаєте лінійку Midea VRF.', 'Ви знаєте, як підібрати і спроєктувати систему Quantum.').replace('You know the Midea VRF lineup well.', 'You know how to select and design a Quantum system.')
t = re.sub(r'var Q=\[.*?\]\s*;', lambda m: 'var Q=' + json.dumps(out, ensure_ascii=False) + ';', t, count=1, flags=re.S)
assert 'Урок 4 · Тест' in t and 'Midea <span class="c">Quantum' in t and '0–400' in t
open(os.path.join(HERE, '..', 'lesson4-test.html'), 'w').write(t)
print('ok', len(out))
