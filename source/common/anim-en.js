(function(){if(!document.querySelector("[data-anim],[data-anim-inline]"))return;
var LBL_DIALOG="Feature animation";
var st=document.createElement("style");st.textContent=":root{--cold:#2c78b0;--warm:#e8862a;--hot:#d5361e;--warm-text:#a85400;--ok:#1f9d6b;--brand:var(--red);--box:#f8fafb;--card:#f8fafb;--track:#d4dde4;--pipe:#a7b8c6;--on:#fff;--shadow:0 24px 60px rgba(16,32,44,.22)}:root[data-theme=dark]{--cold:#5ba8de;--warm:#f4a04a;--hot:#ff6b4e;--warm-text:#f4a04a;--ok:#3ccf95;--box:#14223a;--card:#14223a;--track:#1f2d45;--pipe:#4a6582;--on:#0b1220;--shadow:0 24px 60px rgba(0,0,0,.55)}.feat .an{cursor:pointer;border:1.5px solid transparent;transition:border-color .2s}.feat .an:hover,.feat .an:focus-visible{border-color:var(--red);outline:none}.feat .ahint{position:absolute;right:14px;top:14px;width:26px;height:26px;border-radius:50%;background:var(--red)}.feat .ahint::after{content:\"\";position:absolute;left:10px;top:8px;border-left:8px solid #fff;border-top:5px solid transparent;border-bottom:5px solid transparent}.ascheme{margin-top:8px;border:1px solid var(--line);border-radius:16px;background:var(--box);overflow:hidden}.ascheme .apop{padding:14px 16px 16px}.ascheme .aph{padding-right:0}.ascheme .aph h3{display:none}.ascheme .apctl{display:none}@media(max-width:700px){.ascheme .apop{overflow-x:auto}.ascheme .apop>svg{min-width:720px}}.apop button:focus-visible{outline:3px solid var(--red);outline-offset:2px}/* expanded window */\n.avov{position:fixed;inset:0;background:rgba(8,18,26,.28);opacity:0;transition:opacity .25s;z-index:20}\n.avov.on{opacity:1}\n.avpn{position:fixed;z-index:21;background:var(--bg);border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow);transform-origin:0 0;overflow:auto;overscroll-behavior:contain}\n.avpn.anim{transition:transform .32s cubic-bezier(.2,.8,.2,1),opacity .25s}\n.apop{position:relative;padding:18px 20px 20px}\n.apop .aph{padding-right:52px}\n.apop .ax{position:absolute;top:14px;right:14px}\n.aph{display:flex;gap:12px 18px;align-items:flex-start;justify-content:space-between;flex-wrap:wrap;margin-bottom:6px}\n.aph h3{font-size:22px;line-height:1.2;margin:0 0 4px;font-weight:800}\n.aph p{margin:0;color:var(--mut);font-size:14.5px;max-width:80ch}\n.aph>div:first-child{flex:1 1 420px}\n.apctl{display:flex;gap:8px;align-items:center;flex-wrap:wrap}\n.ax{width:40px;height:40px;border-radius:50%;border:0;background:var(--pan);color:var(--ink);font:400 26px/1 inherit,sans-serif;cursor:pointer}\n.ax:hover{background:var(--line)}\n.apop svg{display:block;width:100%;height:auto}\n.apop svg text{font-family:inherit,system-ui,sans-serif}\n/* EVI diagram, reference style */\n.dg{--zone:var(--cold);margin-top:6px;max-height:max(320px,calc(100vh - 360px))}\n.dg .track{fill:none;stroke:var(--pipe);stroke-width:12;stroke-linecap:round;stroke-linejoin:round}\n.dg .track.br{stroke-width:9}\n.dg .comp .shape{fill:var(--card);stroke:var(--line);stroke-width:2;transition:stroke .3s,stroke-width .3s}\n.dg .comp.active .shape{stroke:var(--zone);stroke-width:4}\n.dg .fin{stroke:var(--line);stroke-width:1.5;fill:none}\n.dg .name{font-size:21px;font-weight:700;fill:var(--ink)}\n.dg .temp{font-size:24px;font-weight:800}\n.dg .side{font-size:16px;font-weight:600;fill:var(--mut)}\n.dg .badge circle{fill:var(--mut);transition:fill .3s}\n.dg .badge text{font-size:14px;font-weight:800;fill:var(--bg);text-anchor:middle}\n.dg .badge.active circle{fill:var(--zone)}\n.dg .badge.active text{fill:var(--on)}\n.dg .valve{fill:var(--card);stroke:var(--ink);stroke-width:2;stroke-linejoin:round}\n.dg .off{opacity:.35;transition:opacity .4s}\n.alegend{display:flex;flex-wrap:wrap;gap:6px 18px;margin:8px 0 14px;font-size:13px;color:var(--mut)}\n.alegend i{display:inline-block;width:12px;height:12px;border-radius:50%;vertical-align:-1px;margin-right:6px}\n.alegend i.ring{background:transparent;border:2.5px solid var(--mut)}\n.asteps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}\n.astp{display:flex;flex-direction:column;align-items:flex-start;justify-content:flex-start;position:relative;text-align:left;font:inherit;color:var(--ink);background:transparent;border:0;border-top:3px solid var(--line);padding:12px 10px 12px 0;cursor:pointer;--p:0}\n.astp::before{content:\"\";position:absolute;top:-3px;left:0;height:3px;width:calc(var(--p)*100%);background:var(--stage)}\n.astp[aria-pressed=\"true\"]{background:var(--card);padding-left:10px}\n.astp .n{font:700 12px/1 inherit,sans-serif;color:var(--mut)}\n.astp h4{font:800 16px/1.25 inherit,sans-serif;margin:6px 0 5px}\n.astp p{margin:0 0 8px;font-size:13.5px;line-height:1.45;color:var(--mut)}\n.astp .val{font:800 17px/1.1 inherit,sans-serif}\n.astp .cap{display:block;margin-top:3px;font-size:12.5px;color:var(--mut)}\n.astp.dim{opacity:.45}\n.sb{--stage:var(--brand)}.s1{--stage:var(--hot)}.s2{--stage:var(--warm)}.s3{--stage:var(--warm)}.s4{--stage:var(--cold)}.s5{--stage:var(--cold)}\n.v-hot{color:var(--hot)}.v-warm{color:var(--warm-text)}.v-cold{color:var(--cold)}\n.asteps.st4{grid-template-columns:repeat(4,minmax(0,1fr))}\n.asteps.st3{grid-template-columns:repeat(3,minmax(0,1fr))}\n@media(max-width:860px){.asteps,.asteps.st4,.asteps.st3{grid-template-columns:repeat(2,minmax(0,1fr))}}\n@media(max-width:420px){.apop{padding:14px 14px 16px}.asteps,.asteps.st4,.asteps.st3{grid-template-columns:minmax(0,1fr)}}\n";document.head.appendChild(st);
var store=document.createElement("div");store.hidden=true;store.innerHTML="  <div class=\"apop\" id=\"pop-evi\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Vapour injection into the compressor</h3>\n        <p>Part of the liquid leaving the condenser is throttled in EEV 2 to intermediate pressure, boils in the economizer and goes to the compressor’s intermediate port. The main flow is subcooled and goes through EEV 1 to the evaporator. More refrigerant passes through the condenser, so there is more heat in frost.</p></div>\n      <div class=\"apctl\">\n        \n        <button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button>\n      </div>\n    </div>\n    <svg class=\"dg\" id=\"e-svg\" viewBox=\"0 0 960 545\" role=\"img\" aria-label=\"Diagram: compressor, condenser, economizer, EEV 2 on the injection line, EEV 1 and evaporator\">\n      <path id=\"e-loop\" class=\"track\" d=\"M190,222 V112 Q190,90 212,90 H798 Q820,90 820,112 V428 Q820,450 798,450 H212 Q190,450 190,428 Z\"/>\n      <path id=\"e-br\" class=\"track br\" d=\"M820,150 H858 Q880,150 880,172 V478 Q880,500 858,500 H132 Q110,500 110,478 V292 Q110,270 132,270 H142\"/>\n      <g class=\"comp\" data-k=\"2\"><rect class=\"shape\" x=\"320\" y=\"60\" width=\"380\" height=\"60\" rx=\"10\"/><g id=\"e-cfin\"></g></g>\n      <g class=\"comp\" data-k=\"5\"><rect class=\"shape\" x=\"280\" y=\"420\" width=\"320\" height=\"60\" rx=\"10\"/><g id=\"e-efin\"></g></g>\n      <g class=\"comp\" data-k=\"3\"><rect class=\"shape\" x=\"790\" y=\"220\" width=\"120\" height=\"160\" rx=\"10\"/><g id=\"e-plates\"></g></g>\n      <g id=\"e-heat\"></g><g id=\"e-air\"></g><g id=\"e-flow\"></g>\n      <g class=\"comp\" data-k=\"1\"><circle class=\"shape\" cx=\"190\" cy=\"270\" r=\"48\"/>\n        <g id=\"e-rot\"><path d=\"M190,232 V308 M152,270 H228\" stroke=\"var(--mut)\" stroke-width=\"3.5\" stroke-linecap=\"round\"/></g>\n        <circle cx=\"190\" cy=\"270\" r=\"7\" fill=\"var(--mut)\"/></g>\n      <circle id=\"e-port\" cx=\"142\" cy=\"270\" r=\"7\" stroke=\"var(--card)\" stroke-width=\"2\"/>\n      <g class=\"comp\" data-k=\"4\"><path class=\"shape valve\" d=\"M672,434 L700,450 L672,466 Z M728,434 L700,450 L728,466 Z\"/><path d=\"M700,450 V426\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"687\" y=\"414\" width=\"26\" height=\"12\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <g class=\"comp\" data-k=\"3\" id=\"e-trv2\"><path class=\"shape valve\" d=\"M864,162 L880,190 L896,162 Z M864,218 L880,190 L896,218 Z\"/><path d=\"M880,190 H906\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"906\" y=\"177\" width=\"12\" height=\"26\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <g class=\"badge\" data-k=\"1\"><circle cx=\"264\" cy=\"226\" r=\"12\"/><text x=\"264\" y=\"231\">1</text></g><text class=\"name\" x=\"284\" y=\"233\">Compressor</text>\n      <text class=\"side\" x=\"96\" y=\"250\" text-anchor=\"end\">port</text><text class=\"side\" x=\"96\" y=\"268\" text-anchor=\"end\">injection</text>\n      <g class=\"badge\" data-k=\"2\"><circle cx=\"334\" cy=\"150\" r=\"12\"/><text x=\"334\" y=\"155\">2</text></g><text class=\"name\" x=\"354\" y=\"157\">Condenser</text>\n      <text class=\"side\" x=\"708\" y=\"40\">heat to the building</text>\n      <g class=\"badge\" data-k=\"3\"><circle cx=\"618\" cy=\"296\" r=\"12\"/><text x=\"618\" y=\"301\">3</text></g><text class=\"name\" x=\"772\" y=\"303\" text-anchor=\"end\">Economizer</text>\n      <text class=\"name\" x=\"902\" y=\"144\" style=\"font-size:18px\">EEV 2</text>\n      <g class=\"badge\" data-k=\"4\"><circle cx=\"664\" cy=\"395\" r=\"12\"/><text x=\"664\" y=\"400\">4</text></g><text class=\"name\" x=\"684\" y=\"402\">EEV 1</text>\n      <text class=\"side\" x=\"300\" y=\"338\">outdoor air</text>\n      <g class=\"badge\" data-k=\"5\"><circle cx=\"372\" cy=\"526\" r=\"12\"/><text x=\"372\" y=\"531\">5</text></g><text class=\"name\" x=\"392\" y=\"533\">Evaporator</text>\n      <text class=\"side\" id=\"e-injlbl\" x=\"560\" y=\"524\">vapour to compressor</text>\n    </svg>\n    <div class=\"alegend\"><span><i style=\"background:var(--hot)\"></i>high pressure, hot gas</span><span><i style=\"background:var(--warm)\"></i>liquid</span><span><i style=\"background:color-mix(in srgb,var(--cold) 50%,var(--warm))\"></i>intermediate pressure</span><span><i style=\"background:var(--cold)\"></i>low pressure</span><span><i class=\"ring\"></i>vapour</span></div>\n    <div class=\"asteps\">\n      <button class=\"astp s1\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Compressor</h4><p>Compresses vapour from suction and also takes in vapour through the intermediate port.</p><span class=\"val v-hot\">2 inlets</span><span class=\"cap\">suction + injection</span></button>\n      <button class=\"astp s2\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Condenser</h4><p>Hot gas gives off heat and condenses. With injection, more refrigerant flows through it.</p><span class=\"val v-warm\">more heat</span><span class=\"cap\">into the building</span></button>\n      <button class=\"astp s3\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>EEV 2 and economizer</h4><p>Part of the liquid boils at intermediate pressure and subcools the main flow.</p><span class=\"val v-warm\">intermediate pressure</span><span class=\"cap\">vapour goes to the compressor</span></button>\n      <button class=\"astp s4\" type=\"button\" data-k=\"4\"><span class=\"n\">Stage 4</span><h4>EEV 1</h4><p>The subcooled liquid is throttled to low pressure. Less flash gas enters the evaporator.</p><span class=\"val v-cold\">low pressure</span><span class=\"cap\">after the valve</span></button>\n      <button class=\"astp s5\" type=\"button\" data-k=\"5\"><span class=\"n\">Stage 5</span><h4>Evaporator</h4><p>Refrigerant boils and takes heat from the outdoor air, even in frost.</p><span class=\"val v-cold\">down to −30 °C</span><span class=\"cap\">outdoor, heating</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-hl\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>HyperLink: any communication wiring topology</h3>\n        <p>Units do not have to be daisy-chained. The communication line can run as a star, ring, tree or a mix, whatever suits the site. This cuts installation cost and removes the risk of wrong connections. Communication reaches up to 2000 m, with protection against radio and high-voltage interference. Indoor units can be powered from a shared, individual or zone supply.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"h-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"An outdoor unit and eight indoor units connected by a HyperLink line in different topologies\">\n      <g id=\"h-wires\"></g><g id=\"h-cut\"></g><g id=\"h-dots\"></g><g id=\"h-nodes\"></g>\n      <text class=\"temp\" id=\"h-name\" x=\"560\" y=\"44\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"500\">M1 M2 communication line, up to 2000 m</text>\n      <text class=\"side\" id=\"h-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Option 1</span><h4>Daisy chain</h4><p>The usual series connection of units. Supported, but no longer required.</p><span class=\"val\">daisy chain</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Option 2</span><h4>Star</h4><p>Each unit on its own line from a single point.</p><span class=\"val\">star</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Option 3</span><h4>Ring</h4><p>The line is closed into a ring. Polarity matters here: M1 to M1, M2 to M2.</p><span class=\"val\">ring</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"4\"><span class=\"n\">Option 4</span><h4>Tree</h4><p>A trunk with branches to the units, routed as is convenient on site.</p><span class=\"val\">tree</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"5\"><span class=\"n\">Option 5</span><h4>Broken line</h4><p>If the ring line is damaged, the signal goes the other way round and the system keeps working.</p><span class=\"val\" style=\"color:var(--ok)\">system running</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-adr\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Automatic addressing of indoor units</h3>\n        <p>There is no need to set addresses with DIP switches on every unit. Set menu n44 to 0 on the master outdoor unit, and the system finds every indoor unit on the communication line and gives each a unique address. Addressing takes about 10 minutes. Afterwards the outdoor unit shows how many units it found and checks the count against the set value.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"a-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"The outdoor unit finds eight indoor units one by one and assigns addresses 00 to 07\">\n      <g id=\"a-wires\"></g><g id=\"a-dots\"></g><g id=\"a-nodes\"></g>\n      <text class=\"temp\" id=\"a-name\" x=\"600\" y=\"44\" text-anchor=\"middle\"></text>\n      <text class=\"side\" id=\"a-chk\" x=\"600\" y=\"76\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"500\">No DIP switches, everything from menu n44</text>\n      <text class=\"side\" id=\"a-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st4\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Step 1</span><h4>Start</h4><p>On the master ODU, menu n44 is set to 0 (auto addressing).</p><span class=\"val\">n44 = 0</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Step 2</span><h4>Search and addresses</h4><p>The ODU polls the communication line, finds each IDU and gives it a unique address.</p><span class=\"val\">≈ 10 min</span><span class=\"cap\">for the whole system</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Step 3</span><h4>Check</h4><p>The ODU shows “InIt” and the number of IDUs found, and checks it against the number set in menu n42.</p><span class=\"val\">0 8</span><span class=\"cap\">ODU address and IDU count</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"4\"><span class=\"n\">Step 4</span><h4>Done</h4><p>The system runs. On first start the compressor waits 3 min while the master unit finds the addresses.</p><span class=\"val\" style=\"color:var(--ok)\">running</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-vs\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Virtual sensors: no shutdown</h3>\n        <p>Up to 19 sensors sit along the outdoor unit’s refrigerant circuit, plus 4 in each indoor unit. If a physical sensor fails, the system creates a virtual sensor. Its values are calculated in real time from other sensors and built-in models of the compressor, heat exchanger and EEV. The system does not stop, and sensor backup operation can be set from 1 to 7 days.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"v-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"A refrigerant circuit with sensors; one sensor fails and is replaced by a virtual sensor calculated by a digital model\">\n      <path id=\"v-loop\" class=\"track\" d=\"M80,240 V142 Q80,120 102,120 H498 Q520,120 520,142 V378 Q520,400 498,400 H102 Q80,400 80,378 Z\"/>\n      <g class=\"comp\"><rect class=\"shape\" x=\"200\" y=\"92\" width=\"240\" height=\"56\" rx=\"10\"/><g id=\"v-fin\"></g></g>\n      <g id=\"v-flow\"></g>\n      <g class=\"comp\"><circle class=\"shape\" cx=\"80\" cy=\"270\" r=\"40\"/><g id=\"v-rot\"><path d=\"M80,238 V302 M48,270 H112\" stroke=\"var(--mut)\" stroke-width=\"3.5\" stroke-linecap=\"round\"/></g><circle cx=\"80\" cy=\"270\" r=\"6\" fill=\"var(--mut)\"/></g>\n      <g class=\"comp\"><path class=\"shape valve\" d=\"M504,250 L520,278 L536,250 Z M504,306 L520,278 L536,306 Z\"/><path d=\"M520,278 H546\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"546\" y=\"266\" width=\"12\" height=\"24\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <text class=\"side\" x=\"320\" y=\"80\" text-anchor=\"middle\">heat exchanger</text>\n      <text class=\"side\" x=\"132\" y=\"276\">compressor</text>\n      <text class=\"side\" x=\"566\" y=\"320\">EEV</text>\n      <g id=\"v-data\"></g><g id=\"v-sens\"></g>\n      <g id=\"v-twin\"></g>\n      <g id=\"v-chart\"></g>\n      <text class=\"temp\" id=\"v-name\" x=\"300\" y=\"44\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"500\">Up to 19 sensors in the ODU and 4 in each IDU</text>\n      <text class=\"side\" id=\"v-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st4\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Step 1</span><h4>Normal</h4><p>Sensors across the circuit report data in real time.</p><span class=\"val\">up to 19 sensors</span><span class=\"cap\">in each ODU</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Step 2</span><h4>Sensor failure</h4><p>A physical sensor has failed and gives no more readings.</p><span class=\"val v-hot\">failed</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Step 3</span><h4>Virtual sensor</h4><p>The value is calculated from other sensors and from models of the compressor, heat exchanger and EEV.</p><span class=\"val v-warm\">in real time</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"4\"><span class=\"n\">Step 4</span><h4>Keeps running</h4><p>The system does not stop. Sensor backup runs manually or automatically (menu n5).</p><span class=\"val\" style=\"color:var(--ok)\">1–7 days</span><span class=\"cap\">backup operation duration</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-inv\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>DC Inverter: capacity follows the load</h3>\n        <p>The outdoor unit’s DC inverter compressors and DC fans smoothly change speed to follow the room load. There is no “full on, then off” cycling, so the temperature stays steady and power is spent only on the capacity needed right now.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"i-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Over the day room load changes, and the inverter compressors and fan smoothly change speed\">\n      <g id=\"i-bg\"></g><g id=\"i-pipes\"></g><g id=\"i-flow\"></g><g id=\"i-fg\"></g><g id=\"i-ch\"></g>\n      <text class=\"temp\" id=\"i-time\" x=\"485\" y=\"44\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"500\">Illustration only, no numeric values</text>\n      <text class=\"side\" id=\"i-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Morning</span><h4>Low load</h4><p>The sun warms the east rooms. Compressors run at low frequency and the fan turns slowly.</p><span class=\"val v-cold\">low frequency</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Midday</span><h4>Peak load</h4><p>Load rises in every room, and compressor frequency rises smoothly.</p><span class=\"val v-hot\">high frequency</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Evening</span><h4>Decline</h4><p>The sun is in the west and total load falls. Output drops just as smoothly, with no switching off.</p><span class=\"val v-warm\">medium frequency</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-rng\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Operating range −30…+55 °C</h3>\n        <p>The V8 outdoor unit heats at outdoor temperatures down to −30 °C and cools up to +55 °C. Between −16 and +30 °C both modes are available. Outside the range a mode is blocked to protect the compressor and resumes by itself once the temperature is back in range.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"r-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"The outdoor temperature changes from −30 to +55 °C and the outdoor unit runs in heating or cooling\">\n      <defs><linearGradient id=\"r-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"r-s1\" offset=\"0\"/><stop id=\"r-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#r-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"r-scene\"></g><g id=\"r-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">Data from the V8 PRO service manual and the 2026 catalogue</text>\n      <text class=\"side\" id=\"r-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Frost</span><h4>Heating down to −30 °C</h4><p>Even in hard frost the outdoor unit keeps heating the building.</p><span class=\"val v-cold\">−30 °C</span><span class=\"cap\">minimum in heating</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Mid-season</span><h4>Both modes</h4><p>From −16 to +30 °C the system can both heat and cool, as needed.</p><span class=\"val v-warm\">−16…+30 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Heat</span><h4>Cooling up to +55 °C</h4><p>Cooling works even in extreme heat. Above +55 °C the mode is blocked and resumes below +52 °C.</p><span class=\"val v-hot\">+55 °C</span><span class=\"cap\">maximum in cooling</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-cas\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Cascade of up to 3 modules: up to 270 kW in one system</h3>\n        <p>Up to three outdoor modules are joined by a branch kit into one refrigerant circuit, from 8 to 96 HP (25.2–270 kW). The master module runs the whole system, modules take turns so they wear evenly, and if one module fails the system keeps running on the rest.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"c-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Three outdoor modules work as one system: they take turns, run together at peak and back each other up\">\n      <g id=\"c-pipes\"></g><g id=\"c-flow\"></g><g id=\"c-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, V8 PRO data</text>\n      <text class=\"side\" id=\"c-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st4\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Low load</h4><p>The building needs little cooling. One module runs, the other two wait.</p><span class=\"val v-cold\">1 of 3 modules</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Rotation</h4><p>Modules take turns: the one with fewer run hours starts first, so service life is used evenly.</p><span class=\"val v-warm\">turns by run hours</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Peak load</h4><p>All modules start: the master first, the slaves 5 s later. The master spreads compressor frequency evenly between them.</p><span class=\"val v-hot\">3 of 3 modules</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"4\"><span class=\"n\">Stage 4</span><h4>Backup</h4><p>If a module's compressor fails, service enables outdoor unit backup and the system runs on the remaining modules while the unit is repaired.</p><span class=\"val v-cold\">2 of 3 modules</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-pipe\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Long pipe runs: up to 1100 m in one system</h3>\n        <p>One V8 PRO system can serve a tall building: up to 1100 m of pipe in total, up to 220 m from the outdoor unit to the farthest indoor unit and up to 110 m height difference. The outdoor unit can go on the roof, with indoor units on every floor.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"p-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"An outdoor unit on the roof is piped to indoor units on every floor; allowed lengths and height differences are shown\">\n      <g id=\"p-bg\"></g><g id=\"p-pipes\"></g><g id=\"p-hl\"></g><g id=\"p-flow\"></g><g id=\"p-fg\"></g><g id=\"p-dim\"></g><g id=\"p-panel\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, V8 PRO manual data</text>\n      <text class=\"side\" id=\"p-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st4\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Whole pipe run</h4><p>All the system's pipe added up: main line, riser and branches to every indoor unit.</p><span class=\"val v-cold\">up to 1100 m</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>To the farthest unit</h4><p>The refrigerant path from the outdoor unit to the farthest indoor unit.</p><span class=\"val v-warm\">220 m, eq. 260 m</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>From the first branch joint</h4><p>From the first branch joint to the farthest unit. The manual allows up to 120 m when its conditions are met.</p><span class=\"val v-warm\">40 m, up to 120 m</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"4\"><span class=\"n\">Stage 4</span><h4>Height differences</h4><p>Up to 110 m between the outdoor and an indoor unit, up to 40 m between indoor units.</p><span class=\"val v-hot\">110 m and 40 m</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-pipeef\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Pipe runs up to 560 m in one system</h3>\n        <p>One EasyFit V8 system can serve a multi-storey building: up to 560 m of pipe in total, up to 150 m from the outdoor unit to the farthest indoor unit and up to 50 m height difference if the outdoor unit is higher (40 m if lower).</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"pe-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"An outdoor unit on the roof is piped to indoor units on every floor; allowed lengths and height differences are shown\">\n      <g id=\"pe-bg\"></g><g id=\"pe-pipes\"></g><g id=\"pe-hl\"></g><g id=\"pe-flow\"></g><g id=\"pe-fg\"></g><g id=\"pe-dim\"></g><g id=\"pe-panel\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, V8 2026 catalogue data</text>\n      <text class=\"side\" id=\"pe-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st4\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Whole pipe run</h4><p>All the system's pipe added up: main line, riser and branches to every indoor unit.</p><span class=\"val v-cold\">up to 560 m</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>To the farthest unit</h4><p>The refrigerant path from the outdoor unit to the farthest indoor unit.</p><span class=\"val v-warm\">150 m, eq. 175 m</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>From the first branch joint</h4><p>From the first branch joint to the farthest unit. The catalogue allows up to 90 m when its conditions are met.</p><span class=\"val v-warm\">40 m, up to 90 m</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"4\"><span class=\"n\">Stage 4</span><h4>Height differences</h4><p>Up to 50 m between the outdoor and an indoor unit (40 m if the outdoor unit is lower), up to 30 m between indoor units.</p><span class=\"val v-hot\">50 m and 30 m</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-cr\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>50–200 %: more indoor units than outdoor capacity</h3>\n        <p>The combination ratio is the sum of the indoor units' capacity indexes divided by the outdoor unit's index. Rooms rarely peak at the same time, so one V8 PRO outdoor unit can take indoor units for 50–130 %, or up to 200 % as an option on order.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"k-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Indoor units totalling 200 % of the outdoor unit are connected; over the day room loads change and stay within the outdoor unit's capacity\">\n      <g id=\"k-bg\"></g><g id=\"k-pipes\"></g><g id=\"k-flow\"></g><g id=\"k-fg\"></g><g id=\"k-panel\"></g>\n      <text class=\"temp\" id=\"k-time\" x=\"450\" y=\"84\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, V8 PRO manual data</text>\n      <text class=\"side\" id=\"k-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Connecting units</h4><p>Eight indoor units of index 140 are connected to a 20 HP outdoor unit (index 560). Together that is 1120, or 200 %.</p><span class=\"val v-cold\">50 → 200 %</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Not all at once</h4><p>East rooms peak in the morning, west rooms in the evening, and some rooms are empty. The actual load stays within the outdoor unit's capacity.</p><span class=\"val v-warm\">up to 100 % running</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Conditions for 200 %</h4><p>A single outdoor unit only (up to 130 % in a cascade), all indoor units with ø5 mm heat exchanger tubes, up to 40 m from the first branch joint. Option on order.</p><span class=\"val v-hot\">up to 200 %</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-esp\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Up to 120 Pa: outdoor unit in a plant room</h3>\n        <p>A standard V8 PRO outdoor unit gives up to 20 Pa of external static pressure, enough for an open roof. The high-pressure model on order gives up to 120 Pa. The fan pushes air through a duct and façade louvres, so the unit can be hidden in a plant room.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"s-svg\" viewBox=\"0 60 960 430\" role=\"img\" aria-label=\"An outdoor unit in a plant room blows warm air through a duct to the façade; at 20 Pa the air comes back, at 120 Pa it leaves the building\">\n      <g id=\"s-bg\"></g><g id=\"s-flow\"></g><g id=\"s-fg\"></g><g id=\"s-panel\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, V8 PRO manual data</text>\n      <text class=\"side\" id=\"s-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Standard 20 Pa</h4><p>The duct and louvres resist the airflow. There isn't enough pressure, some warm air comes back to the intake and the plant room gets hot.</p><span class=\"val v-hot\">recirculation</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Setting up to 120 Pa</h4><p>On the high-pressure model the pressure is set in the menu (n2) from 0 to 120 Pa in 20 Pa steps. The fan gets a higher speed limit.</p><span class=\"val v-warm\">0 → 120 Pa</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Air goes outside</h4><p>Warm air leaves through the façade louvres and fresh air comes in. The unit runs at full capacity although it stands inside the building.</p><span class=\"val v-cold\">no recirculation</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-mx\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>+11–13 %: heating reserve in frost</h3>\n        <p>Besides nominal, the V8 PRO outdoor unit has a maximum heating mode. When hard frost calls for more heat, the compressor goes to a higher frequency and the unit gives 11–13 % more heat than nominal: a 56 kW module gives up to 63 kW.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"m-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"In frost the building needs more heat than nominal capacity, and the outdoor unit switches to maximum mode, giving 11–13 % more heat\">\n      <g id=\"m-bg\"></g><g id=\"m-flow\"></g><g id=\"m-fg\"></g><g id=\"m-panel\"></g><g id=\"m-ch\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, VRF V8 2026 catalogue data</text>\n      <text class=\"side\" id=\"m-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Normal winter</h4><p>Nominal capacity is enough for the building, the unit runs in nominal mode.</p><span class=\"val v-cold\">56 kW</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Hard frost</h4><p>It gets colder outside and heat loss rises above nominal. The unit switches to maximum mode and holds the room temperature.</p><span class=\"val v-hot\">up to 63 kW</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Reserve in every module</h4><p>Maximum heating capacity of the 45–90 kW modules is 11–13 % above nominal.</p><span class=\"val v-warm\">+11–13 %</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-m3\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Three modes: heating, hot water, cooling</h3>\n        <p>One air-to-water heat pump heats the house in winter, cools it in summer and makes hot water in the tank. A 3-way valve switches heat between the heating circuit and the tank. In a split system refrigerant, not water, runs between the units, so the outdoor circuit cannot freeze.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"t-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"The heat pump heats the house, heats the hot water tank through a 3-way valve and cools the house in summer\">\n      <g id=\"t-bg\"></g><g id=\"t-pipes\"></g><g id=\"t-flow\"></g><g id=\"t-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, water temperatures approximate</text>\n      <text class=\"side\" id=\"t-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Mode 1</span><h4>Heating</h4><p>In winter the valve sends warm water to underfloor heating or radiators. Flow temperature up to +65 °C.</p><span class=\"val v-warm\">heating</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Mode 2</span><h4>Hot water</h4><p>When the tank has cooled, the 3-way valve switches heating to it. Once the water is hot, the valve sends heat back to the heating circuit.</p><span class=\"val v-hot\">hot water tank</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Mode 3</span><h4>Cooling</h4><p>In summer the heat pump runs in reverse: cold water goes to fan coils or the floor and takes heat out of the rooms.</p><span class=\"val v-cold\">cooling</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-hr\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Operating range −25…+46 °C</h3>\n        <p>The EcoHeat 500 Arctic heat pump heats at outdoor temperatures down to −25 °C, makes hot water from −25 to +46 °C and cools from −5 to +46 °C. Outside the range a mode is blocked to protect the compressor and resumes by itself.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"hr-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Outdoor temperature changes from −25 to +46 °C and the heat pump runs heating, hot water or cooling\">\n      <defs><linearGradient id=\"hr-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"hr-s1\" offset=\"0\"/><stop id=\"hr-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#hr-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"hr-scene\"></g><g id=\"hr-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">EcoHeat 2026 catalogue data</text>\n      <text class=\"side\" id=\"hr-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Frost</span><h4>Heating down to −25 °C</h4><p>Even in hard frost the heat pump heats the house and makes hot water.</p><span class=\"val v-cold\">−25 °C</span><span class=\"cap\">minimum in heating and DHW</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Mid-season</span><h4>All three modes</h4><p>From −5 to +43 °C heating, hot water and cooling are all available, as needed.</p><span class=\"val v-warm\">−5…+43 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Heat</span><h4>Cooling up to +46 °C</h4><p>In hot weather the heat pump cools the rooms and keeps making hot water.</p><span class=\"val v-hot\">+46 °C</span><span class=\"cap\">maximum in cooling and DHW</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-hr26\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Operating range −25…+46 °C</h3>\n        <p>The EcoHeat 500 Arctic Mono 26 kW heat pump heats at outdoor temperatures from −25 to +35 °C, makes hot water from −25 to +43 °C and cools from −5 to +46 °C. Outside the range a mode is blocked to protect the compressor and resumes by itself.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"h6-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Outdoor temperature changes from −25 to +46 °C and the heat pump runs heating, hot water or cooling\">\n      <defs><linearGradient id=\"h6-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"h6-s1\" offset=\"0\"/><stop id=\"h6-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#h6-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"h6-scene\"></g><g id=\"h6-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">EcoHeat 2026 catalogue data, Arctic Mono R32 26 kW</text>\n      <text class=\"side\" id=\"h6-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Frost</span><h4>Heating down to −25 °C</h4><p>Even in hard frost the heat pump heats the house and makes hot water.</p><span class=\"val v-cold\">−25 °C</span><span class=\"cap\">minimum in heating and DHW</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Mid-season</span><h4>All three modes</h4><p>From −5 to +35 °C heating, hot water and cooling are all available, as needed.</p><span class=\"val v-warm\">−5…+35 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Heat</span><h4>Cooling up to +46 °C</h4><p>In hot weather the heat pump cools the rooms. Hot water is available up to +43 °C.</p><span class=\"val v-hot\">+46 °C</span><span class=\"cap\">maximum in cooling</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-wt65\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Flow temperature up to +65 °C</h3>\n        <p>The EcoHeat 500 Arctic heat pump heats flow water to +65 °C. That is enough for underfloor heating, fan coils, radiators and hot water in the tank.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Flow water temperature rises to +65 °C and the heat pump serves more and more types of heat emitters\">\n      <g id=\"w5-bg\"></g><g id=\"w5-flow\"></g><g id=\"w5-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, typical emitter temperatures</text>\n      <text class=\"side\" id=\"w5-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Underfloor heating</h4><p>Underfloor heating needs about +35 °C. The lower the flow temperature, the more efficiently the heat pump runs.</p><span class=\"val v-warm\">~35 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Radiators</h4><p>The heat pump heats water to +55 °C and ordinary radiators work without replacement.</p><span class=\"val v-warm\">~55 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Up to +65 °C</h4><p>Maximum flow temperature. Enough for both radiators and hot water.</p><span class=\"val v-hot\">+65 °C</span><span class=\"cap\">max. water temperature</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-wt75\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Flow temperature up to +75 °C</h3>\n        <p>The EcoHeat 500 Arctic Mono R290 heat pump heats water to +75 °C even at −10 °C outdoors, and to +55 °C at −25 °C. Suits older systems with cast-iron radiators.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Flow water temperature rises to +75 °C and the heat pump serves more and more types of heat emitters\">\n      <g id=\"w7-bg\"></g><g id=\"w7-flow\"></g><g id=\"w7-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, typical emitter temperatures</text>\n      <text class=\"side\" id=\"w7-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Underfloor heating</h4><p>Underfloor heating needs about +35 °C. The lower the flow temperature, the more efficiently the heat pump runs.</p><span class=\"val v-warm\">~35 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Radiators</h4><p>The heat pump heats water to +55 °C and ordinary radiators work without replacement.</p><span class=\"val v-warm\">~55 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Up to +75 °C</h4><p>Water at +75 °C even at −10 °C outdoors. The boiler can be replaced without changing the radiators.</p><span class=\"val v-hot\">+75 °C</span><span class=\"cap\">at −10 °C outdoors</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-wt85\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Flow temperature up to +85 °C</h3>\n        <p>The EcoHeat 500 Mars R290 heat pump heats flow water to +85 °C. Suits upgrades of high-temperature systems and boiler rooms.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Flow water temperature rises to +85 °C and the heat pump serves more and more types of heat emitters\">\n      <g id=\"w8-bg\"></g><g id=\"w8-flow\"></g><g id=\"w8-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, typical emitter temperatures</text>\n      <text class=\"side\" id=\"w8-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Underfloor heating</h4><p>Underfloor heating needs about +35 °C. The lower the flow temperature, the more efficiently the heat pump runs.</p><span class=\"val v-warm\">~35 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Radiators</h4><p>The heat pump heats water to +55 °C and ordinary radiators work without replacement.</p><span class=\"val v-warm\">~55 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Up to +85 °C</h4><p>Maximum flow temperature. Enough even for high-temperature systems.</p><span class=\"val v-hot\">+85 °C</span><span class=\"cap\">max. water temperature</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-evihp\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Vapour injection into the compressor</h3>\n        <p>Part of the liquid leaving the condenser is throttled in EEV 2 to intermediate pressure, boils in the economizer and goes to the compressor’s intermediate port. The main flow is subcooled and goes through EEV 1 to the evaporator. More refrigerant passes through the condenser, so there is more heat in frost.</p></div>\n      <div class=\"apctl\">\n        \n        <button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button>\n      </div>\n    </div>\n    <svg class=\"dg\" id=\"eh-svg\" viewBox=\"0 0 960 545\" role=\"img\" aria-label=\"Diagram: compressor, condenser, economizer, EEV 2 on the injection line, EEV 1 and evaporator\">\n      <path id=\"eh-loop\" class=\"track\" d=\"M190,222 V112 Q190,90 212,90 H798 Q820,90 820,112 V428 Q820,450 798,450 H212 Q190,450 190,428 Z\"/>\n      <path id=\"eh-br\" class=\"track br\" d=\"M820,150 H858 Q880,150 880,172 V478 Q880,500 858,500 H132 Q110,500 110,478 V292 Q110,270 132,270 H142\"/>\n      <g class=\"comp\" data-k=\"2\"><rect class=\"shape\" x=\"320\" y=\"60\" width=\"380\" height=\"60\" rx=\"10\"/><g id=\"eh-cfin\"></g></g>\n      <g class=\"comp\" data-k=\"5\"><rect class=\"shape\" x=\"280\" y=\"420\" width=\"320\" height=\"60\" rx=\"10\"/><g id=\"eh-efin\"></g></g>\n      <g class=\"comp\" data-k=\"3\"><rect class=\"shape\" x=\"790\" y=\"220\" width=\"120\" height=\"160\" rx=\"10\"/><g id=\"eh-plates\"></g></g>\n      <g id=\"eh-heat\"></g><g id=\"eh-air\"></g><g id=\"eh-flow\"></g>\n      <g class=\"comp\" data-k=\"1\"><circle class=\"shape\" cx=\"190\" cy=\"270\" r=\"48\"/>\n        <g id=\"eh-rot\"><path d=\"M190,232 V308 M152,270 H228\" stroke=\"var(--mut)\" stroke-width=\"3.5\" stroke-linecap=\"round\"/></g>\n        <circle cx=\"190\" cy=\"270\" r=\"7\" fill=\"var(--mut)\"/></g>\n      <circle id=\"eh-port\" cx=\"142\" cy=\"270\" r=\"7\" stroke=\"var(--card)\" stroke-width=\"2\"/>\n      <g class=\"comp\" data-k=\"4\"><path class=\"shape valve\" d=\"M672,434 L700,450 L672,466 Z M728,434 L700,450 L728,466 Z\"/><path d=\"M700,450 V426\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"687\" y=\"414\" width=\"26\" height=\"12\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <g class=\"comp\" data-k=\"3\" id=\"eh-trv2\"><path class=\"shape valve\" d=\"M864,162 L880,190 L896,162 Z M864,218 L880,190 L896,218 Z\"/><path d=\"M880,190 H906\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"906\" y=\"177\" width=\"12\" height=\"26\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <g class=\"badge\" data-k=\"1\"><circle cx=\"264\" cy=\"226\" r=\"12\"/><text x=\"264\" y=\"231\">1</text></g><text class=\"name\" x=\"284\" y=\"233\">Compressor</text>\n      <text class=\"side\" x=\"96\" y=\"250\" text-anchor=\"end\">port</text><text class=\"side\" x=\"96\" y=\"268\" text-anchor=\"end\">injection</text>\n      <g class=\"badge\" data-k=\"2\"><circle cx=\"334\" cy=\"150\" r=\"12\"/><text x=\"334\" y=\"155\">2</text></g><text class=\"name\" x=\"354\" y=\"157\">Condenser</text>\n      <text class=\"side\" x=\"708\" y=\"40\">heat into heating water</text>\n      <g class=\"badge\" data-k=\"3\"><circle cx=\"618\" cy=\"296\" r=\"12\"/><text x=\"618\" y=\"301\">3</text></g><text class=\"name\" x=\"772\" y=\"303\" text-anchor=\"end\">Economizer</text>\n      <text class=\"name\" x=\"902\" y=\"144\" style=\"font-size:18px\">EEV 2</text>\n      <g class=\"badge\" data-k=\"4\"><circle cx=\"664\" cy=\"395\" r=\"12\"/><text x=\"664\" y=\"400\">4</text></g><text class=\"name\" x=\"684\" y=\"402\">EEV 1</text>\n      <text class=\"side\" x=\"300\" y=\"338\">outdoor air</text>\n      <g class=\"badge\" data-k=\"5\"><circle cx=\"372\" cy=\"526\" r=\"12\"/><text x=\"372\" y=\"531\">5</text></g><text class=\"name\" x=\"392\" y=\"533\">Evaporator</text>\n      <text class=\"side\" id=\"eh-injlbl\" x=\"560\" y=\"524\">vapour to compressor</text>\n    </svg>\n    <div class=\"alegend\"><span><i style=\"background:var(--hot)\"></i>high pressure, hot gas</span><span><i style=\"background:var(--warm)\"></i>liquid</span><span><i style=\"background:color-mix(in srgb,var(--cold) 50%,var(--warm))\"></i>intermediate pressure</span><span><i style=\"background:var(--cold)\"></i>low pressure</span><span><i class=\"ring\"></i>vapour</span></div>\n    <div class=\"asteps\">\n      <button class=\"astp s1\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Compressor</h4><p>Compresses vapour from suction and also takes in vapour through the intermediate port.</p><span class=\"val v-hot\">2 inlets</span><span class=\"cap\">suction + injection</span></button>\n      <button class=\"astp s2\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Condenser</h4><p>Hot gas gives off heat and condenses. With injection, more refrigerant flows through it.</p><span class=\"val v-warm\">more heat</span><span class=\"cap\">for heating</span></button>\n      <button class=\"astp s3\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>EEV 2 and economizer</h4><p>Part of the liquid boils at intermediate pressure and subcools the main flow.</p><span class=\"val v-warm\">intermediate pressure</span><span class=\"cap\">vapour goes to the compressor</span></button>\n      <button class=\"astp s4\" type=\"button\" data-k=\"4\"><span class=\"n\">Stage 4</span><h4>EEV 1</h4><p>The subcooled liquid is throttled to low pressure. Less flash gas enters the evaporator.</p><span class=\"val v-cold\">low pressure</span><span class=\"cap\">after the valve</span></button>\n      <button class=\"astp s5\" type=\"button\" data-k=\"5\"><span class=\"n\">Stage 5</span><h4>Evaporator</h4><p>Refrigerant boils and takes heat from the outdoor air, even in frost.</p><span class=\"val v-cold\">down to −25 °C</span><span class=\"cap\">heating, outdoors</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-rp\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Natural refrigerant R290</h3>\n        <p>R290 is propane, a natural refrigerant. Its global warming potential is GWP = 3 and its ozone depletion potential is ODP = 0. That is hundreds of times lower than the common refrigerants R410A and R32.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Global warming potential of refrigerants R410A, R32 and R290 compared\">\n      <g id=\"rp-bg\"></g><g id=\"rp-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">GWP per IPCC AR4, R290 per EcoHeat 2026 catalogue</text>\n      <text class=\"side\" id=\"rp-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>R410A</h4><p>The classic refrigerant of older systems. A 1 kg leak equals about 2 t of CO₂.</p><span class=\"val v-hot\">GWP 2088</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>R32</h4><p>A more modern refrigerant, but its climate impact is still hundreds of times higher than propane's.</p><span class=\"val v-warm\">GWP 675</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>R290, propane</h4><p>A natural gas with almost zero climate impact and no harm to the ozone layer.</p><span class=\"val v-cold\">GWP 3</span><span class=\"cap\">ODP 0</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-rngat\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Operating range −20…+55 °C</h3>\n        <p>The ATOM T outdoor unit heats down to −20 °C outdoors and cools up to +55 °C (12 and 16 kW models; 8 and 10 kW up to +46 °C). Between −15 and +27 °C both modes are available. Outside the range a mode is blocked to protect the compressor and resumes by itself once the temperature is back in range.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"ra-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Outdoor temperature changes from −20 to +55 °C and the outdoor unit runs in heating or cooling\">\n      <defs><linearGradient id=\"ra-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"ra-s1\" offset=\"0\"/><stop id=\"ra-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#ra-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"ra-scene\"></g><g id=\"ra-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">ATOM T catalogue data, 12 and 16 kW models</text>\n      <text class=\"side\" id=\"ra-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Frost</span><h4>Heating down to −20 °C</h4><p>Even in hard frost the outdoor unit keeps heating the building.</p><span class=\"val v-cold\">−20 °C</span><span class=\"cap\">minimum in heating</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Mid-season</span><h4>Both modes</h4><p>From −15 to +27 °C the system can both heat and cool, as needed.</p><span class=\"val v-warm\">−15…+27 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Heat</span><h4>Cooling up to +55 °C</h4><p>Cooling works even in extreme heat. For 8 and 10 kW models the limit is +46 °C.</p><span class=\"val v-hot\">+55 °C</span><span class=\"cap\">maximum in cooling</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-crat\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>50–130 %: more indoor units than outdoor capacity</h3>\n        <p>The combination ratio is the sum of indoor unit capacity indices divided by the outdoor unit index. Rooms rarely peak at the same time, so indoor units totalling 50–130 % of capacity can be connected to an ATOM T outdoor unit.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"ka-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Indoor units totalling 130 % of the outdoor unit capacity are connected; during the day room loads change and stay within the outdoor unit capacity\">\n      <g id=\"ka-bg\"></g><g id=\"ka-pipes\"></g><g id=\"ka-flow\"></g><g id=\"ka-fg\"></g><g id=\"ka-panel\"></g>\n      <text class=\"temp\" id=\"ka-time\" x=\"450\" y=\"84\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, ATOM T catalogue data</text>\n      <text class=\"side\" id=\"ka-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Connecting units</h4><p>To an ATOM T 16 kW (index 160) we connect 8 indoor units with indices 28 and 22. Together 206, that is 129 %.</p><span class=\"val v-cold\">50 → 130 %</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Not all at once</h4><p>East rooms peak in the morning, west rooms in the evening, and some rooms are empty. The actual load stays within the outdoor unit's capacity.</p><span class=\"val v-warm\">up to 100 % running</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Limits</h4><p>With air indoor units 50–130 %. With a hydronic module in the system, total capacity is 50–100 %.</p><span class=\"val v-hot\">up to 130 %</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-hmat\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Hydronic module: air and water from one unit</h3>\n        <p>An ATOM T 12 or 16 kW serves air indoor units together with the SMK‑D160N8(At) hydronic module. It connects with refrigerant pipes like an ordinary indoor unit and heats water to 25…60 °C for underfloor heating, radiators or a DHW tank.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"The ATOM T outdoor unit serves air indoor units and a hydronic module that heats water for underfloor heating and the tank\">\n      <g id=\"hm-bg\"></g><g id=\"hm-pipes\"></g><g id=\"hm-flow\"></g><g id=\"hm-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, ATOM T catalogue data</text>\n      <text class=\"side\" id=\"hm-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Air units</h4><p>Cassette, ducted and wall units heat or cool the rooms.</p><span class=\"val v-cold\">up to 9 units</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Hydronic module</h4><p>The hydronic module heats water for underfloor heating or the DHW tank. A 3-way valve switches between them; they do not run at the same time.</p><span class=\"val v-warm\">25…60 °C</span><span class=\"cap\">60 °C with backup heater</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Together</h4><p>One outdoor unit serves both the air units and the hydronic module. Total indoor capacity 50–100 %.</p><span class=\"val v-hot\">1 outdoor unit</span><span class=\"cap\">12 and 16 kW models</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-qp\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Up to 400 Pa: long duct runs</h3>\n        <p>The Quantum high-static ducted unit has a nominal static pressure of 200–300 Pa and can be set anywhere from 0 to 400 Pa. The longer and more branched the duct network, the more pressure is needed for air to reach the farthest grilles.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"The ducted unit supplies air into a long duct network; as static pressure rises, air reaches all grilles\">\n      <g id=\"qp-bg\"></g><g id=\"qp-flow\"></g><g id=\"qp-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, pressure per Quantum catalogue</text>\n      <text class=\"side\" id=\"qp-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Ordinary pressure</h4><p>Pressure is enough only for the nearest grilles. The far end of the hall gets almost no air.</p><span class=\"val v-cold\">~100 Pa</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Nominal 200–300 Pa</h4><p>Air reaches most grilles of a large hall or shop.</p><span class=\"val v-warm\">200–300 Pa</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Up to 400 Pa</h4><p>Pressure can be set up to 400 Pa, and air reaches even the farthest grilles of a long network.</p><span class=\"val v-hot\">0–400 Pa</span><span class=\"cap\">setting range</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-qf\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Constant airflow</h3>\n        <p>As the filter clogs with dust, system resistance rises and an ordinary fan delivers less air. In constant airflow mode the Quantum ducted unit raises its fan speed by itself, so the airflow into the room stays the same.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"The filter clogs, fan speed rises and the airflow stays constant\">\n      <g id=\"qf-bg\"></g><g id=\"qf-flow\"></g><g id=\"qf-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, 40 kW model airflow</text>\n      <text class=\"side\" id=\"qf-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Clean filter</h4><p>The unit delivers the design airflow at normal fan speed.</p><span class=\"val v-cold\">7,500 m³/h</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Filter clogging</h4><p>Resistance rises. Without constant airflow mode the supply would drop and far zones would get stuffy.</p><span class=\"val v-warm\">resistance rises</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Airflow stays steady</h4><p>The unit raises fan speed and holds the set airflow until the next filter service.</p><span class=\"val v-hot\">7,500 m³/h</span><span class=\"cap\">no drop in supply</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-acq\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Quiet mode: from 19.5 dB(A)</h3>\n        <p>In quiet mode the Ecovent 500 indoor unit cuts fan speed to the minimum. Noise drops to 19.5 dB(A), quieter than a whisper. Ideal for bedrooms and nurseries.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"The indoor unit switches to quiet mode and noise drops to 19.5 dB(A)\">\n      <g id=\"aq-bg\"></g><g id=\"aq-flow\"></g><g id=\"aq-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Minimum noise from the Ecovent 500 catalogue (9k BTU); comparisons are approximate</text>\n      <text class=\"side\" id=\"aq-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Normal speed</h4><p>During the day the fan runs faster to reach the set temperature quickly.</p><span class=\"val v-warm\">fast ramp-up</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Quiet mode</h4><p>The fan drops to minimum speed and the airflow becomes gentle.</p><span class=\"val v-cold\">minimum speed</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>From 19.5 dB(A)</h4><p>Quieter than a whisper. The unit won’t disturb your sleep.</p><span class=\"val v-cold\">19.5 dB(A)</span><span class=\"cap\">minimum, 9k BTU</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-ace\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>SmartSavE (ECO) mode</h3>\n        <p>In ECO mode the Ecovent 500 precisely controls its inverter compressor: no abrupt on/off cycling, just smooth delivery of the required capacity. At night, energy savings reach 71 %.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Night-time energy use in normal mode vs ECO mode\">\n      <g id=\"ae-bg\"></g><g id=\"ae-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Schematic illustration; “up to 71 %” per the Ecovent 500 catalogue</text>\n      <text class=\"side\" id=\"ae-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Normal mode</h4><p>The compressor runs at high frequency until the room is comfortable, then keeps going with a margin.</p><span class=\"val v-hot\">100 %</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>ECO</h4><p>The inverter lowers the compressor frequency to exactly what the room needs.</p><span class=\"val v-warm\">precise control</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Night mode</h4><p>At night the cooling or heating demand is minimal. Energy savings up to 71 %.</p><span class=\"val v-cold\">up to −71 %</span><span class=\"cap\">energy at night</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-acg\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Golden Fin: heat exchanger protection</h3>\n        <p>The outdoor heat exchanger fins of Ecovent 500 have a Golden Fin anti-corrosion coating. It protects the aluminium from moisture, salts and polluted air, so the heat exchanger stays efficient longer.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Standard fins corrode over time, while Golden Fin coated fins stay clean\">\n      <g id=\"ag-bg\"></g><g id=\"ag-flow\"></g><g id=\"ag-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Schematic illustration</text>\n      <text class=\"side\" id=\"ag-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Aggressive environment</h4><p>Rain, fog, sea salt and city smog constantly settle on the outdoor unit fins.</p><span class=\"val v-warm\">moisture, salts</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Standard fins</h4><p>Unprotected aluminium corrodes over time. Air passes through the fins less easily and heat transfer drops.</p><span class=\"val v-hot\">corrosion</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Golden Fin</h4><p>The coating keeps moisture and salts away from the metal. The fins stay clean and the heat exchanger works like new.</p><span class=\"val v-cold\">protection</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-acqm\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Quiet mode: from 20 dB(A)</h3>\n        <p>In quiet mode the Ecovent 500 Multi indoor units cut fan speed to the minimum. Noise drops to 20 dB(A), quieter than a whisper. Ideal for bedrooms and nurseries.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"The indoor unit switches to quiet mode and noise drops to 20 dB(A)\">\n      <g id=\"am-bg\"></g><g id=\"am-flow\"></g><g id=\"am-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Minimum noise from the Ecovent 500 Multi catalogue; comparisons are approximate</text>\n      <text class=\"side\" id=\"am-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Normal speed</h4><p>During the day the fan runs faster to reach the set temperature quickly.</p><span class=\"val v-warm\">fast ramp-up</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Quiet mode</h4><p>The fan drops to minimum speed and the airflow becomes gentle.</p><span class=\"val v-cold\">minimum speed</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>From 20 dB(A)</h4><p>Quieter than a whisper. The unit won’t disturb your sleep.</p><span class=\"val v-cold\">20 dB(A)</span><span class=\"cap\">minimum, indoor units</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-ch16\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Up to 16 units: one group, one controller</h3>\n        <p>Aqua thermal Super chillers combine into a group of up to 16 units run by one controller. All running units work in sync at the same compressor frequency. When it reaches 50 Hz the controller starts one more chiller; when it drops to 40 Hz one chiller stops.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"g16-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Sixteen chiller units on one controller run in sync: at 50 Hz one more unit starts, at 40 Hz one unit stops\">\n      <g id=\"g16-bus\"></g><g id=\"g16-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Schematic illustration, Aqua thermal Super catalogue data</text>\n      <text class=\"side\" id=\"g16-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Load rises</h4><p>Running units share the same frequency. When it reaches 50 Hz, the controller starts one more chiller and the load is split across all of them.</p><span class=\"val v-hot\">50 Hz: +1 chiller</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Peak load</h4><p>All 16 units are running. If the load keeps rising, compressor frequency rises in sync, up to 110 Hz maximum.</p><span class=\"val v-hot\">16 of 16, up to 110 Hz</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Load falls</h4><p>Frequency drops. When it reaches 40 Hz, the controller stops one chiller and the rest take over its share.</p><span class=\"val v-cold\">40 Hz: −1 chiller</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-chbms\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Modbus BMS: up to 16 controllers and 256 units</h3>\n        <p>Aqua thermal Super chillers connect to the building management system (BMS) over Modbus. One BMS sees up to 16 group controllers and up to 256 units with them. The operator monitors every unit and controls them all from one workstation.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"mb-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"The building management system polls up to 16 chiller group controllers over Modbus, up to 256 units in total, and sends one command to all of them\">\n      <g id=\"mb-bus\"></g><g id=\"mb-fg\"></g><g id=\"mb-pk\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Schematic illustration, Aqua thermal Super catalogue data</text>\n      <text class=\"side\" id=\"mb-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>One group</h4><p>One controller runs a group of up to 16 chillers.</p><span class=\"val v-cold\">1 controller, 16 units</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Up to 16 controllers</h4><p>The BMS polls the controllers one by one over Modbus and gets the status of every unit.</p><span class=\"val v-warm\">16 controllers</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>256 units in one window</h4><p>The operator sees every unit and with one command changes, for example, the water temperature for the whole system.</p><span class=\"val v-hot\">256 units</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-aqls\" data-w=\"1100\">\n    <div class=\"aph\">\n      <div><h3>AquaLink HB‑CP50 hydraulic diagram</h3>\n        <p>All the hydraulics between the monobloc and the house in one casing: counter-flow plate heat exchanger, main pump I, 3‑way valve SV1, 50 L buffer tank, zone 1 pump O, 3 bar safety valve and air vent. Zone 2 pump C and mixing valve are also inside the hydraulic module.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"qs-svg\" viewBox=\"0 0 1100 660\" role=\"img\" aria-label=\"AquaLink hydraulic diagram: monobloc, heat exchanger, pump I, valve SV1, DHW tank, buffer tank, zones 1 and 2\">\n      <g id=\"qs-bg\"></g><g id=\"qs-pipe\"></g><g id=\"qs-flow\"></g><g id=\"qs-fg\"></g>\n      <text class=\"side\" x=\"20\" y=\"650\">Simplified from the Midea AquaLink service manual (section 1.3)</text>\n      <text class=\"side\" id=\"qs-stat\" x=\"1080\" y=\"650\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Mode 1</span><h4>Heating</h4><p>Pump I moves water from the heat exchanger through SV1 into the zone 1 supply. The buffer tank has three connections: surplus heat goes into it, zone return water comes back to it, and water flows from the tank back to the heat exchanger.</p><span class=\"val v-hot\">zones 1 and 2</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Mode 2</span><h4>Hot water</h4><p>Valve SV1 switches heating to the DHW tank coil. Meanwhile pump O draws heat from the buffer tank, so the zones do not cool down.</p><span class=\"val v-warm\">DHW tank</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Mode 3</span><h4>Cooling</h4><p>Chilled water goes to zone 1 only. Zone 2 is heating-only, so pump C is stopped.</p><span class=\"val v-cold\">zone 1 only</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-lqi\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Liquid injection into the compressor</h3>\n        <p>In severe frost the compressor compresses refrigerant from very low pressure and the discharge gas overheats. An electronic valve feeds a little liquid refrigerant from the line after the condenser into the compressor intermediate port. The liquid evaporates inside and cools the compression, so the compressor does not slow down and delivers full heat even in frost.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"lq-svg\" style=\"--zone:var(--warm)\" viewBox=\"0 0 960 545\" role=\"img\" aria-label=\"Diagram: compressor, condenser, EEV, evaporator and a liquid injection line with a valve to the compressor intermediate port\">\n      <path id=\"lq-loop\" class=\"track\" d=\"M190,222 V112 Q190,90 212,90 H798 Q820,90 820,112 V428 Q820,450 798,450 H212 Q190,450 190,428 Z\"/>\n      <path id=\"lq-br\" class=\"track br\" d=\"M820,200 H858 Q880,200 880,222 V478 Q880,500 858,500 H132 Q110,500 110,478 V292 Q110,270 132,270 H142\"/>\n      <g class=\"comp\" data-k=\"2\"><rect class=\"shape\" x=\"320\" y=\"60\" width=\"380\" height=\"60\" rx=\"10\"/><g id=\"lq-cfin\"></g></g>\n      <g class=\"comp\" data-k=\"3\"><rect class=\"shape\" x=\"280\" y=\"420\" width=\"320\" height=\"60\" rx=\"10\"/><g id=\"lq-efin\"></g></g>\n      <g id=\"lq-heat\"></g><g id=\"lq-air\"></g><g id=\"lq-flow\"></g>\n      <g class=\"comp\" data-k=\"1\"><circle class=\"shape\" cx=\"190\" cy=\"270\" r=\"48\"/>\n        <g id=\"lq-rot\"><path d=\"M190,232 V308 M152,270 H228\" stroke=\"var(--mut)\" stroke-width=\"3.5\" stroke-linecap=\"round\"/></g>\n        <circle cx=\"190\" cy=\"270\" r=\"7\" fill=\"var(--mut)\"/></g>\n      <circle id=\"lq-port\" cx=\"142\" cy=\"270\" r=\"7\" stroke=\"var(--card)\" stroke-width=\"2\"/>\n      <g><path class=\"shape valve\" d=\"M672,434 L700,450 L672,466 Z M728,434 L700,450 L728,466 Z\"/><path d=\"M700,450 V426\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"687\" y=\"414\" width=\"26\" height=\"12\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <g class=\"comp\" data-k=\"2\" id=\"lq-v2\"><path class=\"shape valve\" d=\"M864,302 L880,330 L896,302 Z M864,358 L880,330 L896,358 Z\"/><path d=\"M880,330 H906\" stroke=\"var(--mut)\" stroke-width=\"3\"/><rect x=\"906\" y=\"317\" width=\"12\" height=\"26\" rx=\"3\" fill=\"var(--mut)\"/></g>\n      <text class=\"name\" x=\"248\" y=\"282\">Compressor</text>\n      <text class=\"side\" x=\"96\" y=\"250\" text-anchor=\"end\">port</text><text class=\"side\" x=\"96\" y=\"268\" text-anchor=\"end\">injection</text>\n      <text class=\"name\" x=\"334\" y=\"157\">Condenser</text>\n      <text class=\"side\" x=\"708\" y=\"40\">heat into heating water</text>\n      <text class=\"name\" x=\"900\" y=\"292\" text-anchor=\"middle\" style=\"font-size:16px\">Injection EEV</text>\n      <text class=\"name\" x=\"684\" y=\"402\">EEV</text>\n      <text class=\"side\" x=\"300\" y=\"402\">outdoor air −20 °C</text>\n      <text class=\"name\" x=\"392\" y=\"533\">Evaporator</text>\n      <text class=\"side\" id=\"lq-injlbl\" x=\"560\" y=\"524\"></text>\n      <g id=\"lq-bars\"></g>\n    </svg>\n    <div class=\"alegend\"><span><i style=\"background:var(--hot)\"></i>hot gas</span><span><i style=\"background:var(--warm)\"></i>liquid</span><span><i style=\"background:var(--cold)\"></i>low pressure</span><span><i class=\"ring\"></i>vapour</span></div>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Frost without injection</h4><p>Evaporator pressure is low, the compressor compresses harder and the discharge gas heats up to the limit. To protect the compressor, the controller lowers its speed and heat output drops.</p><span class=\"val v-hot\">overheating</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Valve feeds liquid</h4><p>The injection EEV opens and a little liquid refrigerant flows into the intermediate port. The liquid evaporates inside the compressor and takes away excess compression heat.</p><span class=\"val v-warm\">liquid into compressor</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Full capacity</h4><p>Discharge temperature is normal, so the compressor keeps high speed. The house gets full heat even at −20 °C.</p><span class=\"val v-cold\">heat in frost</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-hr43\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Operating range −25…+43 °C</h3>\n        <p>The R290 Mars Large heat pump heats the house and makes hot water at outdoor temperatures from −25 to +43 °C. Outside this range the mode is blocked to protect the compressor and resumes automatically.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"h4-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Outdoor temperature changes from −25 to +43 °C and the heat pump provides heating and hot water\">\n      <defs><linearGradient id=\"h4-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"h4-s1\" offset=\"0\"/><stop id=\"h4-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#h4-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"h4-scene\"></g><g id=\"h4-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">EcoHeat 2026 catalogue data, R290 Mars Large 50 and 70 kW</text>\n      <text class=\"side\" id=\"h4-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Frost</span><h4>Heating down to −25 °C</h4><p>Even in hard frost the heat pump heats the house and makes hot water.</p><span class=\"val v-cold\">−25 °C</span><span class=\"cap\">minimum in heating and DHW</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Mid-season</span><h4>Heating and hot water</h4><p>Across the whole range from −25 to +43 °C both modes are available, as needed.</p><span class=\"val v-warm\">−25…+43 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Heat</span><h4>Hot water up to +43 °C</h4><p>In summer heating is not needed, and hot water is made at outdoor temperatures up to +43 °C.</p><span class=\"val v-hot\">+43 °C</span><span class=\"cap\">maximum for heating and DHW</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-wt75m\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Flow temperature up to +75 °C</h3>\n        <p>The R290 Mars Large heat pump heats water to +75 °C even when it is −15 °C outside. Maximum water temperature is +85 °C. Suitable for older systems with cast-iron radiators.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Flow water temperature rises to +75 °C and the heat pump serves more and more types of heat emitters\">\n      <g id=\"w9-bg\"></g><g id=\"w9-flow\"></g><g id=\"w9-fg\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Simplified illustration, typical emitter temperatures</text>\n      <text class=\"side\" id=\"w9-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Underfloor heating</h4><p>Underfloor heating needs about +35 °C. The lower the flow temperature, the more efficiently the heat pump runs.</p><span class=\"val v-warm\">~35 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Radiators</h4><p>The heat pump heats water to +55 °C and ordinary radiators work without replacement.</p><span class=\"val v-warm\">~55 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Up to +75 °C</h4><p>Water at +75 °C even at −15 °C outside. You can replace a boiler without replacing the radiators.</p><span class=\"val v-hot\">+75 °C</span><span class=\"cap\">at −15 °C outside</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-rngac\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Operating range: heating down to −20 °C</h3>\n        <p>The air conditioner heats at outdoor temperatures from −20 to +24 °C and cools from −15 to +50 °C. Between −15 and +24 °C both modes are available. Outside this range the mode is blocked to protect the compressor and resumes automatically.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"rc-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Outdoor temperature changes from −20 to +50 °C and the air conditioner runs in heating or cooling\">\n      <defs><linearGradient id=\"rc-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"rc-s1\" offset=\"0\"/><stop id=\"rc-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#rc-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"rc-scene\"></g><g id=\"rc-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">Romstal 2026 catalogue data</text>\n      <text class=\"side\" id=\"rc-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Frost</span><h4>Heating down to −20 °C</h4><p>Even in frost the air conditioner keeps heating the room.</p><span class=\"val v-cold\">−20 °C</span><span class=\"cap\">minimum in heating</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Mid-season</span><h4>Both modes</h4><p>From −15 to +24 °C the air conditioner can both heat and cool, as needed.</p><span class=\"val v-warm\">−15…+24 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Heat</span><h4>Cooling up to +50 °C</h4><p>Cooling works even in extreme heat.</p><span class=\"val v-hot\">+50 °C</span><span class=\"cap\">maximum in cooling</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-rngmc\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Operating range −15…+50 °C</h3>\n        <p>The multi-split outdoor unit heats at outdoor temperatures from −15 to +24 °C and cools from −15 to +50 °C. Outside this range the mode is blocked to protect the compressor and resumes automatically.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"rm-svg\" viewBox=\"0 0 960 520\" role=\"img\" aria-label=\"Outdoor temperature changes from −15 to +50 °C and the outdoor unit runs in heating or cooling\">\n      <defs><linearGradient id=\"rm-sky\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop id=\"rm-s1\" offset=\"0\"/><stop id=\"rm-s2\" offset=\"1\"/></linearGradient></defs>\n      <rect x=\"40\" y=\"70\" width=\"400\" height=\"330\" rx=\"14\" fill=\"url(#rm-sky)\" stroke=\"var(--line)\" stroke-width=\"1.5\"/>\n      <g id=\"rm-scene\"></g><g id=\"rm-scale\"></g>\n      <text class=\"side\" x=\"40\" y=\"500\">Romstal 2026 catalogue data</text>\n      <text class=\"side\" id=\"rm-stat\" x=\"920\" y=\"500\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Frost</span><h4>Heating down to −15 °C</h4><p>In frost the system keeps heating all rooms.</p><span class=\"val v-cold\">−15 °C</span><span class=\"cap\">minimum in heating</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Mid-season</span><h4>Both modes</h4><p>From −15 to +24 °C the system can both heat and cool, as needed.</p><span class=\"val v-warm\">−15…+24 °C</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Heat</span><h4>Cooling up to +50 °C</h4><p>Cooling works even in extreme heat.</p><span class=\"val v-hot\">+50 °C</span><span class=\"cap\">maximum in cooling</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-cref\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>50–130 %: more indoor units than outdoor capacity</h3>\n        <p>The combination ratio is the sum of the indoor units' capacity indices divided by the outdoor unit index. Rooms rarely peak at the same time, so indoor units totalling 50–130 % of the V8 EasyFit outdoor unit capacity can be connected.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"ke-svg\" viewBox=\"0 0 960 490\" role=\"img\" aria-label=\"Indoor units totalling 130 % of the outdoor unit capacity are connected; during the day room loads change and stay within the outdoor unit capacity\">\n      <g id=\"ke-bg\"></g><g id=\"ke-pipes\"></g><g id=\"ke-flow\"></g><g id=\"ke-fg\"></g><g id=\"ke-panel\"></g>\n      <text class=\"temp\" id=\"ke-time\" x=\"450\" y=\"84\" text-anchor=\"middle\"></text>\n      <text class=\"side\" x=\"40\" y=\"476\">Illustrative, V8 EasyFit catalogue data</text>\n      <text class=\"side\" id=\"ke-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Connecting units</h4><p>To an EasyFit 25.2 kW unit (index 252) we connect 8 indoor units with indices 45 and 36. Total 324, i.e. 129 %.</p><span class=\"val v-cold\">50 → 130 %</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Not all at once</h4><p>East rooms peak in the morning, west rooms in the evening, and some rooms are empty. The actual load stays within the outdoor unit's capacity.</p><span class=\"val v-warm\">up to 100 % running</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Limits</h4><p>Total indoor unit capacity is 50–130 % of the outdoor unit. Each EasyFit unit works as a separate system, without cascading.</p><span class=\"val v-hot\">up to 130 %</span></button>\n    </div>\n  </div>\n  <div class=\"apop\" id=\"pop-espef\" data-w=\"1000\">\n    <div class=\"aph\">\n      <div><h3>Up to 80 Pa: outdoor unit in a plant room</h3>\n        <p>The standard V8 EasyFit outdoor unit provides 0–35 Pa of fan external static pressure, enough for an open site. To order, the pressure can be raised to 80 Pa. The fan pushes air through a duct and facade louvres, so the unit can be hidden in a plant room.</p></div>\n      <div class=\"apctl\"><button class=\"ax\" type=\"button\" aria-label=\"Close\">×</button></div>\n    </div>\n    <svg class=\"dg\" id=\"se-svg\" viewBox=\"0 60 960 430\" role=\"img\" aria-label=\"The outdoor unit in a plant room discharges warm air through a duct to the facade; at 35 Pa the air recirculates, at 80 Pa it goes outside\">\n      <g id=\"se-bg\"></g><g id=\"se-flow\"></g><g id=\"se-fg\"></g><g id=\"se-panel\"></g>\n      <text class=\"side\" x=\"40\" y=\"476\">Illustrative, V8 EasyFit catalogue data</text>\n      <text class=\"side\" id=\"se-stat\" x=\"920\" y=\"476\" text-anchor=\"end\"></text>\n    </svg>\n    <div class=\"asteps st3\">\n      <button class=\"astp sb\" type=\"button\" data-k=\"1\" aria-pressed=\"true\"><span class=\"n\">Stage 1</span><h4>Standard 35 Pa</h4><p>The duct and louvres resist the airflow. There isn't enough pressure, some warm air comes back to the intake and the plant room gets hot.</p><span class=\"val v-hot\">recirculation</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"2\"><span class=\"n\">Stage 2</span><h4>Up to 80 Pa to order</h4><p>The fans get higher external static pressure and overcome the resistance of the duct and louvres.</p><span class=\"val v-warm\">35 → 80 Pa</span></button>\n      <button class=\"astp sb\" type=\"button\" data-k=\"3\"><span class=\"n\">Stage 3</span><h4>Air goes outside</h4><p>Warm air leaves through the façade louvres and fresh air comes in. The unit runs at full capacity although it stands inside the building.</p><span class=\"val v-cold\">no recirculation</span></button>\n    </div>\n  </div>\n";document.body.appendChild(store);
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
  steps[2].classList.toggle('dim',!x);trv2.classList.toggle('off',!x);injl.textContent=x?'vapour to compressor':'injection off'}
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
 var t=mk('text',{x:120,y:160,'class':'name','text-anchor':'middle'},nodes);t.textContent='V8 ODU';
 mk('rect',{x:172,y:232,width:14,height:56,rx:3,fill:'var(--mut)'},nodes);
 var tt=mk('text',{x:194,y:226,'class':'side'},nodes);tt.textContent='M1 M2';
 /* indoor units */
 Object.keys(N).forEach(function(k){if(k==='O')return;var x=N[k][0],y=N[k][1],g=mk('g',{},nodes);
  mk('rect',{x:x-42,y:y-20,width:84,height:40,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},g);
  mk('line',{x1:x-30,x2:x+18,y1:y+8,y2:y+8,stroke:'var(--line)','stroke-width':2},g);
  var l=mk('text',{x:x-30,y:y-1,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},g);l.textContent='IDU '+(k[0]==='A'?k[1]:+k[1]+4);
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
 var names={1:'Daisy chain',2:'Star',3:'Ring',4:'Tree',5:'Broken line: system keeps working'};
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
  nm.textContent=names[n];st.textContent=n===5?'all 8 units still connected':'8 indoor units online';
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
 mk('text',{x:125,y:352,'class':'side','text-anchor':'middle',style:'font-size:13px'},nodes).textContent='ODU display';
 mk('text',{x:125,y:156,'class':'name','text-anchor':'middle'},nodes).textContent='V8 ODU';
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
  mk('text',{x:q.x-38,y:q.y+6,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},g).textContent='IDU';
  q.ad=mk('text',{x:q.x+22,y:q.y+8,'text-anchor':'middle',style:'font:800 21px Manrope,sans-serif'},g);
  q.ring=mk('rect',{x:q.x-50,y:q.y-22,width:100,height:44,rx:8,fill:'none','stroke-width':3,opacity:0},g)});
 var pulses=[];for(i=0;i<3;i++)pulses.push(mk('circle',{r:6,opacity:0},D));
 var waves=[];for(i=0;i<12;i++)waves.push(mk('circle',{r:4.5,opacity:0},D));
 var T1=3,T2=12.6,T3=16.2,T4=19.8,GAP=1.2,TR=.8,t=0,nm=$('a-name'),chk=$('a-chk'),st=$('a-stat');
 var names={1:'Starting auto addressing',2:'Finding units and assigning addresses',3:'Checking the count',4:'System running'};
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
  chk.textContent=p===3?'set in n42: 8 IDUs · found: 8 IDUs ✓':'';chk.setAttribute('fill',C.ok);
  st.textContent='IDUs found: '+(p===1?0:found)+' of 8';st.setAttribute('fill',found===8&&p>1?C.ok:C.mut);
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
 mk('text',{x:TX+18,y:TY+30,'class':'name',style:'font-size:18px'},tw).textContent='Digital model of the circuit';
 ['compressor','heat exchanger','EEV'].forEach(function(n,j){var y=TY+50+j*38;mk('rect',{x:TX+18,y:y,width:264,height:30,rx:7,fill:'var(--pan)',stroke:'var(--line)'},tw);
  mk('text',{x:TX+32,y:y+20,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},tw).textContent='model: '+n});
 var dd=$('v-data'),dots=[];for(i=0;i<S.length;i++)dots.push(mk('circle',{r:3.5},dd));
 var out=mk('circle',{r:4.5},dd);
 /* chart */
 var ch=$('v-chart'),CX=620,CY=316,CW=300,CH=140;
 mk('rect',{x:CX,y:CY,width:CW,height:CH,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':1.5},ch);
 mk('text',{x:CX+14,y:CY+22,'class':'side',style:'font-size:14px'},ch).textContent='Sensor T reading';
 var real=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round'},ch),virt=mk('path',{fill:'none','stroke-width':3,'stroke-dasharray':'7 6','stroke-linecap':'round'},ch);
 var lg1=mk('text',{x:CX+14,y:CY+CH-12,'class':'side',style:'font-size:12.5px'},ch);lg1.textContent='— physical';
 var lg2=mk('text',{x:CX+110,y:CY+CH-12,'class':'side',style:'font-size:12.5px'},ch);lg2.textContent='- - virtual';
 var T1=4,TF=4.6,T2=7,T3=12,T4=18,t=0,nm=$('v-name'),st=$('v-stat'),rot=$('v-rot');
 function cx(tt){return CX+16+(CW-32)*tt/T4}function cy(tt){return CY+80-26*Math.sin(tt*.7)-10*Math.sin(tt*2.1)}
 var names={1:'All sensors normal',2:'Sensor failure',3:'Virtual sensor created',4:'System keeps running'};
 function ph(){return t<T1?1:t<T2?2:t<T3?3:4}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=[0,0,T1,T2,T3][+this.getAttribute('data-k')]+.01});
 function render(){var p=ph(),j,failed=t>=TF,virtual=t>=T2+.6;
  for(j=0;j<parts.length;j++){var s=((j/parts.length)*L+t*120)%L,q=loop.getPointAtLength(s),c=tc(T(s));parts[j].setAttribute('cx',q.x.toFixed(1));parts[j].setAttribute('cy',q.y.toFixed(1));parts[j].setAttribute('fill',c);parts[j].setAttribute('opacity',1)}
  rot.setAttribute('transform','rotate('+((t*220)%360).toFixed(1)+' 80 270)');
  sn.forEach(function(o,n){var bad=n===F&&failed;o.c.setAttribute('stroke',bad?(virtual?C.warm:C.hot):C.brand);o.t.setAttribute('fill',bad?(virtual?C.warm:C.hot):C.brand);
   o.g.setAttribute('opacity',bad&&!virtual?.9:1);o.t.textContent=bad&&!virtual?'':S[n][2]});
  xmark.setAttribute('stroke',C.hot);xmark.setAttribute('opacity',failed&&!virtual?1:0);
  vring.setAttribute('stroke',C.warm);vring.setAttribute('opacity',virtual?1:0);vring.setAttribute('transform','rotate('+((t*40)%360).toFixed(1)+' '+S[F][0]+' '+S[F][1]+')');
  flab.textContent=failed?(virtual?'virtual':'failed'):'';flab.setAttribute('fill',virtual?C.warm:C.hot);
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
  st.textContent=p===1?'all readings normal':p===2?(failed?'sensor gives no reading':'…'):p===3?'the model calculates the value':'backup operation: day '+day+' of 7';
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
 mk('text',{x:130,y:118,'class':'name','text-anchor':'middle'},fg).textContent='ODU';
 mk('circle',{cx:130,cy:195,r:44,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M130,195 q14,-18 2,-40 q-14,10 -2,40',fill:'var(--mut)',transform:'rotate('+i*120+' 130 195)'},fan);
 mk('circle',{cx:130,cy:195,r:6,fill:'var(--card)',stroke:'var(--mut)','stroke-width':2},fg);
 mk('text',{x:130,y:258,'class':'side','text-anchor':'middle',style:'font-size:13px'},fg).textContent='DC fan';
 var comps=[];[[90,'A'],[170,'B']].forEach(function(c){mk('circle',{cx:c[0],cy:310,r:28,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
  var r=mk('path',{d:'M'+c[0]+',288 V332 M'+(c[0]-22)+',310 H'+(c[0]+22),stroke:'var(--mut)','stroke-width':3,'stroke-linecap':'round'},fg);
  mk('text',{x:c[0],y:358,'class':'side','text-anchor':'middle',style:'font-size:13px'},fg).textContent='comp. '+c[1];comps.push({r:r,x:c[0]})});
 /* gauges under ODU */
 function gauge(y,lab){mk('text',{x:40,y:y,'class':'side',style:'font-size:13px'},fg).textContent=lab;mk('rect',{x:40,y:y+6,width:180,height:10,rx:5,fill:'var(--track)'},fg);return mk('rect',{x:40,y:y+6,height:10,rx:5},fg)}
 var gC=gauge(406,'compressor frequency'),gF=gauge(440,'fan speed');
 /* building */
 var BX=330,BY=120,RW=150,RH=150,rooms=[];
 mk('path',{d:'M'+(BX-10)+','+BY+' H'+(BX+2*RW+10),stroke:'var(--mut)','stroke-width':4},bg);
 for(i=0;i<4;i++){var cx=BX+(i%2)*RW,cy=BY+Math.floor(i/2)*RH;
  var r=mk('rect',{x:cx,y:cy,width:RW,height:RH,stroke:'var(--line)','stroke-width':2},bg);
  var iu=mk('rect',{x:cx+RW/2-34,y:cy+14,width:68,height:16,rx:4,fill:'var(--card)',stroke:'var(--line)','stroke-width':1.5},fg);
  var air=[];for(var j=0;j<6;j++)air.push(mk('circle',{r:2.6},fg));
  mk('text',{x:cx+12,y:cy+RH-34,'class':'side',style:'font-size:12.5px'},fg).textContent='load';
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
 frame(120,170,'Room temperature');frame(306,170,'Outdoor unit output');
 var sp=mk('line',{x1:CX+12,x2:CX+CW-12,y1:205,y2:205,stroke:'var(--mut)','stroke-dasharray':'4 4','stroke-width':1.2},ch);
 
 var tOn=mk('path',{fill:'none','stroke-width':1.5,'stroke-dasharray':'4 4',opacity:.8},ch),tInv=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round'},ch);
 var cOn=mk('path',{fill:'none','stroke-width':1.5,'stroke-dasharray':'4 4',opacity:.7},ch),cInv=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round'},ch);
 var l1=mk('text',{x:CX+12,y:282,style:'font:700 12px Manrope,sans-serif'},ch),l2=mk('text',{x:CX+120,y:282,style:'font:700 12px Manrope,sans-serif'},ch);
 l1.textContent='— inverter';l2.textContent='- - conventional on/off';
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
  st.textContent=p===1?'low load, low frequency':p===2?'peak load, high frequency':'load falling, frequency dropping';st.setAttribute('fill',C.mut);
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
 mk('text',{x:368,y:364,'class':'side','text-anchor':'middle',style:'font-size:13px;font-weight:700'},sc).textContent='V8 ODU';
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
 mk('text',{x:X0,y:96,'class':'name',style:'font-size:18px'},sl).textContent='Outdoor temperature';
 var mline=mk('line',{y1:120,y2:300,'stroke-width':2.5,opacity:.6},sl);
 function band(y,a,b,col,lab,rng){mk('rect',{x:X0,y:y,width:X1-X0,height:26,rx:13,fill:'var(--track)'},sl);
  var r=mk('rect',{x:X(a),y:y,width:X(b)-X(a),height:26,rx:13,fill:col},sl);
  mk('text',{x:X0,y:y-8,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},sl).textContent=lab;
  mk('text',{x:X1,y:y-8,'class':'side','text-anchor':'end',style:'font-size:14px'},sl).textContent=rng;return r}
 var bH=band(150,-30,30.5,'var(--warm)','Heating','−30…+30,5 °C'),bC=band(230,-16,55,'var(--cold)','Cooling','−16…+55 °C');
 [-30,-16,0,30,55].forEach(function(T){mk('line',{x1:X(T),x2:X(T),y1:266,y2:276,stroke:'var(--mut)','stroke-width':1.5},sl);
  mk('text',{x:X(T),y:294,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent=(T>0?'+':T<0?'−':'')+Math.abs(T)});
 var both=mk('rect',{x:X(-16),y:310,width:X(30.5)-X(-16),height:6,rx:3},sl);
 mk('text',{x:(X(-16)+X(30.5))/2,y:336,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent='both modes';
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
  var heat=T<18;mr.setAttribute('fill',heat?C.warm:C.cold);mt.setAttribute('fill','#fff');mt.textContent=heat?'Heating on':'Cooling on';mr.setAttribute('width',heat?150:190);
  win.setAttribute('fill',mix(hex(C.box),hex(heat?C.warm:C.cold),.35));room.setAttribute('fill',C.ink);room.textContent=heat?'warm':'cool';
  for(j=0;j<snow.length;j++){var su=((t*.18+j*.071)%1),sx=50+((j*53)%380)+8*Math.sin(t*2+j);snow[j].setAttribute('cx',sx.toFixed(1));snow[j].setAttribute('cy',(76+su*300).toFixed(1));
   snow[j].setAttribute('opacity',T<0?Math.min(1,-T/12)*Math.min(1,(1-su)*4):0)}
  var so=T>20?Math.min(1,(T-20)/20):0;sun.setAttribute('fill',C.warm);sun.setAttribute('opacity',so);rays.setAttribute('stroke',C.warm);rays.setAttribute('opacity',so);rays.setAttribute('transform','rotate('+(t*20%360).toFixed(1)+' 390 120)');
  ang+=dt*500;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 368 310)');
  for(j=0;j<pd.length;j++){var pu=((t*.9+j/3)%1);pd[j].setAttribute('cx',(320-30*pu).toFixed(1));pd[j].setAttribute('fill',heat?C.hot:C.cold)}
  var mx=X(T);mline.setAttribute('x1',mx);mline.setAttribute('x2',mx);mline.setAttribute('stroke',c);mdot.setAttribute('cx',mx);mdot.setAttribute('cy',300);mdot.setAttribute('fill',c);
  mlab.setAttribute('x',Math.max(X0+30,Math.min(X1-30,mx)));mlab.textContent=fmt(T);mlab.setAttribute('fill',c);
  var hon=T>=-30.5&&T<=30.5,con=T>=-16&&T<=55.5;
  bH.setAttribute('opacity',hon?1:.35);bC.setAttribute('opacity',con?1:.35);both.setAttribute('fill',C.ok);both.setAttribute('opacity',hon&&con?1:.3);
  hOk.textContent='Heating: '+(hon?'available ✓':'out of range');hOk.setAttribute('fill',hon?C.ok:C.mut);
  cOk.textContent='Cooling: '+(con?'available ✓':'out of range');cOk.setAttribute('fill',con?C.ok:C.mut);
  st.textContent=p===1?'hard frost, heating on':p===3?'extreme heat, cooling on':'mid-season';st.setAttribute('fill',C.mut);
  for(j=0;j<steps.length;j++){var on=+steps[j].getAttribute('data-k')===p;steps[j].setAttribute('aria-pressed',on?'true':'false');steps[j].style.setProperty('--p',on?1:0)}}
 return{tick:function(dt){t+=dt;if(t>=TT){t=0;last=0}render()},render:render}
});
/* cascade */
var Cc=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-cas'),steps=pop.querySelectorAll('.astp'),i,j;
 var fg=$('c-fg'),pp=$('c-pipes'),fl=$('c-flow'),st=$('c-stat');
 var MX=[40,185,330],MW=125,MY=88,MH=250,YC=400,RX=548;
 var names=['Master','Slave 1','Slave 2'],M=[];
 /* trunk pipes */
 function pipe(d){mk('path',{d:d,fill:'none',stroke:'var(--pipe)','stroke-width':6,'stroke-linejoin':'round','stroke-linecap':'round'},pp);
  var p=mk('path',{d:d,fill:'none'},pp),L=p.getTotalLength(),ds=[];for(var k=0;k<Math.ceil(L/34);k++)ds.push(mk('circle',{r:3.6},fl));return{p:p,L:L,ds:ds,off:0}}
 MX.forEach(function(x,n){var cx=x+MW/2;
  var P=pipe('M'+cx+','+(MY+MH)+' V'+YC+' H'+RX);
  var g=mk('g',{},fg);
  var box=mk('rect',{x:x,y:MY,width:MW,height:MH,rx:10,fill:'var(--card)','stroke-width':2},g);
  var nm=mk('text',{x:cx,y:MY-30,'class':'name','text-anchor':'middle',style:'font-size:18px'},g);nm.textContent=names[n];
  mk('text',{x:cx,y:MY-10,'class':'side','text-anchor':'middle',style:'font-size:13px'},g).textContent='module '+(n+1)+', up to 32 HP';
  mk('circle',{cx:cx,cy:MY+52,r:36,fill:'none',stroke:'var(--line)','stroke-width':2},g);
  var fan=mk('g',{},g);for(var k=0;k<3;k++)mk('path',{d:'M'+cx+','+(MY+52)+' q12,-15 2,-33 q-12,8 -2,33',fill:'var(--mut)',transform:'rotate('+k*120+' '+cx+' '+(MY+52)+')'},fan);
  mk('circle',{cx:cx,cy:MY+52,r:5,fill:'var(--card)',stroke:'var(--mut)','stroke-width':2},g);
  mk('circle',{cx:cx,cy:MY+130,r:24,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},g);
  var cr=mk('path',{d:'M'+cx+','+(MY+111)+' V'+(MY+149)+' M'+(cx-19)+','+(MY+130)+' H'+(cx+19),stroke:'var(--mut)','stroke-width':3,'stroke-linecap':'round'},g);
  var xm=mk('path',{d:'M'+(cx-16)+','+(MY+114)+' L'+(cx+16)+','+(MY+146)+' M'+(cx+16)+','+(MY+114)+' L'+(cx-16)+','+(MY+146),'stroke-width':4,'stroke-linecap':'round',opacity:0},g);
  mk('text',{x:x+12,y:MY+180,'class':'side',style:'font-size:12px'},g).textContent='frequency';
  mk('rect',{x:x+12,y:MY+186,width:MW-24,height:8,rx:4,fill:'var(--track)'},g);var fq=mk('rect',{x:x+12,y:MY+186,height:8,rx:4},g);
  var chip=mk('rect',{x:x+14,y:MH+MY+14,width:MW-28,height:24,rx:12},g),ct=mk('text',{x:cx,y:MH+MY+31,'text-anchor':'middle',style:'font:700 13px Manrope,sans-serif'},g);
  mk('text',{x:x+12,y:MY+218,'class':'side',style:'font-size:12px'},g).textContent='run hours';
  mk('rect',{x:x+12,y:MY+224,width:MW-24,height:8,rx:4,fill:'var(--track)'},g);var hb=mk('rect',{x:x+12,y:MY+224,height:8,rx:4},g);
  M.push({x:x,cx:cx,box:box,fan:fan,cr:cr,xm:xm,fq:fq,chip:chip,ct:ct,hb:hb,P:P,ang:0,angC:0,h:0,lv:0})});
 /* outdoor branch kits */
 [MX[1]+MW/2,MX[2]+MW/2].forEach(function(x){mk('path',{d:'M'+(x-9)+','+(YC-9)+' L'+(x+9)+','+YC+' L'+(x-9)+','+(YC+9)+'Z',fill:'var(--card)',stroke:'var(--ink)','stroke-width':2,'stroke-linejoin':'round'},fg)});
 mk('text',{x:MX[2]+MW/2+16,y:YC+30,'class':'side',style:'font-size:13px'},fg).textContent='ODU branch kit';
 /* building */
 var BX=580,BY=88,RW=113,RH=130,rooms=[];
 mk('path',{d:'M'+(BX-8)+','+BY+' H'+(BX+3*RW+8),stroke:'var(--mut)','stroke-width':4},fg);
 for(i=0;i<6;i++){var rx=BX+(i%3)*RW,ry=BY+Math.floor(i/3)*RH;
  var r=mk('rect',{x:rx,y:ry,width:RW,height:RH,stroke:'var(--line)','stroke-width':2},pp);
  var iu=mk('rect',{x:rx+RW/2-28,y:ry+14,width:56,height:14,rx:4,fill:'var(--card)','stroke-width':1.5},fg);
  var air=[];for(j=0;j<5;j++)air.push(mk('circle',{r:2.5},fg));
  var P=pipe('M'+RX+','+YC+' V'+(ry+21)+' H'+(rx+RW/2-28));
  rooms.push({r:r,x:rx,y:ry,iu:iu,air:air,P:P})}
 mk('text',{x:BX,y:BY+2*RH+28,'class':'side',style:'font-size:13px'},fg).textContent='building load';
 mk('rect',{x:BX,y:BY+2*RH+36,width:3*RW,height:10,rx:5,fill:'var(--track)'},fg);var lb=mk('rect',{x:BX,y:BY+2*RH+36,height:10,rx:5},fg);
 mk('text',{x:BX,y:BY+2*RH+70,'class':'side',style:'font-size:13px'},fg).textContent='capacity of running modules';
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
   var lab=bad?'fault':a>.5?'running':'standby';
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
  st.textContent=p===1?'1 module running, 2 waiting':p===2?(u<.35?'module 1 has done its turn':'next: module 3, fewer run hours'):p===3?'running: '+on+' of 3, lead unit shares frequency':(fail?'ODU backup: 2 of 3 running':'module 2 reports a fault');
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
 mk('text',{x:540,y:78,'class':'side',style:'font-size:13px'},fg).textContent='on the roof';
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
 tH.textContent=c.h+' m';tI.textContent=c.ii+' m';
 var gH=[mk('path',{'stroke-width':1.2,'stroke-dasharray':'3 4',fill:'none'},dm),mk('path',{'stroke-width':1.2,'stroke-dasharray':'3 4',fill:'none'},dm)];
 /* metric panel */
 var rows=[['Total pipe length',function(g){return Math.round(c.tot*g)+' m'}],['To the farthest unit',function(g){return Math.round(c.far*g)+' m (eq. '+Math.round(c.eq*g)+')'}],['From 1st branch',function(g){return Math.round(c.ref*g)+' m (up to '+Math.round(c.refMax*g)+')'}],['ODU to IDU height',function(g){return Math.round(c.h*g)+' m'}],['Between IDUs',function(g){return Math.round(c.ii*g)+' m'}]],R=[];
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
  st.textContent=p===1?'laying pipe: '+Math.round(c.tot*e)+' m of '+c.tot:p===2?'path to the farthest unit':p===3?'from the first branch joint':'height differences within limits';st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o2=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o2?'true':'false');steps[k].style.setProperty('--p',o2?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
}
var Pp=lazy(function(){return PipeEng({id:'pipe',pre:'p-',name:'V8 PRO ODU',tot:1100,far:220,eq:260,ref:40,refMax:120,h:110,ii:40})});
var Pe=document.getElementById('pop-pipeef')?lazy(function(){return PipeEng({id:'pipeef',pre:'pe-',name:'EasyFit V8 ODU',tot:560,far:150,eq:175,ref:40,refMax:90,h:50,ii:30})}):null;
/* combination ratio */
var Kk=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-cr'),steps=pop.querySelectorAll('.astp'),i,j;
 var bg=$('k-bg'),pp=$('k-pipes'),fl=$('k-flow'),fg=$('k-fg'),pn=$('k-panel'),st=$('k-stat'),tm=$('k-time');
 /* ODU */
 mk('rect',{x:40,y:150,width:130,height:200,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:105,y:116,'class':'name','text-anchor':'middle',style:'font-size:18px'},fg).textContent='20 HP ODU';
 mk('text',{x:105,y:136,'class':'side','text-anchor':'middle',style:'font-size:13px'},fg).textContent='index 560';
 mk('circle',{cx:105,cy:205,r:36,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M105,205 q12,-15 2,-33 q-12,8 -2,33',fill:'var(--mut)',transform:'rotate('+i*120+' 105 205)'},fan);
 mk('circle',{cx:105,cy:205,r:5,fill:'var(--card)',stroke:'var(--mut)','stroke-width':2},fg);
 mk('text',{x:52,y:290,'class':'side',style:'font-size:12px'},fg).textContent='capacity in use';
 mk('rect',{x:52,y:298,width:106,height:9,rx:4.5,fill:'var(--track)'},fg);var og=mk('rect',{x:52,y:298,height:9,rx:4.5},fg);
 var ov=mk('text',{x:105,y:332,'text-anchor':'middle',style:'font:800 16px Manrope,sans-serif'},fg);
 /* building 2 x 4 */
 var BX=250,BY=100,RW=100,RH=150,rooms=[];
 mk('path',{d:'M'+(BX-8)+','+BY+' H'+(BX+4*RW+8),stroke:'var(--mut)','stroke-width':4},bg);
 var peaks=[.15,.3,.55,.8,.2,.45,.7,.9],names=['east','east','south','west','east','office','south','west'];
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
 mk('text',{x:PX,y:112,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},pn).textContent='Combination ratio';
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
 mk('text',{x:PX,y:CY-8,'class':'side',style:'font-size:12.5px'},pn).textContent='load over the day';
 function cy(v){return CY+CH-12-(CH-36)*v/2}
 var lInst=mk('path',{d:'M'+(PX+10)+','+cy(2)+' H'+(PX+PW-10),'stroke-width':1.5,'stroke-dasharray':'2 4',fill:'none'},pn);
 var lOdu=mk('path',{d:'M'+(PX+10)+','+cy(1)+' H'+(PX+PW-10),'stroke-width':1.5,'stroke-dasharray':'6 4',fill:'none'},pn);
 var tInst=mk('text',{x:PX+PW-12,y:cy(2)-4,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},pn);tInst.textContent='connected 200 %';
 var tOdu=mk('text',{x:PX+PW-12,y:cy(1)-4,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},pn);tOdu.textContent='outdoor unit 100 %';
 var dem=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round','stroke-linejoin':'round'},pn);
 /* panel: conditions */
 var conds=['single outdoor unit, no cascade','IDUs with ø5 mm heat exchanger tubes','up to 40 m from the first branch joint','option on order'],CL=[];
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
  st.textContent=p===1?'connected '+n+' of 8 units, index '+n*140+' of 560':p===2?'running: '+Math.round(Dm*100)+' % of outdoor unit capacity':'200 % only under these conditions, otherwise up to 130 %';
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
 mk('text',{x:386,y:RY+26,'class':'side',style:'font-size:14px'},bg).textContent='plant room';
 /* louvres */
 function louvre(y1,y2){mk('rect',{x:WX-4,y:y1,width:8,height:y2-y1,fill:'var(--card)'},fg);for(var y=y1+4;y<y2;y+=8)mk('path',{d:'M'+(WX-6)+','+y+' l12,5',stroke:'var(--ink)','stroke-width':1.6},fg)}
 louvre(128,172);louvre(236,292);
 mk('text',{x:WX+14,y:120,'class':'side',style:'font-size:12.5px'},fg).textContent='exhaust';
 mk('text',{x:WX+14,y:312,'class':'side',style:'font-size:12.5px'},fg).textContent='intake';
 /* duct */
 mk('path',{d:'M548,212 V128 H'+(WX-4)+' V172 H612 V212',fill:'var(--card)',stroke:'var(--ink)','stroke-width':2,'stroke-linejoin':'round'},bg);
 mk('text',{x:640,y:122,'class':'side',style:'font-size:12.5px'},fg).textContent='duct';
 /* ODU */
 mk('rect',{x:520,y:212,width:120,height:FY-212,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);mk('ellipse',{cx:580,cy:212,rx:30,ry:6,fill:'none',stroke:'var(--mut)','stroke-width':2},fan);
 var fb=mk('path',{d:'M550,212 H610','stroke-width':4,'stroke-linecap':'round'},fan);
 for(i=0;i<6;i++)mk('path',{d:'M'+(526+i*0)+','+(232+i*13)+' h8 M'+(626)+','+(232+i*13)+' h8',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:580,y:272,'class':'name','text-anchor':'middle',style:'font-size:15px'},fg).textContent='V8 PRO ODU';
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
 var bP=bar(130,'Fan external static pressure'),bF=bar(230,'Fan step limit'),bT=bar(330,'Temperature at the unit');
 var need=mk('path',{d:'M'+(PX+PW*80/120)+',134 v34','stroke-width':2,'stroke-dasharray':'3 3'},pn),needT=mk('text',{x:PX+PW*80/120,y:186,'text-anchor':'middle',style:'font:700 12px Manrope,sans-serif'},pn);
 needT.textContent='duct resistance, illustrative';
 [0,20,60,120].forEach(function(v){mk('text',{x:PX+PW*v/120,y:156+46,'text-anchor':v===0?'start':v===120?'end':'middle','class':'side',style:'font-size:11.5px'},pn).textContent=v+(v===120?' Pa':'')});
 mk('text',{x:PX,y:270,'class':'side',style:'font-size:12px'},pn).textContent='for 20 HP: 32 at 0 Pa, 39 at 120 Pa';
 var menu=mk('g',{},pn);mk('rect',{x:PX,y:384,width:150,height:44,rx:8,fill:'var(--ink)'},menu);
 var mt=mk('text',{x:PX+75,y:413,'text-anchor':'middle',style:'font:800 20px ui-monospace,Menlo,monospace'},menu);
 mk('text',{x:PX+164,y:404,'class':'side',style:'font-size:12px'},menu).textContent='unit menu,';
 mk('text',{x:PX+164,y:420,'class':'side',style:'font-size:12px'},menu).textContent='setting n2';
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
  warn.textContent=rec>.5?'warm air returns to the intake':'';warn.setAttribute('fill',C.hot);
  bP.b.setAttribute('width',(PW*P/120).toFixed(1));bP.b.setAttribute('fill',ok?C.ok:C.hot);bP.v.textContent=P+' Pa';bP.v.setAttribute('fill',ok?C.ok:C.hot);
  need.setAttribute('stroke',C.ink);needT.setAttribute('fill',C.mut);
  bF.b.setAttribute('width',(PW*(fi-20)/20).toFixed(1));bF.b.setAttribute('fill',C.brand);bF.v.textContent=Math.round(fi);bF.v.setAttribute('fill',C.brand);
  bT.b.setAttribute('width',(PW*Tm).toFixed(1));bT.b.setAttribute('fill',Tm>.45?tc(Tm):C.ok);bT.v.textContent=Tm>.7?'hot':Tm>.45?'warm':'normal';bT.v.setAttribute('fill',Tm>.45?tc(Tm):C.ok);
  mt.textContent=step+' · '+P+' Pa';mt.style.fill='var(--on)';
  st.textContent=p===1?'standard model: not enough pressure':p===2?'pressure '+P+' Pa, fan step limit '+Math.round(fi):'air leaves through the façade';st.setAttribute('fill',p===1?C.hot:C.mut);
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
 mk('text',{x:405,y:354,'text-anchor':'middle','class':'side',style:'font-size:13px'},fg).textContent='indoors';
 /* ODU */
 mk('rect',{x:550,y:290,width:110,height:110,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('circle',{cx:605,cy:332,r:30,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M605,332 q10,-13 2,-27 q-10,7 -2,27',fill:'var(--mut)',transform:'rotate('+i*120+' 605 332)'},fan);
 mk('text',{x:605,y:388,'class':'side','text-anchor':'middle',style:'font-size:12.5px'},fg).textContent='56 kW module';
 var pipe=mk('path',{d:'M550,370 H530 V223 H465',fill:'none',stroke:'var(--pipe)','stroke-width':6,'stroke-linejoin':'round'},bg);
 var pp=mk('path',{d:'M550,370 H530 V223 H465',fill:'none'},fl),PL=pp.getTotalLength(),pd=[];for(i=0;i<9;i++)pd.push(mk('circle',{r:3.4},fl));
 /* outside temp + snow */
 var tout=mk('text',{x:600,y:180,'text-anchor':'middle',style:'font:800 30px Manrope,sans-serif'},fg);
 mk('text',{x:600,y:204,'text-anchor':'middle','class':'side',style:'font-size:13px'},fg).textContent='outside';
 var snow=[];for(i=0;i<26;i++)snow.push({c:mk('circle',{r:2.2},fl),x:270+Math.random()*420,y:Math.random()*300+90,v:.5+Math.random()});
 /* panel */
 var PX=40,PW=210;
 function bar(y,lab){mk('text',{x:PX,y:y,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},pn).textContent=lab;
  var v=mk('text',{x:PX+PW,y:y,'text-anchor':'end',style:'font:800 16px Manrope,sans-serif'},pn);
  mk('rect',{x:PX,y:y+10,width:PW,height:10,rx:5,fill:'var(--track)'},pn);return{v:v,b:mk('rect',{x:PX,y:y+10,height:10,rx:5},pn)}}
 var bD=bar(140,'Building demand'),bC=bar(230,'Heating capacity'),bF=bar(320,'Compressor frequency');
 function sx(v){return PX+PW*v/70}
 [[56,'nom.'],[63,'max']].forEach(function(q){[150,240].forEach(function(y){mk('path',{d:'M'+sx(q[0])+','+(y-2)+' v18',stroke:'var(--ink)','stroke-width':1.5,'stroke-dasharray':'2 2'},pn)});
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
 tN.textContent='nominal 56';tM.textContent='maximum 63';
 var cD=mk('path',{fill:'none','stroke-width':2,'stroke-dasharray':'4 3'},cg),cC=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round'},cg);
 var lg1=mk('text',{x:CX+12,y:CY+CH-8,style:'font:700 11px Manrope,sans-serif'},cg),lg2=mk('text',{x:CX+110,y:CY+CH-8,style:'font:700 11px Manrope,sans-serif'},cg);lg1.textContent='— unit gives';lg2.textContent='- - demand';
 var MD=[[45,50],[56,63],[67,75],[85,95],[90,100]],MB=[];
 MD.forEach(function(m,n){var y=CY+50+n*46;mk('text',{x:CX+12,y:y+12,style:'font:700 13px Manrope,sans-serif',fill:'var(--ink)'},mg).textContent=m[0]+' kW';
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
  bD.b.setAttribute('width',(sx(N)-PX).toFixed(1));bD.b.setAttribute('fill',C.cold);bD.v.textContent=Math.round(N)+' kW';bD.v.setAttribute('fill',C.cold);
  bC.b.setAttribute('width',(sx(G)-PX).toFixed(1));bC.b.setAttribute('fill',mx?C.hot:C.warm);bC.v.textContent=Math.round(G)+' kW';bC.v.setAttribute('fill',mx?C.hot:C.warm);
  bF.b.setAttribute('width',(PW*(.3+.7*fr)).toFixed(1));bF.b.setAttribute('fill',mix(hex(C.cold),hex(C.hot),fr));bF.v.textContent='';bF.v.setAttribute('fill',C.mut);
  mode.textContent=mx?'mode: maximum heating':'mode: nominal';mode.setAttribute('fill',mx?C.hot:C.ink);
  /* chart */
  cg.setAttribute('opacity',p===3?0:1);mg.setAttribute('opacity',p===3?1:0);
  ctl.textContent=p===3?'nominal and maximum, kW':'heat over the day, kW';
  lN.setAttribute('stroke',C.ink);lM.setAttribute('stroke',C.hot);tN.setAttribute('fill',C.ink);tM.setAttribute('fill',C.hot);lg1.setAttribute('fill',C.hot);lg2.setAttribute('fill',C.cold);
  var a='',b='',dd=p===1?.05:p===2?u:1;for(var x=0;x<=dd+1e-9;x+=.01){var X=(CX+14+(CW-28)*x).toFixed(1);a+=(a?'L':'M')+X+','+cyv(need(x)).toFixed(1);b+=(b?'L':'M')+X+','+cyv(give(x)).toFixed(1)}
  cD.setAttribute('d',a);cD.setAttribute('stroke',C.cold);cC.setAttribute('d',b);cC.setAttribute('stroke',C.hot);
  MB.forEach(function(o,n){var g=p===3?Math.max(0,Math.min(1,(u-n*.1)/.3)):0;o.bn.setAttribute('width',bw(o.m[0]).toFixed(1));o.bn.setAttribute('fill',C.warm);
   o.bm.setAttribute('x',(CX+70+bw(o.m[0])).toFixed(1));o.bm.setAttribute('width',(bw(o.m[1]-o.m[0])*g).toFixed(1));o.bm.setAttribute('fill',C.hot);
   o.tv.textContent=g>.98?'up to '+o.m[1]+' kW, +'+Math.round((o.m[1]/o.m[0]-1)*100)+' %':'';o.tv.setAttribute('fill',C.hot)});
  st.textContent=p===1?'nominal capacity is enough':p===2?(mx?'maximum mode: +'+Math.round(G-56)+' kW':'nominal mode'):'every module has 11–13 % reserve';st.setAttribute('fill',C.mut);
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
 mk('text',{x:484,y:150,'class':'side',style:'font-size:13px'},bg).textContent='living spaces';
 var tRoom=mk('text',{x:876,y:154,'text-anchor':'end',style:'font:800 22px Manrope,sans-serif'},fg);
 /* ODU */
 mk('rect',{x:40,y:300,width:130,height:110,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('circle',{cx:105,cy:350,r:34,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M105,350 q11,-14 2,-30 q-11,8 -2,30',fill:'var(--mut)',transform:'rotate('+i*120+' 105 350)'},fan);
 mk('text',{x:105,y:290,'class':'name','text-anchor':'middle',style:'font-size:16px'},fg).textContent='outdoor unit';
 /* hydro unit */
 mk('rect',{x:250,y:230,width:110,height:150,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:305,y:222,'class':'name','text-anchor':'middle',style:'font-size:16px'},fg).textContent='hydro module';
 for(i=0;i<6;i++)mk('path',{d:'M270,'+(262+i*12)+' h70',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:305,y:354,'class':'side','text-anchor':'middle',style:'font-size:12px'},fg).textContent='heat exchanger';
 var tW=mk('text',{x:305,y:405,'text-anchor':'middle',style:'font:800 15px Manrope,sans-serif'},fg);
 /* freon lines */
 function pth(d,w,c){mk('path',{d:d,fill:'none',stroke:c||'var(--pipe)','stroke-width':w||6,'stroke-linejoin':'round','stroke-linecap':'round'},pp);var p=mk('path',{d:d,fill:'none'},pp),L=p.getTotalLength(),ds=[];for(var k=0;k<Math.ceil(L/32);k++)ds.push(mk('circle',{r:3.4},fl));return{p:p,L:L,ds:ds,off:0}}
 var fr=pth('M170,330 H250',4),fr2=pth('M250,360 H170',4);
 mk('text',{x:196,y:318,'class':'side','text-anchor':'middle',style:'font-size:12px'},fg).textContent='freon';
 /* water: hydro -> valve */
 var w0=pth('M360,300 H420');
 var VX=420,VY=300;
 var wH=pth('M420,300 V250 H540 V200 H580 V250 H620 V200 H660 V250 H700 V200 H740 V250 H780 V200 H820 V250 H860');
 var wD=pth('M420,300 V384 H638');
 mk('text',{x:484,y:176,'class':'side',style:'font-size:12.5px'},fg).textContent='underfloor heating, radiators or fan coils';
 /* valve */
 mk('path',{d:'M'+(VX-12)+','+(VY-8)+' L'+VX+','+VY+' L'+(VX-12)+','+(VY+8)+'Z M'+VX+','+VY+' L'+(VX-8)+','+(VY-12)+' L'+(VX+8)+','+(VY-12)+'Z M'+VX+','+VY+' L'+(VX-8)+','+(VY+12)+' L'+(VX+8)+','+(VY+12)+'Z',fill:'var(--card)',stroke:'var(--ink)','stroke-width':1.8,'stroke-linejoin':'round'},fg);
 var vp=mk('path',{'stroke-width':4,'stroke-linecap':'round'},fg);
 mk('text',{x:VX+16,y:VY+4,'class':'side',style:'font-size:12.5px'},fg).textContent='3-way valve';
 /* DHW tank */
 var TX=620,TY=300,TW=110,TH=114;
 mk('rect',{x:TX,y:TY,width:TW,height:TH,rx:14,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 var tf=mk('rect',{x:TX+3,width:TW-6,rx:11,opacity:.35},fg);
 mk('path',{d:'M'+(TX+20)+','+(TY+TH-14)+' q20,-8 0,-16 q-20,-8 0,-16 q20,-8 0,-16',fill:'none',stroke:'var(--mut)','stroke-width':2},fg);
 mk('text',{x:TX+TW/2,y:TY-10,'class':'name','text-anchor':'middle',style:'font-size:15px'},fg).textContent='hot water tank';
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
  tW.textContent=cool?'water 7–18 °C':toDhw?'water up to 55 °C':'water 35–45 °C';tW.setAttribute('fill',cool?C.cold:toDhw?C.hot:C.warm);
  var fh=(TH-6)*heat;tf.setAttribute('y',(TY+TH-3-fh).toFixed(1));tf.setAttribute('height',fh.toFixed(1));tf.setAttribute('fill',tc(.4+.55*heat));
  tT.textContent=Math.round(30+25*heat)+' °C';tT.setAttribute('fill',tc(.4+.55*heat));
  mode.textContent=cool?'mode: cooling':toDhw?'mode: hot water':'mode: heating';mode.setAttribute('fill',cool?C.cold:toDhw?C.hot:C.warm);
  st.textContent=p===1?'valve open to heating':p===2?(toDhw?'valve switched heating to the tank':u>=.85?'tank is hot, valve returns to heating':'tank has cooled'):'outdoor unit runs in cooling';st.setAttribute('fill',C.mut);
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
 mk('text',{x:368,y:364,'class':'side','text-anchor':'middle',style:'font-size:13px;font-weight:700'},sc).textContent='HP';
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
 mk('text',{x:X0,y:96,'class':'name',style:'font-size:18px'},sl).textContent='Outdoor temperature';
 var mline=mk('line',{y1:120,y2:318,'stroke-width':2.5,opacity:.6},sl);
 function rg(a,b){function f(v){return(v>0?'+':v<0?'−':'')+Math.abs(v)}return f(a)+'…'+f(b)+' °C'}
 function band(y,a,b,col,lab,rng){mk('rect',{x:X0,y:y,width:X1-X0,height:26,rx:13,fill:'var(--track)'},sl);
  var r=mk('rect',{x:X(a),y:y,width:X(b)-X(a),height:26,rx:13,fill:col},sl);
  mk('text',{x:X0,y:y-8,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},sl).textContent=lab;
  mk('text',{x:X1,y:y-8,'class':'side','text-anchor':'end',style:'font-size:14px'},sl).textContent=rng;return r}
 var H=cfg.h,D=cfg.d,NC=!cfg.c,Cc=cfg.c||[999,-999],RS=NC?[H,D]:[H,D,Cc],A0=Math.max.apply(null,RS.map(function(r){return r[0]})),A1=Math.min.apply(null,RS.map(function(r){return r[1]})),LO=Math.min.apply(null,RS.map(function(r){return r[0]})),HI=Math.max.apply(null,RS.map(function(r){return r[1]}));
 var bH=band(146,H[0],H[1],'var(--warm)','Heating',rg(H[0],H[1])),bD=band(204,D[0],D[1],'var(--hot)','Hot water',rg(D[0],D[1])),bC=NC?mk('g',{},sl):band(262,Cc[0],Cc[1],'var(--cold)','Cooling',rg(Cc[0],Cc[1]));
 [LO,A0,A1].forEach(function(T){mk('line',{x1:X(T),x2:X(T),y1:330,y2:338,stroke:'var(--mut)','stroke-width':1.5},sl);
  mk('text',{x:X(T),y:354,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent=(T>0?'+':T<0?'−':'')+Math.abs(T)});
 var both=mk('rect',{x:X(A0),y:366,width:X(A1)-X(A0),height:6,rx:3},sl);
 mk('text',{x:(X(A0)+X(A1))/2,y:390,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent=NC?'heating and hot water':'all three modes';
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
  var heat=T<18;mr.setAttribute('fill',heat?C.warm:C.cold);mt.setAttribute('fill','#fff');mt.textContent=heat?'Heating on':NC?'Hot water in operation':'Cooling on';mr.setAttribute('width',heat?160:NC?186:190);
  win.setAttribute('fill',mix(hex(C.box),hex(heat?C.warm:C.cold),.35));room.setAttribute('fill',C.ink);room.textContent=heat?'warm':NC?'DHW':'cool';
  for(j=0;j<snow.length;j++){var su=((t*.18+j*.071)%1),sx=50+((j*53)%380)+8*Math.sin(t*2+j);snow[j].setAttribute('cx',sx.toFixed(1));snow[j].setAttribute('cy',(76+su*300).toFixed(1));
   snow[j].setAttribute('opacity',T<0?Math.min(1,-T/12)*Math.min(1,(1-su)*4):0)}
  var so=T>20?Math.min(1,(T-20)/20):0;sun.setAttribute('fill',C.warm);sun.setAttribute('opacity',so);rays.setAttribute('stroke',C.warm);rays.setAttribute('opacity',so);rays.setAttribute('transform','rotate('+(t*20%360).toFixed(1)+' 390 120)');
  ang+=dt*500;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 368 310)');
  for(j=0;j<pd.length;j++){var pu=((t*.9+j/3)%1);pd[j].setAttribute('cx',(320-30*pu).toFixed(1));pd[j].setAttribute('fill',heat?C.hot:C.cold)}
  var mx=X(T);mline.setAttribute('x1',mx);mline.setAttribute('x2',mx);mline.setAttribute('stroke',c);mdot.setAttribute('cx',mx);mdot.setAttribute('cy',318);mdot.setAttribute('fill',c);
  mlab.setAttribute('x',Math.max(X0+30,Math.min(X1-30,mx)));mlab.textContent=fmt(T);mlab.setAttribute('fill',c);
  var hon=T>=H[0]-.5&&T<=H[1]+.5,don=T>=D[0]-.5&&T<=D[1]+.5,con=T>=Cc[0]-.5&&T<=Cc[1]+.5;
  bH.setAttribute('opacity',hon?1:.35);bD.setAttribute('opacity',don?1:.35);bC.setAttribute('opacity',con?1:.35);both.setAttribute('fill',C.ok);both.setAttribute('opacity',hon&&(NC?don:con)?1:.3);
  hOk.textContent='Heating: '+(hon?'available ✓':'out of range');dOk.textContent='Hot water: '+(don?'available ✓':'out of range');dOk.setAttribute('fill',don?C.ok:C.mut);hOk.setAttribute('fill',hon?C.ok:C.mut);
  cOk.textContent=NC?'':'Cooling: '+(con?'available ✓':'out of range');cOk.setAttribute('fill',con?C.ok:C.mut);
  st.textContent=p===1?'hard frost, heating on':p===3?(NC?'heat, hot water in operation':'extreme heat, cooling on'):'mid-season';st.setAttribute('fill',C.mut);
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
 var ALL=[[35,'Underfloor heating','floor'],[45,'Fan coils','fc'],[55,'Radiators','rad'],[60,'Domestic hot water','dhw'],[70,'Cast-iron radiators','ci'],[80,'High-temperature systems','ht']];
 var R=ALL.filter(function(r){return r[0]<cfg.max}),n=R.length,RY0=96,RH=Math.min(62,330/n);
 /* thermometer */
 var TX=96,TY0=96,TY1=380,TMIN=20,TMAX=90;function TY(v){return TY1-(v-TMIN)/(TMAX-TMIN)*(TY1-TY0)}
 mk('rect',{x:TX-14,y:TY0-10,width:28,height:TY1-TY0+20,rx:14,fill:'var(--track)'},bg);
 mk('circle',{cx:TX,cy:TY1+26,r:24,fill:'var(--track)'},bg);
 var tcol=mk('rect',{x:TX-7,width:14,rx:7},fg),tbulb=mk('circle',{cx:TX,cy:TY1+26,r:17},fg);
 [30,40,50,60,70,80,90].forEach(function(v){mk('path',{d:'M'+(TX-26)+','+TY(v)+' h8',stroke:'var(--mut)','stroke-width':1.5},bg);mk('text',{x:TX-32,y:TY(v)+4,'text-anchor':'end','class':'side',style:'font-size:12px'},bg).textContent=v});
 var mxl=mk('path',{d:'M'+(TX-18)+','+TY(cfg.max)+' H'+(TX+18),'stroke-width':3,'stroke-dasharray':'4 3'},fg);
 mk('text',{x:TX,y:TY0-22,'text-anchor':'middle','class':'name',style:'font-size:14px'},bg).textContent='flow';
 var big=mk('text',{x:TX+30,y:TY0+6,style:'font:800 30px Manrope,sans-serif'},fg);
 /* heat pump + riser */
 mk('rect',{x:150,y:360,width:96,height:76,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 var fn=mk('g',{},fg);mk('circle',{cx:198,cy:392,r:22,fill:'none',stroke:'var(--line)','stroke-width':2},fg);for(i=0;i<3;i++)mk('path',{d:'M198,392 q7,-9 1,-19 q-7,5 -1,19',fill:'var(--mut)',transform:'rotate('+i*120+' 198 392)'},fn);
 mk('text',{x:198,y:430,'text-anchor':'middle','class':'side',style:'font-size:11.5px;font-weight:700'},fg).textContent='HP';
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
  mk('text',{x:x+76,y:y+17,'class':'side',style:'font-size:12.5px'},fg).textContent='needs ~'+r[0]+' °C';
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
   g.ok.textContent=on?'working ✓':'heating up…';g.ok.setAttribute('fill',on?C.ok:C.mut);
   for(var j=0;j<g.dots.length;j++){var L=g.x1-g.x0,s2=((t*50)+j*L/3)%L;g.dots[j].setAttribute('cx',(g.x0+s2).toFixed(1));g.dots[j].setAttribute('fill',c);g.dots[j].setAttribute('opacity',on?.9:0)}});
  st.textContent=p===1?'highest efficiency':p===2?'radiators kept as they are':cfg.note;st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o?'true':'false');steps[k].style.setProperty('--p',o?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
}
var W65=document.getElementById('pop-wt65')?lazy(function(){return WtEng({id:'wt65',pre:'w5-',max:65,note:'maximum +65 °C'})}):null;
var W75=document.getElementById('pop-wt75')?lazy(function(){return WtEng({id:'wt75',pre:'w7-',max:75,note:'+75 °C even at −10 °C outdoors'})}):null;
var W85=document.getElementById('pop-wt85')?lazy(function(){return WtEng({id:'wt85',pre:'w8-',max:85,note:'maximum +85 °C'})}):null;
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
  steps[2].classList.toggle('dim',!x);trv2.classList.toggle('off',!x);injl.textContent=x?'vapour to compressor':'injection off'}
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
 mk('text',{x:CX,y:364,'text-anchor':'middle','class':'side',style:'font-size:14px'},bg).textContent='propane, a natural gas';
 function badge(x,lab,val){var g=mk('g',{},fg);var r=mk('rect',{x:x,y:390,width:110,height:52,rx:12,'stroke-width':1.5},g);
  mk('text',{x:x+55,y:410,'text-anchor':'middle','class':'side',style:'font-size:12.5px'},g).textContent=lab;
  var t=mk('text',{x:x+55,y:433,'text-anchor':'middle',style:'font:800 18px Manrope,sans-serif'},g);t.textContent=val;return{g:g,r:r,t:t}}
 var bG=badge(105,'GWP','3'),bO=badge(225,'ODP','0');
 /* GWP bars */
 var X0=560,W=340,MAX=2100;function bw(v){return Math.max(3,W*v/MAX)}
 mk('text',{x:480,y:96,'class':'name',style:'font-size:18px'},bg).textContent='Global warming potential, GWP';
 mk('text',{x:480,y:118,'class':'side',style:'font-size:13px'},bg).textContent='kg of CO₂ equal to a 1 kg refrigerant leak';
 var D=[['R410A',2088,'hot'],['R32',675,'warm'],['R290',3,'ok']],rows=[];
 D.forEach(function(d,k){var y=170+k*90;
  mk('text',{x:480,y:y+20,style:'font:800 20px Manrope,sans-serif',fill:'var(--ink)'},bg).textContent=d[0];
  mk('rect',{x:X0,y:y,width:W,height:28,rx:14,fill:'var(--track)'},bg);
  var b=mk('rect',{x:X0,y:y,height:28,rx:14},fg),v=mk('text',{y:y+20,style:'font:800 17px Manrope,sans-serif'},fg);
  var s=mk('text',{x:X0,y:y+52,'class':'side',style:'font-size:13px'},fg);rows.push({b:b,v:v,s:s,d:d,f:0,y:y})});
 rows[0].s.textContent='≈ 2 t CO₂ per 1 kg';rows[1].s.textContent='≈ 0.7 t CO₂ per 1 kg';rows[2].s.textContent='3 kg CO₂ per 1 kg: 225 times less than R32';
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
  st.textContent=p===1?'older systems':p===2?'modern refrigerant':'natural refrigerant';st.setAttribute('fill',C.mut);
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
 mk('text',{x:X0,y:96,'class':'name',style:'font-size:18px'},sl).textContent='Outdoor temperature';
 var mline=mk('line',{y1:120,y2:300,'stroke-width':2.5,opacity:.6},sl);
 function band(y,a,b,col,lab,rng){mk('rect',{x:X0,y:y,width:X1-X0,height:26,rx:13,fill:'var(--track)'},sl);
  var r=mk('rect',{x:X(a),y:y,width:X(b)-X(a),height:26,rx:13,fill:col},sl);
  mk('text',{x:X0,y:y-8,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},sl).textContent=lab;
  mk('text',{x:X1,y:y-8,'class':'side','text-anchor':'end',style:'font-size:14px'},sl).textContent=rng;return r}
 var bH=band(150,-20,27,'var(--warm)','Heating','−20…+27 °C'),bC=band(230,-15,55,'var(--cold)','Cooling','−15…+55 °C');
 [-20,0,27,55].forEach(function(T){mk('line',{x1:X(T),x2:X(T),y1:266,y2:276,stroke:'var(--mut)','stroke-width':1.5},sl);
  mk('text',{x:X(T),y:294,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent=(T>0?'+':T<0?'−':'')+Math.abs(T)});
 var both=mk('rect',{x:X(-15),y:310,width:X(27)-X(-15),height:6,rx:3},sl);
 mk('text',{x:(X(-15)+X(27))/2,y:336,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent='both modes';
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
  var heat=T<18;mr.setAttribute('fill',heat?C.warm:C.cold);mt.setAttribute('fill','#fff');mt.textContent=heat?'Heating on':'Cooling on';mr.setAttribute('width',heat?150:190);
  win.setAttribute('fill',mix(hex(C.box),hex(heat?C.warm:C.cold),.35));room.setAttribute('fill',C.ink);room.textContent=heat?'warm':'cool';
  for(j=0;j<snow.length;j++){var su=((t*.18+j*.071)%1),sx=50+((j*53)%380)+8*Math.sin(t*2+j);snow[j].setAttribute('cx',sx.toFixed(1));snow[j].setAttribute('cy',(76+su*300).toFixed(1));
   snow[j].setAttribute('opacity',T<0?Math.min(1,-T/12)*Math.min(1,(1-su)*4):0)}
  var so=T>20?Math.min(1,(T-20)/20):0;sun.setAttribute('fill',C.warm);sun.setAttribute('opacity',so);rays.setAttribute('stroke',C.warm);rays.setAttribute('opacity',so);rays.setAttribute('transform','rotate('+(t*20%360).toFixed(1)+' 390 120)');
  ang+=dt*500;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 368 310)');
  for(j=0;j<pd.length;j++){var pu=((t*.9+j/3)%1);pd[j].setAttribute('cx',(320-30*pu).toFixed(1));pd[j].setAttribute('fill',heat?C.hot:C.cold)}
  var mx=X(T);mline.setAttribute('x1',mx);mline.setAttribute('x2',mx);mline.setAttribute('stroke',c);mdot.setAttribute('cx',mx);mdot.setAttribute('cy',300);mdot.setAttribute('fill',c);
  mlab.setAttribute('x',Math.max(X0+30,Math.min(X1-30,mx)));mlab.textContent=fmt(T);mlab.setAttribute('fill',c);
  var hon=T>=-20.5&&T<=27.5,con=T>=-15.5&&T<=55.5;
  bH.setAttribute('opacity',hon?1:.35);bC.setAttribute('opacity',con?1:.35);both.setAttribute('fill',C.ok);both.setAttribute('opacity',hon&&con?1:.3);
  hOk.textContent='Heating: '+(hon?'available ✓':'out of range');hOk.setAttribute('fill',hon?C.ok:C.mut);
  cOk.textContent='Cooling: '+(con?'available ✓':'out of range');cOk.setAttribute('fill',con?C.ok:C.mut);
  st.textContent=p===1?'hard frost, heating on':p===3?'extreme heat, cooling on':'mid-season';st.setAttribute('fill',C.mut);
  for(j=0;j<steps.length;j++){var on=+steps[j].getAttribute('data-k')===p;steps[j].setAttribute('aria-pressed',on?'true':'false');steps[j].style.setProperty('--p',on?1:0)}}
 return{tick:function(dt){t+=dt;if(t>=TT){t=0;last=0}render()},render:render}
});
/* combination ratio */
var Ka=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-crat'),steps=pop.querySelectorAll('.astp'),i,j;
 var bg=$('ka-bg'),pp=$('ka-pipes'),fl=$('ka-flow'),fg=$('ka-fg'),pn=$('ka-panel'),st=$('ka-stat'),tm=$('ka-time');
 /* ODU */
 mk('rect',{x:40,y:150,width:130,height:200,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:105,y:116,'class':'name','text-anchor':'middle',style:'font-size:18px'},fg).textContent='ATOM T 16 kW';
 mk('text',{x:105,y:136,'class':'side','text-anchor':'middle',style:'font-size:13px'},fg).textContent='index 160';
 mk('circle',{cx:105,cy:205,r:36,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M105,205 q12,-15 2,-33 q-12,8 -2,33',fill:'var(--mut)',transform:'rotate('+i*120+' 105 205)'},fan);
 mk('circle',{cx:105,cy:205,r:5,fill:'var(--card)',stroke:'var(--mut)','stroke-width':2},fg);
 mk('text',{x:52,y:290,'class':'side',style:'font-size:12px'},fg).textContent='capacity in use';
 mk('rect',{x:52,y:298,width:106,height:9,rx:4.5,fill:'var(--track)'},fg);var og=mk('rect',{x:52,y:298,height:9,rx:4.5},fg);
 var ov=mk('text',{x:105,y:332,'text-anchor':'middle',style:'font:800 16px Manrope,sans-serif'},fg);
 /* building 2 x 4 */
 var BX=250,BY=100,RW=100,RH=150,rooms=[];
 mk('path',{d:'M'+(BX-8)+','+BY+' H'+(BX+4*RW+8),stroke:'var(--mut)','stroke-width':4},bg);
 var IX=[28,28,22,28,22,28,22,28],CUM=[0];IX.forEach(function(v,q){CUM.push(CUM[q]+v)});var peaks=[.15,.3,.55,.8,.2,.45,.7,.9],names=['east','east','south','west','east','office','south','west'];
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
 mk('text',{x:PX,y:112,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},pn).textContent='Combination ratio';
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
 mk('text',{x:PX,y:CY-8,'class':'side',style:'font-size:12.5px'},pn).textContent='load over the day';
 function cy(v){return CY+CH-12-(CH-36)*v/2}
 var lInst=mk('path',{d:'M'+(PX+10)+','+cy(1.29)+' H'+(PX+PW-10),'stroke-width':1.5,'stroke-dasharray':'2 4',fill:'none'},pn);
 var lOdu=mk('path',{d:'M'+(PX+10)+','+cy(1)+' H'+(PX+PW-10),'stroke-width':1.5,'stroke-dasharray':'6 4',fill:'none'},pn);
 var tInst=mk('text',{x:PX+PW-12,y:cy(1.29)-4,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},pn);tInst.textContent='connected 129 %';
 var tOdu=mk('text',{x:PX+PW-12,y:cy(1)+15,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},pn);tOdu.textContent='outdoor unit 100 %';
 var dem=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round','stroke-linejoin':'round'},pn);
 /* panel: conditions */
 var conds=['air units: 50–130 %','with hydronic module: 50–100 %','up to 9 units (16 kW)','4 / 6 / 7 units: 8 / 10 / 12 kW'],CL=[];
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
  st.textContent=p===1?'connected '+n+' of 8 units, index '+CUM[n]+' of 160':p===2?'running: '+Math.round(Dm*100)+' % of outdoor unit capacity':'with hydronic module up to 100 %';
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
 mk('text',{x:105,y:334,'class':'side','text-anchor':'middle',style:'font-size:12.5px'},fg).textContent='12 / 16 kW';
 /* building */
 mk('path',{d:'M250,64 H930',stroke:'var(--mut)','stroke-width':4},bg);
 mk('path',{d:'M250,64 V440 M930,64 V440 M250,440 H930',stroke:'var(--line)','stroke-width':2,fill:'none'},bg);
 mk('path',{d:'M250,236 H930',stroke:'var(--line)','stroke-width':2},bg);
 mk('path',{d:'M476,64 V236 M703,64 V236',stroke:'var(--line)','stroke-width':2},bg);
 var rooms=[];['cassette','ducted','wall'].forEach(function(n,k){var x=250+k*227;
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
 mk('text',{x:355,y:262,'class':'name','text-anchor':'middle',style:'font-size:15px'},fg).textContent='hydro module';
 var tW=mk('text',{x:355,y:392,'text-anchor':'middle',style:'font:800 16px Manrope,sans-serif'},fg);
 /* water: floor + DHW */
 function wp(d){mk('path',{d:d,fill:'none',stroke:'var(--pipe)','stroke-width':5,'stroke-linejoin':'round'},pp);var p=mk('path',{d:d,fill:'none'},pp),L=p.getTotalLength(),ds=[];for(var k=0;k<Math.ceil(L/28);k++)ds.push(mk('circle',{r:3.2},fl));return{p:p,L:L,ds:ds,off:0}}
 var w0=wp('M410,318 H430');var wF=wp('M430,318 V420 H490 V380 H530 V420 H570 V380 H610 V420 H650 V380 H690 V420 H710');
 var wD=wp('M430,318 V262 H795 V300');var VX=430,VY=318;
 mk('text',{x:480,y:372,'class':'side',style:'font-size:12.5px'},fg).textContent='underfloor heating or radiators';
 var TX=750,TY=300,TW=90,TH=110;mk('rect',{x:TX,y:TY,width:TW,height:TH,rx:14,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 var tf=mk('rect',{x:TX+3,width:TW-6,rx:11,opacity:.35},fg);
 mk('text',{x:TX+TW/2,y:TY+TH+20,'class':'side','text-anchor':'middle',style:'font-size:12.5px;font-weight:700'},fg).textContent='hot water tank';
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
  st.textContent=p===1?'air units running':(toD?'valve: DHW tank':'valve: underfloor heating')+(p===3?', air units running':'');st.setAttribute('fill',C.mut);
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
 mk('text',{x:125,y:194,'text-anchor':'middle','class':'name',style:'font-size:14px'},fg).textContent='ducted unit';
 /* duct trunk and branches */
 var DY=135,GX=[260,370,480,590,700,810],need=[60,120,180,250,320,390];
 mk('path',{d:'M190,'+(DY-14)+' H860 V'+(DY+14)+' H190 Z',fill:'var(--card)',stroke:'var(--ink)','stroke-width':1.8},bg);
 var trunk=mk('path',{d:'M190,'+DY+' H850',fill:'none'},fl),TL=trunk.getTotalLength(),td=[];for(i=0;i<26;i++)td.push(mk('circle',{r:3.2},fl));
 var G=GX.map(function(x,k){mk('path',{d:'M'+(x-10)+','+(DY+14)+' V176 H'+(x+10)+' V'+(DY+14),fill:'var(--card)',stroke:'var(--ink)','stroke-width':1.6},bg);
  mk('rect',{x:x-20,y:176,width:40,height:6,rx:2,fill:'var(--ink)'},bg);
  var ds=[];for(var j=0;j<5;j++)ds.push(mk('circle',{r:2.6},fl));
  var bar=mk('rect',{x:x-26,y:414,width:52,height:0,rx:4},fg);mk('rect',{x:x-26,y:330,width:52,height:84,rx:4,fill:'none',stroke:'var(--line)','stroke-width':1.2},bg);
  var t=mk('text',{x:x,y:322,'text-anchor':'middle','class':'side',style:'font-size:12px'},fg);t.textContent='~'+need[k]+' Pa';
  var ok=mk('text',{x:x,y:438,'text-anchor':'middle',style:'font:800 13px Manrope,sans-serif'},fg);
  return{x:x,ds:ds,bar:bar,ok:ok,n:need[k]}});
 mk('text',{x:56,y:360,'class':'side',style:'font-size:12.5px'},bg).textContent='required pressure';
 mk('text',{x:56,y:376,'class':'side',style:'font-size:12.5px'},bg).textContent='to grille, indicative';
 /* pressure gauge */
 var PX=230,PW=580,PY=262;function gx(v){return PX+PW*v/400}
 mk('text',{x:PX,y:PY-12,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},fg).textContent='Unit static pressure';
 var pv=mk('text',{x:PX+PW,y:PY-12,'text-anchor':'end',style:'font:800 18px Manrope,sans-serif'},fg);
 mk('rect',{x:PX,y:PY,width:PW,height:12,rx:6,fill:'var(--track)'},fg);var nom=mk('rect',{x:gx(200),y:PY,width:gx(300)-gx(200),height:12,opacity:.25},fg);
 var pb=mk('rect',{x:PX,y:PY,height:12,rx:6},fg);
 [0,100,200,300,400].forEach(function(v){mk('text',{x:gx(v),y:PY+28,'text-anchor':v===0?'start':v===400?'end':'middle','class':'side',style:'font-size:11.5px'},fg).textContent=v+(v===400?' Pa':'')});
 var T=24,t=0,last=0,ang=0,P=100;
 function ph(){return Math.min(3,1+Math.floor(t/(T/3)))}
 for(i=0;i<steps.length;i++)steps[i].addEventListener('click',function(){t=(+this.getAttribute('data-k')-1)*T/3+.01;last=t});
 function render(){var dt=Math.max(0,Math.min(.1,t-last));last=t;var p=ph(),u=(t-(p-1)*T/3)/(T/3),k;
  var goal=[100,280,400][p-1];if(t<.05)P=100;P+=(goal-P)*Math.min(1,dt*1.5);var f=P/400,c=tc(.15+.8*f);
  pv.textContent=Math.round(P)+' Pa';pv.setAttribute('fill',c);pb.setAttribute('width',(PW*f).toFixed(1));pb.setAttribute('fill',c);nom.setAttribute('fill',C.ok);
  ang+=dt*(250+700*f);fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 105 143)');
  var reach=0;G.forEach(function(g){if(P>=g.n-2)reach=g.x});
  for(k=0;k<td.length;k++){var s=((t*(90+160*f))+k*TL/td.length)%TL,x=190+s;td[k].setAttribute('cx',x.toFixed(1));td[k].setAttribute('cy',DY);td[k].setAttribute('fill',C.cold);
   var a=x<=reach+10?.9:Math.max(0,.9-(x-reach)/120);td[k].setAttribute('opacity',a.toFixed(2))}
  G.forEach(function(g,m){var q=Math.max(0,Math.min(1,P/g.n)),on=P>=g.n-2;
   g.ds.forEach(function(d,j){var w=((t*(.5+.8*q))+j*.2)%1;d.setAttribute('cx',(g.x-8+(j%3)*8).toFixed(1));d.setAttribute('cy',(188+w*40).toFixed(1));d.setAttribute('fill',C.cold);d.setAttribute('opacity',(on?Math.min(1,(1-w)*3)*.85:Math.min(1,(1-w)*3)*.25*q*q).toFixed(2))});
   var h=84*q;g.bar.setAttribute('y',(414-h).toFixed(1));g.bar.setAttribute('height',h.toFixed(1));g.bar.setAttribute('fill',on?C.ok:C.mut);g.bar.setAttribute('opacity',on?.8:.4);
   g.ok.textContent=on?'✓':'low';g.ok.setAttribute('fill',on?C.ok:C.mut)});
  var n=G.filter(function(g){return P>=g.n-2}).length;
  st.textContent='air reaches '+n+' of 6 grilles';st.setAttribute('fill',C.mut);
  for(k=0;k<steps.length;k++){var o=+steps[k].getAttribute('data-k')===p;steps[k].setAttribute('aria-pressed',o?'true':'false');steps[k].style.setProperty('--p',o?Math.min(1,u).toFixed(3):0)}}
 return{tick:function(dt){t+=dt;if(t>=T){t=0;last=0}render()},render:render}
});
/* Quantum: constant airflow */
var Qf=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-qf'),steps=pop.querySelectorAll('.astp'),i;
 var bg=$('qf-bg'),fl=$('qf-flow'),fg=$('qf-fg'),st=$('qf-stat');
 /* unit with filter */
 mk('rect',{x:60,y:150,width:250,height:120,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:185,y:138,'text-anchor':'middle','class':'name',style:'font-size:15px'},fg).textContent='Quantum ducted unit';
 var fil=mk('rect',{x:78,y:166,width:26,height:88,rx:3,'stroke-width':1.6,stroke:'var(--line)'},fg);
 for(i=0;i<7;i++)mk('path',{d:'M78,'+(172+i*12)+' h26',stroke:'var(--line)','stroke-width':1},fg);
 var dust=[];for(i=0;i<40;i++)dust.push(mk('circle',{cx:80+((i*7)%22),cy:170+((i*13)%80),r:1.8+((i*3)%3)*.6},fg));
 mk('text',{x:91,y:290,'text-anchor':'middle','class':'side',style:'font-size:12px'},fg).textContent='filter';
 mk('circle',{cx:220,cy:210,r:40,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<5;i++)mk('path',{d:'M220,210 q12,-15 3,-36 q-12,8 -3,36',fill:'var(--mut)',transform:'rotate('+i*72+' 220 210)'},fan);
 var rpm=mk('text',{x:220,y:290,'text-anchor':'middle',style:'font:800 14px Manrope,sans-serif'},fg);
 /* duct out */
 mk('path',{d:'M310,190 H450 V230 H310',fill:'var(--card)',stroke:'var(--ink)','stroke-width':1.8},bg);
 var pin=mk('path',{d:'M20,210 H78',fill:'none'},fl),pout=mk('path',{d:'M310,210 H460',fill:'none'},fl);
 var di=[],dO=[];for(i=0;i<6;i++)di.push(mk('circle',{r:3},fl));for(i=0;i<10;i++)dO.push(mk('circle',{r:3.4},fl));
 var flowT=mk('text',{x:380,y:262,'text-anchor':'middle',style:'font:800 18px Manrope,sans-serif'},fg);
 mk('text',{x:380,y:180,'text-anchor':'middle','class':'side',style:'font-size:12.5px'},fg).textContent='supply to the room';
 /* chart */
 var CX=510,CW=400,CY=110,CH=270;function cx(x){return CX+CW*x}function cy(v){return CY+CH-CH*v}
 mk('rect',{x:CX,y:CY,width:CW,height:CH,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':1.5},bg);
 mk('text',{x:CX,y:CY-14,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},bg).textContent='From clean to clogged filter';
 mk('text',{x:CX+CW,y:CY+CH+20,'text-anchor':'end','class':'side',style:'font-size:12px'},bg).textContent='filter clogging →';
 var lF=mk('path',{fill:'none','stroke-width':3.5,'stroke-linecap':'round'},fg),lN=mk('path',{fill:'none','stroke-width':2.5,'stroke-dasharray':'6 5'},fg),lR=mk('path',{fill:'none','stroke-width':2.5},fg);
 var tF=mk('text',{style:'font:700 12.5px Manrope,sans-serif'},fg),tN=mk('text',{style:'font:700 12.5px Manrope,sans-serif'},fg),tR=mk('text',{style:'font:700 12.5px Manrope,sans-serif'},fg);
 tF.textContent='airflow';tN.textContent='without mode';tR.textContent='fan speed';var lgF=mk('path',{'stroke-width':3.5},fg),lgN=mk('path',{'stroke-width':2.5,'stroke-dasharray':'6 5'},fg),lgR=mk('path',{'stroke-width':2.5},fg);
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
  rpm.textContent=D>.05?'fan speed ↑':'normal fan speed';rpm.setAttribute('fill',D>.05?C.warm:C.mut);
  var ti=pin.getTotalLength(),to=pout.getTotalLength();
  for(k=0;k<di.length;k++){var s=(t*70+k*ti/di.length)%ti,q=pin.getPointAtLength(s);di[k].setAttribute('cx',q.x.toFixed(1));di[k].setAttribute('cy',q.y.toFixed(1));di[k].setAttribute('fill',C.mut)}
  for(k=0;k<dO.length;k++){var s2=(t*90+k*to/dO.length)%to,q2=pout.getPointAtLength(s2);dO[k].setAttribute('cx',q2.x.toFixed(1));dO[k].setAttribute('cy',q2.y.toFixed(1));dO[k].setAttribute('fill',C.cold)}
  flowT.textContent='7,500 m³/h';flowT.setAttribute('fill',C.cold);
  lF.setAttribute('d',path(fF,D||.001));lF.setAttribute('stroke',C.cold);
  lN.setAttribute('d',p===1?'':path(fN,D));lN.setAttribute('stroke',C.mut);
  lR.setAttribute('d',path(fR,D||.001));lR.setAttribute('stroke',C.warm);
  function lab(e,f,col,dy){e.setAttribute('x',(cx(Math.max(.02,D))+8>CX+CW-120?cx(D)-8:cx(Math.max(.02,D))+8).toFixed(1));e.setAttribute('text-anchor',cx(Math.max(.02,D))+8>CX+CW-120?'end':'start');e.setAttribute('y',(cy(f(D))+dy).toFixed(1));e.setAttribute('fill',col)}
  [[tF,lgF,C.cold,0],[tN,lgN,C.mut,1],[tR,lgR,C.warm,2]].forEach(function(a){var x=CX+16+a[3]*128;a[1].setAttribute('d','M'+x+','+(CY+CH-20)+' h22');a[1].setAttribute('stroke',a[2]);a[0].setAttribute('x',x+28);a[0].setAttribute('y',CY+CH-16);a[0].setAttribute('fill',a[2])});
  st.textContent=p===1?'filter clean':p===2?'resistance rises, fan speeds up':'airflow steady';st.setAttribute('fill',C.mut);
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
 mk('text',{x:X0,y:120,'class':'name',style:'font-size:18px'},bg).textContent='Noise level, dB(A)';
 mk('rect',{x:X0,y:Y,width:X1-X0,height:14,rx:7,fill:'var(--track)'},bg);
 var bar=mk('rect',{x:X0,y:Y,height:14,rx:7},fg);
 var big=mk('text',{x:X0,y:178,style:'font:800 40px Manrope,sans-serif'},fg);
 [[20,'20'],[30,'30'],[40,'40'],[50,'50'],[60,'60']].forEach(function(q){mk('text',{x:X(q[0]),y:Y+34,'text-anchor':'middle','class':'side',style:'font-size:12px'},bg).textContent=q[1]});
 var REF=[[30,'whisper'],[40,'quiet library'],[60,'conversation']],refs=[];
 REF.forEach(function(r,k){var y=300+k*34;mk('path',{d:'M'+X(r[0])+','+(Y+18)+' V'+(y-12),stroke:'var(--line)','stroke-width':1.2,'stroke-dasharray':'3 3'},bg);
  var t=mk('text',{x:r[0]>50?X(r[0])-6:X(r[0])+6,y:y,'text-anchor':r[0]>50?'end':'start','class':'side',style:'font-size:13px'},bg);t.textContent='~'+r[0]+' dB, '+r[1];refs.push(t)});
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
  big.textContent=(Math.round(L*2)/2).toString().replace('.',',')+' dB(A)';big.setAttribute('fill',c);
  meco.setAttribute('d','M'+X(19.5)+','+(Y-4)+' v22');meco.setAttribute('stroke',C.cold);teco.setAttribute('x',X(19.5));teco.setAttribute('fill',C.cold);teco.setAttribute('opacity',p===3?1:0);meco.setAttribute('opacity',p===3?1:0);
  refs.forEach(function(r){r.setAttribute('fill',C.mut)});
  st.textContent=p===1?'day, normal speed':p===2?'fan at minimum':'quieter than a whisper';st.setAttribute('fill',C.mut);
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
 mk('text',{x:CX,y:CY-14,style:'font:700 15px Manrope,sans-serif',fill:'var(--ink)'},bg).textContent='Compressor frequency at night';
 ['22:00','00:00','02:00','04:00','06:00'].forEach(function(h,k){mk('text',{x:cx(k/4),y:CY+CH+20,'text-anchor':k===0?'start':k===4?'end':'middle','class':'side',style:'font-size:12px'},bg).textContent=h});
 function fN(x){return .85-.15*Math.min(1,x*3)+.04*Math.sin(x*40)}
 function fE(x){return x<.12?.85-4*x:Math.max(.18,.37-.3*x)+.015*Math.sin(x*30)}
 var aN=mk('path',{opacity:.18},fg),lN=mk('path',{fill:'none','stroke-width':3},fg),aE=mk('path',{opacity:.28},fg),lE=mk('path',{fill:'none','stroke-width':3.5},fg);
 var dot=mk('circle',{r:6},fg);
 var tN=mk('text',{x:cx(.98),y:cy(.74),'text-anchor':'end',style:'font:700 13px Manrope,sans-serif'},fg);tN.textContent='normal mode';
 var tE=mk('text',{x:cx(.98),y:cy(.12)+18,'text-anchor':'end',style:'font:700 13px Manrope,sans-serif'},fg);tE.textContent='ECO';
 /* energy bars */
 var BX=660,BW=90,BY=130,BH=240;
 mk('text',{x:BX,y:BY-24,style:'font:700 15px Manrope,sans-serif',fill:'var(--ink)'},bg).textContent='Energy per night';
 function col(x,lab){mk('rect',{x:x,y:BY,width:BW,height:BH,rx:10,fill:'var(--track)'},bg);var b=mk('rect',{x:x,width:BW,rx:10},fg);
  mk('text',{x:x+BW/2,y:BY+BH+22,'text-anchor':'middle','class':'side',style:'font-size:13px'},bg).textContent=lab;
  var v=mk('text',{x:x+BW/2,'text-anchor':'middle',style:'font:800 17px Manrope,sans-serif'},fg);return{b:b,v:v}}
 var cN=col(BX,'normal'),cE=col(BX+130,'ECO at night');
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
  st.textContent=p===1?'compressor runs with a margin':p===2?'inverter holds the required capacity':'energy savings up to 71 %';st.setAttribute('fill',C.mut);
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
 var A=coil(70,'standard fins'),B=coil(560,'Golden Fin');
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
  A.ok.textContent=p===1?'':'corrosion, heat transfer drops';A.ok.setAttribute('fill',C.hot);A.ok.setAttribute('opacity',cor>.15?1:0);
  B.ok.textContent='coating protects ✓';B.ok.setAttribute('fill',C.ok);B.ok.setAttribute('opacity',p>=2?1:0);
  st.textContent=p===1?'moisture and salts on the fins':p===2?'unprotected aluminium corrodes':'Golden Fin keeps the fins clean';st.setAttribute('fill',C.mut);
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
 mk('text',{x:X0,y:120,'class':'name',style:'font-size:18px'},bg).textContent='Noise level, dB(A)';
 mk('rect',{x:X0,y:Y,width:X1-X0,height:14,rx:7,fill:'var(--track)'},bg);
 var bar=mk('rect',{x:X0,y:Y,height:14,rx:7},fg);
 var big=mk('text',{x:X0,y:178,style:'font:800 40px Manrope,sans-serif'},fg);
 [[20,'20'],[30,'30'],[40,'40'],[50,'50'],[60,'60']].forEach(function(q){mk('text',{x:X(q[0]),y:Y+34,'text-anchor':'middle','class':'side',style:'font-size:12px'},bg).textContent=q[1]});
 var REF=[[30,'whisper'],[40,'quiet library'],[60,'conversation']],refs=[];
 REF.forEach(function(r,k){var y=300+k*34;mk('path',{d:'M'+X(r[0])+','+(Y+18)+' V'+(y-12),stroke:'var(--line)','stroke-width':1.2,'stroke-dasharray':'3 3'},bg);
  var t=mk('text',{x:r[0]>50?X(r[0])-6:X(r[0])+6,y:y,'text-anchor':r[0]>50?'end':'start','class':'side',style:'font-size:13px'},bg);t.textContent='~'+r[0]+' dB, '+r[1];refs.push(t)});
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
  big.textContent=(Math.round(L*2)/2).toString().replace('.',',')+' dB(A)';big.setAttribute('fill',c);
  meco.setAttribute('d','M'+X(20)+','+(Y-4)+' v22');meco.setAttribute('stroke',C.cold);teco.setAttribute('x',X(20));teco.setAttribute('fill',C.cold);teco.setAttribute('opacity',p===3?1:0);meco.setAttribute('opacity',p===3?1:0);
  refs.forEach(function(r){r.setAttribute('fill',C.mut)});
  st.textContent=p===1?'day, normal speed':p===2?'fan at minimum':'quieter than a whisper';st.setAttribute('fill',C.mut);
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
 mk('text',{x:95,y:138,'class':'name','text-anchor':'middle'},fg).textContent='Controller';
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
 mk('text',{x:GL,y:gy+10,'class':'side',style:'font-size:13px'},fg).textContent='building load';
 mk('rect',{x:GB,y:gy,width:GW,height:10,rx:5,fill:'var(--track)'},fg);var lb=mk('rect',{x:GB,y:gy,height:10,rx:5},fg);
 var fy=gy+30,FM=110;function FX(f){return GB+GW*f/FM}
 mk('text',{x:GL,y:fy+10,'class':'side',style:'font-size:13px'},fg).textContent='compressor frequency';
 mk('rect',{x:GB,y:fy,width:GW,height:10,rx:5,fill:'var(--track)'},fg);var fb=mk('rect',{x:GB,y:fy,height:10,rx:5},fg);
 var th=[[40,'40 Hz: −1 chiller','cold'],[50,'50 Hz: +1 chiller','hot']].map(function(a){mk('line',{x1:FX(a[0]),x2:FX(a[0]),y1:fy-5,y2:fy+15,stroke:'var(--'+a[2]+')','stroke-width':2.5},fg);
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
   m.ct.textContent=a>.5?Math.round(f)+' Hz':found?'standby':'';
   var w=-1,px=215+(m.x-215)*Math.max(0,Math.min(1,w));
   m.pulse.setAttribute('cx',px.toFixed(1));m.pulse.setAttribute('fill',C.brand);m.pulse.setAttribute('opacity',w>0&&w<1?1:0)});
  scr.textContent=N;scr.setAttribute('fill',C.brand);scr2.textContent='running';scr2.setAttribute('fill',C.mut);
  lb.setAttribute('width',(GW*D/1760).toFixed(1));lb.setAttribute('fill',mix(hex(C.cold),hex(C.hot),D/1760));
  fb.setAttribute('width',(GW*Math.min(f,FM)/FM).toFixed(1));fb.setAttribute('fill',f>=50?C.hot:f<=40?C.cold:C.warm);
  fv.setAttribute('x',FX(Math.min(f,FM)).toFixed(1));fv.setAttribute('text-anchor',f>100?'end':'middle');fv.textContent=N?Math.round(f)+' Hz':'';fv.setAttribute('fill',C.ink);
  var ev=S.ev&&t-S.ev[2]<1.6?S.ev:null;
  st.textContent=ev?(ev[0]==='on'?'50 Hz: starting unit no. '+ev[1]:'40 Hz: stopping unit no. '+ev[1]):N+' × '+Math.round(f)+' Hz'+(Math.round(f)>=110?', maximum':N===16&&f>50&&p===2?', frequency rises to 110 Hz':', same frequency');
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
  if(p===1){s1.textContent='—';s2.textContent='not connected'}
  else if(p===2){s1.textContent=polled+' / 16';s2.textContent='controllers online'}
  else{s1.textContent=wave>1?'7 °C ✓':'256';s2.textContent=wave<0?'units in the system':wave>1?'setpoint accepted by all':'command: water 7 °C'}
  s1.setAttribute('fill',p===1?C.mut:C.brand);s2.setAttribute('fill',C.mut);
  st.textContent=p===1?'1 controller runs a group of 16 chillers':p===2?'BMS polls controller no. '+(cur+1)+', reply: status of 16 units':wave<0?'16 controllers × 16 units = 256':wave>1?'all 256 units received the command':'command goes out to all groups';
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
 T_(24,62,'outside');
 mk('rect',{x:196,y:40,width:600,height:580,rx:14,fill:'none',stroke:'var(--mut)','stroke-width':1.5,'stroke-dasharray':'7 6'},bg);
 mk('text',{x:212,y:66,'class':'name'},bg).textContent='AquaLink';
 /* ODU */
 mk('rect',{x:24,y:250,width:130,height:220,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 T_(89,242,'monobloc','middle',1);
 mk('circle',{cx:89,cy:360,r:40,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M89,360 q13,-17 2,-36 q-13,9 -2,36',fill:'var(--mut)',transform:'rotate('+i*120+' 89 360)'},fan);
 T_(89,490,'antifreeze','middle');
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
 T_(320,482,'heat exchanger','middle');
 var hxp=[],hxs=[];for(i=0;i<5;i++){hxp.push(mk('circle',{r:3},fg));hxs.push(mk('circle',{r:3},fg))}
 function pump(x,y,lab,lx,ly){var c=mk('circle',{cx:x,cy:y,r:17,fill:'var(--card)','stroke-width':2.5},fg),g=mk('g',{},fg);for(var q=0;q<5;q++)mk('path',{d:'M'+x+','+y+' q6,-5 5,-13',fill:'none',stroke:'var(--cold)','stroke-width':2.5,'stroke-linecap':'round',transform:'rotate('+q*72+' '+x+' '+y+')'},g);T_(lx||x,ly||y-24,lab,lx?null:'middle',1);return{c:c,g:g,x:x,y:y,a:0}}
 var pI=pump(400,280,'pump I'),pO=pump(705,220,'pump O'),pC=pump(765,360,'pump C');
 /* SV1 */
 var sv=mk('path',{d:'M458,268 l24,24 v-24 l-24,24 z','stroke-width':2},fg);T_(488,306,'SV1',null,1);
 /* make-up water from below */
 var mw=mk('path',{d:'M424,600 l12,0 l-6,-10 z','stroke-width':1.5},fg);T_(418,604,'mains water (make-up)','end');
 /* buffer, 3 pipes on top */
 var buf=mk('rect',{x:560,y:540,width:200,height:70,rx:14,fill:'var(--card)','stroke-width':2},fg);var bl=mk('rect',{x:562,y:572,width:196,height:36,rx:12},fg);T_(660,563,'buffer 50 L','middle',1);
 /* safety group */
 mk('path',{d:'M480,440 V490 H566',fill:'none',stroke:'var(--pipe)','stroke-width':3},fg);
 var sfv=mk('path',{d:'M496,482 h12 v16 h-12 z','stroke-width':1.5},fg);T_(502,518,'3 bar','middle');
 var av=mk('rect',{x:522,y:483,width:16,height:14,rx:3,fill:'var(--card)','stroke-width':2},fg);
 mk('circle',{cx:558,cy:490,r:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 /* mixing valve zone 2 */
 var mv=mk('path',{d:'M708,348 l24,24 v-24 l-24,24 z','stroke-width':2},fg);T_(728,430,'mixer');
 /* DHW tank */
 mk('rect',{x:830,y:50,width:120,height:140,rx:20,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},bg);
 var dhw=mk('rect',{x:833,y:53,width:114,height:134,rx:18},bg);T_(890,70,'DHW tank','middle',1);
 /* radiators zone 1 */
 var rad=[];[900,960,1020].forEach(function(x){var g=mk('g',{},fg);for(var q=0;q<4;q++)mk('rect',{x:x-20+q*10,y:228,width:8,height:64,rx:3,fill:'var(--card)','stroke-width':1.6},g);rad.push(g)});
 T_(1075,328,'zone 1: radiators (heating / cooling)','end',1);
 var fh=mk('path',{d:'M900,380 '+Array.apply(null,{length:6}).map(function(_,k){return 'h18 v'+(k%2?-80:80)}).join(' '),fill:'none','stroke-width':3},fg);
 T_(1075,505,'zone 2: underfloor heating (heating only)','end',1);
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
  st.textContent=p===1?'heating: SV1 → zone 1 and buffer, zone 2 via mixer':p===2?'DHW: SV1 → tank coil, zones fed from the buffer':'cooling: zone 1 only';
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
 [['Discharge temperature',206],['Compressor speed',260],['Heat to heating',314]].forEach(function(r){
  var t=mk('text',{'class':'side',x:BX,y:r[1]-10},bg);t.textContent=r[0];
  mk('rect',{x:BX,y:r[1],width:BW,height:12,rx:6,fill:'var(--track)'},bg);
  var b=mk('rect',{x:BX,y:r[1],width:10,height:12,rx:6},bg),v=mk('text',{'class':'side',x:BX+BW,y:r[1]-10,'text-anchor':'end',style:'font-weight:700'},bg);bars.push({b:b,v:v})});
 lim=mk('path',{d:'M'+(BX+BW*.86)+',198 V224',stroke:'var(--hot)','stroke-width':3,'stroke-dasharray':'4 3'},bg);
 var limT=mk('text',{'class':'side',x:BX+BW*.86,y:236,'text-anchor':'middle',style:'font-size:11px'},bg);limT.textContent='limit';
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
  injl.textContent=inj>.5?'liquid into compressor':'injection closed';
  var tdC=td>.83?C.hot:mix(hex(C.warm),hex(C.hot),Math.max(0,(td-.6)/.25));
  bars[0].b.setAttribute('width',(BW*td).toFixed(1));bars[0].b.setAttribute('fill',tdC);bars[0].v.textContent=td>.83?'at limit':'normal';bars[0].v.setAttribute('fill',td>.83?C.hot:C.ok);
  bars[1].b.setAttribute('width',(BW*fr).toFixed(1));bars[1].b.setAttribute('fill',C.brand);bars[1].v.textContent=fr>.85?'high':'reduced';bars[1].v.setAttribute('fill',fr>.85?C.ok:C.warm);
  bars[2].b.setAttribute('width',(BW*fr).toFixed(1));bars[2].b.setAttribute('fill',C.warm);bars[2].v.textContent=fr>.85?'full':'less';bars[2].v.setAttribute('fill',fr>.85?C.ok:C.warm);
  var b=pop.querySelector('.astp[aria-pressed="true"]');if(b)b.style.setProperty('--p',Math.min(1,stT/STAGE).toFixed(3))}
 setStep(1);
 return{tick:function(dt){tt+=dt;stT+=dt;ang+=dt*(120+300*fr);upd(dt);if(stT>=STAGE)setStep(step%3+1);render()},render:render}
});
var W7m=document.getElementById('pop-wt75m')?lazy(function(){return WtEng({id:'wt75m',pre:'w9-',max:75,note:'+75 °C even at −15 °C outside'})}):null;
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
 mk('text',{x:368,y:364,'class':'side','text-anchor':'middle',style:'font-size:13px;font-weight:700'},sc).textContent='ODU';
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
 mk('text',{x:X0,y:96,'class':'name',style:'font-size:18px'},sl).textContent='Outdoor temperature';
 var mline=mk('line',{y1:120,y2:300,'stroke-width':2.5,opacity:.6},sl);
 function band(y,a,b,col,lab,rng){mk('rect',{x:X0,y:y,width:X1-X0,height:26,rx:13,fill:'var(--track)'},sl);
  var r=mk('rect',{x:X(a),y:y,width:X(b)-X(a),height:26,rx:13,fill:col},sl);
  mk('text',{x:X0,y:y-8,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},sl).textContent=lab;
  mk('text',{x:X1,y:y-8,'class':'side','text-anchor':'end',style:'font-size:14px'},sl).textContent=rng;return r}
 var bH=band(150,-20,24,'var(--warm)','Heating','−20…+24 °C'),bC=band(230,-15,50,'var(--cold)','Cooling','−15…+50 °C');
 [-20,-15,0,24,50].forEach(function(T){mk('line',{x1:X(T),x2:X(T),y1:266,y2:276,stroke:'var(--mut)','stroke-width':1.5},sl);
  mk('text',{x:X(T),y:294,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent=(T>0?'+':T<0?'−':'')+Math.abs(T)});
 var both=mk('rect',{x:X(-15),y:310,width:X(24)-X(-15),height:6,rx:3},sl);
 mk('text',{x:(X(-15)+X(24))/2,y:336,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent='both modes';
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
  var heat=T<18;mr.setAttribute('fill',heat?C.warm:C.cold);mt.setAttribute('fill','#fff');mt.textContent=heat?'Heating on':'Cooling on';mr.setAttribute('width',heat?150:190);
  win.setAttribute('fill',mix(hex(C.box),hex(heat?C.warm:C.cold),.35));room.setAttribute('fill',C.ink);room.textContent=heat?'warm':'cool';
  for(j=0;j<snow.length;j++){var su=((t*.18+j*.071)%1),sx=50+((j*53)%380)+8*Math.sin(t*2+j);snow[j].setAttribute('cx',sx.toFixed(1));snow[j].setAttribute('cy',(76+su*300).toFixed(1));
   snow[j].setAttribute('opacity',T<0?Math.min(1,-T/12)*Math.min(1,(1-su)*4):0)}
  var so=T>20?Math.min(1,(T-20)/20):0;sun.setAttribute('fill',C.warm);sun.setAttribute('opacity',so);rays.setAttribute('stroke',C.warm);rays.setAttribute('opacity',so);rays.setAttribute('transform','rotate('+(t*20%360).toFixed(1)+' 390 120)');
  ang+=dt*500;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 368 310)');
  for(j=0;j<pd.length;j++){var pu=((t*.9+j/3)%1);pd[j].setAttribute('cx',(320-30*pu).toFixed(1));pd[j].setAttribute('fill',heat?C.hot:C.cold)}
  var mx=X(T);mline.setAttribute('x1',mx);mline.setAttribute('x2',mx);mline.setAttribute('stroke',c);mdot.setAttribute('cx',mx);mdot.setAttribute('cy',300);mdot.setAttribute('fill',c);
  mlab.setAttribute('x',Math.max(X0+30,Math.min(X1-30,mx)));mlab.textContent=fmt(T);mlab.setAttribute('fill',c);
  var hon=T>=-20.5&&T<=24.5,con=T>=-15.5&&T<=50.5;
  bH.setAttribute('opacity',hon?1:.35);bC.setAttribute('opacity',con?1:.35);both.setAttribute('fill',C.ok);both.setAttribute('opacity',hon&&con?1:.3);
  hOk.textContent='Heating: '+(hon?'available ✓':'out of range');hOk.setAttribute('fill',hon?C.ok:C.mut);
  cOk.textContent='Cooling: '+(con?'available ✓':'out of range');cOk.setAttribute('fill',con?C.ok:C.mut);
  st.textContent=p===1?'hard frost, heating on':p===3?'extreme heat, cooling on':'mid-season';st.setAttribute('fill',C.mut);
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
 mk('text',{x:368,y:364,'class':'side','text-anchor':'middle',style:'font-size:13px;font-weight:700'},sc).textContent='ODU';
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
 mk('text',{x:X0,y:96,'class':'name',style:'font-size:18px'},sl).textContent='Outdoor temperature';
 var mline=mk('line',{y1:120,y2:300,'stroke-width':2.5,opacity:.6},sl);
 function band(y,a,b,col,lab,rng){mk('rect',{x:X0,y:y,width:X1-X0,height:26,rx:13,fill:'var(--track)'},sl);
  var r=mk('rect',{x:X(a),y:y,width:X(b)-X(a),height:26,rx:13,fill:col},sl);
  mk('text',{x:X0,y:y-8,'class':'side',style:'font-size:14px;font-weight:700;fill:var(--ink)'},sl).textContent=lab;
  mk('text',{x:X1,y:y-8,'class':'side','text-anchor':'end',style:'font-size:14px'},sl).textContent=rng;return r}
 var bH=band(150,-15,24,'var(--warm)','Heating','−15…+24 °C'),bC=band(230,-15,50,'var(--cold)','Cooling','−15…+50 °C');
 [-15,0,24,50].forEach(function(T){mk('line',{x1:X(T),x2:X(T),y1:266,y2:276,stroke:'var(--mut)','stroke-width':1.5},sl);
  mk('text',{x:X(T),y:294,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent=(T>0?'+':T<0?'−':'')+Math.abs(T)});
 var both=mk('rect',{x:X(-15),y:310,width:X(24)-X(-15),height:6,rx:3},sl);
 mk('text',{x:(X(-15)+X(24))/2,y:336,'class':'side','text-anchor':'middle',style:'font-size:13px'},sl).textContent='both modes';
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
  var heat=T<18;mr.setAttribute('fill',heat?C.warm:C.cold);mt.setAttribute('fill','#fff');mt.textContent=heat?'Heating on':'Cooling on';mr.setAttribute('width',heat?150:190);
  win.setAttribute('fill',mix(hex(C.box),hex(heat?C.warm:C.cold),.35));room.setAttribute('fill',C.ink);room.textContent=heat?'warm':'cool';
  for(j=0;j<snow.length;j++){var su=((t*.18+j*.071)%1),sx=50+((j*53)%380)+8*Math.sin(t*2+j);snow[j].setAttribute('cx',sx.toFixed(1));snow[j].setAttribute('cy',(76+su*300).toFixed(1));
   snow[j].setAttribute('opacity',T<0?Math.min(1,-T/12)*Math.min(1,(1-su)*4):0)}
  var so=T>20?Math.min(1,(T-20)/20):0;sun.setAttribute('fill',C.warm);sun.setAttribute('opacity',so);rays.setAttribute('stroke',C.warm);rays.setAttribute('opacity',so);rays.setAttribute('transform','rotate('+(t*20%360).toFixed(1)+' 390 120)');
  ang+=dt*500;fan.setAttribute('transform','rotate('+(ang%360).toFixed(1)+' 368 310)');
  for(j=0;j<pd.length;j++){var pu=((t*.9+j/3)%1);pd[j].setAttribute('cx',(320-30*pu).toFixed(1));pd[j].setAttribute('fill',heat?C.hot:C.cold)}
  var mx=X(T);mline.setAttribute('x1',mx);mline.setAttribute('x2',mx);mline.setAttribute('stroke',c);mdot.setAttribute('cx',mx);mdot.setAttribute('cy',300);mdot.setAttribute('fill',c);
  mlab.setAttribute('x',Math.max(X0+30,Math.min(X1-30,mx)));mlab.textContent=fmt(T);mlab.setAttribute('fill',c);
  var hon=T>=-15.5&&T<=24.5,con=T>=-15.5&&T<=50.5;
  bH.setAttribute('opacity',hon?1:.35);bC.setAttribute('opacity',con?1:.35);both.setAttribute('fill',C.ok);both.setAttribute('opacity',hon&&con?1:.3);
  hOk.textContent='Heating: '+(hon?'available ✓':'out of range');hOk.setAttribute('fill',hon?C.ok:C.mut);
  cOk.textContent='Cooling: '+(con?'available ✓':'out of range');cOk.setAttribute('fill',con?C.ok:C.mut);
  st.textContent=p===1?'hard frost, heating on':p===3?'extreme heat, cooling on':'mid-season';st.setAttribute('fill',C.mut);
  for(j=0;j<steps.length;j++){var on=+steps[j].getAttribute('data-k')===p;steps[j].setAttribute('aria-pressed',on?'true':'false');steps[j].style.setProperty('--p',on?1:0)}}
 return{tick:function(dt){t+=dt;if(t>=TT){t=0;last=0}render()},render:render}
});
/* combination ratio */
var Ke=lazy(function(){
 var $=function(i){return document.getElementById(i)},pop=$('pop-cref'),steps=pop.querySelectorAll('.astp'),i,j;
 var bg=$('ke-bg'),pp=$('ke-pipes'),fl=$('ke-flow'),fg=$('ke-fg'),pn=$('ke-panel'),st=$('ke-stat'),tm=$('ke-time');
 /* ODU */
 mk('rect',{x:40,y:150,width:130,height:200,rx:10,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:105,y:116,'class':'name','text-anchor':'middle',style:'font-size:18px'},fg).textContent='EasyFit 25.2 kW';
 mk('text',{x:105,y:136,'class':'side','text-anchor':'middle',style:'font-size:13px'},fg).textContent='index 252';
 mk('circle',{cx:105,cy:205,r:36,fill:'none',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);for(i=0;i<3;i++)mk('path',{d:'M105,205 q12,-15 2,-33 q-12,8 -2,33',fill:'var(--mut)',transform:'rotate('+i*120+' 105 205)'},fan);
 mk('circle',{cx:105,cy:205,r:5,fill:'var(--card)',stroke:'var(--mut)','stroke-width':2},fg);
 mk('text',{x:52,y:290,'class':'side',style:'font-size:12px'},fg).textContent='capacity in use';
 mk('rect',{x:52,y:298,width:106,height:9,rx:4.5,fill:'var(--track)'},fg);var og=mk('rect',{x:52,y:298,height:9,rx:4.5},fg);
 var ov=mk('text',{x:105,y:332,'text-anchor':'middle',style:'font:800 16px Manrope,sans-serif'},fg);
 /* building 2 x 4 */
 var BX=250,BY=100,RW=100,RH=150,rooms=[];
 mk('path',{d:'M'+(BX-8)+','+BY+' H'+(BX+4*RW+8),stroke:'var(--mut)','stroke-width':4},bg);
 var IX=[45,45,36,45,36,45,36,36],CUM=[0];IX.forEach(function(v,q){CUM.push(CUM[q]+v)});var peaks=[.15,.3,.55,.8,.2,.45,.7,.9],names=['east','east','south','west','east','office','south','west'];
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
 mk('text',{x:PX,y:112,style:'font:700 14px Manrope,sans-serif',fill:'var(--ink)'},pn).textContent='Combination ratio';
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
 mk('text',{x:PX,y:CY-8,'class':'side',style:'font-size:12.5px'},pn).textContent='load over the day';
 function cy(v){return CY+CH-12-(CH-36)*v/2}
 var lInst=mk('path',{d:'M'+(PX+10)+','+cy(1.29)+' H'+(PX+PW-10),'stroke-width':1.5,'stroke-dasharray':'2 4',fill:'none'},pn);
 var lOdu=mk('path',{d:'M'+(PX+10)+','+cy(1)+' H'+(PX+PW-10),'stroke-width':1.5,'stroke-dasharray':'6 4',fill:'none'},pn);
 var tInst=mk('text',{x:PX+PW-12,y:cy(1.29)-4,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},pn);tInst.textContent='connected 129 %';
 var tOdu=mk('text',{x:PX+PW-12,y:cy(1)+15,'text-anchor':'end',style:'font:700 11px Manrope,sans-serif'},pn);tOdu.textContent='outdoor unit 100 %';
 var dem=mk('path',{fill:'none','stroke-width':3,'stroke-linecap':'round','stroke-linejoin':'round'},pn);
 /* panel: conditions */
 var conds=['50–130 % of capacity in total','up to 13 units (25.2 kW)','up to 36 units (61.5 kW)','no cascading'],CL=[];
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
  st.textContent=p===1?'connected '+n+' of 8 units, index '+CUM[n]+' of 252':p===2?'running: '+Math.round(Dm*100)+' % of outdoor unit capacity':'130 % limit';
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
 mk('text',{x:386,y:RY+26,'class':'side',style:'font-size:14px'},bg).textContent='plant room';
 /* louvres */
 function louvre(y1,y2){mk('rect',{x:WX-4,y:y1,width:8,height:y2-y1,fill:'var(--card)'},fg);for(var y=y1+4;y<y2;y+=8)mk('path',{d:'M'+(WX-6)+','+y+' l12,5',stroke:'var(--ink)','stroke-width':1.6},fg)}
 louvre(128,172);louvre(236,292);
 mk('text',{x:WX+14,y:120,'class':'side',style:'font-size:12.5px'},fg).textContent='exhaust';
 mk('text',{x:WX+14,y:312,'class':'side',style:'font-size:12.5px'},fg).textContent='intake';
 /* duct */
 mk('path',{d:'M548,212 V128 H'+(WX-4)+' V172 H612 V212',fill:'var(--card)',stroke:'var(--ink)','stroke-width':2,'stroke-linejoin':'round'},bg);
 mk('text',{x:640,y:122,'class':'side',style:'font-size:12.5px'},fg).textContent='duct';
 /* ODU */
 mk('rect',{x:520,y:212,width:120,height:FY-212,rx:8,fill:'var(--card)',stroke:'var(--line)','stroke-width':2},fg);
 var fan=mk('g',{},fg);mk('ellipse',{cx:580,cy:212,rx:30,ry:6,fill:'none',stroke:'var(--mut)','stroke-width':2},fan);
 var fb=mk('path',{d:'M550,212 H610','stroke-width':4,'stroke-linecap':'round'},fan);
 for(i=0;i<6;i++)mk('path',{d:'M'+(526+i*0)+','+(232+i*13)+' h8 M'+(626)+','+(232+i*13)+' h8',stroke:'var(--line)','stroke-width':2},fg);
 mk('text',{x:580,y:272,'class':'name','text-anchor':'middle',style:'font-size:15px'},fg).textContent='ODU EasyFit';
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
 var bP=bar(130,'Fan external static pressure'),bT=bar(250,'Temperature at the unit');
 var need=mk('path',{d:'M'+(PX+PW*60/80)+',134 v34','stroke-width':2,'stroke-dasharray':'3 3'},pn),needT=mk('text',{x:PX+PW*60/80,y:186,'text-anchor':'middle',style:'font:700 12px Manrope,sans-serif'},pn);
 needT.textContent='duct resistance, illustrative';
 [0,35,80].forEach(function(v){mk('text',{x:PX+PW*v/80,y:156+46,'text-anchor':v===0?'start':v===80?'end':'middle','class':'side',style:'font-size:11.5px'},pn).textContent=v+(v===80?' Pa':'')});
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
  warn.textContent=rec>.5?'warm air returns to the intake':'';warn.setAttribute('fill',C.hot);
  bP.b.setAttribute('width',(PW*P/80).toFixed(1));bP.b.setAttribute('fill',ok?C.ok:C.hot);bP.v.textContent=P+' Pa';bP.v.setAttribute('fill',ok?C.ok:C.hot);
  need.setAttribute('stroke',C.ink);needT.setAttribute('fill',C.mut);
  bT.b.setAttribute('width',(PW*Tm).toFixed(1));bT.b.setAttribute('fill',Tm>.45?tc(Tm):C.ok);bT.v.textContent=Tm>.7?'hot':Tm>.45?'warm':'normal';bT.v.setAttribute('fill',Tm>.45?tc(Tm):C.ok);
  st.textContent=p===1?'standard model: not enough pressure':p===2?'pressure '+P+' Pa':'air leaves through the façade';st.setAttribute('fill',p===1?C.hot:C.mut);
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
