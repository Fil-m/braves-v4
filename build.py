# -*- coding: utf-8 -*-
"""v6: 4 validierte Screener (ASRS Part A, AQ-10, GAD-7, PC-PTSD-5)
+ 4 vorläufige Bereiche (Dyslexie, Dyskalkulie, Dyspraxie, Sensorik).
Erzeugt index.html. Quelle der vorläufigen Items: bisheriges index.html (QS)."""
import re, json, os

SRC = 'index.html'

# ---------- vorläufige Items: Cache bevorzugen ----------
CACHE = 'assets/items_provisional.json'
if os.path.exists(CACHE):
    OLD = json.load(open(CACHE, encoding='utf-8'))
else:
    raw = open(SRC, encoding='utf-8').read()
    m = re.search(r'const QS = (\[.*?\]);\s*\n', raw, re.S)
    OLD = json.loads(m.group(1))
    json.dump(OLD, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False)
by_q = {o['q']: o for o in OLD}
KEEP = {  # alte Nummern -> neuer Block
    'dys':  [11, 12, 13, 14, 15],
    'disc': [16, 17, 18, 19, 20],
    'dcd':  [21, 22, 23, 24],
    'sen':  [37, 38, 39, 40],
}

# ---------- validierte Instrumente ----------
# Antwortskalen
S_ASRS = [(1, 'Nie', 'Never', 'Ніколи'), (2, 'Selten', 'Rarely', 'Рідко'),
          (3, 'Manchmal', 'Sometimes', 'Іноді'), (4, 'Oft', 'Often', 'Часто'),
          (5, 'Sehr oft', 'Very often', 'Дуже часто')]
S_AQ = [(1, 'Stimme voll zu', 'Definitely agree', 'Цілком згоден'),
        (2, 'Stimme eher zu', 'Slightly agree', 'Скоріше згоден'),
        (3, 'Stimme eher nicht zu', 'Slightly disagree', 'Скоріше не згоден'),
        (4, 'Stimme gar nicht zu', 'Definitely disagree', 'Зовсім не згоден')]
S_GAD = [(0, 'Überhaupt nicht', 'Not at all', 'Зовсім ні'),
         (1, 'An einzelnen Tagen', 'Several days', 'Кілька днів'),
         (2, 'An mehr als der Hälfte der Tage', 'More than half the days', 'Більше половини днів'),
         (3, 'Beinahe jeden Tag', 'Nearly every day', 'Майже щодня')]
S_YESNO = [(0, 'Nein', 'No', 'Ні'), (1, 'Ja', 'Yes', 'Так')]
S_PROV = [(1, 'Nein', 'No', 'Ні'), (2, 'Manchmal', 'Sometimes', 'Іноді'), (3, 'Ja', 'Yes', 'Так')]

ASRS = [
    ("Wie oft hast du Schwierigkeiten, die letzten Details eines Projekts abzuschließen, wenn die schwierigen Teile erledigt sind?",
     "How often do you have trouble wrapping up the final details of a project, once the challenging parts have been done?",
     "Як часто вам важко довести до кінця останні деталі проєкту, коли складна частина вже зроблена?", True),
    ("Wie oft fällt es dir schwer, Dinge zu ordnen, wenn eine Aufgabe Organisation verlangt?",
     "How often do you have difficulty getting things in order when you have to do a task that requires organization?",
     "Як часто вам важко впорядкувати справи, коли завдання потребує організації?", True),
    ("Wie oft vergisst du Termine oder Verpflichtungen?",
     "How often do you have problems remembering appointments or obligations?",
     "Як часто ви забуваєте про зустрічі або зобов'язання?", True),
    ("Wie oft passiert es dir in einem Gespräch, dass du die Sätze anderer beendest, bevor sie selbst fertig sind?",
     "When you're in a conversation, how often do you find yourself finishing the sentences of the people you are talking to, before they can finish them themselves?",
     "Як часто в розмові ви закінчуєте речення співрозмовника, перш ніж він встиг це зробити сам?", False),
    ("Wie oft fällt es dir schwer abzuwarten, bis du an der Reihe bist?",
     "How often do you have difficulty waiting your turn in situations when turn taking is required?",
     "Як часто вам важко дочекатися своєї черги, коли треба дотримуватися черговості?", False),
    ("Wie oft unterbrichst du andere, wenn diese beschäftigt sind?",
     "How often do you interrupt others when they are busy?",
     "Як часто ви перебиваєте інших, коли вони зайняті?", False),
]

AQ10 = [
    ("Ich bemerke oft kleine Geräusche, die andere nicht wahrnehmen.",
     "I often notice small sounds when others do not.",
     "Я часто помічаю дрібні звуки, яких інші не чують.", 1),
    ("Ich konzentriere mich meist mehr auf das Gesamtbild als auf die kleinen Details.",
     "I usually concentrate more on the whole picture, rather than the small details.",
     "Я зазвичай більше зосереджуюсь на загальній картині, а не на дрібницях.", -1),
    ("Es fällt mir leicht, mehrere Dinge gleichzeitig zu tun.",
     "I find it easy to do more than one thing at once.",
     "Мені легко робити кілька справ одночасно.", -1),
    ("Wenn ich unterbrochen werde, kann ich sehr schnell zu meiner Tätigkeit zurückkehren.",
     "If there is an interruption, I can switch back to what I was doing very quickly.",
     "Якщо мене перервали, я дуже швидко повертаюся до того, що робив.", -1),
    ("Es fällt mir leicht, zwischen den Zeilen zu lesen, wenn jemand mit mir spricht.",
     "I find it easy to 'read between the lines' when someone is talking to me.",
     "Мені легко читати між рядків, коли зі мною говорять.", -1),
    ("Ich merke, wenn jemandem, der mir zuhört, langweilig wird.",
     "I know how to tell if someone listening to me is getting bored.",
     "Я помічаю, коли тому, хто мене слухає, стає нудно.", -1),
    ("Wenn ich eine Geschichte lese, fällt es mir schwer zu erkennen, was die Figuren beabsichtigen.",
     "When I'm reading a story I find it difficult to work out the characters' intentions.",
     "Коли я читаю історію, мені важко зрозуміти наміри персонажів.", 1),
    ("Ich sammle gern Informationen über Kategorien von Dingen (z. B. Automarken, Vogelarten, Zugtypen, Pflanzenarten).",
     "I like to collect information about categories of things (e.g. types of car, types of bird, types of train, types of plant etc).",
     "Я люблю збирати інформацію про категорії речей (наприклад, марки авто, види птахів, типи потягів, види рослин).", 1),
    ("Es fällt mir leicht zu erkennen, was jemand denkt oder fühlt, wenn ich sein Gesicht sehe.",
     "I find it easy to work out what someone is thinking or feeling just by looking at their face.",
     "Мені легко зрозуміти, що людина думає чи відчуває, просто дивлячись на її обличчя.", -1),
    ("Es fällt mir schwer, die Absichten anderer Menschen zu erkennen.",
     "I find it difficult to work out people's intentions.",
     "Мені важко зрозуміти наміри інших людей.", 1),
]

