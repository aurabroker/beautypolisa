// Strona główna v4 – przewijanie, fokus, dotyk, praca bez skryptu, wydruk i duża czcionka (27.12.2026, po ostatnim przeglądzie v4):
//   1. dotknięcie albo kliknięcie w pełni widocznej odpowiedzi kalkulatora przy krawędzi okna nie przewija strony, a pole nie ucieka,
//      gdy pod nim pojawia się nowa treść;
//   2. Tab i Shift+Tab przez całą stronę: obrys fokusu nie jest ucięty krawędzią okna ani zasłonięty nagłówkiem, paskiem akcji lub paskiem ceny
//      (element wyższy niż wolne miejsce: ma być widoczny jego początek); w małych oknach nazwa karty ubezpieczenia jest zawsze widoczna;
//   3. bez JavaScriptu: po wybraniu sekcji z menu widać jej nagłówek, a strona dalej się przewija;
//   4. dotyk pustego miejsca nagłówka nie trafia w treść pod spodem (wyjątek: 6 px przy górnej krawędzi, potrzebne przy obrocie telefonu);
//   5. wydruk: nazwa ubezpieczenia nad kalkulatorem, ramki przycisków, karty niedzielone między strony, bez wezwania do formularza, którego nie ma;
//      przy otwartym oknie klauzuli – sama klauzula, w całości;
//   6. domyślna czcionka przeglądarki 125–200% na telefonie: teksty nie wychodzą poza okno (tabele taryfy przewijają się w swoim polu), kwoty
//      i godziny nie łamią się w środku liczby, komórki taryfy nie nachodzą na siebie, klauzula ochrony prawnej ma miejsce do czytania.
// Uruchom: node narzedzia/makiety/kontrola/strony/t_v4_przewijanie.js [1 2 …] (numery części; kod 1 przy błędzie). MAKIETA=<ścieżka> – inna kopia v4.
const { chromium } = require('playwright');
const path = require('path');
const URL = 'file://' + (process.env.MAKIETA ? path.resolve(process.env.MAKIETA) : path.resolve(__dirname, '../../../../docs/koncepcja/design/v4/index.html'));
const CZESCI = process.argv.slice(2), robic = (n) => !CZESCI.length || CZESCI.includes(String(n));
const bledy = []; let asercje = 0;
const ok = (w, opis) => { asercje++; if (!w) bledy.push(opis); };

// strona stoi: scrollY bez zmian przez 8 klatek
const stoi = (p) => p.evaluate(() => new Promise((res) => { let l = -1, n = 0; (function f() { n = Math.abs(scrollY - l) < 0.5 ? n + 1 : 0; l = scrollY; if (n > 8) res(); else requestAnimationFrame(f); })(); }));
async function nowa(b, w, h, opcje = {}) {
  const c = await b.newContext({ viewport: { width: w, height: h }, reducedMotion: 'reduce', ...opcje });
  const p = await c.newPage();
  await p.goto(URL, { waitUntil: 'load' });
  if (opcje.javaScriptEnabled !== false) await p.evaluate(() => document.fonts.ready);
  return p;
}

