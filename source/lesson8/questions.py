import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q = [
 ("Що дає Romstal Selector на виході?", "What does Romstal Selector produce?",
  ["Робочий проєкт з кресленнями", "Попередній підбір обладнання Romstal зі специфікацією з артикулами", "Комерційну пропозицію з цінами і знижками", "Лише теплотехнічний розрахунок будівлі"],
  ["A detailed design with drawings", "A preliminary selection of Romstal equipment with an itemised specification", "A commercial offer with prices and discounts", "Only a building heat-loss calculation"], 1),
 ("Де в Romstal Selector показані ціни?", "Where does Romstal Selector show prices?",
  ["У специфікації", "Лише у звіті PDF", "Лише для фахівців Romstal", "Ніде: програма працює без цін"],
  ["In the specification", "Only in the PDF report", "Only for Romstal specialists", "Nowhere: the program works without prices"], 3),
 ("Звідки програма бере потужності обладнання?", "Where does the program take equipment capacities from?",
  ["З технічних мануалів виробника", "З відгуків монтажників", "Розраховує за площею без даних виробника", "З прайсу Romstal"],
  ["From the manufacturer's technical manuals", "From installer feedback", "From floor area only, without manufacturer data", "From the Romstal price list"], 0),
 ("Що відбувається з анкетою клієнта після кнопки «Надіслати менеджеру»?", "What happens to the client form after \u201cSend to manager\u201d?",
  ["Вона видаляється", "Дані разом з підбором надходять менеджеру Romstal", "Клієнту відкривається доступ фахівця", "Автоматично створюється замовлення"],
  ["It is deleted", "The data and the selection go to a Romstal manager", "The client gets specialist access", "An order is created automatically"], 1),
 ("Що варто задати в «Налаштуваннях» перед підбором?", "What should be set in Settings before selecting?",
  ["Лише мову інтерфейсу", "Кліматичний регіон, запас на труби, тарифи, ПІБ і телефон для PDF", "Ціни та знижки", "Нічого, налаштувань немає"],
  ["Only the interface language", "Climate region, pipe margin, tariffs, name and phone for the PDF", "Prices and discounts", "Nothing, there are no settings"], 1),
 ("У якому порядку програма перебирає системи кондиціонування?", "In which order does the program try air-conditioning systems?",
  ["V8 PRO → V8 EasyFit → ATOM T → спліт", "Спліт → ATOM T → V8 EasyFit → V8 PRO", "ATOM T → спліт → V8 PRO → V8 EasyFit", "Лише V8 PRO"],
  ["V8 PRO → V8 EasyFit → ATOM T → split", "Split → ATOM T → V8 EasyFit → V8 PRO", "ATOM T → split → V8 PRO → V8 EasyFit", "V8 PRO only"], 1),
 ("Коли в підборі кондиціонування з’являється Midea Quantum?", "When does Midea Quantum appear in an air-conditioning selection?",
  ["Для дуже великих приміщень (цехи, склади)", "Для квартир до 50 м²", "Лише як мульти-спліт", "Ніколи, Quantum у програмі немає"],
  ["For very large rooms (workshops, warehouses)", "For flats up to 50 m²", "Only as a multi-split", "Never, Quantum is not in the program"], 0),
 ("ATOM T: 3 ВБ по 5 м траси і запас на труби 10 %. Скільки труб 1/4\" і 1/2\" у специфікації?", "ATOM T: 3 IDUs with 5 m each and a 10 % pipe margin. How much 1/4\" and 1/2\" pipe is in the specification?",
  ["5 м", "15 м", "≈ 17 м", "30 м"], ["5 m", "15 m", "≈ 17 m", "30 m"], 2),
 ("Як програма подає рефнети і траси VRF V8?", "How does the program handle V8 VRF branch joints and piping?",
  ["Підбирає рефнети і рахує дозаправку автоматично", "Рядок «індивідуальний прорахунок»: їх рахують за техданими вручну", "Замінює їх на мідь Foma", "Не враховує зовсім і не попереджає"],
  ["Selects branch joints and the extra charge automatically", "A line \u201cindividual calculation\u201d: they are calculated manually from the tech data", "Replaces them with Foma copper", "Ignores them without any warning"], 1),
 ("Як отримати один звіт на весь об’єкт з кількох підборів?", "How do you get one report for a whole site from several selections?",
  ["Надіслати кожен підбір окремо", "Зібрати підбори в проєкт і вивантажити PDF або Excel", "Зробити скриншоти екрана", "Такої можливості немає"],
  ["Send each selection separately", "Collect the selections into a project and export PDF or Excel", "Take screenshots", "It is not possible"], 1),
]
out = [{"uk": a, "en": b, "ou": c, "oe": d, "k": k} for a, b, c, d, k in Q]
json.dump(out, open(os.path.join(HERE, 'lesson8-questions.json'), 'w'), ensure_ascii=False)
key = '# Тест урок 14: ключ відповідей\n\n' + '\n'.join('%d. %s **%s**' % (i + 1, q[0], q[2][q[4]]) for i, q in enumerate(Q)) + '\n'
open(os.path.join(HERE, '..', 'lesson8-test-key.md'), 'w').write(key)
t = open('/mnt/project-files/lesson1/lesson1-test.html').read()
t = t.replace('<title>Тест · Урок 1 · Midea VRF</title>', '<title>Тест · Урок 14 · Romstal Selector</title>')
t = t.replace('<span class="l-uk">Урок 1 · Тест</span><span class="l-en">Lesson 1 · Test</span>', '<span class="l-uk">Урок 14 · Тест</span><span class="l-en">Lesson 14 · Test</span>')
t = t.replace('<h1><span class="l-uk">Огляд систем <span class="c">Midea VRF</span></span><span class="l-en"><span class="c">Midea VRF</span> overview</span></h1>',
              '<h1><span class="l-uk">Підбір у <span class="c">Romstal Selector</span></span><span class="l-en">Selecting in <span class="c">Romstal Selector</span></span></h1>')
t = t.replace('15 запитань, одна правильна відповідь у кожному. Приблизно 10 хвилин.', '10 запитань, одна правильна відповідь у кожному. Приблизно 8 хвилин.')
t = t.replace('15 questions, one correct answer each. About 10 minutes.', '10 questions, one correct answer each. About 8 minutes.')
t = t.replace('Ви добре знаєте лінійку Midea VRF.', 'Ви вмієте підбирати обладнання в Romstal Selector.').replace('You know the Midea VRF lineup well.', 'You can select equipment in Romstal Selector.')
t = re.sub(r'var Q=\[.*?\]\s*;', lambda m: 'var Q=' + json.dumps(out, ensure_ascii=False) + ';', t, count=1, flags=re.S)
assert 'Урок 14 · Тест' in t and 'Romstal Selector</span></span>' in t and 'Foma' in t and 'Урок 1' not in t.split('<script')[0]
open(os.path.join(HERE, '..', 'lesson8-test.html'), 'w').write(t)
print('ok', len(out))
