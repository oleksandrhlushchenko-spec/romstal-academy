(function(){
var q=new URLSearchParams(location.search).get('lang');if(q==='uk'||q==='en')localStorage.setItem('deckLang',q);
if(/static/.test(location.search))document.documentElement.classList.add('static');
var lang=localStorage.getItem('deckLang')||'uk';document.documentElement.lang=lang;
var s=document.getElementById('anim-'+(lang==='en'?'en':'uk'));var sc=document.createElement('script');sc.text=s.textContent;document.body.appendChild(sc);
var slides=[].slice.call(document.querySelectorAll('.slide')),n=slides.length,cur=0;
var FOOT='<span class="l-uk">Урок 1 · Огляд систем Midea VRF</span><span class="l-en">Lesson 1 · Midea VRF overview</span>';
slides.forEach(function(sl,i){if(sl.classList.contains('title')||i===n-1)return;var f=document.createElement('div');f.className='foot';f.innerHTML=FOOT;sl.appendChild(f);});
slides.forEach(function(sl,i){if(i===n-1)return;var l=document.createElement('div');l.className='logo';l.innerHTML='<img src="'+LOGO+'">';sl.appendChild(l);});
var st=document.getElementById('stage');
function fit(){var k=Math.min(innerWidth/1920,innerHeight/1080);st.style.transform='translate(-50%,-50%) scale('+k+')';}
addEventListener('resize',fit);fit();
function fitSvg(sl){sl.querySelectorAll('.ascheme .apop>svg').forEach(function(s){if(s.dataset.fit)return;try{var b=s.getBBox();if(b.width<50)return;var p=12;s.setAttribute('viewBox',(b.x-p)+' '+(b.y-p)+' '+(b.width+2*p)+' '+(b.height+2*p));s.dataset.fit=1}catch(e){}})}
function go(i){cur=Math.max(0,Math.min(n-1,i));slides.forEach(function(sl,j){sl.classList.toggle('active',j===cur)});
 document.getElementById('progress').style.width=((cur+1)/n*100)+'%';document.getElementById('counter').textContent=(cur+1)+' / '+n;var sk=document.getElementById('seek');sk.max=n;sk.value=cur+1;document.getElementById('pg').textContent=(cur+1)+' / '+n;document.getElementById('prev').disabled=cur===0;document.getElementById('next').disabled=cur===n-1;
 requestAnimationFrame(function(){fitSvg(slides[cur])});if(location.hash!=='#'+(cur+1))history.replaceState(null,'','#'+(cur+1));}
go((parseInt(location.hash.slice(1))||1)-1);
document.getElementById('prev').onclick=function(){go(cur-1)};document.getElementById('next').onclick=function(){go(cur+1)};document.getElementById('seek').oninput=function(){go(+this.value-1)};
addEventListener('keydown',function(e){if(e.target.tagName==='INPUT')return;if(['ArrowRight','PageDown',' ','Enter'].indexOf(e.key)>=0){e.preventDefault();go(cur+1)}else if(['ArrowLeft','PageUp','Backspace'].indexOf(e.key)>=0){e.preventDefault();go(cur-1)}else if(e.key==='Home')go(0);else if(e.key==='End')go(n-1);else if(e.key==='l'||e.key==='L')toggle();});
document.getElementById('stage').addEventListener('click',function(e){if(e.target.closest('button,a,.ascheme'))return;go(e.clientX>innerWidth/3?cur+1:cur-1)});
function toggle(){localStorage.setItem('deckLang',lang==='uk'?'en':'uk');location.reload();}
document.getElementById('lang').addEventListener('click',toggle);
addEventListener('hashchange',function(){go((parseInt(location.hash.slice(1))||1)-1)});
})();
