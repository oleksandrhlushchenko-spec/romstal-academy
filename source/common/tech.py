"""Анімації технологій у вигляді «як в уроці 1»: схема, фото блоків і картки етапів знизу.

tech.slide(ключ, tag, h2, **параметри) додає слайд, а виклик TK (tk.js) для нього deck_lib.page() вставляє в кінець колоди.
Функція з назвою ключа повертає (картки етапів, підпис джерела, svg, js малювання, тривалість циклу с, кадр для PDF с).
Картка: (надпис зверху, назва, значення, колір, примітка).
"""
from look import I, IC, SIZE, T, dot, fins, pipe, pill, pump, svg, tx, valve

B, O, R, G, V = '#5cc8ff', '#f2a04e', '#ff6f59', '#5fd6a4', '#c79bea'
JS = []
UN = ('var p=c.p,u=c.u,t=c.t,D=c.D,$=c.$,Q=c.Q,L=c.L,X=c.X,C=c.C,BC=c.BC,W=c.W,F=c.F,O=c.O,S=c.S,A=c.A,P=c.P;')
IDU = ['v8cas', 'v8duct', 'v8wall']


def st(t, **k):
    """стиль першому <text>"""
    return t.replace('<text', '<text style="%s"' % ';'.join('%s:%s' % (a.replace('_', '-'), b) for a, b in k.items()), 1)


def dyn(x, y, id, cls='', a='start', **k):
    """текст, який міняє js: X(id, значення)"""
    return '<text x="%s" y="%s" class="%s" text-anchor="%s" data-t="%s" style="%s"></text>' % (x, y, cls, a, id, ';'.join('%s:%s' % (q.replace('_', '-'), b) for q, b in k.items()))


def bar(x, y, w, lab, id, col=B, val=''):
    """смуга показника: W(id, 0..1), значення X(id, ...)"""
    return (tx(x, y, lab) + (dyn(x + w, y, id, 'nm', 'end') if val else '')
            + '<rect x="%d" y="%d" width="%d" height="14" rx="7" fill="rgba(169,199,230,.18)"/><rect data-b="%s" x="%d" y="%d" width="%d" height="14" rx="7" fill="%s"/>' % (x, y + 12, w, id, x, y + 12, w, col))


def room(x, y, w, h, ex=''):
    return '<rect class="room" x="%s" y="%s" width="%s" height="%s" rx="18" %s/>' % (x, y, w, h, ex)


def air(x, y, id, n=9, w=122, cls=''):
    return '<g class="air %s" data-o="%s">%s</g>' % (cls, id, ''.join(
        '<circle cx="%.0f" cy="%d" r="3.4" style="animation-delay:-%.2fs"/>' % (x + w * ((j * .7549 + .3) % 1), y, (j * .5698 % 1) * 2.4) for j in range(n)))


def f(id, p, thin=0):
    """група труб, рухом керує F(id, швидкість), видимістю O(id, 0..1)"""
    return '<g data-f="%s"%s>%s</g>' % (id, ' class="thin"' if thin else '', p)


def t1(c):
    return T(*c) if isinstance(c, tuple) else c


def slide(key, tag, h, cards=None, src=None, lg=False, fn=None, **o):
    """lg — картки з довгим поясненням; fn — функція анімації, якщо вона лежить у папці уроку"""
    c0, s0, body, js, D, still = (fn or globals()[key])(**o)
    cards, src, id = cards or c0, src or s0, key + (str(len(JS)))
    cs = ''.join('<button type="button" class="tkb"><i></i><b>%s%s</b><u style="color:%s">%s</u>%s</button>' % (
        '<em>%s · </em>' % T(*a) if a else '', t1(b), c, t1(v), '<small>%s</small>' % t1(n) if n else '') for a, b, v, c, n in cards)
    JS.append("TK('%s',%d,%d,%s,function(c){%s%s});" % (id, D, len(cards), still, UN, js.strip()))
    return ('<section class="slide tkx" data-tk="%s"><div class="a"><span class="tag ">%s</span></div><h2 class="a">%s</h2>%s<div class="tks s%d%s a" style="grid-template-columns:repeat(%d,1fr)">%s</div>%s</section>'
            % (id, T(*tag), T(*h), svg(1700, 570, body, 'a'), len(cards), ' lg' if lg else '', len(cards), cs, '<p class="src a">%s</p>' % T(*src) if src else ''))


