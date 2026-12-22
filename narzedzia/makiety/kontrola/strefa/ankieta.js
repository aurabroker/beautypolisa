// Kontrola Q5 c (00, decyzja zleceniodawcy 21.12.2026): pusty wzór ankiety ERGO Hestii (zabiegi a–h, Aneks nr 5 pkt 2) do pobrania
// TYLKO po zalogowaniu w Strefie Klienta; na stronach publicznych przy pozycjach a–h jedno zdanie z odnośnikiem do logowania.
// Sprawdza:
//  - Strefa (strefa/panel.html): karta „Wzory dokumentów” na pulpicie właściciela (#wzory) i pracownika (#wzory-prac) – pozycja
//    „Ankieta ERGO Hestii – zabiegi wymagające ankiety (Aneks nr 5, pkt 2 lit. a–h)”, „Pusty wzór · PDF”; odnośnik z atrybutem
//    download do istniejącego pliku, sha256 = wpis typu „ankieta” w snippets/dokumenty-produktowe.json (dostep „strefa-klienta”),
//    rozmiar w tekście odnośnika = rozmiar pliku (KB), pobranie działa (zdarzenie download, nazwa i rozmiar pliku); plik to kopia do
//    publikacji bez danych osobowych w metadanych (pdfinfo: bez pola Author i bez strumienia XMP; w bajtach bez /Author, dc:creator,
//    x:xmpmeta; sha256 ≠ zrodlo_sha256 – poprawka po weryfikacji 21.12.2026, narzedzia/makiety/pdf_bez_autora.py); opis
//    (aria-describedby) – kiedy ankieta jest potrzebna i że wypełnienie i podpis są pod osobistym linkiem od doradcy, nie w Strefie;
//    karta bez data-zakladka – widoczna przy ukrytych zakładkach Praca i Szkolenia (?zakladki=bez-pracy,bez-szkolen) u właściciela
//    i pracownika (także obok pustego stanu), w widoku pracownika (#pracownik, ?rola=pracownik) i bez JS; axe (WCAG 2.2 AA)
//    i brak przewijania w poziomie przy 320 i 1280 px;
//  - pozostałe konta Strefy (poprawka po weryfikacji 21.12.2026 – „tylko po zalogowaniu” = każde konto Strefy): ta sama karta na
//    pulpicie pracodawcy (dam-prace.html#pulpit-pracodawcy, #wzory-pracodawcy), w widoku osoby szukającej pracy („Twoje ogłoszenie”,
//    dam-prace.html#szukam-moje, #wzory-szukam) i organizatora (szkolenia.html#organizator, #wzory-org) – te same asercje karty, axe,
//    320 i 1280 px, pobranie; w widokach publicznych tych stron (#oferty, katalog) karty są niewidoczne;
//  - strony publiczne (makieta-v3, 6 stron produktów, słownik, design-preview, strefa/logowanie, dam-prace, szkolenia – widoki
//    publiczne): w DOM po wczytaniu i po interakcjach żadnego odnośnika ani atrybutu z adresem pliku ankiety (*ankiet*.pdf,
//    „ankieta-oceny-ryzyka”) poza kartami „Wzory dokumentów” w widokach strefy (KARTY_STREFY); logowanie – w „Załóż konto” zdanie,
//    że każde konto (także pracodawcy i „Szukam pracy”) daje dostęp do pustych wzorów (#rejestracja-wzory);
//  - kalkulator (makieta-v3): zdanie #ankieta-wzor pod pozycjami a–h (w #ankieta-pozycje, za #ankieta-info) – ukryte do zaznaczenia
//    „Wykonuję…”, potem widoczne (także przed wyborem pozycji), bez JS widoczne; odnośnik prowadzi do strefa/logowanie.html
//    („Załóż konto” jest na tej stronie); zdanie mówi, że wzór pobierze każde konto, także założone samodzielnie; zdanie nie stoi w regionie aria-live i nie trafia do #calc-status ani do podpowiedzi list
//    (żaden region aria-live go nie powtarza); axe w #ankieta-pozycje;
//  - strona OC (oc-beauty): zdanie #ankieta-wzor w nagłówku sekcji #ankieta, odnośnik do logowania, axe sekcji, 320 i 1280 px.
// Tylko odczyt makiet (file://), nic nie zapisuje w repozytorium; zrzuty – kontrola/wyniki/strefa/.
// Uruchomienie: node narzedzia/makiety/kontrola/strefa/ankieta.js   (kod wyjścia 1 przy błędach)
const path = require('path');
const fs = require('fs');
const crypto = require('crypto');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const REPO = path.resolve(__dirname, '../../../..');
const V3 = REPO + '/docs/koncepcja/design/v3/';
const U = 'file://' + V3;
const OUT = path.join(__dirname, '../wyniki/strefa') + '/';
const AXE = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
fs.mkdirSync(OUT, { recursive: true });

