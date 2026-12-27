#!/usr/bin/env node
// Kalkulator Tax Protect na makieta-v3.html – przewodnik jak w kalkulatorze OC (decyzja zleceniodawcy 18.11.2026, wariant A; 00 D46 d;
// wspólny kod przewodnikKrokow i klasy .krok / .kroki-on).
//   * start: żadna opcja nie jest zaznaczona, bez kwoty w polu wyniku (#tax-cena) i na pasku ceny (#tax-peek-cena), stan „empty”,
//     wariant taryfy ukryty, przycisk nieaktywny z etykietą braku; bieżący krok 1 (aria-current="step"), dalsze – „dalej”;
//   * kroki 1 przychody firmy → 2 suma ubezpieczenia → 3 liczba sporów w roku: bieżący = pierwszy brakujący (kolejność dowolna), „✓”
//     i „Gotowe”, wiersz stanu „Krok N z 3 · Teraz: …” jako opis grupy (aria-describedby), wskazówka pod polem wyniku; #tax-status –
//     jedno ogłoszenie na zmianę kroku („Krok N z 3. …”), żadnego przy kliknięciu bez zmiany kroku i wyniku; bez przewijania i bez
//     przenoszenia fokusu; jednorazowy puls (brak przy prefers-reduced-motion: reduce);
//   * cena dopiero po trzech odpowiedziach: 8 wariantów = tabela taryfy na tax-protect.html (#taryfa; źródło taryfy) i tabela „Pełna
//     taryfa Tax Protect” (#taryfa-tax); przychody powyżej 3 mln zł albo 2–4 spory – wycena indywidualna (jak dotąd);
//   * przycisk „Poproś o polisę Tax Protect”: nieaktywny przed kompletem (komunikat przy polu, fokus na polu, temat formularza bez
//     zmian), po komplecie – lead z polami przychody / sumaTax / spory; pola leada idą za kalkulatorem po kliknięciu, przycisk OC przejmuje
//     formularz (i odwrotnie);
//   * przełączanie OC ↔ Tax Protect nie miesza stanów (kroki, komunikaty, wskazówki, pasek ceny, unikalne id);
//   * klawiatura: Tab do pól, Spacja i strzałki w grupach, Enter na nieaktywnym przycisku → fokus na brakującym polu;
//   * adres: ?przychody=…&sumaTax=…&spory=… (komplet – kwota, część – bieżący krok bez kwoty, nieznana wartość pominięta i usunięta
//     przy zapisie), #kalkulator-tax i odnośnik data-calc="tax" – zakładka Tax Protect bez kwoty przed odpowiedziami;
//   * 320, 390 i 1440 px: bez przewijania w poziomie, wiersz stanu w jednej linii, pasek ceny (< 1024 px) – wskazówka kroku bez kwoty,
//     po komplecie kwota, w wycenie indywidualnej krótkie „do wyceny” bez obcięcia (jak OC); „2–4 spory” – łącznik słowa (U+2060) po
//     półpauzie, zakres w jednym wierszu; axe-core (WCAG 2.2 AA) na stronie z zakładką Tax Protect (start i krok 2) – po zakończeniu
//     skończonych animacji (odsłanianie sekcji, przejścia obwódek), bez wyścigu; style kroków też po animacjach; bez błędów JS;
//   * bez JS: nic nie jest zaznaczone, bez kwoty i bez przewodnika, przycisk jest zwykłym odnośnikiem do formularza, tabela taryfy jest;
//     obwódka pól (.calc fieldset) przezroczysta – włączenie przewodnika bez błysku ramki w kolorze tekstu;
//   * strona v4 (MAKIETA=…; rozpoznanie – wersja(), jak w t_przewodnik.js): działanie, teksty i dostępność bez zmian, a wygląd według v4:
//     bieżący krok wyróżnia tło i numer w kolorze serca z logo (zamiast złotej ramki), dalsze – bez tła, szary numer, pytanie granatowe,
//     pełne krycie; bez JS pola nie mają ramki, odstępów ani tła, więc przewodnik nie włącza się z błyskiem.
// Uruchom: node narzedzia/makiety/kontrola/oc/t_przewodnik_tax.js   (kod wyjścia 1 przy błędzie; wymaga npm install w narzedzia/makiety)
'use strict';
const path = require('path');
const { chromium } = require('playwright');