def inv(odu='v8pro'):
    b=IC(odu,135,196,270,250 if odu=='qnt-out' else 290)+tx(135,360,('Зовнішній блок','Outdoor unit'),'nm','middle')+bar(10,404,250,('частота компресорів','compressor frequency'),'fc')+bar(10,474,250,('оберти вентилятора','fan speed'),'ff')
    b+='<path d="M400 74 H1100" stroke="#a9c7e6" stroke-width="5" stroke-linecap="round"/><g data-g="sun"><circle r="24" fill="#f2a04e"/><circle r="35" fill="none" stroke="#f2a04e" stroke-width="4" stroke-dasharray="4 10"/></g>'
    p=''
    for i in range(4):
        x,y=410+(i%2)*346,86+(i//2)*244
        b+=room(x,y,334,232)+'<rect data-r="w%d" x="%d" y="%d" width="334" height="232" rx="18" fill="#f2a04e"/>'%(i,x,y)
        p+=f('p%d'%i,pipe('M%d %d H%d'%(350 if i%2==0 else x-80,y+70,x+90),'gas'))
    p=f('m',pipe('M270 278 H350 V156 M350 278 V400','gas'))+p
    b+=p+dot(350,278)
    for i in range(4):
        x,y=410+(i%2)*346,86+(i//2)*244
        b+=IC([IDU[0],IDU[2],IDU[1],IDU[2]][i],x+167,y+70,160,104)+air(x+106,y+122,'a%d'%i)+bar(x+24,y+188,286,('навантаження','load'),'l%d'%i,O)
    for y,t in[(20,('Температура в приміщенні','Room temperature')),(300,('Потужність зовнішнього блока','Outdoor unit capacity'))]:b+=room(1160,y,540,256)+tx(1184,y+38,t,'nm')
    b+='<path d="M1184 160 H1676 M1184 526 H1676" stroke="rgba(169,199,230,.3)" stroke-width="2"/><path data-p="to" class="ch off"/><path data-p="ti" class="ch"/><path data-p="co" class="ch off"/><path data-p="ci" class="ch"/>'
    b+=tx(1184,258,('— інвертор','— inverter')).replace('<text','<text style="fill:#5cc8ff"')+tx(1676,258,('- - звичайний on/off','- - conventional on/off'),'','end')+dyn(135,38,'time','big','middle')
    return ([(('Ранок','Morning'),('Мале навантаження','Low load'),('низька частота','low frequency'),B,''),(('День','Midday'),('Пік навантаження','Peak load'),('висока частота','high frequency'),R,''),(('Вечір','Evening'),('Спад','Decline'),('середня частота','medium frequency'),O,'')],('Умовна ілюстрація, без числових значень','Illustration only, no numeric values'),b,'''
var d=t/D,g=function(x,m,s){return Math.exp(-Math.pow((x-m)/s,2))},ld=function(i,x){return Math.min(1,.18+.5*g(x,i%2?.74:.28,.2)+.32*Math.sin(Math.PI*x)+(i<2?.06:0))},tot=function(x){return(ld(0,x)+ld(1,x)+ld(2,x)+ld(3,x))/4},h=8+12*d;
X('time',('0'+Math.floor(h)).slice(-2)+':'+('0'+Math.floor(h%1*6)*10).slice(-2));$('[data-g=sun]').setAttribute('transform','translate('+(400+700*d).toFixed(1)+' '+(46-20*Math.sin(Math.PI*d)).toFixed(1)+')');
for(var i=0;i<4;i++){var l=ld(i,d);W('l'+i,l);F('p'+i,.3+1.2*l);A('a'+i,.25+.75*l);$('[data-r=w'+i+']').setAttribute('opacity',(.03+.3*l).toFixed(3))}
var z=tot(d);F('m',.3+1.4*z);W('fc',z);W('ff',.25+.7*z);
P('ti',1184,492,d,function(x){return 160-14*Math.exp(-x*22)*Math.cos(x*60)});P('to',1184,492,d,function(x){return 160-38*Math.sin(x*62)});
P('ci',1184,492,d,function(x){return 526-150*tot(x)});P('co',1184,492,d,function(x){return Math.sin(x*62)>0?366:526},1)''',18, 8.4)


def evi(odu='v8pro', name=('ЗБ V8', 'V8 ODU'), heat=('тепло в приміщення', 'heat to the building'), into=('у приміщення', 'into the building'), low=('до −30 °C', 'down to −30 °C'), out=('обігрів надворі', 'outdoor, heating')):
    comp=lambda k,s:'<g class="kp" data-k="%d">%s</g>'%(k,s)
    num=lambda k,x,y:'<circle cx="%d" cy="%d" r="19" class="bd"/><text x="%d" y="%d" text-anchor="middle" class="bt">%d</text>'%(x,y,x,y+8,k)
    fins=lambda x0,x1,y0,y1,s=20:'<path d="%s" stroke="rgba(169,199,230,.5)" stroke-width="3"/>'%''.join('M%d %dV%d'%(x,y0,y1) for x in range(x0,x1,s))
    val=lambda x,y,c=O:'<path d="M%d %dl34 -18v36l34 -36v36z" transform="translate(-34 9)" fill="#0c2140" stroke="%s" stroke-width="4" stroke-linejoin="round"/>'%(x,y-9+0,c)
    valve=lambda x,y,v=0:'<g transform="translate(%d %d)%s"><path d="M-26 -17 L26 17 V-17 L-26 17 Z" fill="#0c2140" stroke="#f2a04e" stroke-width="4" stroke-linejoin="round"/><path d="M0 0 V-34 M-13 -34 H13" stroke="#f2a04e" stroke-width="5" stroke-linecap="round"/></g>'%(x,y,' rotate(90)' if v else '')
    b=f('a',pipe('M220 236 V80 H430','hot'))+f('a',pipe('M880 80 H1010 V200','liq'))+f('a',pipe('M1010 360 V480 H920','liq'))+f('a',pipe('M850 480 H760','gas'))+f('a',pipe('M400 480 H220 V364','gas'))
    b+=f('b',pipe('M1010 136 H1120 V160','liq'))+f('b','<g class="mid">'+pipe('M1120 186 V552 H100 V300 H156','gas')+'</g>')
    b+=comp(1,'<circle class="sh" cx="220" cy="300" r="64"/><g data-g="rot"><path d="M220 262 V338 M182 300 H258" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g>'+num(1,310,270)+tx(338,278,('Компресор','Compressor'),'nm'))+tx(204,224,('порт впорскування','injection port'),'','end')
    b+=comp(2,'<rect class="sh" x="430" y="30" width="450" height="100" rx="16"/>'+fins(450,870,44,116)+num(2,450,164)+tx(478,172,('Конденсатор','Condenser'),'nm'))+f('a','<path class="fl hot" d="M430 80 H880"/>')+tx(690,172,heat)
    b+=comp(3,'<rect class="sh" x="960" y="200" width="210" height="160" rx="16"/>'+'<path d="%s" stroke="rgba(169,199,230,.5)" stroke-width="3"/>'%''.join('M1030 %dH1100'%y for y in range(220,350,20))+num(3,730,286)+tx(758,294,('Економайзер','Economizer'),'nm'))+f('a','<path class="fl liq" d="M1010 200 V360"/>')+f('b','<path class="fl mid" d="M1120 200 V360"/>')
    b+=valve(1120,162,1)+tx(1170,150,('ЕРВ 2','EEV 2'),'nm')
    b+=comp(4,'<circle class="sh" cx="885" cy="480" r="46"/>'+num(4,866,402)+tx(894,410,('ЕРВ 1','EEV 1'),'nm'))+valve(885,482)
    b+=comp(5,'<rect class="sh" x="400" y="430" width="360" height="100" rx="16"/>'+fins(420,750,444,516)+num(5,420,402)+tx(448,410,('Випарник','Evaporator'),'nm'))+f('a','<path class="fl gas" d="M760 480 H400"/>')+tx(600,410,('повітря з вулиці','outdoor air'))
    b+=tx(1160,520,('пара в компресор','vapour to compressor'))+'<circle cx="670" cy="230" r="0"/>'
    b+=IC(odu,1505,130,300,250)+tx(1505,300,name,'nm','middle')
    for i,(c,t) in enumerate([(R,('високий тиск, гарячий газ','high pressure, hot gas')),(O,('рідина','liquid')),(V,('проміжний тиск','intermediate pressure')),(B,('низький тиск','low pressure'))]):b+='<circle cx="1362" cy="%d" r="8" fill="%s"/>'%(350+i*36,c)+tx(1384,357+i*36,t)
    return ([('',('Компресор','Compressor'),('2 входи','2 inlets'),R,('всмоктування + впорскування','suction + injection')),('',('Конденсатор','Condenser'),('більше тепла','more heat'),O,into),('',('ЕРВ 2 і економайзер','EEV 2 and economizer'),('проміжний тиск','intermediate pressure'),V,('пара йде в компресор','vapour goes to the compressor')),('',('ЕРВ 1','EEV 1'),('низький тиск','low pressure'),B,('після клапана','after the valve')),('',('Випарник','Evaporator'),low,B,out)],None,b,'''
F('a',1);F('b',.8);$('[data-g=rot]').setAttribute('transform','rotate('+(t*220%360).toFixed(1)+' 220 300)');Q('.kp').forEach(function(e){e.classList.toggle('on',+e.dataset.k===p+1)})''',30, 3)


def vs(odu='v8pro', n1=('до 19 датчиків', 'up to 19 sensors'), n1s=('у кожному ЗБ', 'in each ODU'), src=('До 19 датчиків у ЗБ і 4 у кожному ВБ', 'Up to 19 sensors in the ODU and 4 in each IDU')):
    b=f('a',pipe('M150 214 V80 H330','hot'))+f('a',pipe('M730 80 H930 V240','liq'))+f('a',pipe('M930 296 V480 H150 V342','gas'))
    b+='<rect x="330" y="26" width="400" height="108" rx="16" fill="#14294a" stroke="#a9c7e6" stroke-width="3"/>'+fins(350,42,370,76)+f('a','<path class="fl hot" d="M330 80 H730"/>')+tx(530,200,('теплообмінник','heat exchanger'),'nm','middle')
    b+='<circle cx="150" cy="278" r="64" fill="#14294a" stroke="#a9c7e6" stroke-width="3"/><g data-g="rot"><path d="M150 240 V316 M112 278 H188" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g>'+tx(232,286,('компресор','compressor'),'nm')+valve(930,268,v=True)+tx(880,276,('ЕРВ','EEV'),'nm','end')
    for i,(x,y,c) in enumerate([(150,178,'P'),(236,80,'T'),(530,134,'T'),(810,80,'T'),(930,176,'P'),(930,384,'T'),(700,480,'T'),(400,480,'T'),(150,404,'T')]):
        b+='<g class="sn1" data-k="%d"><circle cx="%d" cy="%d" r="25"/><text x="%d" y="%d" text-anchor="middle" class="nm">%s</text></g>'%(i,x,y,x,y+9,c)
    b+='<path data-g="x" d="M222 66 l28 28 M250 66 l-28 28" stroke="#ff6f59" stroke-width="7" stroke-linecap="round"/>'+dyn(236,36,'fl','nm','middle')+IC(odu,560,360,170,150)
    b+=room(1090,0,610,264)+tx(1120,44,('Цифрова модель контуру','Digital model of the circuit'),'nm')
    for i,t in enumerate([('модель: компресор','model: compressor'),('модель: теплообмінник','model: heat exchanger'),('модель: ЕРВ','model: EEV')]):b+='<rect class="ml" x="1120" y="%d" width="550" height="52" rx="14"/>'%(66+i*62)+tx(1146,100+i*62,t,'nm').replace('<text','<text style="font-size:22px"')
    b+=room(1090,290,610,270)+tx(1120,330,('Показання датчика T','Sensor T reading'),'nm')+'<path d="M1120 500 H1670" stroke="rgba(169,199,230,.3)" stroke-width="2"/><path data-p="ph" class="ch"/><path data-p="vr" class="ch" style="stroke:#c79bea;stroke-dasharray:12 9"/>'+st(tx(1120,540,('— фізичний','— physical')),fill=B)+st(tx(1300,540,('- - віртуальний','- - virtual')),fill=V)+dyn(540,556,'s','nm','middle')
    return ([('',('Норма','Normal'),n1,'#fff',n1s),('',('Відмова датчика','Sensor failure'),('відмова','failed'),R,''),('',('Віртуальний датчик','Virtual sensor'),('у реальному часі','in real time'),V,''),('',('Робота триває','Keeps running'),('1–7 діб','1–7 days'),G,('тривалість резервної роботи','backup operation duration'))],src,b,'''
F('a',1);$('[data-g=rot]').setAttribute('transform','rotate('+(t*220%360).toFixed(1)+' 150 278)');var bad=t>D*.28,vr=p>1;
Q('.sn1').forEach(function(e){var me=e.dataset.k==='1';e.setAttribute('class','sn1'+(me&&bad?(vr?' vr':' bad'):''));e.lastChild.style.opacity=me&&bad&&!vr?0:1});$('[data-g=x]').style.opacity=bad&&!vr?1:0;X('fl',bad?(vr?L('віртуальний','virtual'):L('відмова','failed')):'');C('fl',vr?'#c79bea':'#ff6f59');
Q('.ml').forEach(function(e){e.classList.toggle('on',vr)});
var d=t/D,y=function(x){return 430-30*Math.sin(x*26)-14*Math.sin(x*61)};P('ph',1120,550,Math.min(d,.28),y);P('vr',1120,550,vr?d:0,function(x){return y(Math.max(.5,x))},0,.5);
X('s',p===0?L('всі показання в нормі','all readings normal'):p===1?(bad?L('датчик не дає показань','sensor gives no reading'):''):p===2?L('значення розраховує модель','the model calculates the value'):L('резервна робота: доба ','backup operation: day ')+Math.min(7,1+Math.floor(u*7))+L(' з 7',' of 7'))''',20, 13.5)


def cref():
    IX=[45,45,36,45,36,45,36,36];nm=[('схід','east'),('схід','east'),('південь','south'),('захід','west'),('схід','east'),('офіс','office'),('південь','south'),('захід','west')]
    b=I('v8easy',30,40,h=300)+tx(135,386,('EasyFit 25,2 кВт','EasyFit 25.2 kW'),'nm','middle')+tx(135,416,('індекс 252','index 252'),'','middle')+bar(0,462,270,('потужність у роботі','capacity in use'),'cap',B,1).replace('y="462" text-anchor="end"','y="520" text-anchor="end"')
    p='';q=''
    for i in range(8):
        x,y=370+(i%4)*200,0+(i//4)*284
        b+=room(x,y,188,272);p+=f('p%d'%i,pipe('M%d %d H%d'%(320 if i%4==0 else x-110,y+74,x+60),'gas'));q+='<g data-g="r%d">'%i+IC(IDU[[0,1,2,1][i%4] if i<4 else [2,0,1,2][i%4]],x+94,y+74,130,84)+'</g>'+air(x+36,y+124,'a%d'%i,8,116)+tx(x+18,y+206,nm[i])+tx(x+170,y+206,str(IX[i]),'nm','end')+'<rect x="%d" y="%d" width="152" height="12" rx="6" fill="rgba(169,199,230,.18)"/><rect data-b="l%d" x="%d" y="%d" width="152" height="12" rx="6" fill="#f2a04e"/>'%(x+18,y+224,i,x+18,y+224)
    b+=f('m',pipe('M250 230 H320 V74 M320 230 V358','gas'))+p+q
    Z=lambda v:1220+480*v/200
    b+=tx(1220,30,('Коефіцієнт комбінації','Combination ratio'),'nm')+dyn(1220,96,'k','big','start',font_size='64px',fill=B)+dyn(1700,96,'s','','end')+'<rect x="1220" y="118" width="480" height="20" rx="10" fill="rgba(169,199,230,.14)"/><rect x="%.0f" y="118" width="%.0f" height="20" fill="rgba(95,214,164,.4)"/><rect data-b="k" x="1220" y="118" width="480" height="20" rx="10" fill="%s"/>'%(Z(50),Z(130)-Z(50),B)+''.join(tx('%.0f'%Z(v),166,str(v)+(' %' if v==200 else ''),'','start' if v==0 else 'end' if v==200 else 'middle') for v in(0,50,100,130,200))
    b+=tx(1220,214,('навантаження за день','load over the day'))+dyn(1700,214,'time','nm','end')+room(1220,228,480,190)
    cy=lambda v:408-120*v
    b+='<path d="M1236 %.0f H1684" stroke="#f2a04e" stroke-width="2.5" stroke-dasharray="4 7"/><path d="M1236 %.0f H1684" stroke="#fff" stroke-width="2" stroke-dasharray="9 7"/>'%(cy(1.29),cy(1))+tx(1684,'%.0f'%(cy(1.29)-6),('під’єднано 129 %','connected 129 %'),'','end').replace('<text','<text style="font-size:17px"')+tx(1684,'%.0f'%(cy(1)+20),('зовнішній блок 100 %','outdoor unit 100 %'),'','end').replace('<text','<text style="font-size:17px"')+'<path data-p="dl" class="ch"/>'
    for i,t in enumerate([('сумарно 50–130 % потужності','50–130 % of capacity in total'),('до 13 блоків (25,2 кВт)','up to 13 units (25.2 kW)'),('до 36 блоків (61,5 кВт)','up to 36 units (61.5 kW)'),('без каскадування','no cascading')]):b+='<g class="ck" data-k="%d"><circle cx="1234" cy="%d" r="13" fill="#5fd6a4"/><path d="M1228 %d l5 6 l9 -11" fill="none" stroke="#0b1f3a" stroke-width="4"/>'%(i,446+i*36,446+i*36)+tx(1260,453+i*36,t)+'</g>'
    return ([('',('Підключення','Connecting units'),'50 → 130 %',B,''),('',('Не всі одночасно','Not all at once'),('до 100 % у роботі','up to 100 % running'),O,''),('',('Межі','Limits'),('до 130 %','up to 130 %'),R,'')],('Умовна ілюстрація, дані каталогу V8 EasyFit','Illustrative, V8 EasyFit catalogue data'),b,'''
var IX=[45,45,36,45,36,45,36,36],PK=[.2,.24,.5,.8,.22,.45,.52,.78],g=function(i,x){return .12+.7*Math.exp(-Math.pow((x-PK[i])/.16,2))},dem=function(x){var s=0;IX.forEach(function(v,i){s+=v*g(i,x)});return s/252},n=p===0?Math.min(8,1+Math.floor(u*8.8)):8,c=0,d=p===1?u:p===2?.5:.2,r,Dm=0;
for(var i=0;i<8;i++){var on=i<n,l=on?g(i,d):0;if(on)c+=IX[i];Dm+=IX[i]*l/252;W('l'+i,l);A('a'+i,on?.3+.7*l:0);O('p'+i,on?1:.12);F('p'+i,.3+l);$('[data-g=r'+i+']').setAttribute('opacity',on?1:.2)}
r=Math.round(c/2.52);F('m',.3+Dm);W('k',r/200);X('k',r+' %');W('cap',Math.min(1,Dm));X('cap',Math.round(Dm*100)+' %');X('s',p===0?L('індекс ','index ')+c+L(' з 252',' of 252'):p===2?L('межа 130 %','130 % limit'):'');
var h=8+12*d;X('time',p===1?('0'+Math.floor(h)).slice(-2)+':'+('0'+Math.floor(h%1*6)*10).slice(-2):'');P('dl',1236,448,p===0?0:p===1?u:1,function(x){return 408-120*dem(x)});Q('.ck').forEach(function(e){e.setAttribute('opacity',p===2&&u*8>+e.dataset.k*1.2?1:.5)})''',18, 8.5)


def qp():
    ND=[60,120,180,250,320,390];gx=[560+i*210 for i in range(6)]
    b='<path d="M0 6 H1700" stroke="#a9c7e6" stroke-width="8" stroke-linecap="round"/><path d="M330 60 H1690 V140 H330 Z" fill="rgba(169,199,230,.1)" stroke="#a9c7e6" stroke-width="4" stroke-linejoin="round"/>'+f('d','<path class="fl gas" d="M330 100 H1680"/>')+I('qnt-duct',0,30,w=350)+tx(170,240,('канальний блок','ducted unit'),'nm','middle')
    for i,x in enumerate(gx):
        b+='<path d="M%d 142 V172 M%d 142 V172" stroke="#a9c7e6" stroke-width="4"/><rect x="%d" y="172" width="96" height="14" rx="5" fill="#fff"/>'%(x-24,x+24,x-48)+air(x-44,194,'a%d'%i,9,88)
        b+=tx(x,392,('~%d Па'%ND[i],'~%d Pa'%ND[i]),'nm','middle')+'<rect x="%d" y="408" width="96" height="112" rx="14" fill="rgba(169,199,230,.12)" stroke="rgba(169,199,230,.35)"/><rect data-v="g%d" x="%d" y="408" width="96" height="112" rx="14"/>'%(x-48,i,x-48)+dyn(x,552,'g%d'%i,'nm','middle')
    b+=tx(0,440,('потрібний тиск','required pressure'))+tx(0,468,('до решітки, умовно','to grille, indicative'))+dyn(0,556,'n','nm')
    b+=tx(512,290,('Статичний тиск блока','Unit static pressure'),'nm')+dyn(1658,290,'pv','big','end')+'<rect x="512" y="304" width="1146" height="20" rx="10" fill="rgba(169,199,230,.14)"/><rect x="1085" y="304" width="286" height="20" fill="rgba(95,214,164,.4)"/><rect data-b="pp" x="512" y="304" width="1146" height="20" rx="10" fill="%s"/>'%O+''.join(tx('%.0f'%(512+1146*v/400),350,(str(v)+(' Па' if v==400 else ''),str(v)+(' Pa' if v==400 else '')),'','start' if v==0 else 'end' if v==400 else 'middle') for v in(0,100,200,300,400))
    return ([('',('Звичайний тиск','Ordinary pressure'),('~100 Па','~100 Pa'),B,''),('',('Номінал','Nominal'),('200–300 Па','200–300 Pa'),O,''),('',('До 400 Па','Up to 400 Pa'),('0–400 Па','0–400 Pa'),R,('діапазон налаштування','setting range'))],('Умовна ілюстрація, опір мережі умовний; тиск з каталогу Quantum','Simplified illustration, pressure per Quantum catalogue'),b,'''
var e=Math.min(1,u*1.6),Pa=p===0?100:p===1?(u<.3?100+100*u/.3:200+100*Math.min(1,(u-.3)/.5)):300+100*e,N=[60,120,180,250,320,390],m=N.filter(function(v){return Pa>=v}).length;X('n',L('повітря доходить до '+m+' з 6 решіток','air reaches '+m+' of 6 grilles'));X('pv',Math.round(Pa)+L(' Па',' Pa'));W('pp',Pa/400);F('d',.3+Pa/300);
N.forEach(function(v,i){var k=Math.min(1,Pa/v),on=Pa>=v,r=$('[data-v=g'+i+']');A('a'+i,on?1:.12*k);r.setAttribute('height',(112*k).toFixed(1));r.setAttribute('y',(520-112*k).toFixed(1));r.setAttribute('fill',on?'#3fae86':'#54708f');X('g'+i,on?'✓':L('мало','low'));C('g'+i,on?'#5fd6a4':'#a9c7e6')})''',18, 9.4)


def qf():
    b='<path d="M560 170 H900 V310 H560 Z" fill="rgba(169,199,230,.1)" stroke="#a9c7e6" stroke-width="4"/>'+f('in','<path class="fl gas" d="M0 210 H140"/><path class="fl gas" d="M0 270 H140"/>')+f('ou','<path class="fl gas" d="M560 206 H930"/><path class="fl gas" d="M560 240 H930"/><path class="fl gas" d="M560 274 H930"/>')
    b+='<rect x="86" y="140" width="52" height="210" rx="8" fill="#e8f1fa"/>'+''.join('<path d="M92 %d l40 14" stroke="#9fb3c8" stroke-width="4"/>'%y for y in range(152,336,22))+'<g data-g="dust">%s</g>'%''.join('<circle cx="%d" cy="%d" r="%d" fill="#7a5a3a"/>'%(90+(i*37)%44,148+(i*61)%194,4+i%4) for i in range(60))
    b+=I('qnt-duct',150,120,w=430)+tx(360,86,('канальний блок Quantum','Quantum ducted unit'),'nm','middle')+tx(112,386,('фільтр','filter'),'nm','middle')+tx(740,150,('подача в приміщення','supply to the room'),'','middle')+dyn(740,360,'q','big','middle',fill=B)
    b+=bar(200,430,560,('витрата','airflow'),'fw',B)+bar(200,500,560,('оберти вентилятора','fan speed'),'rp',O)+dyn(760,500,'rp','nm','end')
    b+=tx(1010,40,('Від чистого до забитого фільтра','From clean to clogged filter'),'nm')+room(1010,60,690,440)+tx(1690,532,('забруднення фільтра →','filter clogging →'),'','end')+'<path data-p="n" class="ch off"/><path data-p="r" class="ch" style="stroke:#f2a04e"/><path data-p="f" class="ch"/>'
    b+=st(tx(1040,476,('— витрата','— airflow')),fill=B)+tx(1230,476,('- - без режиму','- - without mode'))+st(tx(1480,476,('— оберти','— fan speed')),fill=O)
    return ([('',('Чистий фільтр','Clean filter'),('7 500 м³/год','7,500 m³/h'),B,''),('',('Фільтр забивається','Filter clogging'),('опір росте','resistance rises'),O,''),('',('Витрата стабільна','Airflow stays steady'),('7 500 м³/год','7,500 m³/h'),B,('без падіння подачі','no drop in supply'))],('Умовна ілюстрація, витрата для моделі 40 кВт з каталогу Quantum','Simplified illustration, 40 kW model airflow'),b,'''
var k=p===0?u*.12:p===1?.12+.6*u:.72+.28*u;F('in',.9);F('ou',.9);$('[data-g=dust]').childNodes.forEach(function(c,i){c.setAttribute('opacity',i/60<k?.95:0)});
X('q',L('7 500 м³/год','7,500 m³/h'));W('fw',.8);W('rp',.55+.4*k);X('rp',k>.12?L('ростуть ↑','rising ↑'):L('звичайні','normal'));
P('f',1040,630,k,function(){return 170});P('n',1040,630,k,function(x){return 170+210*x*x*.9+40*x});P('r',1040,630,k,function(x){return 400-150*x})''',18, 14.5)


def scene(im, id, w=700):
    """будинок з погодою: снігом керує js"""
    W, H = SIZE[im]
    k = max(w / W, 560 / H)
    return ('<defs><clipPath id="%s"><rect width="%d" height="560" rx="22"/></clipPath></defs><g clip-path="url(#%s)"><use href="#i-%s" transform="translate(%.0f 0) scale(%.4f)"/>'
            '<rect width="%d" height="560" fill="#0b1f3a" opacity=".35"/><rect data-r="tint" width="%d" height="560" opacity=".3"/><g data-g="snow">%s</g></g>' % (
                id, w, id, im, (w - W * k) / 2, k, w, w, ''.join('<circle class="sn" cx="%d" cy="-10" r="%.1f" style="animation-delay:-%.2fs"/>' % ((i * 97) % w, 3 + (i % 3), (i * .618 % 1) * 6) for i in range(34))))


HEAT, COOL, DHW = (('Обігрів', 'Heating'), O, 'доступний ✓'), (('Охолодження', 'Cooling'), B, 'доступне ✓'), (('Гаряча вода', 'Hot water'), R, 'доступна ✓')
OPAL = (('Опалення', 'Heating'), O, 'доступне ✓')


def rng(modes, both, ticks, im='house1', odu='v8easy', name=('ЗБ V8', 'V8 ODU')):
    """робочий діапазон; modes: [((назва, колір, «доступний»), від, до)], both: (від, до, підпис)"""
    ax = lambda t: 850 + 850 * (t + 40) / 100
    fm = lambda v: ('+' if v > 0 else '−' if v < 0 else '') + ('%g' % abs(v)).replace('.', ',')
    lo, hi = min(m[1] for m in modes), max(m[2] for m in modes)
    n = len(modes)
    H, gap = (44, 90) if n < 3 else (40, 66)
    b = scene(im, 'c-rng') + '<g data-g="sun" transform="translate(590 90)"><circle r="40" fill="#f2a04e"/><circle r="58" fill="none" stroke="#f2a04e" stroke-width="6" stroke-dasharray="6 17"/></g>'
    b += IC(odu, 560, 420, 250, 230) + tx(560, 292, name, 'nm', 'middle') + dyn(36, 96, 'T', 'big', 'start', font_size='78px')
    b += '<rect data-r="pill" x="36" y="122" width="360" height="50" rx="25"/>' + dyn(216, 156, 'mode', 'nm', 'middle') + tx(850, 36, ('Температура надворі', 'Outdoor temperature'), 'nm')
    y = 140
    for (nm, col, ok), a, z in modes:
        r = '%s…%s °C' % (fm(a), fm(z))
        b += '<rect x="850" y="%d" width="850" height="%d" rx="%d" fill="rgba(169,199,230,.12)"/><rect x="%.0f" y="%d" width="%.0f" height="%d" rx="%d" fill="%s"/>' % (y, H, H // 2, ax(a), y, ax(z) - ax(a), H, H // 2, col)
        b += tx('%.0f' % ((ax(a) + ax(z)) / 2), y + 31, (nm[0] + '  ' + r, nm[1] + '  ' + r.replace(',', '.')), 'nm', 'middle', fill='#0b1f3a')
        y += gap
    y = y - gap + H + 14
    b += ''.join('<path d="M%.0f %d v14" stroke="#a9c7e6" stroke-width="3"/>' % (ax(v), y) + tx('%.0f' % ax(v), y + 40, fm(v), '', 'middle') for v in ticks)
    b += '<rect x="%.0f" y="%d" width="%.0f" height="10" rx="5" fill="#5fd6a4"/>' % (ax(both[0]), y + 58, ax(both[1]) - ax(both[0])) + tx('%.0f' % ((ax(both[0]) + ax(both[1])) / 2), y + 96, both[2], '', 'middle')
    b += '<g data-g="mk"><path d="M0 84 V%d" stroke="#fff" stroke-width="4"/><circle cy="%d" r="13" fill="#fff"/><rect x="-62" y="46" width="124" height="42" rx="21" fill="#fff"/><text data-t="T2" y="75" text-anchor="middle" style="fill:#0b1f3a;font-size:23px;font-weight:800"></text></g>' % (y, y)
    y0 = 560 - 38 * n + 24
    js = 'var K=[[10,%s],[%s,10],[10,%s]][p],M=[' % (lo, lo, hi)
    for i, ((nm, col, ok), a, z) in enumerate(modes):
        b += dyn(850, y0 + i * 38, 'm%d' % i, 'nm')
        js += "['%s','%s','%s',%s,%s]," % (nm + (ok, a, z))
    warm = "M[0][0]+' працює',M[0][1]+' on'"
    js = js[:-1] + ''']
,e=Math.min(1,u/.55);e=e*e*(3-2*e);var T=K[0]+(K[1]-K[0])*e,s=(T>.5?'+':T<-.5?'−':'')+Math.abs(Math.round(T))+' °C',h=T<18,w=h?M[0]:M[M.length-1];
X('T',s);X('T2',s);X('mode',L(w[0]+' працює',w[1]+' on'));$('[data-r=pill]').setAttribute('fill',h?'#d9822b':w[1]==='Cooling'?'#1d8fd0':'#d5492f');
$('[data-r=tint]').setAttribute('fill',T<10?'#3d8fd8':'#ff8a3c');$('[data-r=tint]').setAttribute('opacity',Math.min(.42,Math.abs(T-10)/95).toFixed(3));$('[data-g=snow]').setAttribute('opacity',T<0?Math.min(1,-T/12):0);$('[data-g=sun]').setAttribute('opacity',T>20?Math.min(1,(T-20)/20):0);
$('[data-g=mk]').setAttribute('transform','translate('+(850+8.5*(T+40)).toFixed(1)+' 0)');
M.forEach(function(m,i){var ok=T>=m[3]-.01&&T<=m[4]+.01;X('m'+i,L(m[0]+': '+(ok?m[2]:'поза діапазоном'),m[1]+': '+(ok?'available ✓':'out of range')));C('m'+i,ok?'#5fd6a4':'#7f9cc0')})'''
    return None, None, b, js, 18, 4.5


def esp():
    """Quantum: 35 → 80 Па"""
    b = room(620, 0, 860, 560) + '<path d="M620 0 H1500" stroke="#a9c7e6" stroke-width="8" stroke-linecap="round"/>' + tx(644, 40, ('техприміщення', 'plant room'), 'nm')
    b += '<path d="M860 226 V70 H1480 V150 H1040 V226 Z" fill="rgba(169,199,230,.1)" stroke="#a9c7e6" stroke-width="4" stroke-linejoin="round"/>' + tx(1250, 56, ('повітровід', 'duct'), '', 'middle')
    b += '<path d="M1490 0 V66 M1490 154 V330 M1490 470 V560" stroke="#a9c7e6" stroke-width="16"/>' + ''.join('<path d="M1478 %d l24 14" stroke="#fff" stroke-width="5"/>' % y for y in list(range(76, 150, 18)) + list(range(340, 462, 20)))
    b += tx(1522, 60, ('викид', 'exhaust'), 'nm') + tx(1522, 330, ('забір', 'intake'), 'nm') + f('out', '<path class="fl hot" d="M950 226 V110 H1690"/>')
    b += f('rec', '<path class="fl hot" d="M1530 110 H1590 Q1640 110 1640 200 V330 Q1640 400 1560 400 H1080"/>') + f('int', '<path class="fl gas" d="M1690 430 H1080"/><path class="fl gas" d="M1690 380 H1080"/>')
    b += IC('qnt-out', 950, 388, 260, 320) + tx(1120, 520, ('ЗБ Quantum', 'Quantum ODU'), 'nm') + dyn(1300, 214, 'wr', 'nm', 'middle', fill='#ff8a75') + dyn(1300, 244, 'wr2', 'nm', 'middle', fill='#ff8a75')
    b += bar(0, 60, 540, ('Вільний тиск вентилятора', 'Fan static pressure'), 'pr', R, 1) + '<path d="M371 62 V94" stroke="#fff" stroke-width="3" stroke-dasharray="5 4"/>' + tx(371, 156, ('опір повітроводу, умовно', 'duct resistance, illustrative'), '', 'middle')
    b += ''.join(tx(540 * v // 80, 122, (str(v) + (' Па' if v == 80 else ''), str(v) + (' Pa' if v == 80 else '')), '', a) for v, a in ((0, 'start'), (35, 'middle'), (80, 'end')))
    b += bar(0, 240, 540, ('Температура біля блока', 'Temperature near the unit'), 'tm', O, 1)
    return [('', ('Стандартні 35 Па', 'Standard 35 Pa'), ('рециркуляція', 'recirculation'), R, ''), ('', ('До 80 Па на замовлення', 'Up to 80 Pa to order'), ('35 → 80 Па', '35 → 80 Pa'), O, ''),
            ('', ('Повітря йде назовні', 'Air goes outside'), ('без рециркуляції', 'no recirculation'), B, '')], ('Умовна ілюстрація, дані техданих Quantum', 'Illustrative, Quantum technical data'), b, '''
var Pa=p===0?35:p===1?35+45*Math.min(1,u*1.3):80,ok=Pa>=55,rc=ok?0:1,un=L(' Па',' Pa'),Tm=p===0?Math.min(1,.35+u*.8):p===1?Math.max(.3,.95-.65*(Pa-35)/45):.3;
X('pr',Math.round(Pa)+un);W('pr',Pa/80);C('pr',ok?'#5fd6a4':'#ff8a75');BC('pr',ok?'#5fd6a4':'#ff6f59');W('tm',Tm);X('tm',Tm>.7?L('спекотно','hot'):Tm>.45?L('тепло','warm'):L('норма','normal'));BC('tm',Tm>.45?'#f2a04e':'#5fd6a4');
F('out',.3+Pa/80);O('rec',rc);F('rec',.6);F('int',.4+Pa/130);O('int',rc?.25:1);X('wr',rc?L('тепле повітря','warm air returns'):'');X('wr2',rc?L('повертається на вхід','to the intake'):'')''', 18, 15.5


def gwp():
    b = ''
    at = {'c1': (190, 190), 'c2': (330, 120), 'c3': (470, 190)}
    hs = [('c1', 80, 130), ('c1', 90, 260), ('c1', 210, 300), ('c2', 280, 14), ('c2', 380, 14), ('c3', 580, 130), ('c3', 570, 260), ('c3', 450, 300)]
    b += '<path d="M190 190 L330 120 L470 190" stroke="#a9c7e6" stroke-width="12" fill="none"/>' + ''.join('<path d="M%d %d L%d %d" stroke="#a9c7e6" stroke-width="6"/>' % (at[k] + (x, y)) for k, x, y in hs)
    b += ''.join('<circle cx="%d" cy="%d" r="28" fill="#e8f1fa"/>' % (x, y) + tx(x, y + 9, 'H', 'nm', 'middle', fill='#0b1f3a') for k, x, y in hs)
    b += ''.join('<circle cx="%d" cy="%d" r="46" fill="url(#g-blue)"/>' % v + tx(v[0], v[1] + 12, 'C', 'big', 'middle') for v in at.values())
    b += tx(330, 400, 'C₃H₈', 'big', 'middle') + tx(330, 434, ('пропан, природний газ', 'propane, a natural gas'), '', 'middle')
    for x, k, v in ((160, 'GWP', '3'), (350, 'ODP', '0')):
        b += room(x, 460, 150, 100) + tx(x + 75, 494, k, '', 'middle') + tx(x + 75, 540, v, 'big', 'middle')
    b += tx(760, 40, ('Потенціал глобального потепління, GWP', 'Global warming potential, GWP'), 'nm') + tx(760, 74, ('скільки кг CO₂ дорівнює витоку 1 кг холодоагенту', 'kg of CO₂ equal to a 1 kg refrigerant leak'))
    for i, (n, c, s) in enumerate([('R410A', R, ('≈ 2 т CO₂ на 1 кг', '≈ 2 t CO₂ per 1 kg')), ('R32', O, ('≈ 0,7 т CO₂ на 1 кг', '≈ 0.7 t CO₂ per 1 kg')), ('R290', G, ('3 кг CO₂ на 1 кг: у 225 разів менше, ніж R32', '3 kg CO₂ per 1 kg: 225 times less than R32'))]):
        y = 130 + i * 150
        b += '<g data-g="r%d">' % i + tx(760, y + 44, n, 'big') + '<rect x="930" y="%d" width="620" height="60" rx="16" fill="rgba(169,199,230,.12)"/><rect data-b="b%d" x="930" y="%d" width="620" height="60" rx="16" fill="%s"/>' % (y, i, y, c) + dyn(1700, y + 44, 'v%d' % i, 'big', 'end') + tx(930, y + 94, s) + '</g>'
    return [('', 'R410A', 'GWP 2088', R, ('старі системи', 'older systems')), ('', 'R32', 'GWP 675', O, ('сучасний фреон', 'modern refrigerant')), ('', ('R290, пропан', 'R290, propane'), 'GWP 3', G, 'ODP 0')], (
        'GWP за IPCC AR4, R290 за каталогом EcoHeat 2026', 'GWP per IPCC AR4, R290 per EcoHeat 2026 catalogue'), b, '''
[2088,675,3].forEach(function(v,i){var k=p>i?1:p<i?0:Math.min(1,u*2.5);k=k*(2-k);W('b'+i,Math.max(v*k/2088,k?.006:0));X('v'+i,k?Math.round(v*k):'');$('[data-g=r'+i+']').setAttribute('opacity',p===i?1:p>i?.7:.4)})''', 18, 17


FLOOR = 'V%d h50 v-%d h50 v%d h50 v-%d h50 v%d h50 v-%d h50 v%d'


def water(mx, odu='mono', cards=None, note=('макс. температура води', 'max. water temperature')):
    """температура подачі: які прилади вже працюють"""
    need = [(35, ('Тепла підлога', 'Underfloor heating')), (45, ('Фанкойли', 'Fan coils')), (55, ('Радіатори', 'Radiators')), (60, ('Гаряча вода ГВП', 'Domestic hot water')),
            (70, ('Чавунні радіатори', 'Cast-iron radiators')), (80, ('Високотемпературні системи', 'High-temperature systems'))]
    need = [x for x in need if x[0] <= mx]
    n = len(need)
    h = 570 / n if n > 4 else 126
    ty = lambda t: 470 - 400 * (t - 25) / 70
    b = f('m', pipe('M330 490 H640 V%.0f' % (h / 2 + 5), 'warm') + (pipe('M640 490 V%.0f' % ((n - .5) * h - 5), 'warm') if (n - .5) * h > 495 else '')) + IC(odu, 175, 400, 330, 250) + tx(175, 562, ('тепловий насос', 'heat pump'), 'nm', 'middle')
    b += '<rect x="418" y="52" width="44" height="440" rx="22" fill="#14294a" stroke="#a9c7e6" stroke-width="3"/><rect data-g="hg" x="428" width="24" rx="12" fill="#f2a04e"/><circle cx="440" cy="490" r="34" fill="#f2a04e" stroke="#a9c7e6" stroke-width="3"/>'
    b += ''.join('<path d="M396 %.0f h16" stroke="#a9c7e6" stroke-width="3"/>' % ty(v) + tx(386, '%.0f' % (ty(v) + 7), str(v), '', 'end') for v in range(30, 91, 10))
    b += '<path d="M404 %.0f h72" stroke="#ff6f59" stroke-width="5" stroke-dasharray="10 6"/>' % ty(mx) + tx(440, 30, ('подача', 'flow'), 'nm', 'middle') + dyn(175, 200, 'T', 'big', 'middle', font_size='72px')
    for i, (t, nm) in enumerate(need):
        y = i * h
        c = y + h / 2 - 5
        b += f('p%d' % i, pipe('M640 %.0f H700' % c, 'warm')) + dot(640, '%.0f' % c) + '<g data-g="n%d"><rect data-r="n%d" x="700" y="%.0f" width="1000" height="%.0f" rx="18" stroke="rgba(169,199,230,.25)"/>' % (i, i, y, h - 12)
        s = min(1, (h - 12) / 100)
        ic = {35: '<path d="M735 %.0f v-44 h18 v44 h18 v-44 h18 v44 h18 v-44 h18 v44" fill="none" stroke="#f2a04e" stroke-width="6" stroke-linejoin="round"/>' % (c + 22), 45: IC('v8cas', 780, c, 110, h - 26),
              55: ''.join('<rect x="%d" y="%.0f" width="14" height="54" rx="5" fill="#e8f1fa"/>' % (732 + j * 19, c - 27) for j in range(5)), 60: IC('acc-vision-d1', 780, c, 80, h - 20),
              70: ''.join('<rect x="%d" y="%.0f" width="19" height="58" rx="9" fill="#8a97a8" stroke="#c8d4e2" stroke-width="2"/>' % (728 + j * 22, c - 29) for j in range(5)),
              80: '<path d="M730 %.0f v-34 l26 14 v-14 l26 14 v-14 l26 14 v-34 h20 v54 z" fill="#a9c7e6"/>' % (c + 27)}[t]
        b += ic + tx(870, '%.0f' % (c - 3), nm, 'nm') + tx(870, '%.0f' % (c + 25), ('потрібно ~%d °C' % t, 'needs ~%d °C' % t)) + '<rect x="1290" y="%.0f" width="220" height="14" rx="7" fill="rgba(169,199,230,.18)"/><rect data-b="n%d" x="1290" y="%.0f" width="220" height="14" rx="7"/>' % (c - 7, i, c - 7) + dyn(1680, '%.0f' % (c + 9), 'n%d' % i, 'nm', 'end') + '</g>'
    cards = cards or [('', ('Тепла підлога', 'Underfloor heating'), '~35 °C', B, ('найвища ефективність', 'highest efficiency')), ('', ('Радіатори', 'Radiators'), '~55 °C', O, ('без заміни', 'no replacement')),
                      ('', ('До +%d °C' % mx, 'Up to +%d °C' % mx), '+%d °C' % mx, R, note)]
    return cards, ('Умовна ілюстрація, типові температури приладів', 'Simplified illustration, typical emitter temperatures'), b, '''
var K=[25,35,55,%d],e=Math.min(1,u/.5);e=e*e*(3-2*e);var T=K[p]+(K[p+1]-K[p])*e,y=470-400*(T-25)/70,g=$('[data-g=hg]');X('T','+'+Math.round(T)+' °C');g.setAttribute('y',(y).toFixed(1));g.setAttribute('height',(480-y).toFixed(1));F('m',.4+T/80);
%s.forEach(function(v,i){var ok=T>=v-.4;W('n'+i,(T-20)/(v-20));BC('n'+i,ok?'#5fd6a4':'#f2a04e');X('n'+i,ok?L('працює ✓','working ✓'):L('нагрів…','heating up…'));C('n'+i,ok?'#5fd6a4':'#a9c7e6');$('[data-r=n'+i+']').setAttribute('fill',ok?'rgba(95,214,164,.12)':'rgba(255,255,255,.04)');S('p'+i,ok);F('p'+i,.8)})''' % (mx, [x[0] for x in need]), 18, 17


def lqi():
    """рідинне впорскування Arctic Split"""
    cp = lambda k, s: '<g class="kp" data-k="%d">%s</g>' % (k, s)
    b = f('a', pipe('M220 236 V80 H380', 'hot')) + f('a', pipe('M780 80 H960 V480 H850', 'liq')) + f('a', pipe('M770 480 H640', 'gas')) + f('a', pipe('M300 480 H220 V364', 'gas'))
    b += f('b', pipe('M960 180 H1080 V556 H100 V300 H156', 'liq')) + dot(960, 180, 8)
    b += cp(9, '<circle class="sh" cx="220" cy="300" r="64"/><g data-g="rot"><path d="M220 262 V338 M182 300 H258" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g>') + tx(300, 308, ('Компресор', 'Compressor'), 'nm') + tx(204, 224, ('порт впорскування', 'injection port'), '', 'end')
    b += '<rect x="380" y="30" width="400" height="100" rx="16" fill="#14294a" stroke="#a9c7e6" stroke-width="3"/>' + fins(400, 44, 360, 72) + f('a', '<path class="fl hot" d="M380 80 H780"/>') + tx(580, 166, ('Конденсатор', 'Condenser'), 'nm', 'middle') + tx(580, 196, ('тепло у воду опалення', 'heat into heating water'), '', 'middle')
    b += '<rect x="300" y="430" width="340" height="100" rx="16" fill="#14294a" stroke="#a9c7e6" stroke-width="3"/>' + fins(320, 444, 300, 72) + f('a', '<path class="fl gas" d="M640 480 H300"/>') + tx(470, 412, ('Випарник', 'Evaporator'), 'nm', 'middle') + tx(470, 382, ('повітря з вулиці −20 °C', 'outdoor air −20 °C'), '', 'middle')
    b += '<circle cx="810" cy="480" r="42" fill="#14294a" stroke="#a9c7e6" stroke-width="3"/>' + valve(810, 480) + tx(810, 412, ('ЕРВ', 'EEV'), 'nm', 'middle')
    b += '<circle cx="1080" cy="330" r="42" fill="#14294a" stroke="#a9c7e6" stroke-width="3" data-r="iv"/>' + valve(1080, 330, O, 1) + tx(1134, 339, ('ЕРВ впорск.', 'Inj. EEV'), 'nm') + dyn(590, 346, 'inj', 'nm', 'middle')
    b += IC('mono', 1500, 110, 330, 210) + bar(1300, 270, 400, ('Температура нагнітання', 'Discharge temperature'), 'td', R, 1) + '<path d="M1640 274 V306" stroke="#fff" stroke-width="3" stroke-dasharray="5 4"/>' + tx(1640, 326, ('межа', 'limit'), '', 'middle')
    b += bar(1300, 372, 400, ('Оберти компресора', 'Compressor speed'), 'sp', B, 1) + bar(1300, 462, 400, ('Тепло в опалення', 'Heat to heating'), 'ht', O, 1)
    return [('', ('Мороз без впорскування', 'Frost without injection'), ('перегрів', 'overheating'), R, ''), ('', ('Клапан подає рідину', 'Valve feeds liquid'), ('рідина в компресор', 'liquid into compressor'), O, ''),
            ('', ('Повна потужність', 'Full capacity'), ('тепло в мороз', 'heat in frost'), G, '')], None, b, '''
var k=p===0?0:p===1?Math.min(1,u*1.6):1,sp=p===0?.95-.45*Math.max(0,Math.min(1,(u-.3)*3)):p===1?.5+.1*k:.6+.35*Math.min(1,u*2.5),td=p===0?.7+.2*Math.min(1,u*2.5):.86-.24*k;
F('a',.4+sp);F('b',.7*k);S('b',k>.05);O('b',k>.05?1:.35);$('[data-g=rot]').setAttribute('transform','rotate('+(t*230%360).toFixed(1)+' 220 300)');$('[data-r=iv]').setAttribute('stroke',k>.05?'#f2a04e':'#54708f');
W('td',td);X('td',td>.82?L('на межі','at limit'):L('норма','normal'));BC('td',td>.82?'#ff6f59':'#5fd6a4');W('sp',sp);X('sp',sp>.8?L('високі','high'):L('знижені','reduced'));W('ht',sp);X('ht',sp>.8?L('повне','full'):L('менше','less'));X('inj',k>.05?L('рідина в компресор','liquid into compressor'):L('впорскування закрите','injection closed'));C('inj',k>.05?'#f2a04e':'#7f9cc0')''', 18, 15.5


def modes3():
    """спліт з гідромодулем: опалення, ГВП, охолодження"""
    b = room(420, 0, 1280, 560) + room(1000, 24, 676, 250, 'data-r="rm"') + f('fr', pipe('M280 250 H480', 'gas') + pipe('M480 320 H280', 'liq', True)) + tx(378, 354, ('фреон', 'refrigerant'), '', 'middle')
    b += f('s', pipe('M640 180 H820', 'warm')) + f('h', pipe('M820 180 H1040 V96 H1110 V220 H1180 V96 H1250 V220 H1320 V96 H1390 V220 H1460 V96 H1530 V220 H1600 V310 H740 V400 H640', 'warm'))
    b += f('w', pipe('M820 180 V380 H1180', 'warm') + pipe('M1180 500 H700 V400 H640', 'warm'))
    b += IC('mono', 160, 290, 310, 230) + tx(160, 430, ('зовнішній блок', 'outdoor unit'), 'nm', 'middle') + IC('atom-hm', 560, 290, 180, 330) + tx(560, 500, ('гідромодуль', 'hydro module'), 'nm', 'middle')
    b += valve(820, 180, '#fff') + tx(820, 140, ('3-ходовий клапан', '3-way valve'), '', 'middle') + dyn(560, 90, 'wt', 'nm', 'middle')
    b += tx(1024, 62, ('житлові приміщення', 'living spaces'), 'nm') + tx(1650, 66, '21 °C', 'big', 'end', fill=O) + tx(1024, 262, ('тепла підлога, радіатори або фанкойли', 'underfloor heating, radiators or fan coils'))
    b += '<rect x="1180" y="340" width="130" height="200" rx="44" fill="#e8f1fa"/><clipPath id="tk3"><rect x="1180" y="340" width="130" height="200" rx="44"/></clipPath><rect data-g="lv" clip-path="url(#tk3)" x="1180" y="340" width="130" height="200" fill="#f2a04e"/>' + tx(1340, 420, ('бойлер ГВП', 'hot water tank'), 'nm') + dyn(1340, 470, 'tk', 'big', fill=O)
    return [('', ('Опалення', 'Heating'), ('вода 35–45 °C', 'water 35–45 °C'), O, ('клапан відкритий на опалення', 'valve open to heating')), ('', ('Гаряча вода', 'Hot water'), ('вода до 55 °C', 'water up to 55 °C'), R, ('клапан перемкнув нагрів на бойлер', 'valve sends heat to the tank')),
            ('', ('Охолодження', 'Cooling'), ('холодна вода', 'cold water'), B, ('фанкойли або підлога', 'fan coils or floor'))], ('Умовна ілюстрація, температури води приблизні', 'Simplified illustration, water temperatures approximate'), b, '''
var w=p===1,cool=p===2;c.sl.classList.toggle('cool',cool);F('fr',1);F('s',1);F('h',1);F('w',1);S('h',!w);S('w',w);O('w',w?1:.45);O('h',w?.45:1);
var T=p===0?39:p===1?39+12*u:51,g=$('[data-g=lv]'),k=(T-30)/25;g.setAttribute('y',(540-200*k).toFixed(1));X('tk',Math.round(T)+' °C');X('wt',cool?L('холодна вода','cold water'):w?L('вода до 55 °C','water up to 55 °C'):L('вода 35–45 °C','water 35–45 °C'));C('wt',cool?'#5cc8ff':'#f2a04e');
$('[data-r=rm]').style.fill=cool?'rgba(92,200,255,.12)':w?'rgba(255,255,255,.05)':'rgba(242,160,78,.16)' ''', 18, 3


def rad(x, y, n=3):
    return ''.join('<g>%s</g>' % ''.join('<rect x="%d" y="%d" width="12" height="66" rx="5" fill="#e8f1fa"/>' % (x + j * 96 + i * 16, y) for i in range(5)) for j in range(n))


def aql():
    b = '<rect x="320" y="6" width="890" height="552" rx="24" fill="rgba(255,255,255,.04)" stroke="#a9c7e6" stroke-width="3" stroke-dasharray="12 9"/>' + tx(346, 44, 'AquaLink', 'nm') + '<path d="M288 0 V560" stroke="rgba(169,199,230,.35)" stroke-width="14"/>' + tx(130, 60, ('надворі', 'outside'), '', 'middle')
    b += f('g', pipe('M250 210 H360', 'gly') + pipe('M360 380 H250', 'gly')) + tx(268, 420, ('антифриз', 'antifreeze'), '', 'end')
    b += f('s', pipe('M410 210 H590', 'warm')) + f('r', pipe('M700 500 H450 V380 H410', 'warm')) + f('w', pipe('M1330 130 H660 V500', 'warm') + pipe('M590 210 V76 H1330', 'warm'))
    b += f('h', pipe('M590 210 H790', 'warm')) + f('bi', pipe('M790 210 V420', 'warm')) + f('bo', pipe('M790 420 V210', 'warm')) + f('z', pipe('M790 210 H1300', 'warm') + pipe('M1560 270 H1120 V500 H880', 'warm'))
    b += f('z2', pipe('M960 210 V340 H1300', 'warm') + pipe('M1300 440 H1120', 'warm') + '<path class="tb warm" d="M1300 340 H1340 V440 H1390 V340 H1440 V440 H1490 V340 H1540 V440 H1590 V490 H1240 V440"/><path class="fl warm" d="M1300 340 H1340 V440 H1390 V340 H1440 V440 H1490 V340 H1540 V440 H1590 V490 H1240 V440"/>').replace(pipe('M1300 440 H1120', 'warm'), pipe('M1240 440 H1120', 'warm'))
    b += IC('mono', 130, 295, 250, 200) + tx(130, 170, ('моноблок', 'monobloc'), 'nm', 'middle') + '<rect x="360" y="170" width="50" height="250" rx="10" fill="#14294a" stroke="#a9c7e6" stroke-width="3"/>' + '<path d="%s" stroke="rgba(169,199,230,.6)" stroke-width="3"/>' % ''.join('M368 %dl34 16' % y for y in range(184, 400, 22)) + tx(346, 156, ('теплообмінник', 'heat exchanger'))
    b += pump(490, 210) + tx(490, 262, ('насос I', 'pump I'), '', 'middle') + valve(590, 210, '#fff') + tx(590, 254, 'SV1', 'nm', 'middle') + pump(875, 210) + tx(875, 176, ('насос O', 'pump O'), '', 'middle') + valve(960, 290, O, 1) + tx(990, 296, ('змішувач', 'mixer')) + pump(1050, 340) + tx(1050, 392, ('насос C', 'pump C'), '', 'middle')
    b += '<rect x="700" y="420" width="180" height="120" rx="34" fill="#e8f1fa"/><rect data-r="bf" x="700" y="450" width="180" height="90" rx="30" fill="#f2a04e"/>' + tx(790, 508, ('буфер 50 л', 'buffer 50 L'), 'nm', 'middle', fill='#0b1f3a') + '<path d="M540 500 V540" stroke="#a9c7e6" stroke-width="5"/>' + tx(552, 546, ('водопровід', 'mains water')) + tx(528, 546, ('підживлення', 'make-up'), '', 'end') + tx(552, 480, ('3 бар', '3 bar'), '', 'start')
    b += IC('acc-vision-d1', 1385, 84, 100, 156) + tx(1450, 90, ('бак ГВП', 'DHW tank'), 'nm') + rad(1300, 176) + tx(1610, 206, ('зона 1:', 'zone 1:'), 'nm') + tx(1610, 234, ('радіатори', 'radiators')) + tx(1300, 300, ('опалення / охолодження', 'heating / cooling')) + tx(1610, 370, ('зона 2:', 'zone 2:'), 'nm') + tx(1610, 398, ('тепла', 'floor')) + tx(1610, 422, ('підлога', 'heating')) + tx(1300, 530, ('лише опалення', 'heating only'))
    return [('', ('Опалення', 'Heating'), ('зони 1 і 2', 'zones 1 and 2'), O, ('SV1 → зона 1 і буфер, зона 2 через змішувач', 'SV1 → zone 1 and buffer, zone 2 via mixer')), ('', ('Гаряча вода', 'Hot water'), ('бак ГВП', 'DHW tank'), R, ('SV1 → змійовик бака, зони живить буфер', 'SV1 → tank coil, the buffer feeds the zones')),
            ('', ('Охолодження', 'Cooling'), ('лише зона 1', 'zone 1 only'), B, ('насос C зупинено', 'pump C stopped'))], ('Спрощено за сервісною інструкцією Midea AquaLink (розділ 1.3)', 'Simplified from the Midea AquaLink service manual (section 1.3)'), b, '''
var w=p===1,cool=p===2;c.sl.classList.toggle('cool',cool);'g s r w h bi bo z z2'.split(' ').forEach(function(k){F(k,1)});S('w',w);O('w',w?1:.4);S('h',!w);O('h',w?.4:1);S('bi',!w);S('bo',w);S('r',!w);S('z2',!cool);O('z2',cool?.35:1);$('[data-r=bf]').setAttribute('fill',cool?'#5cc8ff':'#f2a04e')''', 18, 3


def cas16():
    b = room(0, 60, 230, 330) + tx(115, 40, ('Пульт', 'Controller'), 'nm', 'middle') + '<rect x="24" y="90" width="182" height="150" rx="14" fill="#071320" stroke="#5cc8ff" stroke-width="2"/>' + dyn(115, 182, 'n', 'big', 'middle', font_size='72px', fill=B) + tx(115, 222, ('у роботі', 'running'), '', 'middle')
    b += ''.join('<circle cx="%d" cy="310" r="20" fill="none" stroke="#a9c7e6" stroke-width="3"/>' % x for x in (55, 115, 175)) + '<path d="M230 220 H280 M280 50 V400" stroke="#2f5f8a" stroke-width="5" fill="none"/>'
    for i in range(16):
        x, y = 310 + (i % 4) * 350, (i // 4) * 114
        b += '<path d="M280 %d H310" stroke="#2f5f8a" stroke-width="5"/>' % (y + 50) if i % 4 == 0 else ''
        b += '<g data-g="u%d"><rect data-r="u%d" x="%d" y="%d" width="336" height="102" rx="16" stroke-width="3"/>' % (i, i, x, y) + IC('mars70', x + 72, y + 51, 116, 84) + tx(x + 144, y + 42, '№%d' % (i + 1), 'nm') + dyn(x + 144, y + 76, 'u%d' % i) + '</g>'
    b += tx(310, 494, ('навантаження будівлі', 'building load')) + '<rect x="310" y="508" width="640" height="16" rx="8" fill="rgba(169,199,230,.18)"/><rect data-b="ld" x="310" y="508" width="640" height="16" rx="8" fill="%s"/>' % B
    b += tx(1010, 494, ('частота компресорів', 'compressor frequency')) + dyn(1696, 494, 'fr', 'nm', 'end') + '<rect x="1010" y="508" width="686" height="16" rx="8" fill="rgba(169,199,230,.18)"/><rect data-b="fr" x="1010" y="508" width="686" height="16" rx="8" fill="%s"/>' % O
    fx = lambda v: 1010 + 686 * v / 110
    b += ''.join('<path d="M%.0f 502 v28" stroke="#fff" stroke-width="3"/>' % fx(v) for v in (40, 50)) + tx('%.0f' % (fx(40) + 4), 556, ('40 Гц: −1 чилер', '40 Hz: −1 chiller'), '', 'end') + tx('%.0f' % (fx(50) - 4), 556, ('50 Гц: +1 чилер', '50 Hz: +1 chiller')) + dyn(310, 556, 's', 'nm')
    return [('', ('Навантаження росте', 'Load rises'), ('50 Гц: +1 чилер', '50 Hz: +1 chiller'), R, ''), ('', ('Пік навантаження', 'Peak load'), ('16 з 16, до 110 Гц', '16 of 16, up to 110 Hz'), O, ''), ('', ('Навантаження падає', 'Load falls'), ('40 Гц: −1 чилер', '40 Hz: −1 chiller'), B, '')], (
        'Умовна ілюстрація, дані каталогу Aqua thermal Super', 'Schematic illustration, Aqua thermal Super catalogue data'), b, '''
var Z=[14,1,3,4,2,12,13,6,11,5,8,0,9,15,7,10],l=p===0?120+675*u:p===1?800+960*Math.min(1,u*1.4):1760-1630*Math.min(1,u*1.05),n=p===0?Math.max(3,Math.ceil(l/50)):p===1?16:Math.max(3,Math.min(16,Math.floor(l/40))),fq=Math.max(25,Math.min(110,l/n)),hz=L(' Гц',' Hz');
X('n',n);W('ld',l/1760);W('fr',fq/110);X('fr',Math.round(fq)+hz);BC('fr',fq>52?'#ff6f59':'#f2a04e');
Z.forEach(function(k,i){var a=i<n;$('[data-g=u'+k+']').setAttribute('opacity',a?1:.45);var r=$('[data-r=u'+k+']');r.setAttribute('fill',a?'rgba(49,174,232,.16)':'rgba(255,255,255,.04)');r.setAttribute('stroke',a?'#31aee8':'rgba(169,199,230,.2)');X('u'+k,a?Math.round(fq)+hz:L('очікує','standby'));C('u'+k,a?'#5cc8ff':'#a9c7e6')});
X('s',p===0&&n<16?L('частота 50 Гц: вмикається блок №','50 Hz: starting unit no. ')+(Z[n]+1):p===1?L('працюють усі 16 блоків','all 16 units running'):p===2&&n>3?L('частота 40 Гц: зупиняється блок №','40 Hz: stopping unit no. ')+(Z[n-1]+1):'')''', 24, 6


def bms():
    b = '<rect x="700" y="0" width="300" height="130" rx="16" fill="#071320" stroke="#5cc8ff" stroke-width="3"/><path d="M810 158 H890 M850 130 V158" stroke="#a9c7e6" stroke-width="8" stroke-linecap="round"/>' + dyn(850, 66, 'n', 'big', 'middle', fill=B, font_size='46px') + dyn(850, 104, 'l', '', 'middle') + tx(1020, 40, 'BMS', 'nm') + tx(870, 190, 'Modbus')
    b += '<g class="thin">' + f('m', pipe('M850 158 V210 M100 210 H1600', 'gas') + pipe('M1660 210 V396 H100', 'gas') + pipe('M1600 210 H1660', 'gas')) + '</g>'
    for k in range(16):
        x, y = 6 + (k % 8) * 212, 222 + (k // 8) * 184
        b += '<g data-g="k%d"><rect data-r="k%d" x="%d" y="%d" width="198" height="152" rx="14" fill="#10264a" stroke-width="3"/>' % (k, k, x, y) + tx(x + 14, y + 30, ('пульт %d' % (k + 1), 'ctrl %d' % (k + 1)), '', '', fill='#fff')
        b += ''.join('<rect class="q" x="%d" y="%d" width="38" height="20" rx="5"/>' % (x + 14 + (j % 4) * 44, y + 44 + (j // 4) * 26) for j in range(16)) + '</g>'
    return [('', ('Одна група', 'One group'), ('1 пульт, 16 блоків', '1 controller, 16 units'), B, ''), ('', ('До 16 пультів', 'Up to 16 controllers'), ('16 пультів', '16 controllers'), O, ''), ('', ('256 блоків в одному вікні', '256 units in one window'), ('256 блоків', '256 units'), R, '')], (
        'Умовна ілюстрація, дані каталогу Aqua thermal Super', 'Schematic illustration, Aqua thermal Super catalogue data'), b, '''
var n=p===0?1:p===1?Math.min(16,1+Math.floor(u*16.8)):16;S('m',p>0);F('m',1);X('n',p===0?'—':p===1?n+' / 16':'256');X('l',p===0?L('не підключено','not connected'):p===1?L('пультів на зв’язку','controllers online'):L('блоків в одному вікні','units in one window'));
for(var k=0;k<16;k++){var a=k<n,cur=p===1&&k===n-1,g=$('[data-g=k'+k+']');g.setAttribute('opacity',a?1:.35);$('[data-r=k'+k+']').setAttribute('stroke',cur?'#f2a04e':a?'#31aee8':'rgba(169,199,230,.25)');var fl=p===2&&Math.floor(t*3)%16===k?'#fff':a?'#31aee8':'#33475f';if(g._f!==fl){g._f=fl;g.querySelectorAll('.q').forEach(function(q){q.setAttribute('fill',fl)})}}''', 18, 14


def sv():
    """V9: витік, сигнал, відсічення порту"""
    from schemes import sens
    ys = (90, 220, 350, 480)
    b = IC('v9', 130, 230, 230, 330) + tx(130, 440, ('Зовнішній блок V9', 'V9 outdoor unit'), 'nm', 'middle') + f('m', pipe('M250 180 H620', 'gas') + pipe('M620 260 H250', 'liq', True))
    b += tx(430, 160, ('газ', 'gas'), '', 'middle') + tx(430, 298, ('рідина', 'liquid'), '', 'middle')
    for i, y in enumerate(ys):
        b += f('p%d' % i, pipe('M880 %d H1240' % y, 'mid')) + room(1240, y - 58, 460, 116, 'data-r="r%d"' % i)
    b += '<rect x="620" y="40" width="270" height="492" rx="20" fill="#14294a" stroke="#f2a04e" stroke-width="3"/>' + tx(755, 24, 'SV box N8SV-04A', 'nm', 'middle')
    for i, y in enumerate(ys):
        b += tx(648, y + 9, ('порт %d' % (i + 1), 'port %d' % (i + 1)), 'nm') + '<g data-g="v%d"><path d="M800 %d l44 30 v-30 l-44 30 z" fill="#0c2140" stroke="#5fd6a4" stroke-width="5" stroke-linejoin="round"/></g>' % (i, y - 15)
        b += IC(('v8cas', 'v8duct', 'v8wall', 'v8cas')[i], 1340, y, 170, 92) + tx(1440, y - 8, ('ВБ %d' % (i + 1), 'IDU %d' % (i + 1)), 'nm') + dyn(1440, y + 24, 's%d' % i)
    b += '<g data-g="lk">%s</g>' % ''.join('<circle class="lkp" cx="%d" cy="%d" r="%d" fill="#ff6f59" style="animation-delay:-%.1fs"/>' % (1600 + i * 17, 372 - (i % 3) * 14, 8 + i % 3 * 4, i * .4) for i in range(5)) + sens(1650, 316, 'R32')
    b += f('sg', '<path d="M1650 340 V560 H440 V380 H250" fill="none" stroke="#7a5a2c" stroke-width="4"/><path class="fl" style="stroke:#f2a04e" d="M1650 340 V560 H440 V380 H250"/>') + dyn(10, 30, 'st', 'nm')
    return [('', ('1. Датчик', '1. Sensor'), ('витік R32', 'R32 leak'), R, ('Датчик R32 у внутрішньому блоці або в приміщенні, на висоті 1,5 м від підлоги. Внутрішні блоки не нижче 1,8 м.', 'An R32 sensor in the indoor unit or room, 1.5 m above the floor. Indoor units no lower than 1.8 m.')),
            ('', ('2. Сигнал', '2. Signal'), ('код A11', 'code A11'), O, ('ВБ або SV box передає сигнал витоку на ЗБ: код A11, вентилятор ВБ працює, щоб розвіяти фреон.', 'The IDU or SV box reports the leak to the ODU: code A11, the IDU fan runs to disperse refrigerant.')),
            ('', ('3. Відсічення', '3. Cut-off'), ('клапани закрито', 'valves closed'), G, ('Закриваються клапани SV box. За замовчуванням усі порти і зупинка системи; варіант «один до одного»: лише порт аварійного ВБ (меню N33).', 'SV box valves close. By default all ports and the system stops; the one-to-one option closes only the faulty IDU port (menu N33).'))], None, b, '''
var cut=p===2&&u>.12,leak=p>0||u>.4;F('m',1);for(var i=0;i<4;i++){F('p'+i,1);var c=cut&&i===2;S('p'+i,!c);O('p'+i,c?.5:1);var g=$('[data-g=v'+i+'] path');g.setAttribute('stroke',c?'#ff6f59':'#5fd6a4');g.setAttribute('fill',c?'#ff6f59':'#0c2140');X('s'+i,i!==2||!leak?L('працює','running'):cut?L('порт закрито','port closed'):L('витік!','leak!'));C('s'+i,i===2&&leak?'#ff8a75':'#5fd6a4')}
var r=$('[data-r=r2]');r.style.stroke=leak?'#ff6f59':'';r.style.fill=leak?'rgba(255,111,89,.14)':'';$('[data-g=lk]').setAttribute('opacity',leak?(cut?Math.max(.15,1-u):1):0);O('sg',p>0?1:0);F('sg',1.6);
X('st',p===0?(leak?L('датчик бачить R32','the sensor detects R32'):''):p===1?L('сигнал витоку іде на зовнішній блок','the leak signal goes to the outdoor unit'):L('клапани порту 3 закриваються','port 3 valves close'));C('st',p===0?'#ff8a75':p===1?'#f2a04e':'#5fd6a4')''', 18, 14.5


def heat3():
    """Aqua thermal Super: опалення, ГВП, охолодження"""
    b = f('s', pipe('M330 130 H560', 'warm')) + f('b', pipe('M560 130 H900', 'warm') + pipe('M960 450 V520 H620 ', 'mid')) + f('w', pipe('M560 130 V260', 'warm') + pipe('M560 470 V520', 'mid')) + f('r', pipe('M620 520 H400 V300 H330', 'mid'))
    b += f('h', pipe('M1020 170 H1690', 'warm') + pipe('M1690 450 H1020', 'mid')) + IC('mars70', 170, 240, 320, 290) + tx(170, 424, 'Aqua thermal Super', 'nm', 'middle') + dyn(170, 462, 'air', '', 'middle') + dyn(170, 494, 'air2', '', 'middle')
    b += '<g class="air w up" data-g="up">%s</g><g class="air" data-g="dn">%s</g>' % ((''.join('<circle cx="%d" cy="86" r="4" style="animation-delay:-%.2fs"/>' % (50 + (i * 53) % 240, i * .27 % 2.4) for i in range(14)),) * 2)
    b += valve(560, 130, '#fff') + tx(560, 86, ('3-ходовий клапан', '3-way valve'), 'nm', 'middle') + IC('acc-vision-d1', 560, 365, 150, 210) + tx(650, 360, ('бак ГВП', 'DHW tank'), 'nm') + dyn(650, 396, 'tw', 'nm', fill=R)
    b += '<rect x="900" y="80" width="120" height="372" rx="44" fill="#e8f1fa" stroke="#a9c7e6" stroke-width="3"/><rect data-r="bf" x="900" y="130" width="120" height="322" rx="40" fill="#f2a04e"/>' + tx(960, 280, ('буфер', 'buffer'), 'nm', 'middle', fill='#0b1f3a') + pump(1090, 170, 24) + dyn(1355, 60, 'sup', 'big', 'middle')
    for i, x in enumerate((1220, 1420, 1610)):
        b += f('h', pipe('M%d 170 V236' % x, 'warm') + pipe('M%d 384 V450' % x, 'mid')) + room(x - 88, 224, 176, 172, 'style="fill:#14294a"')
        b += [IC('fc-cas', x, 292, 150, 90), IC('ahu', x, 292, 150, 90), '<path d="M%d 264 h30 v56 h30 v-56 h30 v56 h30" stroke="#f2a04e" stroke-width="7" fill="none" stroke-linejoin="round"/>' % (x - 60)][i] + tx(x, 376, (('фанкойли', 'fan coils'), ('AHU', 'AHU'), ('тепла підлога', 'underfloor'))[i], '', 'middle', fill='#fff')
    return [('', ('Опалення', 'Heating'), ('вода 25…65 °C', 'water 25…65 °C'), O, ('повітря −25…43 °C', 'air −25…43 °C')), ('', ('ГВП', 'DHW'), '30…62 °C', R, ('з ТЕНом у баку 70 °C', '70 °C with a tank heater')),
            ('', ('Охолодження', 'Cooling'), ('вода 0…20 °C', 'water 0…20 °C'), B, ('повітря −15…48 °C', 'air −15…48 °C'))], None, b, '''
var w=p===1,cool=p===2;c.sl.classList.toggle('cool',cool);'s b w r h'.split(' ').forEach(function(k){F(k,1)});S('b',!w);O('b',w?.4:1);S('h',!w);O('h',w?.4:1);S('w',w);O('w',w?1:.4);
$('[data-r=bf]').setAttribute('fill',cool?'#5cc8ff':'#f2a04e');$('[data-g=up]').setAttribute('opacity',cool?1:0);$('[data-g=dn]').setAttribute('opacity',cool?0:1);
X('air',cool?L('тепло конденсації','condensing heat'):L('тепло з повітря','heat from the air'));X('air2',cool?L('іде в повітря','goes to the air'):w?L('гріє бак ГВП','heats the DHW tank'):L('навіть при −25 °C','even at −25 °C'));X('tw',w?'30…62 °C':'');
X('sup',cool?L('подача 7 °C (0…20 °C)','supply 7 °C (0…20 °C)'):w?L('споживачів живить буфер','the buffer feeds the terminals'):L('подача 25…65 °C','supply 25…65 °C'));C('sup',cool?'#5cc8ff':'#f2a04e')''', 18, 3


def fc24():
    """фанкойли: 2 труби влітку і взимку, 4 труби"""
    def unit(x, y, k, coils):
        o = room(x - 105, y, 210, 190, 'data-r="%s"' % k) + IC('fc-cas', x, y + 62, 170, 96)
        return o + ''.join('<path d="M%d %d l14 9 l-14 9 l14 9 l-14 9 l14 9" stroke="%s" stroke-width="5" fill="none" stroke-linejoin="round" data-r="%s%d"/>' % (x - 84 + (0 if j == 0 else 154), y + 122, c, k, j) for j, c in enumerate(coils)) + '<g class="air" data-g="%s">%s</g>' % (k, ''.join('<circle cx="%d" cy="%d" r="4" style="animation-delay:-%.2fs"/>' % (x - 48 + (i * 37) % 96, y + 122, i * .29 % 2.4) for i in range(9)))
    b = room(0, 0, 820, 560, 'data-r="l"') + room(860, 0, 840, 560, 'data-r="rr"') + tx(410, 44, ('2-трубна система', '2-pipe system'), 'big', 'middle') + tx(1280, 44, ('4-трубна система', '4-pipe system'), 'big', 'middle')
    b += f('a', pipe('M230 150 H770', 'warm') + pipe('M400 150 V330', 'warm') + pipe('M640 150 V330', 'warm')) + f('ar', pipe('M770 220 H230', 'mid') + pipe('M460 330 V220', 'mid') + pipe('M700 330 V220', 'mid'))
    b += room(26, 90, 204, 230, 'style="fill:#14294a"') + IC('mars70', 128, 170, 170, 130) + tx(128, 268, ('джерело', 'source'), 'nm', 'middle') + tx(128, 298, ('чилер або ТН', 'chiller or HP'), '', 'middle') + dyn(500, 108, 't', 'big', 'middle')
    b += unit(430, 320, 'u1', ['#a9c7e6']) + unit(670, 320, 'u2', ['#a9c7e6']) + tx(550, 542, ('усі кімнати в одному режимі', 'all rooms in one mode'), '', 'middle')
    b += f('c', pipe('M1080 110 H1670', 'gas') + pipe('M1670 150 H1080', 'mid') + pipe('M1200 110 V330', 'gas') + pipe('M1240 330 V150', 'mid')) + f('e', pipe('M1080 230 H1670', 'hot') + pipe('M1670 270 H1080', 'mid') + pipe('M1500 230 V330', 'hot') + pipe('M1540 330 V270', 'mid'))
    b += room(884, 76, 196, 104, 'style="fill:#14294a;stroke:#5cc8ff"') + tx(982, 138, ('чилер', 'chiller'), 'nm', 'middle') + room(884, 200, 196, 104, 'style="fill:#14294a;stroke:#ff6f59"') + tx(982, 246, ('тепло', 'heat'), 'nm', 'middle') + tx(982, 276, ('ТН / котел', 'HP / boiler'), '', 'middle')
    b += unit(1220, 330, 'u3', ['#5cc8ff', '#54708f']) + unit(1520, 330, 'u4', ['#54708f', '#ff6f59']) + tx(1220, 548, ('кімната A: холод', 'room A: cooling'), 'nm', 'middle') + tx(1520, 548, ('кімната B: тепло', 'room B: heating'), 'nm', 'middle') + dyn(1376, 82, 't4', 'nm', 'middle')
    return [('', ('2 труби · літо', '2-pipe · summer'), '7 / 12 °C', B, ('холодна вода у всі фанкойли', 'chilled water to every fan coil')), ('', ('2 труби · зима', '2-pipe · winter'), '45 / 40 °C', O, ('та сама мережа, перемикання сезону', 'same network, seasonal changeover')),
            ('', ('4 труби', '4-pipe'), ('холод і тепло', 'cooling and heating'), G, ('два ТО: кімната обирає сама', 'two coils: each room chooses'))], None, b, '''
var q=p===2,cool=p===0;c.sl.classList.toggle('cool',cool);'a ar c e'.split(' ').forEach(function(k){F(k,1)});S('a',!q);S('ar',!q);O('a',q?.4:1);O('ar',q?.4:1);S('c',q);S('e',q);O('c',q?1:.4);O('e',q?1:.4);
$('[data-r=l]').style.stroke=q?'':'#31aee8';$('[data-r=rr]').style.stroke=q?'#31aee8':'';X('t',q?'':cool?L('літо: 7 / 12 °C','summer: 7 / 12 °C'):L('зима: 45 / 40 °C','winter: 45 / 40 °C'));C('t',cool?'#5cc8ff':'#f2a04e');X('t4',q?L('холод і тепло одночасно','cooling and heating at once'):'');C('t4','#5fd6a4');
['u1','u2'].forEach(function(k){$('[data-g='+k+']').setAttribute('class','air'+(cool?'':' w'));$('[data-g='+k+']').setAttribute('opacity',q?0:1);$('[data-r='+k+'0]').setAttribute('stroke',q?'#54708f':cool?'#5cc8ff':'#f2a04e')});$('[data-g=u3]').setAttribute('opacity',q?1:0);$('[data-g=u4]').setAttribute('opacity',q?1:0);$('[data-g=u4]').setAttribute('class','air w')''', 18, 15


def hrvm():
    """рекуператор: рекуперація, байпас, Auto, Free cooling"""
    from schemes import fan, sens
    b = tx(150, 34, ('НАДВОРІ', 'OUTDOORS'), 'nm', 'middle') + tx(1550, 34, ('ПРИМІЩЕННЯ', 'ROOM'), 'nm', 'middle') + room(340, 6, 1020, 450)
    b += f('hx', pipe('M600 170 H1080', 'gas')) + f('bp', pipe('M600 170 V60 H1080 V170', 'gas')) + f('oa', pipe('M20 170 H600', 'gas')) + f('sa', pipe('M1080 170 H1680', 'mid')) + f('ra', pipe('M1680 340 H20', 'warm'))
    b += '<rect x="740" y="100" width="200" height="320" rx="14" fill="rgba(20,41,74,.82)" stroke="#a9c7e6" stroke-width="3" data-r="cr"/>' + fins(758, 114, 170, 292, 16, 'rgba(169,199,230,.3)') + f('hx', '<path class="fl warm" d="M740 170 H940"/>') + f('ra', '<path class="fl warm" d="M940 340 H740"/>')
    b += dyn(840, 262, 'c1', 'nm', 'middle') + tx(840, 40, ('байпас', 'bypass'), 'nm', 'middle') + '<g data-g="dm"><path d="M600 170 L640 170" stroke="#fff" stroke-width="9" stroke-linecap="round"/><circle cx="600" cy="170" r="11" fill="#fff"/></g>'
    b += fan(1200, 170) + fan(520, 340) + tx(1200, 108, ('приплив', 'supply fan'), '', 'middle') + tx(520, 412, ('витяжка', 'exhaust fan'), '', 'middle')
    for x, y, n, k, c in ((170, 170, ('свіже повітря, OA', 'fresh air, OA'), 'oa', '#1d8fd0'), (1530, 170, ('приплив, SA', 'supply, SA'), 'sa', '#8a5fc0'), (1530, 340, ('витяжне, RA', 'return, RA'), 'ra', '#c97a22'), (170, 340, ('викид, EA', 'exhaust, EA'), 'ea', '#1d8fd0')):
        b += tx(x, y - 44, n, '', 'middle') + '<rect x="%d" y="%d" width="150" height="50" rx="25" fill="%s"/>' % (x - 75, y - 25, c) + dyn(x, y + 9, 't' + k, 'nm', 'middle')
    b += sens(400, 170, 'T4') + sens(1300, 340, 'T1') + IC('hrv-d', 130, 494, 190, 110) + tx(250, 500, 'Midea HRV-D(C)', 'nm') + dyn(1000, 510, 's', 'big', 'middle', font_size='32px') + dyn(1000, 548, 's2', '', 'middle')
    return [('', ('Рекуперація', 'Heat exchange'), ('через теплообмінник', 'through the core'), O, ('Обидва потоки через теплообмінник. Єдиний режим для блоків без заслінки байпасу.', 'Both flows through the core. The only mode for units without a bypass damper.')),
            ('', ('Байпас', 'Bypass'), ('в обхід', 'around the core'), B, ('Свіже повітря йде в обхід теплообмінника, без нагріву і охолодження.', 'Fresh air goes around the core: no heating or cooling.')),
            ('', 'Auto', ('поріг 5 K', '5 K threshold'), G, ('|T1 − T4| > 5 K: рекуперація; менше 5 K: байпас, рекуперувати нічого.', '|T1 − T4| > 5 K: heat exchange; under 5 K: bypass, nothing to recover.')),
            ('', 'Free cooling', ('T1 і T4', 'T1 and T4'), V, ('T1 > T4: байпас, прохолодне зовнішнє повітря охолоджує приміщення. T1 ≤ T4: рекуперація холоду.', 'T1 > T4: bypass, cool outdoor air cools the room. T1 ≤ T4: cooling recovery.'))], None, b, '''
var e=Math.max(0,Math.min(1,(u-.15)/.7)),oa=p===0?-7:p===1?18:p===2?10+13*e:18+12*e,ra=p===0?22:25,by=p===1||(p===2&&Math.abs(ra-oa)<5)||(p===3&&ra>oa),k=by?0:.828,sa=oa+k*(ra-oa),ea=ra-k*(ra-oa),n=function(v){v=(Math.round(v*10)/10).toFixed(1).replace('-','−');return L(v.replace('.',','),v)+' °C'};
X('toa',n(oa));X('tsa',n(sa));X('tra',n(ra));X('tea',n(ea));'hx bp oa sa ra'.split(' ').forEach(function(q){F(q,1)});S('hx',!by);O('hx',by?.35:1);S('bp',by);O('bp',by?1:.35);$('[data-g=dm]').setAttribute('transform','rotate('+(by?-90:0)+' 600 170)');X('c1',by?'':L('тепло','heat'));
var d=L(Math.abs(ra-oa).toFixed(1).replace('.',','),Math.abs(ra-oa).toFixed(1))+' K';X('s',by?L('байпас','bypass'):L('рекуперація','heat exchange'));C('s',by?'#5cc8ff':'#f2a04e');X('s2',p===0?L('−7 °C надворі, HRV-D1000(C) на швидкості H','−7 °C outdoors, HRV-D1000(C) at H speed'):p===1?L('літня ніч: надворі прохолодніше','summer night: cooler outside'):p===2?'|T1 − T4| = '+d+(by?' < 5 K':' > 5 K'):(by?'T1 > T4':'T1 ≤ T4'))''', 24, 3