const MANIFEST = JSON.parse(fs.readFileSync(REPO + '/docs/koncepcja/snippets/dokumenty-produktowe.json', 'utf8'));
const WPIS = MANIFEST.dokumenty.find(d => d.typ === 'ankieta');
const PLIK = WPIS && path.join(REPO, WPIS.sciezka);
const LOGOWANIE = 'strefa/logowanie.html';
const ZDANIE = 'Pusty wzór ankiety pobierzesz po zalogowaniu w Strefie Klienta – z każdego konta, także założonego samodzielnie.';
// karty „Wzory dokumentów” w widokach strefy stron mieszanych (widoki publiczne i strefy w jednym pliku makiety)
const KARTY_STREFY = { 'strefa/dam-prace.html': ['wzory-pracodawcy', 'wzory-szukam'], 'strefa/szkolenia.html': ['wzory-org'] };
const PUBLICZNE = ['makieta-v3.html', 'oc-beauty.html', 'tax-protect.html', 'utrata-dochodu.html', 'nnw-dzieci.html', 'grupowe-ergo.html',
  'opieka-medyczna.html', 'slownik.html', 'design-preview.html', 'strefa/logowanie.html', 'strefa/dam-prace.html', 'strefa/szkolenia.html'];

const FAIL = [];
let N = 0;
const ok = (c, m) => { N++; if (!c) { FAIL.push(m); console.log('  FAIL', m); } return !!c; };
const nb = s => (s || '').replace(/[\u00a0\u202f\u2060]/g, ' ').replace(/\s+/g, ' ').trim();

async function open(b, url, opt = {}) {
  const c = await b.newContext({ viewport: { width: opt.w || 1280, height: opt.h || 900 }, deviceScaleFactor: 1, javaScriptEnabled: opt.js !== false, acceptDownloads: true });
  const p = await c.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.goto(U + url, { waitUntil: 'load' });
  await p.waitForTimeout(150);
  p.errs = errs;
  return p;
}
async function axe(p, label, include) {
  await p.addScriptTag({ content: AXE });
  const r = await p.evaluate(async inc => {
    const res = await axe.run({ include: inc }, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] }, resultTypes: ['violations'] });
    return res.violations.map(v => ({ id: v.id, n: v.nodes.length, t: v.nodes.slice(0, 3).map(n => n.target.join(' ')) }));
  }, include);
  ok(!r.length, `axe ${label}: ${JSON.stringify(r)}`);
}
const vis = (p, sel) => p.evaluate(s => { const e = document.querySelector(s); return !!e && e.checkVisibility(); }, sel);
const poziomo = p => p.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth);
/* odnośniki i atrybuty z adresem pliku ankiety w bieżącym DOM (także w skryptach danych i atrybutach data-*);
   bez – elementy wewnątrz dozwolonych kart „Wzory dokumentów” (id) w widokach strefy */
