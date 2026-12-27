#!/usr/bin/env node
// Strona główna (makieta-v3.html) po uwagach zleceniodawcy z 16.11.2026: przewodnik po krokach kalkulatora OC, większy przełącznik
// produktów (sekcja III) i osobne kafle produktów (sekcja II).
//   * przewodnik: kroki 1 rodzaj działalności → 2 liczba osób → 3 suma gwarancyjna; od 21.12.2026 (00, Q14 – zmiana celowa) najpierw
//     krok 1 – pytanie „Prowadzisz działalność gospodarczą?” (4 kroki w ścieżce gabinetu; bez odpowiedzi wykonany po rozpoczęciu ścieżki
//     gabinetu – rodzaj, liczba osób albo suma; ścieżka „Nie” – kontrola/oc/t_bez_dzialalnosci.js); bieżący = pierwszy brakujący (kolejność dowolna –
//     np. najpierw suma), aria-current="step" tylko na bieżącym polu, wykonane – „✓” i „Gotowe”, dalsze – „dalej”; wiersz stanu jest
//     opisem grupy (aria-describedby); ta sama wskazówka pod polem wyniku (#wynik-krok) i na pasku ceny na telefonie (390 px);
//     komunikat #calc-status: dokładnie jeden przy każdej zmianie kroku (z „Krok N z 3”), żadnego przy kliknięciu, które kroku
//     ani wyniku nie zmienia; bez przewijania i bez przenoszenia fokusu; wiersz stanu w jednej linii, kafelki bieżącego kroku nie
//     przesuwają się po kliknięciu; jednorazowy puls obwódki (animacja krok-puls) – brak przy prefers-reduced-motion: reduce;
//     bez JS – brak podświetlenia, numerów i wskazówek, wszystkie pola widoczne.
//   * sekcja III: przełącznik „OC dla branży beauty / Tax Protect” – role tab/tablist, aria-selected, wysokość ≥ 88 px (≥ 104 px
//     poniżej 480 px, tafla 4 px, kafel ≥ 47% kontenera), na telefonie cała szerokość kontenera.
//   * sekcja II: 6 kafli z odstępem ≥ 16 px w poziomie i w pionie, promień 10 px, bez backdrop-filter.
//   * sekcja IV (uwaga zleceniodawcy 16.11.2026: „dodajmy Trycholog w Sekcji IV – i musimy dodać jeszcze Masażysta”; 00 D46 e):
//     8 kart zawodów (ostatnie: Trycholog – data-rodzaj kosmetyczny, Masażysta – masaz) z ikonami lux-trycholog i lux-masazysta
//     z sprite'a strony (symbol z treścią, ikona 48–54 px); siatka 4 (≥ 1024 px) / 2 (≥ 480 px) / 1 kolumna – zawsze pełne wiersze,
//     karty w obrębie tafli, tekst karty bez przelewania.
//   * 320, 390, 768, 1280, 1440 px: brak przewijania w poziomie, axe-core (WCAG 2.2 AA: wcag2a, wcag2aa, wcag21a, wcag21aa,
//     wcag22aa) na całej stronie – w stanie startowym i z bieżącym krokiem 2 (kalkulator po zaznaczeniu rodzaju działalności).
//   * runda 3 weryfikacji: od 1200 px rodzaje działalności w trzech kolumnach – kafle bez przelewania treści i ze znacznikiem pola
//     w ramce (1200, 1280, 1366, 1440, 1920 px).
//   * strona v4 (docs/koncepcja/design/v4/index.html przez MAKIETA=…; rozpoznanie – wersja(), po tokenie w :root): asercje o działaniu,
//     tekstach, stanach i dostępności bez zmian, a wygląd według kierunku v4 „Aksamit i cennik”:
//       – bieżący krok wyróżnia tło i numer w kolorze serca z logo (zamiast złotej ramki), wiersz „Teraz: …” ma kontrast ≥ 5:1; dalsze
//         kroki: bez tła, szary numer, pytanie granatowe, pełne krycie; bez JS – żadnego tła;
//       – wiersz stanu ma stałą wysokość jednej linii, więc sprawdzany jest też brak uciętego tekstu;
//       – przełącznik: dwie równe zakładki; pasek ceny do 1200 px (v3: do 1024 px), stąd dodatkowa szerokość 1024 px;
//       – sześć pozycji cennika na całą szerokość kontenera, jedna pod drugą, nie stykają się (odstęp ≥ 8 px), rogi z tokena --radius-duzy;
//       – sekcja „Dla kogo”: lista bez ikon w 2 kolumnach (do 960 px – w jednej), przy każdym zawodzie kwota z taryfy programu;
//       – rodzaje działalności w kalkulatorze w dwóch kolumnach, pole zaznaczenia przed tekstem, w ramce.
// Uruchom: node narzedzia/makiety/kontrola/oc/t_przewodnik.js   (kod wyjścia 1 przy błędzie; wymaga npm install w narzedzia/makiety)
'use strict';
const path = require('path');
const { chromium } = require('playwright');

const REPO = path.resolve(__dirname, '../../../..');
const PAGE = 'file://' + (process.env.MAKIETA ? path.resolve(process.env.MAKIETA) : path.join(REPO, 'docs/koncepcja/design/v3/makieta-v3.html'));
const AXE = require.resolve('axe-core/axe.min.js');
const NB = ' ';
const SZER = { v3: [320, 390, 768, 1280, 1440], v4: [320, 390, 768, 1024, 1280, 1440] };
// od 21.12.2026 (Q14) pierwszy krok – pytanie o działalność gospodarczą (zmiana celowa); dawne asercje kroków 1–3 = kroki 2–4
const KROKI = ['kalk-dzialalnosc', 'kalk-rodzaje', 'kalk-osoby', 'kalk-sumy'];
// v4: barwy z logo zapisane wprost (serce #D30C54, granat #2A3B68) i kwoty przy zawodach policzone z taryfy (do 5 osób, suma 100 000 zł)
const SERCE = [211, 12, 84, 255], GRANAT = [42, 59, 104, 255];
const SN = path.join(REPO, 'docs/koncepcja/snippets');
const T = require(path.join(SN, 'taryfa-oc-beauty.json')), O = require(path.join(SN, 'oc-skladka.js'));
const odKwoty = (rodzaj) => 'od ' + O.skladkaOc({ rodzaje: [rodzaj], osoby: '1-5', suma: '100000', ochronaPrawna: false, zabiegiAnkieta: [], zabiegi: [] }, T).kwota + ' zł rocznie';
// wersja strony głównej: po tokenie barwy w :root (v4 „Aksamit i cennik” – --color-aksamit, v3 – --color-gold), nigdy po nazwie pliku;
// strona bez żadnego z nich to błąd testu, nie domysł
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
  return l.map((b) => { c.clearRect(0, 0, 1, 1); c.fillStyle = b; c.fillRect(0, 0, 1, 1); return [...c.getImageData(0, 0, 1, 1).data]; });
}, lista);
const taSama = (a, b) => a.every((x, i) => Math.abs(x - b[i]) <= 1);   // 1 – zaokrąglenie przy przeliczeniu oklch na sRGB
const kontrast = (a, b) => {
  const lum = (c) => { const v = c.slice(0, 3).map((x) => x / 255).map((x) => (x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4)); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
  const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m);
  return (x + 0.05) / (y + 0.05);
};

