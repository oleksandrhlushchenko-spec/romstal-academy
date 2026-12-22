/* Midea · Romstal learning platform — shared logic */
/* Адреси та ключі задаються в assets/config.js (ACADEMY_CONFIG); тут значення за замовчуванням. */
var SITE = (function(c){
  c = c || {};
  return {
    ENDPOINT: c.ENDPOINT !== undefined ? c.ENDPOINT : '',
    PASS: c.PASS || 80,
    KP: c.STORAGE_PREFIX || ''   // префікс ключів localStorage даних Академії
  };
})(typeof ACADEMY_CONFIG !== 'undefined' ? ACADEMY_CONFIG : null);

(function(){
  var L = localStorage.getItem('deckLang') || 'uk';
  document.documentElement.lang = L;
  /* Тема: темна за замовчуванням, світла як на Romstal Clima */
  var TH = localStorage.getItem('siteTheme') === 'light' ? 'light' : 'dark';
  document.documentElement.setAttribute('data-theme', TH);
  SITE.theme = function(){ return document.documentElement.getAttribute('data-theme'); };
  SITE.toggleTheme = function(){ var t = SITE.theme()==='light'?'dark':'light'; localStorage.setItem('siteTheme', t); document.documentElement.setAttribute('data-theme', t); };
  SITE.lang = function(){ return document.documentElement.lang; };
  SITE.setLang = function(l){ localStorage.setItem('deckLang', l); document.documentElement.lang = l; document.dispatchEvent(new Event('langchange')); };
  SITE.toggleLang = function(){ SITE.setLang(SITE.lang()==='uk'?'en':'uk'); };

  SITE.user = function(){ try{ return JSON.parse(localStorage.getItem(SITE.KP+'mideaUser')); }catch(e){ return null; } };
  SITE.saveUser = function(u){ localStorage.setItem(SITE.KP+'mideaUser', JSON.stringify(u)); };
  SITE.logout = function(){ localStorage.removeItem(SITE.KP+'mideaUser'); location.reload(); };

  /* 16.12.2026 уроки перенумеровано (спершу VRF і вентиляція, потім ТН, чилери, фанкойли):
     переносимо збережені результати тестів і позиції слайдів на нові номери, один раз */
  if(localStorage.getItem(SITE.KP+'lessonIds') !== '2'){
    var MAP = {7:2, 12:5, 10:6, 11:7, 2:8, 5:9, 6:10, 9:11, 13:12, 14:13, 8:14}, k;
    try{
      var old = JSON.parse(localStorage.getItem(SITE.KP+'mideaResults')) || {}, nr = {};
      for(k in old) nr[MAP[k] !== undefined ? MAP[k] : k] = old[k];
      localStorage.setItem(SITE.KP+'mideaResults', JSON.stringify(nr));
    }catch(e){}
    var pos = {};
    for(k in MAP){ var v = localStorage.getItem(SITE.KP+'slidePos'+k); if(v !== null) pos[MAP[k]] = v; localStorage.removeItem(SITE.KP+'slidePos'+k); }
    for(k in pos) localStorage.setItem(SITE.KP+'slidePos'+k, pos[k]);
    localStorage.setItem(SITE.KP+'lessonIds', '2');
  }

  SITE.results = function(){ try{ return JSON.parse(localStorage.getItem(SITE.KP+'mideaResults')) || {}; }catch(e){ return {}; } };
  SITE.saveResult = function(id, r){
    var all = SITE.results(), prev = all[id] || {attempts:0, best:0};
    r.attempts = prev.attempts + 1;
    r.best = Math.max(prev.best, r.percent);
    r.bestDate = r.percent >= prev.best ? r.date : prev.bestDate;
    all[id] = r; localStorage.setItem(SITE.KP+'mideaResults', JSON.stringify(all));
    return r;
  };
  SITE.lesson = function(id){ for(var i=0;i<LESSONS.length;i++) if(String(LESSONS[i].id)===String(id)) return LESSONS[i]; return null; };
  SITE.param = function(k){ return new URLSearchParams(location.search).get(k); };
  SITE.esc = function(s){ return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];}); };
  SITE.t = function(uk, en){ return '<span class="l-uk">'+uk+'</span><span class="l-en">'+en+'</span>'; };

  /* Надсилання результатів у Google Таблицю. Невідправлені лишаються в черзі і йдуть при наступному відкритті сторінки.
     Кожен запис прибираємо з черги окремо і лише після його власної відправки: нічого не губиться
     і те, що вже в дорозі, не відправляється вдруге. */
  var sending = {}; // запис (JSON) -> Promise відправки, що триває
  function queue(){ try{ return JSON.parse(localStorage.getItem(SITE.KP+'mideaQueue')) || []; }catch(e){ return []; } }
  function saveQueue(q){ localStorage.setItem(SITE.KP+'mideaQueue', JSON.stringify(q)); }
  function sendOne(p){
    var id = JSON.stringify(p);
    if(!sending[id]) sending[id] = fetch(SITE.ENDPOINT, {method:'POST', mode:'no-cors', keepalive:true, headers:{'Content-Type':'text/plain;charset=utf-8'}, body:id})
      .then(function(){ saveQueue(queue().filter(function(x){ return JSON.stringify(x) !== id; })); return true; })
      .catch(function(){ return false; })
      .then(function(ok){ delete sending[id]; return ok; });
    return sending[id];
  }
  SITE.send = function(payload){
    if(payload) saveQueue(queue().concat([payload]));
    if(!SITE.ENDPOINT) return Promise.resolve(false);
    var last = Promise.resolve(false);
    queue().forEach(function(p){ last = sendOne(p); });
    return last; // результат останнього запису, тобто payload, якщо він був
  };

  /* Шапка */
  SITE.header = function(el){
    var u = SITE.user();
    el.innerHTML =
      '<a class="brand" href="index.html"><span class="logo"><img src="assets/romstal-logo.png" alt="Romstal"></span>'+
      '<span class="brand-t">'+SITE.t('<b>Академія Ромстал</b>Навчання для проєктувальників','<b>Romstal Academy</b>Training for HVAC designers')+'</span></a>'+
      '<div class="top-r">'+
      (u ? '<span class="who">'+SITE.esc(u.name)+'</span><button class="pill-btn" id="logout" type="button">'+SITE.t('Вийти','Log out')+'</button>' : '')+
      '<button class="thm" id="thm" type="button" aria-label="Світла / темна тема" title="Світла / темна тема">'+
      '<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'+
      '<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>'+
      '<button class="pill-btn" id="lang" type="button">'+SITE.t('UA · <b>EN</b>','<b>UA</b> · EN')+'</button></div>';
    el.querySelector('#lang').onclick = SITE.toggleLang;
    el.querySelector('#thm').onclick = SITE.toggleTheme;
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

  addEventListener('storage', function(e){ if(e.key==='deckLang' && e.newValue) document.documentElement.lang = e.newValue; if(e.key==='siteTheme') document.documentElement.setAttribute('data-theme', e.newValue==='light'?'light':'dark'); });

  document.addEventListener('DOMContentLoaded', function(){
    var h = document.querySelector('header.top'); if(h) SITE.header(h);
    SITE.send(); // дослати чергу, якщо є
  });
})();
