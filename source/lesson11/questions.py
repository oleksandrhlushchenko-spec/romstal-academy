"""Тест уроку 11 (12 запитань): генерує lesson11-questions.json, ../lesson11-test.html (з шаблону тесту уроку 9) і ../lesson11-test-key.md"""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q = [
 ("Чому в проєкті з VRF окремо потрібна вентиляція?", "Why does a VRF project need separate ventilation?",
  ["VRF подає свіже повітря лише в режимі обігріву", "Внутрішні блоки VRF лише перемішують повітря приміщення і не подають свіжого", "Через шум зовнішнього блока", "VRF не працює без рекуператора"],
  ["VRF supplies fresh air only in heating", "VRF indoor units only recirculate room air and supply no fresh air", "Because of outdoor unit noise", "VRF cannot run without a recuperator"], 1),
 ("Який діапазон витрати повітря в лінійці Midea HRV DC у прайсі Ромстал?", "What airflow range does the Midea HRV DC line in the Romstal range cover?",
  ["50–500 м³/год", "200–2000 м³/год", "1000–10 000 м³/год", "2500–25 000 м³/год"], ["50–500 m³/h", "200–2000 m³/h", "1000–10 000 m³/h", "2500–25 000 m³/h"], 1),
 ("Що повертає ентальпійний теплообмінник HRV?", "What does the HRV enthalpy core return?",
  ["Лише тепло", "Тепло і частину вологи, потоки не змішуються", "Частину витяжного повітря назад у приміщення", "Лише вологу"],
  ["Heat only", "Heat and part of the moisture, the airflows do not mix", "Part of the extract air back into the room", "Moisture only"], 1),
 ("Як працює режим Auto у HRV з байпасом?", "How does Auto mode work in an HRV with a bypass?",
  ["Завжди рекуперація", "Якщо |T1 − T4| > 5 K — рекуперація, інакше байпас", "Байпас вмикається за таймером", "Перемикає швидкості вентилятора за CO₂"],
  ["Always heat exchange", "If |T1 − T4| > 5 K heat exchange, otherwise bypass", "The bypass opens on a timer", "It switches fan speed by CO₂"], 1),
 ("Що відбувається з HRV, коли температура свіжого повітря на вході T4 опускається до −8 °C?", "What happens to the HRV when the fresh intake temperature T4 drops to −8 °C?",
  ["Вмикається вбудований електронагрівач", "Вентилятори зупиняються (захист від холодного повітря)", "Блок переходить у байпас", "Нічого, працює як звичайно"],
  ["A built-in electric heater switches on", "The fans stop (anti-cold air restriction)", "The unit switches to bypass", "Nothing, it runs as usual"], 1),
 ("HRV-D1000(C): 1000 м³/год, −7 °C надворі, 22 °C у приміщенні, температурний ККД 82,8 %. Яка приблизно температура припливу?", "HRV-D1000(C): 1000 m³/h, −7 °C outdoors, 22 °C indoors, temperature efficiency 82.8 %. What is the supply temperature, approximately?",
  ["5 °C", "11 °C", "17 °C", "22 °C"], ["5 °C", "11 °C", "17 °C", "22 °C"], 2),
 ("Що відбувається з вільним тиском HRV, якщо замість G4 поставити фільтри F7 + M5?", "What happens to HRV external static pressure if F7 + M5 filters replace G4?",
  ["Зростає, бо фільтри щільніші", "Падає, тому робочу точку перевіряють за кривою для цих фільтрів", "Не змінюється", "Блок автоматично переходить на швидкість L"],
  ["It rises because the filters are denser", "It drops, so the duty point is checked on the curve for these filters", "It does not change", "The unit switches to L speed automatically"], 1),
 ("З якими зовнішніми блоками НЕ сумісний V8 HRV?", "Which outdoor units are NOT compatible with the V8 HRV?",
  ["V8 і V8 Mini", "V6 і V6R", "V4+ і V5X", "VC Pro і Mini C"], ["V8 and V8 Mini", "V6 and V6R", "V4+ and V5X", "VC Pro and Mini C"], 2),
 ("Для чого потрібен AHU Kit?", "What is the AHU Kit for?",
  ["Для підключення рекуператора HRV до BMS", "Щоб під’єднати DX-установку прямого випаровування до зовнішнього блока VRF", "Щоб замінити зовнішній блок у малих системах", "Для керування водяним калорифером"],
  ["To connect an HRV recuperator to a BMS", "To connect a direct-expansion AHU to a VRF outdoor unit", "To replace the outdoor unit in small systems", "To control a water heating coil"], 1),
 ("Скільки AHU Kit можна з’єднати паралельно на одну AHU і яке правило діє?", "How many AHU Kits can be paralleled on one AHU, and what rule applies?",
  ["До 2, будь-які моделі", "До 4, найбільша і найменша моделі мають бути сусідніми", "До 8, лише однакові моделі", "Паралельне з’єднання заборонене"],
  ["Up to 2, any models", "Up to 4, the largest and smallest models must be adjacent", "Up to 8, identical models only", "Paralleling is not allowed"], 1),
 ("AHU разом зі звичайними внутрішніми блоками VRF в одній системі: який спосіб керування AHU Kit допустимий?", "AHU together with standard VRF indoor units in one system: which AHU Kit control method is allowed?",
  ["За температурою припливного повітря TA", "За температурою зворотного повітря T1", "Продуктивністю від DDC 0–10 В", "Будь-який"],
  ["By supply air temperature TA", "By return air temperature T1", "By capacity from a 0–10 V DDC", "Any"], 1),
 ("Які обмеження монтажу AHU Kit правильні?", "Which AHU Kit installation limits are correct?",
  ["Kit можна ставити на зовнішній блок, траса Kit — AHU до 30 м", "Kit вертикально, траса Kit — AHU не більше 8 м, живлення окреме від зовнішнього блока", "Kit лише горизонтально, спільне живлення із зовнішнім блоком", "Обмежень немає"],
  ["The Kit may sit on the outdoor unit, Kit–AHU piping up to 30 m", "Kit vertical, Kit–AHU piping max 8 m, power separate from the outdoor unit", "Kit horizontal only, shared supply with the outdoor unit", "There are no limits"], 1),
]