const bledy = [];
let asercje = 0;
const ok = (war, opis) => { asercje++; if (!war) bledy.push(opis); };

// stan przewodnika z DOM
const stan = (p) => p.evaluate((ids) => ids.map((id) => {
  const f = document.getElementById(id);
  return { id, cur: f.getAttribute('aria-current'), stan: f.dataset.krokStan || null, nr: (f.querySelector('.krok-nr') || {}).textContent || null,
    st: (f.querySelector('.krok-stan') || {}).textContent || null, opis: f.getAttribute('aria-describedby') };
}), KROKI);
// rejestr zmian #calc-status (każda zmiana treści = jedno ogłoszenie)
const nasluch = (p) => p.evaluate(() => {
  window.__ogl = [];
  const s = document.getElementById('calc-status');
  new MutationObserver(() => window.__ogl.push(s.textContent)).observe(s, { childList: true, characterData: true, subtree: true });
});
const ogl = (p) => p.evaluate(() => window.__ogl.slice());
// klik bez przewijania przez Playwright (element.click() w stronie) – sprawdza, że przewodnik sam nie przewija ani nie przenosi fokusu
const klik = async (p, id) => { await p.evaluate((i) => document.getElementById(i).click(), id); await p.waitForTimeout(650); };
// koniec skończonych animacji i przejść (transition border-color .krok, krok-puls) – styl odczytany w trakcie przejścia miałby kolor pośredni
// (poprawka po weryfikacji 22.12.2026; jak spokoj() w t_przewodnik_tax.js)
const spokoj = (p) => p.waitForFunction(() => document.getAnimations().every((a) => a.playState !== 'running' || a.timeline !== document.timeline
  || a.effect.getComputedTiming().endTime === Infinity), null, { timeout: 10000 });
// „rgba(r, g, b, 1)” i „rgb(r, g, b)” to ten sam kolor
const kolor = (c) => c.replace(/^rgba\((.*), 1\)$/, 'rgb($1)');
const puls = (p) => p.evaluate(() => document.getAnimations().filter((a) => a.animationName === 'krok-puls').map((a) => a.effect.target.id || (a.effect.target.closest && a.effect.target.closest('fieldset') || {}).id));