async function klikniecia(b) {
  const POLA = ['[name=dzialalnosc][value=tak]', '[name=rodzaj][value=kosmetyczny]', '[name=osoby][value="1-5"]', '[name=suma][value="100000"]', '[name=suma][value="300000"]', '[name=prawna]', '[name=ankieta-tak]'];
  const TAX = ['[name=przychody]', '[name=sumaTax]', '[name=spory]'];
  for (const [w, h, dotyk] of [[390, 844, true], [768, 1024, true], [1024, 768, false], [1280, 720, false], [1440, 900, false]]) {
    const p = await nowa(b, w, h, { hasTouch: dotyk, isMobile: dotyk });
    for (const [panel, pola] of [['#calc', POLA], ['#calc-tax', TAX]]) {
      if (panel === '#calc-tax') await p.evaluate(() => document.getElementById('tab-tax').click());
      for (const s of pola) for (const gdzie of ['góra', 'dół']) for (const zapas of [4, 30]) {
        // ustaw pole przy krawędzi: przy dole nad paskiem ceny, jeśli jest; przy górze – po przewinięciu w dół, więc nagłówek jest schowany
        const cel = await p.evaluate(async ({ sel, gdzie, zapas }) => {
          const klatki = (n) => new Promise((r) => { (function f() { if (n-- <= 0) r(); else requestAnimationFrame(f); })(); });
          document.activeElement && document.activeElement.blur();
          const i = document.querySelector(sel), e = i.closest('label') || document.querySelector(`label[for="${i.id}"]`);
          const nad = () => { const t = e.getBoundingClientRect(); return t; };
          scrollTo(0, scrollY + nad().top - innerHeight / 2 - 60); await klatki(4);
          let dol = innerHeight;
          scrollTo(0, scrollY + (gdzie === 'góra' ? nad().top - zapas : nad().bottom - dol + zapas)); await klatki(6);
          const pasek = [...document.querySelectorAll('.calc-peek')].find((x) => x.getClientRects().length && getComputedStyle(x).visibility !== 'hidden');
          if (gdzie === 'dół' && pasek) { const g = pasek.getBoundingClientRect(); if (g.top < innerHeight && nad().bottom > g.top - zapas) { scrollTo(0, scrollY + nad().bottom - g.top + zapas); await klatki(6); } }
          const naglowek = document.querySelector('.site-header').getBoundingClientRect().bottom;
          if (gdzie === 'góra' && naglowek > nad().top) { scrollTo(0, scrollY + nad().top - naglowek - zapas); await klatki(6); }
          const r = nad(), x = Math.min(r.right - 14, r.left + r.width * 0.6), y = r.top + r.height / 2, z = document.elementFromPoint(x, y);
          return { x, y, traf: !!z && e.contains(z), calosc: r.top >= 0 && r.bottom <= innerHeight, sy: scrollY, doc: r.top + scrollY };
        }, { sel: `${panel} ${s}`, gdzie, zapas });
        const opis = `1. ${w}×${h}${dotyk ? ' dotyk' : ''}, ${panel} ${s}, ${gdzie} okna (${zapas} px)`;
        if (!cel.traf || !cel.calosc) { ok(false, `${opis}: pole nie daje się ustawić przy krawędzi (trafienie ${cel.traf}, w całości ${cel.calosc})`); continue; }
        if (dotyk) await p.touchscreen.tap(cel.x, cel.y); else await p.mouse.click(cel.x, cel.y);
        await stoi(p);
        const po = await p.evaluate((sel) => { const i = document.querySelector(sel), e = i.closest('label') || document.querySelector(`label[for="${i.id}"]`); return { sy: scrollY, doc: e.getBoundingClientRect().top + scrollY }; }, `${panel} ${s}`);
        // zmiana układu nad polem (dopisek przy ukończonym kroku) wyrównana przez przeglądarkę to nie skok
        const skok = Math.min(Math.abs(po.sy - cel.sy), Math.abs(po.sy - cel.sy - (po.doc - cel.doc)));
        ok(skok <= 2, `${opis}: strona skoczyła o ${Math.round(skok)} px`);
      }
    }
    // odpowiedź, która odsłania treść pod sobą: „Nie” → „Tak” i ostatnia pozycja ankiety. Pole nie ucieka spod palca
    await p.evaluate(() => { document.getElementById('tab-oc').click(); document.querySelector('#calc [name=dzialalnosc][value=nie]').click(); document.activeElement.blur(); });
    for (const [s, gora] of [['[name=dzialalnosc][value=tak]', 80], ['[name=dzialalnosc][value=nie]', 80], ['[name=dzialalnosc][value=tak]', 150], ['#calc .ankieta-lista li:last-child input', 80]]) {
      const sel = s[0] === '#' ? s : '#calc ' + s;
      if (s[0] === '#') await p.evaluate(() => { const i = document.querySelector('#calc [name=ankieta-tak]'); if (!i.checked) i.click(); document.querySelectorAll('#calc .ankieta-lista input:checked').forEach((x) => x.click()); document.activeElement.blur(); });
      const cel = await p.evaluate(async ({ sel, gora }) => {
        const klatki = (n) => new Promise((r) => { (function f() { if (n-- <= 0) r(); else requestAnimationFrame(f); })(); });
        const i = document.querySelector(sel), e = i.closest('label') || document.querySelector(`label[for="${i.id}"]`);
        document.activeElement.blur(); scrollTo(0, scrollY + e.getBoundingClientRect().top - gora + 60); await klatki(4); scrollTo(0, scrollY - 60); await klatki(20);
        const r = e.getBoundingClientRect(); return { x: r.left + r.width * 0.6, y: r.top + r.height / 2, top: r.top };
      }, { sel, gora });
      if (dotyk) await p.touchscreen.tap(cel.x, cel.y); else await p.mouse.click(cel.x, cel.y);
      await stoi(p);
      const top = await p.evaluate((sel) => { const i = document.querySelector(sel), e = i.closest('label') || document.querySelector(`label[for="${i.id}"]`); return e.getBoundingClientRect().top; }, sel);
      ok(Math.abs(top - cel.top) <= 2, `1. ${w}×${h}${dotyk ? ' dotyk' : ''}, ${s} przy górze okna: pole przesunęło się z ${Math.round(cel.top)} na ${Math.round(top)} px`);
    }
    await p.context().close();
  }
}