GAD7 = [
    ("Nervosität, Angst oder Anspannung", "Feeling nervous, anxious or on edge", "Нервовість, тривога або напруження"),
    ("Nicht aufhören können, sich Sorgen zu machen, oder die Sorgen nicht unter Kontrolle haben", "Not being able to stop or control worrying", "Неможливість припинити або контролювати хвилювання"),
    ("Sich zu viele Sorgen über verschiedene Dinge machen", "Worrying too much about different things", "Надмірне хвилювання через різні речі"),
    ("Schwierigkeiten, sich zu entspannen", "Trouble relaxing", "Труднощі з тим, щоб розслабитися"),
    ("Sich so unruhig fühlen, dass es schwerfällt, still zu sitzen", "Being so restless that it is hard to sit still", "Такий неспокій, що важко всидіти на місці"),
    ("Leicht gereizt oder verärgert sein", "Becoming easily annoyed or irritated", "Легка дратівливість або гнів"),
    ("Angst haben, als ob etwas Schreckliches passieren könnte", "Feeling afraid as if something awful might happen", "Страх, ніби може статися щось жахливе"),
]

PTSD_STEM = ("Manchmal passieren Menschen Dinge, die ungewöhnlich oder besonders erschreckend, schrecklich oder traumatisch sind. "
             "Zum Beispiel: ein schwerer Unfall oder Brand; körperliche oder sexuelle Gewalt oder Missbrauch; ein Erdbeben oder eine Überschwemmung; "
             "ein Krieg; mitansehen, wie jemand getötet oder schwer verletzt wird; der Tod eines nahestehenden Menschen durch Mord oder Suizid. "
             "Hast du jemals etwas Derartiges erlebt?",
             "Sometimes things happen to people that are unusually or especially frightening, horrible, or traumatic. For example: "
             "a serious accident or fire; a physical or sexual assault or abuse; an earthquake or flood; a war; seeing someone be killed or seriously injured; "
             "having a loved one die through homicide or suicide. Have you ever experienced this kind of event?",
             "Іноді з людьми трапляються речі, які є надзвичайно страшними, жахливими або травматичними. Наприклад: серйозна аварія або пожежа; "
             "фізичне чи сексуальне насильство; землетрус або повінь; війна; споглядання вбивства чи тяжкого поранення; смерть близької людини "
             "внаслідок вбивства чи самогубства. Чи траплялося з вами щось подібне?")

PTSD5 = [
    ("Hattest du Albträume von dem Ereignis oder musstest du daran denken, obwohl du es nicht wolltest?",
     "Had nightmares about the event(s) or thought about the event(s) when you did not want to?",
     "Чи були у вас кошмари про цю подію або думки про неї, коли ви цього не хотіли?"),
    ("Hast du stark versucht, nicht daran zu denken, oder hast du Situationen gemieden, die dich daran erinnern?",
     "Tried hard not to think about the event(s) or went out of your way to avoid situations that reminded you of the event(s)?",
     "Чи намагалися ви сильно не думати про це або уникали ситуацій, які нагадували про подію?"),
    ("Warst du ständig auf der Hut, wachsam oder leicht erschreckbar?",
     "Been constantly on guard, watchful, or easily startled?",
     "Чи були ви постійно напоготові, пильними або легко лякалися?"),
    ("Fühltest du dich abgestumpft oder von Menschen, Tätigkeiten oder deiner Umgebung losgelöst?",
     "Felt numb or detached from people, activities, or your surroundings?",
     "Чи відчували ви оніміння або відстороненість від людей, занять чи оточення?"),
    ("Fühltest du dich schuldig oder konntest nicht aufhören, dich selbst oder andere für das Ereignis oder dessen Folgen verantwortlich zu machen?",
     "Felt guilty or unable to stop blaming yourself or others for the event(s) or any problems the event(s) may have caused?",
     "Чи відчували ви провину або не могли перестати звинувачувати себе чи інших за подію або її наслідки?"),
]

items = []
n = 0
for de, en, uk, q1shaded in ASRS:
    n += 1
    items.append({'q': n, 'b': 'adhd', 'de': de, 'en': en, 'uk': uk,
                  'scale': 'asrs', 'rev': 0,
                  'shade': [4, 5] if not q1shaded else [3, 4, 5]})
for de, en, uk, direction in AQ10:
    n += 1
    items.append({'q': n, 'b': 'asd', 'de': de, 'en': en, 'uk': uk,
                  'scale': 'aq', 'rev': direction})
for de, en, uk in GAD7:
    n += 1
    items.append({'q': n, 'b': 'anx', 'de': de, 'en': en, 'uk': uk, 'scale': 'gad'})
n += 1
items.append({'q': n, 'b': 'ptsd', 'de': PTSD_STEM[0], 'en': PTSD_STEM[1], 'uk': PTSD_STEM[2],
              'scale': 'yesno', 'gate': 1})
for de, en, uk in PTSD5:
    n += 1
    items.append({'q': n, 'b': 'ptsd', 'de': de, 'en': en, 'uk': uk, 'scale': 'yesno'})