def _mv(q, new):
    a, b, ou, oe, k = q
    ou, oe = ou[:], oe[:]
    ou[k], ou[new] = ou[new], ou[k]; oe[k], oe[new] = oe[new], oe[k]
    return (a, b, ou, oe, new)


for _i, _n in ((0, 3), (2, 0), (3, 2), (6, 3), (8, 0), (9, 2), (11, 3), (4, 2)):
    Q[_i] = _mv(Q[_i], _n)
out = [{"uk": a, "en": b, "ou": c, "oe": d, "k": k} for a, b, c, d, k in Q]
J = json.dumps(out, ensure_ascii=False)
open(os.path.join(HERE, 'lesson11-questions.json'), 'w').write(J)

# test page from the lesson 9 template
t = open('/mnt/project-files/lesson9/lesson9-test.html').read()
t = re.sub(r'var Q=\[.*?\];', lambda m: 'var Q=' + J + ';', t, count=1, flags=re.S)
t = t.replace('<title>Тест · Урок 9 · Обв’язка теплових насосів до 16 кВт</title>', '<title>Тест · Урок 11 · Вентиляція з Midea VRF</title>')
t = t.replace('<span class="l-uk">Урок 9 · Тест</span><span class="l-en">Lesson 9 · Test</span>', '<span class="l-uk">Урок 11 · Тест</span><span class="l-en">Lesson 11 · Test</span>')
t = re.sub(r'<h1><span class="l-uk">.*?</h1>', '<h1><span class="l-uk">Вентиляція з <span class="c">Midea VRF</span></span><span class="l-en">Ventilation with <span class="c">Midea VRF</span></span></h1>', t, count=1, flags=re.S)
t = t.replace('10 запитань', '12 запитань').replace('10 questions', '12 questions').replace('Приблизно 7 хвилин', 'Приблизно 8 хвилин').replace('About 7 minutes', 'About 8 minutes')
assert 'Урок 11 · Тест' in t and 'HRV' in t and 'Урок 9' not in t, [m.start() for m in re.finditer('Урок 9', t)]
open(os.path.join(HERE, '..', 'lesson11-test.html'), 'w').write(t)

key = '# Тест урок 11: ключ відповідей\n\n' + ''.join('%d. %s **%s**\n' % (i + 1, q['uk'], q['ou'][q['k']]) for i, q in enumerate(out))
open(os.path.join(HERE, '..', 'lesson11-test-key.md'), 'w').write(key)
print('questions', len(out), 'keys', [q['k'] for q in out])