// co widać z elementu z fokusem: obrys, a dla pola wyboru jego cała etykieta
const FOKUS = () => new Promise((res) => {
  let l = -1, n = 0; (function f() { n = scrollY === l ? n + 1 : 0; l = scrollY; if (n > 4) go(); else requestAnimationFrame(f); })();
  function go() {
    const e = document.activeElement; if (!e || e === document.body) return res(null);
    const et = e.matches('input[type=radio],input[type=checkbox]') ? (e.closest('label') || document.querySelector(`label[for="${e.id}"]`)) : null;
    let v = et || (e.matches('.product-link') ? e.closest('.product') : e);
    const r = v.getBoundingClientRect(), H = document.querySelector('.site-header'), wady = [];
    const paski = [document.getElementById('pasek-akcji'), ...document.querySelectorAll('.calc-peek')].filter((x) => x && x !== e && !x.contains(e) && x.getClientRects().length && getComputedStyle(x).visibility !== 'hidden');
    const gora = H.contains(e) || e.matches('.skip') ? 0 : Math.max(0, H.getBoundingClientRect().bottom);
    let dol = innerHeight; for (const x of paski) { const q = x.getBoundingClientRect(); if (q.top < innerHeight && q.bottom > Math.max(innerHeight / 2, r.top + 1) && q.left < r.right && q.right > r.left) dol = Math.min(dol, q.top); }
    if (e.matches('.product-link')) { const q = e.getBoundingClientRect(); if (q.top < gora - 1 || q.bottom > dol + 1) wady.push(`nazwa zasłonięta (${Math.round(q.top)}–${Math.round(q.bottom)} przy wolnym ${Math.round(gora)}–${Math.round(dol)})`); }
    if (r.height <= dol - gora && r.top < gora - 1) wady.push(`góra ucięta o ${Math.round(gora - r.top)} px`);
    if (r.height <= dol - gora && r.bottom > dol + 1) wady.push(`dół ucięty o ${Math.round(r.bottom - dol)} px`);
    if (r.height > dol - gora && r.top > innerHeight / 2) wady.push('wysoki element: początek w dolnej połowie okna');
    window.__nr = window.__nr || new Map(); if (!window.__nr.has(e)) window.__nr.set(e, window.__nr.size);
    res({ nr: window.__nr.get(e), kto: (e.id || String(e.className).split(' ')[0] || e.tagName) + ' „' + (e.textContent || e.value || '').trim().replace(/\s+/g, ' ').slice(0, 30) + '”', wady });
  }
});
async function klawiatura(b) {
  for (const [w, h] of [[390, 844], [768, 1024], [1280, 720], [1366, 768], [1440, 900]]) for (const stan of ['pusty', 'oc', 'tax']) {
    const p = await nowa(b, w, h);
    if (stan === 'oc') await p.evaluate(() => { for (const s of ['[name=dzialalnosc][value=tak]', '[name=rodzaj][value=kosmetyczny]', '[name=osoby][value="1-5"]', '[name=suma][value="100000"]', '[name=prawna]', '[name=ankieta-tak]']) document.querySelector('#calc ' + s).click(); });
    if (stan === 'tax') await p.evaluate(() => { document.getElementById('tab-tax').click(); for (const n of ['przychody', 'sumaTax', 'spory']) document.querySelector(`#calc-tax [name=${n}]`).click(); });
    await p.evaluate(() => { document.activeElement.blur(); scrollTo(0, 0); const s = document.querySelector('.skip'); s.focus(); s.blur(); });
    for (const kierunek of ['Tab', 'Shift+Tab']) {
      let n = 0;
      for (let k = 0; k < 260; k++) {
        await p.keyboard.press(kierunek);
        const m = await p.evaluate(FOKUS);
        if (!m) { if (n) break; continue; }
        n++; ok(!m.wady.length, `2. ${w}×${h}, ${stan}, ${kierunek}: ${m.kto} – ${m.wady.join(', ')}`);
      }
      ok(n > 60, `2. ${w}×${h}, ${stan}, ${kierunek}: tylko ${n} przystanków`);
    }
    await p.context().close();
  }
  // same karty ubezpieczeń w małych oknach (640×360 to laptop 1280×720 powiększony do 200%)
  for (const [w, h] of [[320, 568], [360, 640], [375, 553], [375, 667], [390, 664], [640, 360], [844, 390], [1024, 600]]) {
    const p = await nowa(b, w, h);
    for (const [kierunek, skad] of [['Tab', '#ubezpieczenia'], ['Shift+Tab', '#kalkulator']]) {
      await p.evaluate(async (s) => { const e = document.querySelector(s); e.tabIndex = -1; scrollTo(0, scrollY + e.getBoundingClientRect().top - 60); e.focus({ preventScroll: true }); }, skad);
      let n = 0;
      for (let k = 0; k < 24 && n < 6; k++) {
        await p.keyboard.press(kierunek);
        const m = await p.evaluate(FOKUS);
        if (!m || !m.kto.startsWith('product-link')) continue;
        n++; const w2 = m.wady.filter((x) => x.startsWith('nazwa')); ok(!w2.length, `2. ${w}×${h}, karty, ${kierunek}: ${m.kto} – ${w2.join(', ')}`);
      }
      ok(n === 6, `2. ${w}×${h}, karty, ${kierunek}: ${n} z 6 kart`);
    }
    await p.context().close();
  }
}