const REPO = path.resolve(__dirname, '../../../..');
const V3 = path.join(REPO, 'docs/koncepcja/design/v3/');
const PAGE = 'file://' + (process.env.MAKIETA ? path.resolve(process.env.MAKIETA) : V3 + 'makieta-v3.html');
const AXE = require.resolve('axe-core/axe.min.js');
const NB = '\u00a0';
const KROKI = ['tax-przychody', 'tax-suma', 'tax-spory'];
const REV = ['r250', 'r500', 'r1m', 'r3m'], REV_ID = { r250: 't-r1', r500: 't-r2', r1m: 't-r3', r3m: 't-r4', ind: 't-r5' };
const SUMA_ID = { t50: 't-s1', t100: 't-s2' };
const bledy = [];
let asercje = 0;
const ok = (war, opis) => { asercje++; if (!war) bledy.push(opis); };
const kwota = (t) => /\d|zł/.test(t);
// kanał alfa koloru z getComputedStyle („rgb(…)” – 1, „rgba(…, a)” – a)
const alfa = (c) => { const v = (c.match(/rgba?\(([^)]+)\)/) || [, '0,0,0,1'])[1].split(',').map(Number); return v.length === 4 ? v[3] : 1; };
// v4: barwy z logo zapisane wprost (serce #D30C54, granat #2A3B68)
const SERCE = [211, 12, 84, 255], GRANAT = [42, 59, 104, 255];
// wersja strony głównej: po tokenie barwy w :root (v4 – --color-aksamit, v3 – --color-gold), nigdy po nazwie pliku; brak obu to błąd testu
async function wersja(b, adres) {
  const p = await b.newPage();
  await p.goto(adres, { waitUntil: 'load' });
  const w = await p.evaluate(() => {
    const ma = (token) => getComputedStyle(document.documentElement).getPropertyValue(token).trim() !== '';
    return ma('--color-aksamit') ? 'v4' : ma('--color-gold') ? 'v3' : null;
  });
  await p.close();
  if (!w) throw new Error('nieznana wersja strony głównej – w :root nie ma ani --color-aksamit (v4), ani --color-gold (v3): ' + adres);
  return w;
}
// barwy z CSS jako [r, g, b, krycie] 0–255 – z canvas, więc niezależnie od zapisu (rgb(), rgba(), oklch())
const barwy = (p, lista) => p.evaluate((l) => {
  const c = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true });
  return l.map((x) => { c.clearRect(0, 0, 1, 1); c.fillStyle = x; c.fillRect(0, 0, 1, 1); return [...c.getImageData(0, 0, 1, 1).data]; });
}, lista);
const taSama = (x, y) => x.every((v, i) => Math.abs(v - y[i]) <= 1);   // 1 – zaokrąglenie przy przeliczeniu oklch na sRGB
const kontrast = (x, y) => {
  const lum = (c) => { const v = c.slice(0, 3).map((k) => k / 255).map((k) => (k <= 0.03928 ? k / 12.92 : ((k + 0.055) / 1.055) ** 2.4)); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
  const [jasny, ciemny] = [lum(x), lum(y)].sort((m, n) => n - m);
  return (jasny + 0.05) / (ciemny + 0.05);
};
// koniec animacji i przejść w czasie (wejście nagłówka i hero, przejścia obwódek kroków) i przewijania do kotwicy – bez wyścigu z kontrolą
// stylów i axe; animacje odsłaniania przewijaniem (.rv-rise, animation-timeline: view()) zależą od pozycji, nie od czasu – pomijane
const spokoj = async (p) => {
  await p.waitForFunction(() => document.getAnimations().every((a) => a.playState !== 'running' || a.timeline !== document.timeline
    || a.effect.getComputedTiming().endTime === Infinity), null, { timeout: 10000 });
  await p.waitForFunction(() => new Promise((ok) => { const y = scrollY; setTimeout(() => ok(scrollY === y), 150); }), null, { timeout: 10000 });
};

// stan kalkulatora Tax z DOM
const stan = (p) => p.evaluate((ids) => {
  const f = document.getElementById('calc-tax'), cta = document.getElementById('tax-cta'), pk = f.querySelector('.calc-peek');
  return {
    zazn: [...f.querySelectorAll('input:checked')].map((i) => i.id),
    kroki: ids.map((id) => { const e = document.getElementById(id); return { cur: e.getAttribute('aria-current'), stan: e.dataset.krokStan || null,
      nr: (e.querySelector('.krok-nr') || {}).textContent || null, st: (e.querySelector('.krok-stan') || {}).textContent || null, opis: e.getAttribute('aria-describedby') }; }),
    cena: document.getElementById('tax-cena').textContent, dop: document.getElementById('tax-cena-dop').textContent,
    wynik: document.getElementById('tax-wynik').dataset.state, blok: document.getElementById('tax-taryfa-blok').hidden, taryfa: document.getElementById('tax-taryfa').textContent,
    wk: document.getElementById('tax-wynik-krok').hidden ? null : document.getElementById('tax-wynik-krok').textContent,
    cta: cta.textContent, ctaDis: cta.getAttribute('aria-disabled'),
    peek: { k: pk.dataset.krok || null, st: pk.dataset.state, lab: pk.querySelector('span').textContent, txt: pk.querySelector('strong').textContent, href: pk.getAttribute('href') },
  };
}, KROKI);
const stanOc = (p) => p.evaluate(() => ({
  zazn: [...document.querySelectorAll('#calc input:checked')].map((i) => i.id), cena: document.getElementById('cena').textContent,
  cur: [...document.querySelectorAll('#calc .krok')].map((e) => e.getAttribute('aria-current')).join(),
  wk: document.getElementById('wynik-krok').textContent, status: document.getElementById('calc-status').textContent,
  peek: document.getElementById('calc-peek-cena').textContent,
}));
// rejestr zmian #tax-status i #calc-status (każda zmiana treści = jedno ogłoszenie)
const nasluch = (p) => p.evaluate(() => {
  window.__tax = []; window.__oc = [];
  const t = document.getElementById('tax-status'), o = document.getElementById('calc-status');
  new MutationObserver(() => window.__tax.push(t.textContent)).observe(t, { childList: true, characterData: true, subtree: true });
  new MutationObserver(() => window.__oc.push(o.textContent)).observe(o, { childList: true, characterData: true, subtree: true });
});
const ogl = (p) => p.evaluate(() => ({ tax: window.__tax.slice(), oc: window.__oc.slice() }));
// klik w stronie (element.click()) – sprawdza, że przewodnik sam nie przewija ani nie przenosi fokusu
const klik = async (p, id) => { await p.evaluate((i) => document.getElementById(i).click(), id); await p.waitForTimeout(650); };
const puls = (p) => p.evaluate(() => document.getAnimations().filter((a) => a.animationName === 'krok-puls').map((a) => a.effect.target.id));
const lead = (p) => p.evaluate(() => {
  const f = document.getElementById('lead').elements, w = document.getElementById('kontakt-wynik');
  return { temat: f.product.value, pola: ['przychody', 'sumaTax', 'spory'].map((n) => f[n].value), wyl: ['przychody', 'sumaTax', 'spory'].map((n) => f[n].disabled),
    ocWyl: ['rodzaje', 'osoby', 'suma'].every((n) => f[n].disabled), wynik: w.hidden ? null : w.textContent, produkt: w.dataset.produkt || null };
});

(async () => {
  const b = await chromium.launch();
  const v4 = (await wersja(b, PAGE)) === 'v4';

  // ---------- 0. taryfa z danych: tabela na stronie produktu (tax-protect.html#taryfa – źródło) = tabela „Pełna taryfa Tax Protect”
  const TARYFA = {};
  {
    const p = await b.newPage();
    const czytaj = (sel) => p.evaluate((s) => [...document.querySelectorAll(s + ' tbody tr')].map((tr) => [...tr.querySelectorAll('th,td')].map((c) => c.textContent.trim())), sel);
    await p.goto('file://' + V3 + 'tax-protect.html');
    const prod = await czytaj('#taryfa table');
    await p.goto(PAGE);
    const kalk = await czytaj('#taryfa-tax table');
    ok(prod.length === 5 && prod[4][1] === 'wycena indywidualna', 'tabela taryfy na tax-protect.html: 4 progi + wycena indywidualna: ' + JSON.stringify(prod));
    prod.slice(0, 4).forEach((r, i) => { TARYFA[REV[i]] = { t50: r[1], t100: r[2] }; });
    ok(JSON.stringify(kalk.map((r) => r.slice(1))) === JSON.stringify(prod.slice(0, 4).map((r) => r.slice(1))), 'tabela „Pełna taryfa Tax Protect” = tabela na tax-protect.html: ' + JSON.stringify(kalk));
    ok(Object.values(TARYFA).every((r) => /^\d\u00a0\d{3}\u00a0zł$/.test(r.t50) && /^\d\u00a0\d{3}\u00a0zł$/.test(r.t100)), 'kwoty w tabeli z twardymi spacjami: ' + JSON.stringify(TARYFA));
    await p.close();
  }

  // ---------- 1. przewodnik (1280 px, ruch dozwolony): start, kroki, kolejność dowolna, ogłoszenia, cena po trzech odpowiedziach
  {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: 'no-preference' });
    const p = await ctx.newPage();
    const errs = []; p.on('pageerror', (e) => errs.push(e.message));
    await p.goto(PAGE + '#kalkulator-tax');
    await p.waitForTimeout(400);
    await spokoj(p);
    let s = await stan(p);
    ok(await p.evaluate(() => document.getElementById('tab-tax').getAttribute('aria-selected') === 'true' && !document.getElementById('kalkulator-tax').hidden), 'start: #kalkulator-tax otwiera zakładkę Tax Protect');
    ok(s.zazn.length === 0, 'start: żadna opcja nie jest zaznaczona: ' + s.zazn);
    ok(!kwota(s.cena) && s.cena === 'Zaznacz przychody firmy.' && s.dop === '' && s.wynik === 'empty', 'start: bez kwoty w polu wyniku: ' + JSON.stringify([s.cena, s.dop, s.wynik]));
    ok(!kwota(s.peek.txt) && s.peek.st === 'empty', 'start: pasek ceny bez kwoty: ' + JSON.stringify(s.peek));
    ok(s.blok && s.taryfa === '', 'start: wariant taryfy ukryty');
    ok(s.ctaDis === 'true' && s.cta === 'Najpierw zaznacz przychody firmy', 'start: przycisk nieaktywny z etykietą braku: ' + s.cta);
    ok(s.kroki.map((x) => x.cur).join() === 'step,,' && s.kroki.map((x) => x.stan).join() === 'teraz,dalej,dalej', 'start: bieżący krok 1: ' + JSON.stringify(s.kroki));
    ok(s.kroki.map((x) => x.nr).join() === '1,2,3', 'start: numery 1, 2, 3');
    ok(s.kroki[0].st === `Krok 1 z${NB}3 · Teraz: zaznacz przychody firmy` && s.kroki[1].st === `Krok 2 z${NB}3` && s.kroki[2].st === `Krok 3 z${NB}3`, 'start: wiersze stanu: ' + s.kroki.map((x) => x.st));
    ok(s.kroki.map((x) => x.opis).join() === 'tax-krok-stan-1,tax-krok-stan-2,tax-krok-stan-3', 'aria-describedby kroków = wiersz stanu: ' + s.kroki.map((x) => x.opis));
    ok(s.wk === `Krok 1 z${NB}3: przychody firmy`, 'start: wskazówka pod polem wyniku: ' + s.wk);
    ok(await p.evaluate(() => [...document.querySelectorAll('#calc-tax .krok-nr')].every((e) => e.getAttribute('aria-hidden') === 'true') && document.querySelector('#calc-tax .calc-form').classList.contains('kroki-on')), 'numery aria-hidden, .kroki-on na polach Tax');
    const nazwa = await p.evaluate(() => { const l = document.querySelector('#tax-spory > legend').cloneNode(true); l.querySelectorAll('[aria-hidden="true"]').forEach((x) => x.remove()); return l.textContent.replace(/\s+/g, ' ').trim(); });
    ok(nazwa === 'Ile sporów w roku chcesz ubezpieczyć?Taryfa obejmuje jeden pełny spór podatkowy w roku', 'nazwa grupy sporów bez numeru: ' + nazwa);
    ok((await p.textContent('#tax-status')) === '' && (await puls(p)).length === 0, 'start: bez ogłoszenia i bez pulsu');
    // wyróżnienie bieżącego kroku: v3 – złota obwódka i legenda taupe w dalszych, v4 – tło kroku i numer w kolorze serca, dalej szary numer
    if (v4) {
      const w = await p.evaluate((ids) => {
        const g = (e) => getComputedStyle(e), pola = ids.map((id) => document.getElementById(id));
        return { tla: pola.map((f) => g(f).backgroundColor), numery: pola.map((f) => g(f.querySelector('.krok-nr')).color), legendy: pola.map((f) => g(f.querySelector('legend')).color),
          krycie: pola.map((f) => g(f).opacity), arkusz: g(pola[0].closest('.calc-form')).backgroundColor, teraz: g(pola[0].querySelector('.krok-wiecej')).color, szary: g(document.documentElement).getPropertyValue('--color-muted') };
      }, KROKI);
      const tla = await barwy(p, w.tla), numery = await barwy(p, w.numery), legendy = await barwy(p, w.legendy), [arkusz, teraz, szary] = await barwy(p, [w.arkusz, w.teraz, w.szary]);
      ok(tla[0][3] === 255 && arkusz[3] === 255 && Math.max(...tla[0].map((x, i) => Math.abs(x - arkusz[i]))) >= 8 && tla.slice(1).every((x) => x[3] === 0) && taSama(numery[0], SERCE) && numery.slice(1).every((x) => !taSama(x, SERCE)),
        'tło i numer w kolorze serca tylko na bieżącym kroku (jak OC): ' + JSON.stringify({ tla, arkusz, numery }));
      ok(w.krycie.every((x) => x === '1') && legendy.every((x) => taSama(x, GRANAT)) && numery.slice(1).every((x) => taSama(x, szary)) && kontrast(szary, arkusz) >= 4.5,
        'dalszy krok: szary numer, pytanie granatowe, pełne krycie: ' + JSON.stringify({ krycie: w.krycie, legendy, numery, szary }));
      ok(kontrast(teraz, tla[0]) >= 5, '„Teraz: …” na tle bieżącego kroku – kontrast ≥ 5:1: ' + kontrast(teraz, tla[0]).toFixed(2));
    } else {
      const css = await p.evaluate(() => { const g = (id) => getComputedStyle(document.getElementById(id)), l = (id) => getComputedStyle(document.querySelector('#' + id + ' > legend'));
        return { b1: g('tax-przychody').borderTopColor, b2: g('tax-suma').borderTopColor, o2: g('tax-suma').opacity, l2: l('tax-suma').color, l1: l('tax-przychody').color }; });
      ok(css.b1 === 'rgb(184, 151, 90)' && alfa(css.b2) === 0 && css.o2 === '1' && css.l2 === 'rgb(95, 87, 77)' && css.l1 === 'rgb(42, 59, 104)',
        'obwódka tylko na bieżącym kroku, dalszy przygaszony kolorem (jak OC): ' + JSON.stringify(css));
    }

    await nasluch(p);
    // kolejność dowolna: suma przed przychodami – bieżący nadal krok 1, krok 2 „Gotowe”, bez ogłoszenia i bez kwoty
    await klik(p, 't-s1');
    s = await stan(p);
    let o = await ogl(p);
    ok(s.kroki.map((x) => x.stan).join() === 'teraz,gotowe,dalej' && s.kroki[0].cur === 'step', 'suma przed przychodami: bieżący nadal krok 1, krok 2 gotowe: ' + s.kroki.map((x) => x.stan));
    ok(s.kroki[1].nr === '✓' && s.kroki[1].st === `Krok 2 z${NB}3 · Gotowe`, 'krok 2: „✓” i „Gotowe”');
    ok(o.tax.length === 0 && !kwota(s.cena) && !kwota(s.peek.txt), 'suma przed przychodami: bez ogłoszenia i bez kwoty: ' + JSON.stringify([o.tax, s.cena]));
    // przychody: bieżący krok 3, jedno ogłoszenie z numerem kroku, puls, bez przewijania i bez przenoszenia fokusu
    await p.locator('#t-r2').scrollIntoViewIfNeeded();
    await p.focus('#t-r2');
    const y0 = await p.evaluate(() => scrollY);
    await klik(p, 't-r2');
    s = await stan(p);
    o = await ogl(p);
    ok(s.kroki.map((x) => x.cur).join() === ',,step' && s.kroki[2].st === `Krok 3 z${NB}3 · Teraz: zaznacz liczbę sporów`, 'po przychodach: bieżący krok 3: ' + s.kroki[2].st);
    ok(o.tax.length === 1 && o.tax[0] === `Krok 3 z${NB}3. Zaznacz liczbę sporów w${NB}roku.`, 'zmiana kroku: jedno ogłoszenie z numerem kroku: ' + JSON.stringify(o.tax));
    ok(!kwota(s.cena) && s.cena === `Zaznacz liczbę sporów w${NB}roku.` && !kwota(s.peek.txt) && s.blok, 'dwie odpowiedzi: nadal bez kwoty i bez wariantu: ' + JSON.stringify([s.cena, s.peek.txt]));
    ok(s.ctaDis === 'true' && s.cta === 'Najpierw zaznacz liczbę sporów', 'dwie odpowiedzi: przycisk nieaktywny: ' + s.cta);
    ok(s.wk === `Krok 3 z${NB}3: liczba sporów w${NB}roku`, 'wskazówka pod wynikiem: krok 3: ' + s.wk);
    ok((await p.evaluate(() => scrollY)) === y0 && (await p.evaluate(() => document.activeElement.id)) === 't-r2', 'zmiana kroku nie przewija strony i nie przenosi fokusu');
    ok(JSON.stringify(await puls(p)) === '["tax-spory"]', 'zmiana kroku: jeden puls na kroku 3: ' + JSON.stringify(await puls(p)));
    // inna odpowiedź w wykonanym kroku (krok i wynik bez zmian) – bez ogłoszenia
    await p.waitForTimeout(1500);
    await klik(p, 't-r3');
    o = await ogl(p);
    ok(o.tax.length === 1 && (await puls(p)).length === 0, 'zmiana bez zmiany kroku i wyniku: bez ogłoszenia i bez pulsu: ' + JSON.stringify(o.tax));
    // komplet: cena = taryfa (r1m, t50), wszystkie kroki „✓”, ogłoszenie kwoty bez numeru kroku, przycisk aktywny
    await klik(p, 't-d1');
    s = await stan(p);
    o = await ogl(p);
    ok(s.cena === TARYFA.r1m.t50 && s.dop === 'rocznie' && s.wynik === 'price', 'komplet: cena = taryfa (do 1 mln zł, 50 000 zł): ' + s.cena + ' / ' + TARYFA.r1m.t50);
    ok(s.kroki.every((x) => x.cur === null && x.stan === 'gotowe' && x.nr === '✓') && s.wk === null, 'komplet: wszystkie kroki „✓”, bez aria-current i wskazówki');
    ok(!s.blok && s.taryfa === `Przychody do 1${NB}mln${NB}zł suma ubezpieczenia 50${NB}000${NB}zł · 1${NB}spór w${NB}roku`, 'komplet: wariant taryfy: ' + s.taryfa);
    ok(s.ctaDis === null && s.cta === `Poproś o${NB}polisę Tax Protect`, 'komplet: przycisk aktywny: ' + s.cta);
    ok(s.peek.k === null && s.peek.txt === TARYFA.r1m.t50 && s.peek.href === '#tax-wynik' && s.peek.lab === 'Tax Protect rocznie', 'komplet: pasek ceny z kwotą: ' + JSON.stringify(s.peek));
    ok(o.tax.length === 2 && o.tax[1] === `Tax Protect: przychody do 1${NB}mln${NB}zł, suma ubezpieczenia 50${NB}000${NB}zł, 1${NB}spór w${NB}roku. Składka roczna: ${TARYFA.r1m.t50}.`,
      'komplet: jedno ogłoszenie kwoty bez numeru kroku: ' + JSON.stringify(o.tax.slice(1)));
    // 8 wariantów = tabela; przychody powyżej 3 mln zł albo 2–4 spory – wycena indywidualna (jak dotąd)
    for (const r of REV) for (const t of ['t50', 't100']) {
      await p.check('#' + REV_ID[r]); await p.check('#' + SUMA_ID[t]); await p.check('#t-d1');
      s = await stan(p);
      ok(s.cena === TARYFA[r][t] && s.wynik === 'price' && s.peek.txt === TARYFA[r][t], `cena ${r}/${t} = tabela: ${s.cena} / ${TARYFA[r][t]}`);
    }
    await p.check('#t-d2');
    s = await stan(p);
    ok(s.cena === 'Wycena indywidualna' && s.wynik === 'individual' && s.cta === `Poproś o${NB}wycenę indywidualną` && s.ctaDis === null && s.peek.txt === 'do wyceny', '2–4 spory: wycena indywidualna (pasek ceny – krótkie „do wyceny”, jak OC): ' + JSON.stringify([s.cena, s.cta, s.peek.txt]));
    await p.check('#t-d1'); await p.check('#t-r5');
    s = await stan(p);
    ok(s.cena === 'Wycena indywidualna' && s.wynik === 'individual' && /powyżej 3.mln.zł/.test(s.taryfa), 'przychody powyżej 3 mln zł: wycena indywidualna: ' + JSON.stringify([s.cena, s.taryfa]));
    // kalkulator OC bez zmian (od 21.12.2026 – Q14, zmiana celowa – 4 kroki OC: bieżący krok 1 to pytanie o działalność gospodarczą)
    const oc = await stanOc(p);
    // stan startowy OC (od poprawki po weryfikacji Q14, 21.12.2026): brak odpowiedzi na pierwsze pytanie – oc_taryfa BRAK_DZIALALNOSC
    ok(oc.zazn.length === 0 && oc.cena === 'Odpowiedz, czy prowadzisz działalność gospodarczą.' && oc.cur === 'step,,,' && oc.status === '' && (await ogl(p)).oc.length === 0, 'kalkulator OC bez zmian po odpowiedziach Tax: ' + JSON.stringify(oc));
    ok(errs.length === 0, 'błędy JS: ' + errs);
    await ctx.close();
  }

  // ---------- 2. przycisk i formularz kontaktu; przełączanie OC ↔ Tax Protect nie miesza stanów
  {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
    const p = await ctx.newPage();
    const errs = []; p.on('pageerror', (e) => errs.push(e.message));
    await p.goto(PAGE);
    await p.waitForTimeout(300);
    await nasluch(p);
    // OC: krok 2
    await klik(p, 'r-kosmetyczny');
    // zakładka Tax: start bez zmian
    await p.click('#tab-tax');
    let s = await stan(p);
    ok(s.zazn.length === 0 && s.kroki[0].cur === 'step' && !kwota(s.cena), 'Tax po odpowiedzi w OC: nadal krok 1, bez kwoty: ' + JSON.stringify([s.zazn, s.cena]));
    // nieaktywny przycisk: komunikat przy polu, fokus na pierwszej opcji brakującego pola, temat formularza bez zmian
    await p.locator('#tax-cta').click({ force: true });
    let r = await p.evaluate(() => { const b = document.getElementById('tax-przychody-brak'), a = document.activeElement;
      return { vis: !!b && !b.hidden, txt: b && b.textContent, fokus: a.id, opis: a.getAttribute('aria-describedby') || '', temat: document.getElementById('l-produkt').value, hash: location.hash }; });
    ok(r.vis && r.txt === 'Zaznacz przychody firmy.' && r.fokus === 't-r1' && r.opis.split(' ').includes('tax-przychody-brak'), 'nieaktywny przycisk: komunikat przy polu i fokus: ' + JSON.stringify(r));
    ok(r.temat === '' && r.hash !== '#kontakt', 'nieaktywny przycisk: temat formularza bez zmian, bez przejścia do formularza: ' + JSON.stringify(r));
    await klik(p, 't-r1');
    r = await p.evaluate(() => ({ hid: document.getElementById('tax-przychody-brak').hidden, opis: document.getElementById('t-r1').getAttribute('aria-describedby') || '' }));
    ok(r.hid && !r.opis.includes('tax-przychody-brak'), 'komunikat przy polu znika po uzupełnieniu: ' + JSON.stringify(r));
    // zakładka OC: stan OC bez zmian (liczba osób), ogłoszenia rozdzielone; od 21.12.2026 (Q14, zmiana celowa) liczba osób to krok 3 z 4
    // (krok 1 – pytanie o działalność gospodarczą, wykonany bez odpowiedzi po rozpoczęciu ścieżki gabinetu)
    await p.click('#tab-oc');
    let oc = await stanOc(p);
    ok(oc.zazn.join() === 'r-kosmetyczny' && oc.cur === ',,step,' && oc.wk === `Krok 3 z${NB}4: liczba osób` && oc.peek === 'Zaznacz liczbę osób', 'OC po odpowiedzi w Tax: nadal liczba osób (krok 3): ' + JSON.stringify(oc));
    let o = await ogl(p);
    ok(o.oc.length === 1 && /^Krok 3 z/.test(o.oc[0]) && o.tax.length === 1 && o.tax[0] === `Krok 2 z${NB}3. Wybierz sumę ubezpieczenia.`, 'ogłoszenia OC i Tax rozdzielone: ' + JSON.stringify(o));
    ok(await p.evaluate(() => { const ids = [...document.querySelectorAll('[id]')].map((e) => e.id); return ids.length === new Set(ids).size; }), 'id na stronie bez powtórzeń');
    ok(/rodzaj=kosmetyczny/.test(await p.evaluate(() => location.search)) && /przychody=r250/.test(await p.evaluate(() => location.search)), 'adres: odpowiedzi obu kalkulatorów');
    // Tax: komplet i przycisk → lead Tax Protect
    await p.click('#tab-tax');
    await p.check('#t-s2'); await p.check('#t-d1');
    await p.locator('#tax-cta').click(); await p.waitForTimeout(50);
    let l = await lead(p);
    ok(l.temat === 'tax-protect' && l.produkt === 'tax-protect' && l.pola.join() === '250000,100000,1' && l.wyl.every((x) => !x) && l.ocWyl
      && l.wynik === `Wynik kalkulatora Tax Protect: przychody do 250${NB}tys.${NB}zł, suma ubezpieczenia 100${NB}000${NB}zł, 1${NB}spór w${NB}roku – ${TARYFA.r250.t100} rocznie.`,
      'przycisk po komplecie: lead Tax Protect: ' + JSON.stringify(l));
    // po przycisku lead idzie za kalkulatorem Tax (jak OC)
    await p.check('#t-r4'); await p.check('#t-d2'); await p.waitForTimeout(50);
    l = await lead(p);
    ok(l.pola.join() === '3000000,100000,2-4' && /2–\u20604.spory w.roku – wycena indywidualna\.$/.test(l.wynik) && l.wyl.every((x) => !x), 'zmiana po przycisku: lead z nowym wynikiem: ' + JSON.stringify(l));
    // przycisk OC przejmuje formularz, zmiany Tax go nie nadpisują
    await p.click('#tab-oc');
    await p.check('#o-1-5'); await p.check('#s-200000');
    await p.locator('#cta-oferta').click(); await p.waitForTimeout(50);
    await p.click('#tab-tax');
    await p.check('#t-d1'); await p.waitForTimeout(50);
    l = await lead(p);
    ok(l.temat === 'oc-beauty' && l.produkt === 'oc-beauty' && l.wyl.every((x) => x) && /^Wynik kalkulatora: /.test(l.wynik), 'po przycisku OC zmiana Tax nie nadpisuje formularza: ' + JSON.stringify(l));
    ok(errs.length === 0, 'błędy JS (przycisk, przełączanie): ' + errs);
    await ctx.close();
  }

  // ---------- 3. klawiatura: Tab do pól, Spacja i strzałki, Enter na nieaktywnym przycisku
  {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
    const p = await ctx.newPage();
    await p.goto(PAGE + '#kalkulator-tax');
    await p.waitForTimeout(300);
    await p.focus('#tab-tax');
    await p.keyboard.press('Tab');
    let a = await p.evaluate(() => document.activeElement.id);
    ok(a === 't-r1', 'Tab z zakładki: pierwsza opcja przychodów: ' + a);
    await p.keyboard.press('Space');
    await p.waitForTimeout(100);
    let s = await stan(p);
    ok(s.zazn.join() === 't-r1' && s.kroki[1].cur === 'step' && (await p.evaluate(() => document.activeElement.id)) === 't-r1', 'Spacja: przychody zaznaczone, bieżący krok 2, fokus bez zmian');
    await p.keyboard.press('Tab');
    await p.keyboard.press('ArrowRight');
    await p.waitForTimeout(100);
    s = await stan(p);
    ok(s.zazn.join() === 't-r1,t-s2' && s.kroki[2].cur === 'step' && !kwota(s.cena), 'Tab + strzałka: suma 100 000 zł, bieżący krok 3, bez kwoty: ' + JSON.stringify(s.zazn));
    // Enter na nieaktywnym przycisku: fokus na brakującym polu (liczba sporów)
    await p.focus('#tax-cta');
    await p.keyboard.press('Enter');
    await p.waitForTimeout(100);
    a = await p.evaluate(() => document.activeElement.id);
    ok(a === 't-d1' && await p.evaluate(() => !document.getElementById('tax-spory-brak').hidden), 'Enter na nieaktywnym przycisku: fokus na liczbie sporów i komunikat przy polu: ' + a);
    await p.keyboard.press('Space');
    await p.waitForTimeout(700);
    s = await stan(p);
    ok(s.cena === TARYFA.r250.t100 && s.ctaDis === null && await p.evaluate(() => document.getElementById('tax-spory-brak').hidden), 'Spacja na „1 spór”: cena = taryfa, przycisk aktywny, komunikat przy polu ukryty: ' + s.cena);
    ok((await p.textContent('#tax-status')).endsWith(`Składka roczna: ${TARYFA.r250.t100}.`), 'ogłoszenie kwoty po klawiaturze: ' + await p.textContent('#tax-status'));
    await ctx.close();
  }

  // ---------- 4. adres i odnośniki: komplet, część, nieznana wartość; data-calc="tax"
  {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
    const p = await ctx.newPage();
    await p.goto(PAGE + '?przychody=r500&sumaTax=t100&spory=1#kalkulator-tax');
    await p.waitForTimeout(300);
    let s = await stan(p);
    ok(s.cena === TARYFA.r500.t100 && s.kroki.every((x) => x.stan === 'gotowe') && s.peek.txt === TARYFA.r500.t100, 'adres z kompletem: kwota z taryfy: ' + s.cena);
    await p.goto(PAGE + '?przychody=r1m#kalkulator-tax');
    await p.waitForTimeout(300);
    s = await stan(p);
    ok(s.zazn.join() === 't-r3' && s.kroki[1].cur === 'step' && !kwota(s.cena) && !kwota(s.peek.txt) && s.peek.k === '2', 'adres z częścią odpowiedzi: krok 2, bez kwoty: ' + JSON.stringify([s.zazn, s.cena, s.peek]));
    await p.goto(PAGE + '?przychody=r9m&sumaTax=%3Cscript%3E#kalkulator-tax');
    await p.waitForTimeout(300);
    s = await stan(p);
    ok(s.zazn.length === 0 && s.kroki[0].cur === 'step', 'nieznane wartości w adresie pominięte: ' + s.zazn);
    await klik(p, 't-r1');
    const q = await p.evaluate(() => location.search);
    ok(/przychody=r250/.test(q) && !/sumaTax/.test(q) && !/r9m/.test(q), 'zapis adresu: nieznane wartości usunięte: ' + q);
    // odnośnik z kafla produktu (data-calc="tax") – zakładka Tax Protect, pasek bez kwoty
    await p.goto(PAGE);
    await p.waitForTimeout(300);
    await p.locator('#tax-protect a[data-calc="tax"]').click();
    await p.waitForTimeout(300);
    s = await stan(p);
    ok(await p.evaluate(() => document.getElementById('tab-tax').getAttribute('aria-selected') === 'true'), 'data-calc="tax": zakładka Tax Protect');
    ok(!kwota(s.cena) && !kwota(s.peek.txt) && s.peek.k === '1', 'data-calc="tax": bez kwoty przed odpowiedziami: ' + JSON.stringify(s.peek));
    await ctx.close();
  }

  // ---------- 4b. otwarta zakładka Tax Protect: każdy odnośnik „Oblicz składkę OC” do kalkulatora (menu, szuflada, pasek akcji, treść) otwiera OC
  {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' });
    const p = await ctx.newPage();
    await p.goto(PAGE);
    await p.waitForTimeout(300);
    const r = await p.evaluate(() => {
      const tab = (i) => document.getElementById(i).getAttribute('aria-selected') === 'true';
      const linki = [...document.querySelectorAll('a[href="#kalkulator"]')].filter((a) => /^Oblicz składkę OC$/.test(a.textContent.replace(/\s+/g, ' ').trim()));
      return linki.map((a) => {
        document.getElementById('tab-tax').click();
        const przed = tab('tab-tax');
        a.click();
        return [(a.closest('.mega') ? 'menu' : a.closest('details.menu') ? 'szuflada' : a.closest('#pasek-akcji') ? 'pasek' : 'treść'), przed, tab('tab-oc')];
      });
    });
    const miejsca = r.map((x) => x[0]);
    ok(['menu', 'szuflada', 'pasek', 'treść'].every((m) => miejsca.includes(m)), 'odnośniki „Oblicz składkę OC”: menu, szuflada, pasek akcji i treść: ' + miejsca);
    ok(r.every((x) => x[1] && x[2]), '„Oblicz składkę OC” przy otwartej zakładce Tax Protect otwiera OC: ' + JSON.stringify(r));
    await ctx.close();
  }

  // ---------- 5. ograniczony ruch: przewodnik działa, bez pulsu
  {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
    const p = await ctx.newPage();
    await p.goto(PAGE + '#kalkulator-tax');
    await p.waitForTimeout(300);
    await klik(p, 't-r1');
    ok((await stan(p)).kroki[1].cur === 'step' && (await puls(p)).length === 0 && !(await p.evaluate(() => document.querySelector('#calc-tax .krok-puls'))), 'reduced motion: krok 2, bez pulsu');
    await ctx.close();
  }

  // ---------- 6. bez JS: nic nie jest zaznaczone, bez kwoty i bez przewodnika; przycisk – odnośnik do formularza; tabela taryfy
  {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, javaScriptEnabled: false });
    const p = await ctx.newPage();
    await p.goto(PAGE);
    const r = await p.evaluate(() => {
      const f = document.getElementById('calc-tax'), pk = f.querySelector('.calc-peek'), cta = document.getElementById('tax-cta');
      return { zazn: f.querySelectorAll('input:checked').length, krok: f.querySelectorAll('.krok,.krok-nr,.krok-stan,[aria-current="step"],.kroki-on').length,
        cena: document.getElementById('tax-cena').textContent, peek: pk.querySelector('strong').textContent, peekVis: getComputedStyle(pk).visibility,
        wk: document.getElementById('tax-wynik-krok').hidden, blok: document.getElementById('tax-taryfa-blok').hidden,
        cta: cta.getAttribute('href') + '|' + cta.getAttribute('aria-disabled') + '|' + cta.textContent,
        pola: [...f.querySelectorAll('input')].filter((i) => { const l = i.nextElementSibling.getBoundingClientRect(); return l.width > 0 && l.height > 0; }).length,
        tabela: document.querySelectorAll('#taryfa-tax tbody tr').length, panel: !document.getElementById('kalkulator-tax').hidden,
        // pola przed włączeniem przewodnika: v3 – obwódka przezroczysta (.calc fieldset), przejście do .kroki-on > .krok startuje bez błysku
        // ramki; v4 – pole nie ma żadnej ramki, odstępów ani tła
        ramki: ['tax-przychody', 'tax-suma', 'tax-spory', 'kalk-osoby'].map((id) => getComputedStyle(document.getElementById(id)).borderTopColor),
        pudla: ['tax-przychody', 'tax-suma', 'tax-spory', 'kalk-osoby'].map((id) => { const s = getComputedStyle(document.getElementById(id)); return [s.borderTopWidth, s.borderLeftWidth, s.paddingTop, s.paddingLeft, s.backgroundColor].join('/'); }) };
    });
    if (v4) ok(r.pudla.every((x) => x === '0px/0px/0px/0px/rgba(0, 0, 0, 0)'), 'bez przewodnika: pola bez ramki, odstępów i tła: ' + r.pudla.join(' | '));
    else ok(r.ramki.every((c) => alfa(c) === 0), 'bez przewodnika: obwódka pól przezroczysta (bez błysku ramki w kolorze tekstu na starcie): ' + r.ramki);
    ok(r.zazn === 0 && r.krok === 0 && r.wk && r.blok, 'bez JS: nic nie jest zaznaczone, bez przewodnika: ' + JSON.stringify(r));
    ok(!/\d/.test(r.cena) && !/\d/.test(r.peek) && r.peekVis === 'hidden', 'bez JS: bez kwoty, pasek ceny niewidoczny: ' + JSON.stringify(r));
    ok(r.cta === `#kontakt|null|Poproś o${NB}polisę Tax Protect` && r.pola === 9 && r.tabela === 4 && r.panel, 'bez JS: przycisk – odnośnik do formularza, 9 opcji, tabela taryfy: ' + JSON.stringify(r));
    await ctx.close();
  }

  // ---------- 7. szerokości: przewijanie w poziomie, wiersz stanu w jednej linii, pasek ceny, axe
  for (const w of [320, 390, 1440]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 860 } });
    const p = await ctx.newPage();
    const errs = []; p.on('pageerror', (e) => errs.push(e.message));
    await p.goto(PAGE + '#kalkulator-tax');
    await p.waitForTimeout(400);
    await spokoj(p);
    const linie = () => p.evaluate(() => [...document.querySelectorAll('#calc-tax .krok-stan')].map((e) => Math.round(e.getBoundingClientRect().height / parseFloat(getComputedStyle(e).lineHeight))));
    const pk = () => p.evaluate(() => { const a = document.querySelector('#calc-tax .calc-peek'), st = a.querySelector('strong');
      return { k: a.dataset.krok || null, vis: getComputedStyle(a).visibility, h: a.getBoundingClientRect().height, lab: a.querySelector('span').textContent, txt: st.textContent, href: a.getAttribute('href'), cut: st.scrollWidth > st.clientWidth + 1 }; });
    const l0 = await linie(), p0 = await pk();
    const sw0 = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    const axe = async (opis) => {
      await spokoj(p);
      await p.addScriptTag({ path: AXE });
      const v = await p.evaluate(async () => (await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } })).violations
        .map((x) => x.id + ' (' + x.nodes.length + '): ' + x.nodes.slice(0, 3).map((n) => n.target.join(' ')).join(' | ')));
      ok(v.length === 0, `${w} ${opis}: axe WCAG 2.2 AA – ${v.join('; ')}`);
    };
    await axe('start (zakładka Tax Protect)');
    await klik(p, 't-r2');
    const l1 = await linie(), p1 = await pk();
    await axe('krok 2 bieżący');
    await klik(p, 't-s1');
    const p2 = await pk();
    await klik(p, 't-d1');
    const l3 = await linie(), p3 = await pk();
    ok([...l0, ...l1, ...l3].every((n) => n === 1), `${w}: wiersz stanu w jednej linii: ${l0} | ${l1} | ${l3}`);
    if (w < 1024) {
      ok(p0.k === '1' && p0.vis === 'visible' && p0.lab === `Krok 1 z${NB}3 · Teraz` && p0.txt === 'Zaznacz przychody firmy' && p0.href === '#tax-przychody' && !p0.cut && p0.h <= 72,
        `${w}: pasek ceny – wskazówka kroku 1, bez kwoty: ` + JSON.stringify(p0));
      ok(p1.k === '2' && p1.txt === 'Wybierz sumę ubezpieczenia' && p1.href === '#tax-suma' && !p1.cut && !kwota(p1.txt), `${w}: pasek ceny – krok 2: ` + JSON.stringify(p1));
      ok(p2.k === '3' && p2.txt === 'Zaznacz liczbę sporów' && p2.href === '#tax-spory' && !p2.cut && !kwota(p2.txt) && p2.h <= 72, `${w}: pasek ceny – krok 3, bez kwoty: ` + JSON.stringify(p2));
      ok(p3.k === null && p3.lab === 'Tax Protect rocznie' && p3.txt === TARYFA.r500.t50 && p3.href === '#tax-wynik', `${w}: pasek ceny po komplecie – kwota: ` + JSON.stringify(p3));
    }
    // wycena indywidualna (2–4 spory): pasek ceny – krótkie „do wyceny” bez obcięcia (jak OC); zakres „2–4” w jednym wierszu (U+2060)
    await klik(p, 't-d2');
    const p4 = await pk();
    if (w < 1024) ok(p4.txt === 'do wyceny' && p4.cut === false && p4.vis === 'visible', `${w}: pasek ceny w wycenie indywidualnej – „do wyceny” bez obcięcia: ` + JSON.stringify(p4));
    const zakres = await p.evaluate(() => {
      const sm = document.querySelector('#tax-taryfa small'), t = sm && sm.firstChild, i = t ? t.data.indexOf('2–') : -1;
      if (i < 0) return { brak: sm ? sm.textContent : null };
      const j = t.data.indexOf('4', i), top = (a) => { const r = document.createRange(); r.setStart(t, a); r.setEnd(t, a + 1); return r.getBoundingClientRect().top; };
      return { wj: t.data.charAt(i + 2) === '\u2060', jeden: Math.abs(top(i + 1) - top(j)) < 2, tekst: t.data };
    });
    ok(zakres.wj && zakres.jeden, `${w}: „2–4 spory” – łącznik słowa po półpauzie, zakres w jednym wierszu: ` + JSON.stringify(zakres));
    await klik(p, 't-d1');
    const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    ok(sw0 <= 0 && sw <= 0, `${w}: przewijanie w poziomie (${sw0} / ${sw} px)`);
    // kafle opcji bez przelewania treści
    const przelew = await p.evaluate(() => [...document.querySelectorAll('#calc-tax .opt label')].filter((l) => l.scrollWidth > l.clientWidth).map((l) => l.textContent));
    ok(przelew.length === 0, `${w}: kafle Tax bez przelewania treści: ${przelew}`);
    ok(errs.length === 0, `${w}: błędy JS: ${errs}`);
    await ctx.close();
  }

  await b.close();
  console.log(`asercje: ${asercje}`);
  console.log(bledy.length ? 'BŁĘDY (' + bledy.length + '):\n' + bledy.join('\n') : 'OK');
  process.exit(bledy.length ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
