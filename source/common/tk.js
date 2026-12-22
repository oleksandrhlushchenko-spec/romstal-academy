/* Анімації технологій: TK(id, секунди циклу, етапів, кадр для PDF, малювання) */
function TK(id,D,n,still,draw){var sl=document.querySelector('[data-tk='+id+']'),v=sl.querySelector('.d'),memo={};
var $=function(s){return memo[s]||(memo[s]=v.querySelector(s))},Q=function(s){return memo['*'+s]||(memo['*'+s]=[].slice.call(v.querySelectorAll(s)))};
var L=function(a,b){return document.documentElement.lang==='en'?b:a},off={},dt=0,t=0,last=0;
var X=function(k,s){var e=$('[data-t="'+k+'"]');s=''+s;if(e&&e._s!==s)e.textContent=e._s=s},C=function(k,c){$('[data-t="'+k+'"]').style.fill=c},BC=function(k,c){$('[data-b="'+k+'"]').setAttribute('fill',c)};
var W=function(k,x){var e=$('[data-b="'+k+'"]');if(!e._w)e._w=+e.getAttribute('width');e.setAttribute('width',(e._w*Math.max(0,Math.min(1,x))).toFixed(1))};
var F=function(k,s){off[k]=(off[k]||0)-dt*24*s;var o=(off[k]%2610).toFixed(1);Q('[data-f="'+k+'"] .fl').forEach(function(e){e.style.strokeDashoffset=o})},O=function(k,o){Q('[data-f="'+k+'"]').forEach(function(e){e.style.opacity=o})},S=function(k,on){Q('[data-f="'+k+'"] .fl').forEach(function(e){e.style.opacity=on?1:0})};
var A=function(k,o){$('[data-o="'+k+'"]').setAttribute('opacity',(+o).toFixed(2))};
var P=function(k,x0,w,to,f,step,from){var s='',N=90,a=from||0;for(var i=0;i<=N;i++){var q=i/N;if(q<a)continue;if(q>to)break;s+=(s?'L':'M')+(x0+w*q).toFixed(1)+' '+f(q).toFixed(1)}$('[data-p="'+k+'"]').setAttribute('d',s)};
var st=[].slice.call(sl.querySelectorAll('.tkb'));
function go(){var p=Math.min(n-1,Math.floor(t/D*n)),u=t/D*n-p;draw({p:p,u:u,t:t,D:D,dt:dt,$:$,Q:Q,L:L,X:X,C:C,BC:BC,W:W,F:F,O:O,S:S,A:A,P:P,sl:sl});st.forEach(function(e,k){e.classList.toggle('on',k===p);e.firstChild.style.width=k===p?(u*100).toFixed(1)+'%':0})}
st.forEach(function(e,k){e.onclick=function(v){v.stopPropagation();e.blur();t=k*D/n+.01;dt=0;go()}});
var quiet=/static/.test(location.search)||matchMedia('(prefers-reduced-motion:reduce)').matches;
function tick(x){requestAnimationFrame(tick);if(!sl.classList.contains('active')){last=0;return}dt=last?Math.min(.05,(x-last)/1000):0;last=x;t=(t+dt)%D;go()}
sl.seek=function(x){t=x;dt=0;go()};t=quiet?still:0;go();new MutationObserver(go).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});if(!quiet)requestAnimationFrame(tick)}
