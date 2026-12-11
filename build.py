# -*- coding: utf-8 -*-
"""Baut index.html (eine Seite, 3 Sprachen) aus test-ua.html."""
import re, json, io, os

SRC = 'test-ua.html'
OUT = 'index.html'

h = open(SRC, encoding='utf-8').read()
rows = re.findall(r'(<tr data-q="(\d+)".*?</tr>)', h, re.S)

def norm(s):
    s = re.sub(r'<[^>]+>', '', s)
    s = s.replace('&nbsp;', ' ').replace('&amp;', '&')
    return re.sub(r'\s+', ' ', s).strip()

items = []
problems = []
for tr, q in rows:
    strong = re.search(r'<strong>(.*?)</strong>', tr, re.S).group(1)
    em = re.search(r'<em>(.*?)</em>', tr, re.S)
    note = re.search(r'<span class="q-note">(.*?)</span>', tr, re.S)

    st = norm(strong)
    de, en = (st.split(' / ', 1) + [''])[:2] if ' / ' in st else (st, '')
    uk = norm(em.group(1)) if em else ''

    nd = ne = nu = ''
    if note:
        parts = [p.strip() for p in norm(note.group(1)).split(' / ')]
        if len(parts) == 3:
            nd, ne, nu = parts
        elif len(parts) == 2:
            nd, ne = parts
            problems.append((q, 'note 2 parts', parts))
        else:
            nd = parts[0]
            problems.append((q, 'note %d parts' % len(parts), parts))

    if not (de and en and uk):
        problems.append((q, 'title incomplete', (de[:20], en[:20], uk[:20])))

    items.append({'q': int(q), 'de': de, 'en': en, 'uk': uk,
                  'nd': nd, 'ne': ne, 'nu': nu})

items.sort(key=lambda x: x['q'])
print('items', len(items), 'problems', len(problems))
for p in problems[:10]:
    print('  !', p)

assert [i['q'] for i in items] == list(range(1, 41)), 'question numbers broken'

DATA = json.dumps(items, ensure_ascii=False, indent=0)

