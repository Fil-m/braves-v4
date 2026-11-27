/* Infinity Braves v4 — індивідуальні поради після завершення тесту.
   Показуються ТІЛЬКИ для блоків, які перевищили поріг, і ТІЛЬКИ за відповідями «Так» (3 бали). */
(function () {
  const BLOCKS = [
    { id: 'adhd', qs: [1, 2, 3, 4, 5] },
    { id: 'asd',  qs: [6, 7, 8, 9, 10] },
    { id: 'dys',  qs: [11, 12, 13, 14, 15] },
    { id: 'disc', qs: [16, 17, 18, 19, 20] },
    { id: 'dcd',  qs: [21, 22, 23, 24] },
    { id: 'ptsd', qs: [25, 26, 27, 28] },
    { id: 'anx',  qs: [29, 30, 31, 32] },
    { id: 'ocd',  qs: [33, 34, 35, 36] },
    { id: 'sen',  qs: [37, 38, 39, 40] }
  ];
  const NAMES = {
    uk: { adhd: 'СДУГ', asd: 'Аутизм', dys: 'Дислексія', disc: 'Дискалькулія', dcd: 'Диспраксія', ptsd: 'Травма / К-ПТСР', anx: 'Тривожність', ocd: 'ОКР', sen: 'Сенсорна інтеграція',
          head: 'Що робити далі', sub: 'Тільки те, що стосується твоїх відповідей', none: 'За твоїми відповідями жоден блок не перевищив поріг — специфічних порад немає. Це нормальний результат.',
          disc_note: 'Це скринінг, а не діагноз. Поради — практичні кроки, не лікування.' },
    de: { adhd: 'ADHS', asd: 'Autismus', dys: 'Dyslexie', disc: 'Dyskalkulie', dcd: 'Dyspraxie', ptsd: 'Trauma / C-PTSD', anx: 'Angst', ocd: 'Zwangsstörung', sen: 'Sensorik',
          head: 'Was jetzt hilft', sub: 'Nur was zu deinen Antworten passt', none: 'Nach deinen Antworten hat kein Block den Schwellenwert erreicht — keine spezifischen Tipps. Das ist ein normales Ergebnis.',
          disc_note: 'Das ist ein Screening, keine Diagnose. Tipps sind praktische Schritte, keine Behandlung.' },
    en: { adhd: 'ADHD', asd: 'Autism', dys: 'Dyslexia', disc: 'Dyscalculia', dcd: 'Dyspraxia', ptsd: 'Trauma / C-PTSD', anx: 'Anxiety', ocd: 'OCD', sen: 'Sensory',
          head: 'What helps next', sub: 'Only what matches your answers', none: 'According to your answers no block passed the threshold — no specific tips. That is a normal result.',
          disc_note: 'This is a screening, not a diagnosis. Tips are practical steps, not treatment.' }
  };
  const MAX_PER_BLOCK = 2, MAX_TOTAL = 5;

  let DATA = null, LANG = 'uk';

  function val(n) {
    const el = document.querySelector('input[name="q' + n + '"]:checked');
    return el ? parseInt(el.value, 10) : 0;
  }
  function answered() {
    let c = 0;
    for (let i = 1; i <= 40; i++) if (document.querySelector('input[name="q' + i + '"]:checked')) c++;
    return c;
  }
  function level(score, len) {
    return len >= 5 ? (score >= 12 ? 'high' : score >= 9 ? 'mid' : 'low')
                    : (score >= 10 ? 'high' : score >= 7 ? 'mid' : 'low');
  }

  function build() {
    const t = NAMES[LANG] || NAMES.uk;
    const hits = [];
    BLOCKS.forEach(b => {
      const score = b.qs.reduce((s, n) => s + val(n), 0);
      const lv = level(score, b.qs.length);
      if (lv === 'low') return;
      const strong = b.qs.filter(n => val(n) === 3);
      if (!strong.length) return;
      hits.push({ b, score, lv, qs: strong });
    });
    hits.sort((a, b) => (b.score / b.b.qs.length) - (a.score / a.b.qs.length));

    const wrap = document.createElement('section');
    wrap.id = 'adviceOut';
    wrap.style.cssText = 'margin:28px 0 8px;padding:18px;border:2px solid #1a2b3c;border-radius:16px;background:#fff';

    if (!hits.length) {
      wrap.innerHTML = '<h2 style="margin:0 0 6px;font-size:19px">' + t.head + '</h2><p style="margin:0;color:#5d6b7a">' + t.none + '</p>';
      return wrap;
    }

    let tips = [];
    hits.forEach(h => h.qs.slice(0, MAX_PER_BLOCK).forEach(n => tips.push({ n, block: h.b.id })));
    tips = tips.slice(0, MAX_TOTAL);

    let html = '<h2 style="margin:0 0 4px;font-size:19px">' + t.head + '</h2>' +
               '<p style="margin:0 0 12px;color:#5d6b7a;font-size:13.5px">' + t.sub + '</p>';
    let lastBlock = null;
    tips.forEach(tp => {
      const txt = DATA[String(tp.n)] && (DATA[String(tp.n)][LANG] || DATA[String(tp.n)].uk);
      if (!txt) return;
      if (tp.block !== lastBlock) {
        lastBlock = tp.block;
        html += '<div style="margin:14px 0 6px;font-weight:700;color:#00aeef;font-size:13px;text-transform:uppercase;letter-spacing:.5px">' +
                (t[tp.block] || tp.block) + '</div>';
      }
      html += '<div style="padding:10px 12px;margin-bottom:8px;border-left:4px solid #635e96;background:#f5f7fa;border-radius:8px;font-size:14.5px">' + txt + '</div>';
    });
    html += '<p style="margin:12px 0 0;color:#7d8b9a;font-size:12px">' + t.disc_note + '</p>';
    wrap.innerHTML = html;
    return wrap;
  }

  function render() {
    const old = document.getElementById('adviceOut');
    if (old) old.remove();
    const panel = document.getElementById('resultsPanel') || document.getElementById('resultsContent');
    if (!panel) return;
    if (answered() < 40) return;
    if (!DATA) return;
    const node = build();
    (panel.parentNode || panel).insertBefore(node, panel.nextSibling);
  }

  function boot() {
    const html = document.documentElement.getAttribute('lang') || 'uk';
    LANG = html.startsWith('uk') ? 'uk' : (html.startsWith('de') ? 'de' : 'en');
    // сторінка DE/EN: показуємо німецькою, якщо немає uk
    if (LANG === 'en' && document.body.innerText.indexOf('Ja / Yes') > -1) LANG = 'de';
    fetch('data/advice_q.json').then(r => r.json()).then(d => {
      DATA = d;
      if (typeof window.updateResults === 'function' && !window.__advWrapped) {
        window.__advWrapped = true;
        const orig = window.updateResults;
        window.updateResults = function () {
          const r = orig.apply(this, arguments);
          try { render(); } catch (e) {}
          return r;
        };
        try { render(); } catch (e) {}
      }
    }).catch(() => {});
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
