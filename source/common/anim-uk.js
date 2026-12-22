(function(){if(!document.querySelector("[data-anim],[data-anim-inline]"))return;
var LBL_DIALOG="Анімація переваги";
var st=document.createElement("style");st.textContent=":root{--cold:#2c78b0;--warm:#e8862a;--hot:#d5361e;--warm-text:#a85400;--ok:#1f9d6b;--brand:var(--red);--box:#f8fafb;--card:#f8fafb;--track:#d4dde4;--pipe:#a7b8c6;--on:#fff;--shadow:0 24px 60px rgba(16,32,44,.22)}:root[data-theme=dark]{--cold:#5ba8de;--warm:#f4a04a;--hot:#ff6b4e;--warm-text:#f4a04a;--ok:#3ccf95;--box:#14223a;--card:#14223a;--track:#1f2d45;--pipe:#4a6582;--on:#0b1220;--shadow:0 24px 60px rgba(0,0,0,.55)}.feat .an{cursor:pointer;border:1.5px solid transparent;transition:border-color .2s}.feat .an:hover,.feat .an:focus-visible{border-color:var(--red);outline:none}.feat .ahint{position:absolute;right:14px;top:14px;width:26px;height:26px;border-radius:50%;background:var(--red)}.feat .ahint::after{content:\"\";position:absolute;left:10px;top:8px;border-left:8px solid #fff;border-top:5px solid transparent;border-bottom:5px solid transparent}.ascheme{margin-top:8px;border:1px solid var(--line);border-radius:16px;background:var(--box);overflow:hidden}.ascheme .apop{padding:14px 16px 16px}.ascheme .aph{padding-right:0}.ascheme .aph h3{display:none}.ascheme .apctl{display:none}@media(max-width:700px){.ascheme .apop{overflow-x:auto}.ascheme .apop>svg{min-width:720px}}.apop button:focus-visible{outline:3px solid var(--red);outline-offset:2px}/* expanded window */\n.avov{position:fixed;inset:0;background:rgba(8,18,26,.28);opacity:0;transition:opacity .25s;z-index:20}\n.avov.on{opacity:1}\n.avpn{position:fixed;z-index:21;background:var(--bg);border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow);transform-origin:0 0;overflow:auto;overscroll-behavior:contain}\n.avpn.anim{transition:transform .32s cubic-bezier(.2,.8,.2,1),opacity .25s}\n.apop{position:relative;padding:18px 20px 20px}\n.apop .aph{padding-right:52px}\n.apop .ax{position:absolute;top:14px;right:14px}\n.aph{display:flex;gap:12px 18px;align-items:flex-start;justify-content:space-between;flex-wrap:wrap;margin-bottom:6px}\n.aph h3{font-size:22px;line-height:1.2;margin:0 0 4px;font-weight:800}\n.aph p{margin:0;color:var(--mut);font-size:14.5px;max-width:80ch}\n.aph>div:first-child{flex:1 1 420px}\n.apctl{display:flex;gap:8px;align-items:center;flex-wrap:wrap}\n.ax{width:40px;height:40px;border-radius:50%;border:0;background:var(--pan);color:var(--ink);font:400 26px/1 inherit,sans-serif;cursor:pointer}\n.ax:hover{background:var(--line)}\n.apop svg{display:block;width:100%;height:auto}\n.apop svg text{font-family:inherit,system-ui,sans-serif}\n/* EVI diagram, reference style */\n.dg{--zone:var(--cold);margin-top:6px;max-height:max(320px,calc(100vh - 360px))}\n.dg .track{fill:none;stroke:var(--pipe);stroke-width:12;stroke-linecap:round;stroke-linejoin:round}\n.dg .track.br{stroke-width:9}\n.dg .comp .shape{fill:var(--card);stroke:var(--line);stroke-width:2;transition:stroke .3s,stroke-width .3s}\n.dg .comp.active .shape{stroke:var(--zone);stroke-width:4}\n.dg .fin{stroke:var(--line);stroke-width:1.5;fill:none}\n.dg .name{font-size:21px;font-weight:700;fill:var(--ink)}\n.dg .temp{font-size:24px;font-weight:800}\n.dg .side{font-size:16px;font-weight:600;fill:var(--mut)}\n.dg .badge circle{fill:var(--mut);transition:fill .3s}\n.dg .badge text{font-size:14px;font-weight:800;fill:var(--bg);text-anchor:middle}\n.dg .badge.active circle{fill:var(--zone)}\n.dg .badge.active text{fill:var(--on)}\n.dg .valve{fill:var(--card);stroke:var(--ink);stroke-width:2;stroke-linejoin:round}\n.dg .off{opacity:.35;transition:opacity .4s}\n.alegend{display:flex;flex-wrap:wrap;gap:6px 18px;margin:8px 0 14px;font-size:13px;color:var(--mut)}\n.alegend i{display:inline-block;width:12px;height:12px;border-radius:50%;vertical-align:-1px;margin-right:6px}\n.alegend i.ring{background:transparent;border:2.5px solid var(--mut)}\n.asteps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}\n.astp{display:flex;flex-direction:column;align-items:flex-start;justify-content:flex-start;position:relative;text-align:left;font:inherit;color:var(--ink);background:transparent;border:0;border-top:3px solid var(--line);padding:12px 10px 12px 0;cursor:pointer;--p:0}\n.astp::before{content:\"\";position:absolute;top:-3px;left:0;height:3px;width:calc(var(--p)*100%);background:var(--stage)}\n.astp[aria-pressed=\"true\"]{background:var(--card);padding-left:10px}\n.astp .n{font:700 12px/1 inherit,sans-serif;color:var(--mut)}\n.astp h4{font:800 16px/1.25 inherit,sans-serif;margin:6px 0 5px}\n.astp p{margin:0 0 8px;font-size:13.5px;line-height:1.45;color:var(--mut)}\n.astp .val{font:800 17px/1.1 inherit,sans-serif}\n.astp .cap{display:block;margin-top:3px;font-size:12.5px;color:var(--mut)}\n.astp.dim{opacity:.45}\n.sb{--stage:var(--brand)}.s1{--stage:var(--hot)}.s2{--stage:var(--warm)}.s3{--stage:var(--warm)}.s4{--stage:var(--cold)}.s5{--stage:var(--cold)}\n.v-hot{color:var(--hot)}.v-warm{color:var(--warm-text)}.v-cold{color:var(--cold)}\n.asteps.st4{grid-template-columns:repeat(4,minmax(0,1fr))}\n.asteps.st3{grid-template-columns:repeat(3,minmax(0,1fr))}\n@media(max-width:860px){.asteps,.asteps.st4,.asteps.st3{grid-template-columns:repeat(2,minmax(0,1fr))}}\n@media(max-width:420px){.apop{padding:14px 14px 16px}.asteps,.asteps.st4,.asteps.st3{grid-template-columns:minmax(0,1fr)}}\n";document.head.appendChild(st);
var store=document.createElement("div");store.hidden=true;store.innerHTML="  <div class=\"apop\" id=\"pop-evi\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Впорскування пари в компресор</h3>\n        <p>Частина рідини після конденсатора дроселюється в ЕРВ 2 до проміжного тиску, кипить в економайзері і йде в проміжний порт компресора. Основний потік при цьому переохолоджується і через ЕРВ 1 іде у випарник. Через конденсатор проходить більше холодоагенту, тому в мороз тепла більше.</p></div>\n      <div class=\"apctl\">\n        \n        <button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button>\n      </div>\n    </div>\n    <svg class=\"dg\" id=\"e-svg\" viewBox=\"0 0 960 545\" role=\"img\" aria-label=\"Схема: компресор, конденсатор, економайзер, ЕРВ 2 на лінії впорскування, ЕРВ 1 і випарник\">\n      <path id=\"e-loop\" class=\"track\" d=\"M190,222 V112 Q190,90 212,90 H798 Q820,90 820,112 V428 Q820,450 798,450 H212 Q190,450 190,428 Z\"/>\n      <path id=\"e-br\" class=\"track br\" d=\"M820,150 H858 Q880,150 880,172 V478 Q880,500 858,500 H132 Q110,500 110,478 V292 Q110,270 132,270 H142\"/>\n      <g class=\"comp\" data-k=\"2\"><rect class=\"shape\" x=\"320\" y=\"60\" width=\"380\" height=\"60\" rx=\"10\"/><g id=\"e-cfin\"></g></g>\n      <g class=\"comp\" data-k=\"5\"><rect class=\"shape\" x=\"280\" y=\"420\" width=\"320\" height=\"60\" rx=\"10\"/><g id=\"e-efin\"></g></g>\n      <g class=\"comp\" data-k=\"3\"><rect class=\"shape\" x=\"790\" y=\"220\" width=\"120\" height=\"160\" rx=\"10\"/><g id=\"e-plates\"></g></g>\n      <g id=\"e-heat\"></g><g id=\"e-air\"></g><g id=\"e-flow\"></g>\n      <g class=\"comp\" data-k=\"1\"><circle class=\"shape\" cx=\"190\" cy=\"270\" r=\"48\"/>\n        <g id=\"e-rot\"><path d=\"M190,232 V308 M152,270 H228\" stroke=\"var(--mut)\" stroke-width=\"3.5\" stroke-linecap=\"round\"/></g>\n        <circle cx=\"190\" cy=\"270\" r=\"7\" fill=\"var(--mut)\"/></g>\n      <circle id=\"e-port\" cx=\"142\" cy=\"270\" r=\"7\" stroke=\"var(--card)\" stroke-width=\"2\"/>\n      <g class=\"comp\" data-k=\"4\"><path class=\"shape valve\" d=\"M672,434 L700,450 L672,466 Z M728,434 L700,450 L728,466 Z\"/><path d=\"M700,450 V426\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"687\" y=\"414\" width=\"26\" height=\"12\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <g class=\"comp\" data-k=\"3\" id=\"e-trv2\"><path class=\"shape valve\" d=\"M864,162 L880,190 L896,162 Z M864,218 L880,190 L896,218 Z\"/><path d=\"M880,190 H906\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"906\" y=\"177\" width=\"12\" height=\"26\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <g class=\"badge\" data-k=\"1\"><circle cx=\"264\" cy=\"226\" r=\"12\"/><text x=\"264\" y=\"231\">1</text></g><text class=\"name\" x=\"284\" y=\"233\">Компресор</text>\n      <text class=\"side\" x=\"96\" y=\"250\" text-anchor=\"end\">порт</text><text class=\"side\" x=\"96\" y=\"268\" text-anchor=\"end\">впорск.</text>\n      <g class=\"badge\" data-k=\"2\"><circle cx=\"334\" cy=\"150\" r=\"12\"/><text x=\"334\" y=\"155\">2</text></g><text class=\"name\" x=\"354\" y=\"157\">Конденсатор</text>\n      <text class=\"side\" x=\"708\" y=\"40\">тепло в приміщення</text>\n      <g class=\"badge\" data-k=\"3\"><circle cx=\"618\" cy=\"296\" r=\"12\"/><text x=\"618\" y=\"301\">3</text></g><text class=\"name\" x=\"772\" y=\"303\" text-anchor=\"end\">Економайзер</text>\n      <text class=\"name\" x=\"902\" y=\"144\" style=\"font-size:18px\">ЕРВ 2</text>\n      <g class=\"badge\" data-k=\"4\"><circle cx=\"664\" cy=\"395\" r=\"12\"/><text x=\"664\" y=\"400\">4</text></g><text class=\"name\" x=\"684\" y=\"402\">ЕРВ 1</text>\n      <text class=\"side\" x=\"300\" y=\"338\">повітря з вулиці</text>\n      <g class=\"badge\" data-k=\"5\"><circle cx=\"372\" cy=\"526\" r=\"12\"/><text x=\"372\" y=\"531\">5</text></g><text class=\"name\" x=\"392\" y=\"533\">Випарник</text>\n      <text class=\"side\" id=\"e-injlbl\" x=\"560\" y=\"524\">пара в компресор</text>\n    </svg>\n    <div class=\"alegend\"><span><i style=\"background:var(--hot)\"></i>високий тиск, гарячий газ</span><span><i style=\"background:var(--warm)\"></i>рідина</span><span><i style=\"background:color-mix(in srgb,var(--cold) 50%,var(--warm))\"></i>проміжний тиск</span><span><i style=\"background:var(--cold)\"></i>низький тиск</span><span><i class=\"ring\"></i>пара</span></div>\n    <div class=\"asteps\">\n      <button class=\"astp s1\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Компресор</h4><p>Стискає пару зі всмоктування і додатково приймає пару через проміжний порт.</p><span class=\"val v-hot\">2 входи</span><span class=\"cap\">всмоктування + впорскування</span></button>\n      <button class=\"astp s2\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Конденсатор</h4><p>Гарячий газ віддає тепло і стає рідиною. З впорскуванням через нього йде більше холодоагенту.</p><span class=\"val v-warm\">більше тепла</span><span class=\"cap\">у приміщення</span></button>\n      <button class=\"astp s3\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>ЕРВ 2 і економайзер</h4><p>Частина рідини кипить при проміжному тиску і переохолоджує основний потік.</p><span class=\"val v-warm\">проміжний тиск</span><span class=\"cap\">пара йде в компресор</span></button>\n      <button class=\"astp s4\" type=\"button\" data-k=\"4\"><span class=\"n\">Етап 4</span><h4>ЕРВ 1</h4><p>Переохолоджена рідина дроселюється до низького тиску. Пари на вході у випарник менше.</p><span class=\"val v-cold\">низький тиск</span><span class=\"cap\">після клапана</span></button>\n      <button class=\"astp s5\" type=\"button\" data-k=\"5\"><span class=\"n\">Етап 5</span><h4>Випарник</h4><p>Холодоагент кипить і забирає тепло з вуличного повітря навіть у мороз.</p><span class=\"val v-cold\">до −30 °C</span><span class=\"cap\">обігрів надворі</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-hl\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>HyperLink: будь-яка топологія лінії зв’язку</h3>\n        <p>З’єднувати блоки ланцюжком (daisy chain) не обов’язково. Лінію зв’язку можна вести зіркою, кільцем, деревом або змішано, як зручніше на об’єкті. Це здешевлює монтаж і прибирає ризик неправильного підключення. Зв’язок до 2000 м із захистом від радіо- і високовольтних завад. Внутрішні блоки можна живити від спільного, окремого або зонального живлення.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"h-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Зовнішній блок і вісім внутрішніх блоків, з’єднаних лінією зв’язку HyperLink у різних топологіях\">\n      <g id=\"h-wires\"></g><g id=\"h-cut\"></g><g id=\"h-dots\"></g><g id=\"h-nodes\"></g>\n      <text class=\"temp\" id=\"h-name\" x=\"560\" y=\"44\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"500\">Лінія зв’язку M1 M2, до 2000 м</text>\n      <text class=\"side\" id=\"h-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Варіант 1</span><h4>Ланцюжок</h4><p>Звичайне послідовне з’єднання блоків. Підтримується, але більше не обов’язкове.</p><span class=\"val\">daisy chain</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Варіант 2</span><h4>Зірка</h4><p>Кожен блок окремою лінією від однієї точки.</p><span class=\"val\">star</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Варіант 3</span><h4>Кільце</h4><p>Лінія замкнена в кільце. Тут важлива полярність: M1 до M1, M2 до M2.</p><span class=\"val\">ring</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"4\"><span class=\"n\">Варіант 4</span><h4>Дерево</h4><p>Магістраль з відгалуженнями до блоків, як зручно прокласти на об’єкті.</p><span class=\"val\">tree</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"5\"><span class=\"n\">Варіант 5</span><h4>Обрив лінії</h4><p>Якщо лінію в кільці пошкоджено, сигнал іде з іншого боку і система працює далі.</p><span class=\"val\" style=\"color:var(--ok)\">система працює</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-adr\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Автоадресація внутрішніх блоків</h3>\n        <p>Адреси не потрібно виставляти DIP‑перемикачами на кожному блоці. На ведучому зовнішньому блоці в меню n44 задають 0, і система сама знаходить усі внутрішні блоки на лінії зв’язку та призначає їм унікальні адреси. Адресація триває близько 10 хвилин. Після неї зовнішній блок показує кількість знайдених блоків і звіряє її з заданою.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"a-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Зовнішній блок по черзі знаходить вісім внутрішніх блоків і призначає їм адреси від 00 до 07\">\n      <g id=\"a-wires\"></g><g id=\"a-dots\"></g><g id=\"a-nodes\"></g>\n      <text class=\"temp\" id=\"a-name\" x=\"600\" y=\"44\" text-anchor=\"middle\"></text>\n      <text class=\"side\" id=\"a-chk\" x=\"600\" y=\"76\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"500\">Адреси без DIP‑перемикачів, усе з меню n44</text>\n      <text class=\"side\" id=\"a-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st4\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Крок 1</span><h4>Запуск</h4><p>На ведучому ЗБ у меню n44 задають 0 (автоадресація).</p><span class=\"val\">n44 = 0</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Крок 2</span><h4>Пошук і адреси</h4><p>ЗБ опитує лінію зв’язку, знаходить кожен ВБ і призначає йому унікальну адресу.</p><span class=\"val\">≈ 10 хв</span><span class=\"cap\">на всю систему</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Крок 3</span><h4>Перевірка</h4><p>ЗБ показує «InIt» і кількість знайдених ВБ та звіряє її з кількістю, заданою в меню n42.</p><span class=\"val\">0 8</span><span class=\"cap\">адреса ЗБ і кількість ВБ</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"4\"><span class=\"n\">Крок 4</span><h4>Готово</h4><p>Система працює. При першому пуску компресор чекає 3 хв, поки ведучий блок знаходить адреси.</p><span class=\"val\" style=\"color:var(--ok)\">у роботі</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-vs\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Віртуальні датчики: робота без зупинки</h3>\n        <p>По холодильному контуру зовнішнього блока розміщено до 19 датчиків, ще по 4 у кожному внутрішньому блоці. Якщо фізичний датчик відмовляє, система створює віртуальний датчик. Його значення розраховуються в реальному часі з показань інших датчиків і вбудованих моделей компресора, теплообмінника і ЕРВ. Система не зупиняється, а резервна робота датчиків налаштовується від 1 до 7 діб.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"v-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Холодильний контур з датчиками; один датчик відмовляє, і його замінює віртуальний датчик, розрахований цифровою моделлю\">\n      <path id=\"v-loop\" class=\"track\" d=\"M80,240 V142 Q80,120 102,120 H498 Q520,120 520,142 V378 Q520,400 498,400 H102 Q80,400 80,378 Z\"/>\n      <g class=\"comp\"><rect class=\"shape\" x=\"200\" y=\"92\" width=\"240\" height=\"56\" rx=\"10\"/><g id=\"v-fin\"></g></g>\n      <g id=\"v-flow\"></g>\n      <g class=\"comp\"><circle class=\"shape\" cx=\"80\" cy=\"270\" r=\"40\"/><g id=\"v-rot\"><path d=\"M80,238 V302 M48,270 H112\" stroke=\"var(--mut)\" stroke-width=\"3.5\" stroke-linecap=\"round\"/></g><circle cx=\"80\" cy=\"270\" r=\"6\" fill=\"var(--mut)\"/></g>\n      <g class=\"comp\"><path class=\"shape valve\" d=\"M504,250 L520,278 L536,250 Z M504,306 L520,278 L536,306 Z\"/><path d=\"M520,278 H546\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"546\" y=\"266\" width=\"12\" height=\"24\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <text class=\"side\" x=\"320\" y=\"80\" text-anchor=\"middle\">теплообмінник</text>\n      <text class=\"side\" x=\"132\" y=\"276\">компресор</text>\n      <text class=\"side\" x=\"566\" y=\"320\">ЕРВ</text>\n      <g id=\"v-data\"></g><g id=\"v-sens\"></g>\n      <g id=\"v-twin\"></g>\n      <g id=\"v-chart\"></g>\n      <text class=\"temp\" id=\"v-name\" x=\"300\" y=\"44\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"500\">До 19 датчиків у ЗБ і 4 у кожному ВБ</text>\n      <text class=\"side\" id=\"v-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st4\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Крок 1</span><h4>Норма</h4><p>Датчики по всьому контуру передають дані в реальному часі.</p><span class=\"val\">до 19 датчиків</span><span class=\"cap\">у кожному ЗБ</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Крок 2</span><h4>Відмова датчика</h4><p>Фізичний датчик вийшов з ладу і більше не дає показань.</p><span class=\"val v-hot\">відмова</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Крок 3</span><h4>Віртуальний датчик</h4><p>Значення розраховується з показань інших датчиків і моделей компресора, теплообмінника та ЕРВ.</p><span class=\"val v-warm\">у реальному часі</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"4\"><span class=\"n\">Крок 4</span><h4>Робота триває</h4><p>Система не зупиняється. Резервна робота датчиків вмикається вручну або автоматично (меню n5).</p><span class=\"val\" style=\"color:var(--ok)\">1–7 діб</span><span class=\"cap\">тривалість резервної роботи</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-inv\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>DC Inverter: потужність під навантаження</h3>\n        <p>Інверторні DC‑компресори і DC‑вентилятори зовнішнього блока плавно змінюють оберти слідом за навантаженням приміщень. Немає циклів «увімкнув на повну, вимкнув», тому температура тримається рівно, а електроенергія витрачається лише на ту потужність, яка потрібна зараз.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"i-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Протягом дня навантаження приміщень змінюється, і інверторні компресори та вентилятор плавно змінюють оберти\">\n      <g id=\"i-bg\"></g><g id=\"i-pipes\"></g><g id=\"i-flow\"></g><g id=\"i-fg\"></g><g id=\"i-ch\"></g>\n      <text class=\"temp\" id=\"i-time\" x=\"485\" y=\"44\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"500\">Умовна ілюстрація, без числових значень</text>\n      <text class=\"side\" id=\"i-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Ранок</span><h4>Мале навантаження</h4><p>Сонце гріє східні кімнати. Компресори працюють на низькій частоті, вентилятор обертається повільно.</p><span class=\"val v-cold\">низька частота</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">День</span><h4>Пік навантаження</h4><p>Навантаження росте в усіх кімнатах, і частота компресорів плавно підвищується.</p><span class=\"val v-hot\">висока частота</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Вечір</span><h4>Спад</h4><p>Сонце на заході, загальне навантаження падає. Потужність так само плавно зменшується, без вимикань.</p><span class=\"val v-warm\">середня частота</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-rng\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Робочий діапазон −30…+55 °C</h3>\n        <p>Зовнішній блок V8 гріє при температурі надворі до −30 °C і охолоджує до +55 °C. Між −16 і +30 °C доступні обидва режими. Поза межами діапазону режим блокується, щоб захистити компресор, і відновлюється сам, коли температура повертається в діапазон.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"r-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Температура надворі змінюється від −30 до +55 °C, і зовнішній блок працює в обігріві або охолодженні\">\n      <defs><linearGradient id=\"r-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"r-s1\" offset=\"0\"/><stop id=\"r-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#r-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"r-scene\"></g><g id=\"r-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">Дані сервісної інструкції V8 PRO і каталогу 2026</text>\n      <text class=\"side\" id=\"r-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Мороз</span><h4>Обігрів до −30 °C</h4><p>Навіть у сильний мороз зовнішній блок продовжує гріти приміщення.</p><span class=\"val v-cold\">−30 °C</span><span class=\"cap\">мінімум в обігріві</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Міжсезоння</span><h4>Обидва режими</h4><p>Від −16 до +30 °C система може і гріти, і охолоджувати, залежно від потреби.</p><span class=\"val v-warm\">−16…+30 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Спека</span><h4>Охолодження до +55 °C</h4><p>Охолодження працює навіть у сильну спеку. Вище +55 °C режим блокується і відновлюється нижче +52 °C.</p><span class=\"val v-hot\">+55 °C</span><span class=\"cap\">максимум в охолодженні</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-cas\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Каскад до 3 модулів: до 270 кВт в одній системі</h3>\n        <p>До трьох зовнішніх модулів з’єднуються розгалужувачем у один холодильний контур, від 8 до 96 HP (25,2–270 кВт). Ведучий модуль керує всією системою, модулі вмикаються по черзі, щоб зношуватися рівномірно, а якщо один модуль вийшов з ладу, система працює на решті.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"c-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Три зовнішні модулі працюють як одна система: вмикаються по черзі, разом на піку і підстраховують один одного\">\n      <g id=\"c-pipes\"></g><g id=\"c-flow\"></g><g id=\"c-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, дані каталогу і сервісної інструкції V8 PRO</text>\n      <text class=\"side\" id=\"c-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st4\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Мале навантаження</h4><p>Будинку потрібно мало холоду. Працює один модуль, два інших чекають.</p><span class=\"val v-cold\">1 з 3 модулів</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Ротація</h4><p>Модулі працюють по черзі: першим вмикається той, що має менше напрацювання. Ресурс витрачається рівномірно.</p><span class=\"val v-warm\">черга за годинами</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Пік навантаження</h4><p>Вмикаються всі модулі: ведучий першим, ведені із затримкою 5 с. Ведучий рівномірно розподіляє між ними частоту компресорів.</p><span class=\"val v-hot\">3 з 3 модулів</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"4\"><span class=\"n\">Етап 4</span><h4>Резервування</h4><p>Якщо в модулі відмовив компресор, сервіс вмикає резервування ЗБ, і система працює на решті модулів, поки блок ремонтують.</p><span class=\"val v-cold\">2 з 3 модулів</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-pipe\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Довгі траси: до 1100 м в одній системі</h3>\n        <p>Одна система V8 PRO обслуговує висотну будівлю: до 1100 м труб загалом, до 220 м від зовнішнього блока до найдальшого внутрішнього і до 110 м перепаду висот. Зовнішній блок можна поставити на дах, а внутрішні розвести по всіх поверхах.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"p-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Зовнішній блок на даху з’єднаний трасою з внутрішніми блоками на всіх поверхах; показано допустимі довжини і перепади висот\">\n      <g id=\"p-bg\"></g><g id=\"p-pipes\"></g><g id=\"p-hl\"></g><g id=\"p-flow\"></g><g id=\"p-fg\"></g><g id=\"p-dim\"></g><g id=\"p-panel\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, дані сервісної інструкції V8 PRO</text>\n      <text class=\"side\" id=\"p-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st4\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Уся траса</h4><p>Сума всіх труб системи: магістраль, стояк і відгалуження до кожного внутрішнього блока.</p><span class=\"val v-cold\">до 1100 м</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>До найдальшого блока</h4><p>Шлях холодоагенту від зовнішнього блока до найвіддаленішого внутрішнього.</p><span class=\"val v-warm\">220 м, екв. 260 м</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Від першого рефнета</h4><p>Від першого розгалужувача до найдальшого блока. Довжину до 120 м дозволяє інструкція за дотримання її умов.</p><span class=\"val v-warm\">40 м, до 120 м</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"4\"><span class=\"n\">Етап 4</span><h4>Перепади висот</h4><p>Між зовнішнім і внутрішнім блоком до 110 м, між внутрішніми блоками до 40 м.</p><span class=\"val v-hot\">110 м і 40 м</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-pipeef\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Траси до 560 м в одній системі</h3>\n        <p>Одна система EasyFit V8 обслуговує багатоповерхову будівлю: до 560 м труб загалом, до 150 м від зовнішнього блока до найдальшого внутрішнього і до 50 м перепаду висот, якщо зовнішній блок вище (40 м, якщо нижче).</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"pe-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Зовнішній блок на даху з’єднаний трасою з внутрішніми блоками на всіх поверхах; показано допустимі довжини і перепади висот\">\n      <g id=\"pe-bg\"></g><g id=\"pe-pipes\"></g><g id=\"pe-hl\"></g><g id=\"pe-flow\"></g><g id=\"pe-fg\"></g><g id=\"pe-dim\"></g><g id=\"pe-panel\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, дані каталогу V8 2026</text>\n      <text class=\"side\" id=\"pe-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st4\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Уся траса</h4><p>Сума всіх труб системи: магістраль, стояк і відгалуження до кожного внутрішнього блока.</p><span class=\"val v-cold\">до 560 м</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>До найдальшого блока</h4><p>Шлях холодоагенту від зовнішнього блока до найвіддаленішого внутрішнього.</p><span class=\"val v-warm\">150 м, екв. 175 м</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Від першого рефнета</h4><p>Від першого розгалужувача до найдальшого блока. Довжину до 90 м дозволяє каталог за дотримання його умов.</p><span class=\"val v-warm\">40 м, до 90 м</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"4\"><span class=\"n\">Етап 4</span><h4>Перепади висот</h4><p>Між зовнішнім і внутрішнім блоком до 50 м (40 м, якщо зовнішній нижче), між внутрішніми до 30 м.</p><span class=\"val v-hot\">50 м і 30 м</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-cr\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>50–200 %: більше внутрішніх блоків, ніж потужність зовнішнього</h3>\n        <p>Коефіцієнт комбінації – це сума індексів продуктивності внутрішніх блоків, поділена на індекс зовнішнього. Приміщення рідко потребують піку одночасно, тому до одного зовнішнього блока V8 PRO можна під’єднати внутрішніх блоків на 50–130 %, а як опцію на замовлення до 200 %.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"k-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"До зовнішнього блока під’єднуються внутрішні блоки на 200 % його потужності; протягом дня навантаження приміщень змінюється і не перевищує потужності зовнішнього блока\">\n      <g id=\"k-bg\"></g><g id=\"k-pipes\"></g><g id=\"k-flow\"></g><g id=\"k-fg\"></g><g id=\"k-panel\"></g>\n      <text class=\"temp\" id=\"k-time\" x=\"450\" y=\"84\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, дані сервісної інструкції V8 PRO</text>\n      <text class=\"side\" id=\"k-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Підключення</h4><p>До зовнішнього блока 20 HP (індекс 560) під’єднуємо 8 внутрішніх блоків з індексом 140. Разом 1120, тобто 200 %.</p><span class=\"val v-cold\">50 → 200 %</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Не всі одночасно</h4><p>Зранку пікують східні кімнати, увечері західні, частина приміщень порожня. Реальне навантаження тримається в межах потужності зовнішнього блока.</p><span class=\"val v-warm\">до 100 % у роботі</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Умови для 200 %</h4><p>Лише один зовнішній блок (у каскаді до 130 %), усі внутрішні з теплообмінником ø5 мм, до 40 м від першого рефнета. Опція на замовлення.</p><span class=\"val v-hot\">до 200 %</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-esp\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>До 120 Па: зовнішній блок у техприміщенні</h3>\n        <p>Стандартний зовнішній блок V8 PRO видає до 20 Па вільного тиску, цього достатньо для відкритого даху. Високонапірна модель на замовлення дає до 120 Па. Вентилятор проштовхує повітря через повітровід і фасадні жалюзі, тому блок можна сховати в техприміщенні.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"s-svg\" viewBox=\"0 60 960 430\" role=\"img\" aria-label=\"Зовнішній блок у техприміщенні викидає тепле повітря через повітровід на фасад; з тиском 20 Па повітря повертається, з 120 Па виходить назовні\">\n      <g id=\"s-bg\"></g><g id=\"s-flow\"></g><g id=\"s-fg\"></g><g id=\"s-panel\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, дані сервісної інструкції V8 PRO</text>\n      <text class=\"side\" id=\"s-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Стандартні 20 Па</h4><p>Повітровід і жалюзі мають опір. Тиску не вистачає, частина теплого повітря повертається на вхід, і в техприміщенні стає спекотно.</p><span class=\"val v-hot\">рециркуляція</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Налаштування до 120 Па</h4><p>У високонапірної моделі тиск задається в меню (n2) від 0 до 120 Па кроком 20 Па. Вентилятор отримує вищу межу обертів.</p><span class=\"val v-warm\">0 → 120 Па</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Повітря йде назовні</h4><p>Тепле повітря виходить через жалюзі на фасаді, на вхід надходить свіже. Блок працює на повну, хоча стоїть усередині будівлі.</p><span class=\"val v-cold\">без рециркуляції</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-mx\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>+11–13 %: запас теплопродуктивності в мороз</h3>\n        <p>Крім номінальної, зовнішній блок V8 PRO має максимальний режим обігріву. Коли в сильний мороз тепла потрібно більше, компресор виходить на вищу частоту, і блок дає на 11–13 % більше тепла, ніж номінально: модуль 56 кВт дає до 63 кВт.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"m-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"У мороз потреба будинку в теплі перевищує номінальну потужність, і зовнішній блок переходить у максимальний режим, даючи на 11–13 % більше тепла\">\n      <g id=\"m-bg\"></g><g id=\"m-flow\"></g><g id=\"m-fg\"></g><g id=\"m-panel\"></g><g id=\"m-ch\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, дані каталогу VRF V8 2026</text>\n      <text class=\"side\" id=\"m-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Звичайна зима</h4><p>Будинку вистачає номінальної потужності, блок працює в номінальному режимі.</p><span class=\"val v-cold\">56 кВт</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Сильний мороз</h4><p>Надворі холодніше, тепловтрати ростуть понад номінал. Блок переходить у максимальний режим і тримає температуру в приміщенні.</p><span class=\"val v-hot\">до 63 кВт</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Запас у кожного модуля</h4><p>Максимальна теплопродуктивність модулів 45–90 кВт на 11–13 % вища за номінальну.</p><span class=\"val v-warm\">+11–13 %</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-m3\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Три режими: опалення, гаряча вода, охолодження</h3>\n        <p>Один тепловий насос «повітря–вода» гріє будинок узимку, охолоджує влітку і готує гарячу воду в бойлері. Між опаленням і бойлером нагрів перемикає 3-ходовий клапан. У спліт-системі між блоками йде фреон, а не вода, тому зовнішній контур не замерзає.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"t-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Тепловий насос по черзі гріє будинок, нагріває воду в бойлері через 3-ходовий клапан і охолоджує будинок влітку\">\n      <g id=\"t-bg\"></g><g id=\"t-pipes\"></g><g id=\"t-flow\"></g><g id=\"t-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, температури води приблизні</text>\n      <text class=\"side\" id=\"t-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Режим 1</span><h4>Опалення</h4><p>Узимку клапан спрямовує теплу воду в теплу підлогу чи радіатори. Температура теплоносія до +65 °C.</p><span class=\"val v-warm\">опалення</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Режим 2</span><h4>Гаряча вода</h4><p>Коли бойлер охолов, 3-ходовий клапан перемикає нагрів на нього. Вода нагрілася, і клапан повертає тепло в опалення.</p><span class=\"val v-hot\">бойлер ГВП</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Режим 3</span><h4>Охолодження</h4><p>Улітку тепловий насос працює навпаки: холодна вода йде у фанкойли чи підлогу і забирає тепло з приміщень.</p><span class=\"val v-cold\">охолодження</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-hr\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Робочий діапазон −25…+46 °C</h3>\n        <p>Тепловий насос EcoHeat 500 Arctic гріє будинок за температури надворі до −25 °C, готує гарячу воду від −25 до +46 °C і охолоджує від −5 до +46 °C. Поза межами діапазону режим блокується, щоб захистити компресор, і відновлюється сам.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"hr-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Температура надворі змінюється від −25 до +46 °C, і тепловий насос працює на опалення, гарячу воду або охолодження\">\n      <defs><linearGradient id=\"hr-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"hr-s1\" offset=\"0\"/><stop id=\"hr-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#hr-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"hr-scene\"></g><g id=\"hr-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">Дані каталогу EcoHeat 2026</text>\n      <text class=\"side\" id=\"hr-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Мороз</span><h4>Опалення до −25 °C</h4><p>Навіть у сильний мороз насос гріє будинок і готує гарячу воду.</p><span class=\"val v-cold\">−25 °C</span><span class=\"cap\">мінімум в опаленні та ГВП</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Міжсезоння</span><h4>Усі три режими</h4><p>Від −5 до +43 °C доступні опалення, гаряча вода й охолодження, залежно від потреби.</p><span class=\"val v-warm\">−5…+43 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Спека</span><h4>Охолодження до +46 °C</h4><p>У спеку насос охолоджує приміщення і продовжує готувати гарячу воду.</p><span class=\"val v-hot\">+46 °C</span><span class=\"cap\">максимум в охолодженні та ГВП</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-hr26\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Робочий діапазон −25…+46 °C</h3>\n        <p>Тепловий насос EcoHeat 500 Arctic Mono 26 кВт гріє будинок за температури надворі від −25 до +35 °C, готує гарячу воду від −25 до +43 °C і охолоджує від −5 до +46 °C. Поза межами діапазону режим блокується, щоб захистити компресор, і відновлюється сам.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"h6-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Температура надворі змінюється від −25 до +46 °C, і тепловий насос працює на опалення, гарячу воду або охолодження\">\n      <defs><linearGradient id=\"h6-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"h6-s1\" offset=\"0\"/><stop id=\"h6-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#h6-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"h6-scene\"></g><g id=\"h6-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">Дані каталогу EcoHeat 2026, Arctic Mono R32 26 кВт</text>\n      <text class=\"side\" id=\"h6-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Мороз</span><h4>Опалення до −25 °C</h4><p>Навіть у сильний мороз насос гріє будинок і готує гарячу воду.</p><span class=\"val v-cold\">−25 °C</span><span class=\"cap\">мінімум в опаленні та ГВП</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Міжсезоння</span><h4>Усі три режими</h4><p>Від −5 до +35 °C доступні опалення, гаряча вода й охолодження, залежно від потреби.</p><span class=\"val v-warm\">−5…+35 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Спека</span><h4>Охолодження до +46 °C</h4><p>У спеку насос охолоджує приміщення. Гаряча вода доступна до +43 °C.</p><span class=\"val v-hot\">+46 °C</span><span class=\"cap\">максимум в охолодженні</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-wt65\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Температура подачі до +65 °C</h3>\n        <p>Тепловий насос EcoHeat 500 Arctic нагріває воду на подачі до +65 °C. Цього вистачає для теплої підлоги, фанкойлів, радіаторів і гарячої води в бойлері.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Температура води на подачі зростає до +65 °C, і тепловий насос живить дедалі більше типів опалювальних приладів\">\n      <g id=\"w5-bg\"></g><g id=\"w5-flow\"></g><g id=\"w5-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, типові температури приладів</text>\n      <text class=\"side\" id=\"w5-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Тепла підлога</h4><p>Підлозі вистачає близько +35 °C. Що нижча температура подачі, то економніше працює насос.</p><span class=\"val v-warm\">~35 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Радіатори</h4><p>Насос гріє воду до +55 °C, і звичайні радіатори працюють без заміни.</p><span class=\"val v-warm\">~55 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>До +65 °C</h4><p>Максимальна температура подачі. Вистачає і для радіаторів, і для гарячої води.</p><span class=\"val v-hot\">+65 °C</span><span class=\"cap\">макс. температура води</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-wt75\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Температура подачі до +75 °C</h3>\n        <p>Тепловий насос EcoHeat 500 Arctic Mono R290 нагріває воду до +75 °C, навіть коли надворі −10 °C, і до +55 °C при −25 °C. Підходить для старих систем з чавунними радіаторами.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Температура води на подачі зростає до +75 °C, і тепловий насос живить дедалі більше типів опалювальних приладів\">\n      <g id=\"w7-bg\"></g><g id=\"w7-flow\"></g><g id=\"w7-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, типові температури приладів</text>\n      <text class=\"side\" id=\"w7-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Тепла підлога</h4><p>Підлозі вистачає близько +35 °C. Що нижча температура подачі, то економніше працює насос.</p><span class=\"val v-warm\">~35 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Радіатори</h4><p>Насос гріє воду до +55 °C, і звичайні радіатори працюють без заміни.</p><span class=\"val v-warm\">~55 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>До +75 °C</h4><p>Вода +75 °C навіть при −10 °C надворі. Можна замінити котел без заміни радіаторів.</p><span class=\"val v-hot\">+75 °C</span><span class=\"cap\">при −10 °C надворі</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-wt85\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Температура подачі до +85 °C</h3>\n        <p>Тепловий насос EcoHeat 500 Mars R290 нагріває воду на подачі до +85 °C. Підходить для модернізації високотемпературних систем і котелень.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Температура води на подачі зростає до +85 °C, і тепловий насос живить дедалі більше типів опалювальних приладів\">\n      <g id=\"w8-bg\"></g><g id=\"w8-flow\"></g><g id=\"w8-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, типові температури приладів</text>\n      <text class=\"side\" id=\"w8-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Тепла підлога</h4><p>Підлозі вистачає близько +35 °C. Що нижча температура подачі, то економніше працює насос.</p><span class=\"val v-warm\">~35 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Радіатори</h4><p>Насос гріє воду до +55 °C, і звичайні радіатори працюють без заміни.</p><span class=\"val v-warm\">~55 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>До +85 °C</h4><p>Максимальна температура подачі. Вистачає навіть для високотемпературних систем.</p><span class=\"val v-hot\">+85 °C</span><span class=\"cap\">макс. температура води</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-evihp\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Впорскування пари в компресор</h3>\n        <p>Частина рідини після конденсатора дроселюється в ЕРВ 2 до проміжного тиску, кипить в економайзері і йде в проміжний порт компресора. Основний потік при цьому переохолоджується і через ЕРВ 1 іде у випарник. Через конденсатор проходить більше холодоагенту, тому в мороз тепла більше.</p></div>\n      <div class=\"apctl\">\n        \n        <button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button>\n      </div>\n    </div>\n    <svg class=\"dg\" id=\"eh-svg\" viewBox=\"0 0 960 545\" role=\"img\" aria-label=\"Схема: компресор, конденсатор, економайзер, ЕРВ 2 на лінії впорскування, ЕРВ 1 і випарник\">\n      <path id=\"eh-loop\" class=\"track\" d=\"M190,222 V112 Q190,90 212,90 H798 Q820,90 820,112 V428 Q820,450 798,450 H212 Q190,450 190,428 Z\"/>\n      <path id=\"eh-br\" class=\"track br\" d=\"M820,150 H858 Q880,150 880,172 V478 Q880,500 858,500 H132 Q110,500 110,478 V292 Q110,270 132,270 H142\"/>\n      <g class=\"comp\" data-k=\"2\"><rect class=\"shape\" x=\"320\" y=\"60\" width=\"380\" height=\"60\" rx=\"10\"/><g id=\"eh-cfin\"></g></g>\n      <g class=\"comp\" data-k=\"5\"><rect class=\"shape\" x=\"280\" y=\"420\" width=\"320\" height=\"60\" rx=\"10\"/><g id=\"eh-efin\"></g></g>\n      <g class=\"comp\" data-k=\"3\"><rect class=\"shape\" x=\"790\" y=\"220\" width=\"120\" height=\"160\" rx=\"10\"/><g id=\"eh-plates\"></g></g>\n      <g id=\"eh-heat\"></g><g id=\"eh-air\"></g><g id=\"eh-flow\"></g>\n      <g class=\"comp\" data-k=\"1\"><circle class=\"shape\" cx=\"190\" cy=\"270\" r=\"48\"/>\n        <g id=\"eh-rot\"><path d=\"M190,232 V308 M152,270 H228\" stroke=\"var(--mut)\" stroke-width=\"3.5\" stroke-linecap=\"round\"/></g>\n        <circle cx=\"190\" cy=\"270\" r=\"7\" fill=\"var(--mut)\"/></g>\n      <circle id=\"eh-port\" cx=\"142\" cy=\"270\" r=\"7\" stroke=\"var(--card)\" stroke-width=\"2\"/>\n      <g class=\"comp\" data-k=\"4\"><path class=\"shape valve\" d=\"M672,434 L700,450 L672,466 Z M728,434 L700,450 L728,466 Z\"/><path d=\"M700,450 V426\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"687\" y=\"414\" width=\"26\" height=\"12\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <g class=\"comp\" data-k=\"3\" id=\"eh-trv2\"><path class=\"shape valve\" d=\"M864,162 L880,190 L896,162 Z M864,218 L880,190 L896,218 Z\"/><path d=\"M880,190 H906\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"906\" y=\"177\" width=\"12\" height=\"26\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <g class=\"badge\" data-k=\"1\"><circle cx=\"264\" cy=\"226\" r=\"12\"/><text x=\"264\" y=\"231\">1</text></g><text class=\"name\" x=\"284\" y=\"233\">Компресор</text>\n      <text class=\"side\" x=\"96\" y=\"250\" text-anchor=\"end\">порт</text><text class=\"side\" x=\"96\" y=\"268\" text-anchor=\"end\">впорск.</text>\n      <g class=\"badge\" data-k=\"2\"><circle cx=\"334\" cy=\"150\" r=\"12\"/><text x=\"334\" y=\"155\">2</text></g><text class=\"name\" x=\"354\" y=\"157\">Конденсатор</text>\n      <text class=\"side\" x=\"708\" y=\"40\">тепло у воду опалення</text>\n      <g class=\"badge\" data-k=\"3\"><circle cx=\"618\" cy=\"296\" r=\"12\"/><text x=\"618\" y=\"301\">3</text></g><text class=\"name\" x=\"772\" y=\"303\" text-anchor=\"end\">Економайзер</text>\n      <text class=\"name\" x=\"902\" y=\"144\" style=\"font-size:18px\">ЕРВ 2</text>\n      <g class=\"badge\" data-k=\"4\"><circle cx=\"664\" cy=\"395\" r=\"12\"/><text x=\"664\" y=\"400\">4</text></g><text class=\"name\" x=\"684\" y=\"402\">ЕРВ 1</text>\n      <text class=\"side\" x=\"300\" y=\"338\">повітря з вулиці</text>\n      <g class=\"badge\" data-k=\"5\"><circle cx=\"372\" cy=\"526\" r=\"12\"/><text x=\"372\" y=\"531\">5</text></g><text class=\"name\" x=\"392\" y=\"533\">Випарник</text>\n      <text class=\"side\" id=\"eh-injlbl\" x=\"560\" y=\"524\">пара в компресор</text>\n    </svg>\n    <div class=\"alegend\"><span><i style=\"background:var(--hot)\"></i>високий тиск, гарячий газ</span><span><i style=\"background:var(--warm)\"></i>рідина</span><span><i style=\"background:color-mix(in srgb,var(--cold) 50%,var(--warm))\"></i>проміжний тиск</span><span><i style=\"background:var(--cold)\"></i>низький тиск</span><span><i class=\"ring\"></i>пара</span></div>\n    <div class=\"asteps\">\n      <button class=\"astp s1\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Компресор</h4><p>Стискає пару зі всмоктування і додатково приймає пару через проміжний порт.</p><span class=\"val v-hot\">2 входи</span><span class=\"cap\">всмоктування + впорскування</span></button>\n      <button class=\"astp s2\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Конденсатор</h4><p>Гарячий газ віддає тепло і стає рідиною. З впорскуванням через нього йде більше холодоагенту.</p><span class=\"val v-warm\">більше тепла</span><span class=\"cap\">для опалення</span></button>\n      <button class=\"astp s3\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>ЕРВ 2 і економайзер</h4><p>Частина рідини кипить при проміжному тиску і переохолоджує основний потік.</p><span class=\"val v-warm\">проміжний тиск</span><span class=\"cap\">пара йде в компресор</span></button>\n      <button class=\"astp s4\" type=\"button\" data-k=\"4\"><span class=\"n\">Етап 4</span><h4>ЕРВ 1</h4><p>Переохолоджена рідина дроселюється до низького тиску. Пари на вході у випарник менше.</p><span class=\"val v-cold\">низький тиск</span><span class=\"cap\">після клапана</span></button>\n      <button class=\"astp s5\" type=\"button\" data-k=\"5\"><span class=\"n\">Етап 5</span><h4>Випарник</h4><p>Холодоагент кипить і забирає тепло з вуличного повітря навіть у мороз.</p><span class=\"val v-cold\">до −25 °C</span><span class=\"cap\">опалення надворі</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-rp\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Природний холодоагент R290</h3>\n        <p>R290 це пропан, природний холодоагент. Його потенціал глобального потепління GWP = 3, а озоноруйнівний потенціал ODP = 0. Це в сотні разів менше, ніж у поширених фреонів R410A і R32.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Порівняння потенціалу глобального потепління холодоагентів R410A, R32 і R290\">\n      <g id=\"rp-bg\"></g><g id=\"rp-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">GWP за IPCC AR4, R290 за каталогом EcoHeat 2026</text>\n      <text class=\"side\" id=\"rp-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>R410A</h4><p>Класичний фреон старих систем. Витік 1 кг дорівнює приблизно 2 т CO₂.</p><span class=\"val v-hot\">GWP 2088</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>R32</h4><p>Сучасніший фреон, але його вплив на клімат усе ще в сотні разів вищий, ніж у пропану.</p><span class=\"val v-warm\">GWP 675</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>R290, пропан</h4><p>Природний газ з майже нульовим впливом на клімат і без шкоди для озонового шару.</p><span class=\"val v-cold\">GWP 3</span><span class=\"cap\">ODP 0</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-rngat\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Робочий діапазон −20…+55 °C</h3>\n        <p>Зовнішній блок ATOM T гріє при температурі надворі до −20 °C і охолоджує до +55 °C (моделі 12 і 16 кВт; 8 і 10 кВт до +46 °C). Між −15 і +27 °C доступні обидва режими. Поза межами діапазону режим блокується, щоб захистити компресор, і відновлюється сам, коли температура повертається в діапазон.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"ra-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Температура надворі змінюється від −20 до +55 °C, і зовнішній блок працює в обігріві або охолодженні\">\n      <defs><linearGradient id=\"ra-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"ra-s1\" offset=\"0\"/><stop id=\"ra-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#ra-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"ra-scene\"></g><g id=\"ra-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">Дані каталогу ATOM T, моделі 12 і 16 кВт</text>\n      <text class=\"side\" id=\"ra-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Мороз</span><h4>Обігрів до −20 °C</h4><p>Навіть у сильний мороз зовнішній блок продовжує гріти приміщення.</p><span class=\"val v-cold\">−20 °C</span><span class=\"cap\">мінімум в обігріві</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Міжсезоння</span><h4>Обидва режими</h4><p>Від −15 до +27 °C система може і гріти, і охолоджувати, залежно від потреби.</p><span class=\"val v-warm\">−15…+27 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Спека</span><h4>Охолодження до +55 °C</h4><p>Охолодження працює навіть у сильну спеку. Для моделей 8 і 10 кВт межа +46 °C.</p><span class=\"val v-hot\">+55 °C</span><span class=\"cap\">максимум в охолодженні</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-crat\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>50–130 %: більше внутрішніх блоків, ніж потужність зовнішнього</h3>\n        <p>Коефіцієнт комбінації – це сума індексів продуктивності внутрішніх блоків, поділена на індекс зовнішнього. Приміщення рідко потребують піку одночасно, тому до зовнішнього блока ATOM T можна під’єднати внутрішніх блоків на 50–130 % його потужності.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"ka-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"До зовнішнього блока під’єднуються внутрішні блоки на 130 % його потужності; протягом дня навантаження приміщень змінюється і не перевищує потужності зовнішнього блока\">\n      <g id=\"ka-bg\"></g><g id=\"ka-pipes\"></g><g id=\"ka-flow\"></g><g id=\"ka-fg\"></g><g id=\"ka-panel\"></g>\n      <text class=\"temp\" id=\"ka-time\" x=\"450\" y=\"84\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, дані каталогу ATOM T</text>\n      <text class=\"side\" id=\"ka-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Підключення</h4><p>До ATOM T 16 кВт (індекс 160) під’єднуємо 8 внутрішніх блоків з індексами 28 і 22. Разом 206, тобто 129 %.</p><span class=\"val v-cold\">50 → 130 %</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Не всі одночасно</h4><p>Зранку пікують східні кімнати, увечері західні, частина приміщень порожня. Реальне навантаження тримається в межах потужності зовнішнього блока.</p><span class=\"val v-warm\">до 100 % у роботі</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Межі</h4><p>З повітряними внутрішніми блоками 50–130 %. Якщо в системі є гідромодуль, сумарна потужність 50–100 %.</p><span class=\"val v-hot\">до 130 %</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-hmat\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Гідромодуль: повітря і вода від одного блока</h3>\n        <p>До ATOM T 12 або 16 кВт разом з повітряними внутрішніми блоками під’єднується гідромодуль SMK‑D160N8(At). Він підключається фреоновими трубами, як звичайний внутрішній блок, і гріє воду 25…60 °C для теплої підлоги, радіаторів або бойлера ГВП.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Зовнішній блок ATOM T живить повітряні внутрішні блоки і гідромодуль, який гріє воду для теплої підлоги і бойлера\">\n      <g id=\"hm-bg\"></g><g id=\"hm-pipes\"></g><g id=\"hm-flow\"></g><g id=\"hm-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, дані каталогу ATOM T</text>\n      <text class=\"side\" id=\"hm-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Повітряні блоки</h4><p>Касетні, канальні й настінні блоки гріють або охолоджують кімнати.</p><span class=\"val v-cold\">до 9 блоків</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Гідромодуль</h4><p>Гідромодуль гріє воду для теплої підлоги або бойлера ГВП. 3-ходовий клапан перемикає їх по черзі, одночасно вони не працюють.</p><span class=\"val v-warm\">25…60 °C</span><span class=\"cap\">60 °C з дод. нагрівачем</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Разом</h4><p>Один зовнішній блок обслуговує і повітряні блоки, і гідромодуль. Сумарна потужність внутрішніх блоків 50–100 %.</p><span class=\"val v-hot\">1 зовнішній блок</span><span class=\"cap\">моделі 12 і 16 кВт</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-qp\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>До 400 Па: довгі повітропроводи</h3>\n        <p>Високонапірний канальний блок Quantum має номінальний статичний тиск 200–300 Па, а налаштувати його можна в діапазоні 0–400 Па. Чим довша і розгалуженіша мережа повітропроводів, тим більший тиск потрібен, щоб повітря дійшло до найдальших решіток.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Канальний блок подає повітря у довгу мережу повітропроводів; зі зростанням статичного тиску повітря доходить до всіх решіток\">\n      <g id=\"qp-bg\"></g><g id=\"qp-flow\"></g><g id=\"qp-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, опір мережі умовний; тиск з каталогу Quantum</text>\n      <text class=\"side\" id=\"qp-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Звичайний тиск</h4><p>Тиску вистачає лише на ближні решітки. У дальній частині залу повітря майже немає.</p><span class=\"val v-cold\">~100 Па</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Номінал 200–300 Па</h4><p>Повітря доходить до більшості решіток великого залу або магазину.</p><span class=\"val v-warm\">200–300 Па</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>До 400 Па</h4><p>Тиск налаштовується до 400 Па, і повітря доходить навіть до найдальших решіток довгої мережі.</p><span class=\"val v-hot\">0–400 Па</span><span class=\"cap\">діапазон налаштування</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-qf\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Постійна витрата повітря</h3>\n        <p>Коли фільтр забивається пилом, опір мережі зростає, і звичайний вентилятор подає менше повітря. У режимі постійної витрати канальний блок Quantum сам підвищує оберти вентилятора, тож витрата повітря в приміщення залишається незмінною.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Фільтр забивається, оберти вентилятора зростають, а витрата повітря залишається сталою\">\n      <g id=\"qf-bg\"></g><g id=\"qf-flow\"></g><g id=\"qf-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, витрата для моделі 40 кВт з каталогу Quantum</text>\n      <text class=\"side\" id=\"qf-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Чистий фільтр</h4><p>Блок подає розрахункову витрату повітря при звичайних обертах вентилятора.</p><span class=\"val v-cold\">7 500 м³/год</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Фільтр забивається</h4><p>Опір зростає. Без режиму постійної витрати подача падала б, і в дальніх зонах ставало б душно.</p><span class=\"val v-warm\">опір росте</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Витрата стабільна</h4><p>Блок підвищує оберти вентилятора й тримає задану витрату до наступного обслуговування фільтра.</p><span class=\"val v-hot\">7 500 м³/год</span><span class=\"cap\">без падіння подачі</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-acq\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Тихий режим: від 19,5 дБ(А)</h3>\n        <p>У тихому режимі внутрішній блок Ecovent 500 знижує оберти вентилятора до мінімуму. Рівень шуму падає до 19,5 дБ(А), а це тихіше за шепіт. Підходить для спальні й дитячої.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Внутрішній блок переходить у тихий режим, і рівень шуму знижується до 19,5 дБ(А)\">\n      <g id=\"aq-bg\"></g><g id=\"aq-flow\"></g><g id=\"aq-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Мінімальний шум з каталогу Ecovent 500 (9 тис. BTU); порівняння орієнтовні</text>\n      <text class=\"side\" id=\"aq-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Звичайна швидкість</h4><p>Вдень вентилятор працює швидше, щоб швидко вийти на задану температуру.</p><span class=\"val v-warm\">швидкий вихід</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Тихий режим</h4><p>Вентилятор переходить на мінімальні оберти, а потік повітря стає м’яким.</p><span class=\"val v-cold\">мінімальні оберти</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Від 19,5 дБ(А)</h4><p>Тихіше за шепіт. Блок не заважає спати.</p><span class=\"val v-cold\">19,5 дБ(А)</span><span class=\"cap\">мінімум, 9 тис. BTU</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-ace\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Режим SmartSavE (ECO)</h3>\n        <p>У режимі ECO кондиціонер Ecovent 500 точно керує інверторним компресором: не вмикається й не вимикається ривками, а плавно тримає потрібну потужність. У нічному режимі економія енергії досягає 71 %.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Порівняння споживання енергії вночі у звичайному режимі та в режимі ECO\">\n      <g id=\"ae-bg\"></g><g id=\"ae-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація; «до 71 %» за каталогом Ecovent 500</text>\n      <text class=\"side\" id=\"ae-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Звичайний режим</h4><p>Компресор працює на високій частоті, поки в кімнаті не стане комфортно, а потім продовжує з запасом.</p><span class=\"val v-hot\">100 %</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>ECO</h4><p>Інвертор знижує частоту компресора саме до того рівня, якого потребує кімната.</p><span class=\"val v-warm\">точне керування</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Нічний режим</h4><p>Вночі потреба в холоді чи теплі мінімальна. Економія енергії до 71 %.</p><span class=\"val v-cold\">до −71 %</span><span class=\"cap\">енергії вночі</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-acg\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Golden Fin: захист теплообмінника</h3>\n        <p>Ламелі теплообмінника зовнішнього блока Ecovent 500 вкриті антикорозійним покриттям Golden Fin. Воно захищає алюміній від вологи, солей і забрудненого повітря, тому теплообмінник довше зберігає свою ефективність.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Звичайні ламелі з часом кородують, а ламелі з покриттям Golden Fin залишаються чистими\">\n      <g id=\"ag-bg\"></g><g id=\"ag-flow\"></g><g id=\"ag-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація</text>\n      <text class=\"side\" id=\"ag-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Агресивне середовище</h4><p>Дощ, туман, сіль біля моря і міський смог постійно потрапляють на ламелі зовнішнього блока.</p><span class=\"val v-warm\">волога, солі</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Звичайні ламелі</h4><p>Незахищений алюміній з часом кородує. Повітря гірше проходить крізь ламелі, теплообмін падає.</p><span class=\"val v-hot\">корозія</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Golden Fin</h4><p>Покриття не пропускає вологу й солі до металу. Ламелі залишаються чистими, теплообмінник працює як новий.</p><span class=\"val v-cold\">захист</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-acqm\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Тихий режим: від 20 дБ(А)</h3>\n        <p>У тихому режимі внутрішні блоки Ecovent 500 Multi знижують оберти вентилятора до мінімуму. Рівень шуму падає до 20 дБ(А), а це тихіше за шепіт. Підходить для спальні й дитячої.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Внутрішній блок переходить у тихий режим, і рівень шуму знижується до 20 дБ(А)\">\n      <g id=\"am-bg\"></g><g id=\"am-flow\"></g><g id=\"am-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Мінімальний шум з каталогу Ecovent 500 Multi; порівняння орієнтовні</text>\n      <text class=\"side\" id=\"am-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Звичайна швидкість</h4><p>Вдень вентилятор працює швидше, щоб швидко вийти на задану температуру.</p><span class=\"val v-warm\">швидкий вихід</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Тихий режим</h4><p>Вентилятор переходить на мінімальні оберти, а потік повітря стає м’яким.</p><span class=\"val v-cold\">мінімальні оберти</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Від 20 дБ(А)</h4><p>Тихіше за шепіт. Блок не заважає спати.</p><span class=\"val v-cold\">20 дБ(А)</span><span class=\"cap\">мінімум, внутрішні блоки</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-ch16\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>До 16 блоків: одна група, один пульт</h3>\n        <p>Чилери Aqua thermal Super об’єднуються в групу до 16 блоків, і нею керує один пульт. Усі блоки в роботі працюють синхронно, з однаковою частотою компресорів. Коли частота доходить до 50 Гц, пульт вмикає ще один чилер, а коли падає до 40 Гц, один чилер вимикається.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"g16-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Шістнадцять блоків чилера під керуванням одного пульта працюють синхронно: при 50 Гц вмикається ще один блок, при 40 Гц один блок вимикається\">\n      <g id=\"g16-bus\"></g><g id=\"g16-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, дані каталогу Aqua thermal Super</text>\n      <text class=\"side\" id=\"g16-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Навантаження росте</h4><p>Блоки в роботі мають однакову частоту. Коли вона доходить до 50 Гц, пульт вмикає ще один чилер, і навантаження ділиться на всіх.</p><span class=\"val v-hot\">50 Гц: +1 чилер</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Пік навантаження</h4><p>Працюють усі 16 блоків. Якщо навантаження росте далі, частота компресорів синхронно підвищується, максимум до 110 Гц.</p><span class=\"val v-hot\">16 з 16, до 110 Гц</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Навантаження падає</h4><p>Частота знижується. Коли вона доходить до 40 Гц, пульт вимикає один чилер, а решта беруть його частку.</p><span class=\"val v-cold\">40 Гц: −1 чилер</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-chbms\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Modbus BMS: до 16 пультів і 256 блоків</h3>\n        <p>Чилери Aqua thermal Super підключаються до системи диспетчеризації будівлі (BMS) по Modbus. Одна BMS бачить до 16 пультів груп, а з ними до 256 блоків. Диспетчер стежить за станом кожного блока і керує всіма з одного робочого місця.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"mb-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Система диспетчеризації по Modbus опитує до 16 пультів груп чилерів, разом до 256 блоків, і надсилає команду всім одночасно\">\n      <g id=\"mb-bus\"></g><g id=\"mb-fg\"></g><g id=\"mb-pk\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, дані каталогу Aqua thermal Super</text>\n      <text class=\"side\" id=\"mb-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Одна група</h4><p>Один пульт керує групою до 16 чилерів.</p><span class=\"val v-cold\">1 пульт, 16 блоків</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>До 16 пультів</h4><p>BMS по черзі опитує пульти по Modbus і отримує стан кожного блока.</p><span class=\"val v-warm\">16 пультів</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>256 блоків в одному вікні</h4><p>Диспетчер бачить усі блоки і однією командою змінює, наприклад, температуру води для всієї системи.</p><span class=\"val v-hot\">256 блоків</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-aqls\" data-w=\"1100\">\n    <div class=\"aph\">\n      <div><h3>Гідравлічна схема AquaLink HB‑CP50</h3>\n        <p>Уся гідравліка між моноблоком і будинком в одному корпусі: пластинчастий протитечійний теплообмінник, головний насос I, 3‑ходовий клапан SV1, буферний бак 50 л, насос O зони 1, запобіжний клапан 3 бар і повітровідвідник. Насос C і змішувальний клапан зони 2 теж стоять у корпусі гідромодуля.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"qs-svg\" viewBox=\"0 0 1100 660\" role=\"img\" aria-label=\"Гідравлічна схема AquaLink: моноблок, теплообмінник, насос I, клапан SV1, бак ГВП, буферний бак, зони 1 і 2\">\n      <g id=\"qs-bg\"></g><g id=\"qs-pipe\"></g><g id=\"qs-flow\"></g><g id=\"qs-fg\"></g>\n      <text class=\"side\" x=\"20\" y=\"650\">Спрощено за сервісною інструкцією Midea AquaLink (розділ 1.3)</text>\n      <text class=\"side\" id=\"qs-stat\" x=\"1080\" y=\"650\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Режим 1</span><h4>Опалення</h4><p>Насос I гонить воду від теплообмінника через SV1 у подачу зони 1. Буферний бак підключено трьома трубами: надлишок тепла йде в нього, зворотка зон повертається в бак, а з бака вода йде назад на теплообмінник.</p><span class=\"val v-hot\">зони 1 і 2</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Режим 2</span><h4>Гаряча вода</h4><p>Клапан SV1 перемикає нагрів на змійовик бака ГВП. Насос O тим часом бере тепло з буферного бака, і зони не остигають.</p><span class=\"val v-warm\">бак ГВП</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Режим 3</span><h4>Охолодження</h4><p>Холодна вода йде лише в зону 1. Зона 2 працює тільки на опалення, тож насос C зупинено.</p><span class=\"val v-cold\">лише зона 1</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-lqi\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Рідинне впорскування в компресор</h3>\n        <p>У сильний мороз компресор стискає холодоагент із дуже низького тиску, і газ на виході перегрівається. Електронний клапан подає трохи рідкого холодоагенту з лінії після конденсатора в проміжний порт компресора. Рідина випаровується всередині і охолоджує стиснення, тож компресор не скидає оберти і дає повне тепло навіть у мороз.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"lq-svg\" style=\"--zone:var(--warm)\" viewBox=\"0 0 960 545\" role=\"img\" aria-label=\"Схема: компресор, конденсатор, ЕРВ, випарник і лінія рідинного впорскування з клапаном у проміжний порт компресора\">\n      <path id=\"lq-loop\" class=\"track\" d=\"M190,222 V112 Q190,90 212,90 H798 Q820,90 820,112 V428 Q820,450 798,450 H212 Q190,450 190,428 Z\"/>\n      <path id=\"lq-br\" class=\"track br\" d=\"M820,200 H858 Q880,200 880,222 V478 Q880,500 858,500 H132 Q110,500 110,478 V292 Q110,270 132,270 H142\"/>\n      <g class=\"comp\" data-k=\"2\"><rect class=\"shape\" x=\"320\" y=\"60\" width=\"380\" height=\"60\" rx=\"10\"/><g id=\"lq-cfin\"></g></g>\n      <g class=\"comp\" data-k=\"3\"><rect class=\"shape\" x=\"280\" y=\"420\" width=\"320\" height=\"60\" rx=\"10\"/><g id=\"lq-efin\"></g></g>\n      <g id=\"lq-heat\"></g><g id=\"lq-air\"></g><g id=\"lq-flow\"></g>\n      <g class=\"comp\" data-k=\"1\"><circle class=\"shape\" cx=\"190\" cy=\"270\" r=\"48\"/>\n        <g id=\"lq-rot\"><path d=\"M190,232 V308 M152,270 H228\" stroke=\"var(--mut)\" stroke-width=\"3.5\" stroke-linecap=\"round\"/></g>\n        <circle cx=\"190\" cy=\"270\" r=\"7\" fill=\"var(--mut)\"/></g>\n      <circle id=\"lq-port\" cx=\"142\" cy=\"270\" r=\"7\" stroke=\"var(--card)\" stroke-width=\"2\"/>\n      <g><path class=\"shape valve\" d=\"M672,434 L700,450 L672,466 Z M728,434 L700,450 L728,466 Z\"/><path d=\"M700,450 V426\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"687\" y=\"414\" width=\"26\" height=\"12\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <g class=\"comp\" data-k=\"2\" id=\"lq-v2\"><path class=\"shape valve\" d=\"M864,302 L880,330 L896,302 Z M864,358 L880,330 L896,358 Z\"/><path d=\"M880,330 H906\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"906\" y=\"317\" width=\"12\" height=\"26\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <text class=\"name\" x=\"248\" y=\"282\">Компресор</text>\n      <text class=\"side\" x=\"96\" y=\"250\" text-anchor=\"end\">порт</text><text class=\"side\" x=\"96\" y=\"268\" text-anchor=\"end\">впорск.</text>\n      <text class=\"name\" x=\"334\" y=\"157\">Конденсатор</text>\n      <text class=\"side\" x=\"708\" y=\"40\">тепло у воду опалення</text>\n      <text class=\"name\" x=\"900\" y=\"292\" text-anchor=\"middle\" style=\"font-size:16px\">ЕРВ впорск.</text>\n      <text class=\"name\" x=\"684\" y=\"402\">ЕРВ</text>\n      <text class=\"side\" x=\"300\" y=\"402\">повітря з вулиці −20 °C</text>\n      <text class=\"name\" x=\"392\" y=\"533\">Випарник</text>\n      <text class=\"side\" id=\"lq-injlbl\" x=\"560\" y=\"524\"></text>\n      <g id=\"lq-bars\"></g>\n    </svg>\n    <div class=\"alegend\"><span><i style=\"background:var(--hot)\"></i>гарячий газ</span><span><i style=\"background:var(--warm)\"></i>рідина</span><span><i style=\"background:var(--cold)\"></i>низький тиск</span><span><i class=\"ring\"></i>пара</span></div>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Мороз без впорскування</h4><p>Тиск у випарнику низький, компресор стискає сильніше, і газ на виході нагрівається до межі. Щоб захистити компресор, контролер знижує оберти, і тепла стає менше.</p><span class=\"val v-hot\">перегрів</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Клапан подає рідину</h4><p>ЕРВ впорскування відкривається, і трохи рідкого холодоагенту йде в проміжний порт. Рідина випаровується всередині компресора і забирає зайве тепло стиснення.</p><span class=\"val v-warm\">рідина в компресор</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Повна потужність</h4><p>Температура нагнітання в нормі, тож компресор тримає високі оберти. Будинок отримує повне тепло навіть за −20 °C.</p><span class=\"val v-cold\">тепло в мороз</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-hr43\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Робочий діапазон −25…+43 °C</h3>\n        <p>Тепловий насос R290 Mars Large гріє будинок і готує гарячу воду за температури надворі від −25 до +43 °C. Поза межами діапазону режим блокується, щоб захистити компресор, і відновлюється сам.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"h4-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Температура надворі змінюється від −25 до +43 °C, і тепловий насос працює на опалення і гарячу воду\">\n      <defs><linearGradient id=\"h4-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"h4-s1\" offset=\"0\"/><stop id=\"h4-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#h4-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"h4-scene\"></g><g id=\"h4-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">Дані каталогу EcoHeat 2026, R290 Mars Large 50 і 70 кВт</text>\n      <text class=\"side\" id=\"h4-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Мороз</span><h4>Опалення до −25 °C</h4><p>Навіть у сильний мороз насос гріє будинок і готує гарячу воду.</p><span class=\"val v-cold\">−25 °C</span><span class=\"cap\">мінімум в опаленні та ГВП</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Міжсезоння</span><h4>Опалення і гаряча вода</h4><p>У всьому діапазоні від −25 до +43 °C доступні обидва режими, залежно від потреби.</p><span class=\"val v-warm\">−25…+43 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Спека</span><h4>Гаряча вода до +43 °C</h4><p>Улітку опалення не потрібне, а гаряча вода готується до +43 °C надворі.</p><span class=\"val v-hot\">+43 °C</span><span class=\"cap\">максимум в опаленні та ГВП</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-wt75m\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Температура подачі до +75 °C</h3>\n        <p>Тепловий насос R290 Mars Large нагріває воду до +75 °C, навіть коли надворі −15 °C. Максимальна температура води +85 °C. Підходить для старих систем з чавунними радіаторами.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Температура води на подачі зростає до +75 °C, і тепловий насос живить дедалі більше типів опалювальних приладів\">\n      <g id=\"w9-bg\"></g><g id=\"w9-flow\"></g><g id=\"w9-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, типові температури приладів</text>\n      <text class=\"side\" id=\"w9-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Тепла підлога</h4><p>Підлозі вистачає близько +35 °C. Що нижча температура подачі, то економніше працює насос.</p><span class=\"val v-warm\">~35 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Радіатори</h4><p>Насос гріє воду до +55 °C, і звичайні радіатори працюють без заміни.</p><span class=\"val v-warm\">~55 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>До +75 °C</h4><p>Вода +75 °C навіть при −15 °C надворі. Можна замінити котел без заміни радіаторів.</p><span class=\"val v-hot\">+75 °C</span><span class=\"cap\">при −15 °C надворі</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-rngac\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Робочий діапазон: обігрів до −20 °C</h3>\n        <p>Кондиціонер гріє за температури надворі від −20 до +24 °C і охолоджує від −15 до +50 °C. Між −15 і +24 °C доступні обидва режими. Поза межами діапазону режим блокується, щоб захистити компресор, і відновлюється сам.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"rc-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Температура надворі змінюється від −20 до +50 °C, і кондиціонер працює в обігріві або охолодженні\">\n      <defs><linearGradient id=\"rc-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"rc-s1\" offset=\"0\"/><stop id=\"rc-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#rc-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"rc-scene\"></g><g id=\"rc-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">Дані каталогу Romstal 2026</text>\n      <text class=\"side\" id=\"rc-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Мороз</span><h4>Обігрів до −20 °C</h4><p>Навіть у мороз кондиціонер продовжує гріти приміщення.</p><span class=\"val v-cold\">−20 °C</span><span class=\"cap\">мінімум в обігріві</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Міжсезоння</span><h4>Обидва режими</h4><p>Від −15 до +24 °C кондиціонер може і гріти, і охолоджувати, залежно від потреби.</p><span class=\"val v-warm\">−15…+24 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Спека</span><h4>Охолодження до +50 °C</h4><p>Охолодження працює навіть у сильну спеку.</p><span class=\"val v-hot\">+50 °C</span><span class=\"cap\">максимум в охолодженні</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-rngmc\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Робочий діапазон −15…+50 °C</h3>\n        <p>Зовнішній блок мульти‑спліт системи гріє за температури надворі від −15 до +24 °C і охолоджує від −15 до +50 °C. Поза межами діапазону режим блокується, щоб захистити компресор, і відновлюється сам.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"rm-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Температура надворі змінюється від −15 до +50 °C, і зовнішній блок працює в обігріві або охолодженні\">\n      <defs><linearGradient id=\"rm-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"rm-s1\" offset=\"0\"/><stop id=\"rm-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#rm-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"rm-scene\"></g><g id=\"rm-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">Дані каталогу Romstal 2026</text>\n      <text class=\"side\" id=\"rm-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Мороз</span><h4>Обігрів до −15 °C</h4><p>У мороз система продовжує гріти всі кімнати.</p><span class=\"val v-cold\">−15 °C</span><span class=\"cap\">мінімум в обігріві</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Міжсезоння</span><h4>Обидва режими</h4><p>Від −15 до +24 °C система може і гріти, і охолоджувати, залежно від потреби.</p><span class=\"val v-warm\">−15…+24 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Спека</span><h4>Охолодження до +50 °C</h4><p>Охолодження працює навіть у сильну спеку.</p><span class=\"val v-hot\">+50 °C</span><span class=\"cap\">максимум в охолодженні</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-cref\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>50–130 %: більше внутрішніх блоків, ніж потужність зовнішнього</h3>\n        <p>Коефіцієнт комбінації – це сума індексів продуктивності внутрішніх блоків, поділена на індекс зовнішнього. Приміщення рідко потребують піку одночасно, тому до зовнішнього блока V8 EasyFit можна під’єднати внутрішніх блоків на 50–130 % його потужності.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"ke-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"До зовнішнього блока під’єднуються внутрішні блоки на 130 % його потужності; протягом дня навантаження приміщень змінюється і не перевищує потужності зовнішнього блока\">\n      <g id=\"ke-bg\"></g><g id=\"ke-pipes\"></g><g id=\"ke-flow\"></g><g id=\"ke-fg\"></g><g id=\"ke-panel\"></g>\n      <text class=\"temp\" id=\"ke-time\" x=\"450\" y=\"84\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, дані каталогу V8 EasyFit</text>\n      <text class=\"side\" id=\"ke-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Підключення</h4><p>До EasyFit 25,2 кВт (індекс 252) під’єднуємо 8 внутрішніх блоків з індексами 45 і 36. Разом 324, тобто 129 %.</p><span class=\"val v-cold\">50 → 130 %</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>Не всі одночасно</h4><p>Зранку пікують східні кімнати, увечері західні, частина приміщень порожня. Реальне навантаження тримається в межах потужності зовнішнього блока.</p><span class=\"val v-warm\">до 100 % у роботі</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Межі</h4><p>Сумарна потужність внутрішніх блоків 50–130 % від зовнішнього. Кожен блок EasyFit працює як окрема система, без каскадування.</p><span class=\"val v-hot\">до 130 %</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-espef\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>До 80 Па: зовнішній блок у техприміщенні</h3>\n        <p>Стандартний зовнішній блок V8 EasyFit видає 0–35 Па вільного тиску вентиляторів, цього достатньо для відкритого майданчика. На замовлення тиск можна підняти до 80 Па. Вентилятор проштовхує повітря через повітровід і фасадні жалюзі, тому блок можна сховати в техприміщенні.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Закрити\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"se-svg\" viewBox=\"0 60 960 430\" role=\"img\" aria-label=\"Зовнішній блок у техприміщенні викидає тепле повітря через повітровід на фасад; з тиском 35 Па повітря повертається, з 80 Па виходить назовні\">\n      <g id=\"se-bg\"></g><g id=\"se-flow\"></g><g id=\"se-fg\"></g><g id=\"se-panel\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Умовна ілюстрація, дані каталогу V8 EasyFit</text>\n      <text class=\"side\" id=\"se-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Етап 1</span><h4>Стандартні 35 Па</h4><p>Повітровід і жалюзі мають опір. Тиску не вистачає, частина теплого повітря повертається на вхід, і в техприміщенні стає спекотно.</p><span class=\"val v-hot\">рециркуляція</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Етап 2</span><h4>До 80 Па на замовлення</h4><p>Вентилятори отримують вищий вільний тиск і долають опір повітроводу та жалюзі.</p><span class=\"val v-warm\">35 → 80 Па</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Етап 3</span><h4>Повітря йде назовні</h4><p>Тепле повітря виходить через жалюзі на фасаді, на вхід надходить свіже. Блок працює на повну, хоча стоїть усередині будівлі.</p><span class=\"val v-cold\">без рециркуляції</span></button>\n    </div>\n  </div>\n";document.body.appendChild(store);
var NS='http://www.w3.org/2000/svg';
function mk(n,a,p){var e=document.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e}
function tx(p,x,y,s,c,a){var t=mk('text',{x:x,y:y,'class':c||'lb'},p);if(a)t.setAttribute('text-anchor',a);t.textContent=s;return t}
function V(n){return getComputedStyle(document.documentElement).getPropertyValue(n).trim()}
function hex(c){return[parseInt(c.slice(1,3),16),parseInt(c.slice(3,5),16),parseInt(c.slice(5,7),16)]}
function mix(a,b,t){return'rgb('+Math.round(a[0]+(b[0]-a[0])*t)+','+Math.round(a[1]+(b[1]-a[1])*t)+','+Math.round(a[2]+(b[2]-a[2])*t)+')'}
var C={};function pal(){['cold','warm','hot','ok','brand','line','track','mut','ink','box'].forEach(function(k){C[k]=V('--'+k)})}
function tc(t){var a=hex(C.cold),b=hex(C.warm),c=hex(C.hot);t=Math.max(0,Math.min(1,t));return t<.5?mix(a,b,t/.5):mix(b,c,(t-.5)/.5)}
/* s of the path point nearest to (x,y). Sampling a path is slow, so the n+1 samples are taken once per path and reused */
function sOf(p,L,x,y,n){var S=p._smp,D=p.getAttribute('d'),i,q;n=n||3000;
 if(!S||S.L!==L||S.D!==D||S.n!==n){S=p._smp={L:L,D:D,n:n,x:[],y:[]};for(i=0;i<=n;i++){q=p.getPointAtLength(i/n*L);S.x.push(q.x);S.y.push(q.y)}}
 var b=0,bd=1e12,d;for(i=0;i<=n;i++){d=(S.x[i]-x)*(S.x[i]-x)+(S.y[i]-y)*(S.y[i]-y);if(d<bd){bd=d;b=i/n*L}}return b}
/* a diagram is built on first use (init), not on page load: a page shows 1-7 of the 50 diagrams */
function lazy(make){var o=null;function get(){return o||(o=make())}
 return{init:get,tick:function(dt){get().tick(dt)},render:function(){get().render()}}}
function fan(p,cx,cy,r){var g=mk('g',{},p);mk('circle',{cx:cx,cy:cy,r:r,fill:'none',stroke:'var(--line)','stroke-width':2},g);
  var b=mk('path',{d:'M'+cx+','+cy+' L'+cx+','+(cy-r+5)+' M'+cx+','+cy+' L'+(cx+(r-5)*.866)+','+(cy+(r-5)*.5)+' M'+cx+','+cy+' L'+(cx-(r-5)*.866)+','+(cy+(r-5)*.5),stroke:'var(--mut)','stroke-width':5,'stroke-linecap':'round'},g);return b}
pal();
/* EVI diagram, reference quality */
var E=lazy(function(){
 var $=function(i){return document.getElementById(i)};
 var svg=$('e-svg'),loop=$('e-loop'),br=$('e-br'),Lm=loop.getTotalLength(),Lb=br.getTotalLength();
 var f;for(f=336;f<=684;f+=18)mk('line',{'class':'fin',x1:f,y1:68,x2:f,y2:112},$('e-cfin'));
 for(f=296;f<=584;f+=18)mk('line',{'class':'fin',x1:f,y1:428,x2:f,y2:472},$('e-efin'));
 for(f=236;f<=364;f+=16)mk('line',{'class':'fin',x1:800,y1:f,x2:900,y2:f},$('e-plates'));
 var A={c1:sOf(loop,Lm,320,90),c2:sOf(loop,Lm,700,90),sp:sOf(loop,Lm,820,150),e1:sOf(loop,Lm,820,220),e2:sOf(loop,Lm,820,380),
  tA:sOf(loop,Lm,714,450),tB:sOf(loop,Lm,686,450),v1:sOf(loop,Lm,600,450),v2:sOf(loop,Lm,280,450),su:sOf(loop,Lm,190,318)};
 var B={t1:sOf(br,Lb,880,176),t2:sOf(br,Lb,880,206),e1:sOf(br,Lb,880,222),e2:sOf(br,Lb,880,378),p:sOf(br,Lb,142,270)};
 function sg(s,a,b){return Math.max(0,Math.min(1,(s-a)/(b-a)))}
 function sm(u){return u*u*(3-2*u)}
 /* T: 0 cold .. .5 warm .. 1 hot; x: vapour share */
 function stM(s,a){var u,TL=.62-.2*a;
  if(s<A.c1)return[1,1];
  if(s<A.c2){u=sg(s,A.c1,A.c2);return u<.2?[1-.38*u/.2,1]:[.62,1-(u-.2)/.8]}
  if(s<A.e1)return[.62,0];
  if(s<A.e2)return[.62-.2*a*sg(s,A.e1,A.e2),0];
  if(s<A.tA)return[TL,0];
  if(s<A.tB){u=sm(sg(s,A.tA,A.tB));return[TL*(1-u),.08+.12*u*(1-.4*a)]}
  if(s<A.v1)return[0,.2-.08*a];
  if(s<A.v2)return[0,.2+.8*sg(s,A.v1,A.v2)];
  if(s<A.su)return[.06,1];
  return null}
 function stB(s){var u;
  if(s<B.t1)return[.62,0];
  if(s<B.t2){u=sm(sg(s,B.t1,B.t2));return[.62-.34*u,.15*u]}
  if(s<B.e1)return[.28,.15];
  if(s<B.e2){u=sg(s,B.e1,B.e2);return[.28+.14*u,.15+.85*u]}
  return[.42,1]}
 function zone(x,y,b){
  if(b){if(x>=846&&y<392)return 3;if(x<150&&y<300&&y>240)return 1;return 0}
  if(Math.hypot(x-190,y-270)<70)return 1;
  if(Math.abs(y-90)<3&&x>=300&&x<=720)return 2;
  if(Math.abs(x-820)<3&&y>=200&&y<=400)return 3;
  if(Math.abs(y-450)<3&&x>=640&&x<=760)return 4;
  if(Math.abs(y-450)<3&&x>=260&&x<640)return 5;return 0}
 var fl=$('e-flow'),N=60,NB=20,NX=10,pm=[],pb=[],px=[],i,G=.6180339;
 for(i=0;i<N;i++)pm.push(mk('circle',{r:5},fl));for(i=0;i<NB;i++)pb.push(mk('circle',{r:5},fl));for(i=0;i<NX;i++)px.push(mk('circle',{r:5},fl));
 var heat=[],air=[];for(i=0;i<18;i++)heat.push(mk('circle',{r:3},$('e-heat')));for(i=0;i<16;i++)air.push(mk('circle',{r:3},$('e-air')));
 function dot(d,q,T,x,k,op){var c=tc(T);d.setAttribute('cx',q.x.toFixed(1));d.setAttribute('cy',q.y.toFixed(1));d.setAttribute('opacity',op.toFixed(2));
  if(((k*G)%1)<x){d.setAttribute('r',4.5);d.setAttribute('fill','none');d.setAttribute('stroke',c);d.setAttribute('stroke-width',2.2)}
  else{d.setAttribute('r',5.5);d.setAttribute('fill',c);d.setAttribute('stroke','none')}}
 var comps=svg.querySelectorAll('.comp'),badges=svg.querySelectorAll('.badge'),pop=$('pop-evi'),steps=pop.querySelectorAll('.astp'),
  injB=pop.querySelectorAll('[data-inj]'),rot=$('e-rot'),port=$('e-port'),trv2=$('e-trv2'),injl=$('e-injlbl');
 var zc={1:'var(--hot)',2:'var(--warm)',3:'var(--warm)',4:'var(--cold)',5:'var(--cold)'};
 var step=1,stT=0,on=1,a=1,ph=0,tt=0,STAGE=6,v=Lm/15;
 function setStep(n){step=n;stT=0;svg.style.setProperty('--zone',zc[n]);var j;
  for(j=0;j<comps.length;j++)comps[j].classList.toggle('active',+comps[j].getAttribute('data-k')===n);
  for(j=0;j<badges.length;j++)badges[j].classList.toggle('active',+badges[j].getAttribute('data-k')===n);
  for(j=0;j<steps.length;j++){steps[j].setAttribute('aria-pressed',+steps[j].getAttribute('data-k')===n?'true':'false');steps[j].style.setProperty('--p',0)}}
 function setInj(x){on=x;for(var j=0;j<injB.length;j++)injB[j].setAttribute('aria-pressed',+injB[j].getAttribute('data-inj')===x?'true':'false');
  steps[2].classList.toggle('dim',!x);trv2.classList.toggle('off',!x);injl.textContent=x?'пара в компресор':'впорскування вимкнено'}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){setStep(+this.getAttribute('data-k'))});
 for(i=0;i<injB.length;i++)injB[i].addEventListener('click',function(){setInj(+this.getAttribute('data-inj'))});
 function render(){var k,s,q,st,z;
  for(k=0;k<N;k++){s=((k/N)*Lm+tt*v)%Lm;q=loop.getPointAtLength(s);st=stM(s,a);
   if(!st){pm[k].setAttribute('opacity',0);continue}
   z=zone(q.x,q.y,0);dot(pm[k],q,st[0],st[1],k,z===step?1:.6)}
  for(k=0;k<NB;k++){s=((k/NB)*Lb+tt*v*.8)%Lb;q=br.getPointAtLength(s);st=stB(s);
   z=zone(q.x,q.y,1);dot(pb[k],q,st[0],st[1],k+7,(z===step?1:.6)*a*(s>B.p-6?0:1))}
  /* extra mass from injection rides compressor -> condenser -> split */
  for(k=0;k<NX;k++){s=((k/NX+.5/NX)*A.sp+tt*v)%A.sp;q=loop.getPointAtLength(s);st=stM(s,a);
   z=zone(q.x,q.y,0);dot(px[k],q,st[0],st[1],k+3,(z===step?1:.6)*a*(s<6?0:1))}
  for(k=0;k<heat.length;k++){var p=((k*.37)+tt*.35)%1,x=340+(k%9)*42+(k>8?21:0);
   heat[k].setAttribute('cx',x);heat[k].setAttribute('cy',(54-p*44).toFixed(1));heat[k].setAttribute('fill',tc(.78+.2*p));
   heat[k].setAttribute('opacity',((k<9?1:a)*.9*Math.min(1,(1-p)*3,p*6)).toFixed(2))}
  for(k=0;k<air.length;k++){var pa=((k*.41)+tt*.3)%1,xa=300+(k%8)*38+(k>7?19:0);
   air[k].setAttribute('cx',xa);air[k].setAttribute('cy',(348+pa*66).toFixed(1));air[k].setAttribute('fill',mix(hex(C.warm),hex(C.cold),.35+.65*pa));
   air[k].setAttribute('opacity',(.85*Math.min(1,(1-pa)*4,pa*5)).toFixed(2))}
  rot.setAttribute('transform','rotate('+((tt*220)%360).toFixed(1)+' 190 270)');
  port.setAttribute('fill',a>.5?C.warm:C.line);
  var b=pop.querySelector('.astp[aria-pressed="true"]');if(b)b.style.setProperty('--p',Math.min(1,stT/STAGE).toFixed(3))}
 setStep(1);setInj(1);
 return{tick:function(dt){tt+=dt;stT+=dt;a+=(on-a)*Math.min(1,dt*2.5);if(stT>=STAGE)setStep(step%5+1);render()},render:render}
});
/* HyperLink topologies */
var Hh=lazy(function(){
 var $=function(i){return document.getElementById(i)},svg=$('h-svg'),pop=$('pop-hl'),steps=pop.querySelectorAll('.astp');
 var N={O:[120,260]},XS=[330,480,630,780],i;
 for(i=0;i<4;i++){N['A'+(i+1)]=[XS[i],130];N['B'+(i+1)]=[XS[i],390]}
 var nodes=$('h-nodes'),leds={};
 /* outdoor unit */
 var og=mk('g',{},nodes);mk('rect',{x:60,y:170,width:120,height:180,rx:10,'class':'shape',fill:'var(--card)',stroke:'var(--line)','stroke-width':2},og);
 mk('circle',{cx:120,cy:225,r:36,fill:'none',stroke:'var(--line)','stroke-width':2},og);
 var orot=mk('path',{d:'M120,195 V255 M90,225 H150',stroke:'var(--mut)','stroke-width':3.5,'stroke-linecap':'round'},og);
 for(i=0;i<4;i++)mk('line',{x1:76,x2:164,y1:282+i*12,y2:282+i*12,'class':'fin'},og);
 var t=mk('text',{x:120,y:160,'class':'name','text-anchor':'middle'},nodes);t.textContent='ЗБ V8';
 mk('rect',{x:172,y:232,width:14,height:56,rx:3,fill:'var(--mut)'},nodes);
 var tt=mk('text',{x:194,y:226,'class':'side'},nodes);tt.textContent='M1 M2';
 /* indoor units */
 Object.keys(N).forEach(function(k){if(k==='O')return;var x=N[k][0],y=N[k][1],g=mk('g',{},nodes);
  mk('rect',{x:x-42,y:y-20,width:84,height:40,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},g);
  mk('line',{x1:x-30,x2:x+18,y1:y+8,y2:y+8,stroke:'var(--line)','stroke-width':2},g);
  var l=mk('text',{x:x-30,y:y-1,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},g);l.textContent='ВБ '+(k[0]==='A'?k[1]:+k[1]+4);
  leds[k]=mk('circle',{cx:x+28,cy:y-6,r:5},g)});
 function L(a,b){return{a:a,b:b}}
 var TOP={},P;
 /* attach points */
 function lft(k){return[N[k][0]-42,N[k][1]]}function rgt(k){return[N[k][0]+42,N[k][1]]}
 function bot(k){return[N[k][0],N[k][1]+20]}function top(k){return[N[k][0],N[k][1]-20]}
 var OU=[186,246],OD=[186,274],OM=[186,260];
 function pl(pts){return pts.map(function(p,j){return(j?'L':'M')+p[0]+','+p[1]}).join(' ')}
 var chain=[['O','A1',[OU,[250,246],[250,130],lft('A1')]],['A1','A2',[rgt('A1'),lft('A2')]],['A2','A3',[rgt('A2'),lft('A3')]],['A3','A4',[rgt('A3'),lft('A4')]],
  ['A4','B4',[rgt('A4'),[880,130],[880,390],rgt('B4')]],['B4','B3',[lft('B4'),rgt('B3')]],['B3','B2',[lft('B3'),rgt('B2')]],['B2','B1',[lft('B2'),rgt('B1')]]];
 TOP[1]={e:chain};
 var hub=[555,260],star=[['O','H',[OM,hub]]];Object.keys(N).forEach(function(k){if(k!=='O')star.push(['H',k,[hub,k[0]==='A'?bot(k):top(k)]])});
 TOP[2]={e:star,hub:hub};
 TOP[3]={e:chain.concat([['B1','O',[lft('B1'),[250,390],[250,274],OD]]])};
 var tree=[['O','J1',[OM,[330,260]]],['J1','J2',[[330,260],[480,260]]],['J2','J3',[[480,260],[630,260]]],['J3','J4',[[630,260],[780,260]]]];
 for(i=1;i<=4;i++){tree.push(['J'+i,'A'+i,[[XS[i-1],260],bot('A'+i)]]);tree.push(['J'+i,'B'+i,[[XS[i-1],260],top('B'+i)]])}
 TOP[4]={e:tree,junc:[[330,260],[480,260],[630,260],[780,260]]};
 TOP[5]={e:[chain[0],chain[1],['O','B1',[OD,[250,274],[250,390],lft('B1')]],['B1','B2',[rgt('B1'),lft('B2')]],['B2','B3',[rgt('B2'),lft('B3')]],['B3','B4',[rgt('B3'),lft('B4')]],
  ['B4','A4',[rgt('B4'),[880,390],[880,130],rgt('A4')]],['A4','A3',[lft('A4'),rgt('A3')]]],cut:[rgt('A2'),lft('A3')]};
 var names={1:'Ланцюжок',2:'Зірка',3:'Кільце',4:'Дерево',5:'Обрив лінії: система працює'};
 /* build wires and edge geometry */
 var W=$('h-wires'),grp={},EG={};
 Object.keys(TOP).forEach(function(k){var g=mk('g',{style:'transition:opacity .5s',opacity:0},W);grp[k]=g;var dist={O:0},list=[];
  TOP[k].e.forEach(function(e){var d=pl(e[2]);mk('path',{d:d,fill:'none',stroke:'var(--pipe)','stroke-width':9,'stroke-linecap':'round','stroke-linejoin':'round'},g);
   mk('path',{d:d,fill:'none',stroke:'var(--card)','stroke-width':2.2,'stroke-linecap':'round','stroke-linejoin':'round'},g);
   var p=mk('path',{d:d,fill:'none'},g),len=p.getTotalLength(),d0=dist[e[0]]||0;dist[e[1]]=d0+len;list.push({p:p,L:len,d0:d0})});
  if(TOP[k].hub)mk('circle',{cx:hub[0],cy:hub[1],r:10,fill:'var(--mut)'},g);
  (TOP[k].junc||[]).forEach(function(q){mk('circle',{cx:q[0],cy:q[1],r:6,fill:'var(--mut)'},g)});
  if(TOP[k].cut){var c=TOP[k].cut,mx=(c[0][0]+c[1][0])/2;
   mk('path',{d:'M'+c[0][0]+','+c[0][1]+' H'+(mx-10)+' M'+(mx+10)+','+c[0][1]+' H'+c[1][0],fill:'none',stroke:'var(--pipe)','stroke-width':9,'stroke-linecap':'round','stroke-dasharray':'2 14'},g);
   mk('path',{d:'M'+(mx-9)+','+(c[0][1]-9)+' l18,18 m0,-18 l-18,18',stroke:'var(--hot)','stroke-width':4,'stroke-linecap':'round'},g)}
  EG[k]=list});
 var D=$('h-dots'),dots=[],cur=0,stT=0,tt2=0,STAGE=6,V=150,SP=64,nm=$('h-name'),st=$('h-stat');
 function setStep(n){cur=n;stT=0;for(var k in grp)grp[k].setAttribute('opacity',+k===n?1:0);
  while(D.firstChild)D.removeChild(D.firstChild);dots=[];
  EG[n].forEach(function(e){var c=Math.ceil(e.L/SP)+1,arr=[];for(var j=0;j<c;j++)arr.push(mk('circle',{r:4.5},D));dots.push(arr)});
  nm.textContent=names[n];st.textContent=n===5?'зв’язок з усіма 8 блоками збережено':'8 внутрішніх блоків на зв’язку';
  for(var j=0;j<steps.length;j++){steps[j].setAttribute('aria-pressed',+steps[j].getAttribute('data-k')===n?'true':'false');steps[j].style.setProperty('--p',0)}}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){setStep(+this.getAttribute('data-k'))});
 function render(){var c=C.brand;
  EG[cur].forEach(function(e,ei){var arr=dots[ei],base=((tt2*V-e.d0)%SP+SP)%SP;
   for(var j=0;j<arr.length;j++){var s=base+j*SP,d=arr[j];if(s>e.L){d.setAttribute('opacity',0);continue}
    var q=e.p.getPointAtLength(s);d.setAttribute('cx',q.x.toFixed(1));d.setAttribute('cy',q.y.toFixed(1));d.setAttribute('fill',c);
    d.setAttribute('opacity',Math.min(1,s/12,(e.L-s)/12).toFixed(2))}});
  for(var k in leds)leds[k].setAttribute('fill',C.ok);
  nm.setAttribute('fill',C.ink);st.setAttribute('fill',cur===5?C.ok:C.mut);
  orot.setAttribute('transform','rotate('+((tt2*200)%360).toFixed(1)+' 120 225)');
  var b=pop.querySelector('.astp[aria-pressed="true"]');if(b)b.style.setProperty('--p',Math.min(1,stT/STAGE).toFixed(3))}
 setStep(1);
 return{tick:function(dt){tt2+=dt;stT+=dt;if(stT>=STAGE)setStep(cur%5+1);render()},render:render}
});
/* auto addressing */
var Aa=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-adr'),steps=pop.querySelectorAll('.astp'),i;
 var nodes=$('a-nodes'),W=$('a-wires'),D=$('a-dots');
 /* outdoor unit with display */
 mk('rect',{x:50,y:170,width:150,height:200,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},nodes);
 mk('circle',{cx:125,cy:225,r:38,fill:'none',stroke:'var(--line)','stroke-width':2},nodes);
 var orot=mk('path',{d:'M125,193 V257 M93,225 H157',stroke:'var(--mut)','stroke-width':3.5,'stroke-linecap':'round'},nodes);
 mk('rect',{x:70,y:285,width:110,height:46,rx:6,fill:'#0f1c24',stroke:'var(--line)','stroke-width':1.5},nodes);
 var lcd=mk('text',{x:125,y:317,'text-anchor':'middle',style:'font:700 24px ui-monospace,Consolas,monospace;letter-spacing:2px'},nodes);
 mk('text',{x:125,y:352,'class':'side','text-anchor':'middle',style:'font-size:13px'},nodes).textContent='дисплей ЗБ';
 mk('text',{x:125,y:156,'class':'name','text-anchor':'middle'},nodes).textContent='ЗБ V8';
 mk('rect',{x:198,y:242,width:12,height:36,rx:3,fill:'var(--mut)'},nodes);
 /* indoor units on a tree */
 var XS=[420,560,700,840],order=[],P={},k;
 var trunk='M210,260 H840';
 mk('path',{d:trunk,fill:'none',stroke:'var(--pipe)','stroke-width':9,'stroke-linecap':'round'},W);mk('path',{d:trunk,fill:'none',stroke:'var(--card)','stroke-width':2.2},W);
 for(i=0;i<4;i++){[['A',150],['B',370]].forEach(function(r){var key=r[0]+i,y=r[1],x=XS[i],yb=r[0]==='A'?y+22:y-22;
   var d='M'+x+',260 V'+yb;mk('path',{d:d,fill:'none',stroke:'var(--pipe)','stroke-width':9,'stroke-linecap':'round'},W);mk('path',{d:d,fill:'none',stroke:'var(--card)','stroke-width':2.2},W);
   mk('circle',{cx:x,cy:260,r:6,fill:'var(--mut)'},W);
   var p=mk('path',{d:'M210,260 H'+x+' V'+yb,fill:'none'},W);P[key]={p:p,L:p.getTotalLength(),x:x,y:y};order.push(key)})}
 Object.keys(P).forEach(function(key){var q=P[key],g=mk('g',{},nodes);
  q.box=mk('rect',{x:q.x-50,y:q.y-22,width:100,height:44,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},g);
  mk('text',{x:q.x-38,y:q.y+6,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},g).textContent='ВБ';
  q.ad=mk('text',{x:q.x+22,y:q.y+8,'text-anchor':'middle',style:'font:800 21px Manrope,sans-serif'},g);
  q.ring=mk('rect',{x:q.x-50,y:q.y-22,width:100,height:44,rx:8,fill:'none','stroke-width':3,opacity:0},g)});
 var pulses=[];for(i=0;i<3;i++)pulses.push(mk('circle',{r:6,opacity:0},D));
 var waves=[];for(i=0;i<12;i++)waves.push(mk('circle',{r:4.5,opacity:0},D));
 var T1=3,T2=12.6,T3=16.2,T4=19.8,GAP=1.2,TR=.8,t=0,nm=$('a-name'),chk=$('a-chk'),st=$('a-stat');
 var names={1:'Запуск автоадресації',2:'Пошук і призначення адрес',3:'Перевірка кількості',4:'Система в роботі'};
 function ph(){return t<T1?1:t<T2?2:t<T3?3:4}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=[0,0,T1,T2,T3][+this.getAttribute('data-k')]+.01});
 function render(){var p=ph(),j,found=0;
  nm.textContent=names[p];nm.setAttribute('fill',C.ink);
  /* display */
  var txt,blink=Math.floor(t*1.6)%2;
  if(p===1)txt=t<1.5?'n44':'0';else if(p===2)txt=blink?'----':'';else if(p===3)txt=Math.floor(t*1.2)%2?'InIt':'0 8';else txt='0 8';
  lcd.textContent=txt;lcd.setAttribute('fill',p===2?C.warm:'#7fd6ff');
  order.forEach(function(key,n){var q=P[key],ta=T1+n*GAP+TR,has=t>=ta&&p>=2,scan=p===2&&t>=ta-TR&&t<ta;
   q.ad.textContent=has?('0'+n):(scan?'?':'– –');q.ad.setAttribute('fill',has?C.brand:(scan?C.warm:C.mut));
   q.box.setAttribute('stroke',has?C.brand:(scan?C.warm:C.line));
   var age=t-ta;q.ring.setAttribute('stroke',C.brand);q.ring.setAttribute('opacity',p===2&&age>=0&&age<.6?(1-age/.6).toFixed(2):0);
   if(age>=0&&p===2){var s=1+age/.6*.25;q.ring.setAttribute('transform','translate('+q.x+' '+q.y+') scale('+Math.min(1.25,s).toFixed(3)+') translate('+(-q.x)+' '+(-q.y)+')')}
   if(has)found++});
  /* scanning pulse */
  for(j=0;j<pulses.length;j++)pulses[j].setAttribute('opacity',0);
  if(p===2){var n=Math.floor((t-T1)/GAP),u=((t-T1)-n*GAP)/TR;if(n<8&&u<=1){var q=P[order[n]],pt=q.p.getPointAtLength(u*q.L);
    pulses[0].setAttribute('cx',pt.x);pulses[0].setAttribute('cy',pt.y);pulses[0].setAttribute('fill',C.warm);pulses[0].setAttribute('opacity',1)}}
  /* normal traffic in phase 4 */
  for(j=0;j<waves.length;j++){if(p!==4){waves[j].setAttribute('opacity',0);continue}
   var q2=P[order[j%8]],s2=((t*150+(j>>3)*q2.L/2+j*31)%q2.L),pt2=q2.p.getPointAtLength(s2);waves[j].setAttribute('cx',pt2.x);waves[j].setAttribute('cy',pt2.y);waves[j].setAttribute('fill',C.brand);waves[j].setAttribute('opacity',Math.min(1,(q2.L-s2)/20).toFixed(2))}
  chk.textContent=p===3?'задано в n42: 8 ВБ · знайдено: 8 ВБ ✓':'';chk.setAttribute('fill',C.ok);
  st.textContent='знайдено ВБ: '+(p===1?0:found)+' з 8';st.setAttribute('fill',found===8&&p>1?C.ok:C.mut);
  orot.setAttribute('transform',p===4?'rotate('+((t*240)%360).toFixed(1)+' 125 225)':'');
  var lim=[0,T1,T2,T3,T4],a0=lim[p-1],a1=lim[p];
  for(j=0;j<steps.length;j++){var on=+steps[j].getAttribute('data-k')===p;steps[j].setAttribute('aria-pressed',on?'true':'false');steps[j].style.setProperty('--p',on?Math.min(1,(t-a0)/(a1-a0)).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T4)t=0;render()},render:render}
});
/* virtual sensors */
var Vv=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-vs'),steps=pop.querySelectorAll('.astp'),i,k;
 for(i=212;i<=428;i+=16)mk('line',{'class':'fin',x1:i,y1:100,x2:i,y2:140},$('v-fin'));
 var loop=$('v-loop'),L=loop.getTotalLength(),fl=$('v-flow'),parts=[];for(i=0;i<36;i++)parts.push(mk('circle',{r:5},fl));
 function at(x,y){return sOf(loop,L,x,y,2000)}
 var a1=at(200,120),a2=at(440,120),a3=at(520,262),a4=at(520,294),aEnd=at(80,310);
 function T(s){if(s<a1)return 1;if(s<a2)return 1-.45*(s-a1)/(a2-a1);if(s<a3)return .55;if(s<a4)return .55-.55*(s-a3)/(a4-a3);if(s<aEnd)return .05;return .05}
 /* sensors */
 var S=[[80,175,'P'],[150,120,'T'],[320,170,'T'],[470,120,'T'],[520,190,'P'],[520,350,'T'],[400,400,'T'],[220,400,'T'],[80,360,'T']],F=1;
 var sg=$('v-sens'),sn=[];
 S.forEach(function(q,n){var g=mk('g',{},sg);var c=mk('circle',{cx:q[0],cy:q[1],r:14,fill:'var(--card)','stroke-width':2.5},g);
  var t=mk('text',{x:q[0],y:q[1]+5,'text-anchor':'middle',style:'font:800 14px Manrope,sans-serif'},g);t.textContent=q[2];sn.push({c:c,t:t,g:g})});
 var vring=mk('circle',{cx:S[F][0],cy:S[F][1],r:20,fill:'none','stroke-width':2.5,'stroke-dasharray':'5 4',opacity:0},sg);
 var xmark=mk('path',{d:'M'+(S[F][0]-7)+','+(S[F][1]-7)+' l14,14 m0,-14 l-14,14','stroke-width':3.5,'stroke-linecap':'round',opacity:0},sg);
 var flab=mk('text',{x:S[F][0],y:S[F][1]-26,'text-anchor':'middle',style:'font:800 13px Manrope,sans-serif'},sg);
 /* digital twin */
 var tw=$('v-twin'),TX=620,TY=96;
 var twb=mk('rect',{x:TX,y:TY,width:300,height:178,rx:12,fill:'var(--card)','stroke-width':2},tw);
 mk('text',{x:TX+18,y:TY+30,'class':'name',style:'font-size:18px'},tw).textContent='Цифрова модель контуру';
 ['компресор','теплообмінник','ЕРВ'].forEach(function(n,j){var y=TY+50+j*38;mk('rect',{x:TX+18,y:y,width:264,height:30,rx:7,fill:'var(--pan)',stroke:'var(--line)'},tw);
  mk('text',{x:TX+32,y:y+20,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},tw).textContent='модель: '+n});
 var dd=$('v-data'),dots=[];for(i=0;i<S.length;i++)dots.push(mk('circle',{r:3.5},dd));
 var out=mk('circle',{r:4.5},dd);
 /* chart */
 var ch=$('v-chart'),CX=620,CY=316,CW=300,CH=140;
 mk('rect',{x:CX,y:CY,width:CW,height:CH,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':1.5},ch);
 mk('text',{x:CX+14,y:CY+22,'class':'side',style:'font-size:14px'},ch).textContent='Показання датчика T';
 var real=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round'},ch),virt=mk('path',{fill:'none','stroke-width':3,'stroke-dasharray':'7 6','stroke-linecap':'round'},ch);
 var lg1=mk('text',{x:CX+14,y:CY+CH-12,'class':'side',style:'font-size:12.5px'},ch);lg1.textContent='— фізичний';
 var lg2=mk('text',{x:CX+110,y:CY+CH-12,'class':'side',style:'font-size:12.5px'},ch);lg2.textContent='- - віртуальний';
 var T1=4,TF=4.6,T2=7,T3=12,T4=18,t=0,nm=$('v-name'),st=$('v-stat'),rot=$('v-rot');
 function cx(tt){return CX+16+(CW-32)*tt/T4}function cy(tt){return CY+80-26*Math.sin(tt*.7)-10*Math.sin(tt*2.1)}
 var names={1:'Усі датчики в нормі',2:'Відмова датчика',3:'Створено віртуальний датчик',4:'Система працює далі'};
 function ph(){return t<T1?1:t<T2?2:t<T3?3:4}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=[0,0,T1,T2,T3][+this.getAttribute('data-k')]+.01});
 function render(){var p=ph(),j,failed=t>=TF,virtual=t>=T2+.6;
  for(j=0;j<parts.length;j++){var s=((j/parts.length)*L+t*120)%L,q=loop.getPointAtLength(s),c=tc(T(s));parts[j].setAttribute('cx',q.x.toFixed(1));parts[j].setAttribute('cy',q.y.toFixed(1));parts[j].setAttribute('fill',c);parts[j].setAttribute('opacity',1)}
  rot.setAttribute('transform','rotate('+((t*220)%360).toFixed(1)+' 80 270)');
  sn.forEach(function(o,n){var bad=n===F&&failed;o.c.setAttribute('stroke',bad?(virtual?C.warm:C.hot):C.brand);o.t.setAttribute('fill',bad?(virtual?C.warm:C.hot):C.brand);
   o.g.setAttribute('opacity',bad&&!virtual?.9:1);o.t.textContent=bad&&!virtual?'':S[n][2]});
  xmark.setAttribute('stroke',C.hot);xmark.setAttribute('opacity',failed&&!virtual?1:0);
  vring.setAttribute('stroke',C.warm);vring.setAttribute('opacity',virtual?1:0);vring.setAttribute('transform','rotate('+((t*40)%360).toFixed(1)+' '+S[F][0]+' '+S[F][1]+')');
  flab.textContent=failed?(virtual?'віртуальний':'відмова'):'';flab.setAttribute('fill',virtual?C.warm:C.hot);
  /* data to twin */
  for(j=0;j<S.length;j++){var u=((t*.7+j*.137)%1),x0=S[j][0],y0=S[j][1],x1=TX,y1=TY+90;
   dots[j].setAttribute('cx',(x0+(x1-x0)*u).toFixed(1));dots[j].setAttribute('cy',(y0+(y1-y0)*u).toFixed(1));dots[j].setAttribute('fill',C.brand);
   dots[j].setAttribute('opacity',j===F&&failed?0:(Math.min(1,u*5,(1-u)*5)*.75).toFixed(2))}
  var u2=(t*.7)%1;out.setAttribute('cx',(TX+(S[F][0]-TX)*u2).toFixed(1));out.setAttribute('cy',(TY+90+(S[F][1]-TY-90)*u2).toFixed(1));out.setAttribute('fill',C.warm);out.setAttribute('opacity',virtual?Math.min(1,u2*5,(1-u2)*5).toFixed(2):0);
  twb.setAttribute('stroke',p===3?C.warm:C.line);
  /* chart */
  var dr='',dv='',x;for(x=0;x<=Math.min(t,TF);x+=.1)dr+=(dr?'L':'M')+cx(x).toFixed(1)+','+cy(x).toFixed(1);
  if(t>T2+.6)for(x=T2+.6;x<=t;x+=.1)dv+=(dv?'L':'M')+cx(x).toFixed(1)+','+cy(x).toFixed(1);
  real.setAttribute('d',dr);real.setAttribute('stroke',C.cold);virt.setAttribute('d',dv);virt.setAttribute('stroke',C.warm);
  lg1.setAttribute('fill',C.cold);lg2.setAttribute('fill',C.warm);
  nm.textContent=names[p];nm.setAttribute('fill',C.ink);
  var day=Math.min(7,1+Math.floor((t-T3)/(T4-T3)*7));
  st.textContent=p===1?'всі показання в нормі':p===2?(failed?'датчик не дає показань':'…'):p===3?'значення розраховує модель':'резервна робота: доба '+day+' з 7';
  st.setAttribute('fill',p===2&&failed?C.hot:p===4?C.ok:C.mut);
  var lim=[0,T1,T2,T3,T4],a0=lim[p-1],a1b=lim[p];
  for(j=0;j<steps.length;j++){var on=+steps[j].getAttribute('data-k')===p;steps[j].setAttribute('aria-pressed',on?'true':'false');steps[j].style.setProperty('--p',on?Math.min(1,(t-a0)/(a1b-a0)).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T4)t=0;render()},render:render}
});
/* DC inverter */
var Ii=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-inv'),steps=pop.querySelectorAll('.astp'),i;
 var bg=$('i-bg'),fg=$('i-fg'),pp=$('i-pipes'),fl=$('i-flow'),ch=$('i-ch');
 /* outdoor unit */
 mk('rect',{x:40,y:130,width:180,height:250,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:130,y:118,'class':'name','text-anchor':'middle'},fg).textContent='ЗБ';
 mk('circle',{cx:130,cy:195,r:44,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M130,195 q14,-18 2,-40 q-14,10 -2,40',fill:'var(--mut)',transform:'rotate('+i*120+' 130 195)'},fan);
 mk('circle',{cx:130,cy:195,r:6,fill:'var(--card)',stroke:'var(--mut)','stroke-width':2},fg);
 mk('text',{x:130,y:258,'class':'side','text-anchor':'middle',style:'font-size:13px'},fg).textContent='DC‑вентилятор';
 var comps=[];[[90,'A'],[170,'B']].forEach(function(c){mk('circle',{cx:c[0],cy:310,r:28,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
  var r=mk('path',{d:'M'+c[0]+',288 V332 M'+(c[0]-22)+',310 H'+(c[0]+22),stroke:'var(--mut)','stroke-width':3,'stroke-linecap':'round'},fg);
  mk('text',{x:c[0],y:358,'class':'side','text-anchor':'middle',style:'font-size:13px'},fg).textContent='компр. '+c[1];comps.push({r:r,x:c[0]})});
 /* gauges under ODU */
 function gauge(y,lab){mk('text',{x:40,y:y,'class':'side',style:'font-size:13px'},fg).textContent=lab;mk('rect',{x:40,y:y+6,width:180,height:10,rx:5,fill:'var(--track)'},fg);return mk('rect',{x:40,y:y+6,height:10,rx:5},fg)}
 var gC=gauge(406,'частота компресорів'),gF=gauge(440,'оберти вентилятора');
 /* building */
 var BX=330,BY=120,RW=150,RH=150,rooms=[];
 mk('path',{d:'M'+(BX-10)+','+BY+' H'+(BX+2*RW+10),stroke:'var(--mut)','stroke-width':4},bg);
 for(i=0;i<4;i++){var cx=BX+(i%2)*RW,cy=BY+Math.floor(i/2)*RH;
  var r=mk('rect',{x:cx,y:cy,width:RW,height:RH,stroke:'var(--line)','stroke-width':2},bg);
  var iu=mk('rect',{x:cx+RW/2-34,y:cy+14,width:68,height:16,rx:4,fill:'var(--card)',stroke:'var(--line)','stroke-width':1.5},fg);
  var air=[];for(var j=0;j<6;j++)air.push(mk('circle',{r:2.6},fg));
  mk('text',{x:cx+12,y:cy+RH-34,'class':'side',style:'font-size:12.5px'},fg).textContent='навантаження';
  mk('rect',{x:cx+12,y:cy+RH-26,width:RW-24,height:8,rx:4,fill:'var(--track)'},fg);
  var lb=mk('rect',{x:cx+12,y:cy+RH-26,height:8,rx:4},fg);
  rooms.push({r:r,x:cx,y:cy,air:air,lb:lb,iu:iu,east:i%2===0,top:i<2})}
 var sun=mk('circle',{r:13},bg),rays=mk('circle',{r:20,fill:'none','stroke-width':2,'stroke-dasharray':'3 5'},bg);
 /* pipes ODU -> rooms */
 var paths=[];rooms.forEach(function(o,n){var y=o.y+22,d='M220,270 H300 V'+y+' H'+(o.x+o.r.getAttribute('width')/2-34);
  mk('path',{d:d,fill:'none',stroke:'var(--pipe)','stroke-width':6,'stroke-linejoin':'round','stroke-linecap':'round'},pp);
  var p=mk('path',{d:d,fill:'none'},pp),L=p.getTotalLength(),ds=[];for(var j=0;j<Math.ceil(L/40);j++)ds.push(mk('circle',{r:3.6},fl));paths.push({p:p,L:L,ds:ds,off:0})});
 /* charts */
 var CX=680,CW=250;
 function frame(y,h,t){mk('rect',{x:CX,y:y,width:CW,height:h,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':1.5},ch);mk('text',{x:CX+12,y:y+20,'class':'side',style:'font-size:13.5px'},ch).textContent=t}
 frame(120,170,'Температура в приміщенні');frame(306,170,'Потужність зовнішнього блока');
 var sp=mk('line',{x1:CX+12,x2:CX+CW-12,y1:205,y2:205,stroke:'var(--mut)','stroke-dasharray':'4 4','stroke-width':1.2},ch);
 
 var tOn=mk('path',{fill:'none','stroke-width':1.5,'stroke-dasharray':'4 4',opacity:.8},ch),tInv=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round'},ch);
 var cOn=mk('path',{fill:'none','stroke-width':1.5,'stroke-dasharray':'4 4',opacity:.7},ch),cInv=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round'},ch);
 var l1=mk('text',{x:CX+12,y:282,style:'font:700 12px Manrope,sans-serif'},ch),l2=mk('text',{x:CX+120,y:282,style:'font:700 12px Manrope,sans-serif'},ch);
 l1.textContent='— інвертор';l2.textContent='- - звичайний on/off';
 var T=18,t=0,tm=$('i-time'),st=$('i-stat'),angF=0,angC=0;
 function g(x,m,s){return Math.exp(-Math.pow((x-m)/s,2))}
 function load(o,d){return Math.min(1,.18+.5*g(d,o.east?.28:.74,.2)+.32*Math.sin(Math.PI*d)+(o.top?.06:0))}
 function tot(d){var s=0;rooms.forEach(function(o){s+=load(o,d)});return s/4}
 function ph(){var d=t/T;return d<1/3?1:d<2/3?2:3}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01});
 var last=0;
 function render(){var d=t/T,dt=Math.max(0,Math.min(.1,t-last));if(t<last)dt=0;last=t;var p=ph(),Lt=tot(d),j;
  var hh=8+12*d,hs=Math.floor(hh),ms=Math.floor((hh-hs)*60/10)*10;tm.textContent=('0'+hs).slice(-2)+':'+('0'+ms).slice(-2);tm.setAttribute('fill',C.ink);
  var sx=BX-10+(2*RW+20)*d,sy=92-26*Math.sin(Math.PI*d);sun.setAttribute('cx',sx);sun.setAttribute('cy',sy);sun.setAttribute('fill',C.warm);rays.setAttribute('cx',sx);rays.setAttribute('cy',sy);rays.setAttribute('stroke',C.warm);
  rooms.forEach(function(o,n){var l=load(o,d);o.r.setAttribute('fill',mix(hex(C.box),hex(C.warm),.08+.3*l));
   o.lb.setAttribute('width',((RW-24)*l).toFixed(1));o.lb.setAttribute('fill',mix(hex(C.cold),hex(C.hot),l));
   o.iu.setAttribute('stroke',C.brand);
   for(j=0;j<o.air.length;j++){var u=(t*(.4+.9*l)+j/o.air.length)%1,ax=o.x+RW/2-24+(j%3)*24+(j>2?12:0),ay=o.y+34+u*60;
    o.air[j].setAttribute('cx',ax);o.air[j].setAttribute('cy',ay.toFixed(1));o.air[j].setAttribute('fill',C.cold);o.air[j].setAttribute('opacity',(Math.min(1,(1-u)*3)*(.3+.7*l)).toFixed(2))}
   var P=paths[n];P.off+=dt*(40+150*l);for(j=0;j<P.ds.length;j++){var s=(P.off+j*40)%(P.ds.length*40);if(s>P.L){P.ds[j].setAttribute('opacity',0);continue}
    var q=P.p.getPointAtLength(s);P.ds[j].setAttribute('cx',q.x.toFixed(1));P.ds[j].setAttribute('cy',q.y.toFixed(1));P.ds[j].setAttribute('fill',C.cold);P.ds[j].setAttribute('opacity',.9)}});
  angF+=dt*(120+700*Lt);angC+=dt*(200+900*Lt);fan.setAttribute('transform','rotate('+(angF%360).toFixed(1)+' 130 195)');
  comps.forEach(function(c){c.r.setAttribute('transform','rotate('+(angC%360).toFixed(1)+' '+c.x+' 310)')});
  gC.setAttribute('width',(180*Lt).toFixed(1));gC.setAttribute('fill',mix(hex(C.cold),hex(C.hot),Lt));gF.setAttribute('width',(180*(.2+.8*Lt)).toFixed(1));gF.setAttribute('fill',C.brand);
  /* charts */
  var a='',b='',c2='',e='',x,k=0;for(x=0;x<=d;x+=.004){var X=(CX+14+(CW-28)*x).toFixed(1),Lx=tot(x),saw=(x*T/3)%1,on=saw<Lx;
   a+=(a?'L':'M')+X+','+(205+1.5*Math.sin(x*40)).toFixed(1);b+=(b?'L':'M')+X+','+(205-22+44*Math.abs(saw*2-1)).toFixed(1);
   c2+=(c2?'L':'M')+X+','+(460-120*Lx).toFixed(1);e+=(e?'L':'M')+X+','+(on?340:460)}
  tInv.setAttribute('d',a);tInv.setAttribute('stroke',C.brand);tOn.setAttribute('d',b);tOn.setAttribute('stroke',C.mut);
  cInv.setAttribute('d',c2);cInv.setAttribute('stroke',C.brand);cOn.setAttribute('d',e);cOn.setAttribute('stroke',C.mut);l1.setAttribute('fill',C.brand);l2.setAttribute('fill',C.mut);
  st.textContent=p===1?'мале навантаження, низька частота':p===2?'пік навантаження, висока частота':'навантаження спадає, частота знижується';st.setAttribute('fill',C.mut);
  for(j=0;j<steps.length;j++){var on2=+steps[j].getAttribute('data-k')===p;steps[j].setAttribute('aria-pressed',on2?'true':'false');steps[j].style.setProperty('--p',on2?Math.min(1,(d-(p-1)/3)*3).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* operating range */
var Rr=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-rng'),steps=pop.querySelectorAll('.astp'),i;
 var sc=$('r-scene'),sl=$('r-scale');
 /* house */
 mk('path',{d:'M90,250 L190,180 L290,250 V380 H90 Z',fill:'var(--card)',stroke:'var(--line)','stroke-width':2,'stroke-linejoin':'round'},sc);
 var win=mk('rect',{x:160,y:280,width:60,height:50,rx:4,'stroke-width':2,stroke:'var(--line)'},sc);
 mk('path',{d:'M190,280 V330 M160,305 H220',stroke:'var(--line)','stroke-width':2},sc);
 var room=mk('text',{x:190,y:366,'text-anchor':'middle',style:'font:700 13px Manrope,sans-serif'},sc);
 /* outdoor unit */
 mk('rect',{x:320,y:270,width:96,height:110,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},sc);
 mk('circle',{cx:368,cy:310,r:30,fill:'none',stroke:'var(--line)','stroke-width':2},sc);
 var fan=mk('g',{},sc);for(i=0;i<3;i++)mk('path',{d:'M368,310 q10,-13 1,-27 q-10,7 -1,27',fill:'var(--mut)',transform:'rotate('+i*120+' 368 310)'},fan);
 mk('text',{x:368,y:364,'class':'side','text-anchor':'middle',style:'font-size:13px;font-weight:700'},sc).textContent='ЗБ V8';
 var pipe='M320,330 H300 V300 H290';mk('path',{d:'M320,320 H290',stroke:'var(--pipe)','stroke-width':6,'stroke-linecap':'round'},sc);
 var pd=[];for(i=0;i<3;i++)pd.push(mk('circle',{r:3.5,cy:320},sc));
 mk('line',{x1:40,x2:440,y1:380,y2:380,stroke:'var(--line)','stroke-width':2},sc);
 /* weather */
 var snow=[];for(i=0;i<26;i++)snow.push(mk('circle',{r:2.4,fill:'#fff',stroke:'#9fb4c4','stroke-width':.8},sc));
 var sun=mk('circle',{cx:390,cy:120,r:24},sc),rays=mk('g',{},sc);for(i=0;i<8;i++)mk('line',{x1:390,y1:84,x2:390,y2:74,'stroke-width':3,'stroke-linecap':'round',transform:'rotate('+i*45+' 390 120)'},rays);
 var bigT=mk('text',{x:70,y:130,style:'font:800 44px Manrope,sans-serif'},sc);
 var mode=mk('g',{},sc),mr=mk('rect',{x:70,y:146,height:30,rx:15},mode),mt=mk('text',{x:84,y:166,style:'font:800 15px Manrope,sans-serif'},mode);
 /* scale */
 var X0=500,X1=920,TMIN=-40,TMAX=60;function X(T){return X0+(T-TMIN)/(TMAX-TMIN)*(X1-X0)}
 mk('text',{x:X0,y:96,'class':'name',style:'font-size:18px'},sl).textContent='Температура надворі';
 var mline=mk('line',{y1:120,y2:300,'stroke-width':2.5,opacity:.6},sl);
 function band(y,a,b,col,lab,rng){mk('rect',{x:X0,y:y,width:X1-X0,height:26,rx:13,fill:'var(--track)'},sl);
  var r=mk('rect',{x:X(a),y:y,width:X(b)-X(a),height:26,rx:13,fill:col},sl);
  mk('text',{x:X0,y:y-8,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},sl).textContent=lab;
  mk('text',{x:X1,y:y-8,'class':'side','text-anchor':'end',style:'font-size:14px'},sl).textContent=rng;return r}
 var bH=band(150,-30,30.5,'var(--warm)','Обігрів','−30…+30,5 °C'),bC=band(230,-16,55,'var(--cold)','Охолодження','−16…+55 °C');
 [-30,-16,0,30,55].forEach(function(T){mk('line',{x1:X(T),x2:X(T),y1:266,y2:276,stroke:'var(--mut)','stroke-width':1.5},sl);
  mk('text',{x:X(T),y:294,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent=(T>0?'+':T<0?'−':'')+Math.abs(T)});
 var both=mk('rect',{x:X(-16),y:310,width:X(30.5)-X(-16),height:6,rx:3},sl);
 mk('text',{x:(X(-16)+X(30.5))/2,y:336,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent='обидва режими';
 var mdot=mk('circle',{r:9,stroke:'#fff','stroke-width':3},sl),mlab=mk('text',{y:116,'text-anchor':'middle',style:'font:800 15px Manrope,sans-serif'},sl);
 var hOk=mk('text',{x:X0,y:390,style:'font:700 15px Manrope,sans-serif'},sl),cOk=mk('text',{x:X0,y:416,style:'font:700 15px Manrope,sans-serif'},sl);
 /* temperature profile */
 var K=[[0,10],[3.2,-30],[5.2,-30],[10,10],[13.2,55],[15.2,55],[20,10]],TT=20,t=0,st=$('r-stat'),ang=0,last=0;
 function temp(x){for(var j=1;j<K.length;j++)if(x<=K[j][0]){var u=(x-K[j-1][0])/(K[j][0]-K[j-1][0]);u=u*u*(3-2*u);return K[j-1][1]+(K[j][1]-K[j-1][1])*u}return 10}
 function ph(T){return T<=-20?1:T>=35?3:2}
 var jump={1:4.2,2:0.2,3:14.2};
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=jump[+this.getAttribute('data-k')];last=t});
 function fmt(T){var r=Math.round(T);return(r>0?'+':r<0?'−':'')+Math.abs(r)+' °C'}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var T=temp(t),p=ph(T),j;
  var u=(T+30)/85,c=tc(u);
  $('r-s1').setAttribute('stop-color',mix(hex(C.box),hex(T<10?C.cold:C.hot),Math.min(.45,Math.abs(T-10)/60)));$('r-s2').setAttribute('stop-color',C.box);
  bigT.textContent=fmt(T);bigT.setAttribute('fill',c);
  var heat=T<18;mr.setAttribute('fill',heat?C.warm:C.cold);mt.setAttribute('fill','#fff');mt.textContent=heat?'Обігрів працює':'Охолодження працює';mr.setAttribute('width',heat?150:190);
  win.setAttribute('fill',mix(hex(C.box),hex(heat?C.warm:C.cold),.35));room.setAttribute('fill',C.ink);room.textContent=heat?'тепло':'прохолодно';
  for(j=0;j<snow.length;j++){var su=((t*.18+j*.071)%1),sx=50+((j*53)%380)+8*Math.sin(t*2+j);snow[j].setAttribute('cx',sx.toFixed(1));snow[j].setAttribute('cy',(76+su*300).toFixed(1));
   snow[j].setAttribute('opacity',T<0?Math.min(1,-T/12)*Math.min(1,(1-su)*4):0)}
  var so=T>20?Math.min(1,(T-20)/20):0;sun.setAttribute('fill',C.warm);sun.setAttribute('opacity',so);rays.setAttribute('stroke',C.warm);rays.setAttribute('opacity',so);rays.setAttribute('transform','rotate('+(t*20%360).toFixed(1)+' 390 120)');
  ang+=dt*500;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 368 310)');
  for(j=0;j<pd.length;j++){var pu=((t*.9+j/3)%1);pd[j].setAttribute('cx',(320-30*pu).toFixed(1));pd[j].setAttribute('fill',heat?C.hot:C.cold)}
  var mx=X(T);mline.setAttribute('x1',mx);mline.setAttribute('x2',mx);mline.setAttribute('stroke',c);mdot.setAttribute('cx',mx);mdot.setAttribute('cy',300);mdot.setAttribute('fill',c);
  mlab.setAttribute('x',Math.max(X0+30,Math.min(X1-30,mx)));mlab.textContent=fmt(T);mlab.setAttribute('fill',c);
  var hon=T>=-30.5&&T<=30.5,con=T>=-16&&T<=55.5;
  bH.setAttribute('opacity',hon?1:.35);bC.setAttribute('opacity',con?1:.35);both.setAttribute('fill',C.ok);both.setAttribute('opacity',hon&&con?1:.3);
  hOk.textContent='Обігрів: '+(hon?'доступний ✓':'поза діапазоном');hOk.setAttribute('fill',hon?C.ok:C.mut);
  cOk.textContent='Охолодження: '+(con?'доступне ✓':'поза діапазоном');cOk.setAttribute('fill',con?C.ok:C.mut);
  st.textContent=p===1?'сильний мороз, обігрів працює':p===3?'сильна спека, охолодження працює':'міжсезоння';st.setAttribute('fill',C.mut);
  for(j=0;j<steps.length;j++){var on=+steps[j].getAttribute('data-k')===p;steps[j].setAttribute('aria-pressed',on?'true':'false');steps[j].style.setProperty('--p',on?1:0)}}
 return{tick:function(dt){t+=dt;if(t>=TT){t=0;last=0}render()},render:render}
});
/* cascade */
var Cc=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-cas'),steps=pop.querySelectorAll('.astp'),i,j;
 var fg=$('c-fg'),pp=$('c-pipes'),fl=$('c-flow'),st=$('c-stat');
 var MX=[40,185,330],MW=125,MY=88,MH=250,YC=400,RX=548;
 var names=['Ведучий','Ведений 1','Ведений 2'],M=[];
 /* trunk pipes */
 function pipe(d){mk('path',{d:d,fill:'none',stroke:'var(--pipe)','stroke-width':6,'stroke-linejoin':'round','stroke-linecap':'round'},pp);
  var p=mk('path',{d:d,fill:'none'},pp),L=p.getTotalLength(),ds=[];for(var k=0;k<Math.ceil(L/34);k++)ds.push(mk('circle',{r:3.6},fl));return{p:p,L:L,ds:ds,off:0}}
 MX.forEach(function(x,n){var cx=x+MW/2;
  var P=pipe('M'+cx+','+(MY+MH)+' V'+YC+' H'+RX);
  var g=mk('g',{},fg);
  var box=mk('rect',{x:x,y:MY,width:MW,height:MH,rx:10,fill:'var(--card)','stroke-width':2},g);
  var nm=mk('text',{x:cx,y:MY-30,'class':'name','text-anchor':'middle',style:'font-size:18px'},g);nm.textContent=names[n];
  mk('text',{x:cx,y:MY-10,'class':'side','text-anchor':'middle',style:'font-size:13px'},g).textContent='модуль '+(n+1)+', до 32 HP';
  mk('circle',{cx:cx,cy:MY+52,r:36,fill:'none',stroke:'var(--line)','stroke-width':2},g);
  var fan=mk('g',{},g);for(var k=0;k<3;k++)mk('path',{d:'M'+cx+','+(MY+52)+' q12,-15 2,-33 q-12,8 -2,33',fill:'var(--mut)',transform:'rotate('+k*120+' '+cx+' '+(MY+52)+')'},fan);
  mk('circle',{cx:cx,cy:MY+52,r:5,fill:'var(--card)',stroke:'var(--mut)','stroke-width':2},g);
  mk('circle',{cx:cx,cy:MY+130,r:24,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},g);
  var cr=mk('path',{d:'M'+cx+','+(MY+111)+' V'+(MY+149)+' M'+(cx-19)+','+(MY+130)+' H'+(cx+19),stroke:'var(--mut)','stroke-width':3,'stroke-linecap':'round'},g);
  var xm=mk('path',{d:'M'+(cx-16)+','+(MY+114)+' L'+(cx+16)+','+(MY+146)+' M'+(cx+16)+','+(MY+114)+' L'+(cx-16)+','+(MY+146),'stroke-width':4,'stroke-linecap':'round',opacity:0},g);
  mk('text',{x:x+12,y:MY+180,'class':'side',style:'font-size:12px'},g).textContent='частота';
  mk('rect',{x:x+12,y:MY+186,width:MW-24,height:8,rx:4,fill:'var(--track)'},g);var fq=mk('rect',{x:x+12,y:MY+186,height:8,rx:4},g);
  var chip=mk('rect',{x:x+14,y:MH+MY+14,width:MW-28,height:24,rx:12},g),ct=mk('text',{x:cx,y:MH+MY+31,'text-anchor':'middle',style:'font:700 13px Manrope,sans-serif'},g);
  mk('text',{x:x+12,y:MY+218,'class':'side',style:'font-size:12px'},g).textContent='напрацювання';
  mk('rect',{x:x+12,y:MY+224,width:MW-24,height:8,rx:4,fill:'var(--track)'},g);var hb=mk('rect',{x:x+12,y:MY+224,height:8,rx:4},g);
  M.push({x:x,cx:cx,box:box,fan:fan,cr:cr,xm:xm,fq:fq,chip:chip,ct:ct,hb:hb,P:P,ang:0,angC:0,h:0,lv:0})});
 /* outdoor branch kits */
 [MX[1]+MW/2,MX[2]+MW/2].forEach(function(x){mk('path',{d:'M'+(x-9)+','+(YC-9)+' L'+(x+9)+','+YC+' L'+(x-9)+','+(YC+9)+'Z',fill:'var(--card)',stroke:'var(--ink)','stroke-width':2,'stroke-linejoin':'round'},fg)});
 mk('text',{x:MX[2]+MW/2+16,y:YC+30,'class':'side',style:'font-size:13px'},fg).textContent='розгалужувач ЗБ';
 /* building */
 var BX=580,BY=88,RW=113,RH=130,rooms=[];
 mk('path',{d:'M'+(BX-8)+','+BY+' H'+(BX+3*RW+8),stroke:'var(--mut)','stroke-width':4},fg);
 for(i=0;i<6;i++){var rx=BX+(i%3)*RW,ry=BY+Math.floor(i/3)*RH;
  var r=mk('rect',{x:rx,y:ry,width:RW,height:RH,stroke:'var(--line)','stroke-width':2},pp);
  var iu=mk('rect',{x:rx+RW/2-28,y:ry+14,width:56,height:14,rx:4,fill:'var(--card)','stroke-width':1.5},fg);
  var air=[];for(j=0;j<5;j++)air.push(mk('circle',{r:2.5},fg));
  var P=pipe('M'+RX+','+YC+' V'+(ry+21)+' H'+(rx+RW/2-28));
  rooms.push({r:r,x:rx,y:ry,iu:iu,air:air,P:P})}
 mk('text',{x:BX,y:BY+2*RH+28,'class':'side',style:'font-size:13px'},fg).textContent='навантаження будівлі';
 mk('rect',{x:BX,y:BY+2*RH+36,width:3*RW,height:10,rx:5,fill:'var(--track)'},fg);var lb=mk('rect',{x:BX,y:BY+2*RH+36,height:10,rx:5},fg);
 mk('text',{x:BX,y:BY+2*RH+70,'class':'side',style:'font-size:13px'},fg).textContent='потужність модулів у роботі';
 var seg=[];for(i=0;i<3;i++)seg.push(mk('rect',{x:BX+i*(RW+1),y:BY+2*RH+78,width:RW-3,height:10,rx:5},fg));
 var T=24,t=0,last=0,H0=[.62,.5,.38];
 function ph(){return Math.min(4,1+Math.floor(t/(T/4)))}
 function lev(n,p,u){/* target on-level of module n */
  if(p===1)return n===0?1:0;
  if(p===2)return n===0?(u<.35?1:0):n===2?(u<.35?0:1):0;
  if(p===3)return n===2?1:(u*6>(n===0?.4:1.4)?1:0);
  return n===1?0:1}
 function load(p,u){return p===1?.28:p===2?.3:p===3?.35+.6*Math.min(1,u*2):.6}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/4+.01;last=t});
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/4)/(T/4),Ld=load(p,u),k,on=0;
  M.forEach(function(m,n){var tg=lev(n,p,u);m.lv+=(tg-m.lv)*Math.min(1,dt*4);if(t<.05)m.lv=tg;if(m.lv>.5)on++});
  var fail=p===4&&u>.12;
  M.forEach(function(m,n){var a=m.lv,f=Math.min(1,Ld*3/Math.max(1,on)),bad=fail&&n===1;
   m.box.setAttribute('stroke',bad?C.hot:a>.5?C.brand:C.line);m.box.setAttribute('stroke-width',a>.5||bad?2.5:1.5);
   m.ang+=dt*a*(150+600*f);m.angC+=dt*a*(200+900*f);
   m.fan.setAttribute('transform','rotate('+(m.ang%360).toFixed(1)+' '+m.cx+' '+(MY+52)+')');m.fan.setAttribute('opacity',(.35+.65*a).toFixed(2));
   m.cr.setAttribute('transform','rotate('+(m.angC%360).toFixed(1)+' '+m.cx+' '+(MY+130)+')');m.cr.setAttribute('opacity',bad?.25:1);
   m.xm.setAttribute('opacity',bad?1:0);m.xm.setAttribute('stroke',C.hot);
   m.fq.setAttribute('width',((MW-24)*a*f).toFixed(1));m.fq.setAttribute('fill',mix(hex(C.cold),hex(C.hot),f));
   var lab=bad?'аварія':a>.5?'працює':'очікує';
   m.chip.setAttribute('fill',bad?C.hot:a>.5?C.brand:C.track);m.ct.style.fill=bad||a>.5?'var(--on)':'var(--mut)';m.ct.textContent=lab;
   if(t<.05)m.h=H0[n];m.h=Math.min(1,m.h+dt*a*.012);m.hb.setAttribute('width',((MW-24)*m.h).toFixed(1));m.hb.setAttribute('fill',C.warm);
   var P=m.P;P.off+=dt*a*(60+120*f);for(k=0;k<P.ds.length;k++){var s=(P.off+k*34)%(P.ds.length*34);
    if(s>P.L||a<.05){P.ds[k].setAttribute('opacity',0);continue}var q=P.p.getPointAtLength(s);
    P.ds[k].setAttribute('cx',q.x.toFixed(1));P.ds[k].setAttribute('cy',q.y.toFixed(1));P.ds[k].setAttribute('fill',C.cold);P.ds[k].setAttribute('opacity',(.9*a).toFixed(2))}
   seg[n].setAttribute('fill',bad?C.hot:a>.5?C.brand:C.track);seg[n].setAttribute('opacity',bad?.5:1)});
  var cap=on/3;
  rooms.forEach(function(o){o.r.setAttribute('fill',mix(hex(C.box),hex(C.cold),.06+.16*Math.min(Ld,cap)));o.iu.setAttribute('stroke',C.brand);
   for(k=0;k<o.air.length;k++){var w=(t*(.4+.9*Ld)+k/o.air.length)%1;o.air[k].setAttribute('cx',(o.x+RW/2-22+(k%3)*22+(k>2?11:0)).toFixed(1));o.air[k].setAttribute('cy',(o.y+34+w*60).toFixed(1));
    o.air[k].setAttribute('fill',C.cold);o.air[k].setAttribute('opacity',(Math.min(1,(1-w)*3)*(.3+.7*Ld)).toFixed(2))}
   var P=o.P;P.off+=dt*(40+140*Ld);for(k=0;k<P.ds.length;k++){var s=(P.off+k*34)%(P.ds.length*34);if(s>P.L){P.ds[k].setAttribute('opacity',0);continue}
    var q=P.p.getPointAtLength(s);P.ds[k].setAttribute('cx',q.x.toFixed(1));P.ds[k].setAttribute('cy',q.y.toFixed(1));P.ds[k].setAttribute('fill',C.cold);P.ds[k].setAttribute('opacity',.9)}});
  lb.setAttribute('width',(3*RW*Ld).toFixed(1));lb.setAttribute('fill',mix(hex(C.cold),hex(C.hot),Ld));
  st.textContent=p===1?'працює 1 модуль, 2 чекають':p===2?(u<.35?'модуль 1 відпрацював свою чергу':'черга: модуль 3, менше напрацювання'):p===3?'у роботі '+on+' з 3, частоту ділить ведучий':(fail?'резервування ЗБ: працюють 2 з 3 модулів':'модуль 2 сигналізує про несправність');
  st.setAttribute('fill',p===4&&fail?C.hot:C.mut);
  for(k=0;k<steps.length;k++){var o2=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o2?'true':'false');steps[k].style.setProperty('--p',o2?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* long piping */
function PipeEng(c){
 var $=function(i){return document.getElementById(i)},pop=$('pop-'+c.id),steps=pop.querySelectorAll('.astp'),i,j,k;
 var q0=c.pre,bg=$(q0+'bg'),pp=$(q0+'pipes'),hl=$(q0+'hl'),fl=$(q0+'flow'),fg=$(q0+'fg'),dm=$(q0+'dim'),pn=$(q0+'panel'),st=$(q0+'stat');
 var BX=430,BW=470,TOP=96,FH=50,NF=7,RX=490,XE=880,IUX=[590,700,810];
 function yf(n){return TOP+FH*n+30}
 /* building */
 mk('path',{d:'M'+(BX-8)+','+TOP+' H'+(BX+BW+8),stroke:'var(--mut)','stroke-width':4},bg);
 for(i=0;i<NF;i++)mk('rect',{x:BX,y:TOP+FH*i,width:BW,height:FH,fill:'var(--box)',stroke:'var(--line)','stroke-width':1.5},bg);
 mk('path',{d:'M'+(BX-30)+','+(TOP+FH*NF)+' H'+(BX+BW+30),stroke:'var(--mut)','stroke-width':2},bg);
 /* ODU on the roof */
 mk('rect',{x:452,y:34,width:76,height:58,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('circle',{cx:490,cy:63,r:20,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M490,63 q8,-10 1,-18 q-8,5 -1,18',fill:'var(--mut)',transform:'rotate('+i*120+' 490 63)'},fan);
 mk('text',{x:540,y:58,'class':'name',style:'font-size:17px'},fg).textContent=c.name;
 mk('text',{x:540,y:78,'class':'side',style:'font-size:13px'},fg).textContent='на даху';
 /* pipe network: one path per floor from the ODU */
 var paths=[],refs=[];
 mk('path',{d:'M'+RX+',92 V'+yf(NF-1),fill:'none',stroke:'var(--pipe)','stroke-width':7,'stroke-linecap':'round'},pp);
 for(i=0;i<NF;i++){var y=yf(i);
  mk('path',{d:'M'+RX+','+y+' H'+XE,fill:'none',stroke:'var(--pipe)','stroke-width':5,'stroke-linecap':'round'},pp);
  IUX.forEach(function(x){mk('rect',{x:x-26,y:y-17,width:52,height:12,rx:3,fill:'var(--card)',stroke:'var(--brand)','stroke-width':1.5},fg);mk('path',{d:'M'+x+','+(y-5)+' V'+y,stroke:'var(--pipe)','stroke-width':3},pp)});
  refs.push(mk('path',{d:'M'+(RX-7)+','+(y-7)+' L'+(RX+7)+','+y+' L'+(RX-7)+','+(y+7)+'Z',fill:'var(--card)',stroke:'var(--ink)','stroke-width':1.8,'stroke-linejoin':'round',transform:'rotate(90 '+RX+' '+y+')'},fg));
  var p=mk('path',{d:'M'+RX+',92 V'+y+' H'+(IUX[2]),fill:'none'},pp),L=p.getTotalLength(),ds=[];for(j=0;j<Math.ceil(L/36);j++)ds.push(mk('circle',{r:3.4},fl));
  paths.push({p:p,L:L,ds:ds,off:i*11})}
 /* highlight layers */
 var draw=[];for(i=0;i<NF;i++)draw.push(mk('path',{d:(i===0?'M'+RX+',92 V'+yf(NF-1)+' M':'M')+RX+','+yf(i)+' H'+XE,fill:'none','stroke-width':4,'stroke-linecap':'round'},hl));
 var far=mk('path',{d:'M'+RX+',92 V'+yf(NF-1)+' H'+IUX[2],fill:'none','stroke-width':5,'stroke-linecap':'round','stroke-linejoin':'round'},hl),FL=far.getTotalLength();
 var fr=mk('path',{d:'M'+RX+','+yf(0)+' V'+yf(NF-1)+' H'+IUX[2],fill:'none','stroke-width':5,'stroke-linecap':'round','stroke-linejoin':'round'},hl),RL=fr.getTotalLength();
 var bead=mk('circle',{r:7},hl),ring=mk('circle',{cx:RX,cy:yf(0),fill:'none','stroke-width':2.5},hl);
 var farIU=mk('rect',{x:IUX[2]-30,y:yf(NF-1)-21,width:60,height:20,rx:5,fill:'none','stroke-width':2.5},hl);
 /* dimensions */
 function dim(x,y1,y2){var g=mk('g',{},dm);var l=mk('path',{fill:'none','stroke-width':2},g),a=mk('path',{'stroke-width':2,fill:'none','stroke-linecap':'round'},g);return{g:g,l:l,a:a,x:x,y1:y1,y2:y2}}
 var dH=dim(408,63,yf(NF-1)-11),dI=dim(915,yf(1)-11,yf(NF-1)-11);
 var tH=mk('text',{x:400,y:(63+yf(NF-1))/2,'text-anchor':'end',style:'font:800 20px Manrope,sans-serif'},dm),tI=mk('text',{x:922,y:(yf(1)+yf(NF-1))/2-8,'text-anchor':'start',style:'font:800 18px Manrope,sans-serif'},dm);
 tH.textContent=c.h+' м';tI.textContent=c.ii+' м';
 var gH=[mk('path',{'stroke-width':1.2,'stroke-dasharray':'3 4',fill:'none'},dm),mk('path',{'stroke-width':1.2,'stroke-dasharray':'3 4',fill:'none'},dm)];
 /* metric panel */
 var rows=[['Загальна довжина труб',function(g){return Math.round(c.tot*g)+' м'}],['До найдальшого блока',function(g){return Math.round(c.far*g)+' м (екв. '+Math.round(c.eq*g)+')'}],['Від 1-го рефнета',function(g){return Math.round(c.ref*g)+' м (до '+Math.round(c.refMax*g)+')'}],['Перепад ЗБ і ВБ',function(g){return Math.round(c.h*g)+' м'}],['Перепад між ВБ',function(g){return Math.round(c.ii*g)+' м'}]],R=[];
 rows.forEach(function(r,n){var y=104+n*68;var lb=mk('text',{x:40,y:y,style:'font:700 14px Manrope,sans-serif'},pn);lb.textContent=r[0];
  var v=mk('text',{x:330,y:y,'text-anchor':'end',style:'font:800 15px Manrope,sans-serif'},pn);
  mk('rect',{x:40,y:y+10,width:290,height:9,rx:4.5,fill:'var(--track)'},pn);var b=mk('rect',{x:40,y:y+10,height:9,rx:4.5},pn);R.push({lb:lb,v:v,b:b,fmt:r[1]})});
  var T=24,t=0,last=0,ang=0;
 function ph(){return Math.min(4,1+Math.floor(t/(T/4)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/4+.01;last=t});
 function ease(x){x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/4)/(T/4),e=ease(u/.7);
  ang+=dt*400;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 490 63)');
  /* step 1: draw all pipes */
  draw.forEach(function(d,n){var L=d.getTotalLength();d.setAttribute('stroke',C.brand);d.setAttribute('stroke-dasharray',L);d.setAttribute('stroke-dashoffset',p===1?(L*(1-e)).toFixed(1):0);d.setAttribute('opacity',p===1?1:0)});
  far.setAttribute('stroke',C.warm);far.setAttribute('stroke-dasharray',FL);far.setAttribute('stroke-dashoffset',p===2?(FL*(1-e)).toFixed(1):0);far.setAttribute('opacity',p===2?1:0);
  fr.setAttribute('stroke',C.warm);fr.setAttribute('stroke-dasharray',RL);fr.setAttribute('stroke-dashoffset',p===3?(RL*(1-e)).toFixed(1):0);fr.setAttribute('opacity',p===3?1:0);
  var bp=p===2?far.getPointAtLength(FL*e):p===3?fr.getPointAtLength(RL*e):null;
  bead.setAttribute('opacity',bp?1:0);if(bp){bead.setAttribute('cx',bp.x.toFixed(1));bead.setAttribute('cy',bp.y.toFixed(1));bead.setAttribute('fill',C.warm)}
  var pr=(t*1.2)%1;ring.setAttribute('r',(8+14*pr).toFixed(1));ring.setAttribute('stroke',C.warm);ring.setAttribute('opacity',p===3?(1-pr).toFixed(2):0);
  farIU.setAttribute('stroke',C.warm);farIU.setAttribute('opacity',(p===2||p===3)&&e>.98?1:0);
  /* step 4: dimensions */
  [dH,dI].forEach(function(d,n){var g=p===4?ease((u-(n?.35:0))/.4):0,y2=d.y1+(d.y2-d.y1)*g;
   d.l.setAttribute('d','M'+d.x+','+d.y1+' V'+y2.toFixed(1));d.l.setAttribute('stroke',C.hot);
   d.a.setAttribute('d','M'+(d.x-6)+','+(d.y1+7)+' L'+d.x+','+d.y1+' L'+(d.x+6)+','+(d.y1+7)+(g>.98?' M'+(d.x-6)+','+(d.y2-7)+' L'+d.x+','+d.y2+' L'+(d.x+6)+','+(d.y2-7):''));d.a.setAttribute('stroke',C.hot);
   d.g.setAttribute('opacity',p===4?1:0)});
  tH.setAttribute('fill',C.hot);tI.setAttribute('fill',C.hot);tH.setAttribute('opacity',p===4&&u>.3?1:0);tI.setAttribute('opacity',p===4&&u>.65?1:0);
  gH[0].setAttribute('d','M'+(dH.x-6)+',63 H452 M'+(dH.x-6)+','+dH.y2+' H'+(IUX[0]-26));gH[1].setAttribute('d','M'+(IUX[2]+26)+','+dI.y1+' H'+(dI.x+6)+' M'+(IUX[2]+26)+','+dI.y2+' H'+(dI.x+6));
  gH.forEach(function(g){g.setAttribute('stroke',C.mut);g.setAttribute('opacity',p===4?.8:0)});
  /* flow */
  paths.forEach(function(P){P.off+=dt*70;for(j=0;j<P.ds.length;j++){var s=(P.off+j*36)%(P.ds.length*36);if(s>P.L||(p===1&&e<.98)){P.ds[j].setAttribute('opacity',0);continue}
   var q=P.p.getPointAtLength(s);P.ds[j].setAttribute('cx',q.x.toFixed(1));P.ds[j].setAttribute('cy',q.y.toFixed(1));P.ds[j].setAttribute('fill',C.cold);P.ds[j].setAttribute('opacity',p===1?.9:.45)}});
  /* panel */
  var act=p===1?[0]:p===2?[1]:p===3?[2]:[3,4];
  R.forEach(function(r,n){var on=act.indexOf(n)>=0,g=on?(n===4?ease((u-.35)/.4):n===3?ease(u/.4):e):(n<act[0]||p===4&&n<3?1:0);
   g=Math.max(0,Math.min(1,g));r.b.setAttribute('width',(290*g).toFixed(1));r.v.textContent=r.fmt(on?g:1);r.b.setAttribute('fill',on?(p===4?C.hot:p===1?C.brand:C.warm):C.mut);r.b.setAttribute('opacity',on?1:.35);
   r.lb.setAttribute('fill',on?C.ink:C.mut);r.v.setAttribute('fill',on?(p===4?C.hot:p===1?C.brand:C.warm):C.mut)});
  st.textContent=p===1?'траса прокладається: '+Math.round(c.tot*e)+' м з '+c.tot:p===2?'шлях до найдальшого блока':p===3?'від першого розгалужувача':'перепади висот у межах норми';st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o2=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o2?'true':'false');steps[k].style.setProperty('--p',o2?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
}
var Pp=lazy(function(){return PipeEng({id:'pipe',pre:'p-',name:'ЗБ V8 PRO',tot:1100,far:220,eq:260,ref:40,refMax:120,h:110,ii:40})});
var Pe=document.getElementById('pop-pipeef')?lazy(function(){return PipeEng({id:'pipeef',pre:'pe-',name:'ЗБ EasyFit V8',tot:560,far:150,eq:175,ref:40,refMax:90,h:50,ii:30})}):null;
/* combination ratio */
var Kk=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-cr'),steps=pop.querySelectorAll('.astp'),i,j;
 var bg=$('k-bg'),pp=$('k-pipes'),fl=$('k-flow'),fg=$('k-fg'),pn=$('k-panel'),st=$('k-stat'),tm=$('k-time');
 /* ODU */
 mk('rect',{x:40,y:150,width:130,height:200,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:105,y:116,'class':'name','text-anchor':'middle',style:'font-size:18px'},fg).textContent='ЗБ 20 HP';
 mk('text',{x:105,y:136,'class':'side','text-anchor':'middle',style:'font-size:13px'},fg).textContent='індекс 560';
 mk('circle',{cx:105,cy:205,r:36,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M105,205 q12,-15 2,-33 q-12,8 -2,33',fill:'var(--mut)',transform:'rotate('+i*120+' 105 205)'},fan);
 mk('circle',{cx:105,cy:205,r:5,fill:'var(--card)',stroke:'var(--mut)','stroke-width':2},fg);
 mk('text',{x:52,y:290,'class':'side',style:'font-size:12px'},fg).textContent='потужність у роботі';
 mk('rect',{x:52,y:298,width:106,height:9,rx:4.5,fill:'var(--track)'},fg);var og=mk('rect',{x:52,y:298,height:9,rx:4.5},fg);
 var ov=mk('text',{x:105,y:332,'text-anchor':'middle',style:'font:800 16px Manrope,sans-serif'},fg);
 /* building 2 x 4 */
 var BX=250,BY=100,RW=100,RH=150,rooms=[];
 mk('path',{d:'M'+(BX-8)+','+BY+' H'+(BX+4*RW+8),stroke:'var(--mut)','stroke-width':4},bg);
 var peaks=[.15,.3,.55,.8,.2,.45,.7,.9],names=['схід','схід','південь','захід','схід','офіс','південь','захід'];
 for(i=0;i<8;i++){var rx=BX+(i%4)*RW,ry=BY+Math.floor(i/4)*RH;
  var r=mk('rect',{x:rx,y:ry,width:RW,height:RH,stroke:'var(--line)','stroke-width':2},bg);
  var iu=mk('g',{},fg);mk('rect',{x:rx+RW/2-28,y:ry+14,width:56,height:14,rx:4,fill:'var(--card)',stroke:'var(--brand)','stroke-width':1.5},iu);
  mk('text',{x:rx+RW/2,y:ry+46,'text-anchor':'middle','class':'side',style:'font-size:12px'},iu).textContent='140';
  var air=[];for(j=0;j<4;j++)air.push(mk('circle',{r:2.4},fg));
  mk('text',{x:rx+10,y:ry+RH-30,'class':'side',style:'font-size:11.5px'},fg).textContent=names[i];
  mk('rect',{x:rx+10,y:ry+RH-22,width:RW-20,height:7,rx:3.5,fill:'var(--track)'},fg);var lb=mk('rect',{x:rx+10,y:ry+RH-22,height:7,rx:3.5},fg);
  var d='M170,250 H215 V'+(ry+21)+' H'+(rx+RW/2-28);
  var pl=mk('path',{d:d,fill:'none',stroke:'var(--pipe)','stroke-width':4,'stroke-linejoin':'round','stroke-linecap':'round'},pp);
  var p=mk('path',{d:d,fill:'none'},pp),L=p.getTotalLength(),ds=[];for(j=0;j<Math.ceil(L/34);j++)ds.push(mk('circle',{r:3.2},fl));
  rooms.push({r:r,iu:iu,air:air,lb:lb,pl:pl,p:p,L:L,ds:ds,off:0,x:rx,y:ry,pk:peaks[i],use:i!==5||true})}
 /* panel: ratio gauge */
 var PX=690,PW=230;
 mk('text',{x:PX,y:112,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},pn).textContent='Коефіцієнт комбінації';
 var big=mk('text',{x:PX,y:150,style:'font:800 30px Manrope,sans-serif'},pn);
 function gx(r){return PX+PW*r/2}
 mk('rect',{x:PX,y:164,width:PW,height:12,rx:6,fill:'var(--track)'},pn);
 var zs=mk('rect',{x:gx(.5),y:164,width:gx(1.3)-gx(.5),height:12,opacity:.25},pn),zo=mk('rect',{x:gx(1.3),y:164,width:gx(2)-gx(1.3),height:12,opacity:.2},pn);
 var gv=mk('rect',{x:PX,y:164,height:12,rx:6},pn);
 [[0,'0'],[.5,'50'],[1,'100'],[1.3,'130'],[2,'200 %']].forEach(function(q){mk('path',{d:'M'+gx(q[0])+',180 v6',stroke:'var(--mut)','stroke-width':1.5},pn);
  mk('text',{x:gx(q[0]),y:200,'text-anchor':q[0]===2?'end':'middle','class':'side',style:'font-size:12px'},pn).textContent=q[1]});
 /* panel: day chart */
 var CY=238,CH=118;
 mk('rect',{x:PX,y:CY,width:PW,height:CH,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':1.5},pn);
 mk('text',{x:PX,y:CY-8,'class':'side',style:'font-size:12.5px'},pn).textContent='навантаження за день';
 function cy(v){return CY+CH-12-(CH-36)*v/2}
 var lInst=mk('path',{d:'M'+(PX+10)+','+cy(2)+' H'+(PX+PW-10),'stroke-width':1.5,'stroke-dasharray':'2 4',fill:'none'},pn);
 var lOdu=mk('path',{d:'M'+(PX+10)+','+cy(1)+' H'+(PX+PW-10),'stroke-width':1.5,'stroke-dasharray':'6 4',fill:'none'},pn);
 var tInst=mk('text',{x:PX+PW-12,y:cy(2)-4,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},pn);tInst.textContent='під’єднано 200 %';
 var tOdu=mk('text',{x:PX+PW-12,y:cy(1)-4,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},pn);tOdu.textContent='зовнішній блок 100 %';
 var dem=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round','stroke-linejoin':'round'},pn);
 /* panel: conditions */
 var conds=['один зовнішній блок, не каскад','ВБ з теплообмінником ø5 мм','до 40 м від першого рефнета','опція на замовлення'],CL=[];
 conds.forEach(function(c,n){var y=384+n*23;var b=mk('circle',{cx:PX+8,cy:y-5,r:8},pn),k=mk('path',{d:'M'+(PX+4)+','+(y-5)+' l3,3 l5,-6','stroke-width':2,fill:'none','stroke-linecap':'round'},pn);
  var tx2=mk('text',{x:PX+24,y:y,style:'font:600 13px Manrope,sans-serif'},pn);tx2.textContent=c;CL.push({b:b,k:k,t:tx2})});
 function g(x,m,s){return Math.exp(-Math.pow((x-m)/s,2))}
 function load(o,d){return .12+.7*g(d,o.pk,.16)}
 var MX=0;for(var x=0;x<=1;x+=.01){var s0=0;rooms.forEach(function(o){s0+=load(o,x)});MX=Math.max(MX,s0/4)}var KS=.93/MX;
 function demand(d){var s=0;rooms.forEach(function(o){s+=load(o,d)});return s/4*KS}
 var T=24,t=0,last=0,ang=0;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function ease(x){x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var n=p===1?Math.min(8,Math.floor(u/.7*8+1e-6)+(u>0?1:0)):8;if(p===1&&u<.02)n=0;var e=p===1?Math.min(1,u/.75):1;
  var ratio=p===1?Math.min(2,n*.25):2;
  var d=p===2?u:p===3?.55:.5,Dm=p===1?Math.min(n*.25*.45,.9):demand(d);
  /* time */
  var hh=8+12*d,hs=Math.floor(hh),ms=Math.floor((hh-hs)*6)*10;tm.textContent=p===2?('0'+hs).slice(-2)+':'+('0'+ms).slice(-2):'';tm.setAttribute('fill',C.ink);
  rooms.forEach(function(o,m){var on=m<n,l=on?(p===1?.45:load(o,d)*KS):0;
   o.iu.setAttribute('opacity',on?1:.15);o.pl.setAttribute('opacity',on?1:.25);
   o.r.setAttribute('fill',on?mix(hex(C.box),hex(C.cold),.05+.22*l):C.box);
   o.lb.setAttribute('width',((RW-20)*Math.min(1,l)).toFixed(1));o.lb.setAttribute('fill',mix(hex(C.cold),hex(C.hot),Math.min(1,l)));
   for(k=0;k<o.air.length;k++){var w=(t*(.4+.9*l)+(k%2)*.5)%1;o.air[k].setAttribute('cx',(o.x+RW/2-18+k*12).toFixed(1));o.air[k].setAttribute('cy',(o.y+56+w*44).toFixed(1));
    o.air[k].setAttribute('fill',C.cold);o.air[k].setAttribute('opacity',on?(Math.min(1,(1-w)*3)*(.2+.8*l)).toFixed(2):0)}
   o.off+=dt*(30+140*l);for(k=0;k<o.ds.length;k++){var s=(o.off+k*34)%(o.ds.length*34);if(!on||s>o.L||l<.05){o.ds[k].setAttribute('opacity',0);continue}
    var q=o.p.getPointAtLength(s);o.ds[k].setAttribute('cx',q.x.toFixed(1));o.ds[k].setAttribute('cy',q.y.toFixed(1));o.ds[k].setAttribute('fill',C.cold);o.ds[k].setAttribute('opacity',(.3+.6*l).toFixed(2))}});
  ang+=dt*(100+600*Dm);fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 105 205)');
  og.setAttribute('width',(106*Math.min(1,Dm)).toFixed(1));og.setAttribute('fill',mix(hex(C.cold),hex(C.hot),Dm));ov.textContent=Math.round(Dm*100)+' %';ov.setAttribute('fill',C.ink);
  big.textContent=Math.round(ratio*100)+' %';big.setAttribute('fill',ratio>1.3?C.warm:C.brand);
  zs.setAttribute('fill',C.brand);zo.setAttribute('fill',C.warm);gv.setAttribute('width',(PW*ratio/2).toFixed(1));gv.setAttribute('fill',ratio>1.3?C.warm:C.brand);
  lInst.setAttribute('stroke',C.mut);lOdu.setAttribute('stroke',C.ink);tInst.setAttribute('fill',C.mut);tOdu.setAttribute('fill',C.ink);
  var a='',dd=p===1?0:p===2?u:1;for(var x2=0;x2<=dd+1e-9;x2+=.01){a+=(a?'L':'M')+(PX+10+(PW-20)*x2).toFixed(1)+','+cy(demand(x2)).toFixed(1)}
  dem.setAttribute('d',p===1?'':a);dem.setAttribute('stroke',C.brand);
  CL.forEach(function(c,m){var on=p===3&&u>.1+m*.18;c.b.setAttribute('fill',on?C.ok:C.track);c.k.setAttribute('stroke',on?'#fff':'none');c.t.setAttribute('fill',on?C.ink:C.mut)});
  st.textContent=p===1?'під’єднано '+n+' з 8 блоків, індекс '+n*140+' з 560':p===2?'у роботі '+Math.round(Dm*100)+' % потужності зовнішнього блока':'200 % лише за цих умов, інакше до 130 %';
  st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o2=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o2?'true':'false');steps[k].style.setProperty('--p',o2?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* external static pressure */
var Ss=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-esp'),steps=pop.querySelectorAll('.astp'),i,j;
 var bg=$('s-bg'),fl=$('s-flow'),fg=$('s-fg'),pn=$('s-panel'),st=$('s-stat');
 var WX=860,RY=100,FY=320;
 /* building */
 mk('rect',{x:370,y:RY,width:WX-370,height:FY-RY,fill:'var(--box)',stroke:'var(--line)','stroke-width':2},bg);
 mk('rect',{x:370,y:FY,width:WX-370,height:110,fill:'var(--box)',stroke:'var(--line)','stroke-width':1.5,opacity:.6},bg);
 mk('path',{d:'M362,'+RY+' H'+(WX+8),stroke:'var(--mut)','stroke-width':5},bg);
 mk('path',{d:'M'+WX+','+RY+' V430',stroke:'var(--mut)','stroke-width':6},bg);
 mk('path',{d:'M340,430 H950',stroke:'var(--mut)','stroke-width':2},bg);
 mk('text',{x:386,y:RY+26,'class':'side',style:'font-size:14px'},bg).textContent='техприміщення';
 /* louvres */
 function louvre(y1,y2){mk('rect',{x:WX-4,y:y1,width:8,height:y2-y1,fill:'var(--card)'},fg);for(var y=y1+4;y<y2;y+=8)mk('path',{d:'M'+(WX-6)+','+y+' l12,5',stroke:'var(--ink)','stroke-width':1.6},fg)}
 louvre(128,172);louvre(236,292);
 mk('text',{x:WX+14,y:120,'class':'side',style:'font-size:12.5px'},fg).textContent='викид';
 mk('text',{x:WX+14,y:312,'class':'side',style:'font-size:12.5px'},fg).textContent='забір';
 /* duct */
 mk('path',{d:'M548,212 V128 H'+(WX-4)+' V172 H612 V212',fill:'var(--card)',stroke:'var(--ink)','stroke-width':2,'stroke-linejoin':'round'},bg);
 mk('text',{x:640,y:122,'class':'side',style:'font-size:12.5px'},fg).textContent='повітровід';
 /* ODU */
 mk('rect',{x:520,y:212,width:120,height:FY-212,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);mk('ellipse',{cx:580,cy:212,rx:30,ry:6,fill:'none',stroke:'var(--mut)','stroke-width':2},fan);
 var fb=mk('path',{d:'M550,212 H610','stroke-width':4,'stroke-linecap':'round'},fan);
 for(i=0;i<6;i++)mk('path',{d:'M'+(526+i*0)+','+(232+i*13)+' h8 M'+(626)+','+(232+i*13)+' h8',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:580,y:272,'class':'name','text-anchor':'middle',style:'font-size:15px'},fg).textContent='ЗБ V8 PRO';
 /* air paths */
 var pOut=mk('path',{d:'M580,212 V150 H950',fill:'none'},fl),Lo=pOut.getTotalLength();
 var pRec=mk('path',{d:'M580,212 V150 H'+WX+' H884 Q914,150 914,195 V240 Q914,264 884,264 H640',fill:'none'},fl),Lr=pRec.getTotalLength();
 var pIn=mk('path',{d:'M950,264 H640',fill:'none'},fl),Li=pIn.getTotalLength();
 var dO=[],dR=[],dI=[];for(i=0;i<22;i++)dO.push(mk('circle',{r:3.4},fl));for(i=0;i<24;i++)dR.push(mk('circle',{r:3.4},fl));for(i=0;i<12;i++)dI.push(mk('circle',{r:3.4},fl));
 var warn=mk('text',{x:900,y:340,'text-anchor':'end',style:'font:800 15px Manrope,sans-serif'},fg);
 /* panel */
 var PX=40,PW=280;
 function bar(y,lab){mk('text',{x:PX,y:y,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},pn).textContent=lab;
  var v=mk('text',{x:PX+PW,y:y,'text-anchor':'end',style:'font:800 15px Manrope,sans-serif'},pn);
  mk('rect',{x:PX,y:y+10,width:PW,height:10,rx:5,fill:'var(--track)'},pn);return{v:v,b:mk('rect',{x:PX,y:y+10,height:10,rx:5},pn)}}
 var bP=bar(130,'Вільний тиск вентилятора'),bF=bar(230,'Межа ступеня вентилятора'),bT=bar(330,'Температура біля блока');
 var need=mk('path',{d:'M'+(PX+PW*80/120)+',134 v34','stroke-width':2,'stroke-dasharray':'3 3'},pn),needT=mk('text',{x:PX+PW*80/120,y:186,'text-anchor':'middle',style:'font:700 12px Manrope,sans-serif'},pn);
 needT.textContent='опір повітроводу, умовно';
 [0,20,60,120].forEach(function(v){mk('text',{x:PX+PW*v/120,y:156+46,'text-anchor':v===0?'start':v===120?'end':'middle','class':'side',style:'font-size:11.5px'},pn).textContent=v+(v===120?' Па':'')});
 mk('text',{x:PX,y:270,'class':'side',style:'font-size:12px'},pn).textContent='для 20 HP: 32 при 0 Па, 39 при 120 Па';
 var menu=mk('g',{},pn);mk('rect',{x:PX,y:384,width:150,height:44,rx:8,fill:'var(--ink)'},menu);
 var mt=mk('text',{x:PX+75,y:413,'text-anchor':'middle',style:'font:800 20px ui-monospace,Menlo,monospace'},menu);
 mk('text',{x:PX+164,y:404,'class':'side',style:'font-size:12px'},menu).textContent='меню блока,';
 mk('text',{x:PX+164,y:420,'class':'side',style:'font-size:12px'},menu).textContent='налаштування n2';
 var T=21,t=0,last=0,ang=0,oO=0,oR=0,oI=0;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function place(arr,path,L,off,gap,col,op){for(var k=0;k<arr.length;k++){var s=(off+k*gap)%(arr.length*gap);if(s>L||op<=0){arr[k].setAttribute('opacity',0);continue}
  var q=path.getPointAtLength(s);arr[k].setAttribute('cx',q.x.toFixed(1));arr[k].setAttribute('cy',q.y.toFixed(1));arr[k].setAttribute('fill',typeof col==='function'?col(s/L):col);arr[k].setAttribute('opacity',op)}}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var P=p===1?20:p===2?20+100*Math.min(1,Math.floor(u/.8*5+1e-6)/5):120;var step=Math.round(P/20);
  var ok=P>=80,rec=p===1?1:Math.max(0,(80-P)/60),Tm=p===1?Math.min(1,.35+u*.8):p===2?Math.max(.3,.95-.65*(P-20)/100):.3;
  var fi=32+7*(P/120);
  ang+=dt*(6+10*P/120);fb.setAttribute('d','M'+(580-30*Math.cos(ang)).toFixed(1)+',212 H'+(580+30*Math.cos(ang)).toFixed(1));fb.setAttribute('stroke',C.mut);
  oO+=dt*(40+180*P/120);oR+=dt*60;oI+=dt*(60+60*P/120);
  place(dO,pOut,Lo,oO,40,function(f){return tc(.75-.15*f)},rec>.5?0:.9);
  place(dR,pRec,Lr,oR,30,function(f){return tc(.8-.2*f)},rec>.5?.9:0);
  place(dI,pIn,Li,oI,26,tc(rec>.5?.55:.1),.9);
  warn.textContent=rec>.5?'тепле повітря повертається на вхід':'';warn.setAttribute('fill',C.hot);
  bP.b.setAttribute('width',(PW*P/120).toFixed(1));bP.b.setAttribute('fill',ok?C.ok:C.hot);bP.v.textContent=P+' Па';bP.v.setAttribute('fill',ok?C.ok:C.hot);
  need.setAttribute('stroke',C.ink);needT.setAttribute('fill',C.mut);
  bF.b.setAttribute('width',(PW*(fi-20)/20).toFixed(1));bF.b.setAttribute('fill',C.brand);bF.v.textContent=Math.round(fi);bF.v.setAttribute('fill',C.brand);
  bT.b.setAttribute('width',(PW*Tm).toFixed(1));bT.b.setAttribute('fill',Tm>.45?tc(Tm):C.ok);bT.v.textContent=Tm>.7?'спекотно':Tm>.45?'тепло':'норма';bT.v.setAttribute('fill',Tm>.45?tc(Tm):C.ok);
  mt.textContent=step+' · '+P+' Па';mt.style.fill='var(--on)';
  st.textContent=p===1?'стандартна модель: тиску не вистачає':p===2?'тиск '+P+' Па, межа ступеня '+Math.round(fi):'повітря виходить через фасад';st.setAttribute('fill',p===1?C.hot:C.mut);
  for(k=0;k<steps.length;k++){var o2=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o2?'true':'false');steps[k].style.setProperty('--p',o2?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* max heating mode */
var Mx=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-mx'),steps=pop.querySelectorAll('.astp'),i,j;
 var bg=$('m-bg'),fl=$('m-flow'),fg=$('m-fg'),pn=$('m-panel'),ch=$('m-ch'),st=$('m-stat');
 /* house */
 mk('path',{d:'M290,200 L405,120 L520,200',fill:'none',stroke:'var(--mut)','stroke-width':4,'stroke-linejoin':'round'},bg);
 var room=mk('rect',{x:300,y:200,width:210,height:200,stroke:'var(--line)','stroke-width':2},bg);
 mk('path',{d:'M260,400 H700',stroke:'var(--mut)','stroke-width':2},bg);
 mk('rect',{x:345,y:214,width:120,height:18,rx:4,fill:'var(--card)',stroke:'var(--brand)','stroke-width':1.5},fg);
 var air=[];for(i=0;i<8;i++)air.push(mk('circle',{r:2.8},fl));
 var tin=mk('text',{x:405,y:330,'text-anchor':'middle',style:'font:800 30px Manrope,sans-serif'},fg);
 mk('text',{x:405,y:354,'text-anchor':'middle','class':'side',style:'font-size:13px'},fg).textContent='у приміщенні';
 /* ODU */
 mk('rect',{x:550,y:290,width:110,height:110,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('circle',{cx:605,cy:332,r:30,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M605,332 q10,-13 2,-27 q-10,7 -2,27',fill:'var(--mut)',transform:'rotate('+i*120+' 605 332)'},fan);
 mk('text',{x:605,y:388,'class':'side','text-anchor':'middle',style:'font-size:12.5px'},fg).textContent='модуль 56 кВт';
 var pipe=mk('path',{d:'M550,370 H530 V223 H465',fill:'none',stroke:'var(--pipe)','stroke-width':6,'stroke-linejoin':'round'},bg);
 var pp=mk('path',{d:'M550,370 H530 V223 H465',fill:'none'},fl),PL=pp.getTotalLength(),pd=[];for(i=0;i<9;i++)pd.push(mk('circle',{r:3.4},fl));
 /* outside temp + snow */
 var tout=mk('text',{x:600,y:180,'text-anchor':'middle',style:'font:800 30px Manrope,sans-serif'},fg);
 mk('text',{x:600,y:204,'text-anchor':'middle','class':'side',style:'font-size:13px'},fg).textContent='надворі';
 var snow=[];for(i=0;i<26;i++)snow.push({c:mk('circle',{r:2.2},fl),x:270+Math.random()*420,y:Math.random()*300+90,v:.5+Math.random()});
 /* panel */
 var PX=40,PW=210;
 function bar(y,lab){mk('text',{x:PX,y:y,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},pn).textContent=lab;
  var v=mk('text',{x:PX+PW,y:y,'text-anchor':'end',style:'font:800 16px Manrope,sans-serif'},pn);
  mk('rect',{x:PX,y:y+10,width:PW,height:10,rx:5,fill:'var(--track)'},pn);return{v:v,b:mk('rect',{x:PX,y:y+10,height:10,rx:5},pn)}}
 var bD=bar(140,'Потреба будинку'),bC=bar(230,'Теплопродуктивність'),bF=bar(320,'Частота компресора');
 function sx(v){return PX+PW*v/70}
 [[56,'ном.'],[63,'макс.']].forEach(function(q){[150,240].forEach(function(y){mk('path',{d:'M'+sx(q[0])+','+(y-2)+' v18',stroke:'var(--ink)','stroke-width':1.5,'stroke-dasharray':'2 2'},pn)});
  mk('text',{x:sx(q[0])+(q[0]===56?-3:3),y:266,'text-anchor':q[0]===56?'end':'start','class':'side',style:'font-size:11px'},pn).textContent=q[1]});
 var mode=mk('text',{x:PX,y:420,style:'font:800 16px Manrope,sans-serif'},pn);
 /* chart / model bars */
 var CX=700,CW=220,CY=110,CH=290;
 mk('rect',{x:CX,y:CY,width:CW,height:CH,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':1.5},ch);
 var ctl=mk('text',{x:CX+12,y:CY+22,'class':'side',style:'font-size:13px'},ch);
 var cg=mk('g',{},ch),mg=mk('g',{},ch);
 function cyv(v){return CY+CH-24-(CH-60)*(v-30)/40}
 var lN=mk('path',{d:'M'+(CX+12)+','+cyv(56)+' H'+(CX+CW-12),'stroke-width':1.5,'stroke-dasharray':'6 4',fill:'none'},cg),lM=mk('path',{d:'M'+(CX+12)+','+cyv(63)+' H'+(CX+CW-12),'stroke-width':1.5,'stroke-dasharray':'2 4',fill:'none'},cg);
 var tN=mk('text',{x:CX+CW-12,y:cyv(56)+16,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},cg),tM=mk('text',{x:CX+CW-12,y:cyv(63)-6,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},cg);
 tN.textContent='номінал 56';tM.textContent='максимум 63';
 var cD=mk('path',{fill:'none','stroke-width':2,'stroke-dasharray':'4 3'},cg),cC=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round'},cg);
 var lg1=mk('text',{x:CX+12,y:CY+CH-8,style:'font:700 11px Manrope,sans-serif'},cg),lg2=mk('text',{x:CX+110,y:CY+CH-8,style:'font:700 11px Manrope,sans-serif'},cg);lg1.textContent='— блок дає';lg2.textContent='- - потреба';
 var MD=[[45,50],[56,63],[67,75],[85,95],[90,100]],MB=[];
 MD.forEach(function(m,n){var y=CY+50+n*46;mk('text',{x:CX+12,y:y+12,style:'font:700 13px Manrope,sans-serif',fill:'var(--ink)'},mg).textContent=m[0]+' кВт';
  var bn=mk('rect',{x:CX+70,y:y,height:14,rx:4},mg),bm=mk('rect',{x:CX+70,y:y,height:14,rx:4},mg),tv=mk('text',{x:CX+CW-10,y:y+30,'text-anchor':'end',style:'font:700 12px Manrope,sans-serif'},mg);MB.push({bn:bn,bm:bm,tv:tv,m:m})});
 function bw(v){return (CW-84)*v/100}
 var T=24,t=0,last=0,ang=0,off=0;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function bump(d){return Math.exp(-Math.pow((d-.5)/.2,2))}
 function Tout(d){return -7-14*bump(d)}
 function need(d){return 47+16*bump(d)}
 function give(d){var n=need(d);return Math.min(63,n)}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var d=p===1?.05:p===2?u:.5,To=Tout(d),N=need(d),G=give(d),mx=G>56.2,fr=G/63;
  tout.textContent=Math.round(To)+' °C';tout.setAttribute('fill',C.cold);
  var Ti=21-Math.max(0,N-G)*.3;tin.textContent=Ti.toFixed(0)+' °C';tin.setAttribute('fill',C.warm);
  room.setAttribute('fill',mix(hex(C.box),hex(C.warm),.12+.1*fr));
  ang+=dt*(200+700*fr);fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 605 332)');
  off+=dt*(50+120*fr);for(k=0;k<pd.length;k++){var s=(off+k*36)%(pd.length*36);if(s>PL){pd[k].setAttribute('opacity',0);continue}var q=pp.getPointAtLength(s);pd[k].setAttribute('cx',q.x.toFixed(1));pd[k].setAttribute('cy',q.y.toFixed(1));pd[k].setAttribute('fill',C.hot);pd[k].setAttribute('opacity',.9)}
  for(k=0;k<air.length;k++){var w=(t*(.5+.8*fr)+(k%2)*.5)%1;air[k].setAttribute('cx',350+k*15);air[k].setAttribute('cy',(240+w*50).toFixed(1));air[k].setAttribute('fill',C.warm);air[k].setAttribute('opacity',(Math.min(1,(1-w)*3)*.8).toFixed(2))}
  var sv=.4+1.2*bump(d);snow.forEach(function(o){o.y+=dt*30*o.v*sv;o.x+=dt*6*Math.sin(t+o.v*5);if(o.y>398){o.y=92;o.x=270+Math.random()*420}
   var inside=o.x>292&&o.x<518&&o.y>118;o.c.setAttribute('cx',o.x.toFixed(1));o.c.setAttribute('cy',o.y.toFixed(1));o.c.setAttribute('fill',C.cold);o.c.setAttribute('opacity',inside?0:(.25+.5*sv/1.6).toFixed(2))});
  bD.b.setAttribute('width',(sx(N)-PX).toFixed(1));bD.b.setAttribute('fill',C.cold);bD.v.textContent=Math.round(N)+' кВт';bD.v.setAttribute('fill',C.cold);
  bC.b.setAttribute('width',(sx(G)-PX).toFixed(1));bC.b.setAttribute('fill',mx?C.hot:C.warm);bC.v.textContent=Math.round(G)+' кВт';bC.v.setAttribute('fill',mx?C.hot:C.warm);
  bF.b.setAttribute('width',(PW*(.3+.7*fr)).toFixed(1));bF.b.setAttribute('fill',mix(hex(C.cold),hex(C.hot),fr));bF.v.textContent='';bF.v.setAttribute('fill',C.mut);
  mode.textContent=mx?'режим: максимальний обігрів':'режим: номінальний';mode.setAttribute('fill',mx?C.hot:C.ink);
  /* chart */
  cg.setAttribute('opacity',p===3?0:1);mg.setAttribute('opacity',p===3?1:0);
  ctl.textContent=p===3?'номінал і максимум, кВт':'тепло за добу, кВт';
  lN.setAttribute('stroke',C.ink);lM.setAttribute('stroke',C.hot);tN.setAttribute('fill',C.ink);tM.setAttribute('fill',C.hot);lg1.setAttribute('fill',C.hot);lg2.setAttribute('fill',C.cold);
  var a='',b='',dd=p===1?.05:p===2?u:1;for(var x=0;x<=dd+1e-9;x+=.01){var X=(CX+14+(CW-28)*x).toFixed(1);a+=(a?'L':'M')+X+','+cyv(need(x)).toFixed(1);b+=(b?'L':'M')+X+','+cyv(give(x)).toFixed(1)}
  cD.setAttribute('d',a);cD.setAttribute('stroke',C.cold);cC.setAttribute('d',b);cC.setAttribute('stroke',C.hot);
  MB.forEach(function(o,n){var g=p===3?Math.max(0,Math.min(1,(u-n*.1)/.3)):0;o.bn.setAttribute('width',bw(o.m[0]).toFixed(1));o.bn.setAttribute('fill',C.warm);
   o.bm.setAttribute('x',(CX+70+bw(o.m[0])).toFixed(1));o.bm.setAttribute('width',(bw(o.m[1]-o.m[0])*g).toFixed(1));o.bm.setAttribute('fill',C.hot);
   o.tv.textContent=g>.98?'до '+o.m[1]+' кВт, +'+Math.round((o.m[1]/o.m[0]-1)*100)+' %':'';o.tv.setAttribute('fill',C.hot)});
  st.textContent=p===1?'номінальної потужності достатньо':p===2?(mx?'максимальний режим: +'+Math.round(G-56)+' кВт':'номінальний режим'):'усі модулі мають запас 11–13 %';st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o2=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o2?'true':'false');steps[k].style.setProperty('--p',o2?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* heat pump: three modes */
var Tm=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-m3'),steps=pop.querySelectorAll('.astp'),i,j;
 var bg=$('t-bg'),pp=$('t-pipes'),fl=$('t-flow'),fg=$('t-fg'),st=$('t-stat');
 /* house */
 mk('path',{d:'M222,420 V120 L560,64 L900,120 V420',fill:'none',stroke:'var(--mut)','stroke-width':4,'stroke-linejoin':'round'},bg);
 mk('path',{d:'M20,420 H940',stroke:'var(--mut)','stroke-width':2},bg);
 var room=mk('rect',{x:470,y:128,width:420,height:140,stroke:'var(--line)','stroke-width':1.5},bg);
 mk('text',{x:484,y:150,'class':'side',style:'font-size:13px'},bg).textContent='житлові приміщення';
 var tRoom=mk('text',{x:876,y:154,'text-anchor':'end',style:'font:800 22px Manrope,sans-serif'},fg);
 /* ODU */
 mk('rect',{x:40,y:300,width:130,height:110,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('circle',{cx:105,cy:350,r:34,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M105,350 q11,-14 2,-30 q-11,8 -2,30',fill:'var(--mut)',transform:'rotate('+i*120+' 105 350)'},fan);
 mk('text',{x:105,y:290,'class':'name','text-anchor':'middle',style:'font-size:16px'},fg).textContent='зовнішній блок';
 /* hydro unit */
 mk('rect',{x:250,y:230,width:110,height:150,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:305,y:222,'class':'name','text-anchor':'middle',style:'font-size:16px'},fg).textContent='гідромодуль';
 for(i=0;i<6;i++)mk('path',{d:'M270,'+(262+i*12)+' h70',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:305,y:354,'class':'side','text-anchor':'middle',style:'font-size:12px'},fg).textContent='теплообмінник';
 var tW=mk('text',{x:305,y:405,'text-anchor':'middle',style:'font:800 15px Manrope,sans-serif'},fg);
 /* freon lines */
 function pth(d,w,c){mk('path',{d:d,fill:'none',stroke:c||'var(--pipe)','stroke-width':w||6,'stroke-linejoin':'round','stroke-linecap':'round'},pp);var p=mk('path',{d:d,fill:'none'},pp),L=p.getTotalLength(),ds=[];for(var k=0;k<Math.ceil(L/32);k++)ds.push(mk('circle',{r:3.4},fl));return{p:p,L:L,ds:ds,off:0}}
 var fr=pth('M170,330 H250',4),fr2=pth('M250,360 H170',4);
 mk('text',{x:196,y:318,'class':'side','text-anchor':'middle',style:'font-size:12px'},fg).textContent='фреон';
 /* water: hydro -> valve */
 var w0=pth('M360,300 H420');
 var VX=420,VY=300;
 var wH=pth('M420,300 V250 H540 V200 H580 V250 H620 V200 H660 V250 H700 V200 H740 V250 H780 V200 H820 V250 H860');
 var wD=pth('M420,300 V384 H638');
 mk('text',{x:484,y:176,'class':'side',style:'font-size:12.5px'},fg).textContent='тепла підлога, радіатори або фанкойли';
 /* valve */
 mk('path',{d:'M'+(VX-12)+','+(VY-8)+' L'+VX+','+VY+' L'+(VX-12)+','+(VY+8)+'Z M'+VX+','+VY+' L'+(VX-8)+','+(VY-12)+' L'+(VX+8)+','+(VY-12)+'Z M'+VX+','+VY+' L'+(VX-8)+','+(VY+12)+' L'+(VX+8)+','+(VY+12)+'Z',fill:'var(--card)',stroke:'var(--ink)','stroke-width':1.8,'stroke-linejoin':'round'},fg);
 var vp=mk('path',{'stroke-width':4,'stroke-linecap':'round'},fg);
 mk('text',{x:VX+16,y:VY+4,'class':'side',style:'font-size:12.5px'},fg).textContent='3-ходовий клапан';
 /* DHW tank */
 var TX=620,TY=300,TW=110,TH=114;
 mk('rect',{x:TX,y:TY,width:TW,height:TH,rx:14,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 var tf=mk('rect',{x:TX+3,width:TW-6,rx:11,opacity:.35},fg);
 mk('path',{d:'M'+(TX+20)+','+(TY+TH-14)+' q20,-8 0,-16 q-20,-8 0,-16 q20,-8 0,-16',fill:'none',stroke:'var(--mut)','stroke-width':2},fg);
 mk('text',{x:TX+TW/2,y:TY-10,'class':'name','text-anchor':'middle',style:'font-size:15px'},fg).textContent='бойлер ГВП';
 var tT=mk('text',{x:TX+TW+12,y:TY+64,style:'font:800 20px Manrope,sans-serif'},fg);
 var mode=mk('text',{x:40,y:150,display:'none'},fg);
 var T=24,t=0,last=0,ang=0,heat=.35;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t;heat=(t>T/3)?.35:heat});
 function run(P,on,col,sp,dt){P.off+=dt*sp;for(var k=0;k<P.ds.length;k++){var s=(P.off+k*32)%(P.ds.length*32);if(!on||s>P.L){P.ds[k].setAttribute('opacity',0);continue}
  var q=P.p.getPointAtLength(s);P.ds[k].setAttribute('cx',q.x.toFixed(1));P.ds[k].setAttribute('cy',q.y.toFixed(1));P.ds[k].setAttribute('fill',col);P.ds[k].setAttribute('opacity',.9)}}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var toDhw=p===2&&u>.08&&u<.85,cool=p===3;
  if(p===1&&u<.05)heat=.35;if(toDhw)heat=Math.min(1,heat+dt*.11);if(p===3)heat=Math.max(.6,heat);
  var wcol=cool?tc(.05):toDhw?tc(.95):tc(.65),fcol=cool?tc(.1):tc(.85);
  ang+=dt*600;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 105 350)');
  run(fr,true,fcol,80,dt);run(fr2,true,cool?tc(.7):tc(.2),80,dt);run(w0,true,wcol,90,dt);run(wH,!toDhw,wcol,110,dt);run(wD,toDhw,wcol,110,dt);
  vp.setAttribute('d',toDhw?'M'+VX+','+VY+' V'+(VY+18):'M'+VX+','+VY+' V'+(VY-18));vp.setAttribute('stroke',C.brand);
  var rt=cool?.0:.5;room.setAttribute('fill',mix(hex(C.box),hex(cool?C.cold:C.warm),toDhw?.08:.2));
  tRoom.textContent=cool?'24 °C':'21 °C';tRoom.setAttribute('fill',cool?C.cold:C.warm);
  tW.textContent=cool?'вода 7–18 °C':toDhw?'вода до 55 °C':'вода 35–45 °C';tW.setAttribute('fill',cool?C.cold:toDhw?C.hot:C.warm);
  var fh=(TH-6)*heat;tf.setAttribute('y',(TY+TH-3-fh).toFixed(1));tf.setAttribute('height',fh.toFixed(1));tf.setAttribute('fill',tc(.4+.55*heat));
  tT.textContent=Math.round(30+25*heat)+' °C';tT.setAttribute('fill',tc(.4+.55*heat));
  mode.textContent=cool?'режим: охолодження':toDhw?'режим: гаряча вода':'режим: опалення';mode.setAttribute('fill',cool?C.cold:toDhw?C.hot:C.warm);
  st.textContent=p===1?'клапан відкритий на опалення':p===2?(toDhw?'клапан перемкнув нагрів на бойлер':u>=.85?'бойлер нагрітий, клапан повертає на опалення':'бойлер охолов'):'зовнішній блок працює на холод';st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o2=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o2?'true':'false');steps[k].style.setProperty('--p',o2?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* heat pump operating range: factory, cfg={id,pre,h:[lo,hi],d:[lo,hi],c:[lo,hi]} */
function HrEng(cfg){
 var $=function(i){return document.getElementById(cfg.pre+i)},pop=document.getElementById('pop-'+cfg.id),steps=pop.querySelectorAll('.astp'),i;
 var sc=$('scene'),sl=$('scale');
 /* house */
 mk('path',{d:'M90,250 L190,180 L290,250 V380 H90 Z',fill:'var(--card)',stroke:'var(--line)','stroke-width':2,'stroke-linejoin':'round'},sc);
 var win=mk('rect',{x:160,y:280,width:60,height:50,rx:4,'stroke-width':2,stroke:'var(--line)'},sc);
 mk('path',{d:'M190,280 V330 M160,305 H220',stroke:'var(--line)','stroke-width':2},sc);
 var room=mk('text',{x:190,y:366,'text-anchor':'middle',style:'font:700 13px Manrope,sans-serif'},sc);
 /* outdoor unit */
 mk('rect',{x:320,y:270,width:96,height:110,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},sc);
 mk('circle',{cx:368,cy:310,r:30,fill:'none',stroke:'var(--line)','stroke-width':2},sc);
 var fan=mk('g',{},sc);for(i=0;i<3;i++)mk('path',{d:'M368,310 q10,-13 1,-27 q-10,7 -1,27',fill:'var(--mut)',transform:'rotate('+i*120+' 368 310)'},fan);
 mk('text',{x:368,y:364,'class':'side','text-anchor':'middle',style:'font-size:13px;font-weight:700'},sc).textContent='ТН';
 var pipe='M320,330 H300 V300 H290';mk('path',{d:'M320,320 H290',stroke:'var(--pipe)','stroke-width':6,'stroke-linecap':'round'},sc);
 var pd=[];for(i=0;i<3;i++)pd.push(mk('circle',{r:3.5,cy:320},sc));
 mk('line',{x1:40,x2:440,y1:380,y2:380,stroke:'var(--line)','stroke-width':2},sc);
 /* weather */
 var snow=[];for(i=0;i<26;i++)snow.push(mk('circle',{r:2.4,fill:'#fff',stroke:'#9fb4c4','stroke-width':.8},sc));
 var sun=mk('circle',{cx:390,cy:120,r:24},sc),rays=mk('g',{},sc);for(i=0;i<8;i++)mk('line',{x1:390,y1:84,x2:390,y2:74,'stroke-width':3,'stroke-linecap':'round',transform:'rotate('+i*45+' 390 120)'},rays);
 var bigT=mk('text',{x:70,y:130,style:'font:800 44px Manrope,sans-serif'},sc);
 var mode=mk('g',{},sc),mr=mk('rect',{x:70,y:146,height:30,rx:15},mode),mt=mk('text',{x:84,y:166,style:'font:800 15px Manrope,sans-serif'},mode);
 /* scale */
 var X0=500,X1=920,TMIN=-35,TMAX=55;function X(T){return X0+(T-TMIN)/(TMAX-TMIN)*(X1-X0)}
 mk('text',{x:X0,y:96,'class':'name',style:'font-size:18px'},sl).textContent='Температура надворі';
 var mline=mk('line',{y1:120,y2:318,'stroke-width':2.5,opacity:.6},sl);
 function rg(a,b){function f(v){return(v>0?'+':v<0?'−':'')+Math.abs(v)}return f(a)+'…'+f(b)+' °C'}
 function band(y,a,b,col,lab,rng){mk('rect',{x:X0,y:y,width:X1-X0,height:26,rx:13,fill:'var(--track)'},sl);
  var r=mk('rect',{x:X(a),y:y,width:X(b)-X(a),height:26,rx:13,fill:col},sl);
  mk('text',{x:X0,y:y-8,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},sl).textContent=lab;
  mk('text',{x:X1,y:y-8,'class':'side','text-anchor':'end',style:'font-size:14px'},sl).textContent=rng;return r}
 var H=cfg.h,D=cfg.d,NC=!cfg.c,Cc=cfg.c||[999,-999],RS=NC?[H,D]:[H,D,Cc],A0=Math.max.apply(null,RS.map(function(r){return r[0]})),A1=Math.min.apply(null,RS.map(function(r){return r[1]})),LO=Math.min.apply(null,RS.map(function(r){return r[0]})),HI=Math.max.apply(null,RS.map(function(r){return r[1]}));
 var bH=band(146,H[0],H[1],'var(--warm)','Опалення',rg(H[0],H[1])),bD=band(204,D[0],D[1],'var(--hot)','Гаряча вода',rg(D[0],D[1])),bC=NC?mk('g',{},sl):band(262,Cc[0],Cc[1],'var(--cold)','Охолодження',rg(Cc[0],Cc[1]));
 [LO,A0,A1].forEach(function(T){mk('line',{x1:X(T),x2:X(T),y1:330,y2:338,stroke:'var(--mut)','stroke-width':1.5},sl);
  mk('text',{x:X(T),y:354,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent=(T>0?'+':T<0?'−':'')+Math.abs(T)});
 var both=mk('rect',{x:X(A0),y:366,width:X(A1)-X(A0),height:6,rx:3},sl);
 mk('text',{x:(X(A0)+X(A1))/2,y:390,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent=NC?'опалення і гаряча вода':'усі три режими';
 var mdot=mk('circle',{r:9,stroke:'#fff','stroke-width':3},sl),mlab=mk('text',{y:116,'text-anchor':'middle',style:'font:800 15px Manrope,sans-serif'},sl);
 var hOk=mk('text',{x:X0,y:420,style:'font:700 15px Manrope,sans-serif'},sl),dOk=mk('text',{x:X0,y:442,style:'font:700 15px Manrope,sans-serif'},sl),cOk=mk('text',{x:X0,y:464,style:'font:700 15px Manrope,sans-serif'},sl);
 /* temperature profile */
 var K=[[0,10],[3.2,LO],[5.2,LO],[10,10],[13.2,HI],[15.2,HI],[20,10]],TT=20,t=0,st=$('stat'),ang=0,last=0;
 function temp(x){for(var j=1;j<K.length;j++)if(x<=K[j][0]){var u=(x-K[j-1][0])/(K[j][0]-K[j-1][0]);u=u*u*(3-2*u);return K[j-1][1]+(K[j][1]-K[j-1][1])*u}return 10}
 function ph(T){return NC?(T<-10?1:T>28?3:2):(T<A0-3?1:T>A1+1?3:2)}
 var jump={1:4.2,2:0.2,3:14.2};
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=jump[+this.getAttribute('data-k')];last=t});
 function fmt(T){var r=Math.round(T);return(r>0?'+':r<0?'−':'')+Math.abs(r)+' °C'}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var T=temp(t),p=ph(T),j;
  var u=(T-LO)/(HI-LO),c=tc(u);
  $('s1').setAttribute('stop-color',mix(hex(C.box),hex(T<10?C.cold:C.hot),Math.min(.45,Math.abs(T-10)/60)));$('s2').setAttribute('stop-color',C.box);
  bigT.textContent=fmt(T);bigT.setAttribute('fill',c);
  var heat=T<18;mr.setAttribute('fill',heat?C.warm:C.cold);mt.setAttribute('fill','#fff');mt.textContent=heat?'Опалення працює':NC?'Гаряча вода працює':'Охолодження працює';mr.setAttribute('width',heat?160:NC?186:190);
  win.setAttribute('fill',mix(hex(C.box),hex(heat?C.warm:C.cold),.35));room.setAttribute('fill',C.ink);room.textContent=heat?'тепло':NC?'ГВП':'прохолодно';
  for(j=0;j<snow.length;j++){var su=((t*.18+j*.071)%1),sx=50+((j*53)%380)+8*Math.sin(t*2+j);snow[j].setAttribute('cx',sx.toFixed(1));snow[j].setAttribute('cy',(76+su*300).toFixed(1));
   snow[j].setAttribute('opacity',T<0?Math.min(1,-T/12)*Math.min(1,(1-su)*4):0)}
  var so=T>20?Math.min(1,(T-20)/20):0;sun.setAttribute('fill',C.warm);sun.setAttribute('opacity',so);rays.setAttribute('stroke',C.warm);rays.setAttribute('opacity',so);rays.setAttribute('transform','rotate('+(t*20%360).toFixed(1)+' 390 120)');
  ang+=dt*500;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 368 310)');
  for(j=0;j<pd.length;j++){var pu=((t*.9+j/3)%1);pd[j].setAttribute('cx',(320-30*pu).toFixed(1));pd[j].setAttribute('fill',heat?C.hot:C.cold)}
  var mx=X(T);mline.setAttribute('x1',mx);mline.setAttribute('x2',mx);mline.setAttribute('stroke',c);mdot.setAttribute('cx',mx);mdot.setAttribute('cy',318);mdot.setAttribute('fill',c);
  mlab.setAttribute('x',Math.max(X0+30,Math.min(X1-30,mx)));mlab.textContent=fmt(T);mlab.setAttribute('fill',c);
  var hon=T>=H[0]-.5&&T<=H[1]+.5,don=T>=D[0]-.5&&T<=D[1]+.5,con=T>=Cc[0]-.5&&T<=Cc[1]+.5;
  bH.setAttribute('opacity',hon?1:.35);bD.setAttribute('opacity',don?1:.35);bC.setAttribute('opacity',con?1:.35);both.setAttribute('fill',C.ok);both.setAttribute('opacity',hon&&(NC?don:con)?1:.3);
  hOk.textContent='Опалення: '+(hon?'доступне ✓':'поза діапазоном');dOk.textContent='Гаряча вода: '+(don?'доступна ✓':'поза діапазоном');dOk.setAttribute('fill',don?C.ok:C.mut);hOk.setAttribute('fill',hon?C.ok:C.mut);
  cOk.textContent=NC?'':'Охолодження: '+(con?'доступне ✓':'поза діапазоном');cOk.setAttribute('fill',con?C.ok:C.mut);
  st.textContent=p===1?'сильний мороз, опалення працює':p===3?(NC?'спека, гаряча вода працює':'сильна спека, охолодження працює'):'міжсезоння';st.setAttribute('fill',C.mut);
  for(j=0;j<steps.length;j++){var on=+steps[j].getAttribute('data-k')===p;steps[j].setAttribute('aria-pressed',on?'true':'false');steps[j].style.setProperty('--p',on?1:0)}}
 return{tick:function(dt){t+=dt;if(t>=TT){t=0;last=0}render()},render:render}
}
var Hr=lazy(function(){return HrEng({id:'hr',pre:'hr-',h:[-25,43],d:[-25,46],c:[-5,46]})});
var H43=document.getElementById('pop-hr43')?lazy(function(){return HrEng({id:'hr43',pre:'h4-',h:[-25,43],d:[-25,43]})}):null;
var H6=document.getElementById('pop-hr26')?lazy(function(){return HrEng({id:'hr26',pre:'h6-',h:[-25,35],d:[-25,43],c:[-5,46]})}):null;
/* heat pump flow temperature: factory, cfg={id,pre,max,note} */
function WtEng(cfg){
 var $=function(i){return document.getElementById(cfg.pre+i)},pop=document.getElementById('pop-'+cfg.id),steps=pop.querySelectorAll('.astp'),i;
 var bg=$('bg'),fl=$('flow'),fg=$('fg'),st=$('stat');
 var ALL=[[35,'Тепла підлога','floor'],[45,'Фанкойли','fc'],[55,'Радіатори','rad'],[60,'Гаряча вода ГВП','dhw'],[70,'Чавунні радіатори','ci'],[80,'Високотемпературні системи','ht']];
 var R=ALL.filter(function(r){return r[0]<cfg.max}),n=R.length,RY0=96,RH=Math.min(62,330/n);
 /* thermometer */
 var TX=96,TY0=96,TY1=380,TMIN=20,TMAX=90;function TY(v){return TY1-(v-TMIN)/(TMAX-TMIN)*(TY1-TY0)}
 mk('rect',{x:TX-14,y:TY0-10,width:28,height:TY1-TY0+20,rx:14,fill:'var(--track)'},bg);
 mk('circle',{cx:TX,cy:TY1+26,r:24,fill:'var(--track)'},bg);
 var tcol=mk('rect',{x:TX-7,width:14,rx:7},fg),tbulb=mk('circle',{cx:TX,cy:TY1+26,r:17},fg);
 [30,40,50,60,70,80,90].forEach(function(v){mk('path',{d:'M'+(TX-26)+','+TY(v)+' h8',stroke:'var(--mut)','stroke-width':1.5},bg);mk('text',{x:TX-32,y:TY(v)+4,'text-anchor':'end','class':'side',style:'font-size:12px'},bg).textContent=v});
 var mxl=mk('path',{d:'M'+(TX-18)+','+TY(cfg.max)+' H'+(TX+18),'stroke-width':3,'stroke-dasharray':'4 3'},fg);
 mk('text',{x:TX,y:TY0-22,'text-anchor':'middle','class':'name',style:'font-size:14px'},bg).textContent='подача';
 var big=mk('text',{x:TX+30,y:TY0+6,style:'font:800 30px Manrope,sans-serif'},fg);
 /* heat pump + riser */
 mk('rect',{x:150,y:360,width:96,height:76,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 var fn=mk('g',{},fg);mk('circle',{cx:198,cy:392,r:22,fill:'none',stroke:'var(--line)','stroke-width':2},fg);for(i=0;i<3;i++)mk('path',{d:'M198,392 q7,-9 1,-19 q-7,5 -1,19',fill:'var(--mut)',transform:'rotate('+i*120+' 198 392)'},fn);
 mk('text',{x:198,y:430,'text-anchor':'middle','class':'side',style:'font-size:11.5px;font-weight:700'},fg).textContent='ТН';
 var RX=290,ry=[];for(i=0;i<n;i++)ry.push(RY0+i*RH+RH/2);
 var rp='M246,398 H'+RX+' V'+ry[0];mk('path',{d:rp,fill:'none',stroke:'var(--pipe)','stroke-width':6,'stroke-linejoin':'round'},bg);
 var rows=[];
 R.forEach(function(r,k){var y=ry[k],x=RX+40,g={};
  var d='M'+RX+','+y+' H'+(x-4);mk('path',{d:d,fill:'none',stroke:'var(--pipe)','stroke-width':5},bg);
  g.box=mk('rect',{x:x,y:y-RH/2+6,width:560,height:RH-12,rx:10,'stroke-width':1.5},bg);
  var ix=x+14,iy=y,ic=mk('g',{},fg);g.ic=ic;
  if(r[2]==='floor')mk('path',{d:'M'+ix+','+(iy+8)+' h8 v-14 h8 v14 h8 v-14 h8 v14 h8',fill:'none','stroke-width':3,'stroke-linejoin':'round'},ic);
  else if(r[2]==='fc'){mk('rect',{x:ix,y:iy-11,width:42,height:22,rx:4,fill:'none','stroke-width':2.5},ic);mk('path',{d:'M'+(ix+6)+','+(iy+4)+' h30',fill:'none','stroke-width':2.5},ic)}
  else if(r[2]==='dhw'){mk('rect',{x:ix+10,y:iy-15,width:22,height:30,rx:7,fill:'none','stroke-width':2.5},ic)}
  else if(r[2]==='ht'){mk('path',{d:'M'+ix+','+(iy+13)+' v-14 l10,-7 v7 l10,-7 v7 l10,-7 v-6 h8 v27 z',fill:'none','stroke-width':2.5,'stroke-linejoin':'round'},ic)}
  else{var w=r[2]==='ci'?7:4;for(var q=0;q<5;q++)mk('rect',{x:ix+q*9,y:iy-13,width:w,height:26,rx:2,fill:'none','stroke-width':2.2},ic)}
  mk('text',{x:x+76,y:y-2,style:'font:700 15px Manrope,sans-serif',fill:'var(--ink)'},fg).textContent=r[1];
  mk('text',{x:x+76,y:y+17,'class':'side',style:'font-size:12.5px'},fg).textContent='потрібно ~'+r[0]+' °C';
  mk('rect',{x:x+310,y:y-5,width:150,height:10,rx:5,fill:'var(--track)'},fg);g.bar=mk('rect',{x:x+310,y:y-5,height:10,rx:5},fg);
  g.ok=mk('text',{x:x+546,y:y+5,'text-anchor':'end',style:'font:800 14px Manrope,sans-serif'},fg);
  g.dots=[];for(q=0;q<3;q++)g.dots.push(mk('circle',{r:3.2,cy:y},fl));g.y=y;g.x0=RX;g.x1=x-4;g.need=r[0];rows.push(g)});
 var rd=[];for(i=0;i<5;i++)rd.push(mk('circle',{r:3.4},fl));var rpp=mk('path',{d:rp,fill:'none'},fl),RL=rpp.getTotalLength();
 var T=24,t=0,last=0,ang=0,F=30;
 var tgt=[35,55,cfg.max];
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t;if(t<1)F=25});
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var goal=tgt[p-1];if(t<.05)F=25;F+=(goal-F)*Math.min(1,dt*1.6);var Fr=Math.round(F),c=tc((F-25)/(90-25));
  tcol.setAttribute('y',TY(F).toFixed(1));tcol.setAttribute('height',(TY1+14-TY(F)).toFixed(1));tcol.setAttribute('fill',c);tbulb.setAttribute('fill',c);
  mxl.setAttribute('stroke',C.hot);big.textContent='+'+Fr+' °C';big.setAttribute('fill',c);big.setAttribute('y',Math.max(TY0+6,Math.min(TY1-10,TY(F)+10)).toFixed(1));
  ang+=dt*500;fn.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 198 392)');
  for(k=0;k<rd.length;k++){var s=((t*60)+k*RL/rd.length)%RL,q=rpp.getPointAtLength(s);rd[k].setAttribute('cx',q.x.toFixed(1));rd[k].setAttribute('cy',q.y.toFixed(1));rd[k].setAttribute('fill',c)}
  rows.forEach(function(g){var on=Fr>=g.need-.5,f=Math.max(0,Math.min(1,(F-25)/(g.need-25)));
   g.box.setAttribute('fill',on?mix(hex(C.box),hex(C.warm),.18):'var(--card)');g.box.setAttribute('stroke',on?C.warm:'var(--line)');
   g.ic.setAttribute('stroke',on?C.hot:C.mut);g.bar.setAttribute('width',(150*f).toFixed(1));g.bar.setAttribute('fill',on?C.ok:c);
   g.ok.textContent=on?'працює ✓':'нагрів…';g.ok.setAttribute('fill',on?C.ok:C.mut);
   for(var j=0;j<g.dots.length;j++){var L=g.x1-g.x0,s2=((t*50)+j*L/3)%L;g.dots[j].setAttribute('cx',(g.x0+s2).toFixed(1));g.dots[j].setAttribute('fill',c);g.dots[j].setAttribute('opacity',on?.9:0)}});
  st.textContent=p===1?'найвища ефективність':p===2?'радіатори без заміни':cfg.note;st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o?'true':'false');steps[k].style.setProperty('--p',o?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
}
var W65=document.getElementById('pop-wt65')?lazy(function(){return WtEng({id:'wt65',pre:'w5-',max:65,note:'максимум +65 °C'})}):null;
var W75=document.getElementById('pop-wt75')?lazy(function(){return WtEng({id:'wt75',pre:'w7-',max:75,note:'+75 °C навіть при −10 °C надворі'})}):null;
var W85=document.getElementById('pop-wt85')?lazy(function(){return WtEng({id:'wt85',pre:'w8-',max:85,note:'максимум +85 °C'})}):null;
/* EVI diagram, reference quality */
var Eh=lazy(function(){
 var $=function(i){return document.getElementById(i)};
 var svg=$('eh-svg'),loop=$('eh-loop'),br=$('eh-br'),Lm=loop.getTotalLength(),Lb=br.getTotalLength();
 var f;for(f=336;f<=684;f+=18)mk('line',{'class':'fin',x1:f,y1:68,x2:f,y2:112},$('eh-cfin'));
 for(f=296;f<=584;f+=18)mk('line',{'class':'fin',x1:f,y1:428,x2:f,y2:472},$('eh-efin'));
 for(f=236;f<=364;f+=16)mk('line',{'class':'fin',x1:800,y1:f,x2:900,y2:f},$('eh-plates'));
 var A={c1:sOf(loop,Lm,320,90),c2:sOf(loop,Lm,700,90),sp:sOf(loop,Lm,820,150),e1:sOf(loop,Lm,820,220),e2:sOf(loop,Lm,820,380),
  tA:sOf(loop,Lm,714,450),tB:sOf(loop,Lm,686,450),v1:sOf(loop,Lm,600,450),v2:sOf(loop,Lm,280,450),su:sOf(loop,Lm,190,318)};
 var B={t1:sOf(br,Lb,880,176),t2:sOf(br,Lb,880,206),e1:sOf(br,Lb,880,222),e2:sOf(br,Lb,880,378),p:sOf(br,Lb,142,270)};
 function sg(s,a,b){return Math.max(0,Math.min(1,(s-a)/(b-a)))}
 function sm(u){return u*u*(3-2*u)}
 /* T: 0 cold .. .5 warm .. 1 hot; x: vapour share */
 function stM(s,a){var u,TL=.62-.2*a;
  if(s<A.c1)return[1,1];
  if(s<A.c2){u=sg(s,A.c1,A.c2);return u<.2?[1-.38*u/.2,1]:[.62,1-(u-.2)/.8]}
  if(s<A.e1)return[.62,0];
  if(s<A.e2)return[.62-.2*a*sg(s,A.e1,A.e2),0];
  if(s<A.tA)return[TL,0];
  if(s<A.tB){u=sm(sg(s,A.tA,A.tB));return[TL*(1-u),.08+.12*u*(1-.4*a)]}
  if(s<A.v1)return[0,.2-.08*a];
  if(s<A.v2)return[0,.2+.8*sg(s,A.v1,A.v2)];
  if(s<A.su)return[.06,1];
  return null}
 function stB(s){var u;
  if(s<B.t1)return[.62,0];
  if(s<B.t2){u=sm(sg(s,B.t1,B.t2));return[.62-.34*u,.15*u]}
  if(s<B.e1)return[.28,.15];
  if(s<B.e2){u=sg(s,B.e1,B.e2);return[.28+.14*u,.15+.85*u]}
  return[.42,1]}
 function zone(x,y,b){
  if(b){if(x>=846&&y<392)return 3;if(x<150&&y<300&&y>240)return 1;return 0}
  if(Math.hypot(x-190,y-270)<70)return 1;
  if(Math.abs(y-90)<3&&x>=300&&x<=720)return 2;
  if(Math.abs(x-820)<3&&y>=200&&y<=400)return 3;
  if(Math.abs(y-450)<3&&x>=640&&x<=760)return 4;
  if(Math.abs(y-450)<3&&x>=260&&x<640)return 5;return 0}
 var fl=$('eh-flow'),N=60,NB=20,NX=10,pm=[],pb=[],px=[],i,G=.6180339;
 for(i=0;i<N;i++)pm.push(mk('circle',{r:5},fl));for(i=0;i<NB;i++)pb.push(mk('circle',{r:5},fl));for(i=0;i<NX;i++)px.push(mk('circle',{r:5},fl));
 var heat=[],air=[];for(i=0;i<18;i++)heat.push(mk('circle',{r:3},$('eh-heat')));for(i=0;i<16;i++)air.push(mk('circle',{r:3},$('eh-air')));
 function dot(d,q,T,x,k,op){var c=tc(T);d.setAttribute('cx',q.x.toFixed(1));d.setAttribute('cy',q.y.toFixed(1));d.setAttribute('opacity',op.toFixed(2));
  if(((k*G)%1)<x){d.setAttribute('r',4.5);d.setAttribute('fill','none');d.setAttribute('stroke',c);d.setAttribute('stroke-width',2.2)}
  else{d.setAttribute('r',5.5);d.setAttribute('fill',c);d.setAttribute('stroke','none')}}
 var comps=svg.querySelectorAll('.comp'),badges=svg.querySelectorAll('.badge'),pop=$('pop-evihp'),steps=pop.querySelectorAll('.astp'),
  injB=pop.querySelectorAll('[data-inj]'),rot=$('eh-rot'),port=$('eh-port'),trv2=$('eh-trv2'),injl=$('eh-injlbl');
 var zc={1:'var(--hot)',2:'var(--warm)',3:'var(--warm)',4:'var(--cold)',5:'var(--cold)'};
 var step=1,stT=0,on=1,a=1,ph=0,tt=0,STAGE=6,v=Lm/15;
 function setStep(n){step=n;stT=0;svg.style.setProperty('--zone',zc[n]);var j;
  for(j=0;j<comps.length;j++)comps[j].classList.toggle('active',+comps[j].getAttribute('data-k')===n);
  for(j=0;j<badges.length;j++)badges[j].classList.toggle('active',+badges[j].getAttribute('data-k')===n);
  for(j=0;j<steps.length;j++){steps[j].setAttribute('aria-pressed',+steps[j].getAttribute('data-k')===n?'true':'false');steps[j].style.setProperty('--p',0)}}
 function setInj(x){on=x;for(var j=0;j<injB.length;j++)injB[j].setAttribute('aria-pressed',+injB[j].getAttribute('data-inj')===x?'true':'false');
  steps[2].classList.toggle('dim',!x);trv2.classList.toggle('off',!x);injl.textContent=x?'пара в компресор':'впорскування вимкнено'}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){setStep(+this.getAttribute('data-k'))});
 for(i=0;i<injB.length;i++)injB[i].addEventListener('click',function(){setInj(+this.getAttribute('data-inj'))});
 function render(){var k,s,q,st,z;
  for(k=0;k<N;k++){s=((k/N)*Lm+tt*v)%Lm;q=loop.getPointAtLength(s);st=stM(s,a);
   if(!st){pm[k].setAttribute('opacity',0);continue}
   z=zone(q.x,q.y,0);dot(pm[k],q,st[0],st[1],k,z===step?1:.6)}
  for(k=0;k<NB;k++){s=((k/NB)*Lb+tt*v*.8)%Lb;q=br.getPointAtLength(s);st=stB(s);
   z=zone(q.x,q.y,1);dot(pb[k],q,st[0],st[1],k+7,(z===step?1:.6)*a*(s>B.p-6?0:1))}
  /* extra mass from injection rides compressor -> condenser -> split */
  for(k=0;k<NX;k++){s=((k/NX+.5/NX)*A.sp+tt*v)%A.sp;q=loop.getPointAtLength(s);st=stM(s,a);
   z=zone(q.x,q.y,0);dot(px[k],q,st[0],st[1],k+3,(z===step?1:.6)*a*(s<6?0:1))}
  for(k=0;k<heat.length;k++){var p=((k*.37)+tt*.35)%1,x=340+(k%9)*42+(k>8?21:0);
   heat[k].setAttribute('cx',x);heat[k].setAttribute('cy',(54-p*44).toFixed(1));heat[k].setAttribute('fill',tc(.78+.2*p));
   heat[k].setAttribute('opacity',((k<9?1:a)*.9*Math.min(1,(1-p)*3,p*6)).toFixed(2))}
  for(k=0;k<air.length;k++){var pa=((k*.41)+tt*.3)%1,xa=300+(k%8)*38+(k>7?19:0);
   air[k].setAttribute('cx',xa);air[k].setAttribute('cy',(348+pa*66).toFixed(1));air[k].setAttribute('fill',mix(hex(C.warm),hex(C.cold),.35+.65*pa));
   air[k].setAttribute('opacity',(.85*Math.min(1,(1-pa)*4,pa*5)).toFixed(2))}
  rot.setAttribute('transform','rotate('+((tt*220)%360).toFixed(1)+' 190 270)');
  port.setAttribute('fill',a>.5?C.warm:C.line);
  var b=pop.querySelector('.astp[aria-pressed="true"]');if(b)b.style.setProperty('--p',Math.min(1,stT/STAGE).toFixed(3))}
 setStep(1);setInj(1);
 return{tick:function(dt){tt+=dt;stT+=dt;a+=(on-a)*Math.min(1,dt*2.5);if(stT>=STAGE)setStep(step%5+1);render()},render:render}
});
/* R290 natural refrigerant */
var Rp=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-rp'),steps=pop.querySelectorAll('.astp'),i;
 var bg=$('rp-bg'),fg=$('rp-fg'),st=$('rp-stat');
 /* propane molecule */
 var M=mk('g',{},fg),CX=220,CY=210;
 var Cp=[[-70,18],[0,-18],[70,18]],Hp=[[-70,18,-118,-6],[-70,18,-104,62],[-70,18,-54,66],[0,-18,-30,-62],[0,-18,30,-62],[70,18,118,-6],[70,18,104,62],[70,18,54,66]];
 var bonds=mk('g',{},M),atoms=mk('g',{},M);
 mk('path',{d:'M-70,18 L0,-18 L70,18',fill:'none','stroke-width':5,stroke:'var(--mut)'},bonds);
 Hp.forEach(function(h){mk('path',{d:'M'+h[0]+','+h[1]+' L'+h[2]+','+h[3],'stroke-width':3,stroke:'var(--mut)'},bonds)});
 var cs=Cp.map(function(c){var g=mk('g',{},atoms);var o=mk('circle',{cx:c[0],cy:c[1],r:24},g);mk('text',{x:c[0],y:c[1]+7,'text-anchor':'middle',style:'font:800 19px Manrope,sans-serif;fill:var(--on)'},g).textContent='C';return o});
 var hs=Hp.map(function(h){var g=mk('g',{},atoms);var o=mk('circle',{cx:h[2],cy:h[3],r:15,stroke:'var(--line)','stroke-width':2,fill:'var(--card)'},g);mk('text',{x:h[2],y:h[3]+5,'text-anchor':'middle',style:'font:700 13px Manrope,sans-serif',fill:'var(--ink)'},g).textContent='H';return o});
 mk('text',{x:CX,y:340,'text-anchor':'middle',style:'font:800 26px Manrope,sans-serif',fill:'var(--ink)'},bg).textContent='C₃H₈';
 mk('text',{x:CX,y:364,'text-anchor':'middle','class':'side',style:'font-size:14px'},bg).textContent='пропан, природний газ';
 function badge(x,lab,val){var g=mk('g',{},fg);var r=mk('rect',{x:x,y:390,width:110,height:52,rx:12,'stroke-width':1.5},g);
  mk('text',{x:x+55,y:410,'text-anchor':'middle','class':'side',style:'font-size:12.5px'},g).textContent=lab;
  var t=mk('text',{x:x+55,y:433,'text-anchor':'middle',style:'font:800 18px Manrope,sans-serif'},g);t.textContent=val;return{g:g,r:r,t:t}}
 var bG=badge(105,'GWP','3'),bO=badge(225,'ODP','0');
 /* GWP bars */
 var X0=560,W=340,MAX=2100;function bw(v){return Math.max(3,W*v/MAX)}
 mk('text',{x:480,y:96,'class':'name',style:'font-size:18px'},bg).textContent='Потенціал глобального потепління, GWP';
 mk('text',{x:480,y:118,'class':'side',style:'font-size:13px'},bg).textContent='скільки кг CO₂ дорівнює витоку 1 кг холодоагенту';
 var D=[['R410A',2088,'hot'],['R32',675,'warm'],['R290',3,'ok']],rows=[];
 D.forEach(function(d,k){var y=170+k*90;
  mk('text',{x:480,y:y+20,style:'font:800 20px Manrope,sans-serif',fill:'var(--ink)'},bg).textContent=d[0];
  mk('rect',{x:X0,y:y,width:W,height:28,rx:14,fill:'var(--track)'},bg);
  var b=mk('rect',{x:X0,y:y,height:28,rx:14},fg),v=mk('text',{y:y+20,style:'font:800 17px Manrope,sans-serif'},fg);
  var s=mk('text',{x:X0,y:y+52,'class':'side',style:'font-size:13px'},fg);rows.push({b:b,v:v,s:s,d:d,f:0,y:y})});
 rows[0].s.textContent='≈ 2 т CO₂ на 1 кг';rows[1].s.textContent='≈ 0,7 т CO₂ на 1 кг';rows[2].s.textContent='3 кг CO₂ на 1 кг: у 225 разів менше, ніж R32';
 var T=21,t=0,last=0,ang=0;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){var k=+this.getAttribute('data-k');t=(k-1)*T/3+.01;last=t;rows.forEach(function(r,j){r.f=j<k-1?1:0})});
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  if(t<.05)rows.forEach(function(r){r.f=0});
  rows.forEach(function(r,j){if(j<p-1)r.f=1;else if(j===p-1)r.f=Math.min(1,r.f+dt*.9);else r.f=0;
   var e=r.f*r.f*(3-2*r.f),val=Math.round(r.d[1]*e),w=bw(r.d[1])*e,col=C[r.d[2]],cur=j===p-1;
   r.b.setAttribute('width',w.toFixed(1));r.b.setAttribute('fill',col);r.b.setAttribute('opacity',r.f>0?(cur?1:.55):0);
   r.v.setAttribute('x',(X0+Math.max(w,4)+10).toFixed(1));r.v.textContent=r.f>0?String(val):'';r.v.setAttribute('fill',col);
   if(j===0&&w>W-60){r.v.setAttribute('x',(X0+w-12).toFixed(1));r.v.setAttribute('text-anchor','end');r.v.setAttribute('fill','#fff')}else r.v.setAttribute('text-anchor','start');
   r.s.setAttribute('fill',C.mut);r.s.setAttribute('opacity',r.f>.9?1:0)});
  ang+=dt*(p===3?40:14);var bob=Math.sin(t*2)*4;M.setAttribute('transform','translate('+CX+','+(CY+bob).toFixed(1)+') rotate('+(Math.sin(ang/30)*6).toFixed(2)+')');
  cs.forEach(function(c){c.setAttribute('fill',p===3?C.ok:C.mut)});
  var on=p===3;[bG,bO].forEach(function(b){b.r.setAttribute('fill',on?mix(hex(C.box),hex(C.ok),.18):'var(--card)');b.r.setAttribute('stroke',on?C.ok:'var(--line)');b.t.setAttribute('fill',on?C.ok:C.mut)});
  st.textContent=p===1?'старі системи':p===2?'сучасний фреон':'природний холодоагент';st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o?'true':'false');steps[k].style.setProperty('--p',o?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* operating range */
var Ra=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-rngat'),steps=pop.querySelectorAll('.astp'),i;
 var sc=$('ra-scene'),sl=$('ra-scale');
 /* house */
 mk('path',{d:'M90,250 L190,180 L290,250 V380 H90 Z',fill:'var(--card)',stroke:'var(--line)','stroke-width':2,'stroke-linejoin':'round'},sc);
 var win=mk('rect',{x:160,y:280,width:60,height:50,rx:4,'stroke-width':2,stroke:'var(--line)'},sc);
 mk('path',{d:'M190,280 V330 M160,305 H220',stroke:'var(--line)','stroke-width':2},sc);
 var room=mk('text',{x:190,y:366,'text-anchor':'middle',style:'font:700 13px Manrope,sans-serif'},sc);
 /* outdoor unit */
 mk('rect',{x:320,y:270,width:96,height:110,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},sc);
 mk('circle',{cx:368,cy:310,r:30,fill:'none',stroke:'var(--line)','stroke-width':2},sc);
 var fan=mk('g',{},sc);for(i=0;i<3;i++)mk('path',{d:'M368,310 q10,-13 1,-27 q-10,7 -1,27',fill:'var(--mut)',transform:'rotate('+i*120+' 368 310)'},fan);
 mk('text',{x:368,y:364,'class':'side','text-anchor':'middle',style:'font-size:13px;font-weight:700'},sc).textContent='ATOM T';
 var pipe='M320,330 H300 V300 H290';mk('path',{d:'M320,320 H290',stroke:'var(--pipe)','stroke-width':6,'stroke-linecap':'round'},sc);
 var pd=[];for(i=0;i<3;i++)pd.push(mk('circle',{r:3.5,cy:320},sc));
 mk('line',{x1:40,x2:440,y1:380,y2:380,stroke:'var(--line)','stroke-width':2},sc);
 /* weather */
 var snow=[];for(i=0;i<26;i++)snow.push(mk('circle',{r:2.4,fill:'#fff',stroke:'#9fb4c4','stroke-width':.8},sc));
 var sun=mk('circle',{cx:390,cy:120,r:24},sc),rays=mk('g',{},sc);for(i=0;i<8;i++)mk('line',{x1:390,y1:84,x2:390,y2:74,'stroke-width':3,'stroke-linecap':'round',transform:'rotate('+i*45+' 390 120)'},rays);
 var bigT=mk('text',{x:70,y:130,style:'font:800 44px Manrope,sans-serif'},sc);
 var mode=mk('g',{},sc),mr=mk('rect',{x:70,y:146,height:30,rx:15},mode),mt=mk('text',{x:84,y:166,style:'font:800 15px Manrope,sans-serif'},mode);
 /* scale */
 var X0=500,X1=920,TMIN=-40,TMAX=60;function X(T){return X0+(T-TMIN)/(TMAX-TMIN)*(X1-X0)}
 mk('text',{x:X0,y:96,'class':'name',style:'font-size:18px'},sl).textContent='Температура надворі';
 var mline=mk('line',{y1:120,y2:300,'stroke-width':2.5,opacity:.6},sl);
 function band(y,a,b,col,lab,rng){mk('rect',{x:X0,y:y,width:X1-X0,height:26,rx:13,fill:'var(--track)'},sl);
  var r=mk('rect',{x:X(a),y:y,width:X(b)-X(a),height:26,rx:13,fill:col},sl);
  mk('text',{x:X0,y:y-8,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},sl).textContent=lab;
  mk('text',{x:X1,y:y-8,'class':'side','text-anchor':'end',style:'font-size:14px'},sl).textContent=rng;return r}
 var bH=band(150,-20,27,'var(--warm)','Обігрів','−20…+27 °C'),bC=band(230,-15,55,'var(--cold)','Охолодження','−15…+55 °C');
 [-20,0,27,55].forEach(function(T){mk('line',{x1:X(T),x2:X(T),y1:266,y2:276,stroke:'var(--mut)','stroke-width':1.5},sl);
  mk('text',{x:X(T),y:294,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent=(T>0?'+':T<0?'−':'')+Math.abs(T)});
 var both=mk('rect',{x:X(-15),y:310,width:X(27)-X(-15),height:6,rx:3},sl);
 mk('text',{x:(X(-15)+X(27))/2,y:336,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent='обидва режими';
 var mdot=mk('circle',{r:9,stroke:'#fff','stroke-width':3},sl),mlab=mk('text',{y:116,'text-anchor':'middle',style:'font:800 15px Manrope,sans-serif'},sl);
 var hOk=mk('text',{x:X0,y:390,style:'font:700 15px Manrope,sans-serif'},sl),cOk=mk('text',{x:X0,y:416,style:'font:700 15px Manrope,sans-serif'},sl);
 /* temperature profile */
 var K=[[0,10],[3.2,-20],[5.2,-20],[10,10],[13.2,55],[15.2,55],[20,10]],TT=20,t=0,st=$('ra-stat'),ang=0,last=0;
 function temp(x){for(var j=1;j<K.length;j++)if(x<=K[j][0]){var u=(x-K[j-1][0])/(K[j][0]-K[j-1][0]);u=u*u*(3-2*u);return K[j-1][1]+(K[j][1]-K[j-1][1])*u}return 10}
 function ph(T){return T<=-16?1:T>=35?3:2}
 var jump={1:4.2,2:0.2,3:14.2};
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=jump[+this.getAttribute('data-k')];last=t});
 function fmt(T){var r=Math.round(T);return(r>0?'+':r<0?'−':'')+Math.abs(r)+' °C'}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var T=temp(t),p=ph(T),j;
  var u=(T+20)/75,c=tc(u);
  $('ra-s1').setAttribute('stop-color',mix(hex(C.box),hex(T<10?C.cold:C.hot),Math.min(.45,Math.abs(T-10)/60)));$('ra-s2').setAttribute('stop-color',C.box);
  bigT.textContent=fmt(T);bigT.setAttribute('fill',c);
  var heat=T<18;mr.setAttribute('fill',heat?C.warm:C.cold);mt.setAttribute('fill','#fff');mt.textContent=heat?'Обігрів працює':'Охолодження працює';mr.setAttribute('width',heat?150:190);
  win.setAttribute('fill',mix(hex(C.box),hex(heat?C.warm:C.cold),.35));room.setAttribute('fill',C.ink);room.textContent=heat?'тепло':'прохолодно';
  for(j=0;j<snow.length;j++){var su=((t*.18+j*.071)%1),sx=50+((j*53)%380)+8*Math.sin(t*2+j);snow[j].setAttribute('cx',sx.toFixed(1));snow[j].setAttribute('cy',(76+su*300).toFixed(1));
   snow[j].setAttribute('opacity',T<0?Math.min(1,-T/12)*Math.min(1,(1-su)*4):0)}
  var so=T>20?Math.min(1,(T-20)/20):0;sun.setAttribute('fill',C.warm);sun.setAttribute('opacity',so);rays.setAttribute('stroke',C.warm);rays.setAttribute('opacity',so);rays.setAttribute('transform','rotate('+(t*20%360).toFixed(1)+' 390 120)');
  ang+=dt*500;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 368 310)');
  for(j=0;j<pd.length;j++){var pu=((t*.9+j/3)%1);pd[j].setAttribute('cx',(320-30*pu).toFixed(1));pd[j].setAttribute('fill',heat?C.hot:C.cold)}
  var mx=X(T);mline.setAttribute('x1',mx);mline.setAttribute('x2',mx);mline.setAttribute('stroke',c);mdot.setAttribute('cx',mx);mdot.setAttribute('cy',300);mdot.setAttribute('fill',c);
  mlab.setAttribute('x',Math.max(X0+30,Math.min(X1-30,mx)));mlab.textContent=fmt(T);mlab.setAttribute('fill',c);
  var hon=T>=-20.5&&T<=27.5,con=T>=-15.5&&T<=55.5;
  bH.setAttribute('opacity',hon?1:.35);bC.setAttribute('opacity',con?1:.35);both.setAttribute('fill',C.ok);both.setAttribute('opacity',hon&&con?1:.3);
  hOk.textContent='Обігрів: '+(hon?'доступний ✓':'поза діапазоном');hOk.setAttribute('fill',hon?C.ok:C.mut);
  cOk.textContent='Охолодження: '+(con?'доступне ✓':'поза діапазоном');cOk.setAttribute('fill',con?C.ok:C.mut);
  st.textContent=p===1?'сильний мороз, обігрів працює':p===3?'сильна спека, охолодження працює':'міжсезоння';st.setAttribute('fill',C.mut);
  for(j=0;j<steps.length;j++){var on=+steps[j].getAttribute('data-k')===p;steps[j].setAttribute('aria-pressed',on?'true':'false');steps[j].style.setProperty('--p',on?1:0)}}
 return{tick:function(dt){t+=dt;if(t>=TT){t=0;last=0}render()},render:render}
});
/* combination ratio */
var Ka=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-crat'),steps=pop.querySelectorAll('.astp'),i,j;
 var bg=$('ka-bg'),pp=$('ka-pipes'),fl=$('ka-flow'),fg=$('ka-fg'),pn=$('ka-panel'),st=$('ka-stat'),tm=$('ka-time');
 /* ODU */
 mk('rect',{x:40,y:150,width:130,height:200,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:105,y:116,'class':'name','text-anchor':'middle',style:'font-size:18px'},fg).textContent='ATOM T 16 кВт';
 mk('text',{x:105,y:136,'class':'side','text-anchor':'middle',style:'font-size:13px'},fg).textContent='індекс 160';
 mk('circle',{cx:105,cy:205,r:36,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M105,205 q12,-15 2,-33 q-12,8 -2,33',fill:'var(--mut)',transform:'rotate('+i*120+' 105 205)'},fan);
 mk('circle',{cx:105,cy:205,r:5,fill:'var(--card)',stroke:'var(--mut)','stroke-width':2},fg);
 mk('text',{x:52,y:290,'class':'side',style:'font-size:12px'},fg).textContent='потужність у роботі';
 mk('rect',{x:52,y:298,width:106,height:9,rx:4.5,fill:'var(--track)'},fg);var og=mk('rect',{x:52,y:298,height:9,rx:4.5},fg);
 var ov=mk('text',{x:105,y:332,'text-anchor':'middle',style:'font:800 16px Manrope,sans-serif'},fg);
 /* building 2 x 4 */
 var BX=250,BY=100,RW=100,RH=150,rooms=[];
 mk('path',{d:'M'+(BX-8)+','+BY+' H'+(BX+4*RW+8),stroke:'var(--mut)','stroke-width':4},bg);
 var IX=[28,28,22,28,22,28,22,28],CUM=[0];IX.forEach(function(v,q){CUM.push(CUM[q]+v)});var peaks=[.15,.3,.55,.8,.2,.45,.7,.9],names=['схід','схід','південь','захід','схід','офіс','південь','захід'];
 for(i=0;i<8;i++){var rx=BX+(i%4)*RW,ry=BY+Math.floor(i/4)*RH;
  var r=mk('rect',{x:rx,y:ry,width:RW,height:RH,stroke:'var(--line)','stroke-width':2},bg);
  var iu=mk('g',{},fg);mk('rect',{x:rx+RW/2-28,y:ry+14,width:56,height:14,rx:4,fill:'var(--card)',stroke:'var(--brand)','stroke-width':1.5},iu);
  mk('text',{x:rx+RW/2,y:ry+46,'text-anchor':'middle','class':'side',style:'font-size:12px'},iu).textContent=String(IX[i]);
  var air=[];for(j=0;j<4;j++)air.push(mk('circle',{r:2.4},fg));
  mk('text',{x:rx+10,y:ry+RH-30,'class':'side',style:'font-size:11.5px'},fg).textContent=names[i];
  mk('rect',{x:rx+10,y:ry+RH-22,width:RW-20,height:7,rx:3.5,fill:'var(--track)'},fg);var lb=mk('rect',{x:rx+10,y:ry+RH-22,height:7,rx:3.5},fg);
  var d='M170,250 H215 V'+(ry+21)+' H'+(rx+RW/2-28);
  var pl=mk('path',{d:d,fill:'none',stroke:'var(--pipe)','stroke-width':4,'stroke-linejoin':'round','stroke-linecap':'round'},pp);
  var p=mk('path',{d:d,fill:'none'},pp),L=p.getTotalLength(),ds=[];for(j=0;j<Math.ceil(L/34);j++)ds.push(mk('circle',{r:3.2},fl));
  rooms.push({r:r,iu:iu,air:air,lb:lb,pl:pl,p:p,L:L,ds:ds,off:0,x:rx,y:ry,pk:peaks[i],use:i!==5||true})}
 /* panel: ratio gauge */
 var PX=690,PW=230;
 mk('text',{x:PX,y:112,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},pn).textContent='Коефіцієнт комбінації';
 var big=mk('text',{x:PX,y:150,style:'font:800 30px Manrope,sans-serif'},pn);
 function gx(r){return PX+PW*r/2}
 mk('rect',{x:PX,y:164,width:PW,height:12,rx:6,fill:'var(--track)'},pn);
 var zs=mk('rect',{x:gx(.5),y:164,width:gx(1.3)-gx(.5),height:12,opacity:.25},pn),zo=mk('rect',{x:gx(1.3),y:164,width:0,height:12,opacity:0},pn);
 var gv=mk('rect',{x:PX,y:164,height:12,rx:6},pn);
 [[0,'0'],[.5,'50'],[1,'100'],[1.3,'130'],[2,'200 %']].forEach(function(q){mk('path',{d:'M'+gx(q[0])+',180 v6',stroke:'var(--mut)','stroke-width':1.5},pn);
  mk('text',{x:gx(q[0]),y:200,'text-anchor':q[0]===2?'end':'middle','class':'side',style:'font-size:12px'},pn).textContent=q[1]});
 /* panel: day chart */
 var CY=238,CH=118;
 mk('rect',{x:PX,y:CY,width:PW,height:CH,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':1.5},pn);
 mk('text',{x:PX,y:CY-8,'class':'side',style:'font-size:12.5px'},pn).textContent='навантаження за день';
 function cy(v){return CY+CH-12-(CH-36)*v/2}
 var lInst=mk('path',{d:'M'+(PX+10)+','+cy(1.29)+' H'+(PX+PW-10),'stroke-width':1.5,'stroke-dasharray':'2 4',fill:'none'},pn);
 var lOdu=mk('path',{d:'M'+(PX+10)+','+cy(1)+' H'+(PX+PW-10),'stroke-width':1.5,'stroke-dasharray':'6 4',fill:'none'},pn);
 var tInst=mk('text',{x:PX+PW-12,y:cy(1.29)-4,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},pn);tInst.textContent='під’єднано 129 %';
 var tOdu=mk('text',{x:PX+PW-12,y:cy(1)+15,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},pn);tOdu.textContent='зовнішній блок 100 %';
 var dem=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round','stroke-linejoin':'round'},pn);
 /* panel: conditions */
 var conds=['повітряні блоки: 50–130 %','з гідромодулем: 50–100 %','до 9 блоків (16 кВт)','4 / 6 / 7 блоків: 8 / 10 / 12 кВт'],CL=[];
 conds.forEach(function(c,n){var y=384+n*23;var b=mk('circle',{cx:PX+8,cy:y-5,r:8},pn),k=mk('path',{d:'M'+(PX+4)+','+(y-5)+' l3,3 l5,-6','stroke-width':2,fill:'none','stroke-linecap':'round'},pn);
  var tx2=mk('text',{x:PX+24,y:y,style:'font:600 13px Manrope,sans-serif'},pn);tx2.textContent=c;CL.push({b:b,k:k,t:tx2})});
 function g(x,m,s){return Math.exp(-Math.pow((x-m)/s,2))}
 function load(o,d){return .12+.7*g(d,o.pk,.16)}
 var MX=0;for(var x=0;x<=1;x+=.01){var s0=0;rooms.forEach(function(o){s0+=load(o,x)});MX=Math.max(MX,s0/4)}var KS=.93/MX;
 function demand(d){var s=0;rooms.forEach(function(o){s+=load(o,d)});return s/4*KS}
 var T=24,t=0,last=0,ang=0;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function ease(x){x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var n=p===1?Math.min(8,Math.floor(u/.7*8+1e-6)+(u>0?1:0)):8;if(p===1&&u<.02)n=0;var e=p===1?Math.min(1,u/.75):1;
  var ratio=CUM[p===1?n:8]/160;
  var d=p===2?u:p===3?.55:.5,Dm=p===1?Math.min(ratio*.45,.9):demand(d);
  /* time */
  var hh=8+12*d,hs=Math.floor(hh),ms=Math.floor((hh-hs)*6)*10;tm.textContent=p===2?('0'+hs).slice(-2)+':'+('0'+ms).slice(-2):'';tm.setAttribute('fill',C.ink);
  rooms.forEach(function(o,m){var on=m<n,l=on?(p===1?.45:load(o,d)*KS):0;
   o.iu.setAttribute('opacity',on?1:.15);o.pl.setAttribute('opacity',on?1:.25);
   o.r.setAttribute('fill',on?mix(hex(C.box),hex(C.cold),.05+.22*l):C.box);
   o.lb.setAttribute('width',((RW-20)*Math.min(1,l)).toFixed(1));o.lb.setAttribute('fill',mix(hex(C.cold),hex(C.hot),Math.min(1,l)));
   for(k=0;k<o.air.length;k++){var w=(t*(.4+.9*l)+(k%2)*.5)%1;o.air[k].setAttribute('cx',(o.x+RW/2-18+k*12).toFixed(1));o.air[k].setAttribute('cy',(o.y+56+w*44).toFixed(1));
    o.air[k].setAttribute('fill',C.cold);o.air[k].setAttribute('opacity',on?(Math.min(1,(1-w)*3)*(.2+.8*l)).toFixed(2):0)}
   o.off+=dt*(30+140*l);for(k=0;k<o.ds.length;k++){var s=(o.off+k*34)%(o.ds.length*34);if(!on||s>o.L||l<.05){o.ds[k].setAttribute('opacity',0);continue}
    var q=o.p.getPointAtLength(s);o.ds[k].setAttribute('cx',q.x.toFixed(1));o.ds[k].setAttribute('cy',q.y.toFixed(1));o.ds[k].setAttribute('fill',C.cold);o.ds[k].setAttribute('opacity',(.3+.6*l).toFixed(2))}});
  ang+=dt*(100+600*Dm);fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 105 205)');
  og.setAttribute('width',(106*Math.min(1,Dm)).toFixed(1));og.setAttribute('fill',mix(hex(C.cold),hex(C.hot),Dm));ov.textContent=Math.round(Dm*100)+' %';ov.setAttribute('fill',C.ink);
  big.textContent=Math.round(ratio*100)+' %';big.setAttribute('fill',C.brand);
  zs.setAttribute('fill',C.brand);zo.setAttribute('fill',C.warm);gv.setAttribute('width',(PW*ratio/2).toFixed(1));gv.setAttribute('fill',C.brand);
  lInst.setAttribute('stroke',C.mut);lOdu.setAttribute('stroke',C.ink);tInst.setAttribute('fill',C.mut);tOdu.setAttribute('fill',C.ink);
  var a='',dd=p===1?0:p===2?u:1;for(var x2=0;x2<=dd+1e-9;x2+=.01){a+=(a?'L':'M')+(PX+10+(PW-20)*x2).toFixed(1)+','+cy(demand(x2)).toFixed(1)}
  dem.setAttribute('d',p===1?'':a);dem.setAttribute('stroke',C.brand);
  CL.forEach(function(c,m){var on=p===3&&u>.1+m*.18;c.b.setAttribute('fill',on?C.ok:C.track);c.k.setAttribute('stroke',on?'#fff':'none');c.t.setAttribute('fill',on?C.ink:C.mut)});
  st.textContent=p===1?'під’єднано '+n+' з 8 блоків, індекс '+CUM[n]+' з 160':p===2?'у роботі '+Math.round(Dm*100)+' % потужності зовнішнього блока':'з гідромодулем до 100 %';
  st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o2=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o2?'true':'false');steps[k].style.setProperty('--p',o2?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* Atom T + hydro module */
var Hm=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-hmat'),steps=pop.querySelectorAll('.astp'),i;
 var bg=$('hm-bg'),pp=$('hm-pipes'),fl=$('hm-flow'),fg=$('hm-fg'),st=$('hm-stat');
 /* ODU */
 mk('rect',{x:40,y:200,width:130,height:150,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('circle',{cx:105,cy:262,r:38,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M105,262 q12,-15 2,-34 q-12,8 -2,34',fill:'var(--mut)',transform:'rotate('+i*120+' 105 262)'},fan);
 mk('text',{x:105,y:190,'class':'name','text-anchor':'middle',style:'font-size:17px'},fg).textContent='ATOM T';
 mk('text',{x:105,y:334,'class':'side','text-anchor':'middle',style:'font-size:12.5px'},fg).textContent='12 / 16 кВт';
 /* building */
 mk('path',{d:'M250,64 H930',stroke:'var(--mut)','stroke-width':4},bg);
 mk('path',{d:'M250,64 V440 M930,64 V440 M250,440 H930',stroke:'var(--line)','stroke-width':2,fill:'none'},bg);
 mk('path',{d:'M250,236 H930',stroke:'var(--line)','stroke-width':2},bg);
 mk('path',{d:'M476,64 V236 M703,64 V236',stroke:'var(--line)','stroke-width':2},bg);
 var rooms=[];['касетний','канальний','настінний'].forEach(function(n,k){var x=250+k*227;
  var r=mk('rect',{x:x+1,y:65,width:225,height:170},bg);
  var ux=x+113,u=mk('g',{},fg);
  if(k===0){mk('rect',{x:ux-34,y:80,width:68,height:16,rx:4,fill:'var(--card)',stroke:'var(--brand)','stroke-width':1.6},u)}
  else if(k===1){mk('rect',{x:ux-44,y:72,width:88,height:20,rx:3,fill:'var(--card)',stroke:'var(--brand)','stroke-width':1.6},u);mk('path',{d:'M'+(ux+44)+',82 h14 v14',fill:'none',stroke:'var(--brand)','stroke-width':1.6},u)}
  else{mk('rect',{x:ux-40,y:78,width:80,height:24,rx:8,fill:'var(--card)',stroke:'var(--brand)','stroke-width':1.6},u)}
  mk('text',{x:x+14,y:222,'class':'side',style:'font-size:12.5px'},fg).textContent=n;
  var air=[];for(var j=0;j<5;j++)air.push(mk('circle',{r:2.5},fl));rooms.push({r:r,ux:ux,air:air,u:u})});
 /* refrigerant pipes */
 function pth(d){mk('path',{d:d,fill:'none',stroke:'var(--pipe)','stroke-width':5,'stroke-linejoin':'round','stroke-linecap':'round'},pp);var p=mk('path',{d:d,fill:'none'},pp),L=p.getTotalLength(),ds=[];for(var k=0;k<Math.ceil(L/30);k++)ds.push(mk('circle',{r:3.2},fl));return{p:p,L:L,ds:ds,off:0}}
 var trunk=pth('M170,280 H215 V150');
 var air=[pth('M215,150 V118 H'+rooms[0].ux+' V100'),pth('M215,118 H'+rooms[1].ux+' V94'),pth('M215,118 H'+rooms[2].ux+' V104')];
 var hyd=pth('M215,280 V330 H300');
 /* hydro module */
 mk('rect',{x:300,y:270,width:110,height:140,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 for(i=0;i<5;i++)mk('path',{d:'M318,'+(300+i*12)+' h74',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:355,y:262,'class':'name','text-anchor':'middle',style:'font-size:15px'},fg).textContent='гідромодуль';
 var tW=mk('text',{x:355,y:392,'text-anchor':'middle',style:'font:800 16px Manrope,sans-serif'},fg);
 /* water: floor + DHW */
 function wp(d){mk('path',{d:d,fill:'none',stroke:'var(--pipe)','stroke-width':5,'stroke-linejoin':'round'},pp);var p=mk('path',{d:d,fill:'none'},pp),L=p.getTotalLength(),ds=[];for(var k=0;k<Math.ceil(L/28);k++)ds.push(mk('circle',{r:3.2},fl));return{p:p,L:L,ds:ds,off:0}}
 var w0=wp('M410,318 H430');var wF=wp('M430,318 V420 H490 V380 H530 V420 H570 V380 H610 V420 H650 V380 H690 V420 H710');
 var wD=wp('M430,318 V262 H795 V300');var VX=430,VY=318;
 mk('text',{x:480,y:372,'class':'side',style:'font-size:12.5px'},fg).textContent='тепла підлога або радіатори';
 var TX=750,TY=300,TW=90,TH=110;mk('rect',{x:TX,y:TY,width:TW,height:TH,rx:14,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 var tf=mk('rect',{x:TX+3,width:TW-6,rx:11,opacity:.35},fg);
 mk('text',{x:TX+TW/2,y:TY+TH+20,'class':'side','text-anchor':'middle',style:'font-size:12.5px;font-weight:700'},fg).textContent='бойлер ГВП';
 mk('path',{d:'M'+(VX-12)+','+(VY-8)+' L'+VX+','+VY+' L'+(VX-12)+','+(VY+8)+'Z M'+VX+','+VY+' L'+(VX-8)+','+(VY-12)+' L'+(VX+8)+','+(VY-12)+'Z M'+VX+','+VY+' L'+(VX-8)+','+(VY+12)+' L'+(VX+8)+','+(VY+12)+'Z',fill:'var(--card)',stroke:'var(--ink)','stroke-width':1.8,'stroke-linejoin':'round'},fg);var vp=mk('path',{'stroke-width':4,'stroke-linecap':'round'},fg);
 var floor=mk('rect',{x:251,y:425,width:678,height:14,opacity:0},bg);
 var T=24,t=0,last=0,ang=0,hw=.3;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function run(P,on,col,sp,dt){P.off+=dt*sp;for(var k=0;k<P.ds.length;k++){var s=(P.off+k*30)%(P.ds.length*30);if(!on||s>P.L){P.ds[k].setAttribute('opacity',0);continue}
  var q=P.p.getPointAtLength(s);P.ds[k].setAttribute('cx',q.x.toFixed(1));P.ds[k].setAttribute('cy',q.y.toFixed(1));P.ds[k].setAttribute('fill',col);P.ds[k].setAttribute('opacity',.9)}}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var aOn=p!==2,hOn=p!==1,hot=C.hot,wc=tc(.8);
  var toD=hOn&&u>.5;if(t<.05)hw=.3;if(toD)hw=Math.min(1,hw+dt*.12);
  ang+=dt*(p===3?650:420);fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 105 262)');
  run(trunk,true,hot,90,dt);air.forEach(function(P){run(P,aOn,hot,90,dt)});run(hyd,hOn,hot,90,dt);run(w0,hOn,wc,70,dt);run(wF,hOn&&!toD,wc,70,dt);run(wD,toD,wc,70,dt);vp.setAttribute('d',toD?'M'+VX+','+VY+' V'+(VY-18):'M'+VX+','+VY+' V'+(VY+18));vp.setAttribute('stroke',C.brand);vp.setAttribute('opacity',hOn?1:.3);
  rooms.forEach(function(o,m){o.r.setAttribute('fill',mix(hex(C.box),hex(C.warm),aOn?.18:.03));o.u.setAttribute('opacity',aOn?1:.35);
   for(k=0;k<o.air.length;k++){var w=(t*.8+k*.2)%1;o.air[k].setAttribute('cx',(o.ux-24+k*12).toFixed(1));o.air[k].setAttribute('cy',(112+w*80).toFixed(1));o.air[k].setAttribute('fill',C.warm);o.air[k].setAttribute('opacity',aOn?(Math.min(1,(1-w)*3)*.8).toFixed(2):0)}});
  floor.setAttribute('fill',C.warm);floor.setAttribute('opacity',hOn&&!toD?.25:0);
  tW.textContent=hOn?'25…60 °C':'';tW.setAttribute('fill',C.warm);
  var fh=(TH-6)*hw;tf.setAttribute('y',(TY+TH-3-fh).toFixed(1));tf.setAttribute('height',fh.toFixed(1));tf.setAttribute('fill',tc(.4+.55*hw));
  st.textContent=p===1?'повітряні блоки працюють':(toD?'клапан: бойлер ГВП':'клапан: тепла підлога')+(p===3?', повітряні блоки працюють':'');st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o?'true':'false');steps[k].style.setProperty('--p',o?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* Quantum: 400 Pa static pressure */
var Qp=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-qp'),steps=pop.querySelectorAll('.astp'),i;
 var bg=$('qp-bg'),fl=$('qp-flow'),fg=$('qp-fg'),st=$('qp-stat');
 /* hall */
 mk('path',{d:'M40,96 H920',stroke:'var(--mut)','stroke-width':4},bg);
 mk('path',{d:'M40,96 V420 H920 V96',fill:'none',stroke:'var(--line)','stroke-width':2},bg);
 var zone=mk('g',{},bg);
 /* unit */
 mk('rect',{x:60,y:112,width:130,height:62,rx:6,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('circle',{cx:105,cy:143,r:22,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M105,143 q7,-9 1,-19 q-7,5 -1,19',fill:'var(--mut)',transform:'rotate('+i*120+' 105 143)'},fan);
 mk('text',{x:125,y:194,'text-anchor':'middle','class':'name',style:'font-size:14px'},fg).textContent='канальний блок';
 /* duct trunk and branches */
 var DY=135,GX=[260,370,480,590,700,810],need=[60,120,180,250,320,390];
 mk('path',{d:'M190,'+(DY-14)+' H860 V'+(DY+14)+' H190 Z',fill:'var(--card)',stroke:'var(--ink)','stroke-width':1.8},bg);
 var trunk=mk('path',{d:'M190,'+DY+' H850',fill:'none'},fl),TL=trunk.getTotalLength(),td=[];for(i=0;i<26;i++)td.push(mk('circle',{r:3.2},fl));
 var G=GX.map(function(x,k){mk('path',{d:'M'+(x-10)+','+(DY+14)+' V176 H'+(x+10)+' V'+(DY+14),fill:'var(--card)',stroke:'var(--ink)','stroke-width':1.6},bg);
  mk('rect',{x:x-20,y:176,width:40,height:6,rx:2,fill:'var(--ink)'},bg);
  var ds=[];for(var j=0;j<5;j++)ds.push(mk('circle',{r:2.6},fl));
  var bar=mk('rect',{x:x-26,y:414,width:52,height:0,rx:4},fg);mk('rect',{x:x-26,y:330,width:52,height:84,rx:4,fill:'none',stroke:'var(--line)','stroke-width':1.2},bg);
  var t=mk('text',{x:x,y:322,'text-anchor':'middle','class':'side',style:'font-size:12px'},fg);t.textContent='~'+need[k]+' Па';
  var ok=mk('text',{x:x,y:438,'text-anchor':'middle',style:'font:800 13px Manrope,sans-serif'},fg);
  return{x:x,ds:ds,bar:bar,ok:ok,n:need[k]}});
 mk('text',{x:56,y:360,'class':'side',style:'font-size:12.5px'},bg).textContent='потрібний тиск';
 mk('text',{x:56,y:376,'class':'side',style:'font-size:12.5px'},bg).textContent='до решітки, умовно';
 /* pressure gauge */
 var PX=230,PW=580,PY=262;function gx(v){return PX+PW*v/400}
 mk('text',{x:PX,y:PY-12,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},fg).textContent='Статичний тиск блока';
 var pv=mk('text',{x:PX+PW,y:PY-12,'text-anchor':'end',style:'font:800 18px Manrope,sans-serif'},fg);
 mk('rect',{x:PX,y:PY,width:PW,height:12,rx:6,fill:'var(--track)'},fg);var nom=mk('rect',{x:gx(200),y:PY,width:gx(300)-gx(200),height:12,opacity:.25},fg);
 var pb=mk('rect',{x:PX,y:PY,height:12,rx:6},fg);
 [0,100,200,300,400].forEach(function(v){mk('text',{x:gx(v),y:PY+28,'text-anchor':v===0?'start':v===400?'end':'middle','class':'side',style:'font-size:11.5px'},fg).textContent=v+(v===400?' Па':'')});
 var T=24,t=0,last=0,ang=0,P=100;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var goal=[100,280,400][p-1];if(t<.05)P=100;P+=(goal-P)*Math.min(1,dt*1.5);var f=P/400,c=tc(.15+.8*f);
  pv.textContent=Math.round(P)+' Па';pv.setAttribute('fill',c);pb.setAttribute('width',(PW*f).toFixed(1));pb.setAttribute('fill',c);nom.setAttribute('fill',C.ok);
  ang+=dt*(250+700*f);fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 105 143)');
  var reach=0;G.forEach(function(g){if(P>=g.n-2)reach=g.x});
  for(k=0;k<td.length;k++){var s=((t*(90+160*f))+k*TL/td.length)%TL,x=190+s;td[k].setAttribute('cx',x.toFixed(1));td[k].setAttribute('cy',DY);td[k].setAttribute('fill',C.cold);
   var a=x<=reach+10?.9:Math.max(0,.9-(x-reach)/120);td[k].setAttribute('opacity',a.toFixed(2))}
  G.forEach(function(g,m){var q=Math.max(0,Math.min(1,P/g.n)),on=P>=g.n-2;
   g.ds.forEach(function(d,j){var w=((t*(.5+.8*q))+j*.2)%1;d.setAttribute('cx',(g.x-8+(j%3)*8).toFixed(1));d.setAttribute('cy',(188+w*40).toFixed(1));d.setAttribute('fill',C.cold);d.setAttribute('opacity',(on?Math.min(1,(1-w)*3)*.85:Math.min(1,(1-w)*3)*.25*q*q).toFixed(2))});
   var h=84*q;g.bar.setAttribute('y',(414-h).toFixed(1));g.bar.setAttribute('height',h.toFixed(1));g.bar.setAttribute('fill',on?C.ok:C.mut);g.bar.setAttribute('opacity',on?.8:.4);
   g.ok.textContent=on?'✓':'мало';g.ok.setAttribute('fill',on?C.ok:C.mut)});
  var n=G.filter(function(g){return P>=g.n-2}).length;
  st.textContent='повітря доходить до '+n+' з 6 решіток';st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o?'true':'false');steps[k].style.setProperty('--p',o?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* Quantum: constant airflow */
var Qf=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-qf'),steps=pop.querySelectorAll('.astp'),i;
 var bg=$('qf-bg'),fl=$('qf-flow'),fg=$('qf-fg'),st=$('qf-stat');
 /* unit with filter */
 mk('rect',{x:60,y:150,width:250,height:120,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:185,y:138,'text-anchor':'middle','class':'name',style:'font-size:15px'},fg).textContent='канальний блок Quantum';
 var fil=mk('rect',{x:78,y:166,width:26,height:88,rx:3,'stroke-width':1.6,stroke:'var(--line)'},fg);
 for(i=0;i<7;i++)mk('path',{d:'M78,'+(172+i*12)+' h26',stroke:'var(--line)','stroke-width':1},fg);
 var dust=[];for(i=0;i<40;i++)dust.push(mk('circle',{cx:80+((i*7)%22),cy:170+((i*13)%80),r:1.8+((i*3)%3)*.6},fg));
 mk('text',{x:91,y:290,'text-anchor':'middle','class':'side',style:'font-size:12px'},fg).textContent='фільтр';
 mk('circle',{cx:220,cy:210,r:40,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<5;i++)mk('path',{d:'M220,210 q12,-15 3,-36 q-12,8 -3,36',fill:'var(--mut)',transform:'rotate('+i*72+' 220 210)'},fan);
 var rpm=mk('text',{x:220,y:290,'text-anchor':'middle',style:'font:800 14px Manrope,sans-serif'},fg);
 /* duct out */
 mk('path',{d:'M310,190 H450 V230 H310',fill:'var(--card)',stroke:'var(--ink)','stroke-width':1.8},bg);
 var pin=mk('path',{d:'M20,210 H78',fill:'none'},fl),pout=mk('path',{d:'M310,210 H460',fill:'none'},fl);
 var di=[],dO=[];for(i=0;i<6;i++)di.push(mk('circle',{r:3},fl));for(i=0;i<10;i++)dO.push(mk('circle',{r:3.4},fl));
 var flowT=mk('text',{x:380,y:262,'text-anchor':'middle',style:'font:800 18px Manrope,sans-serif'},fg);
 mk('text',{x:380,y:180,'text-anchor':'middle','class':'side',style:'font-size:12.5px'},fg).textContent='подача в приміщення';
 /* chart */
 var CX=510,CW=400,CY=110,CH=270;function cx(x){return CX+CW*x}function cy(v){return CY+CH-CH*v}
 mk('rect',{x:CX,y:CY,width:CW,height:CH,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':1.5},bg);
 mk('text',{x:CX,y:CY-14,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},bg).textContent='Від чистого до забитого фільтра';
 mk('text',{x:CX+CW,y:CY+CH+20,'text-anchor':'end','class':'side',style:'font-size:12px'},bg).textContent='забруднення фільтра →';
 var lF=mk('path',{fill:'none','stroke-width':3.5,'stroke-linecap':'round'},fg),lN=mk('path',{fill:'none','stroke-width':2.5,'stroke-dasharray':'6 5'},fg),lR=mk('path',{fill:'none','stroke-width':2.5},fg);
 var tF=mk('text',{style:'font:700 12.5px Manrope,sans-serif'},fg),tN=mk('text',{style:'font:700 12.5px Manrope,sans-serif'},fg),tR=mk('text',{style:'font:700 12.5px Manrope,sans-serif'},fg);
 tF.textContent='витрата';tN.textContent='без режиму';tR.textContent='оберти';var lgF=mk('path',{'stroke-width':3.5},fg),lgN=mk('path',{'stroke-width':2.5,'stroke-dasharray':'6 5'},fg),lgR=mk('path',{'stroke-width':2.5},fg);
 function fF(x){return .62}function fN(x){return .62-.3*x*x}function fR(x){return .2+.28*x}
 var T=24,t=0,last=0,ang=0,D=0;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function path(f,x1){var a='';for(var x=0;x<=x1+1e-9;x+=.02)a+=(a?'L':'M')+cx(x).toFixed(1)+','+cy(f(x)).toFixed(1);return a}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  D=p===1?0:p===2?Math.min(1,u*1.1):1;
  dust.forEach(function(d,m){d.setAttribute('fill',C.mut);d.setAttribute('opacity',m/dust.length<D?.75:0)});
  fil.setAttribute('fill',mix(hex(C.box),hex(C.mut),.25*D));
  var R=fR(D),sp=R/.3;ang+=dt*240*sp;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 220 210)');
  rpm.textContent=D>.05?'оберти вентилятора ↑':'звичайні оберти';rpm.setAttribute('fill',D>.05?C.warm:C.mut);
  var ti=pin.getTotalLength(),to=pout.getTotalLength();
  for(k=0;k<di.length;k++){var s=(t*70+k*ti/di.length)%ti,q=pin.getPointAtLength(s);di[k].setAttribute('cx',q.x.toFixed(1));di[k].setAttribute('cy',q.y.toFixed(1));di[k].setAttribute('fill',C.mut)}
  for(k=0;k<dO.length;k++){var s2=(t*90+k*to/dO.length)%to,q2=pout.getPointAtLength(s2);dO[k].setAttribute('cx',q2.x.toFixed(1));dO[k].setAttribute('cy',q2.y.toFixed(1));dO[k].setAttribute('fill',C.cold)}
  flowT.textContent='7 500 м³/год';flowT.setAttribute('fill',C.cold);
  lF.setAttribute('d',path(fF,D||.001));lF.setAttribute('stroke',C.cold);
  lN.setAttribute('d',p===1?'':path(fN,D));lN.setAttribute('stroke',C.mut);
  lR.setAttribute('d',path(fR,D||.001));lR.setAttribute('stroke',C.warm);
  function lab(e,f,col,dy){e.setAttribute('x',(cx(Math.max(.02,D))+8>CX+CW-120?cx(D)-8:cx(Math.max(.02,D))+8).toFixed(1));e.setAttribute('text-anchor',cx(Math.max(.02,D))+8>CX+CW-120?'end':'start');e.setAttribute('y',(cy(f(D))+dy).toFixed(1));e.setAttribute('fill',col)}
  [[tF,lgF,C.cold,0],[tN,lgN,C.mut,1],[tR,lgR,C.warm,2]].forEach(function(a){var x=CX+16+a[3]*128;a[1].setAttribute('d','M'+x+','+(CY+CH-20)+' h22');a[1].setAttribute('stroke',a[2]);a[0].setAttribute('x',x+28);a[0].setAttribute('y',CY+CH-16);a[0].setAttribute('fill',a[2])});
  st.textContent=p===1?'фільтр чистий':p===2?'опір росте, вентилятор додає оберти':'витрата стабільна';st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o?'true':'false');steps[k].style.setProperty('--p',o?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* Ecovent quiet mode */
var Aq=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-acq'),steps=pop.querySelectorAll('.astp'),i;
 var bg=$('aq-bg'),fl=$('aq-flow'),fg=$('aq-fg'),st=$('aq-stat');
 var room=mk('rect',{x:40,y:80,width:440,height:340,rx:12,stroke:'var(--line)','stroke-width':1.5},bg);
 /* bed */
 mk('rect',{x:110,y:330,width:280,height:50,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},bg);
 mk('rect',{x:110,y:300,width:44,height:40,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},bg);
 mk('path',{d:'M164,330 q60,-34 200,-6 v6 z',fill:'var(--track)'},bg);
 var zz=[];for(i=0;i<3;i++)zz.push(mk('text',{style:'font:800 '+(14+i*4)+'px Manrope,sans-serif'},fg));zz.forEach(function(z){z.textContent='z'});
 var moon=mk('path',{d:'M84,104 a20,20 0 1,0 18,28 a16,16 0 1,1 -18,-28z'},bg);
 /* indoor unit */
 mk('rect',{x:180,y:110,width:200,height:50,rx:14,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('path',{d:'M196,152 H364',stroke:'var(--line)','stroke-width':2},fg);
 var led=mk('circle',{cx:362,cy:126,r:4},fg);
 var air=[];for(i=0;i<18;i++)air.push(mk('circle',{r:2.6},fl));
 var waves=[];for(i=0;i<4;i++)waves.push(mk('path',{fill:'none','stroke-width':2.5,'stroke-linecap':'round'},fl));
 /* dB scale */
 var X0=560,X1=920,Y=230;function X(v){return X0+(v-10)/(70-10)*(X1-X0)}
 mk('text',{x:X0,y:120,'class':'name',style:'font-size:18px'},bg).textContent='Рівень шуму, дБ(А)';
 mk('rect',{x:X0,y:Y,width:X1-X0,height:14,rx:7,fill:'var(--track)'},bg);
 var bar=mk('rect',{x:X0,y:Y,height:14,rx:7},fg);
 var big=mk('text',{x:X0,y:178,style:'font:800 40px Manrope,sans-serif'},fg);
 [[20,'20'],[30,'30'],[40,'40'],[50,'50'],[60,'60']].forEach(function(q){mk('text',{x:X(q[0]),y:Y+34,'text-anchor':'middle','class':'side',style:'font-size:12px'},bg).textContent=q[1]});
 var REF=[[30,'шепіт'],[40,'тиха бібліотека'],[60,'розмова']],refs=[];
 REF.forEach(function(r,k){var y=300+k*34;mk('path',{d:'M'+X(r[0])+','+(Y+18)+' V'+(y-12),stroke:'var(--line)','stroke-width':1.2,'stroke-dasharray':'3 3'},bg);
  var t=mk('text',{x:r[0]>50?X(r[0])-6:X(r[0])+6,y:y,'text-anchor':r[0]>50?'end':'start','class':'side',style:'font-size:13px'},bg);t.textContent='~'+r[0]+' дБ, '+r[1];refs.push(t)});
 var meco=mk('path',{'stroke-width':3},fg),teco=mk('text',{y:Y-10,'text-anchor':'middle',style:'font:800 13px Manrope,sans-serif'},fg);teco.textContent='Ecovent 19,5';
 var T=21,t=0,last=0,L=42,F=1;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var gL=p===1?42:p===2?26:19.5,gF=p===1?1:p===2?.45:.3;if(t<.05){L=42;F=1}L+=(gL-L)*Math.min(1,dt*1.8);F+=(gF-F)*Math.min(1,dt*1.8);
  var night=p>1;room.setAttribute('fill',night?mix(hex(C.box),hex(C.cold),.12):C.box);moon.setAttribute('fill',C.warm);moon.setAttribute('opacity',night?1:0);
  led.setAttribute('fill',night?C.cold:C.ok);
  for(k=0;k<air.length;k++){var w=(t*(.3+.9*F)+k/air.length)%1,col=k%6;air[k].setAttribute('cx',(200+col*32+w*20).toFixed(1));air[k].setAttribute('cy',(166+w*(60+110*F)).toFixed(1));air[k].setAttribute('fill',C.cold);air[k].setAttribute('opacity',(Math.min(1,(1-w)*3)*(.3+.6*F)).toFixed(2))}
  var A=(L-15)/30;for(k=0;k<waves.length;k++){var ph2=(t*.9+k/waves.length)%1,r=14+ph2*60;waves[k].setAttribute('d','M'+(384+r*.5)+','+(135-r*.6)+' q'+(r*.35)+','+(r*.6)+' 0,'+(r*1.2));waves[k].setAttribute('stroke',C.mut);waves[k].setAttribute('opacity',(Math.max(0,A)*(1-ph2)).toFixed(2))}
  zz.forEach(function(z,m){var w=(t*.35+m*.33)%1;z.setAttribute('x',(150+m*14+w*20).toFixed(1));z.setAttribute('y',(292-w*60).toFixed(1));z.setAttribute('fill',C.cold);z.setAttribute('opacity',p===3?(Math.min(1,(1-w)*2)*.9).toFixed(2):0)});
  var c=L<25?C.cold:L<35?C.ok:C.warm;bar.setAttribute('width',(X(L)-X0).toFixed(1));bar.setAttribute('fill',c);
  big.textContent=(Math.round(L*2)/2).toString().replace('.',',')+' дБ(А)';big.setAttribute('fill',c);
  meco.setAttribute('d','M'+X(19.5)+','+(Y-4)+' v22');meco.setAttribute('stroke',C.cold);teco.setAttribute('x',X(19.5));teco.setAttribute('fill',C.cold);teco.setAttribute('opacity',p===3?1:0);meco.setAttribute('opacity',p===3?1:0);
  refs.forEach(function(r){r.setAttribute('fill',C.mut)});
  st.textContent=p===1?'день, звичайна швидкість':p===2?'вентилятор на мінімумі':'тихіше за шепіт';st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o?'true':'false');steps[k].style.setProperty('--p',o?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* Ecovent SmartSavE ECO */
var Ae=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-ace'),steps=pop.querySelectorAll('.astp'),i;
 var bg=$('ae-bg'),fg=$('ae-fg'),st=$('ae-stat');
 /* chart: compressor frequency over the night */
 var CX=60,CW=520,CY=110,CH=260;function cx(x){return CX+CW*x}function cy(v){return CY+CH-CH*v}
 mk('rect',{x:CX,y:CY,width:CW,height:CH,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':1.5},bg);
 mk('text',{x:CX,y:CY-14,style:'font:700 15px Manrope,sans-serif',fill:'var(--ink)'},bg).textContent='Частота компресора вночі';
 ['22:00','00:00','02:00','04:00','06:00'].forEach(function(h,k){mk('text',{x:cx(k/4),y:CY+CH+20,'text-anchor':k===0?'start':k===4?'end':'middle','class':'side',style:'font-size:12px'},bg).textContent=h});
 function fN(x){return .85-.15*Math.min(1,x*3)+.04*Math.sin(x*40)}
 function fE(x){return x<.12?.85-4*x:Math.max(.18,.37-.3*x)+.015*Math.sin(x*30)}
 var aN=mk('path',{opacity:.18},fg),lN=mk('path',{fill:'none','stroke-width':3},fg),aE=mk('path',{opacity:.28},fg),lE=mk('path',{fill:'none','stroke-width':3.5},fg);
 var dot=mk('circle',{r:6},fg);
 var tN=mk('text',{x:cx(.98),y:cy(.74),'text-anchor':'end',style:'font:700 13px Manrope,sans-serif'},fg);tN.textContent='звичайний режим';
 var tE=mk('text',{x:cx(.98),y:cy(.12)+18,'text-anchor':'end',style:'font:700 13px Manrope,sans-serif'},fg);tE.textContent='ECO';
 /* energy bars */
 var BX=660,BW=90,BY=130,BH=240;
 mk('text',{x:BX,y:BY-24,style:'font:700 15px Manrope,sans-serif',fill:'var(--ink)'},bg).textContent='Енергія за ніч';
 function col(x,lab){mk('rect',{x:x,y:BY,width:BW,height:BH,rx:10,fill:'var(--track)'},bg);var b=mk('rect',{x:x,width:BW,rx:10},fg);
  mk('text',{x:x+BW/2,y:BY+BH+22,'text-anchor':'middle','class':'side',style:'font-size:13px'},bg).textContent=lab;
  var v=mk('text',{x:x+BW/2,'text-anchor':'middle',style:'font:800 17px Manrope,sans-serif'},fg);return{b:b,v:v}}
 var cN=col(BX,'звичайний'),cE=col(BX+130,'ECO вночі');
 var save=mk('text',{x:BX+175,y:BY-2,'text-anchor':'middle',style:'font:800 22px Manrope,sans-serif'},fg);
 var T=21,t=0,last=0;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function path(f,x1,close){var a='';for(var x=0;x<=x1+1e-9;x+=.005)a+=(a?'L':'M')+cx(x).toFixed(1)+','+cy(f(x)).toFixed(1);if(close)a+='L'+cx(x1).toFixed(1)+','+cy(0)+' L'+cx(0)+','+cy(0)+'Z';return a}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var xN=p===1?Math.min(1,u*1.2):1,xE=p===1?0:p===2?Math.min(.35,u*.5):Math.min(1,.35+u*.9);
  lN.setAttribute('d',path(fN,xN));aN.setAttribute('d',path(fN,xN,1));lN.setAttribute('stroke',C.hot);aN.setAttribute('fill',C.hot);lN.setAttribute('opacity',p===1?1:.5);
  lE.setAttribute('d',xE>0?path(fE,xE):'');aE.setAttribute('d',xE>0?path(fE,xE,1):'');lE.setAttribute('stroke',C.cold);aE.setAttribute('fill',C.cold);
  var xd=p===1?xN:xE;dot.setAttribute('cx',cx(xd).toFixed(1));dot.setAttribute('cy',cy(p===1?fN(xd):fE(xd)).toFixed(1));dot.setAttribute('fill',p===1?C.hot:C.cold);
  tN.setAttribute('fill',C.hot);tE.setAttribute('fill',C.cold);tE.setAttribute('opacity',p===3&&u>.5?1:0);tN.setAttribute('opacity',xN>.9?1:0);
  var eN=1,eE=p===3?1-.71*Math.min(1,u*1.4):p===2?1-.3*Math.min(1,u*1.4):1;
  cN.b.setAttribute('y',BY);cN.b.setAttribute('height',BH);cN.b.setAttribute('fill',C.hot);cN.b.setAttribute('opacity',.75);cN.v.setAttribute('y',BY+20);cN.v.textContent='100 %';cN.v.setAttribute('fill','#fff');
  var h=BH*eE;cE.b.setAttribute('y',(BY+BH-h).toFixed(1));cE.b.setAttribute('height',h.toFixed(1));cE.b.setAttribute('fill',p===1?C.mut:C.cold);cE.b.setAttribute('opacity',p===1?.3:.85);
  cE.v.setAttribute('y',(BY+BH-h+22).toFixed(1));cE.v.textContent=Math.round(eE*100)+' %';cE.v.setAttribute('fill','#fff');cE.v.setAttribute('opacity',p===1?0:1);
  save.textContent=p===3?'−'+Math.round((1-eE)*100)+' %':'';save.setAttribute('fill',C.ok);
  st.textContent=p===1?'компресор працює з запасом':p===2?'інвертор тримає потрібну потужність':'економія енергії до 71 %';st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o?'true':'false');steps[k].style.setProperty('--p',o?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* Ecovent Golden Fin */
var Ag=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-acg'),steps=pop.querySelectorAll('.astp'),i,j;
 var bg=$('ag-bg'),fl=$('ag-flow'),fg=$('ag-fg'),st=$('ag-stat');
 function coil(X,lab){var g={fins:[],spots:[],X:X};mk('rect',{x:X-10,y:120,width:340,height:250,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},bg);
  mk('text',{x:X+160,y:104,'text-anchor':'middle','class':'name',style:'font-size:17px'},bg).textContent=lab;
  for(i=0;i<16;i++){var x=X+8+i*20;g.fins.push(mk('rect',{x:x,y:136,width:6,height:218,rx:2},fg))}
  for(j=0;j<3;j++)mk('path',{d:'M'+(X-4)+','+(170+j*75)+' H'+(X+324),stroke:'var(--pipe)','stroke-width':7,'stroke-linecap':'round'},bg);
  for(i=0;i<46;i++){var f=i%16,s=mk('circle',{cx:X+11+f*20+((i*7)%3-1),cy:146+((i*37)%200),r:2.4+((i*5)%3)},fg);g.spots.push(s)}
  g.ok=mk('text',{x:X+160,y:396,'text-anchor':'middle',style:'font:800 15px Manrope,sans-serif'},fg);return g}
 var A=coil(70,'звичайні ламелі'),B=coil(560,'Golden Fin');
 var drops=[];for(i=0;i<40;i++)drops.push(mk('circle',{r:2.6},fl));
 var air=[];for(i=0;i<16;i++)air.push(mk('circle',{r:3},fl));
 var T=21,t=0,last=0,cor=0;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  if(t<.05)cor=0;if(p>=2)cor=Math.min(1,cor+dt*.16);
  var gold='#d4a72c';
  A.fins.forEach(function(f){f.setAttribute('fill',mix(hex('#b8c4cc'),hex('#8a6a4a'),cor*.6))});B.fins.forEach(function(f){f.setAttribute('fill',gold);f.setAttribute('opacity',p===3?1:.85)});
  A.spots.forEach(function(s,m){s.setAttribute('fill','#9a5a2c');s.setAttribute('opacity',(m/A.spots.length<cor?.85:0).toFixed(2))});B.spots.forEach(function(s){s.setAttribute('opacity',0)});
  for(k=0;k<drops.length;k++){var w=(t*.4+k/drops.length)%1,side=k%2?B:A,x=side.X+((k*41)%320),y=116+w*254;drops[k].setAttribute('cx',(x-w*30).toFixed(1));drops[k].setAttribute('cy',y.toFixed(1));drops[k].setAttribute('fill',C.cold);
   var hit=y>136&&y<354;drops[k].setAttribute('opacity',(hit&&side===B&&p===3?.15:.6).toFixed(2))}
  var flowA=1-.55*cor;for(k=0;k<air.length;k++){var side2=k<8?A:B,fa=side2===A?flowA:1,w2=(t*.5*fa+k/8)%1;air[k].setAttribute('cx',(side2.X+20+(k%8)*38).toFixed(1));air[k].setAttribute('cy',(380+w2*40).toFixed(1));air[k].setAttribute('fill',C.mut);air[k].setAttribute('opacity',0)}
  A.ok.textContent=p===1?'':'корозія, теплообмін падає';A.ok.setAttribute('fill',C.hot);A.ok.setAttribute('opacity',cor>.15?1:0);
  B.ok.textContent='покриття захищає ✓';B.ok.setAttribute('fill',C.ok);B.ok.setAttribute('opacity',p>=2?1:0);
  st.textContent=p===1?'волога і солі на ламелях':p===2?'незахищений алюміній кородує':'Golden Fin зберігає ламелі чистими';st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o?'true':'false');steps[k].style.setProperty('--p',o?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* Ecovent quiet mode */
var Am=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-acqm'),steps=pop.querySelectorAll('.astp'),i;
 var bg=$('am-bg'),fl=$('am-flow'),fg=$('am-fg'),st=$('am-stat');
 var room=mk('rect',{x:40,y:80,width:440,height:340,rx:12,stroke:'var(--line)','stroke-width':1.5},bg);
 /* bed */
 mk('rect',{x:110,y:330,width:280,height:50,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},bg);
 mk('rect',{x:110,y:300,width:44,height:40,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},bg);
 mk('path',{d:'M164,330 q60,-34 200,-6 v6 z',fill:'var(--track)'},bg);
 var zz=[];for(i=0;i<3;i++)zz.push(mk('text',{style:'font:800 '+(14+i*4)+'px Manrope,sans-serif'},fg));zz.forEach(function(z){z.textContent='z'});
 var moon=mk('path',{d:'M84,104 a20,20 0 1,0 18,28 a16,16 0 1,1 -18,-28z'},bg);
 /* indoor unit */
 mk('rect',{x:180,y:110,width:200,height:50,rx:14,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('path',{d:'M196,152 H364',stroke:'var(--line)','stroke-width':2},fg);
 var led=mk('circle',{cx:362,cy:126,r:4},fg);
 var air=[];for(i=0;i<18;i++)air.push(mk('circle',{r:2.6},fl));
 var waves=[];for(i=0;i<4;i++)waves.push(mk('path',{fill:'none','stroke-width':2.5,'stroke-linecap':'round'},fl));
 /* dB scale */
 var X0=560,X1=920,Y=230;function X(v){return X0+(v-10)/(70-10)*(X1-X0)}
 mk('text',{x:X0,y:120,'class':'name',style:'font-size:18px'},bg).textContent='Рівень шуму, дБ(А)';
 mk('rect',{x:X0,y:Y,width:X1-X0,height:14,rx:7,fill:'var(--track)'},bg);
 var bar=mk('rect',{x:X0,y:Y,height:14,rx:7},fg);
 var big=mk('text',{x:X0,y:178,style:'font:800 40px Manrope,sans-serif'},fg);
 [[20,'20'],[30,'30'],[40,'40'],[50,'50'],[60,'60']].forEach(function(q){mk('text',{x:X(q[0]),y:Y+34,'text-anchor':'middle','class':'side',style:'font-size:12px'},bg).textContent=q[1]});
 var REF=[[30,'шепіт'],[40,'тиха бібліотека'],[60,'розмова']],refs=[];
 REF.forEach(function(r,k){var y=300+k*34;mk('path',{d:'M'+X(r[0])+','+(Y+18)+' V'+(y-12),stroke:'var(--line)','stroke-width':1.2,'stroke-dasharray':'3 3'},bg);
  var t=mk('text',{x:r[0]>50?X(r[0])-6:X(r[0])+6,y:y,'text-anchor':r[0]>50?'end':'start','class':'side',style:'font-size:13px'},bg);t.textContent='~'+r[0]+' дБ, '+r[1];refs.push(t)});
 var meco=mk('path',{'stroke-width':3},fg),teco=mk('text',{y:Y-10,'text-anchor':'middle',style:'font:800 13px Manrope,sans-serif'},fg);teco.textContent='Ecovent 20';
 var T=21,t=0,last=0,L=42,F=1;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var gL=p===1?42:p===2?26:20,gF=p===1?1:p===2?.45:.3;if(t<.05){L=42;F=1}L+=(gL-L)*Math.min(1,dt*1.8);F+=(gF-F)*Math.min(1,dt*1.8);
  var night=p>1;room.setAttribute('fill',night?mix(hex(C.box),hex(C.cold),.12):C.box);moon.setAttribute('fill',C.warm);moon.setAttribute('opacity',night?1:0);
  led.setAttribute('fill',night?C.cold:C.ok);
  for(k=0;k<air.length;k++){var w=(t*(.3+.9*F)+k/air.length)%1,col=k%6;air[k].setAttribute('cx',(200+col*32+w*20).toFixed(1));air[k].setAttribute('cy',(166+w*(60+110*F)).toFixed(1));air[k].setAttribute('fill',C.cold);air[k].setAttribute('opacity',(Math.min(1,(1-w)*3)*(.3+.6*F)).toFixed(2))}
  var A=(L-15)/30;for(k=0;k<waves.length;k++){var ph2=(t*.9+k/waves.length)%1,r=14+ph2*60;waves[k].setAttribute('d','M'+(384+r*.5)+','+(135-r*.6)+' q'+(r*.35)+','+(r*.6)+' 0,'+(r*1.2));waves[k].setAttribute('stroke',C.mut);waves[k].setAttribute('opacity',(Math.max(0,A)*(1-ph2)).toFixed(2))}
  zz.forEach(function(z,m){var w=(t*.35+m*.33)%1;z.setAttribute('x',(150+m*14+w*20).toFixed(1));z.setAttribute('y',(292-w*60).toFixed(1));z.setAttribute('fill',C.cold);z.setAttribute('opacity',p===3?(Math.min(1,(1-w)*2)*.9).toFixed(2):0)});
  var c=L<25?C.cold:L<35?C.ok:C.warm;bar.setAttribute('width',(X(L)-X0).toFixed(1));bar.setAttribute('fill',c);
  big.textContent=(Math.round(L*2)/2).toString().replace('.',',')+' дБ(А)';big.setAttribute('fill',c);
  meco.setAttribute('d','M'+X(20)+','+(Y-4)+' v22');meco.setAttribute('stroke',C.cold);teco.setAttribute('x',X(20));teco.setAttribute('fill',C.cold);teco.setAttribute('opacity',p===3?1:0);meco.setAttribute('opacity',p===3?1:0);
  refs.forEach(function(r){r.setAttribute('fill',C.mut)});
  st.textContent=p===1?'день, звичайна швидкість':p===2?'вентилятор на мінімумі':'тихіше за шепіт';st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o?'true':'false');steps[k].style.setProperty('--p',o?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* chiller group of 16: synchronous staging 50/40 Hz */
var G16=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-ch16'),steps=pop.querySelectorAll('.astp'),i;
 var bus=$('g16-bus'),fg=$('g16-fg'),st=$('g16-stat');
 mk('rect',{x:40,y:150,width:110,height:150,rx:12,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('rect',{x:54,y:166,width:82,height:56,rx:6,fill:'var(--track)'},fg);
 var scr=mk('text',{x:95,y:204,'text-anchor':'middle',style:'font:800 24px Manrope,sans-serif'},fg);
 var scr2=mk('text',{x:95,y:248,'text-anchor':'middle','class':'side',style:'font-size:12px'},fg);
 for(i=0;i<3;i++)mk('circle',{cx:66+i*29,cy:276,r:8,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:95,y:138,'class':'name','text-anchor':'middle'},fg).textContent='Пульт';
 var X0=250,Y0=50,MW=128,MH=70,GX=18,GY=12,M=[],busX=215;
 mk('path',{d:'M150,225 H'+busX+' M'+busX+','+(Y0+MH/2)+' V'+(Y0+3*(MH+GY)+MH/2),stroke:'var(--pipe)','stroke-width':3,fill:'none'},bus);
 for(i=0;i<4;i++){var ry=Y0+i*(MH+GY)+MH/2;mk('path',{d:'M'+busX+','+ry+' H'+(X0+3*(MW+GX)),stroke:'var(--pipe)','stroke-width':2,'stroke-dasharray':'2 4',fill:'none'},bus)}
 for(i=0;i<16;i++){var c=i%4,r=Math.floor(i/4),x=X0+c*(MW+GX),y=Y0+r*(MH+GY);
  var box=mk('rect',{x:x,y:y,width:MW,height:MH,rx:8,fill:'var(--card)','stroke-width':1.5},fg);
  var cx=x+30,cy=y+MH/2;mk('circle',{cx:cx,cy:cy,r:20,fill:'var(--card)',stroke:'var(--line)','stroke-width':1.5},fg);
  var fn=mk('g',{},fg);for(var q=0;q<3;q++)mk('path',{d:'M'+cx+','+cy+' q8,-10 1,-17 q-8,6 -1,17',fill:'var(--mut)',transform:'rotate('+q*120+' '+cx+' '+cy+')'},fn);
  var num=mk('text',{x:x+MW-12,y:y+22,'text-anchor':'end',style:'font:700 13px Manrope,sans-serif'},fg);num.textContent='№'+(i+1);
  var chip=mk('rect',{x:x+58,y:y+34,width:60,height:20,rx:10},fg);
  var ct=mk('text',{x:x+88,y:y+48,'text-anchor':'middle',style:'font:700 11px Manrope,sans-serif'},fg);
  var pulse=mk('circle',{cx:busX,cy:cy,r:5,opacity:0},bus);
  M.push({box:box,fn:fn,num:num,chip:chip,ct:ct,cx:cx,cy:cy,x:x,ang:Math.random()*360,lv:0,pulse:pulse})}
 /* gauges */
 var GL=250,GB=410,GW=4*MW+3*GX-(GB-GL),gy=Y0+4*(MH+GY)+6;
 mk('text',{x:GL,y:gy+10,'class':'side',style:'font-size:13px'},fg).textContent='навантаження будівлі';
 mk('rect',{x:GB,y:gy,width:GW,height:10,rx:5,fill:'var(--track)'},fg);var lb=mk('rect',{x:GB,y:gy,height:10,rx:5},fg);
 var fy=gy+30,FM=110;function FX(f){return GB+GW*f/FM}
 mk('text',{x:GL,y:fy+10,'class':'side',style:'font-size:13px'},fg).textContent='частота компресорів';
 mk('rect',{x:GB,y:fy,width:GW,height:10,rx:5,fill:'var(--track)'},fg);var fb=mk('rect',{x:GB,y:fy,height:10,rx:5},fg);
 var th=[[40,'40 Гц: −1 чилер','cold'],[50,'50 Гц: +1 чилер','hot']].map(function(a){mk('line',{x1:FX(a[0]),x2:FX(a[0]),y1:fy-5,y2:fy+15,stroke:'var(--'+a[2]+')','stroke-width':2.5},fg);
  var tt=mk('text',{x:FX(a[0])+(a[0]===40?-6:6),y:fy+30,'text-anchor':a[0]===40?'end':'start',style:'font:700 12px Manrope,sans-serif',fill:'var(--'+a[2]+')'},fg);tt.textContent=a[1];return tt});
 var fv=mk('text',{y:fy-6,'text-anchor':'middle',style:'font:800 12px Manrope,sans-serif'},fg);
 var T=30,t=0,last=0,P=T/3;
 function ph(){return Math.min(3,1+Math.floor(t/P))}
 function dem(tt){/* total demand, sum of Hz */var p=Math.min(3,1+Math.floor(tt/P)),u=(tt-(p-1)*P)/P;
  return p===1?45+(8*48-45)*Math.min(1,u*1.1):p===2?384+(16*110-384)*Math.min(1,u*1.3):u<.35?1760-1120*u/.35:640-320*Math.min(1,(u-.35)/.6)}
 function sim(tt){var N=0,hold=0,ev=null,x,on=[],sd=7,k;function rnd(n){sd=(sd*16807)%2147483647;return sd%n}
  function offs(){var r=[];for(k=0;k<16;k++)if(on.indexOf(k)<0)r.push(k);return r}
  for(x=0;x<=tt;x+=.02){var D=dem(x);if(N===0){on.push(rnd(16));N=1;hold=.3;continue}hold-=.02;var f=D/N;
   if(hold<=0&&f>=50&&N<16){var o=offs(),u2=o[rnd(o.length)];on.push(u2);N++;hold=.3;ev=['on',u2+1,x]}
   else if(hold<=0&&f<=40&&N>1&&D/(N-1)<50){var j=rnd(on.length),d2=on[j];on.splice(j,1);ev=['off',d2+1,x];N--;hold=.3}}
  return{N:N,ev:ev,on:on}}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*P+.01;last=t});
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*P)/P,D=dem(t),S=sim(t),N=S.N,f=N?D/N:0,seen=0,k;
  M.forEach(function(m,n){var tg=S.on.indexOf(n)>=0?1:0;m.lv+=(tg-m.lv)*Math.min(1,dt*5);if(t<.05)m.lv=tg;var a=m.lv,found=true;if(found)seen++;
   m.box.setAttribute('stroke',a>.5?C.brand:found?C.line:C.track);m.box.setAttribute('stroke-width',a>.5?2.5:1.5);m.box.setAttribute('opacity',found?1:.45);
   m.ang+=dt*a*(60+9*f);m.fn.setAttribute('transform','rotate('+(m.ang%360).toFixed(1)+' '+m.cx+' '+m.cy+')');m.fn.setAttribute('opacity',(.35+.65*a).toFixed(2));
   m.num.setAttribute('fill',found?C.ink:C.mut);
   m.chip.setAttribute('fill',a>.5?C.brand:C.track);m.chip.setAttribute('opacity',found?1:0);m.ct.style.fill=a>.5?'var(--on)':'var(--mut)';
   m.ct.textContent=a>.5?Math.round(f)+' Гц':found?'очікує':'';
   var w=-1,px=215+(m.x-215)*Math.max(0,Math.min(1,w));
   m.pulse.setAttribute('cx',px.toFixed(1));m.pulse.setAttribute('fill',C.brand);m.pulse.setAttribute('opacity',w>0&&w<1?1:0)});
  scr.textContent=N;scr.setAttribute('fill',C.brand);scr2.textContent='у роботі';scr2.setAttribute('fill',C.mut);
  lb.setAttribute('width',(GW*D/1760).toFixed(1));lb.setAttribute('fill',mix(hex(C.cold),hex(C.hot),D/1760));
  fb.setAttribute('width',(GW*Math.min(f,FM)/FM).toFixed(1));fb.setAttribute('fill',f>=50?C.hot:f<=40?C.cold:C.warm);
  fv.setAttribute('x',FX(Math.min(f,FM)).toFixed(1));fv.setAttribute('text-anchor',f>100?'end':'middle');fv.textContent=N?Math.round(f)+' Гц':'';fv.setAttribute('fill',C.ink);
  var ev=S.ev&&t-S.ev[2]<1.6?S.ev:null;
  st.textContent=ev?(ev[0]==='on'?'частота 50 Гц: вмикається блок №'+ev[1]:'частота 40 Гц: вимикається блок №'+ev[1]):N+' × '+Math.round(f)+' Гц'+(Math.round(f)>=110?', максимум':N===16&&f>50&&p===2?', частота росте до 110 Гц':', однакова частота');
  st.setAttribute('fill',ev?(ev[0]==='on'?C.hot:C.cold):C.mut);
  for(k=0;k<steps.length;k++){var o2=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o2?'true':'false');steps[k].style.setProperty('--p',o2?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* chiller Modbus BMS */
var Mb=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-chbms'),steps=pop.querySelectorAll('.astp'),i,j;
 var bus=$('mb-bus'),fg=$('mb-fg'),pk=$('mb-pk'),st=$('mb-stat');
 /* BMS workstation */
 var bms=mk('rect',{x:390,y:16,width:180,height:104,rx:10,fill:'var(--card)','stroke-width':2},fg);
 mk('rect',{x:402,y:28,width:156,height:62,rx:5,fill:'var(--track)'},fg);
 var s1=mk('text',{x:480,y:56,'text-anchor':'middle',style:'font:800 20px Manrope,sans-serif'},fg);
 var s2=mk('text',{x:480,y:78,'text-anchor':'middle','class':'side',style:'font-size:12px'},fg);
 mk('text',{x:480,y:110,'text-anchor':'middle',style:'font:800 13px Manrope,sans-serif',fill:'var(--mut)'},fg).textContent='BMS';
 mk('text',{x:588,y:150,'class':'side',style:'font-size:12.5px'},fg).textContent='Modbus';
 /* groups 8x2 */
 var G=[],GW=100,GH=112,GX0=58,GY=[196,334],BY=[178,316];
 mk('path',{d:'M480,120 V'+BY[0]+' M'+(GX0+GW/2)+','+BY[0]+' H'+(GX0+7*108+GW/2)+' M'+(GX0+GW/2)+','+BY[0]+' V'+BY[1]+' H'+(GX0+7*108+GW/2),stroke:'var(--pipe)','stroke-width':3,fill:'none'},bus);
 for(i=0;i<16;i++){var c=i%8,r=Math.floor(i/8),x=GX0+c*108,y=GY[r],cx=x+GW/2;
  mk('path',{d:'M'+cx+','+BY[r]+' V'+(y+6),stroke:'var(--pipe)','stroke-width':2,fill:'none'},bus);
  var g=mk('g',{},fg),box=mk('rect',{x:x,y:y,width:GW,height:GH,rx:8,fill:'var(--card)','stroke-width':1.5},g);
  var ctl=mk('rect',{x:cx-14,y:y+8,width:28,height:22,rx:4,fill:'var(--card)','stroke-width':1.5},g);
  mk('text',{x:x+8,y:y+24,style:'font:700 11px Manrope,sans-serif',fill:'var(--mut)'},g).textContent=(i+1);
  var u=[];for(j=0;j<16;j++){var ux=x+14+(j%4)*19,uy=y+38+Math.floor(j/4)*17;u.push(mk('rect',{x:ux,y:uy,width:15,height:13,rx:3},g))}
  var path=r===0?'M480,120 V'+BY[0]+' H'+cx+' V'+(y+8):'M480,120 V'+BY[0]+' H'+(GX0+GW/2)+' V'+BY[1]+' H'+cx+' V'+(y+8);
  var pp=mk('path',{d:path,fill:'none',stroke:'none'},bus);
  G.push({g:g,box:box,ctl:ctl,u:u,p:pp,L:pp.getTotalLength(),cx:cx,cy:y+GH/2,on:[]});
  for(j=0;j<16;j++)G[i].on.push(((i*7+j*13)%10)<6)}
 var pkt=mk('circle',{r:6},pk),pkt2=mk('circle',{r:5},pk);
 var T=27,t=0,last=0,P=T/3;
 function ph(){return Math.min(3,1+Math.floor(t/P))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*P+.01;last=t});
 function render(){var p=ph(),u=(t-(p-1)*P)/P,k,n,polled=p===1?0:p===2?Math.min(16,Math.floor(u*17.5)):16,cur=p===2?Math.min(15,Math.floor(u*17.5)):-1,fr=p===2?(u*17.5)%1:0;
  var wave=p===3&&u>.3?(u-.3)/.45:-1;
  bms.setAttribute('stroke',p>1?C.brand:C.line);
  G.forEach(function(o,n){var vis=p===1?n===0:true,known=p===1?n===0:n<polled||p===3,act=n===cur;
   o.g.setAttribute('opacity',vis?(known||act?1:.35):.15);
   o.box.setAttribute('stroke',act?C.brand:C.line);o.box.setAttribute('stroke-width',act?2.5:1.5);o.ctl.setAttribute('stroke',known||act?C.brand:C.line);
   var dist=Math.hypot(o.cx-480,o.cy-120)/520,hit=wave>=0&&wave>dist&&wave<dist+.25;
   for(k=0;k<16;k++){var r=o.u[k],run=o.on[k]^(((Math.floor(t*.7)+n+k)%23)===0);
    r.setAttribute('fill',hit?C.warm:wave>dist+.25?C.ok:run?C.cold:C.track);r.setAttribute('opacity',known||act?1:.6)}});
  /* packets */
  if(cur>=0){var o=G[cur],d=fr<.5?fr*2:2-fr*2,q=o.p.getPointAtLength(o.L*d);pkt.setAttribute('cx',q.x);pkt.setAttribute('cy',q.y);pkt.setAttribute('fill',fr<.5?C.brand:C.ok);pkt.setAttribute('opacity',1)}else pkt.setAttribute('opacity',0);
  pkt2.setAttribute('opacity',0);
  if(p===1){s1.textContent='—';s2.textContent='не підключено'}
  else if(p===2){s1.textContent=polled+' / 16';s2.textContent='пультів на зв’язку'}
  else{s1.textContent=wave>1?'7 °C ✓':'256';s2.textContent=wave<0?'блоків у системі':wave>1?'уставка прийнята всіма':'команда: вода 7 °C'}
  s1.setAttribute('fill',p===1?C.mut:C.brand);s2.setAttribute('fill',C.mut);
  st.textContent=p===1?'1 пульт керує групою з 16 чилерів':p===2?'BMS опитує пульт №'+(cur+1)+', відповідь: стан 16 блоків':wave<0?'16 пультів × 16 блоків = 256':wave>1?'усі 256 блоків отримали команду':'команда розходиться на всі групи';
  st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o2=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o2?'true':'false');steps[k].style.setProperty('--p',o2?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* AquaLink hydraulic scheme */
var Qs=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-aqls'),steps=pop.querySelectorAll('.astp'),i;
 var bg=$('qs-bg'),pp=$('qs-pipe'),fl=$('qs-flow'),fg=$('qs-fg'),st=$('qs-stat');
 function T_(x,y,s,a,b){var t=mk('text',{x:x,y:y,'class':'side',style:'font-size:12px'+(b?';font-weight:700':'')},fg);if(a)t.setAttribute('text-anchor',a);t.textContent=s;return t}
 mk('rect',{x:10,y:40,width:160,height:580,rx:10,fill:'var(--track)',opacity:.45},bg);
 mk('rect',{x:168,y:40,width:12,height:580,fill:'var(--track)',stroke:'var(--line)'},bg);
 T_(24,62,'надворі');
 mk('rect',{x:196,y:40,width:600,height:580,rx:14,fill:'none',stroke:'var(--mut)','stroke-width':1.5,'stroke-dasharray':'7 6'},bg);
 mk('text',{x:212,y:66,'class':'name'},bg).textContent='AquaLink';
 /* ODU */
 mk('rect',{x:24,y:250,width:130,height:220,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 T_(89,242,'моноблок','middle',1);
 mk('circle',{cx:89,cy:360,r:40,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M89,360 q13,-17 2,-36 q-13,9 -2,36',fill:'var(--mut)',transform:'rotate('+i*120+' 89 360)'},fan);
 T_(89,490,'антифриз','middle');
 var DHWR='M850,170 H530 V272 a8,8 0 0 1 0,16 V440';
 var S={
  pS:'M154,280 H300',pR:'M300,440 H154',
  sS:'M340,280 H470',
  dS:'M470,280 V80 H840 H930 V98 H850 V116 H930 V134 H850 V152 H930 V170 H850'+DHWR.slice(DHWR.indexOf(' H')),
  hR:'M530,440 H340',bL:'M590,540 V440 H530',
  sv:'M470,280 H640',mD:'M640,280 V540',mU:'M640,540 V280',
  zS:'M640,280 V220 H1040',z1R:'M1040,300 H680 V352 a8,8 0 0 1 0,16 V540',
  z2:'M640,360 H1060 V480 H680',byp:'M720,480 V372'};
 var pipeD='M154,280 H300 M300,440 H154 M340,280 H640 M470,280 V80 H840 '+DHWR+' M590,540 V440 H340 M640,220 V540 M640,220 H1040 '+S.z1R+' '+S.z2+' '+S.byp+' M430,600 V440';
 mk('path',{d:pipeD,fill:'none',stroke:'var(--pipe)','stroke-width':6,'stroke-linejoin':'round'},pp);
 mk('path',{d:'M840,80 H930 V98 H850 V116 H930 V134 H850 V152 H930 V170 H850',fill:'none',stroke:'var(--pipe)','stroke-width':4,'stroke-linejoin':'round'},pp);
 [[430,440],[530,440],[480,440],[640,280],[640,360],[720,480],[680,480]].forEach(function(c){mk('circle',{cx:c[0],cy:c[1],r:5,fill:'var(--pipe)'},pp)});
 var G={};Object.keys(S).forEach(function(k){var p=mk('path',{d:S[k],fill:'none'},pp),L=p.getTotalLength(),d=[];for(var j=0;j<Math.max(2,Math.ceil(L/26));j++)d.push(mk('circle',{r:3.5},fl));G[k]={p:p,L:L,d:d,off:0,a:0}});
 /* plate HX, counter-flow */
 var hx=mk('rect',{x:300,y:260,width:40,height:200,rx:5,fill:'var(--card)','stroke-width':2},fg);
 for(i=0;i<6;i++)mk('line',{x1:306+i*6,x2:306+i*6,y1:270,y2:450,stroke:'var(--line)','stroke-width':1.5},fg);
 T_(320,482,'теплообмінник','middle');
 var hxp=[],hxs=[];for(i=0;i<5;i++){hxp.push(mk('circle',{r:3},fg));hxs.push(mk('circle',{r:3},fg))}
 function pump(x,y,lab,lx,ly){var c=mk('circle',{cx:x,cy:y,r:17,fill:'var(--card)','stroke-width':2.5},fg),g=mk('g',{},fg);for(var q=0;q<5;q++)mk('path',{d:'M'+x+','+y+' q6,-5 5,-13',fill:'none',stroke:'var(--cold)','stroke-width':2.5,'stroke-linecap':'round',transform:'rotate('+q*72+' '+x+' '+y+')'},g);T_(lx||x,ly||y-24,lab,lx?null:'middle',1);return{c:c,g:g,x:x,y:y,a:0}}
 var pI=pump(400,280,'насос I'),pO=pump(705,220,'насос O'),pC=pump(765,360,'насос C');
 /* SV1 */
 var sv=mk('path',{d:'M458,268 l24,24 v-24 l-24,24 z','stroke-width':2},fg);T_(488,306,'SV1',null,1);
 /* make-up water from below */
 var mw=mk('path',{d:'M424,600 l12,0 l-6,-10 z','stroke-width':1.5},fg);T_(418,604,'водопровід (підживлення)','end');
 /* buffer, 3 pipes on top */
 var buf=mk('rect',{x:560,y:540,width:200,height:70,rx:14,fill:'var(--card)','stroke-width':2},fg);var bl=mk('rect',{x:562,y:572,width:196,height:36,rx:12},fg);T_(660,563,'буфер 50 л','middle',1);
 /* safety group */
 mk('path',{d:'M480,440 V490 H566',fill:'none',stroke:'var(--pipe)','stroke-width':3},fg);
 var sfv=mk('path',{d:'M496,482 h12 v16 h-12 z','stroke-width':1.5},fg);T_(502,518,'3 бар','middle');
 var av=mk('rect',{x:522,y:483,width:16,height:14,rx:3,fill:'var(--card)','stroke-width':2},fg);
 mk('circle',{cx:558,cy:490,r:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 /* mixing valve zone 2 */
 var mv=mk('path',{d:'M708,348 l24,24 v-24 l-24,24 z','stroke-width':2},fg);T_(728,430,'змішувач');
 /* DHW tank */
 mk('rect',{x:830,y:50,width:120,height:140,rx:20,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},bg);
 var dhw=mk('rect',{x:833,y:53,width:114,height:134,rx:18},bg);T_(890,70,'бак ГВП','middle',1);
 /* radiators zone 1 */
 var rad=[];[900,960,1020].forEach(function(x){var g=mk('g',{},fg);for(var q=0;q<4;q++)mk('rect',{x:x-20+q*10,y:228,width:8,height:64,rx:3,fill:'var(--card)','stroke-width':1.6},g);rad.push(g)});
 T_(1075,328,'зона 1: радіатори (опалення / охолодження)','end',1);
 var fh=mk('path',{d:'M900,380 '+Array.apply(null,{length:6}).map(function(_,k){return 'h18 v'+(k%2?-80:80)}).join(' '),fill:'none','stroke-width':3},fg);
 T_(1075,505,'зона 2: тепла підлога (лише опалення)','end',1);
 var T=30,t=0,last=0,P=T/3,ang=0,heat=.3;
 function ph(){return Math.min(3,1+Math.floor(t/P))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*P+.01;last=t});
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*P)/P,k;
  var dh=p===2,cm=p===3;
  var act={pS:1,pR:1,sS:1,hR:1,dS:dh,bL:!dh,sv:!dh,mD:!dh,mU:dh,zS:1,z1R:1,z2:!cm,byp:!cm};
  var HOT=hex(C.hot),WARM=hex(C.warm),COLD=hex(C.cold),OK=hex(C.ok);
  var sup=cm?C.cold:C.hot,ret=cm?mix(COLD,WARM,.35):C.warm;
  var col={pS:cm?mix(COLD,OK,.3):mix(HOT,OK,.3),pR:mix(cm?COLD:WARM,OK,.45),sS:sup,sv:sup,mD:sup,mU:mix(HOT,WARM,.3),zS:dh?mix(HOT,WARM,.3):sup,hR:ret,bL:ret,z1R:ret,z2:C.warm,byp:mix(WARM,COLD,.3),dS:C.hot};
  Object.keys(G).forEach(function(k){var g=G[k],tg=act[k]?1:0;g.a+=(tg-g.a)*Math.min(1,dt*3);if(t<.05)g.a=tg;g.off+=dt*95*g.a;
   for(var j=0;j<g.d.length;j++){var s=(g.off+j*26)%(g.d.length*26);if(s>g.L||g.a<.03){g.d[j].setAttribute('opacity',0);continue}
    var q=g.p.getPointAtLength(s),c=col[k];
    if(k==='dS'){var f=s/g.L;c=f<.55?C.hot:mix(HOT,WARM,Math.min(1,(f-.55)*3))}
    if(k==='z2'){var f2=s/g.L;c=f2<.45?C.warm:mix(WARM,COLD,.3)}
    g.d[j].setAttribute('cx',q.x.toFixed(1));g.d[j].setAttribute('cy',q.y.toFixed(1));g.d[j].setAttribute('fill',c);g.d[j].setAttribute('opacity',(.95*g.a).toFixed(2))}});
  for(k=0;k<5;k++){var w3=(t*.5+k/5)%1;hxp[k].setAttribute('cx',309);hxp[k].setAttribute('cy',(275+w3*170).toFixed(1));hxp[k].setAttribute('fill',mix(cm?COLD:HOT,OK,.3));hxs[k].setAttribute('cx',331);hxs[k].setAttribute('cy',(445-w3*170).toFixed(1));hxs[k].setAttribute('fill',mix(cm?COLD:WARM,cm?COLD:HOT,w3))}
  ang+=dt*400;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 89 360)');
  [[pI,1],[pO,1],[pC,!cm]].forEach(function(a){var P_=a[0];P_.a+=dt*(a[1]?700:0);P_.g.setAttribute('transform','rotate('+(P_.a%360).toFixed(1)+' '+P_.x+' '+P_.y+')');P_.g.setAttribute('opacity',a[1]?1:.35);P_.c.setAttribute('stroke',a[1]?C.brand:C.line)});
  sv.setAttribute('fill',dh?C.warm:cm?C.cold:C.hot);sv.setAttribute('stroke',C.ink);
  mv.setAttribute('fill',cm?'var(--card)':C.warm);mv.setAttribute('stroke',C.ink);
  var tgH=dh?1:.35;heat+=(tgH-heat)*dt*.4;dhw.setAttribute('fill',tc(.25+.6*heat));dhw.setAttribute('opacity',.35);
  var tb=cm?.1:dh?.6-.25*u:.85;bl.setAttribute('fill',tc(tb));bl.setAttribute('opacity',.45);
  rad.forEach(function(g){g.setAttribute('stroke',cm?C.cold:C.hot)});fh.setAttribute('stroke',cm?C.line:C.warm);
  buf.setAttribute('stroke',dh?C.warm:C.line);sfv.setAttribute('stroke',C.line);sfv.setAttribute('fill',C.hot);av.setAttribute('stroke',C.line);mw.setAttribute('stroke',C.line);mw.setAttribute('fill','var(--card)');hx.setAttribute('stroke',C.line);
  st.textContent=p===1?'опалення: SV1 → зона 1 і буфер, зона 2 через змішувач':p===2?'ГВП: SV1 → змійовик бака, зони живить буфер':'охолодження: лише зона 1';
  st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o2=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o2?'true':'false');steps[k].style.setProperty('--p',o2?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* liquid injection, heat pump R32 */
var Lq=lazy(function(){
 var $=function(i){return document.getElementById(i)};
 var svg=$('lq-svg'),loop=$('lq-loop'),br=$('lq-br'),Lm=loop.getTotalLength(),Lb=br.getTotalLength(),pop=$('pop-lqi'),steps=pop.querySelectorAll('.astp');
 var f;for(f=336;f<=684;f+=18)mk('line',{'class':'fin',x1:f,y1:68,x2:f,y2:112},$('lq-cfin'));
 for(f=296;f<=584;f+=18)mk('line',{'class':'fin',x1:f,y1:428,x2:f,y2:472},$('lq-efin'));
 var A={c1:sOf(loop,Lm,320,90),c2:sOf(loop,Lm,700,90),sp:sOf(loop,Lm,820,200),v1:sOf(loop,Lm,686,450),v2:sOf(loop,Lm,600,450),e2:sOf(loop,Lm,280,450),su:sOf(loop,Lm,190,318)};
 var B={v:sOf(br,Lb,880,318),v2:sOf(br,Lb,880,342),p:sOf(br,Lb,142,270)};
 function sg(s,a,b){return Math.max(0,Math.min(1,(s-a)/(b-a)))}
 function stM(s,hot){var u;
  if(s<A.c1)return[.85+.15*hot,1];
  if(s<A.c2){u=sg(s,A.c1,A.c2);return u<.2?[(.85+.15*hot)-(.23+.15*hot)*u/.2,1]:[.62,1-(u-.2)/.8]}
  if(s<A.v1)return[.62,0];
  if(s<A.v2){u=sg(s,A.v1,A.v2);return[.62*(1-u),.1+.1*u]}
  if(s<A.e2)return[0,.2+.8*sg(s,A.v2,A.e2)];
  if(s<A.su)return[.06,1];
  return null}
 function stB(s){var u;if(s<B.v)return[.62,0];if(s<B.v2){u=sg(s,B.v,B.v2);return[.62-.3*u,.12*u]}return[.32,.12]}
 var fl=$('lq-flow'),N=60,NB=22,pm=[],pb=[],i,G=.6180339;
 for(i=0;i<N;i++)pm.push(mk('circle',{r:5},fl));for(i=0;i<NB;i++)pb.push(mk('circle',{r:5},fl));
 var heat=[],air=[];for(i=0;i<18;i++)heat.push(mk('circle',{r:3},$('lq-heat')));for(i=0;i<16;i++)air.push(mk('circle',{r:3},$('lq-air')));
 function dot(d,q,T,x,k,op){var c=tc(T);d.setAttribute('cx',q.x.toFixed(1));d.setAttribute('cy',q.y.toFixed(1));d.setAttribute('opacity',op.toFixed(2));
  if(((k*G)%1)<x){d.setAttribute('r',4.5);d.setAttribute('fill','none');d.setAttribute('stroke',c);d.setAttribute('stroke-width',2.2)}
  else{d.setAttribute('r',5.5);d.setAttribute('fill',c);d.setAttribute('stroke','none')}}
 /* bars */
 var bg=$('lq-bars'),BX=372,BW=330,bars=[],lim;
 [['Температура нагнітання',206],['Оберти компресора',260],['Тепло в опалення',314]].forEach(function(r){
  var t=mk('text',{'class':'side',x:BX,y:r[1]-10},bg);t.textContent=r[0];
  mk('rect',{x:BX,y:r[1],width:BW,height:12,rx:6,fill:'var(--track)'},bg);
  var b=mk('rect',{x:BX,y:r[1],width:10,height:12,rx:6},bg),v=mk('text',{'class':'side',x:BX+BW,y:r[1]-10,'text-anchor':'end',style:'font-weight:700'},bg);bars.push({b:b,v:v})});
 lim=mk('path',{d:'M'+(BX+BW*.86)+',198 V224',stroke:'var(--hot)','stroke-width':3,'stroke-dasharray':'4 3'},bg);
 var limT=mk('text',{'class':'side',x:BX+BW*.86,y:236,'text-anchor':'middle',style:'font-size:11px'},bg);limT.textContent='межа';
 var rot=$('lq-rot'),port=$('lq-port'),v2=$('lq-v2'),injl=$('lq-injlbl');
 var step=1,stT=0,STAGE=7,tt=0,ang=0,inj=0,td=.6,fr=.95,v=Lm/15;
 function setStep(n){step=n;stT=0;if(n===1){td=.6;fr=.95;inj=0}var j;
  for(j=0;j<steps.length;j++){steps[j].setAttribute('aria-pressed',+steps[j].getAttribute('data-k')===n?'true':'false');steps[j].style.setProperty('--p',0)}}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){setStep(+this.getAttribute('data-k'))});
 function upd(dt){var u=Math.min(1,stT/STAGE),tgI=step===1?0:1,tgT,tgF;
  inj+=(tgI-inj)*Math.min(1,dt*2);
  if(step===1){tgT=u<.3?.6+.27*u/.3:.86;tgF=u<.3?.95:.95-.4*sg(u,.3,.6)}
  else if(step===2){tgT=.62;tgF=fr}
  else{tgT=.62;tgF=.95}
  td+=(tgT-td)*Math.min(1,dt*1.6);fr+=(tgF-fr)*Math.min(1,dt*(step===3?1.2:2))}
 function render(){var k,s,q,st,hot=Math.max(0,(td-.6)/.26);
  var sp=v*(.45+.6*fr);
  for(k=0;k<N;k++){s=((k/N)*Lm+tt*sp)%Lm;q=loop.getPointAtLength(s);st=stM(s,hot);if(!st){pm[k].setAttribute('opacity',0);continue}dot(pm[k],q,st[0],st[1],k,.9)}
  for(k=0;k<NB;k++){s=((k/NB)*Lb+tt*sp*.8)%Lb;q=br.getPointAtLength(s);st=stB(s);dot(pb[k],q,st[0],st[1],k+7,.9*inj*(s>B.p-6?0:1))}
  var hf=.25+.75*fr;
  for(k=0;k<heat.length;k++){var p=((k*.37)+tt*.35)%1,x=340+(k%9)*42+(k>8?21:0);
   heat[k].setAttribute('cx',x);heat[k].setAttribute('cy',(54-p*44).toFixed(1));heat[k].setAttribute('fill',tc(.78+.2*p));
   heat[k].setAttribute('opacity',((k/heat.length<hf)?.9*Math.min(1,(1-p)*3,p*6):0).toFixed(2))}
  for(k=0;k<air.length;k++){var pa=((k*.41)+tt*.3)%1,xa=300+(k%8)*38+(k>7?19:0);
   air[k].setAttribute('cx',xa);air[k].setAttribute('cy',(348+pa*66).toFixed(1));air[k].setAttribute('fill',mix(hex(C.cold),hex(C.cold),pa));
   air[k].setAttribute('opacity',(.7*Math.min(1,(1-pa)*4,pa*5)).toFixed(2))}
  rot.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 190 270)');
  port.setAttribute('fill',inj>.5?C.warm:C.line);v2.classList.toggle('off',inj<.5);v2.classList.toggle('active',step===2);
  injl.textContent=inj>.5?'рідина в компресор':'впорскування закрите';
  var tdC=td>.83?C.hot:mix(hex(C.warm),hex(C.hot),Math.max(0,(td-.6)/.25));
  bars[0].b.setAttribute('width',(BW*td).toFixed(1));bars[0].b.setAttribute('fill',tdC);bars[0].v.textContent=td>.83?'на межі':'норма';bars[0].v.setAttribute('fill',td>.83?C.hot:C.ok);
  bars[1].b.setAttribute('width',(BW*fr).toFixed(1));bars[1].b.setAttribute('fill',C.brand);bars[1].v.textContent=fr>.85?'високі':'знижені';bars[1].v.setAttribute('fill',fr>.85?C.ok:C.warm);
  bars[2].b.setAttribute('width',(BW*fr).toFixed(1));bars[2].b.setAttribute('fill',C.warm);bars[2].v.textContent=fr>.85?'повне':'менше';bars[2].v.setAttribute('fill',fr>.85?C.ok:C.warm);
  var b=pop.querySelector('.astp[aria-pressed="true"]');if(b)b.style.setProperty('--p',Math.min(1,stT/STAGE).toFixed(3))}
 setStep(1);
 return{tick:function(dt){tt+=dt;stT+=dt;ang+=dt*(120+300*fr);upd(dt);if(stT>=STAGE)setStep(step%3+1);render()},render:render}
});
var W7m=document.getElementById('pop-wt75m')?lazy(function(){return WtEng({id:'wt75m',pre:'w9-',max:75,note:'+75 °C навіть при −15 °C надворі'})}):null;
/* operating range */
var Rc=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-rngac'),steps=pop.querySelectorAll('.astp'),i;
 var sc=$('rc-scene'),sl=$('rc-scale');
 /* house */
 mk('path',{d:'M90,250 L190,180 L290,250 V380 H90 Z',fill:'var(--card)',stroke:'var(--line)','stroke-width':2,'stroke-linejoin':'round'},sc);
 var win=mk('rect',{x:160,y:280,width:60,height:50,rx:4,'stroke-width':2,stroke:'var(--line)'},sc);
 mk('path',{d:'M190,280 V330 M160,305 H220',stroke:'var(--line)','stroke-width':2},sc);
 var room=mk('text',{x:190,y:366,'text-anchor':'middle',style:'font:700 13px Manrope,sans-serif'},sc);
 /* outdoor unit */
 mk('rect',{x:320,y:270,width:96,height:110,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},sc);
 mk('circle',{cx:368,cy:310,r:30,fill:'none',stroke:'var(--line)','stroke-width':2},sc);
 var fan=mk('g',{},sc);for(i=0;i<3;i++)mk('path',{d:'M368,310 q10,-13 1,-27 q-10,7 -1,27',fill:'var(--mut)',transform:'rotate('+i*120+' 368 310)'},fan);
 mk('text',{x:368,y:364,'class':'side','text-anchor':'middle',style:'font-size:13px;font-weight:700'},sc).textContent='ЗБ';
 var pipe='M320,330 H300 V300 H290';mk('path',{d:'M320,320 H290',stroke:'var(--pipe)','stroke-width':6,'stroke-linecap':'round'},sc);
 var pd=[];for(i=0;i<3;i++)pd.push(mk('circle',{r:3.5,cy:320},sc));
 mk('line',{x1:40,x2:440,y1:380,y2:380,stroke:'var(--line)','stroke-width':2},sc);
 /* weather */
 var snow=[];for(i=0;i<26;i++)snow.push(mk('circle',{r:2.4,fill:'#fff',stroke:'#9fb4c4','stroke-width':.8},sc));
 var sun=mk('circle',{cx:390,cy:120,r:24},sc),rays=mk('g',{},sc);for(i=0;i<8;i++)mk('line',{x1:390,y1:84,x2:390,y2:74,'stroke-width':3,'stroke-linecap':'round',transform:'rotate('+i*45+' 390 120)'},rays);
 var bigT=mk('text',{x:70,y:130,style:'font:800 44px Manrope,sans-serif'},sc);
 var mode=mk('g',{},sc),mr=mk('rect',{x:70,y:146,height:30,rx:15},mode),mt=mk('text',{x:84,y:166,style:'font:800 15px Manrope,sans-serif'},mode);
 /* scale */
 var X0=500,X1=920,TMIN=-40,TMAX=60;function X(T){return X0+(T-TMIN)/(TMAX-TMIN)*(X1-X0)}
 mk('text',{x:X0,y:96,'class':'name',style:'font-size:18px'},sl).textContent='Температура надворі';
 var mline=mk('line',{y1:120,y2:300,'stroke-width':2.5,opacity:.6},sl);
 function band(y,a,b,col,lab,rng){mk('rect',{x:X0,y:y,width:X1-X0,height:26,rx:13,fill:'var(--track)'},sl);
  var r=mk('rect',{x:X(a),y:y,width:X(b)-X(a),height:26,rx:13,fill:col},sl);
  mk('text',{x:X0,y:y-8,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},sl).textContent=lab;
  mk('text',{x:X1,y:y-8,'class':'side','text-anchor':'end',style:'font-size:14px'},sl).textContent=rng;return r}
 var bH=band(150,-20,24,'var(--warm)','Обігрів','−20…+24 °C'),bC=band(230,-15,50,'var(--cold)','Охолодження','−15…+50 °C');
 [-20,-15,0,24,50].forEach(function(T){mk('line',{x1:X(T),x2:X(T),y1:266,y2:276,stroke:'var(--mut)','stroke-width':1.5},sl);
  mk('text',{x:X(T),y:294,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent=(T>0?'+':T<0?'−':'')+Math.abs(T)});
 var both=mk('rect',{x:X(-15),y:310,width:X(24)-X(-15),height:6,rx:3},sl);
 mk('text',{x:(X(-15)+X(24))/2,y:336,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent='обидва режими';
 var mdot=mk('circle',{r:9,stroke:'#fff','stroke-width':3},sl),mlab=mk('text',{y:116,'text-anchor':'middle',style:'font:800 15px Manrope,sans-serif'},sl);
 var hOk=mk('text',{x:X0,y:390,style:'font:700 15px Manrope,sans-serif'},sl),cOk=mk('text',{x:X0,y:416,style:'font:700 15px Manrope,sans-serif'},sl);
 /* temperature profile */
 var K=[[0,10],[3.2,-20],[5.2,-20],[10,10],[13.2,50],[15.2,50],[20,10]],TT=20,t=0,st=$('rc-stat'),ang=0,last=0;
 function temp(x){for(var j=1;j<K.length;j++)if(x<=K[j][0]){var u=(x-K[j-1][0])/(K[j][0]-K[j-1][0]);u=u*u*(3-2*u);return K[j-1][1]+(K[j][1]-K[j-1][1])*u}return 10}
 function ph(T){return T<=-16?1:T>=30?3:2}
 var jump={1:4.2,2:0.2,3:14.2};
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=jump[+this.getAttribute('data-k')];last=t});
 function fmt(T){var r=Math.round(T);return(r>0?'+':r<0?'−':'')+Math.abs(r)+' °C'}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var T=temp(t),p=ph(T),j;
  var u=(T-(-20))/70,c=tc(u);
  $('rc-s1').setAttribute('stop-color',mix(hex(C.box),hex(T<10?C.cold:C.hot),Math.min(.45,Math.abs(T-10)/60)));$('rc-s2').setAttribute('stop-color',C.box);
  bigT.textContent=fmt(T);bigT.setAttribute('fill',c);
  var heat=T<18;mr.setAttribute('fill',heat?C.warm:C.cold);mt.setAttribute('fill','#fff');mt.textContent=heat?'Обігрів працює':'Охолодження працює';mr.setAttribute('width',heat?150:190);
  win.setAttribute('fill',mix(hex(C.box),hex(heat?C.warm:C.cold),.35));room.setAttribute('fill',C.ink);room.textContent=heat?'тепло':'прохолодно';
  for(j=0;j<snow.length;j++){var su=((t*.18+j*.071)%1),sx=50+((j*53)%380)+8*Math.sin(t*2+j);snow[j].setAttribute('cx',sx.toFixed(1));snow[j].setAttribute('cy',(76+su*300).toFixed(1));
   snow[j].setAttribute('opacity',T<0?Math.min(1,-T/12)*Math.min(1,(1-su)*4):0)}
  var so=T>20?Math.min(1,(T-20)/20):0;sun.setAttribute('fill',C.warm);sun.setAttribute('opacity',so);rays.setAttribute('stroke',C.warm);rays.setAttribute('opacity',so);rays.setAttribute('transform','rotate('+(t*20%360).toFixed(1)+' 390 120)');
  ang+=dt*500;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 368 310)');
  for(j=0;j<pd.length;j++){var pu=((t*.9+j/3)%1);pd[j].setAttribute('cx',(320-30*pu).toFixed(1));pd[j].setAttribute('fill',heat?C.hot:C.cold)}
  var mx=X(T);mline.setAttribute('x1',mx);mline.setAttribute('x2',mx);mline.setAttribute('stroke',c);mdot.setAttribute('cx',mx);mdot.setAttribute('cy',300);mdot.setAttribute('fill',c);
  mlab.setAttribute('x',Math.max(X0+30,Math.min(X1-30,mx)));mlab.textContent=fmt(T);mlab.setAttribute('fill',c);
  var hon=T>=-20.5&&T<=24.5,con=T>=-15.5&&T<=50.5;
  bH.setAttribute('opacity',hon?1:.35);bC.setAttribute('opacity',con?1:.35);both.setAttribute('fill',C.ok);both.setAttribute('opacity',hon&&con?1:.3);
  hOk.textContent='Обігрів: '+(hon?'доступний ✓':'поза діапазоном');hOk.setAttribute('fill',hon?C.ok:C.mut);
  cOk.textContent='Охолодження: '+(con?'доступне ✓':'поза діапазоном');cOk.setAttribute('fill',con?C.ok:C.mut);
  st.textContent=p===1?'сильний мороз, обігрів працює':p===3?'сильна спека, охолодження працює':'міжсезоння';st.setAttribute('fill',C.mut);
  for(j=0;j<steps.length;j++){var on=+steps[j].getAttribute('data-k')===p;steps[j].setAttribute('aria-pressed',on?'true':'false');steps[j].style.setProperty('--p',on?1:0)}}
 return{tick:function(dt){t+=dt;if(t>=TT){t=0;last=0}render()},render:render}
});
/* operating range */
var Rm=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-rngmc'),steps=pop.querySelectorAll('.astp'),i;
 var sc=$('rm-scene'),sl=$('rm-scale');
 /* house */
 mk('path',{d:'M90,250 L190,180 L290,250 V380 H90 Z',fill:'var(--card)',stroke:'var(--line)','stroke-width':2,'stroke-linejoin':'round'},sc);
 var win=mk('rect',{x:160,y:280,width:60,height:50,rx:4,'stroke-width':2,stroke:'var(--line)'},sc);
 mk('path',{d:'M190,280 V330 M160,305 H220',stroke:'var(--line)','stroke-width':2},sc);
 var room=mk('text',{x:190,y:366,'text-anchor':'middle',style:'font:700 13px Manrope,sans-serif'},sc);
 /* outdoor unit */
 mk('rect',{x:320,y:270,width:96,height:110,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},sc);
 mk('circle',{cx:368,cy:310,r:30,fill:'none',stroke:'var(--line)','stroke-width':2},sc);
 var fan=mk('g',{},sc);for(i=0;i<3;i++)mk('path',{d:'M368,310 q10,-13 1,-27 q-10,7 -1,27',fill:'var(--mut)',transform:'rotate('+i*120+' 368 310)'},fan);
 mk('text',{x:368,y:364,'class':'side','text-anchor':'middle',style:'font-size:13px;font-weight:700'},sc).textContent='ЗБ';
 var pipe='M320,330 H300 V300 H290';mk('path',{d:'M320,320 H290',stroke:'var(--pipe)','stroke-width':6,'stroke-linecap':'round'},sc);
 var pd=[];for(i=0;i<3;i++)pd.push(mk('circle',{r:3.5,cy:320},sc));
 mk('line',{x1:40,x2:440,y1:380,y2:380,stroke:'var(--line)','stroke-width':2},sc);
 /* weather */
 var snow=[];for(i=0;i<26;i++)snow.push(mk('circle',{r:2.4,fill:'#fff',stroke:'#9fb4c4','stroke-width':.8},sc));
 var sun=mk('circle',{cx:390,cy:120,r:24},sc),rays=mk('g',{},sc);for(i=0;i<8;i++)mk('line',{x1:390,y1:84,x2:390,y2:74,'stroke-width':3,'stroke-linecap':'round',transform:'rotate('+i*45+' 390 120)'},rays);
 var bigT=mk('text',{x:70,y:130,style:'font:800 44px Manrope,sans-serif'},sc);
 var mode=mk('g',{},sc),mr=mk('rect',{x:70,y:146,height:30,rx:15},mode),mt=mk('text',{x:84,y:166,style:'font:800 15px Manrope,sans-serif'},mode);
 /* scale */
 var X0=500,X1=920,TMIN=-40,TMAX=60;function X(T){return X0+(T-TMIN)/(TMAX-TMIN)*(X1-X0)}
 mk('text',{x:X0,y:96,'class':'name',style:'font-size:18px'},sl).textContent='Температура надворі';
 var mline=mk('line',{y1:120,y2:300,'stroke-width':2.5,opacity:.6},sl);
 function band(y,a,b,col,lab,rng){mk('rect',{x:X0,y:y,width:X1-X0,height:26,rx:13,fill:'var(--track)'},sl);
  var r=mk('rect',{x:X(a),y:y,width:X(b)-X(a),height:26,rx:13,fill:col},sl);
  mk('text',{x:X0,y:y-8,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},sl).textContent=lab;
  mk('text',{x:X1,y:y-8,'class':'side','text-anchor':'end',style:'font-size:14px'},sl).textContent=rng;return r}
 var bH=band(150,-15,24,'var(--warm)','Обігрів','−15…+24 °C'),bC=band(230,-15,50,'var(--cold)','Охолодження','−15…+50 °C');
 [-15,0,24,50].forEach(function(T){mk('line',{x1:X(T),x2:X(T),y1:266,y2:276,stroke:'var(--mut)','stroke-width':1.5},sl);
  mk('text',{x:X(T),y:294,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent=(T>0?'+':T<0?'−':'')+Math.abs(T)});
 var both=mk('rect',{x:X(-15),y:310,width:X(24)-X(-15),height:6,rx:3},sl);
 mk('text',{x:(X(-15)+X(24))/2,y:336,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent='обидва режими';
 var mdot=mk('circle',{r:9,stroke:'#fff','stroke-width':3},sl),mlab=mk('text',{y:116,'text-anchor':'middle',style:'font:800 15px Manrope,sans-serif'},sl);
 var hOk=mk('text',{x:X0,y:390,style:'font:700 15px Manrope,sans-serif'},sl),cOk=mk('text',{x:X0,y:416,style:'font:700 15px Manrope,sans-serif'},sl);
 /* temperature profile */
 var K=[[0,10],[3.2,-15],[5.2,-15],[10,10],[13.2,50],[15.2,50],[20,10]],TT=20,t=0,st=$('rm-stat'),ang=0,last=0;
 function temp(x){for(var j=1;j<K.length;j++)if(x<=K[j][0]){var u=(x-K[j-1][0])/(K[j][0]-K[j-1][0]);u=u*u*(3-2*u);return K[j-1][1]+(K[j][1]-K[j-1][1])*u}return 10}
 function ph(T){return T<=-12?1:T>=30?3:2}
 var jump={1:4.2,2:0.2,3:14.2};
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=jump[+this.getAttribute('data-k')];last=t});
 function fmt(T){var r=Math.round(T);return(r>0?'+':r<0?'−':'')+Math.abs(r)+' °C'}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var T=temp(t),p=ph(T),j;
  var u=(T-(-15))/65,c=tc(u);
  $('rm-s1').setAttribute('stop-color',mix(hex(C.box),hex(T<10?C.cold:C.hot),Math.min(.45,Math.abs(T-10)/60)));$('rm-s2').setAttribute('stop-color',C.box);
  bigT.textContent=fmt(T);bigT.setAttribute('fill',c);
  var heat=T<18;mr.setAttribute('fill',heat?C.warm:C.cold);mt.setAttribute('fill','#fff');mt.textContent=heat?'Обігрів працює':'Охолодження працює';mr.setAttribute('width',heat?150:190);
  win.setAttribute('fill',mix(hex(C.box),hex(heat?C.warm:C.cold),.35));room.setAttribute('fill',C.ink);room.textContent=heat?'тепло':'прохолодно';
  for(j=0;j<snow.length;j++){var su=((t*.18+j*.071)%1),sx=50+((j*53)%380)+8*Math.sin(t*2+j);snow[j].setAttribute('cx',sx.toFixed(1));snow[j].setAttribute('cy',(76+su*300).toFixed(1));
   snow[j].setAttribute('opacity',T<0?Math.min(1,-T/12)*Math.min(1,(1-su)*4):0)}
  var so=T>20?Math.min(1,(T-20)/20):0;sun.setAttribute('fill',C.warm);sun.setAttribute('opacity',so);rays.setAttribute('stroke',C.warm);rays.setAttribute('opacity',so);rays.setAttribute('transform','rotate('+(t*20%360).toFixed(1)+' 390 120)');
  ang+=dt*500;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 368 310)');
  for(j=0;j<pd.length;j++){var pu=((t*.9+j/3)%1);pd[j].setAttribute('cx',(320-30*pu).toFixed(1));pd[j].setAttribute('fill',heat?C.hot:C.cold)}
  var mx=X(T);mline.setAttribute('x1',mx);mline.setAttribute('x2',mx);mline.setAttribute('stroke',c);mdot.setAttribute('cx',mx);mdot.setAttribute('cy',300);mdot.setAttribute('fill',c);
  mlab.setAttribute('x',Math.max(X0+30,Math.min(X1-30,mx)));mlab.textContent=fmt(T);mlab.setAttribute('fill',c);
  var hon=T>=-15.5&&T<=24.5,con=T>=-15.5&&T<=50.5;
  bH.setAttribute('opacity',hon?1:.35);bC.setAttribute('opacity',con?1:.35);both.setAttribute('fill',C.ok);both.setAttribute('opacity',hon&&con?1:.3);
  hOk.textContent='Обігрів: '+(hon?'доступний ✓':'поза діапазоном');hOk.setAttribute('fill',hon?C.ok:C.mut);
  cOk.textContent='Охолодження: '+(con?'доступне ✓':'поза діапазоном');cOk.setAttribute('fill',con?C.ok:C.mut);
  st.textContent=p===1?'сильний мороз, обігрів працює':p===3?'сильна спека, охолодження працює':'міжсезоння';st.setAttribute('fill',C.mut);
  for(j=0;j<steps.length;j++){var on=+steps[j].getAttribute('data-k')===p;steps[j].setAttribute('aria-pressed',on?'true':'false');steps[j].style.setProperty('--p',on?1:0)}}
 return{tick:function(dt){t+=dt;if(t>=TT){t=0;last=0}render()},render:render}
});
/* combination ratio */
var Ke=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-cref'),steps=pop.querySelectorAll('.astp'),i,j;
 var bg=$('ke-bg'),pp=$('ke-pipes'),fl=$('ke-flow'),fg=$('ke-fg'),pn=$('ke-panel'),st=$('ke-stat'),tm=$('ke-time');
 /* ODU */
 mk('rect',{x:40,y:150,width:130,height:200,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:105,y:116,'class':'name','text-anchor':'middle',style:'font-size:18px'},fg).textContent='EasyFit 25,2 кВт';
 mk('text',{x:105,y:136,'class':'side','text-anchor':'middle',style:'font-size:13px'},fg).textContent='індекс 252';
 mk('circle',{cx:105,cy:205,r:36,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M105,205 q12,-15 2,-33 q-12,8 -2,33',fill:'var(--mut)',transform:'rotate('+i*120+' 105 205)'},fan);
 mk('circle',{cx:105,cy:205,r:5,fill:'var(--card)',stroke:'var(--mut)','stroke-width':2},fg);
 mk('text',{x:52,y:290,'class':'side',style:'font-size:12px'},fg).textContent='потужність у роботі';
 mk('rect',{x:52,y:298,width:106,height:9,rx:4.5,fill:'var(--track)'},fg);var og=mk('rect',{x:52,y:298,height:9,rx:4.5},fg);
 var ov=mk('text',{x:105,y:332,'text-anchor':'middle',style:'font:800 16px Manrope,sans-serif'},fg);
 /* building 2 x 4 */
 var BX=250,BY=100,RW=100,RH=150,rooms=[];
 mk('path',{d:'M'+(BX-8)+','+BY+' H'+(BX+4*RW+8),stroke:'var(--mut)','stroke-width':4},bg);
 var IX=[45,45,36,45,36,45,36,36],CUM=[0];IX.forEach(function(v,q){CUM.push(CUM[q]+v)});var peaks=[.15,.3,.55,.8,.2,.45,.7,.9],names=['схід','схід','південь','захід','схід','офіс','південь','захід'];
 for(i=0;i<8;i++){var rx=BX+(i%4)*RW,ry=BY+Math.floor(i/4)*RH;
  var r=mk('rect',{x:rx,y:ry,width:RW,height:RH,stroke:'var(--line)','stroke-width':2},bg);
  var iu=mk('g',{},fg);mk('rect',{x:rx+RW/2-28,y:ry+14,width:56,height:14,rx:4,fill:'var(--card)',stroke:'var(--brand)','stroke-width':1.5},iu);
  mk('text',{x:rx+RW/2,y:ry+46,'text-anchor':'middle','class':'side',style:'font-size:12px'},iu).textContent=String(IX[i]);
  var air=[];for(j=0;j<4;j++)air.push(mk('circle',{r:2.4},fg));
  mk('text',{x:rx+10,y:ry+RH-30,'class':'side',style:'font-size:11.5px'},fg).textContent=names[i];
  mk('rect',{x:rx+10,y:ry+RH-22,width:RW-20,height:7,rx:3.5,fill:'var(--track)'},fg);var lb=mk('rect',{x:rx+10,y:ry+RH-22,height:7,rx:3.5},fg);
  var d='M170,250 H215 V'+(ry+21)+' H'+(rx+RW/2-28);
  var pl=mk('path',{d:d,fill:'none',stroke:'var(--pipe)','stroke-width':4,'stroke-linejoin':'round','stroke-linecap':'round'},pp);
  var p=mk('path',{d:d,fill:'none'},pp),L=p.getTotalLength(),ds=[];for(j=0;j<Math.ceil(L/34);j++)ds.push(mk('circle',{r:3.2},fl));
  rooms.push({r:r,iu:iu,air:air,lb:lb,pl:pl,p:p,L:L,ds:ds,off:0,x:rx,y:ry,pk:peaks[i],use:i!==5||true})}
 /* panel: ratio gauge */
 var PX=690,PW=230;
 mk('text',{x:PX,y:112,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},pn).textContent='Коефіцієнт комбінації';
 var big=mk('text',{x:PX,y:150,style:'font:800 30px Manrope,sans-serif'},pn);
 function gx(r){return PX+PW*r/2}
 mk('rect',{x:PX,y:164,width:PW,height:12,rx:6,fill:'var(--track)'},pn);
 var zs=mk('rect',{x:gx(.5),y:164,width:gx(1.3)-gx(.5),height:12,opacity:.25},pn),zo=mk('rect',{x:gx(1.3),y:164,width:0,height:12,opacity:0},pn);
 var gv=mk('rect',{x:PX,y:164,height:12,rx:6},pn);
 [[0,'0'],[.5,'50'],[1,'100'],[1.3,'130'],[2,'200 %']].forEach(function(q){mk('path',{d:'M'+gx(q[0])+',180 v6',stroke:'var(--mut)','stroke-width':1.5},pn);
  mk('text',{x:gx(q[0]),y:200,'text-anchor':q[0]===2?'end':'middle','class':'side',style:'font-size:12px'},pn).textContent=q[1]});
 /* panel: day chart */
 var CY=238,CH=118;
 mk('rect',{x:PX,y:CY,width:PW,height:CH,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':1.5},pn);
 mk('text',{x:PX,y:CY-8,'class':'side',style:'font-size:12.5px'},pn).textContent='навантаження за день';
 function cy(v){return CY+CH-12-(CH-36)*v/2}
 var lInst=mk('path',{d:'M'+(PX+10)+','+cy(1.29)+' H'+(PX+PW-10),'stroke-width':1.5,'stroke-dasharray':'2 4',fill:'none'},pn);
 var lOdu=mk('path',{d:'M'+(PX+10)+','+cy(1)+' H'+(PX+PW-10),'stroke-width':1.5,'stroke-dasharray':'6 4',fill:'none'},pn);
 var tInst=mk('text',{x:PX+PW-12,y:cy(1.29)-4,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},pn);tInst.textContent='під’єднано 129 %';
 var tOdu=mk('text',{x:PX+PW-12,y:cy(1)+15,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},pn);tOdu.textContent='зовнішній блок 100 %';
 var dem=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round','stroke-linejoin':'round'},pn);
 /* panel: conditions */
 var conds=['сумарно 50–130 % потужності','до 13 блоків (25,2 кВт)','до 36 блоків (61,5 кВт)','без каскадування'],CL=[];
 conds.forEach(function(c,n){var y=384+n*23;var b=mk('circle',{cx:PX+8,cy:y-5,r:8},pn),k=mk('path',{d:'M'+(PX+4)+','+(y-5)+' l3,3 l5,-6','stroke-width':2,fill:'none','stroke-linecap':'round'},pn);
  var tx2=mk('text',{x:PX+24,y:y,style:'font:600 13px Manrope,sans-serif'},pn);tx2.textContent=c;CL.push({b:b,k:k,t:tx2})});
 function g(x,m,s){return Math.exp(-Math.pow((x-m)/s,2))}
 function load(o,d){return .12+.7*g(d,o.pk,.16)}
 var MX=0;for(var x=0;x<=1;x+=.01){var s0=0;rooms.forEach(function(o){s0+=load(o,x)});MX=Math.max(MX,s0/4)}var KS=.93/MX;
 function demand(d){var s=0;rooms.forEach(function(o){s+=load(o,d)});return s/4*KS}
 var T=24,t=0,last=0,ang=0;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function ease(x){x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var n=p===1?Math.min(8,Math.floor(u/.7*8+1e-6)+(u>0?1:0)):8;if(p===1&&u<.02)n=0;var e=p===1?Math.min(1,u/.75):1;
  var ratio=CUM[p===1?n:8]/252;
  var d=p===2?u:p===3?.55:.5,Dm=p===1?Math.min(ratio*.45,.9):demand(d);
  /* time */
  var hh=8+12*d,hs=Math.floor(hh),ms=Math.floor((hh-hs)*6)*10;tm.textContent=p===2?('0'+hs).slice(-2)+':'+('0'+ms).slice(-2):'';tm.setAttribute('fill',C.ink);
  rooms.forEach(function(o,m){var on=m<n,l=on?(p===1?.45:load(o,d)*KS):0;
   o.iu.setAttribute('opacity',on?1:.15);o.pl.setAttribute('opacity',on?1:.25);
   o.r.setAttribute('fill',on?mix(hex(C.box),hex(C.cold),.05+.22*l):C.box);
   o.lb.setAttribute('width',((RW-20)*Math.min(1,l)).toFixed(1));o.lb.setAttribute('fill',mix(hex(C.cold),hex(C.hot),Math.min(1,l)));
   for(k=0;k<o.air.length;k++){var w=(t*(.4+.9*l)+(k%2)*.5)%1;o.air[k].setAttribute('cx',(o.x+RW/2-18+k*12).toFixed(1));o.air[k].setAttribute('cy',(o.y+56+w*44).toFixed(1));
    o.air[k].setAttribute('fill',C.cold);o.air[k].setAttribute('opacity',on?(Math.min(1,(1-w)*3)*(.2+.8*l)).toFixed(2):0)}
   o.off+=dt*(30+140*l);for(k=0;k<o.ds.length;k++){var s=(o.off+k*34)%(o.ds.length*34);if(!on||s>o.L||l<.05){o.ds[k].setAttribute('opacity',0);continue}
    var q=o.p.getPointAtLength(s);o.ds[k].setAttribute('cx',q.x.toFixed(1));o.ds[k].setAttribute('cy',q.y.toFixed(1));o.ds[k].setAttribute('fill',C.cold);o.ds[k].setAttribute('opacity',(.3+.6*l).toFixed(2))}});
  ang+=dt*(100+600*Dm);fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 105 205)');
  og.setAttribute('width',(106*Math.min(1,Dm)).toFixed(1));og.setAttribute('fill',mix(hex(C.cold),hex(C.hot),Dm));ov.textContent=Math.round(Dm*100)+' %';ov.setAttribute('fill',C.ink);
  big.textContent=Math.round(ratio*100)+' %';big.setAttribute('fill',C.brand);
  zs.setAttribute('fill',C.brand);zo.setAttribute('fill',C.warm);gv.setAttribute('width',(PW*ratio/2).toFixed(1));gv.setAttribute('fill',C.brand);
  lInst.setAttribute('stroke',C.mut);lOdu.setAttribute('stroke',C.ink);tInst.setAttribute('fill',C.mut);tOdu.setAttribute('fill',C.ink);
  var a='',dd=p===1?0:p===2?u:1;for(var x2=0;x2<=dd+1e-9;x2+=.01){a+=(a?'L':'M')+(PX+10+(PW-20)*x2).toFixed(1)+','+cy(demand(x2)).toFixed(1)}
  dem.setAttribute('d',p===1?'':a);dem.setAttribute('stroke',C.brand);
  CL.forEach(function(c,m){var on=p===3&&u>.1+m*.18;c.b.setAttribute('fill',on?C.ok:C.track);c.k.setAttribute('stroke',on?'#fff':'none');c.t.setAttribute('fill',on?C.ink:C.mut)});
  st.textContent=p===1?'під’єднано '+n+' з 8 блоків, індекс '+CUM[n]+' з 252':p===2?'у роботі '+Math.round(Dm*100)+' % потужності зовнішнього блока':'межа 130 %';
  st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o2=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o2?'true':'false');steps[k].style.setProperty('--p',o2?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* external static pressure */
var Se=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-espef'),steps=pop.querySelectorAll('.astp'),i,j;
 var bg=$('se-bg'),fl=$('se-flow'),fg=$('se-fg'),pn=$('se-panel'),st=$('se-stat');
 var WX=860,RY=100,FY=320;
 /* building */
 mk('rect',{x:370,y:RY,width:WX-370,height:FY-RY,fill:'var(--box)',stroke:'var(--line)','stroke-width':2},bg);
 mk('rect',{x:370,y:FY,width:WX-370,height:110,fill:'var(--box)',stroke:'var(--line)','stroke-width':1.5,opacity:.6},bg);
 mk('path',{d:'M362,'+RY+' H'+(WX+8),stroke:'var(--mut)','stroke-width':5},bg);
 mk('path',{d:'M'+WX+','+RY+' V430',stroke:'var(--mut)','stroke-width':6},bg);
 mk('path',{d:'M340,430 H950',stroke:'var(--mut)','stroke-width':2},bg);
 mk('text',{x:386,y:RY+26,'class':'side',style:'font-size:14px'},bg).textContent='техприміщення';
 /* louvres */
 function louvre(y1,y2){mk('rect',{x:WX-4,y:y1,width:8,height:y2-y1,fill:'var(--card)'},fg);for(var y=y1+4;y<y2;y+=8)mk('path',{d:'M'+(WX-6)+','+y+' l12,5',stroke:'var(--ink)','stroke-width':1.6},fg)}
 louvre(128,172);louvre(236,292);
 mk('text',{x:WX+14,y:120,'class':'side',style:'font-size:12.5px'},fg).textContent='викид';
 mk('text',{x:WX+14,y:312,'class':'side',style:'font-size:12.5px'},fg).textContent='забір';
 /* duct */
 mk('path',{d:'M548,212 V128 H'+(WX-4)+' V172 H612 V212',fill:'var(--card)',stroke:'var(--ink)','stroke-width':2,'stroke-linejoin':'round'},bg);
 mk('text',{x:640,y:122,'class':'side',style:'font-size:12.5px'},fg).textContent='повітровід';
 /* ODU */
 mk('rect',{x:520,y:212,width:120,height:FY-212,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);mk('ellipse',{cx:580,cy:212,rx:30,ry:6,fill:'none',stroke:'var(--mut)','stroke-width':2},fan);
 var fb=mk('path',{d:'M550,212 H610','stroke-width':4,'stroke-linecap':'round'},fan);
 for(i=0;i<6;i++)mk('path',{d:'M'+(526+i*0)+','+(232+i*13)+' h8 M'+(626)+','+(232+i*13)+' h8',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:580,y:272,'class':'name','text-anchor':'middle',style:'font-size:15px'},fg).textContent='ЗБ EasyFit';
 /* air paths */
 var pOut=mk('path',{d:'M580,212 V150 H950',fill:'none'},fl),Lo=pOut.getTotalLength();
 var pRec=mk('path',{d:'M580,212 V150 H'+WX+' H884 Q914,150 914,195 V240 Q914,264 884,264 H640',fill:'none'},fl),Lr=pRec.getTotalLength();
 var pIn=mk('path',{d:'M950,264 H640',fill:'none'},fl),Li=pIn.getTotalLength();
 var dO=[],dR=[],dI=[];for(i=0;i<22;i++)dO.push(mk('circle',{r:3.4},fl));for(i=0;i<24;i++)dR.push(mk('circle',{r:3.4},fl));for(i=0;i<12;i++)dI.push(mk('circle',{r:3.4},fl));
 var warn=mk('text',{x:900,y:340,'text-anchor':'end',style:'font:800 15px Manrope,sans-serif'},fg);
 /* panel */
 var PX=40,PW=280;
 function bar(y,lab){mk('text',{x:PX,y:y,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},pn).textContent=lab;
  var v=mk('text',{x:PX+PW,y:y,'text-anchor':'end',style:'font:800 15px Manrope,sans-serif'},pn);
  mk('rect',{x:PX,y:y+10,width:PW,height:10,rx:5,fill:'var(--track)'},pn);return{v:v,b:mk('rect',{x:PX,y:y+10,height:10,rx:5},pn)}}
 var bP=bar(130,'Вільний тиск вентилятора'),bT=bar(250,'Температура біля блока');
 var need=mk('path',{d:'M'+(PX+PW*60/80)+',134 v34','stroke-width':2,'stroke-dasharray':'3 3'},pn),needT=mk('text',{x:PX+PW*60/80,y:186,'text-anchor':'middle',style:'font:700 12px Manrope,sans-serif'},pn);
 needT.textContent='опір повітроводу, умовно';
 [0,35,80].forEach(function(v){mk('text',{x:PX+PW*v/80,y:156+46,'text-anchor':v===0?'start':v===80?'end':'middle','class':'side',style:'font-size:11.5px'},pn).textContent=v+(v===80?' Па':'')});
  var T=21,t=0,last=0,ang=0,oO=0,oR=0,oI=0;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function place(arr,path,L,off,gap,col,op){for(var k=0;k<arr.length;k++){var s=(off+k*gap)%(arr.length*gap);if(s>L||op<=0){arr[k].setAttribute('opacity',0);continue}
  var q=path.getPointAtLength(s);arr[k].setAttribute('cx',q.x.toFixed(1));arr[k].setAttribute('cy',q.y.toFixed(1));arr[k].setAttribute('fill',typeof col==='function'?col(s/L):col);arr[k].setAttribute('opacity',op)}}
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var P=p===1?35:p===2?Math.round(35+45*Math.min(1,u/.8)):80;
  var ok=P>=60,rec=p===1?1:Math.max(0,(60-P)/25),Tm=p===1?Math.min(1,.35+u*.8):p===2?Math.max(.3,.95-.65*(P-35)/45):.3;
  ang+=dt*(6+10*P/80);fb.setAttribute('d','M'+(580-30*Math.cos(ang)).toFixed(1)+',212 H'+(580+30*Math.cos(ang)).toFixed(1));fb.setAttribute('stroke',C.mut);
  oO+=dt*(40+180*P/80);oR+=dt*60;oI+=dt*(60+60*P/80);
  place(dO,pOut,Lo,oO,40,function(f){return tc(.75-.15*f)},rec>.5?0:.9);
  place(dR,pRec,Lr,oR,30,function(f){return tc(.8-.2*f)},rec>.5?.9:0);
  place(dI,pIn,Li,oI,26,tc(rec>.5?.55:.1),.9);
  warn.textContent=rec>.5?'тепле повітря повертається на вхід':'';warn.setAttribute('fill',C.hot);
  bP.b.setAttribute('width',(PW*P/80).toFixed(1));bP.b.setAttribute('fill',ok?C.ok:C.hot);bP.v.textContent=P+' Па';bP.v.setAttribute('fill',ok?C.ok:C.hot);
  need.setAttribute('stroke',C.ink);needT.setAttribute('fill',C.mut);
  bT.b.setAttribute('width',(PW*Tm).toFixed(1));bT.b.setAttribute('fill',Tm>.45?tc(Tm):C.ok);bT.v.textContent=Tm>.7?'спекотно':Tm>.45?'тепло':'норма';bT.v.setAttribute('fill',Tm>.45?tc(Tm):C.ok);
  st.textContent=p===1?'стандартна модель: тиску не вистачає':p===2?'тиск '+P+' Па':'повітря виходить через фасад';st.setAttribute('fill',p===1?C.hot:C.mut);
  for(k=0;k<steps.length;k++){var o2=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o2?'true':'false');steps[k].style.setProperty('--p',o2?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* site controller: tiles with data-anim open an expanding window */
var REG={evi:E,hl:Hh,adr:Aa,vs:Vv,inv:Ii,rng:Rr,cas:Cc,pipe:Pp,pipeef:Pe,cr:Kk,esp:Ss,mx:Mx,m3:Tm,hr:Hr,hr26:H6,wt65:W65,wt75:W75,wt85:W85,evihp:Eh,rp:Rp,rngat:Ra,crat:Ka,hmat:Hm,qp:Qp,qf:Qf,acq:Aq,ace:Ae,acg:Ag,acqm:Am,ch16:G16,chbms:Mb,aqls:Qs,lqi:Lq,hr43:H43,wt75m:W7m,rngac:Rc,rngmc:Rm,cref:Ke,espef:Se};
var playing=true,last=null,raf=null,cur=null,curKey=null,curTile=null;
var pn=document.createElement('div');pn.className='avpn';pn.hidden=true;pn.setAttribute('role','dialog');pn.setAttribute('aria-label',LBL_DIALOG);
var ov=document.createElement('div');ov.className='avov';ov.hidden=true;document.body.appendChild(ov);document.body.appendChild(pn);
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function frame(ts){if(!cur){raf=null;return}if(last===null)last=ts;var dt=Math.min(.1,(ts-last)/1000);last=ts;REG[curKey].tick(dt);raf=requestAnimationFrame(frame)}
function place(tile){var r=tile.getBoundingClientRect(),W=innerWidth,H=innerHeight,w=Math.min(+cur.getAttribute('data-w'),W-24);
 pn.style.width=w+'px';pn.style.maxHeight=(H-24)+'px';var h=Math.min(pn.scrollHeight,H-24);
 var left=Math.max(12,Math.min(r.left+r.width/2-w/2,W-w-12)),top=Math.max(12,Math.min(r.top-16,H-h-12));
 pn.style.left=left+'px';pn.style.top=top+'px';return{r:r,left:left,top:top,w:w,h:h}}
function flipFrom(g){return'translate('+(g.r.left-g.left).toFixed(1)+'px,'+(g.r.top-g.top).toFixed(1)+'px) scale('+(g.r.width/g.w).toFixed(3)+','+(g.r.height/g.h).toFixed(3)+')'}
function open(tile){if(curTile===tile)return;if(cur)closeNow();
 curKey=tile.getAttribute('data-anim');cur=document.getElementById('pop-'+curKey);if(!cur||!REG[curKey])return;curTile=tile;
 REG[curKey].init();pn.appendChild(cur);pn.hidden=false;ov.hidden=false;pal();
 var g=place(tile);
 if(!reduce){pn.classList.remove('anim');pn.style.transform=flipFrom(g);pn.style.opacity='0';pn.offsetWidth;pn.classList.add('anim');pn.style.transform='none';pn.style.opacity='1'}
 else{pn.style.transform='none';pn.style.opacity='1'}
 requestAnimationFrame(function(){ov.classList.add('on')});var x=cur.querySelector('.ax');if(x)x.focus({preventScroll:true});
 REG[curKey].render();if(!reduce){last=null;if(!raf)raf=requestAnimationFrame(frame)}}
function closeNow(){if(!cur)return;store.appendChild(cur);pn.hidden=true;ov.hidden=true;ov.classList.remove('on');cur=null;curKey=null;curTile=null}
function close(){if(!cur)return;var tile=curTile;
 if(reduce){closeNow();tile.focus();return}
 var g={r:tile.getBoundingClientRect(),left:parseFloat(pn.style.left),top:parseFloat(pn.style.top),w:pn.offsetWidth,h:pn.offsetHeight};
 pn.style.transform=flipFrom(g);pn.style.opacity='0';ov.classList.remove('on');
 var c=cur;setTimeout(function(){if(cur===c)closeNow()},260);tile.focus({preventScroll:true})}
Array.prototype.forEach.call(document.querySelectorAll('[data-anim]'),function(t){
 t.addEventListener('click',function(){open(t)});
 t.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();open(t)}})});
pn.addEventListener('click',function(e){if(e.target.closest('.ax'))close()});
ov.addEventListener('click',close);
addEventListener('keydown',function(e){if(e.key==='Escape')close()});
addEventListener('resize',function(){if(cur){pn.classList.remove('anim');place(curTile)}});
var INL=[];
Array.prototype.forEach.call(document.querySelectorAll('[data-anim-inline]'),function(h){var k=h.getAttribute('data-anim-inline'),p=document.getElementById('pop-'+k);if(!p||!REG[k])return;
 REG[k].init();h.appendChild(p);INL.push(k);pal();REG[k].render();if(reduce||!('IntersectionObserver' in window))return;
 var vis=false,lt=null;function f(ts){if(!vis){lt=null;return}if(lt===null)lt=ts;var dt=Math.min(.1,(ts-lt)/1000);lt=ts;REG[k].tick(dt);requestAnimationFrame(f)}
 new IntersectionObserver(function(es){var v=es[0].isIntersecting;if(v&&!vis){vis=true;requestAnimationFrame(f)}else if(!v)vis=false}).observe(h)});
new MutationObserver(function(){pal();if(cur)REG[curKey].render();INL.forEach(function(k){REG[k].render()})}).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
})();