HTML = r"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Infinity Braves - Screening Neurodivergenz</title>
<link rel="stylesheet" href="assets/fonts.css">
<style>
:root{
 --cyan:#00aeef; --magenta:#ec008c; --orange:#f6921e; --purple:#635e96;
 --navy:#1a2b3c; --red:#e53935; --green:#43a047; --amber:#f9a825;
 --bg:#fdfdfd; --grey:#5d6b7a; --line:#e3e7ec;
 --adhd:#00aeef; --asd:#635e96; --dys:#8a73b3; --disc:#f6921e; --dcd:#f26522;
 --ptsd:#ec008c; --anx:#008ebf; --ocd:#4d4d4d; --sen:#00a3a3;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:#222;font-family:'Outfit',-apple-system,'Segoe UI',Roboto,sans-serif;line-height:1.45}
header{background:linear-gradient(135deg,#00aeef,#635e96,#ec008c);color:#fff;padding:18px 16px}
.wrap{max-width:900px;margin:0 auto}
header h1{margin:0;font-size:1.3rem;letter-spacing:.16em;font-weight:900}
header p{margin:4px 0 0;font-size:.9rem;opacity:.92}
.langbar{display:flex;gap:6px;margin-top:12px;flex-wrap:wrap}
.langbar button{cursor:pointer;border:1px solid rgba(255,255,255,.6);background:rgba(255,255,255,.14);color:#fff;
 font:inherit;font-size:.85rem;font-weight:600;padding:5px 14px;border-radius:20px}
.langbar button.on{background:#fff;color:var(--navy);border-color:#fff}
main{padding:18px 16px 40px}
.intro{background:#f5f7fa;border-left:4px solid var(--cyan);border-radius:10px;padding:12px 14px;margin:16px 0;font-size:.95rem}
.intro strong{color:var(--navy)}
h2.sec{font-size:.95rem;text-transform:uppercase;letter-spacing:.06em;margin:26px 0 8px;padding:6px 10px;border-radius:6px;color:#fff}
table{width:100%;border-collapse:collapse;font-size:.95rem}
tr.q{border-bottom:1px solid var(--line)}
td.num{width:34px;color:var(--grey);font-size:.85rem;vertical-align:top;padding:10px 0}
td.txt{padding:10px 8px 10px 0;vertical-align:top}
td.txt .hint{display:block;color:var(--grey);font-size:.83rem;margin-top:2px}
td.ans{width:230px;padding:8px 0;vertical-align:top}
.opts{display:flex;gap:4px}
.opts label{flex:1;text-align:center;border:1px solid var(--line);border-radius:6px;padding:6px 2px;font-size:.8rem;cursor:pointer;background:#fff}
.opts input{position:absolute;opacity:0;pointer-events:none}
.opts input:checked + span{color:#fff}
.opts label:has(input:checked){border-color:transparent}
.opts label:has(input[value="1"]:checked){background:#78909c}
.opts label:has(input[value="2"]:checked){background:var(--amber)}
.opts label:has(input[value="3"]:checked){background:var(--red)}
.progress{position:sticky;bottom:0;background:#fff;border-top:1px solid var(--line);padding:8px 16px;
 font-size:.85rem;color:var(--grey);display:flex;justify-content:space-between;align-items:center;gap:10px}
.progress b{color:var(--navy)}
button.main{border:0;border-radius:22px;padding:10px 20px;font:inherit;font-weight:700;color:#fff;
 background:linear-gradient(135deg,#00aeef,#635e96);cursor:pointer}
button.main[disabled]{opacity:.45;cursor:default}
#results{display:none;margin-top:26px;border:1px solid var(--line);border-radius:14px;padding:18px}
#results.on{display:block}
.res-row{margin:10px 0}
.res-head{display:flex;justify-content:space-between;font-size:.9rem;font-weight:600}
.res-head span.k{font-weight:700}
.track{height:9px;background:#eceff1;border-radius:5px;overflow:hidden;margin-top:4px}
.fill{height:100%;width:0;border-radius:5px;transition:width .5s}
.lvl-high{color:var(--red)} .lvl-mid{color:#b26a00} .lvl-low{color:#2e7d32}
.warnbox{border:2px solid var(--navy);border-radius:10px;padding:10px 12px;margin:16px 0;font-size:.9rem}
details{margin:18px 0;font-size:.9rem}
summary{cursor:pointer;font-weight:700;color:var(--navy)}
details table{font-size:.82rem;margin-top:8px}
details td,details th{border-bottom:1px solid var(--line);padding:5px 6px;text-align:left;vertical-align:top}
footer{border-top:1px solid var(--line);padding:16px;text-align:center;font-size:.85rem;color:var(--grey)}
footer a{color:#0079a8;font-weight:600;text-decoration:none;margin:0 8px}
@media print{
 header{background:#fff;color:#000;border-bottom:2px solid #000}
 .langbar,#bar,.progress,details,footer{display:none!important}
 body{font-size:10pt}
 #results{border:1px solid #000;page-break-before:always}
 tr.q{page-break-inside:avoid}
}
</style>
</head>
<body>
<header><div class="wrap">
 <h1>INFINITY BRAVES</h1>
 <p id="tagline"></p>
 <div class="langbar" id="langbar">
  <button data-lang="de">Deutsch</button>
  <button data-lang="en">English</button>
  <button data-lang="uk">Українська</button>
 </div>
</div></header>

<main class="wrap">
 <div class="intro" id="intro"></div>
 <div id="quiz"></div>

 <div id="results">
  <h2 style="margin:0 0 4px;font-size:1.05rem" id="resTitle"></h2>
  <div id="resList"></div>
  <div class="warnbox" id="resWarn"></div>
  <div id="resRights"></div>
  <details id="whyBox">
   <summary id="whyTitle"></summary>
   <div id="whyBody"></div>
  </details>
 </div>
</main>

<div class="progress"><span id="progText"></span><button class="main" id="bar" disabled></button></div>

<footer>
 <a href="impressum.html">Impressum</a> ·
 <a href="impressum.html#datenschutz">Datenschutz</a> ·
 <a href="impressum.html#privacy">Privacy</a>
</footer>

<script>
const QS = __DATA__;

const BLOCKS = [
 {id:'adhd', qs:[1,2,3,4,5],  color:'--adhd',  ref:'ASRS-v1.1 (Part A)', refRule:'4 von 6', pct:0.6},
 {id:'asd',  qs:[6,7,8,9,10], color:'--asd',   ref:'AQ-10', refRule:'6 von 10', pct:0.6},
 {id:'dys',  qs:[11,12,13,14,15], color:'--dys', ref:'Adult Dyslexia Checklist', refRule:'-', pct:0.6},
 {id:'disc', qs:[16,17,18,19,20], color:'--disc', ref:'-', refRule:'-', pct:0.6},
 {id:'dcd',  qs:[21,22,23,24], color:'--dcd', ref:'ADC (Dyspraxie, Erwachsene)', refRule:'-', pct:0.6},
 {id:'ptsd', qs:[25,26,27,28], color:'--ptsd', ref:'PC-PTSD-5', refRule:'3 von 5', pct:0.6},
 {id:'anx',  qs:[29,30,31,32], color:'--anx',  ref:'GAD-7', refRule:'ab 10 von 21', pct:0.6},
 {id:'ocd',  qs:[33,34,35,36], color:'--ocd',  ref:'OCI-R', refRule:'ab 21 von 72', pct:0.6},
 {id:'sen',  qs:[37,38,39,40], color:'--sen',  ref:'GSQ', refRule:'oberes Quartil', pct:0.6}
];

const T = {
 de: {
  tagline:'Screening auf Neurodivergenz · kostenlos · anonym',
  intro:'<strong>40 Fragen, etwa 6 Minuten.</strong> Der Test ersetzt keine Diagnose. Er zeigt dir nur, in welchen Bereichen es Sinn macht, weiterzuschauen. Deine Antworten bleiben im Browser und werden nirgendwo gespeichert.',
  secNames:{adhd:'ADHS',asd:'Autismus-Spektrum',dys:'Dyslexie',disc:'Dyskalkulie',dcd:'Dyspraxie',ptsd:'Trauma / C-PTSD',anx:'Angststörung',ocd:'Zwangsstörung',sen:'Sensorische Verarbeitung'},
  ans:['Nein','Manchmal','Ja'],
  prog:n=>n+' von 40 beantwortet', btn:'Auswertung ansehen', done:'Auswertung',
  resTitle:'Dein Ergebnis',
  lv:{high:'Starke Hinweise',mid:'Hinweise vorhanden',low:'Geringe Hinweise'},
  count:(y,s,n)=>y+' von '+n+' mit "Ja"',
  warn:'<strong>Das ist keine Diagnose.</strong> Ein Screening zeigt nur eine Richtung. Für eine Diagnose brauchst du eine Ärztin, einen Arzt oder eine Psychotherapeutin. Bei akuten Beschwerden: 116117, im Notfall 112.',
  why:'Warum diese Schwellen?',
  whyIntro:'Die Schwellen sind an die Zählregeln etablierter Screenings angelehnt. <strong>Dieser Test selbst ist nicht validiert.</strong> Die Werte sind vorläufig und werden angepasst, sobald eigene Daten vorliegen.',
  whyHead:['Bereich','angelehnt an','Zählregel dort','Schwelle hier'],
  howTo:'So entsteht eine echte Validierung: 1) mindestens 100 Personen füllen den Test aus. 2) Ein Teil von ihnen hat später eine klinische Diagnose. 3) Man vergleicht: Wie oft lag der Test richtig (Sensitivität) und wie oft alarmiert er ohne Grund (falsch positiv). Danach werden die Schwellen verschoben. Bis dahin sind sie Schätzungen.',
  rights:'<strong>Mit einer offiziellen Diagnose bekommst du Rechte:</strong> Nachteilsausgleich, Schutz vor Kündigung, Hilfsmittel, Therapie über die Krankenkasse. Das gilt für alle in Deutschland, unabhängig von der Staatsangehörigkeit.'
 },
 en: {
  tagline:'Neurodivergence screening · free · anonymous',
  intro:'<strong>40 questions, about 6 minutes.</strong> This is not a diagnosis. It only shows in which areas it makes sense to look further. Your answers stay in the browser and are not stored anywhere.',
  secNames:{adhd:'ADHD',asd:'Autism spectrum',dys:'Dyslexia',disc:'Dyscalculia',dcd:'Dyspraxia',ptsd:'Trauma / C-PTSD',anx:'Anxiety',ocd:'OCD',sen:'Sensory processing'},
  ans:['No','Sometimes','Yes'],
  prog:n=>n+' of 40 answered', btn:'See result', done:'Result',
  resTitle:'Your result',
  lv:{high:'Strong indication',mid:'Some indication',low:'Little indication'},
  count:(y,s,n)=>y+' of '+n+' answered "Yes"',
  warn:'<strong>This is not a diagnosis.</strong> A screening only shows a direction. For a diagnosis you need a doctor or a psychotherapist. In acute distress call 116117, in an emergency 112.',
  why:'Why these thresholds?',
  whyIntro:'The thresholds follow the counting rules of established screeners. <strong>This test itself is not validated.</strong> The values are provisional and will be adjusted once own data exist.',
  whyHead:['Area','based on','rule there','threshold here'],
  howTo:'How real validation works: 1) at least 100 people complete the test. 2) Some of them later receive a clinical diagnosis. 3) You compare: how often the test was right (sensitivity) and how often it alarmed without reason (false positives). Then the thresholds move. Until then they are estimates.',
  rights:'<strong>An official diagnosis gives you rights:</strong> workplace adjustments, protection from dismissal, aids, therapy covered by health insurance. This applies to everyone in Germany, regardless of citizenship.'
 },
 uk: {
  tagline:'Скринінг нейровідмінності · безкоштовно · анонімно',
  intro:'<strong>40 питань, приблизно 6 хвилин.</strong> Це не діагноз. Тест лише показує, у яких сферах має сенс дивитися далі. Відповіді залишаються у браузері й ніде не зберігаються.',
  secNames:{adhd:'СДУГ',asd:'Аутистичний спектр',dys:'Дислексія',disc:'Дискалькулія',dcd:'Диспраксія',ptsd:'Травма / К-ПТСР',anx:'Тривожність',ocd:'ОКР',sen:'Сенсорна обробка'},
  ans:['Ні','Іноді','Так'],
  prog:n=>n+' з 40 відповідей', btn:'Показати результат', done:'Результат',
  resTitle:'Твій результат',
  lv:{high:'Сильні ознаки',mid:'Є ознаки',low:'Мало ознак'},
  count:(y,s,n)=>y+' з '+n+' відповідей "Так"',
  warn:'<strong>Це не діагноз.</strong> Скринінг показує лише напрямок. Для діагнозу потрібен лікар або психотерапевт. При гострих станах: 116117, у невідкладному випадку 112.',
  why:'Чому такі пороги?',
  whyIntro:'Пороги орієнтуються на правила підрахунку відомих скринінгів. <strong>Цей тест сам не валідований.</strong> Значення попередні й будуть змінені, коли з’являться власні дані.',
  whyHead:['Сфера','орієнтир','правило там','поріг тут'],
  howTo:'Як робиться справжня валідація: 1) щонайменше 100 людей проходять тест. 2) Частина з них пізніше отримує клінічний діагноз. 3) Порівнюють: як часто тест мав рацію (чутливість) і як часто тривожив без причини (хибно позитивні). Після цього пороги зсувають. До того це оцінки.',
  rights:'<strong>З офіційним діагнозом ти отримуєш права:</strong> компенсацію недоліків, захист від звільнення, допоміжні засоби, терапію від страховки. Це діє для всіх у Німеччині незалежно від громадянства.'
 }
};

let LANG = 'de';

function val(n){
 const el = document.querySelector('input[name="q'+n+'"]:checked');
 return el ? parseInt(el.value,10) : 0;
}
function answered(){
 let c=0; for(let i=1;i<=40;i++) if(document.querySelector('input[name="q'+i+'"]:checked')) c++;
 return c;
}
function needHigh(n){ return Math.ceil(0.6*n); }

function levelOf(b){
 let y=0,s=0,sum=0;
 b.qs.forEach(function(q){ const v=val(q); sum+=v; if(v===3)y++; else if(v===2)s++; });
 const need=needHigh(b.qs.length);
 let lv='low';
 if(y>=need) lv='high';
 else if(y>=2 || (y+s)>=need) lv='mid';
 return {y:y,s:s,sum:sum,need:need,lv:lv,n:b.qs.length};
}

function render(){
 const t=T[LANG];
 document.documentElement.lang = LANG;
 document.getElementById('tagline').textContent = t.tagline;
 document.getElementById('intro').innerHTML = t.intro;
 document.getElementById('resTitle').textContent = t.resTitle;
 document.getElementById('resWarn').innerHTML = t.warn;
 document.getElementById('resRights').innerHTML = t.rights;
 document.getElementById('whyTitle').textContent = t.why;
 document.getElementById('whyBody').innerHTML = whyHtml(t);

 document.querySelectorAll('#langbar button').forEach(function(b){
   b.classList.toggle('on', b.dataset.lang===LANG);
 });

 const quiz=document.getElementById('quiz');
 quiz.innerHTML='';
 BLOCKS.forEach(function(b){
   const h=document.createElement('h2');
   h.className='sec';
   h.style.background='var('+b.color+')';
   h.textContent=t.secNames[b.id]+' ('+b.qs[0]+'-'+b.qs[b.qs.length-1]+')';
   quiz.appendChild(h);
   const tb=document.createElement('table');
   b.qs.forEach(function(qn){
     const it=QS[qn-1];
     const tr=document.createElement('tr'); tr.className='q';
     const txt = LANG==='uk'? it.uk : (LANG==='en'? it.en : it.de);
     const hint = LANG==='uk'? it.nu : (LANG==='en'? it.ne : it.nd);
     tr.innerHTML='<td class="num">'+qn+'</td>'+
       '<td class="txt">'+esc(txt)+'</td>'+
       '<td class="ans"><div class="opts">'+
        [1,2,3].map(function(v){
          return '<label><input type="radio" name="q'+qn+'" value="'+v+'">'+
                 '<span>'+esc(t.ans[v-1])+'</span></label>';
        }).join('')+'</div></td>';
     tb.appendChild(tr);
   });
   quiz.appendChild(tb);
 });
 quiz.querySelectorAll('input[type=radio]').forEach(function(r){
   r.addEventListener('change', update);
 });
 update();
}
function whyHtml(t){
 let rows=BLOCKS.map(function(b){
   const n=b.qs.length, need=needHigh(n);
   return '<tr><td>'+t.secNames[b.id]+'</td><td>'+b.ref+'</td><td>'+b.refRule+'</td><td>'+need+' von '+n+'</td></tr>';
 }).join('');
 return '<p>'+t.whyIntro+'</p><table><thead><tr>'+
   t.whyHead.map(function(x){return '<th>'+x+'</th>';}).join('')+
   '</tr></thead><tbody>'+rows+'</tbody></table><p style="margin-top:10px">'+t.howTo+'</p>';
}
function esc(s){ return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }

function update(){
 const t=T[LANG];
 const n=answered();
 document.getElementById('progText').innerHTML='<b>'+n+'</b>/40 · '+t.prog(n);
 const btn=document.getElementById('bar');
 btn.disabled = n<40;
 btn.textContent = t.btn;

 if(n<40){ document.getElementById('results').classList.remove('on'); return; }
 const list=document.getElementById('resList');
 list.innerHTML='';
 BLOCKS.forEach(function(b){
   const r=levelOf(b);
   const pct=Math.round(((r.y + 0.5*r.s)/r.n)*100);
   const color = r.lv==='high' ? 'var(--red)' : (r.lv==='mid' ? 'var(--amber)' : 'var(--green)');
   const div=document.createElement('div');
   div.className='res-row';
   div.innerHTML='<div class="res-head"><span>'+esc(t.secNames[b.id])+'</span>'+
     '<span class="k lvl-'+r.lv+'">'+t.lv[r.lv]+' · '+t.count(r.y,r.s,r.n)+'</span></div>'+
     '<div class="track"><div class="fill" style="background:'+color+'"></div></div>';
   list.appendChild(div);
   div.querySelector('.fill').style.width = pct+'%';
 });
 document.getElementById('results').classList.add('on');
}

document.getElementById('langbar').addEventListener('click', function(e){
 const b=e.target.closest('button'); if(!b) return;
 const l=b.dataset.lang; if(l===LANG) return;
 const answers={};
 for(let i=1;i<=40;i++){ const el=document.querySelector('input[name="q'+i+'"]:checked'); if(el) answers[i]=el.value; }
 LANG=l;
 render();
 for(const k in answers){
   const el=document.querySelector('input[name="q'+k+'"][value="'+answers[k]+'"]');
   if(el){ el.checked=true; }
 }
 update();
});

document.getElementById('bar').addEventListener('click', function(){
 document.getElementById('results').scrollIntoView({behavior:'smooth'});
});

(function(){
 const nav=(navigator.language||'de').slice(0,2).toLowerCase();
 LANG = nav==='uk' ? 'uk' : (nav==='de' ? 'de' : 'en');
 render();
})();
</script>
</body>
</html>
"""

html = HTML.replace('__DATA__', DATA)
open(OUT, 'w', encoding='utf-8', newline='\n').write(html)
print('written', OUT, os.path.getsize(OUT), 'bytes')
