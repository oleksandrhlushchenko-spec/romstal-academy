import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q = [
 ("Як рахують коефіцієнт комбінації (CR)?", "How is the combination ratio (CR) calculated?",
  ["Сума кВт ЗБ / сума кВт ВБ", "Сума індексів ВБ / індекс ЗБ × 100 %", "Кількість ВБ / максимальна кількість ВБ", "Довжина траси / допустима довжина"],
  ["Sum of ODU kW / sum of IDU kW", "Sum of IDU indices / ODU index × 100 %", "Number of IDUs / maximum number of IDUs", "Pipe length / allowable length"], 1),
 ("Які межі CR для системи лише зі стандартними ВБ (без опцій)?", "What are the CR limits for a system with standard IDUs only (no options)?",
  ["30–100 %", "50–100 %", "50–130 %", "80–200 %"], ["30–100 %", "50–100 %", "50–130 %", "80–200 %"], 2),
 ("Блоки свіжого повітря разом зі стандартними ВБ: які обмеження?", "Fresh air units together with standard IDUs: what are the limits?",
  ["Свіже повітря ≤ 30 % потужності ЗБ, загальний CR ≤ 100 %", "Свіже повітря ≤ 50 %, CR ≤ 130 %", "Обмежень немає", "Таке поєднання заборонене"],
  ["Fresh air ≤ 30 % of ODU capacity, total CR ≤ 100 %", "Fresh air ≤ 50 %, CR ≤ 130 %", "No limits", "This combination is forbidden"], 0),
 ("За якою температурою в приміщенні підбирають ВБ на охолодження за таблицею продуктивності?", "Which indoor temperature is used to pick an IDU for cooling from its capacity table?",
  ["За температурою надворі", "За розрахунковою температурою вологого термометра (WB) у приміщенні", "Лише за номінальною потужністю", "За температурою холодоагенту"],
  ["The outdoor temperature", "The indoor design wet-bulb (WB) temperature", "Only the nominal rating", "The refrigerant temperature"], 1),
 ("Сума індексів ВБ 706, ЗБ V8 PRO 56 кВт (індекс 560). Який CR?", "IDU indices total 706, ODU V8 PRO 56 kW (index 560). What is the CR?",
  ["79 %", "100 %", "126 %", "141 %"], ["79 %", "100 %", "126 %", "141 %"], 2),
 ("Що враховує поправковий коефіцієнт K1?", "What does the K1 correction factor account for?",
  ["Температуру надворі", "Еквівалентну довжину траси і перепад висот", "Обмерзання теплообмінника", "Кількість рефнетів у системі"],
  ["Outdoor temperature", "Equivalent pipe length and height difference", "Heat exchanger frosting", "Number of branch joints"], 1),
 ("Чому для обігріву продуктивність з таблиці множать на коефіцієнт обмерзання?", "Why is the heating capacity from the table multiplied by a frosting factor?",
  ["Таблиці тепла не враховують втрати на обмерзання і відтайку", "Щоб урахувати довжину траси", "Щоб урахувати CR", "Це потрібно лише для R32"],
  ["Heating tables exclude frosting and defrost losses", "To account for pipe length", "To account for CR", "Only needed for R32"], 0),
 ("EasyFit: від першого рефнета до найдальшого ВБ можна до 90 м замість 40 м, якщо…", "EasyFit: from the first joint to the farthest IDU, 90 m instead of 40 m is allowed if…",
  ["…ЗБ стоїть нижче за ВБ", "…кожне відгалуження ≤ 40 м, різниця найдальшої і найближчої гілки ≤ 40 м і газові внутрішні магістралі збільшено на типорозмір", "…CR не більше 100 %", "…використано трійники замість рефнетів"],
  ["…the ODU is below the IDUs", "…each branch ≤ 40 m, farthest minus nearest branch ≤ 40 m and inner gas mains are upsized one step", "…CR is no more than 100 %", "…tees are used instead of branch joints"], 1),
 ("ЗБ вище за ВБ більш ніж на 20 м. Що рекомендують на газовій магістралі?", "The ODU is more than 20 m above the IDUs. What is recommended on the gas main?",
  ["Зворотний клапан кожні 5 м", "Маслопідйомну петлю кожні 10 м", "Збільшити рідинну трубу", "Нічого, обмежень немає"],
  ["A check valve every 5 m", "An oil trap every 10 m", "Upsize the liquid pipe", "Nothing, there are no limits"], 1),
 ("За чим обирають рефнет і діаметр внутрішньої магістралі після нього?", "What determines a branch joint and the inner main size after it?",
  ["За сумою індексів ВБ після рефнета", "За потужністю ЗБ", "За довжиною траси", "За кількістю ВБ у системі"],
  ["The sum of IDU indices downstream", "The ODU capacity", "The pipe length", "The number of IDUs in the system"], 0),
 ("Як рахують дозаправку R410A?", "How is the R410A extra charge calculated?",
  ["За довжиною газових труб", "Сума довжин рідинних труб кожного діаметра × кг/м для цього діаметра", "Фіксовано 10 % від заводської заправки", "За кількістю ВБ × 0,5 кг"],
  ["By gas pipe length", "Sum of liquid pipe lengths of each diameter × kg/m for that diameter", "A fixed 10 % of the factory charge", "Number of IDUs × 0.5 kg"], 1),
 ("Яку граничну концентрацію R410A використовують для перевірки найменшого приміщення?", "Which R410A concentration limit is used to check the smallest room?",
  ["0,044 кг/м³", "0,44 кг/м³", "4,4 кг/м³", "44 кг/м³"], ["0.044 kg/m³", "0.44 kg/m³", "4.4 kg/m³", "44 kg/m³"], 1),
]
out = [{"uk": a, "en": b, "ou": c, "oe": d, "k": k} for a, b, c, d, k in Q]
json.dump(out, open(os.path.join(HERE, 'lesson7-questions.json'), 'w'), ensure_ascii=False)
key = '# Тест урок 7: ключ відповідей\n\n' + '\n'.join('%d. %s **%s**' % (i + 1, q[0], q[2][q[4]]) for i, q in enumerate(Q)) + '\n'
open(os.path.join(HERE, '..', 'lesson7-test-key.md'), 'w').write(key)
t = open('/mnt/project-files/lesson1/lesson1-test.html').read()
t = t.replace('<title>Тест · Урок 1 · Midea VRF</title>', '<title>Тест · Урок 7 · Підбір і проєктування VRF Midea V8</title>')
t = t.replace('<span class="l-uk">Урок 1 · Тест</span><span class="l-en">Lesson 1 · Test</span>', '<span class="l-uk">Урок 7 · Тест</span><span class="l-en">Lesson 7 · Test</span>')
t = t.replace('<h1><span class="l-uk">Огляд систем <span class="c">Midea VRF</span></span><span class="l-en"><span class="c">Midea VRF</span> overview</span></h1>',
              '<h1><span class="l-uk">Підбір і проєктування <span class="c">VRF Midea V8</span></span><span class="l-en">Selecting and designing <span class="c">Midea V8 VRF</span></span></h1>')
t = t.replace('15 запитань, одна правильна відповідь у кожному. Приблизно 10 хвилин.', '12 запитань, одна правильна відповідь у кожному. Приблизно 8 хвилин.')
t = t.replace('15 questions, one correct answer each. About 10 minutes.', '12 questions, one correct answer each. About 8 minutes.')
t = t.replace('Ви добре знаєте лінійку Midea VRF.', 'Ви вмієте підібрати VRF-систему Midea V8 за техданими.').replace('You know the Midea VRF lineup well.', 'You can select a Midea V8 VRF system from the tech data.')
t = re.sub(r'var Q=\[.*?\]\s*;', lambda m: 'var Q=' + json.dumps(out, ensure_ascii=False) + ';', t, count=1, flags=re.S)
assert 'Урок 7 · Тест' in t and 'VRF Midea V8</span></span>' in t and 'Маслопідйомну' in t
open(os.path.join(HERE, '..', 'lesson7-test.html'), 'w').write(t)
print('ok', len(out))