for blk, olds in KEEP.items():
    for o in olds:
        n += 1
        src = by_q[o]
        items.append({'q': n, 'b': blk, 'de': src['de'], 'en': src['en'], 'uk': src['uk'],
                      'nd': src.get('nd', ''), 'ne': src.get('ne', ''), 'nu': src.get('nu', ''),
                      'scale': 'prov'})

BLOCKS = [
    {'id': 'adhd', 'type': 'asrs', 'color': '#00aeef', 'name': {'de': 'ADHS', 'en': 'ADHD', 'uk': 'СДУГ'},
     'stem': {'de': 'Bitte beantworte die folgenden Fragen für die letzten 6 Monate.',
              'en': 'Please answer the following questions about the last 6 months.',
              'uk': 'Дайте відповіді на наведені питання за останні 6 місяців.'}},
    {'id': 'asd', 'type': 'aq10', 'color': '#635e96', 'name': {'de': 'Autismus-Spektrum', 'en': 'Autism spectrum', 'uk': 'Аутистичний спектр'},
     'stem': {'de': 'Bitte wähle bei jeder Aussage die Antwort, die am besten zu dir passt.',
              'en': 'Please choose the answer that best describes you.',
              'uk': 'Оберіть відповідь, яка найкраще вас описує.'}},
    {'id': 'anx', 'type': 'gad7', 'color': '#008ebf', 'name': {'de': 'Angststörung', 'en': 'Anxiety', 'uk': 'Тривожність'},
     'levels': {'mid': {'de': 'Leichte Angst', 'en': 'Mild anxiety', 'uk': 'Легка тривожність'}},
     'stem': {'de': 'Wie oft fühltest du dich in den letzten 2 Wochen durch die folgenden Probleme beeinträchtigt?',
              'en': 'Over the last 2 weeks, how often have you been bothered by the following problems?',
              'uk': 'Як часто протягом останніх 2 тижнів вас турбували наведені проблеми?'}},
    {'id': 'ptsd', 'type': 'pcptsd', 'color': '#ec008c', 'name': {'de': 'Trauma / PTBS', 'en': 'Trauma / PTSD', 'uk': 'Травма / ПТСР'},
     'stem2': {'de': 'In den letzten 4 Wochen:', 'en': 'In the past month:', 'uk': 'Протягом останнього місяця:'}},
    {'id': 'dys', 'type': 'count', 'color': '#8a73b3', 'name': {'de': 'Dyslexie (vorläufig)', 'en': 'Dyslexia (provisional)', 'uk': 'Дислексія (попередньо)'}},
    {'id': 'disc', 'type': 'count', 'color': '#f6921e', 'name': {'de': 'Dyskalkulie (vorläufig)', 'en': 'Dyscalculia (provisional)', 'uk': 'Дискалькулія (попередньо)'}},
    {'id': 'dcd', 'type': 'count', 'color': '#f26522', 'name': {'de': 'Dyspraxie (vorläufig)', 'en': 'Dyspraxia (provisional)', 'uk': 'Диспраксія (попередньо)'}},
    {'id': 'sen', 'type': 'count', 'color': '#00a3a3', 'name': {'de': 'Sensorik (vorläufig)', 'en': 'Sensory (provisional)', 'uk': 'Сенсорна обробка (попередньо)'}},
]

DATA = json.dumps({'items': items, 'blocks': BLOCKS}, ensure_ascii=False, separators=(',', ':'))
print('items', len(items), 'blocks', len(BLOCKS))