async function bezSkryptu(b) {
  for (const [w, h] of [[390, 844], [768, 1024], [1024, 768]]) {
    const p = await nowa(b, w, h, { javaScriptEnabled: false });
    await p.locator('details.menu > summary').click();
    await p.locator('details.menu a[href="#dla-kogo"]').first().click(); await p.waitForTimeout(300);
    const y = async () => (await p.locator('#dla-kogo h2').boundingBox()).y;
    const przed = await y();
    ok(przed >= 0 && przed < h * 0.6, `3. ${w} px bez skryptu: po wybraniu „Dla kogo” nagłówek sekcji na ${Math.round(przed)} px`);
    await p.mouse.move(w / 2, h / 2); await p.mouse.wheel(0, 300); await p.waitForTimeout(400);
    ok(przed - (await y()) > 200, `3. ${w} px bez skryptu: po wybraniu sekcji z menu strona się nie przewija (${Math.round(przed - (await y()))} px)`);
    await p.context().close();
  }
}

async function naglowek(b) {
  for (const [w, h] of [[390, 844], [375, 553], [320, 568], [768, 1024]]) {
    const p = await nowa(b, w, h, { hasTouch: true, isMobile: true });
    const r = await p.evaluate(async () => {
      const klatki = (n) => new Promise((q) => { (function f() { if (n-- <= 0) q(); else requestAnimationFrame(f); })(); });
      const k = document.querySelector('#oc-beauty'), H = document.querySelector('.site-header'), zle = [];
      scrollTo(0, scrollY + k.getBoundingClientRect().top + 200); await klatki(4); scrollBy(0, -40); await klatki(20);   // w górę: nagłówek wraca nad kartę
      const dol = H.getBoundingClientRect().bottom;
      for (let x = 2; x < innerWidth; x += 2) for (let y = 7; y < dol - 1; y += 3) { const z = document.elementFromPoint(x, y); if (!z || !H.contains(z)) zle.push([x, y]); }
      return { dol, zle: zle.length, przyklad: zle[0] };
    });
    ok(r.dol > 40, `4. ${w}×${h}: nagłówek nie wrócił po przewinięciu w górę (dół na ${r.dol} px)`);
    ok(!r.zle, `4. ${w}×${h}: dotyk przechodzi przez nagłówek w ${r.zle} punktach, np. ${r.przyklad}`);
    await p.context().close();
  }
}