(async () => {
  const b = await chromium.launch();
  const W = await wersja(b, PAGE), v4 = W === 'v4';

  // ---------- 1. przewodnik (1280 px, ruch dozwolony)
  {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: 'no-preference' });
    const p = await ctx.newPage();
    const errs = []; p.on('pageerror', (e) => errs.push(e.message));
    await p.goto(PAGE);
    await p.waitForTimeout(400);
    let s = await stan(p);
    ok(s.map((x) => x.cur).join() === 'step,,,', 'start: aria-current="step" tylko na pytaniu o działalność: ' + JSON.stringify(s.map((x) => x.cur)));
    ok(s.map((x) => x.stan).join() === 'teraz,dalej,dalej,dalej', 'start: stany kroków teraz/dalej/dalej/dalej: ' + s.map((x) => x.stan));
    ok(s.map((x) => x.nr).join() === '1,2,3,4', 'start: numery w kółkach 1, 2, 3, 4');
    ok(s[0].st === `Krok 1 z${NB}4 · Teraz: odpowiedz „Tak” albo „Nie”`, 'start: wiersz stanu kroku 1: ' + s[0].st);
    ok(s[1].st === `Krok 2 z${NB}4` && s[2].st === `Krok 3 z${NB}4` && s[3].st === `Krok 4 z${NB}4`, 'start: wiersze stanu kroków 2–4');
    // D47 (18.11.2026): opis grupy rodzajów = wiersz stanu kroku + zasada jednej listy (p#rodzaje-zasada) – zmiana celowa (README makiet);
    // Q10 (22.12.2026): opis grupy osób = wiersz stanu kroku + „Nie licz recepcji ani osób sprzątających.” (p#osoby-podpowiedz) – zmiana celowa
    ok(s[0].opis === 'krok-stan-1' && s[1].opis === 'krok-stan-2 rodzaje-zasada' && s[2].opis === 'krok-stan-3 osoby-podpowiedz' && s[3].opis === 'krok-stan-4 suma-nota', 'aria-describedby kroków: ' + s.map((x) => x.opis));
    ok(await p.evaluate(() => [...document.querySelectorAll('.krok-nr')].every((e) => e.getAttribute('aria-hidden') === 'true')), 'numer w kółku aria-hidden');
    // nazwa grupy bez numeru i stanu (legenda bez zmian dla czytnika)
    const nazwa = await p.evaluate(() => { const l = document.querySelector('#kalk-osoby > legend').cloneNode(true); l.querySelectorAll('[aria-hidden="true"]').forEach((x) => x.remove()); return l.textContent.replace(/\s+/g, ' ').trim(); });
    ok(nazwa === 'Ile osób wykonuje zabiegi w gabinecie (łącznie z Tobą)?', 'nazwa grupy osób bez numeru: ' + nazwa);
    ok(await p.evaluate(() => { const w = document.getElementById('wynik-krok'); return !w.hidden && w.textContent === 'Krok 1 z 4: działalność gospodarcza'; }), 'start: wskazówka pod polem wyniku');
    ok((await p.textContent('#calc-status')) === '', 'start: bez ogłoszenia przy wczytaniu');
    ok((await puls(p)).length === 0, 'start: bez pulsu');
    // wyróżnienie bieżącego kroku i przygaszone dalsze kroki (bez przezroczystości): v3 – złota obwódka i legenda taupe,
    // v4 – tło kroku i numer w kolorze serca, dalej szary numer
    await spokoj(p);
    if (v4) {
      const w = await p.evaluate((ids) => {
        const s = (e) => getComputedStyle(e), pola = ids.map((id) => document.getElementById(id));
        return { tla: pola.map((f) => s(f).backgroundColor), numery: pola.map((f) => s(f.querySelector('.krok-nr')).color), legendy: pola.map((f) => s(f.querySelector('legend')).color),
          krycie: pola.map((f) => s(f).opacity), arkusz: s(pola[0].closest('.calc-form')).backgroundColor, teraz: s(pola[0].querySelector('.krok-wiecej')).color, szary: s(document.documentElement).getPropertyValue('--color-muted') };
      }, KROKI);
      const tla = await barwy(p, w.tla), numery = await barwy(p, w.numery), legendy = await barwy(p, w.legendy), [arkusz, teraz, szary] = await barwy(p, [w.arkusz, w.teraz, w.szary]);
      ok(tla[0][3] === 255 && arkusz[3] === 255 && Math.max(...tla[0].map((x, i) => Math.abs(x - arkusz[i]))) >= 8 && tla.slice(1).every((x) => x[3] === 0) && taSama(numery[0], SERCE) && numery.slice(1).every((x) => !taSama(x, SERCE)),
        'tło i numer w kolorze serca tylko na bieżącym kroku: ' + JSON.stringify({ tla, arkusz, numery }));
      ok(w.krycie.every((x) => x === '1') && legendy.every((x) => taSama(x, GRANAT)) && numery.slice(1).every((x) => taSama(x, szary)) && kontrast(szary, arkusz) >= 4.5,
        'dalszy krok: szary numer, pytanie granatowe, pełne krycie: ' + JSON.stringify({ krycie: w.krycie, legendy, numery, szary }));
      ok(kontrast(teraz, tla[0]) >= 5, '„Teraz: …” na tle bieżącego kroku – kontrast ≥ 5:1: ' + kontrast(teraz, tla[0]).toFixed(2));
    } else {
      const css = await p.evaluate(() => { const g = (id) => getComputedStyle(document.getElementById(id)); const l = (id) => getComputedStyle(document.querySelector('#' + id + ' > legend'));
        return { b1: g('kalk-dzialalnosc').borderTopColor, b2: g('kalk-osoby').borderTopColor, o2: g('kalk-osoby').opacity, l2: l('kalk-osoby').color, l1: l('kalk-dzialalnosc').color }; });
      ok(kolor(css.b1) === 'rgb(184, 151, 90)' && css.b2 === 'rgba(0, 0, 0, 0)', 'obwódka tylko na bieżącym kroku: ' + JSON.stringify(css));
      ok(css.o2 === '1' && css.l2 === 'rgb(95, 87, 77)' && css.l1 === 'rgb(42, 59, 104)', 'dalszy krok: legenda taupe, pełne krycie: ' + JSON.stringify(css));
    }

    await nasluch(p);
    // krok 1 → 3 (rodzaj działalności bez odpowiedzi na pytanie o działalność – ścieżka gabinetu, Q14): fokus i przewinięcie bez zmian
    await p.locator('#r-kosmetyczny').scrollIntoViewIfNeeded();
    await p.focus('#r-kosmetyczny');
    const y0 = await p.evaluate(() => scrollY);
    await klik(p, 'r-kosmetyczny');
    s = await stan(p);
    ok(s.map((x) => x.cur).join() === ',,step,', 'po rodzaju: bieżący krok 3 (liczba osób)');
    ok(s[0].nr === '✓' && s[0].st === `Krok 1 z${NB}4 · Gotowe` && s[0].stan === 'gotowe', 'po rodzaju: krok 1 (działalność – ścieżka gabinetu bez odpowiedzi) „✓” i „Gotowe”');
    ok(s[1].nr === '✓' && s[1].st === `Krok 2 z${NB}4 · Gotowe` && s[1].stan === 'gotowe', 'po rodzaju: krok 2 „✓” i „Gotowe”');
    ok(s[2].st === `Krok 3 z${NB}4 · Teraz: zaznacz liczbę osób`, 'po rodzaju: wiersz stanu kroku 3: ' + s[2].st);
    let o = await ogl(p);
    ok(o.length === 1 && o[0] === `Krok 3 z${NB}4. Podaj liczbę osób wykonujących zabiegi.`, 'zmiana 1→3: jedno ogłoszenie z numerem kroku: ' + JSON.stringify(o));
    ok((await p.evaluate(() => scrollY)) === y0, 'zmiana kroku nie przewija strony');
    ok((await p.evaluate(() => document.activeElement.id)) === 'r-kosmetyczny', 'zmiana kroku nie przenosi fokusu');
    ok(JSON.stringify(await puls(p)) === '["kalk-osoby"]', 'zmiana kroku: jeden puls obwódki na kroku 2: ' + JSON.stringify(await puls(p)));
    ok(await p.evaluate(() => document.getElementById('wynik-krok').textContent === 'Krok 3 z 4: liczba osób'), 'wskazówka pod wynikiem: krok 3');
    // drugi rodzaj (krok bez zmian, brak liczby osób) – nic do ogłoszenia; kafelki kroku 1 nie przesuwają się
    const yKaf = await p.evaluate(() => document.querySelector('label[for="r-kosmetologiczny"]').getBoundingClientRect().top);
    await p.waitForTimeout(1500);
    await klik(p, 'r-kosmetologiczny');
    o = await ogl(p);
    ok(o.length === 1, 'drugi rodzaj (krok bez zmian): bez nowego ogłoszenia: ' + JSON.stringify(o));
    ok((await puls(p)).length === 0, 'drugi rodzaj: bez pulsu');
    ok(Math.abs((await p.evaluate(() => document.querySelector('label[for="r-kosmetologiczny"]').getBoundingClientRect().top)) - yKaf) < 0.5, 'kafelki kroku 1 bez przesunięcia');
    // kolejność dowolna: suma przed liczbą osób – krok 4 „Gotowe”, bieżący nadal 3, bez ogłoszenia
    await klik(p, 's-200000');
    s = await stan(p);
    ok(s.map((x) => x.stan).join() === 'gotowe,gotowe,teraz,gotowe' && s[2].cur === 'step', 'suma przed liczbą osób: bieżący nadal krok 3, krok 4 gotowe');
    o = await ogl(p);
    ok(o.length === 1, 'suma przed liczbą osób: bez nowego ogłoszenia: ' + JSON.stringify(o));
    // komplet: brak bieżącego kroku, wskazówka pod wynikiem znika, ogłoszenie kwoty bez „Krok”
    await klik(p, 'o-1-5');
    s = await stan(p);
    ok(s.every((x) => x.cur === null && x.stan === 'gotowe' && x.nr === '✓'), 'komplet: wszystkie kroki „✓”, bez aria-current');
    ok(await p.evaluate(() => document.getElementById('wynik-krok').hidden), 'komplet: wskazówka pod wynikiem ukryta');
    o = await ogl(p);
    ok(o.length === 2 && /^Taryfa: .*Składka roczna: 980,00 zł\.$/.test(o[1]) && !/Krok/.test(o[1]), 'komplet: jedno ogłoszenie kwoty bez numeru kroku: ' + JSON.stringify(o.slice(1)));
    // zmiana sumy przy komplecie – zmiana wyniku (kwota), bez numeru kroku
    await klik(p, 's-300000');
    o = await ogl(p);
    ok(o.length === 3 && /1 250,00 zł\.$/.test(o[2]) && !/Krok/.test(o[2]), 'zmiana sumy: ogłoszenie nowej kwoty bez kroku: ' + JSON.stringify(o.slice(2)));
    // cofnięcie: odznaczenie obu rodzajów → krok 1, jedno ogłoszenie (D45: kosmetyczny + kosmetologiczny – pełna; sam kosmetologiczny – 950 zł)
    await klik(p, 'r-kosmetyczny');
    o = await ogl(p);
    ok(o.length === 4 && /950,00\u00a0zł\.$/.test(o[3]) && !/Krok/.test(o[3]), 'odznaczenie jednego z dwóch rodzajów: jedno ogłoszenie (inna kwota): ' + JSON.stringify(o.slice(3)));
    await klik(p, 'r-kosmetologiczny');
    s = await stan(p);
    o = await ogl(p);
    // liczba osób i suma zostają zaznaczone – ścieżka gabinetu trwa, więc krok 1 (działalność) nadal „Gotowe”, bieżący – rodzaj (krok 2)
    ok(s[1].cur === 'step' && s[1].stan === 'teraz' && s[0].stan === 'gotowe', 'bez rodzaju: bieżący znowu rodzaj działalności (krok 2)');
    ok(o.length === 5 && o[4] === `Krok 2 z${NB}4. Zaznacz rodzaj działalności.`, 'powrót do rodzaju: jedno ogłoszenie: ' + JSON.stringify(o.slice(4)));
    const zKrokiem = o.filter((t) => /Krok \d z/.test(t)).length;
    ok(zKrokiem === 2, 'ogłoszenia z numerem kroku = liczba zmian kroku z brakami (2): ' + zKrokiem);
    ok(errs.length === 0, 'błędy JS: ' + errs);
    await ctx.close();
  }

  // ---------- 2. wycena indywidualna przed krokami (ankieta) – wynik bez numeru kroku, krok dopisany dopiero przy zmianie
  {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
    const p = await ctx.newPage();
    await p.goto(PAGE);
    await p.waitForTimeout(300);
    await nasluch(p);
    await klik(p, 'ankieta');
    await klik(p, 'g4-02');
    let o = await ogl(p);
    ok(o.length === 2 && /^Składka do indywidualnej wyceny/.test(o[1]) && !/Krok/.test(o[1]), 'ankieta przed krokami: wycena indywidualna bez numeru kroku: ' + JSON.stringify(o));
    ok((await stan(p))[0].cur === 'step', 'ankieta: bieżący nadal krok 1 (pytanie o działalność; CRM wymaga rodzaju, liczby osób i sumy)');
    ok(await p.evaluate(() => document.getElementById('wynik-krok').textContent === 'Krok 1 z 4: działalność gospodarcza'), 'ankieta: wskazówka pod wynikiem przy wycenie indywidualnej');
    await klik(p, 'r-kosmetologiczny');
    o = await ogl(p);
    ok(o.length === 3 && /^Składka do indywidualnej wyceny.* Krok 3 z 4: zaznacz liczbę osób\.$/.test(o[2]), 'ankieta + rodzaj: wynik i nowy krok w jednym ogłoszeniu: ' + JSON.stringify(o.slice(2)));
    await ctx.close();
  }

  // ---------- 2a. wybór zabiegu w wyszukiwarce (D50, 22.12.2026: zabieg z innej listy – składka z kolumny 3): kroki przewodnika bez zmian,
  //     jedno ogłoszenie #calc-status na wybór i na usunięcie, bez numeru kroku; przed kompletem odpowiedzi – bez kwoty, krok zostaje
  {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
    const p = await ctx.newPage();
    const errs = []; p.on('pageerror', (e) => errs.push(e.message));
    await p.goto(PAGE);
    await p.waitForTimeout(300);
    const wybierz = async (fraza, id) => { await p.fill('#zab-q', fraza); await p.waitForSelector('#zab-opt-' + id); await p.click('#zab-opt-' + id); await p.waitForTimeout(650); };
    // ogłoszenia bez liczby wyników wyszukiwania („Znaleziono 3 pozycje…” – przy wpisywaniu, przed wyborem)
    const oglWyn = async () => (await ogl(p)).filter((t) => !/^Znaleziono /.test(t));
    const kroki = async () => (await stan(p)).map((x) => [x.stan, x.cur].join('/')).join();
    await klik(p, 'r-kosmetyczny');
    await p.waitForTimeout(650);
    await nasluch(p);
    let k0 = await kroki();
    await wybierz('mezoterapia ig', 'g2-16');
    let o = await oglWyn();
    ok(o.length === 1 && o[0] === `Mezoterapia igłowa – lista nr${NB}2.`, 'zabieg przed kompletem: jedno ogłoszenie bez kwoty: ' + JSON.stringify(o));
    ok((await kroki()) === k0, 'zabieg przed kompletem: kroki bez zmian');
    ok(await p.evaluate(() => document.getElementById('wynik-krok').textContent .replace(/\u00a0/g, ' ') === 'Krok 3 z 4: liczba osób'), 'zabieg przed kompletem: wskazówka pod wynikiem – krok 3');
    await klik(p, 'o-1-5'); await p.waitForTimeout(650); await klik(p, 's-200000');
    o = await oglWyn();
    ok(/^Taryfa: Gabinety kosmetyczne, kosmetologiczne, fryzjerskie i podologiczne\. Składka roczna: 980,00 zł\.$/.test(o[o.length - 1].replace(/\u00a0/g, ' ')), 'komplet z zabiegiem z innej listy: ogłoszenie taryfy pełnej i 980 zł: ' + JSON.stringify(o.slice(-1)));
    k0 = await kroki();
    let n = o.length;
    await p.click('.zab-chip-x'); await p.waitForTimeout(650);
    o = await oglWyn();
    ok(o.length === n + 1 && /Składka roczna: 500,00 zł\.$/.test(o[n].replace(/\u00a0/g, ' ')) && !/Krok/.test(o[n]), 'usunięcie zabiegu: jedno ogłoszenie z kwotą 500 zł bez kroku: ' + JSON.stringify(o.slice(n)));
    n = o.length;
    await wybierz('mezoterapia ig', 'g2-16');
    o = await oglWyn();
    ok(o.length === n + 1 && o[n].replace(/\u00a0/g, ' ') === 'Mezoterapia igłowa – lista nr 2. Składka roczna: 980,00 zł.', 'wybór zabiegu przy komplecie: jedno ogłoszenie z nową kwotą: ' + JSON.stringify(o.slice(n)));
    ok((await kroki()) === k0 && await p.evaluate(() => document.getElementById('wynik-krok').hidden), 'wybór i usunięcie zabiegu przy komplecie: kroki bez zmian');
    ok(errs.length === 0, '2a: błędy JS: ' + errs);
    await ctx.close();
  }

  // ---------- 2b. szybka zmiana wyniku zaraz po zmianie kroku (raport weryfikacji, runda 1): Spacja na „do 5 osób” (krok 3 → 4; od Q14
  //     – 4 kroki), od razu dwie strzałki w prawo do „więcej niż 8 osób” – komunikat w opóźnieniu jest zastępowany, ale „Krok 4 z 4…” zostaje
  //     (numer kroku zależy od ostatnio OGŁOSZONEGO kroku, nie od poprzedniego wywołania)
  {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
    const p = await ctx.newPage();
    await p.goto(PAGE);
    await p.waitForTimeout(300);
    await klik(p, 'r-kosmetyczny');
    await p.waitForTimeout(300);
    await nasluch(p);
    await p.focus('#o-1-5');
    await p.keyboard.press('Space');
    await p.keyboard.press('ArrowRight');
    await p.keyboard.press('ArrowRight');
    await p.waitForTimeout(700);
    let o = await ogl(p);
    ok((await p.evaluate(() => document.activeElement.id)) === 'o-9-plus', 'szybkie strzałki: fokus na „więcej niż 8 osób”');
    ok(o.length === 1 && /^Składka do indywidualnej wyceny.* Krok 4 z\s4: wybierz sumę gwarancyjną\.$/.test(o[0]),
      'szybka zmiana po zmianie kroku: jedno ogłoszenie z wynikiem i „Krok 4 z 4”: ' + JSON.stringify(o));
    // następna zmiana w tym samym kroku – już bez numeru kroku (krok 4 został ogłoszony)
    await p.keyboard.press('ArrowLeft');
    await p.waitForTimeout(700);
    o = await ogl(p);
    ok(o.length === 2 && !/Krok/.test(o[1]), 'kolejna zmiana w ogłoszonym kroku: bez numeru kroku: ' + JSON.stringify(o.slice(1)));
    await ctx.close();
  }

  // ---------- 3. ograniczony ruch: bez pulsu
  {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
    const p = await ctx.newPage();
    await p.goto(PAGE);
    await p.waitForTimeout(300);
    await klik(p, 'r-masaz');
    ok((await stan(p))[2].cur === 'step', 'reduced motion: przewodnik działa (krok 3)');
    ok((await puls(p)).length === 0 && !(await p.evaluate(() => document.querySelector('.krok-puls'))), 'reduced motion: bez pulsu obwódki');
    await ctx.close();
  }

  // ---------- 4. bez JS: brak podświetlenia i wskazówek, wszystkie pola widoczne
  {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, javaScriptEnabled: false });
    const p = await ctx.newPage();
    await p.goto(PAGE);
    const r = await p.evaluate((ids) => ({
      krok: document.querySelectorAll('.krok,.krok-nr,.krok-stan,[aria-current="step"],.kroki-on').length,
      wk: document.getElementById('wynik-krok').hidden,
      ramki: ids.map((id) => getComputedStyle(document.getElementById(id)).borderTopWidth + '/' + getComputedStyle(document.getElementById(id)).paddingTop),
      tla: ids.map((id) => getComputedStyle(document.getElementById(id)).backgroundColor),
      pola: [...document.querySelectorAll('#calc input[name=rodzaj],#calc input[name=osoby],#calc input[name=suma]')].filter((i) => { const l = i.nextElementSibling.getBoundingClientRect(); return l.width > 0 && l.height > 0; }).length,
      zaznaczone: document.querySelectorAll('#calc input:checked').length,
    }), KROKI);
    ok(r.krok === 0 && r.wk, 'bez JS: bez klas, numerów, wskazówek i aria-current: ' + JSON.stringify(r));
    ok(r.ramki.every((x) => x === '0px/0px') && (!v4 || r.tla.every((x) => x === 'rgba(0, 0, 0, 0)')), 'bez JS: pola bez ramki i odstępów przewodnika: ' + r.ramki + (v4 ? ', tła: ' + r.tla.join(' | ') : ''));
    ok(r.pola === 12 && r.zaznaczone === 0, 'bez JS: 12 pól kroków widocznych, nic nie zaznaczone: ' + JSON.stringify(r));
    await ctx.close();
  }

  // ---------- 5. szerokości: pasek ceny, przełącznik, kafle produktów, wiersz stanu w jednej linii, przewijanie w poziomie, axe
  for (const w of SZER[W]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 860 } });
    const p = await ctx.newPage();
    const errs = []; p.on('pageerror', (e) => errs.push(e.message));
    await p.goto(PAGE);
    await p.waitForTimeout(400);
    // przełącznik produktów
    const t = await p.evaluate(() => {
      const sw = document.getElementById('calc-switch'), tabs = [...sw.querySelectorAll('.calc-tab')], c = sw.closest('.container');
      const cs = getComputedStyle(c), inner = c.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      return { role: sw.getAttribute('role'), roles: tabs.map((x) => x.getAttribute('role') + ':' + x.getAttribute('aria-selected')), h: tabs.map((x) => x.getBoundingClientRect().height), ws: tabs.map((x) => x.getBoundingClientRect().width), pad: parseFloat(getComputedStyle(sw).paddingLeft),
        wSw: sw.getBoundingClientRect().width, inner, hidden: sw.hidden, nazwy: tabs.map((x) => x.querySelector('small').getAttribute('aria-hidden')) };
    });
    ok(t.role === 'tablist' && t.roles.join() === 'tab:true,tab:false' && !t.hidden && t.nazwy.join() === 'true,true', `${w}: przełącznik – role i aria-selected bez zmian: ` + JSON.stringify(t));
    ok(t.h.every((h) => h >= (w < 480 ? 104 : 88)), `${w}: wysokość kafli przełącznika ≥ ${w < 480 ? 104 : 88} px: ` + t.h);
    // poniżej 480 px kafle fizycznie większe (weryfikacja, runda 1): tafla przełącznika 4 px, kafel ≥ 47% szerokości kontenera
    if (w < 480) ok(t.ws.every((x) => x >= 0.47 * t.inner) && t.pad <= 4, `${w}: szerokość kafli ≥ 47% kontenera, tafla ≤ 4 px: ${t.ws} / ${t.inner}, ${t.pad}`);
    if (w < 768) ok(Math.abs(t.wSw - t.inner) < 1, `${w}: przełącznik na całą szerokość kontenera: ${t.wSw} / ${t.inner}`);
    if (v4) ok(Math.abs(t.ws[0] - t.ws[1]) < 1 && Math.abs(t.h[0] - t.h[1]) < 1, `${w}: dwie równe zakładki przełącznika: ${t.ws} × ${t.h}`);
    // kafle produktów
    const k = await p.evaluate(() => {
      // offset* zamiast getBoundingClientRect: wejście kafli (rv-rise, scale .96) nie zawyża odstępów
      const a = [...document.querySelectorAll('#ubezpieczenia .product')].map((e) => ({ left: e.offsetLeft, top: e.offsetTop, right: e.offsetLeft + e.offsetWidth, bottom: e.offsetTop + e.offsetHeight }));
      const st = getComputedStyle(document.querySelector('#ubezpieczenia .product')), led = getComputedStyle(document.querySelector('#ubezpieczenia .ledger'));
      let minX = 1e9, minY = 1e9;
      for (const r of a) for (const q of a) {
        if (q === r) continue;
        const nakladaY = r.top < q.bottom && q.top < r.bottom, nakladaX = r.left < q.right && q.left < r.right;
        if (nakladaY && q.left >= r.right - 0.5) minX = Math.min(minX, q.left - r.right);
        if (nakladaX && q.top >= r.bottom - 0.5) minY = Math.min(minY, q.top - r.bottom);
      }
      const bf = [...document.querySelectorAll('#ubezpieczenia .ledger, #ubezpieczenia .product')].map((e) => getComputedStyle(e).backdropFilter).filter((x) => x && x !== 'none');
      return { n: a.length, minX, minY, rad: st.borderTopLeftRadius, bf: bf.length, ledBf: led.backdropFilter };
    });
    if (v4) {
      const c = await p.evaluate(() => {
        const box = document.querySelector('#ubezpieczenia .ledger').getBoundingClientRect(), a = [...document.querySelectorAll('#ubezpieczenia .product')], r = a.map((e) => e.getBoundingClientRect());
        return { rogi: [...new Set(a.flatMap((e) => { const s = getComputedStyle(e); return [s.borderTopLeftRadius, s.borderTopRightRadius, s.borderBottomRightRadius, s.borderBottomLeftRadius]; }))],
          token: getComputedStyle(document.documentElement).getPropertyValue('--radius-duzy').trim(), odstepy: r.slice(1).map((q, i) => Math.round((q.top - r[i].bottom) * 10) / 10),
          waskie: r.filter((q) => Math.abs(q.left - box.left) > 1 || Math.abs(q.right - box.right) > 1).length };
      });
      ok(k.n === 6 && c.rogi.join() === c.token && parseFloat(c.token) >= 10 && k.bf === 0, `${w}: 6 pozycji, wszystkie rogi z tokena --radius-duzy (≥ 10 px), bez backdrop-filter: ` + JSON.stringify([k, c]));
      ok(c.waskie === 0, `${w}: pozycje cennika na całą szerokość kontenera: ` + JSON.stringify(c));
      ok(c.odstepy.length === 5 && Math.min(...c.odstepy) >= 8, `${w}: pozycje cennika nie stykają się (odstęp ≥ 8 px): ${c.odstepy}`);
    } else {
      ok(k.n === 6 && k.rad === '10px' && k.bf === 0, `${w}: 6 kafli, promień 10 px, bez backdrop-filter: ` + JSON.stringify(k));
      if (w >= 640) ok(k.minX >= 15, `${w}: odstęp kafli w poziomie ≥ 16 px (offset* – liczby całkowite, tolerancja 1 px): ${k.minX}`);
      ok(k.minY >= 15, `${w}: odstęp kafli w pionie ≥ 16 px (offset* – tolerancja 1 px): ${k.minY}`);
    }
    // sekcja IV: 8 kart zawodów, pełne wiersze; v3 – nowe ikony, v4 – lista jak cennik, bez ikon, z kwotą z taryfy
    const pr = await p.evaluate(() => {
      const a = [...document.querySelectorAll('#dla-kogo .pros > .pro')], box = document.querySelector('#dla-kogo .pros');
      const x0 = Math.min(...a.map((e) => e.offsetLeft));
      const ik = (id) => { const sym = document.querySelector('svg.sprite symbol#' + id), u = document.querySelector('#dla-kogo .pro use[href="#' + id + '"]');
        // szerokość z CSS, nie z getBoundingClientRect – wejście kart (rv-rise, scale .96) zmniejsza prostokąt w trakcie animacji
        const w = u ? Math.round(parseFloat(getComputedStyle(u.closest('svg')).width)) : 0; return { sym: !!sym && sym.querySelectorAll('path,circle,ellipse').length > 0, w }; };
      return { n: a.length, kol: new Set(a.map((e) => e.offsetLeft)).size, wier: new Set(a.map((e) => e.offsetTop)).size,
        poza: a.filter((e) => e.offsetLeft - x0 + e.offsetWidth > box.clientWidth + 1).length,
        przelew: a.filter((e) => e.scrollWidth > e.clientWidth + 1 || [...e.querySelectorAll('strong,span,small')].some((t) => t.scrollWidth > t.clientWidth + 1)).length,
        nowe: a.slice(-2).map((e) => e.querySelector('strong').textContent + ':' + e.dataset.rodzaj),
        ikony: [ik('lux-trycholog'), ik('lux-masazysta')] };
    });
    const kol = v4 ? (w > 960 ? 2 : 1) : w >= 1024 ? 4 : w >= 480 ? 2 : 1;
    ok(pr.n === 8 && pr.nowe.join() === 'Trycholog:kosmetyczny,Masażysta:masaz', `${w}: sekcja IV – 8 kart, na końcu Trycholog i Masażysta: ` + JSON.stringify(pr.nowe));
    ok(pr.kol === kol && pr.kol * pr.wier === 8, `${w}: sekcja IV – ${kol} kolumny, pełne wiersze: ${pr.kol} × ${pr.wier}`);
    if (v4) {
      // tło wiersza po najechaniu wychodzi poza kolumnę, więc w liście mieści się tekst, a w oknie – cały wiersz
      const l = await p.evaluate(() => {
        const box = document.querySelector('#dla-kogo .pros'), g = box.getBoundingClientRect(), a = [...box.querySelectorAll('.pro')];
        const zakres = (e) => { const x = document.createRange(); x.selectNodeContents(e); return [...x.getClientRects()].filter((q) => q.width > 0); };
        return { poza: a.filter((e) => { const r = e.getBoundingClientRect(); return r.left < 0 || r.right > innerWidth || zakres(e).some((q) => q.left < g.left - 1 || q.right > g.right + 1); }).length,
          obrazy: box.querySelectorAll('svg, img, picture, use').length, linki: a.every((e) => e.getAttribute('href') === '#kalk-rodzaje' && getComputedStyle(e.querySelector('strong')).textDecorationLine === 'underline'),
          wiersze: a.map((e) => { const c = e.querySelector('.cennik-cena'), q = zakres(c); return [e.dataset.rodzaj, c.textContent.replace(/\s+/g, ' ').trim(), Math.max(...q.map((x) => x.top)) < Math.min(...q.map((x) => x.bottom))]; }) };
      });
      ok(l.poza === 0 && pr.przelew === 0, `${w}: sekcja IV – tekst w liście, wiersze w oknie, bez przelewania: ` + JSON.stringify({ poza: l.poza, przelew: pr.przelew }));
      ok(l.obrazy === 0 && l.linki && l.wiersze.length === 8 && l.wiersze.every(([rodzaj, kwota, jednaLinia]) => kwota === odKwoty(rodzaj) && jednaLinia),
        `${w}: sekcja IV – bez ikon, podkreślona nazwa i kwota z taryfy w jednym wierszu przy każdym zawodzie: ` + JSON.stringify(l));
    } else {
      ok(pr.poza === 0 && pr.przelew === 0, `${w}: sekcja IV – karty w tafli, tekst bez przelewania: ` + JSON.stringify(pr));
      ok(pr.ikony.every((i) => i.sym && i.w >= 48 && i.w <= 54), `${w}: sekcja IV – ikony lux-trycholog i lux-masazysta w sprite'cie, 48–54 px: ` + JSON.stringify(pr.ikony));
    }
    // wiersz stanu w jednej linii we wszystkich stanach; pasek ceny z tą samą wskazówką. Tylko kalkulator OC (#calc) – od 19.12.2026
    // przewodnik ma też kalkulator Tax Protect (00 D46 d; zmiana celowa), a jego panel jest wtedy ukryty (zakładka OC); Tax – t_przewodnik_tax.js
    // v4: wiersz ma stałą wysokość i overflow: hidden, więc za długi tekst byłby ucięty, a nie złamany – też błąd
    const linie = async () => p.evaluate((ciecie) => [...document.querySelectorAll('#calc .krok-stan')].map((e) => (ciecie && e.scrollWidth > e.clientWidth + 1 ? 'ucięty' : Math.round(e.getBoundingClientRect().height / parseFloat(getComputedStyle(e).lineHeight)))), v4);
    const l0 = await linie();
    const peek0 = await p.evaluate(() => { const a = document.querySelector('#calc .calc-peek'); return { k: a.dataset.krok, vis: getComputedStyle(a).visibility, lab: a.querySelector('span').textContent, txt: a.querySelector('strong').textContent, href: a.getAttribute('href'), cut: a.querySelector('strong').scrollWidth > a.querySelector('strong').clientWidth + 1 }; });
    await klik(p, 'r-kosmetyczny');
    const l1 = await linie();
    await klik(p, 'o-6-8');
    const l2 = await linie();
    const peek1 = await p.evaluate(() => { const a = document.querySelector('#calc .calc-peek'); return { k: a.dataset.krok, lab: a.querySelector('span').textContent, txt: a.querySelector('strong').textContent, href: a.getAttribute('href'), cut: a.querySelector('strong').scrollWidth > a.querySelector('strong').clientWidth + 1 }; });
    ok([...l0, ...l1, ...l2].every((n) => n === 1), `${w}: wiersz stanu kroku w jednej linii: ${l0} | ${l1} | ${l2}`);
    if (w < (v4 ? 1200 : 1024)) {
      // od 21.12.2026 (Q14, zmiana celowa): krok 1 – pytanie o działalność, suma – krok 4 z 4
      ok(peek0.k === '1' && peek0.vis === 'visible' && peek0.lab === `Krok 1 z${NB}4 · Teraz` && peek0.txt === 'Odpowiedz „Tak” albo „Nie”' && peek0.href === '#kalk-dzialalnosc' && !peek0.cut,
        `${w}: pasek ceny – wskazówka kroku 1: ` + JSON.stringify(peek0));
      ok(peek1.k === '4' && peek1.txt === 'Wybierz sumę gwarancyjną' && peek1.href === '#kalk-sumy' && !peek1.cut, `${w}: pasek ceny – wskazówka kroku 4: ` + JSON.stringify(peek1));
      await klik(p, 's-100000');
      const peek2 = await p.evaluate(() => { const a = document.querySelector('#calc .calc-peek'); return { k: a.dataset.krok, lab: a.querySelector('span').textContent, txt: a.querySelector('strong').textContent, href: a.getAttribute('href') }; });
      ok(peek2.k === undefined && peek2.lab === 'Składka roczna' && peek2.txt === `500,00${NB}zł` && peek2.href === '#wynik', `${w}: pasek ceny po komplecie – kwota: ` + JSON.stringify(peek2));
    }
    // przewijanie w poziomie (stan startowy i po zmianach)
    const sw = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    ok(sw <= 0, `${w}: przewijanie w poziomie (${sw} px)`);
    // axe WCAG 2.2 AA – cała strona: po zmianach (krok 3 albo komplet) i w stanie startowym
    const axe = async (opis) => {
      await p.addScriptTag({ path: AXE });
      const v = await p.evaluate(async () => (await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } })).violations
        .map((x) => x.id + ' (' + x.nodes.length + '): ' + x.nodes.slice(0, 3).map((n) => n.target.join(' ')).join(' | ')));
      ok(v.length === 0, `${w} ${opis}: axe WCAG 2.2 AA – ${v.join('; ')}`);
    };
    await axe('po zmianach');
    await p.reload();
    await p.waitForTimeout(400);
    await klik(p, 'r-tatuaz');
    await axe('krok 3 bieżący');
    ok((await p.evaluate(() => document.documentElement.scrollWidth - innerWidth)) <= 0, `${w}: przewijanie w poziomie (krok 3)`);
    ok(errs.length === 0, `${w}: błędy JS: ${errs}`);
    await ctx.close();
  }

  // ---------- 6. kafle kalkulatora od 1200 px (runda 3 weryfikacji): rodzaje działalności w trzech kolumnach (v4: w dwóch) – żaden kafel nie przelewa
  //     treści (scrollWidth ≤ clientWidth), kwadratowy znacznik pola mieści się w ramce kafla razem z prawym paddingiem; to samo dla
  //     kafli liczby osób i sumy oraz opcji zakresu dodatkowego
  for (const w of [1200, 1280, 1366, 1440, 1920]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    await p.goto(PAGE);
    await p.waitForTimeout(400);
    const r = await p.evaluate(() => {
      const kafle = [...document.querySelectorAll('#kalk-dzialalnosc .opt label, #kalk-rodzaje .opt label, #kalk-osoby .opt label, #kalk-sumy .opt label, #kalk-zakres .zakres-opcja, #kalk-zakres .check-row')];
      const przelew = kafle.filter((l) => l.scrollWidth > l.clientWidth).map((l) => l.textContent.trim().slice(0, 30) + ' ' + l.scrollWidth + '/' + l.clientWidth);
      // znacznik (label::after, margin-left:auto) stoi za tekstem: prawa krawędź tekstu + odstęp + 18 px ≤ prawa krawędź treści kafla
      const znacznik = [...document.querySelectorAll('#kalk-rodzaje .opt--check label')].filter((l) => {
        const cs = getComputedStyle(l), sp = l.querySelector('span').getBoundingClientRect(), lr = l.getBoundingClientRect();
        return sp.right + parseFloat(cs.columnGap) + 18 > lr.right - parseFloat(cs.borderRightWidth) - parseFloat(cs.paddingRight) + 0.5;
      }).map((l) => l.textContent.trim());
      const kol = getComputedStyle(document.querySelector('#kalk-rodzaje .opt-grid')).gridTemplateColumns.split(' ').length;
      return { przelew, znacznik, kol };
    });
    ok(r.kol === (v4 ? 2 : 3), `${w}: rodzaje działalności w ${v4 ? 'dwóch' : 'trzech'} kolumnach: ${r.kol}`);
    ok(r.przelew.length === 0, `${w}: kafle kalkulatora bez przelewania treści: ${r.przelew.join(', ')}`);
    if (v4) {
      // v4: znacznikiem jest samo pole (24 px) po lewej stronie kafla – cały w ramce, przed tekstem, z odstępem ≥ 8 px; tekst w ramce kafla
      const z = await p.evaluate(() => [...document.querySelectorAll('#kalk-rodzaje .opt--check')].map((o) => {
        const i = o.querySelector('input').getBoundingClientRect(), l = o.querySelector('label').getBoundingClientRect(), s = o.querySelector('label span').getBoundingClientRect();
        return { nazwa: o.textContent.trim(), ok: i.width >= 24 && i.height >= 24 && i.left > l.left && i.top > l.top && i.bottom < l.bottom && s.left - i.right >= 8 && s.right < l.right };
      }));
      ok(z.length === 6 && z.every((x) => x.ok), `${w}: znacznik pola w ramce kafla, przed tekstem: ` + JSON.stringify(z.filter((x) => !x.ok)));
    } else ok(r.znacznik.length === 0, `${w}: znacznik pola w ramce kafla: ${r.znacznik.join(', ')}`);
    await ctx.close();
  }

  await b.close();
  console.log(`strona ${W}; asercje: ${asercje}`);
  console.log(bledy.length ? 'BŁĘDY (' + bledy.length + '):\n' + bledy.join('\n') : 'OK');
  process.exit(bledy.length ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