HTML = r"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Infinity Braves - Screening</title>
<meta name="description" content="Kostenloses anonymes Screening in drei Sprachen: ADHS (ASRS), Autismus (AQ-10), Angst (GAD-7), Trauma (PC-PTSD-5) und vier vorläufige Bereiche.">
<link rel="stylesheet" href="assets/fonts.css">
<style>
:root{--navy:#1a2b3c;--red:#e53935;--amber:#f9a825;--green:#43a047;--bg:#fdfdfd;--grey:#5d6b7a;--line:#e3e7ec}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:#222;font-family:'Outfit',-apple-system,'Segoe UI',Roboto,sans-serif;line-height:1.45}
.wrap{max-width:920px;margin:0 auto}
header{background:linear-gradient(135deg,#00aeef,#635e96,#ec008c);color:#fff;padding:18px 16px}
header h1{margin:0;font-size:1.3rem;letter-spacing:.16em;font-weight:900}
header p{margin:4px 0 0;font-size:.9rem;opacity:.93}
.langbar{display:flex;gap:6px;margin-top:12px;flex-wrap:wrap}
.langbar button{cursor:pointer;border:1px solid rgba(255,255,255,.6);background:rgba(255,255,255,.14);color:#fff;font:inherit;font-size:.85rem;font-weight:600;padding:5px 14px;border-radius:20px}
.langbar button.on{background:#fff;color:var(--navy);border-color:#fff}
main{padding:18px 16px 40px}
.intro{background:#f5f7fa;border-left:4px solid #00aeef;border-radius:10px;padding:12px 14px;margin:16px 0;font-size:.95rem}
h2.sec{font-size:.9rem;text-transform:uppercase;letter-spacing:.06em;margin:26px 0 6px;padding:6px 10px;border-radius:6px;color:#fff;display:flex;justify-content:space-between;align-items:baseline;gap:10px}
h2.sec small{font-size:.72rem;opacity:.9;text-transform:none;letter-spacing:0}
.stem{background:#f5f7fa;border-radius:8px;padding:10px 12px;font-size:.9rem;margin:6px 0 10px}
table{width:100%;border-collapse:collapse;font-size:.94rem}
tr.q{border-bottom:1px solid var(--line)}
td.num{width:32px;color:var(--grey);font-size:.82rem;vertical-align:top;padding:9px 0}
td.txt{padding:9px 8px 9px 0;vertical-align:top}
td.txt .hint{display:block;color:var(--grey);font-size:.82rem;margin-top:2px}
td.ans{width:300px;padding:8px 0;vertical-align:top}
.opts{display:flex;gap:3px}
.opts label{flex:1;text-align:center;border:1px solid var(--line);border-radius:6px;padding:6px 2px;font-size:.72rem;line-height:1.15;cursor:pointer;background:#fff}
.opts input{position:absolute;opacity:0;pointer-events:none}
.opts label:has(input:checked){background:#3d5a73;color:#fff;border-color:#3d5a73}
tr.q.off{opacity:.35;pointer-events:none}
.progress{position:sticky;bottom:0;background:#fff;border-top:1px solid var(--line);padding:8px 16px;font-size:.85rem;color:var(--grey);display:flex;justify-content:space-between;align-items:center;gap:10px}
.progress b{color:var(--navy)}
button.main{border:0;border-radius:22px;padding:10px 20px;font:inherit;font-weight:700;color:#fff;background:linear-gradient(135deg,#00aeef,#635e96);cursor:pointer}
button.main[disabled]{opacity:.45;cursor:default}
#results{display:none;margin-top:26px;border:1px solid var(--line);border-radius:14px;padding:18px}
#results.on{display:block}
.res-row{margin:14px 0}
.res-head{display:flex;justify-content:space-between;gap:10px;font-size:.9rem;font-weight:600;flex-wrap:wrap}
.res-sub{font-size:.8rem;color:var(--grey);margin-top:2px}
.lvl-high{color:var(--red)} .lvl-mid{color:#b26a00} .lvl-low{color:#2e7d32}
.agebox{margin:12px 0;font-size:.95rem;display:flex;flex-wrap:wrap;align-items:center;gap:8px}
.agebox select{font:inherit;padding:5px 8px;border:1px solid var(--line);border-radius:8px;background:#fff}
#ageWarn{border-left:4px solid var(--red);background:#fff5f5;padding:10px 12px;border-radius:8px;flex:1 1 100%;font-size:.9rem}
.note{font-size:.85rem;color:var(--grey);margin:10px 0 0}
.warnbox{border:2px solid var(--navy);border-radius:10px;padding:10px 12px;margin:16px 0;font-size:.9rem}
details{margin:18px 0;font-size:.88rem}
summary{cursor:pointer;font-weight:700;color:var(--navy)}
details table{font-size:.8rem;margin-top:8px}
details td,details th{border-bottom:1px solid var(--line);padding:5px 6px;text-align:left;vertical-align:top}
footer{border-top:1px solid var(--line);padding:16px;text-align:center;font-size:.85rem;color:var(--grey)}
footer a{color:#0079a8;font-weight:600;text-decoration:none;margin:0 8px}
@media (max-width:560px){
 td.ans{display:block;width:auto;padding:6px 0 10px}
 td.txt{display:block;padding:8px 0 4px}
 td.num{display:none}
 tr.q{display:block;padding:4px 0}
 .opts label{font-size:.8rem;padding:8px 2px}
 h2.sec{flex-direction:column;align-items:flex-start;gap:2px}
}
.opts label:has(input:focus-visible){outline:3px solid #1a2b3c;outline-offset:2px}
tr.q.miss{outline:3px solid #e53935;outline-offset:2px;background:#fff5f5}
@media print{
 @page{size:A4;margin:12mm 10mm}
 header{background:#fff;color:#000;border-bottom:2px solid #000;padding:6px 0}
 header p{color:#000;font-size:8pt}
 .langbar,#bar,.progress,footer,details,.intro{display:none!important}
 body{font-size:8pt;line-height:1.2;print-color-adjust:exact;-webkit-print-color-adjust:exact}
 .wrap{max-width:none;margin:0}
 main{padding:0}
 h2.sec{font-size:7.5pt;margin:6px 0 2px;padding:2px 5px;color:#000;border:1px solid #999}
 h2.sec small{font-size:7pt}
 .stem{font-size:8pt;padding:4px 6px;margin:3px 0}
 table{font-size:8.5pt}
 td.num{width:8mm;font-size:7.5pt;padding:2px 0}
 td.txt{padding:1.5px 3px 1.5px 0}
 td.ans{width:56mm;padding:1.5px 0}
 .opts label{font-size:6.8pt;padding:1.5px 1px;border:1px solid #999}
 .opts label:has(input:checked){background:#333!important;color:#fff!important;border-color:#333!important}
 tr.q{page-break-inside:avoid;border-bottom:1px solid #ddd}
 #results{border:1px solid #000;page-break-before:always;padding:10px}
 .warnbox{border:1px solid #000}
 .res-row{margin:8px 0}
 .res-sub{font-size:7.5pt}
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
 <div class="agebox">
  <label for="ageSel" id="ageLabel"></label>
  <select id="ageSel">
   <option value="18" id="age18"></option>
   <option value="u18" id="ageU18"></option>
  </select>
  <div id="ageWarn" style="display:none"></div>
 </div>
 <div id="quiz"></div>

 <div id="results">
  <h2 style="margin:0 0 6px;font-size:1.05rem" id="resTitle"></h2>
  <div id="resList"></div>
  <div class="warnbox" id="resWarn"></div>
  <div class="note" id="lvNote"></div>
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
const DB = __DATA__;
const ITEMS = DB.items, BLOCKS = DB.blocks;
const TOTAL = ITEMS.length;

const T = {
 de:{
  tagline:'Screening auf Neurodivergenz · kostenlos · anonym',
  intro:'<strong>47 Fragen, etwa 8 Minuten.</strong> Vier Bereiche nutzen etablierte Kurz-Screener (ASRS, AQ-10, GAD-7, PC-PTSD-5) mit den dort veröffentlichten Auswertregeln. Vier weitere Bereiche sind vorläufig. Das ist keine Diagnose. Deine Antworten bleiben im Browser.',
  yes:'Ja', no:'Nein',
  prog:n=>n+' von '+TOTAL+' beantwortet', btn:'Auswertung ansehen',
  resTitle:'Dein Ergebnis', gate:'Hast du jemals etwas Derartiges erlebt?',
  lv:{high:'Schwelle erreicht',mid:'Grenzbereich',low:'Unterhalb der Schwelle'},
  lvNote:'Ein Ergebnis unterhalb der Schwelle schliesst Besonderheiten nicht aus.',
  cutLabel:'Schwelle',
  gadBand:{minimal:'Unauffällig',mild:'Leicht',moderate:'Mittel',severe:'Schwer'},
  age:{q:'Dein Alter', o18:'18 Jahre oder älter', u18:'unter 18 Jahren',
       warn:'Dieses Screening ist für Erwachsene. ASRS, AQ-10, GAD-7 und PC-PTSD-5 sind nicht für Kinder und Jugendliche validiert. Für Kinder und Jugendliche: Kinder- und Jugendpsychiatrie, Sozialpädiatrisches Zentrum (SPZ) oder die Kinderarztpraxis.'},
  lvNa:'Nicht zutreffend (kein Trauma berichtet)',
  interpret:{
   asrs:'ASRS-v1.1, Teil A: ab 4 von 6 markierten Antworten gilt der Screen als positiv.',
   aq10:'AQ-10: ab 6 von 10 Punkten wird eine fachliche Abklärung empfohlen (NICE CG142).',
   gad7:'GAD-7: 5-9 leicht, 10-14 mittel, 15-21 schwer.',
   pcptsd:'PC-PTSD-5: ab 4 von 5 gilt der Screen als positiv (VA-Empfehlung). Er bildet PTBS nach DSM-5 ab, nicht die komplexe PTBS (ICD-11).',
  },
  asrsMidNote:'Die Stufe 2-3 ist unsere eigene Einordnung, nicht Teil der ASRS-Regel.',
  score:(a,b)=>a+' von '+b,
  warn:'<strong>Das ist keine Diagnose.</strong> Ein Screening zeigt nur eine Richtung. Für eine Diagnose brauchst du eine Ärztin, einen Arzt oder eine Psychotherapeutin. Bei akuten Beschwerden: 116117, im Notfall 112.',
  why:'Methode, Quellen und Grenzen',
  whyHead:['Bereich','Instrument','Auswertung','Schwelle'],
  whyIntro:'Die Bereiche ADHS, Autismus, Angst und Trauma verwenden etablierte Screening-Instrumente mit den dort veröffentlichten Auswertregeln. Die deutschen und ukrainischen Fassungen sind eigene Übersetzungen und nicht validiert; verbindlich ist die englische Originalfassung. Der Test als Ganzes ist nicht validiert.',
  licenses:'Quellen: ASRS-v1.1 (Kessler et al. 2005; WHO/Harvard, frei für klinische und Forschungsnutzung, Quellenangabe erforderlich) · AQ-10 (Allison, Auyeung & Baron-Cohen 2012; (c) SBC/CA/BA/ARC, Cambridge University; frei für Non-Profit-Nutzung) · GAD-7 (Spitzer et al. 2006; freie Nutzung mit Quellenangabe) · PC-PTSD-5 (Prins et al. 2015; US Department of Veterans Affairs, Public Domain). Die Bereiche Dyslexie, Dyskalkulie, Dyspraxie und Sensorik sind eigene Fragen ohne Validierung.',
  rights:'<strong>Eine Diagnose allein gibt keine Rechte.</strong> Ein Grad der Behinderung (GdB) wird separat beantragt und richtet sich nach den funktionellen Einschränkungen. Erst mit Schwerbehinderung (GdB 50) oder Gleichstellung (ab GdB 30) greifen besondere Schutzrechte, etwa Kündigungsschutz und Nachteilsausgleiche. Psychotherapie zahlt die Krankenkasse bei gegebener Indikation und nach Genehmigung. Das gilt für alle in Deutschland, unabhängig von der Staatsangehörigkeit.'
 },
 en:{
  tagline:'Neurodivergence screening · free · anonymous',
  intro:'<strong>47 questions, about 8 minutes.</strong> Four areas use established short screeners (ASRS, AQ-10, GAD-7, PC-PTSD-5) with their published scoring rules. Four more areas are provisional. This is not a diagnosis. Your answers stay in the browser.',
  yes:'Yes', no:'No',
  prog:n=>n+' of '+TOTAL+' answered', btn:'See result',
  resTitle:'Your result', gate:'Have you ever experienced this kind of event?',
  lv:{high:'Threshold reached',mid:'Borderline',low:'Below threshold'},
  lvNote:'A result below the threshold does not rule out such traits.',
  cutLabel:'cut-off',
  gadBand:{minimal:'Minimal',mild:'Mild',moderate:'Moderate',severe:'Severe'},
  age:{q:'Your age', o18:'18 years or older', u18:'under 18',
       warn:'This screening is for adults. ASRS, AQ-10, GAD-7 and PC-PTSD-5 are not validated for children and adolescents. For children and adolescents: child and adolescent psychiatry, a social paediatric centre (SPZ) or a paediatrician.'},
  lvNa:'Not applicable (no trauma reported)',
  interpret:{
   asrs:'ASRS-v1.1 Part A: 4 or more marked answers means a positive screen.',
   aq10:'AQ-10: 6 or more points suggests referral for specialist assessment (NICE CG142).',
   gad7:'GAD-7: 5-9 mild, 10-14 moderate, 15-21 severe.',
   pcptsd:'PC-PTSD-5: 4 or more of 5 is a positive screen (VA recommendation). It covers PTSD according to DSM-5, not complex PTSD (ICD-11).',
  },
  asrsMidNote:'The 2-3 band is our own reading, not part of the ASRS rule.',
  score:(a,b)=>a+' of '+b,
  warn:'<strong>This is not a diagnosis.</strong> A screening only shows a direction. For a diagnosis you need a doctor or a psychotherapist. In acute distress call 116117, in an emergency 112.',
  why:'Method, sources and limits',
  whyHead:['Area','Instrument','Scoring','Threshold'],
  whyIntro:'The areas ADHD, autism, anxiety and trauma use established screening instruments with their published scoring rules. The German and Ukrainian versions are our own translations and are not validated; the English original is authoritative. The test as a whole is not validated.',
  licenses:'Sources: ASRS-v1.1 (Kessler et al. 2005; WHO/Harvard, free for clinical and research use with citation) · AQ-10 (Allison, Auyeung & Baron-Cohen 2012; (c) SBC/CA/BA/ARC, Cambridge University; free for non-profit use) · GAD-7 (Spitzer et al. 2006; free to use with citation) · PC-PTSD-5 (Prins et al. 2015; US Department of Veterans Affairs, public domain). Dyslexia, dyscalculia, dyspraxia and sensory items are our own, not validated.',
  rights:'<strong>A diagnosis alone does not give you rights.</strong> A degree of disability (GdB) is applied for separately and depends on functional limitations. Special protections such as dismissal protection and workplace adjustments apply only with severe disability (GdB 50) or equalisation (from GdB 30). Psychotherapy is covered by statutory insurance when medically indicated and approved. This applies to everyone in Germany, regardless of citizenship.'
 },
 uk:{
  tagline:'Скринінг нейровідмінності · безкоштовно · анонімно',
  intro:'<strong>47 питань, приблизно 8 хвилин.</strong> Чотири сфери використовують відомі короткі скринінги (ASRS, AQ-10, GAD-7, PC-PTSD-5) з їхніми опублікованими правилами підрахунку. Ще чотири сфери попередні. Це не діагноз. Відповіді залишаються у браузері.',
  yes:'Так', no:'Ні',
  prog:n=>n+' з '+TOTAL+' відповідей', btn:'Показати результат',
  resTitle:'Твій результат', gate:'Чи траплялося з вами щось подібне?',
  lv:{high:'Поріг досягнуто',mid:'Межова зона',low:'Нижче порогу'},
  lvNote:'Результат нижче порогу не виключає наявності особливостей.',
  cutLabel:'поріг',
  gadBand:{minimal:'Мінімальна',mild:'Легка',moderate:'Помірна',severe:'Тяжка'},
  age:{q:'Твій вік', o18:'18 років або більше', u18:'менше 18',
       warn:'Цей скринінг — для дорослих. ASRS, AQ-10, GAD-7 і PC-PTSD-5 не валідовані для дітей і підлітків. Для дітей і підлітків: дитяча психіатрія, соціально-педіатричний центр (SPZ) або педіатр.'},
  lvNa:'Не стосується (травми не вказано)',
  interpret:{
   asrs:'ASRS-v1.1, частина A: 4 або більше позначених відповідей = позитивний скринінг.',
   aq10:'AQ-10: від 6 з 10 балів рекомендується фахова консультація (NICE CG142).',
   gad7:'GAD-7: 5-9 легка, 10-14 помірна, 15-21 тяжка тривожність.',
   pcptsd:'PC-PTSD-5: від 4 з 5 — позитивний скринінг (рекомендація VA). Він охоплює ПТСР за DSM-5, а не комплексний ПТСР (ICD-11).',
  },
  asrsMidNote:'Смуга 2-3 — наше власне трактування, не частина правила ASRS.',
  score:(a,b)=>a+' з '+b,
  warn:'<strong>Це не діагноз.</strong> Скринінг показує лише напрямок. Для діагнозу потрібен лікар або психотерапевт. При гострих станах: 116117, у невідкладному випадку 112.',
  why:'Метод, джерела та межі',
  whyHead:['Сфера','Інструмент','Підрахунок','Поріг'],
  whyIntro:'Сфери СДУГ, аутизму, тривожності й травми використовують відомі скринінгові інструменти з їхніми опублікованими правилами. Німецька та українська версії — власний переклад і не валідовані; авторитетною є англійська оригінальна версія. Тест у цілому не валідований.',
  licenses:'Джерела: ASRS-v1.1 (Kessler et al. 2005; WHO/Harvard, вільно для клінічного й дослідницького використання з посиланням) · AQ-10 (Allison, Auyeung & Baron-Cohen 2012; (c) SBC/CA/BA/ARC, Cambridge University; вільно для неприбуткового використання) · GAD-7 (Spitzer et al. 2006; вільно з посиланням) · PC-PTSD-5 (Prins et al. 2015; US Department of Veterans Affairs, суспільне надбання). Дислексія, дискалькулія, диспраксія й сенсорика — власні питання без валідації.',
  rights:'<strong>Діагноз сам по собі не дає прав.</strong> Ступінь інвалідності (GdB) оформлюється окремо і залежить від функціональних обмежень. Особливі права, зокрема захист від звільнення й компенсації, виникають лише за тяжкої інвалідності (GdB 50) або зрівняння у правах (від GdB 30). Психотерапію каса оплачує за наявності показань і після погодження. Це стосується всіх у Німеччині незалежно від громадянства.'
 }
};

let LANG='de';

function optsFor(it){
 if(it.scale==='asrs') return [[1,'Nie','Never','Ніколи'],[2,'Selten','Rarely','Рідко'],[3,'Manchmal','Sometimes','Іноді'],[4,'Oft','Often','Часто'],[5,'Sehr oft','Very often','Дуже часто']];
 if(it.scale==='aq') return [[1,'Stimme voll zu','Definitely agree','Цілком згоден'],[2,'Stimme eher zu','Slightly agree','Скоріше згоден'],[3,'Stimme eher nicht zu','Slightly disagree','Скоріше не згоден'],[4,'Stimme gar nicht zu','Definitely disagree','Зовсім не згоден']];
 if(it.scale==='gad') return [[0,'Überhaupt nicht','Not at all','Зовсім ні'],[1,'An einzelnen Tagen','Several days','Кілька днів'],[2,'An mehr als der Hälfte der Tage','More than half the days','Більше половини днів'],[3,'Beinahe jeden Tag','Nearly every day','Майже щодня']];
 if(it.scale==='yesno') return [[0,'Nein','No','Ні'],[1,'Ja','Yes','Так']];
 return [[1,'Nein','No','Ні'],[2,'Manchmal','Sometimes','Іноді'],[3,'Ja','Yes','Так']];
}
function val(q){
 const el=document.querySelector('input[name="q'+q+'"]:checked');
 return el?parseInt(el.value,10):null;
}
function answeredCount(){
 let c=0; ITEMS.forEach(function(it){ if(val(it.q)!==null) c++; });
 return c;
}
function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }

function render(){
 const t=T[LANG];
 document.documentElement.lang=LANG;
 document.getElementById('tagline').textContent=t.tagline;
 document.getElementById('intro').innerHTML=t.intro;
 document.getElementById('resTitle').textContent=t.resTitle;
 document.getElementById('resWarn').innerHTML=t.warn;
 document.getElementById('lvNote').textContent=t.lvNote;
 document.getElementById('ageLabel').textContent=t.age.q;
 document.getElementById('age18').textContent=t.age.o18;
 document.getElementById('ageU18').textContent=t.age.u18;
 document.getElementById('ageWarn').textContent=t.age.warn;
 document.getElementById('resRights').innerHTML=t.rights;
 document.getElementById('whyTitle').textContent=t.why;
 document.getElementById('whyBody').innerHTML=whyHtml(t);
 document.querySelectorAll('#langbar button').forEach(function(b){ b.classList.toggle('on',b.dataset.lang===LANG); });

 const quiz=document.getElementById('quiz');
 quiz.innerHTML='';
 const seen={};
 BLOCKS.forEach(function(b){
  const its=ITEMS.filter(function(i){return i.b===b.id;});
  const h=document.createElement('h2');
  h.className='sec'; h.style.background=b.color;
  const range=its[0].q+'-'+its[its.length-1].q;
  h.innerHTML='<span>'+esc(b.name[LANG]||b.name.en)+' ('+range+')</span><small>'+esc(metaFor(b,t))+'</small>';
  quiz.appendChild(h);
  var stemTxt=null;
  if(b.stem) stemTxt=b.stem[LANG]||b.stem.en;
  else if(b.id==='ptsd') stemTxt=its[0][LANG]||its[0].en;
  if(stemTxt){ var sd=document.createElement('div'); sd.className='stem'; sd.textContent=stemTxt; quiz.appendChild(sd); }
  const tb=document.createElement('table');
  its.forEach(function(it){
   const tr=document.createElement('tr'); tr.className='q'; tr.dataset.q=it.q;
   const opts=optsFor(it);
   const qtext=it.gate?t.gate:(it[LANG]||it.en);
   var hintHtml='';
   if(it.gate && b.stem2) hintHtml='<span class="hint">'+esc(b.stem2[LANG]||b.stem2.en)+'</span>';
   else if(!it.gate && it['n'+LANG[0]]) hintHtml='<span class="hint">'+esc(it['n'+LANG[0]])+'</span>';
   tr.innerHTML='<td class="num">'+it.q+'</td><td class="txt">'+esc(qtext)+hintHtml+'</td>'+
     '<td class="ans"><div class="opts">'+opts.map(function(o){
       return '<label><input type="radio" name="q'+it.q+'" value="'+o[0]+'"><span>'+esc(LANG==='uk'?o[3]:(LANG==='en'?o[2]:o[1]))+'</span></label>';
     }).join('')+'</div></td>';
   tb.appendChild(tr);
  });
  quiz.appendChild(tb);
 });
 quiz.querySelectorAll('input[type=radio]').forEach(function(r){ r.addEventListener('change',update); });
 gateUpdate();
}
function metaFor(b,t){
 if(b.type==='asrs') return 'ASRS-v1.1: 4/6';
 if(b.type==='aq10') return 'AQ-10: 6/10';
 if(b.type==='gad7') return 'GAD-7: 5 / 10 / 15';
 if(b.type==='pcptsd') return 'PC-PTSD-5: 4/5';
 var n0=ITEMS.filter(function(i){return i.b===b.id;}).length, k0=Math.ceil(n0*0.6);
 return (LANG==='uk'?k0+' з '+n0:(LANG==='en'?k0+' of '+n0:k0+' von '+n0));
}
function gateUpdate(){
 const g=ITEMS.filter(function(i){return i.gate;})[0];
 const el=document.querySelector('input[name="q'+g.q+'"]:checked');
 const no=!!el && parseInt(el.value,10)===0;
 ITEMS.filter(function(i){return i.b==='ptsd'&&!i.gate;}).forEach(function(it){
   const tr=document.querySelector('tr[data-q="'+it.q+'"]');
   if(!tr) return;
   tr.classList.toggle('off',no);
   tr.querySelectorAll('input').forEach(function(inp){ inp.disabled=no; });
   if(no){
     const r0=tr.querySelector('input[value="0"]');
     if(r0 && !tr.querySelector('input:checked')){ r0.checked=true; tr.dataset.auto='1'; }
   } else if(tr.dataset.auto==='1'){
     tr.querySelectorAll('input').forEach(function(inp){ inp.checked=false; });
     delete tr.dataset.auto;
   }
 });
}

function blockResult(b){
 const its=ITEMS.filter(function(i){return i.b===b.id;});
 if(b.type==='asrs'){
  let n=0; its.forEach(function(it){ const v=val(it.q); if(v&&it.shade.indexOf(v)>=0) n++; });
  return {num:n,den:6,cut:4,lv:n>=4?'high':(n>=2?'mid':'low')};
 }
 if(b.type==='aq10'){
  let n=0; its.forEach(function(it){ const v=val(it.q); if(v===null) return;
    const pos = it.rev>0 ? (v<=2) : (v>=3);
    if(pos) n++; });
  return {num:n,den:10,cut:6,lv:n>=6?'high':(n>=4?'mid':'low')};
 }
 if(b.type==='gad7'){
  let n=0; its.forEach(function(it){ const v=val(it.q); if(v!==null) n+=v; });
  return {num:n,den:21,cut:10,lv:n>=10?'high':(n>=5?'mid':'low'),band:n>=15?'severe':(n>=10?'moderate':(n>=5?'mild':'minimal'))};
 }
 if(b.type==='pcptsd'){
  const gate=its[0];
  const gv=val(gate.q);
  if(gv===0) return {num:0,den:5,cut:4,lv:'low',na:true};
  let n=0; its.forEach(function(it){ if(it.gate) return; const v=val(it.q); if(v===1) n++; });
  return {num:n,den:5,cut:4,lv:n>=4?'high':(n>=3?'mid':'low')};
 }
 let y=0,s=0;
 its.forEach(function(it){ const v=val(it.q); if(v===3)y++; else if(v===2)s++; });
 const need=Math.ceil(its.length*0.6);
 return {num:y,den:its.length,cut:need,lv:y>=need?'high':((y>=2||(y+s)>=need)?'mid':'low')};
}

function ageUnder18(){ return document.getElementById('ageSel').value==='u18'; }
function ageChange(){
 var u=ageUnder18();
 document.getElementById('quiz').style.display=u?'none':'';
 document.getElementById('ageWarn').style.display=u?'block':'none';
 if(u){ document.getElementById('results').classList.remove('on'); }
 else { update(); }
}
function subFor(b,r){
 if(b.type==='asrs') return T[LANG].interpret.asrs+' '+T[LANG].asrsMidNote;
 if(b.type!=='count') return T[LANG].interpret[b.type];
 var need=Math.ceil(r.den*0.6);
 if(LANG==='uk') return 'Попередній поріг: '+need+' з '+r.den+'. Не валідовано.';
 if(LANG==='en') return 'Provisional threshold: '+need+' of '+r.den+'. Not validated.';
 return 'Vorläufige Schwelle: '+need+' von '+r.den+'. Nicht validiert.';
}
function update(){
 const t=T[LANG];
 if(ageUnder18()){ document.getElementById('results').classList.remove('on'); return; }
 gateUpdate();
 const n=answeredCount();
 document.getElementById('progText').innerHTML='<b>'+n+'</b>/'+TOTAL+' · '+t.prog(n);
 const btn=document.getElementById('bar'); btn.disabled=false; btn.textContent=t.btn;
 const res=document.getElementById('results');
 if(n<TOTAL){ res.classList.remove('on'); return; }

 const list=document.getElementById('resList'); list.innerHTML='';
 BLOCKS.forEach(function(b){
  const r=blockResult(b);
  const div=document.createElement('div'); div.className='res-row';
  if(r.na){
   div.innerHTML='<div class="res-head"><span>'+esc(b.name[LANG])+'</span><span class="k lvl-low">'+t.score(0,5)+' · '+t.lvNa+'</span></div>';
   list.appendChild(div); return;
  }
  var label=(b.type==='gad7'&&r.band)?(t.gadBand[r.band]||t.gadBand.minimal)
            :((b.levels&&b.levels[r.lv])?(b.levels[r.lv][LANG]||b.levels[r.lv].en):t.lv[r.lv]);
  var cutTxt=(b.type==='count')?'':' · '+t.cutLabel+' '+r.cut;
  div.innerHTML='<div class="res-head"><span>'+esc(b.name[LANG])+'</span>'+
    '<span class="k lvl-'+r.lv+'">'+esc(label)+' · '+t.score(r.num,r.den)+cutTxt+'</span></div>'+
    '<div class="res-sub">'+esc(subFor(b,r))+'</div>';
  list.appendChild(div);
 });
 res.classList.add('on');
}

function whyHtml(t){
 const rows=BLOCKS.map(function(b){
  const its=ITEMS.filter(function(i){return i.b===b.id;});
  const W = {
   de:{own:'eigene Fragen',marked:'4 von 6 markiert',sum:'Summe 0-21',cnt:'Anzahl Ja 0-5',pct:'mind. 60 % Ja',cutpct:'60 %'},
   en:{own:'own items',marked:'4 of 6 marked',sum:'sum 0-21',cnt:'count of Yes 0-5',pct:'at least 60 % Yes',cutpct:'60 %'},
   uk:{own:'власні питання',marked:'4 з 6 позначених',sum:'сума 0-21',cnt:'кількість «Так» 0-5',pct:'щонайменше 60 % «Так»',cutpct:'60 %'}
  }[LANG];
  let inst=W.own, sc='-', cut='-';
  if(b.type==='asrs'){inst='ASRS-v1.1';sc=W.marked;cut='4 / 6';}
  if(b.type==='aq10'){inst='AQ-10';sc=W.sum.replace('0-21','0-10');cut='6 / 10';}
  if(b.type==='gad7'){inst='GAD-7';sc=W.sum;cut='5 / 10 / 15';}
  if(b.type==='pcptsd'){inst='PC-PTSD-5';sc=W.cnt;cut='4 / 5';}
  if(b.type==='count'){var need=Math.ceil(its.length*0.6);sc=(LANG==='uk'?need+' з '+its.length:(LANG==='en'?need+' of '+its.length:need+' von '+its.length));cut=need+' / '+its.length;}
  return '<tr><td>'+esc(b.name[LANG])+'</td><td>'+inst+'</td><td>'+sc+'</td><td>'+cut+'</td></tr>';
 }).join('');
 return '<p>'+t.whyIntro+'</p><table><thead><tr>'+
   t.whyHead.map(function(x){return '<th>'+x+'</th>';}).join('')+
   '</tr></thead><tbody>'+rows+'</tbody></table><p style="margin-top:10px">'+t.licenses+'</p>';
}

document.getElementById('langbar').addEventListener('click',function(e){
 const b=e.target.closest('button'); if(!b) return;
 const l=b.dataset.lang; if(l===LANG) return;
 const save={}; ITEMS.forEach(function(it){ const v=val(it.q); if(v!==null) save[it.q]=v; });
 LANG=l; render();
 for(const q in save){
   const el=document.querySelector('input[name="q'+q+'"][value="'+save[q]+'"]');
   if(el) el.checked=true;
 }
 gateUpdate(); update();
});
function firstOpen(){ for(var i=0;i<ITEMS.length;i++){ if(val(ITEMS[i].q)===null) return ITEMS[i].q; } return null; }
document.getElementById('ageSel').addEventListener('change',ageChange);
document.getElementById('bar').addEventListener('click',function(){
 var q=firstOpen();
 if(q!==null){
   var tr=document.querySelector('tr[data-q="'+q+'"]');
   if(tr){ tr.scrollIntoView({behavior:'smooth',block:'center'}); tr.classList.add('miss'); setTimeout(function(){tr.classList.remove('miss');},2500); }
   return;
 }
 document.getElementById('results').scrollIntoView({behavior:'smooth'});
});
(function(){
 const nav=(navigator.language||'de').slice(0,2).toLowerCase();
 LANG = nav==='uk'?'uk':(nav==='de'?'de':'en');
 render(); update();
})();
</script>
</body>
</html>
"""
html = HTML.replace('__DATA__', DATA)
open('index.html','w',encoding='utf-8',newline='\n').write(html)
print('written index.html', os.path.getsize('index.html'))