async function wydruk(b) {
  const p = await nowa(b, 1280, 900);
  await p.evaluate(() => { for (const s of ['[name=dzialalnosc][value=tak]', '[name=rodzaj][value=kosmetyczny]', '[name=osoby][value="1-5"]', '[name=suma][value="100000"]']) document.querySelector('#calc ' + s).click(); });
  await p.emulateMedia({ media: 'print' });
  const r = await p.evaluate(() => {
    const st = (s) => getComputedStyle(document.querySelector(s)), widac = (s) => !!document.querySelector(s).getClientRects().length;
    const kolor = (s) => st(s).borderTopColor;
    return { tytul: widac('#kalkulator .calc-panel:not([hidden]) .calc-panel-title'), ramki: [kolor('#calc .result .btn'), kolor('.szkoda .btn')], wezwanie: widac('.kontakt-tekst .lead'), formularz: widac('#lead'),
      calosc: ['.product', '.pro', '.member-card', '.promo-szkolenia'].filter((s) => st(s).breakInside !== 'avoid'), przelacznik: widac('#calc-switch') };
  });
  ok(r.tytul || r.przelacznik, '5. wydruk: nad kalkulatorem nie ma nazwy ubezpieczenia');
  ok(r.ramki[0] === r.ramki[1], '5. wydruk: ramka „Poproś o polisę” w innym kolorze niż pozostałe: ' + r.ramki);
  ok(!r.calosc.length, '5. wydruk: karty dzielą się między strony: ' + r.calosc);
  ok(r.formularz === r.wezwanie, `5. wydruk: „Zostaw imię i e-mail…” ${r.wezwanie ? 'jest' : 'nie ma'}, formularz ${r.formularz ? 'jest' : 'nie ma'}`);
  // przy otwartym oknie klauzuli drukuje się sama klauzula, w całości i raz
  await p.emulateMedia({ media: 'screen' }); await p.evaluate(() => document.getElementById('klauzula-open').click()); await p.emulateMedia({ media: 'print' });
  const k = await p.evaluate(() => {
    const o = document.getElementById('klauzula-dialog'), t = o.querySelector('.klauzula-body'), c = getComputedStyle(o), widac = (s) => [...document.querySelectorAll(s)].some((e) => e.getClientRects().length);
    return { polozenie: c.position, przyciete: t.scrollHeight > t.clientHeight + 1 || o.scrollHeight > o.clientHeight + 1, reszta: ['.hero-plakat', '#ubezpieczenia', '#calc', '#kontakt', '.site-footer'].filter(widac) };
  });
  ok(k.polozenie === 'absolute' && !k.przyciete, `5. wydruk klauzuli: okno ${k.polozenie}, treść przycięta: ${k.przyciete}`);
  ok(!k.reszta.length, '5. wydruk klauzuli: drukuje się też ' + k.reszta);
  await p.context().close();
}

