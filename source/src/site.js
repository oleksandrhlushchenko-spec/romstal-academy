/* Midea · Romstal learning platform — shared logic */
var SITE = {
  // URL веб-додатка Google Apps Script (див. apps-script/README.md). Порожньо = результати лише в браузері.
  ENDPOINT: 'https://script.google.com/macros/s/AKfycbwKLfKMOJc8VIRgQhV7362dHoa53YOjLW8UZz2nqfHMh8ug1rcw-3uq7g91zerQNJxhMA/exec',
  PASS: 80
};

(function(){
  var L = localStorage.getItem('deckLang') || 'uk';
  document.documentElement.lang = L;
  SITE.lang = function(){ return document.documentElement.lang; };
  SITE.setLang = function(l){ localStorage.setItem('deckLang', l); document.documentElement.lang = l; document.dispatchEvent(new Event('langchange')); };
  SITE.toggleLang = function(){ SITE.setLang(SITE.lang()==='uk'?'en':'uk'); };

  SITE.user = function(){ try{ return JSON.parse(localStorage.getItem('mideaUser')); }catch(e){ return null; } };
  SITE.saveUser = function(u){ localStorage.setItem('mideaUser', JSON.stringify(u)); };
  SITE.logout = function(){ localStorage.removeItem('mideaUser'); location.reload(); };

  SITE.results = function(){ try{ return JSON.parse(localStorage.getItem('mideaResults')) || {}; }catch(e){ return {}; } };
  SITE.saveResult = function(id, r){
    var all = SITE.results(), prev = all[id] || {attempts:0, best:0};
    r.attempts = prev.attempts + 1;
    r.best = Math.max(prev.best, r.percent);
    r.bestDate = r.percent >= prev.best ? r.date : prev.bestDate;
    all[id] = r; localStorage.setItem('mideaResults', JSON.stringify(all));
    return r;
  };
  SITE.lesson = function(id){ for(var i=0;i<LESSONS.length;i++) if(String(LESSONS[i].id)===String(id)) return LESSONS[i]; return null; };
  SITE.param = function(k){ return new URLSearchParams(location.search).get(k); };
  SITE.esc = function(s){ return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];}); };
  SITE.t = function(uk, en){ return '<span class="l-uk">'+uk+'</span><span class="l-en">'+en+'</span>'; };

  /* Надсилання результатів у Google Таблицю; невідправлені зберігаються і відправляються пізніше */
  SITE.send = function(payload){
    var q; try{ q = JSON.parse(localStorage.getItem('mideaQueue')) || []; }catch(e){ q = []; }
    if(payload) q.push(payload);
    localStorage.setItem('mideaQueue', JSON.stringify(q));
    if(!SITE.ENDPOINT || !q.length) return Promise.resolve(false);
    return Promise.all(q.map(function(p){
      return fetch(SITE.ENDPOINT, {method:'POST', mode:'no-cors', headers:{'Content-Type':'text/plain;charset=utf-8'}, body:JSON.stringify(p)});
    })).then(function(){ localStorage.setItem('mideaQueue','[]'); return true; })
      .catch(function(){ return false; });
  };

  /* Шапка */
  SITE.header = function(el){
    var u = SITE.user();
    el.innerHTML =
      '<a class="brand" href="index.html"><span class="logo"><img src="assets/romstal-logo.png" alt="Romstal"></span>'+
      '<span class="brand-t">'+SITE.t('<b>Академія Ромстал</b>Навчання для проєктувальників','<b>Romstal Academy</b>Training for HVAC designers')+'</span></a>'+
      '<div class="top-r">'+
      (u ? '<span class="who">'+SITE.esc(u.name)+'</span><button class="pill-btn" id="logout" type="button">'+SITE.t('Вийти','Log out')+'</button>' : '')+
      '<button class="pill-btn" id="lang" type="button">'+SITE.t('UA · <b>EN</b>','<b>UA</b> · EN')+'</button></div>';
    el.querySelector('#lang').onclick = SITE.toggleLang;
    var lo = el.querySelector('#logout'); if(lo) lo.onclick = SITE.logout;
  };

  /* Форма входу: ім'я, компанія, email */
  SITE.loginForm = function(el, done){
    el.innerHTML =
      '<div class="panel"><h3>'+SITE.t('Представтеся, будь ласка','Please introduce yourself')+'</h3>'+
      '<p class="sub" style="font-size:15px;margin-bottom:16px">'+SITE.t('Дані потрібні, щоб зарахувати результат тесту та видати сертифікат.','We need this to record your test result and issue a certificate.')+'</p>'+
      '<label class="field">'+SITE.t('Ім’я та прізвище','Full name')+'<input id="u-name" autocomplete="name"></label>'+
      '<label class="field">'+SITE.t('Компанія','Company')+'<input id="u-co" autocomplete="organization"></label>'+
      '<label class="field">Email<input id="u-mail" type="email" autocomplete="email"></label>'+
      '<p class="err" id="u-err">'+SITE.t('Заповніть ім’я та коректний email.','Please enter your name and a valid email.')+'</p>'+
      '<button class="btn" id="u-go" type="button">'+SITE.t('Продовжити','Continue')+'</button></div>';
    el.querySelector('#u-go').onclick = function(){
      var u = {name: el.querySelector('#u-name').value.trim(), company: el.querySelector('#u-co').value.trim(), email: el.querySelector('#u-mail').value.trim().toLowerCase()};
      if(u.name.length < 2 || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(u.email)){ el.querySelector('#u-err').style.display='block'; return; }
      SITE.saveUser(u); done(u);
    };
  };

  addEventListener('storage', function(e){ if(e.key==='deckLang' && e.newValue) document.documentElement.lang = e.newValue; });

  document.addEventListener('DOMContentLoaded', function(){
    var h = document.querySelector('header.top'); if(h) SITE.header(h);
    SITE.send(); // дослати чергу, якщо є
  });
})();