const linkiAnkiety = (p, bez = []) => p.evaluate(bez => {
  const out = [];
  for (const e of document.querySelectorAll('*')) {
    if (bez.some(id => { const k = document.getElementById(id); return k && k.contains(e); })) { continue; }
    for (const a of e.attributes) {
      if (/ankiet[^/"'\s]*\.pdf/i.test(a.value) || /ankieta-oceny-ryzyka/.test(a.value)) { out.push(e.tagName + '[' + a.name + '=' + a.value + ']'); }
    }
  }
  for (const s of document.querySelectorAll('script')) { if (/ankieta-oceny-ryzyka|ankiet[^/"'\s]*\.pdf/i.test(s.textContent)) { out.push('script'); } }
  return out;
}, bez);

async function kartaWzoru(p, id, label) {
  const k = '#' + id;
  ok(await vis(p, k), `${label}: karta ${k} widoczna`);
  ok(nb(await p.textContent(k + ' .card-title')) === 'Wzory dokumentów', `${label}: tytuł karty „Wzory dokumentów”`);
  const d = await p.evaluate(s => {
    const karta = document.querySelector(s), a = karta.querySelector('a[href$=".pdf"]'), li = a && a.closest('li');
    const opis = a && document.getElementById(a.getAttribute('aria-describedby') || '');
    let zak = null;
    for (let e = karta; e; e = e.parentElement) { if (e.hasAttribute('data-zakladka')) { zak = e.getAttribute('data-zakladka'); } }
    return {
      href: a && a.getAttribute('href'), download: a && a.hasAttribute('download'), tekst: a && a.textContent,
      strong: li && li.querySelector('strong').textContent, meta: li && li.querySelector('.meta').textContent,
      opis: opis && opis.textContent, opisWidoczny: !!opis && opis.checkVisibility(), zak,
      live: !!karta.closest('[aria-live],[role="status"],[role="alert"]') || !!karta.querySelector('[aria-live],[role="status"],[role="alert"]'),
      ile: karta.querySelectorAll('a[href$=".pdf"]').length,
    };
  }, k);
  ok(d.ile === 1 && d.download, `${label}: jeden odnośnik do PDF z atrybutem download (${d.ile}, download=${d.download})`);
  const plik = d.href && path.resolve(V3 + 'strefa/', d.href);
  ok(plik && plik === PLIK && fs.existsSync(plik), `${label}: odnośnik → plik z dokumenty-produktowe.json (${d.href})`);
  if (plik && fs.existsSync(plik)) {
    const buf = fs.readFileSync(plik);
    ok(crypto.createHash('sha256').update(buf).digest('hex') === WPIS.sha256, `${label}: sha256 pliku = manifest`);
    const kb = Math.round(buf.length / 1024);
    ok(nb(d.tekst) === `Pobierz pusty wzór (PDF, ${kb} KB): ankieta ERGO Hestii`, `${label}: nazwa odnośnika z formatem i rozmiarem (${kb} KB): ${nb(d.tekst)}`);
  }
  ok(nb(d.strong) === 'Ankieta ERGO Hestii – zabiegi wymagające ankiety (Aneks nr 5, pkt 2 lit. a–h)', `${label}: nazwa pozycji: ${nb(d.strong)}`);
  ok(/^Pusty wzór · PDF · 2 strony/.test(nb(d.meta)), `${label}: „Pusty wzór · PDF”: ${nb(d.meta)}`);
  ok(d.opisWidoczny && /potrzebna, gdy/.test(nb(d.opis)) && /pod osobistym linkiem od doradcy Aura Expert/.test(nb(d.opis)) && /nie w Strefie Klienta/.test(nb(d.opis)),
    `${label}: opis – kiedy potrzebna, wypełnienie i podpis pod osobistym linkiem, nie w Strefie: ${nb(d.opis)}`);
  // Q11 (22.12.2026): wycena indywidualna to zawsze ankieta – także przy więcej niż 8 osobach bez pozycji a–h
  ok(/któryś z tych zabiegów albo gdy zabiegi wykonuje więcej niż 8 osób – wtedy całą składkę OC wycenia indywidualnie ERGO Hestia\./.test(nb(d.opis)),
    `${label}: opis – ankieta także przy więcej niż 8 osobach (Q11): ${nb(d.opis)}`);
  ok(!/wypełnij|formularz ankiety w Strefie|odpowiedzi/i.test(nb(d.opis)), `${label}: opis nie zapowiada wypełniania ani odpowiedzi w Strefie`);
  ok(d.zak === null, `${label}: karta bez data-zakladka (D44 – nie znika przy ukrytych zakładkach)`);
  ok(!d.live, `${label}: karta bez regionu aria-live`);
}

(async () => {
  const b = await chromium.launch();
  ok(WPIS && WPIS.dostep === 'strefa-klienta' && fs.existsSync(PLIK), 'manifest: wpis ankiety z dostep „strefa-klienta”, plik istnieje');
  ok(!/sprzed-aneksu-5/.test(WPIS.sciezka), 'manifest: nazwa pliku bez „sprzed-aneksu-5”');
  // kopia do publikacji (client-forms, podgląd): bez imienia i nazwiska w metadanych – nazwiska nie wypisujemy
  {
    const info = execFileSync('pdfinfo', [PLIK]).toString(), raw = fs.readFileSync(PLIK);
    ok(!/^Author:/m.test(info) && /^Metadata Stream:\s+no$/m.test(info), 'plik wzoru: bez pola Author i bez strumienia XMP (pdfinfo)');
    ok(!raw.includes('/Author') && !raw.includes('dc:creator') && !raw.includes('x:xmpmeta'), 'plik wzoru: w bajtach bez /Author, dc:creator i XMP');
    ok(/^[0-9a-f]{64}$/.test(WPIS.zrodlo_sha256 || '') && WPIS.zrodlo_sha256 !== WPIS.sha256 && fs.statSync(PLIK).size === WPIS.rozmiar_bajty,
      'manifest: sha256 i rozmiar kopii do publikacji, zrodlo_sha256 źródła (inny plik)');
  }

  // ---------- 1. Strefa: pulpit właściciela i pracownika, 320 i 1280 px ----------
  for (const w of [1280, 320]) {
    console.log(`-- panel ${w} px`);
    let p = await open(b, 'strefa/panel.html#pulpit', { w });
    ok(await p.evaluate(() => document.body.getAttribute('data-role')) === 'owner', `${w}: pulpit właściciela (data-role=owner)`);
    await kartaWzoru(p, 'wzory', `właściciel ${w}`);
    ok(!(await vis(p, '#wzory-prac')), `${w}: karta pracownika ukryta w widoku właściciela`);
    ok(await poziomo(p), `${w}: panel #pulpit bez przewijania w poziomie`);
    await axe(p, `panel #wzory ${w}`, [['#wzory']]);
    if (w === 1280) {
      const [d] = await Promise.all([p.waitForEvent('download', { timeout: 5000 }).catch(() => null), p.click('#wzory a[download]')]);
      ok(d && d.suggestedFilename() === path.basename(PLIK), `pobranie (właściciel): zdarzenie download, plik ${d && d.suggestedFilename()}`);
      if (d) { ok(fs.statSync(await d.path()).size === WPIS.rozmiar_bajty, 'pobranie: rozmiar = manifest'); }
      ok(/panel\.html#pulpit$/.test(p.url()), 'pobranie nie zmienia strony');
    }
    await p.screenshot({ path: OUT + `ankieta-wlasciciel-${w}.png`, fullPage: false, clip: await p.$eval('#wzory', e => { e.scrollIntoView(); const r = e.getBoundingClientRect(); return { x: 0, y: Math.max(0, r.top - 8), width: innerWidth, height: Math.min(innerHeight - Math.max(0, r.top - 8), r.height + 16) }; }) });
    ok(!p.errs.length, `${w}: panel bez błędów JS: ${p.errs.join(' | ')}`);
    await p.context().close();

    p = await open(b, 'strefa/panel.html#pracownik', { w });
    ok(await p.evaluate(() => document.body.getAttribute('data-role')) === 'employee', `${w}: pulpit pracownika (data-role=employee)`);
    await kartaWzoru(p, 'wzory-prac', `pracownik ${w}`);
    ok(!(await vis(p, '#wzory')), `${w}: karta właściciela ukryta w widoku pracownika`);
    ok(await vis(p, '#pracownik .alert'), `${w}: pracownik – informacja „Polisy salonu widzi właściciel konta” zostaje`);
    ok(await poziomo(p), `${w}: panel #pracownik bez przewijania w poziomie`);
    await axe(p, `panel #pracownik ${w}`, [['#pracownik']]);
    if (w === 1280) {
      const [d] = await Promise.all([p.waitForEvent('download', { timeout: 5000 }).catch(() => null), p.click('#wzory-prac a[download]')]);
      ok(d && d.suggestedFilename() === path.basename(PLIK), `pobranie (pracownik): zdarzenie download, plik ${d && d.suggestedFilename()}`);
    }
    await p.context().close();

    // ukryte obie zakładki (D44): karta zostaje u właściciela i pracownika; u pracownika obok pustego stanu
    p = await open(b, 'strefa/panel.html?zakladki=bez-pracy,bez-szkolen#pulpit', { w });
    ok(await p.evaluate(() => document.documentElement.getAttribute('data-ukryte')) === 'praca szkolenia', `${w}: ?zakladki – obie zakładki ukryte`);
    ok(await vis(p, '#wzory') && !(await vis(p, '#pulpit a.shortcut[href^="szkolenia.html"]')), `${w}: obie ukryte – karta wzorów zostaje (właściciel), kafel Szkoleń znika`);
    await p.evaluate(() => { location.hash = 'pracownik'; }); await p.waitForTimeout(120);
    ok(await vis(p, '#wzory-prac') && await vis(p, '#pracownik .zak-pusto'), `${w}: obie ukryte – karta wzorów (pracownik) obok pustego stanu`);
    await axe(p, `panel #pracownik (obie ukryte) ${w}`, [['#pracownik']]);
    await p.context().close();

    p = await open(b, 'strefa/panel.html?rola=pracownik&zakladki=bez-pracy#pracownik', { w });
    ok(await vis(p, '#wzory-prac') && await vis(p, '#pracownik .zak-hint'), `${w}: ?rola=pracownik, jedna zakładka ukryta – karta wzorów i podpowiedź`);
    await p.context().close();
  }
  // bez JS: wszystkie ekrany pod sobą – obie karty widoczne, odnośnik działa bez skryptu
  {
    const p = await open(b, 'strefa/panel.html', { js: false });
    ok(await vis(p, '#wzory') && await vis(p, '#wzory-prac'), 'bez JS: obie karty „Wzory dokumentów” widoczne');
    ok(await p.$eval('#wzory a[download]', a => a.getAttribute('href')) === path.relative(V3 + 'strefa', PLIK), 'bez JS: odnośnik do pliku');
    await p.context().close();
  }

  // ---------- 1b. pozostałe konta Strefy: pracodawca, osoba szukająca pracy, organizator (każde konto – poprawka po weryfikacji) ----------
  for (const w of [1280, 320]) {
    console.log(`-- pozostałe konta ${w} px`);
    for (const [u, id, label, widok] of [['strefa/dam-prace.html#pulpit-pracodawcy', 'wzory-pracodawcy', 'pracodawca', '#pulpit-pracodawcy'],
      ['strefa/dam-prace.html#szukam-moje', 'wzory-szukam', 'osoba szukająca pracy', '#szukam-moje'],
      ['strefa/szkolenia.html#organizator', 'wzory-org', 'organizator', '#organizator']]) {
      const p = await open(b, u, { w });
      await kartaWzoru(p, id, `${label} ${w}`);
      ok(await p.evaluate(([i, v]) => { const k = document.getElementById(i), s = k && k.closest('section.view'); return !!s && '#' + s.id === v && s.getAttribute('data-ctx') !== 'public'; }, [id, widok]),
        `${label} ${w}: karta w widoku strefy ${widok}`);
      ok(await poziomo(p), `${label} ${w}: bez przewijania w poziomie`);
      await axe(p, `${label} #${id} ${w}`, [['#' + id]]);
      if (w === 1280) {
        const [d] = await Promise.all([p.waitForEvent('download', { timeout: 5000 }).catch(() => null), p.click(`#${id} a[download]`)]);
        ok(d && d.suggestedFilename() === path.basename(PLIK), `pobranie (${label}): zdarzenie download, plik ${d && d.suggestedFilename()}`);
        if (d) { ok(fs.statSync(await d.path()).size === WPIS.rozmiar_bajty, `pobranie (${label}): rozmiar = manifest`); }
        await p.screenshot({ path: OUT + `ankieta-${id}-${w}.png`, fullPage: false, clip: await p.$eval('#' + id, e => { e.scrollIntoView(); const r = e.getBoundingClientRect(); return { x: 0, y: Math.max(0, r.top - 8), width: innerWidth, height: Math.min(innerHeight - Math.max(0, r.top - 8), r.height + 16) }; }) });
      }
      ok(!p.errs.length, `${label} ${w}: bez błędów JS: ${p.errs.join(' | ')}`);
      await p.context().close();
    }
  }

  // ---------- 2. strony publiczne: bez odnośników do pliku ankiety (poza kartami w widokach strefy) ----------
  console.log('-- strony publiczne');
  for (const s of PUBLICZNE) {
    const p = await open(b, s);
    const karty = KARTY_STREFY[s] || [];
    const l = await linkiAnkiety(p, karty);
    ok(!l.length, `${s}: bez odnośnika do pliku ankiety poza kartami w widokach strefy (Q5 c): ${l.join(', ')}`);
    for (const id of karty) {
      ok(!(await vis(p, '#' + id)), `${s}: widok publiczny (${await p.evaluate(() => location.hash || 'domyślny')}) – karta #${id} niewidoczna`);
    }
    await p.context().close();
  }
  {
    const t = fs.existsSync(V3 + LOGOWANIE) ? fs.readFileSync(V3 + LOGOWANIE, 'utf8') : '';
    ok(/Załóż konto/.test(t), 'strefa/logowanie.html istnieje i ma „Załóż konto”');
    const p = await open(b, LOGOWANIE + '#s-rej');
    const r = await p.evaluate(() => { const e = document.getElementById('rejestracja-wzory'); return e && { t: e.textContent, a: e.querySelectorAll('a').length }; });
    ok(r && /Każde konto w Strefie Klienta/.test(nb(r.t)) && /konto pracodawcy i konto „Szukam pracy”/.test(nb(r.t)) && /pustych wzorów dokumentów/.test(nb(r.t)) && /ankiety ERGO Hestii do indywidualnej wyceny OC\./.test(nb(r.t)) && r.a === 0,
      `logowanie: zdanie o pustych wzorach dla każdego konta w „Załóż konto”, bez odnośnika do pliku: ${r && nb(r.t)}`);
    await p.context().close();
  }

  // ---------- 3. kalkulator (makieta-v3): zdanie pod pozycjami a–h ----------
  for (const w of [1280, 320]) {
    console.log(`-- kalkulator ${w} px`);
    const p = await open(b, 'makieta-v3.html#kalkulator', { w });
    ok(!(await vis(p, '#ankieta-wzor')), `${w}: zdanie ukryte, dopóki „Wykonuję…” nie jest zaznaczone`);
    const pol = await p.evaluate(() => {
      const z = document.getElementById('ankieta-wzor'), poz = document.getElementById('ankieta-pozycje'), info = document.getElementById('ankieta-info');
      return { wPoz: !!poz && poz.contains(z), poInfo: !!(info && (info.compareDocumentPosition(z) & Node.DOCUMENT_POSITION_FOLLOWING)),
        live: !!z.closest('[aria-live],[role="status"],[role="alert"]'), href: z.querySelector('a') && z.querySelector('a').getAttribute('href'),
        linki: z.querySelectorAll('a').length, tekst: z.textContent };
    });
    ok(pol.wPoz && pol.poInfo, `${w}: zdanie w #ankieta-pozycje, za #ankieta-info`);
    ok(!pol.live, `${w}: zdanie poza regionami aria-live`);
    ok(pol.linki === 1 && pol.href === LOGOWANIE, `${w}: jedyny odnośnik – do logowania (${pol.href})`);
    ok(nb(pol.tekst) === ZDANIE, `${w}: brzmienie zdania: ${nb(pol.tekst)}`);
    await p.locator('label:has(#ankieta)').click(); await p.waitForTimeout(150);
    ok(await vis(p, '#ankieta-wzor'), `${w}: po zaznaczeniu „Wykonuję…” zdanie widoczne (przed wyborem pozycji)`);
    await p.locator('label:has(#g4-01)').click(); await p.waitForTimeout(250);
    ok(await vis(p, '#ankieta-wzor') && await vis(p, '#ankieta-info'), `${w}: pozycja d) – zdanie i dokumenty widoczne`);
    const live = await p.evaluate(() => [...document.querySelectorAll('[aria-live],[role="status"],[role="alert"]')].map(e => e.textContent).join(' | '));
    ok(!/Pusty wzór/.test(live), `${w}: żaden region aria-live nie powtarza zdania o wzorze`);
    ok(!(await linkiAnkiety(p)).length, `${w}: kalkulator po wyborze pozycji a–h – bez odnośnika do pliku ankiety`);
    ok(await poziomo(p), `${w}: kalkulator bez przewijania w poziomie`);
    await axe(p, `kalkulator #ankieta-pozycje ${w}`, [['#ankieta-pozycje']]);
    if (w === 1280) {
      await p.click('#ankieta-wzor a'); await p.waitForLoadState('load');
      ok(/\/strefa\/logowanie\.html$/.test(p.url()), `odnośnik ze zdania → logowanie (${p.url()})`);
    }
    ok(!p.errs.length, `${w}: kalkulator bez błędów JS: ${p.errs.join(' | ')}`);
    await p.context().close();
  }
  {
    const p = await open(b, 'makieta-v3.html#kalkulator', { js: false });
    ok(await vis(p, '#ankieta-wzor'), 'kalkulator bez JS: zdanie widoczne pod pozycjami a–h');
    await p.context().close();
  }

  // ---------- 4. strona OC: zdanie w nagłówku sekcji #ankieta ----------
  for (const w of [1280, 320]) {
    const p = await open(b, 'oc-beauty.html#ankieta', { w });
    const d = await p.evaluate(() => {
      const z = document.getElementById('ankieta-wzor');
      return z && { w: z.closest('section') && z.closest('section').id, head: !!z.closest('.zlista-head'), tekst: z.textContent,
        href: [...z.querySelectorAll('a')].map(a => a.getAttribute('href')) };
    });
    ok(d && d.w === 'ankieta' && d.head, `oc-beauty ${w}: zdanie w nagłówku sekcji #ankieta`);
    ok(d && nb(d.tekst) === ZDANIE && d.href.length === 1 && d.href[0] === LOGOWANIE, `oc-beauty ${w}: zdanie i odnośnik do logowania: ${d && nb(d.tekst)} ${d && d.href}`);
    ok(await vis(p, '#ankieta-wzor') && await poziomo(p), `oc-beauty ${w}: zdanie widoczne, bez przewijania w poziomie`);
    await axe(p, `oc-beauty #ankieta ${w}`, [['#ankieta .zlista-head']]);
    await p.context().close();
  }

  await b.close();
  console.log(FAIL.length ? `BŁĘDY: ${FAIL.length} z ${N}` : `OK (${N} asercji)`);
  process.exit(FAIL.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