async function czcionka(b) {
  for (const [w, h] of [[320, 568], [360, 640], [390, 844], [412, 915]]) for (const f of [20, 24, 28, 32]) for (const stan of ['oc', 'tax']) {
    const p = await nowa(b, w, h), opis = `6. ${w} px, czcionka ${f / 16 * 100}%, ${stan}`;
    const c = await p.context().newCDPSession(p);
    await c.send('Page.enable'); await c.send('Page.setFontSizes', { fontSizes: { standard: f, fixed: f } });
    await p.evaluate((stan) => {
      if (stan === 'oc') for (const s of ['[name=dzialalnosc][value=tak]', '[name=rodzaj][value=kosmetologiczny]', '[name=osoby][value="1-5"]', '[name=suma][value="300000"]', '[name=prawna]']) document.querySelector('#calc ' + s).click();
      else { document.getElementById('tab-tax').click(); for (const n of ['przychody', 'sumaTax', 'spory']) document.querySelector(`#calc-tax [name=${n}]`).click(); }
      document.querySelectorAll('main details').forEach((d) => { d.open = true; });
    }, stan);
    await p.waitForTimeout(300);
    const r = await p.evaluate(() => {
      const poza = [], lamane = [], nachodza = [], t = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), g = document.createRange();
      while (t.nextNode()) {
        const n = t.currentNode, e = n.parentElement; if (!n.data.trim() || e.closest('script,style,noscript,.skip,.hp,select,[hidden]') || !e.checkVisibility({ visibilityProperty: true })) continue;
        const cs = getComputedStyle(e); if (cs.clip !== 'auto' || cs.clipPath !== 'none') continue;
        g.selectNodeContents(n);
        if (!e.closest('.table-scroll')) for (const q of g.getClientRects()) if (q.width > 1 && (q.right > innerWidth + 1 || q.left < -1)) { poza.push(`„${n.data.trim().slice(0, 24)}” ${Math.round(q.left)}–${Math.round(q.right)}`); break; }
        // kwota („1 042,00 zł”) i godzina („9:40”) w jednym wierszu
        for (const m of n.data.matchAll(/\d[\d\u00a0]*(?:,\d\d)?\u00a0zł|\b\d{1,2}:\d\d\b/g)) { g.setStart(n, m.index); g.setEnd(n, m.index + m[0].trimEnd().replace(/\u00a0zł$/, '').length); const q = [...g.getClientRects()].filter((x) => x.width > 0.5); if (q.length > 1 && Math.abs(q[0].top - q[q.length - 1].top) > 4) lamane.push(m[0]); }
      }
      for (const w of document.querySelectorAll('.table-scroll tr')) { let pop = null; for (const k of w.cells) { if (!k.getClientRects().length) continue; g.selectNodeContents(k); const q = g.getBoundingClientRect(); if (pop && q.top < pop.bottom - 4 && q.bottom > pop.top + 4 && q.left < pop.right - 1 && q.right > pop.left + 1) nachodza.push(k.textContent.trim()); pop = q; } }
      return { poza, lamane, nachodza };
    });
    ok(!r.poza.length, `${opis}: ${r.poza.length} tekstów poza oknem: ${r.poza.slice(0, 14).join('; ')}`);
    ok(!r.lamane.length, `${opis}: liczby złamane w środku: ${r.lamane.slice(0, 10).join('; ')}`);
    ok(!r.nachodza.length, `${opis}: komórki taryfy nachodzą na siebie: ${r.nachodza.slice(0, 8).join('; ')}`);
    if (stan === 'oc') {
      await p.evaluate(() => document.getElementById('klauzula-open').click()); await p.waitForTimeout(200);
      const k = await p.evaluate(() => { const o = document.getElementById('klauzula-dialog'), q = o.getBoundingClientRect(), t = o.querySelector('.klauzula-body'), z = o.querySelector('.klauzula-close').getBoundingClientRect(), przewija = getComputedStyle(t).overflowY === 'auto' ? t.getBoundingClientRect().height : q.bottom - z.bottom; o.scrollTop = 1e6; const f = o.querySelector('.klauzula-foot a').getBoundingClientRect(); return { czytania: przewija, stopka: f.bottom <= q.bottom + 1, zamknij: z.top >= q.top - 1 && z.bottom <= q.bottom }; });
      ok(k.czytania >= 200, `${opis}: na treść klauzuli zostaje ${Math.round(k.czytania)} px`);
      ok(k.stopka && k.zamknij, `${opis}: okno klauzuli – odnośnik w stopce ${k.stopka}, „Zamknij” ${k.zamknij}`);
    }
    await p.context().close();
  }
}

(async () => {
  const b = await chromium.launch();
  for (const [n, f] of [[1, klikniecia], [2, klawiatura], [3, bezSkryptu], [4, naglowek], [5, wydruk], [6, czcionka]]) if (robic(n)) await f(b);
  await b.close();
  console.log('asercje: ' + asercje);
  if (bledy.length) { console.log('BŁĘDY (' + bledy.length + '):\n- ' + bledy.join('\n- ')); process.exit(1); }
  console.log('OK');
})().catch((e) => { console.error(e); process.exit(1); });
