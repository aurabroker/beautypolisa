#!/usr/bin/env node
// Kalkulator OC na makieta-v3.html – podpowiedź list pod chipami „Wybrane zabiegi” (decyzja zleceniodawcy D47 z 18.11.2026, wariant B:
// zasada jednej listy; 00). Treść = OcSkladka.podpowiedzList (snippets/oc-skladka.js) z wybranych zabiegów i zaznaczonych rodzajów.
//   * scenariusz trychologa: karta „Trycholog” (gabinet kosmetyczny) → „Kosmetyczny zabieg trychologiczny” (obie listy) → „Mezoterapia
//     igłowa” (tylko lista nr 2 – zabieg z innej listy, D50): składka z taryfy pełnej (cena 980 zł), „zaznacz rodzaj z tej listy
//     (…) i odznacz gabinet kosmetyczny”; + gabinet kosmetologiczny bez odznaczenia: „odznacz gabinet kosmetyczny – wystarczy gabinet
//     kosmetologiczny” (cena – taryfa pełna, przyczyna przy wyniku: rodzaje z list nr 1 i 2);
//     po odznaczeniu gabinetu kosmetycznego cena = taryfa „Gabinety kosmetologiczne” (= skladkaOc); + „Diagnoza skóry głowy i USG włosa”
//     (tylko lista nr 1) → zabiegi z różnych list, taryfa pełna bez zmiany zaznaczeń (980 zł, D50); ankieta (pozycja h) – wycena indywidualna, bez taryfy w podpowiedzi;
//     + gabinet podologiczny – rodzaje z list nr 1, 2 i 3, do odznaczenia oba spoza listy nr 2; usuwanie chipów (podpowiedź się odświeża, bez
//     zabiegów – pusta);
//   * lista nr 3 (Q1, 18.11.2026): „Pedicure podologiczny (medyczny) całościowy” przy rodzajach z list nr 1 i 2 – taryfa pełna, gabinet
//     podologiczny jej nie zmieni; + gabinet podologiczny – „wystarczy” lista nr 3 (taryfa pełna); same gabinet podologiczny – zgodny; + zabieg
//     z list nr 1 i 2 – różne listy, taryfa pełna, bez wezwania do dopisania rodzaju (D50);
//   * gabinet podologiczny jak rodzaj każdej innej listy (decyzja zleceniodawcy nr 4 z 18.11.2026 – o składce decyduje lista zabiegów):
//     gabinet podologiczny + „Pedicure kosmetyczny” (tylko lista nr 1) – zaznacz rodzaj z listy nr 1 i odznacz podologiczny; + gabinet kosmetyczny –
//     „odznacz gabinet podologiczny” (cena – taryfa pełna z zaznaczeń);
//   * więcej niż 8 osób i „Wykonuję zabiegi wymagające ankiety…” bez pozycji a–h (poprawki po weryfikacji D50): podpowiedź bez taryfy
//     i bez obietnicy składki, z tym, kto ją ustala; bez przyczyny taryfy przy wyniku; bez „niezależnie od list zabiegów”;
//   * pozycja a–h wybrana w wyszukiwarce przy wybranych zabiegach: zdanie o ankiecie ogłasza tylko podpowiedź – żadne zdanie wpisu
//     #calc-status z tej samej akcji nie występuje we wpisie podpowiedzi;
//   * cena na stronie = OcSkladka.skladkaOc z tych samych zaznaczeń i wybranych zabiegów (D50); przyczyna przy kwocie (#taryfa-powod),
//     gdy taryfę podnosi zabieg z innej listy albo rodzaje z kilku list przy zabiegach z jednej; nigdy przy wycenie indywidualnej;
//   * podpowiedź nigdy nie zmienia zaznaczeń (rodzaje, liczba osób, suma, ankieta) i jest równa wynikowi funkcji w Node;
//   * region aria-live="polite" + aria-atomic="true", pod chipami; pusty – ukryty wizualnie (bez wysokości i bez odstępu siatki);
//     jedno ogłoszenie na zmianę (najwyżej jeden wpis na akcję, żaden, gdy treść się nie zmienia); #calc-status go nie powtarza;
//   * zasada jednej listy w opisie grupy rodzajów (fieldset aria-describedby, p#rodzaje-zasada = oc_taryfa.ZASADA_JEDNEJ_LISTY);
//   * 320, 390 i 1440 px: bez przewijania w poziomie, notka w obrębie wyszukiwarki; axe-core (WCAG 2.2 AA) na kalkulatorze z podpowiedzią;
//     bez błędów JS; bez JS – brak podpowiedzi (wyszukiwarka ukryta), zasada w opisie pola widoczna.
//   * strona v4 (docs/koncepcja/design/v4/index.html przez MAKIETA=…; rozpoznanie – wersja(), po tokenie w :root): wszystkie asercje te same;
//     jedyna różnica to najmniejszy tekst podpowiedzi – 14 px (v3: 12 px). Kartę zawodu test klika po nazwie, nie po ikonie (v4 ikon nie ma).
// Uruchom: node narzedzia/makiety/kontrola/oc/t_podpowiedz_list.js   (kod wyjścia 1 przy błędzie; wymaga npm install w narzedzia/makiety)
'use strict';
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const REPO = path.resolve(__dirname, '../../../..');
const SN = path.join(REPO, 'docs/koncepcja/snippets');
// MAKIETA=<ścieżka> – inna kopia strony (np. test mutacyjny); domyślnie makieta z repozytorium
const PAGE = 'file://' + (process.env.MAKIETA ? path.resolve(process.env.MAKIETA) : path.join(REPO, 'docs/koncepcja/design/v3/makieta-v3.html'));
const AXE = require.resolve('axe-core/axe.min.js');
const T = JSON.parse(fs.readFileSync(path.join(SN, 'taryfa-oc-beauty.json'), 'utf8'));
const Z = JSON.parse(fs.readFileSync(path.join(SN, 'zabiegi-oc-beauty.json'), 'utf8'));
const O = require(path.join(SN, 'oc-skladka.js'));
const NB = '\u00a0';
const sp = (t) => String(t).replace(/\u00a0/g, ' ');
// brzmienie zasady – z oc_taryfa.py (jedno źródło; tu odczyt stałej z pliku, bez uruchamiania Pythona)
const ZASADA = (() => {
  const src = fs.readFileSync(path.join(REPO, 'narzedzia/makiety/oc_taryfa.py'), 'utf8');
  const m = src.match(/ZASADA_JEDNEJ_LISTY = \(((?:'[^']*'\s*)+)\)/);
  return m[1].match(/'([^']*)'/g).map((x) => x.slice(1, -1)).join('');
})();
const zab = (nazwa) => Z.zabiegi.find((x) => x.nazwa === nazwa);
const ZT = zab('Kosmetyczny zabieg trychologiczny'), MI = zab('Mezoterapia igłowa'), DG = zab('Diagnoza skóry głowy i USG włosa');
const PP = zab('Pedicure podologiczny (medyczny) całościowy'), PK = zab('Pedicure kosmetyczny');
const NAZWY_TARYF = T.kategorie.map((k) => k.nazwa);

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

const bledy = [];
let asercje = 0;
const ok = (war, opis) => { asercje++; if (!war) bledy.push(opis); };

// stan formularza i podpowiedzi z DOM
const stan = (p) => p.evaluate(() => {
  const f = document.getElementById('calc'), q = (n) => [...f.querySelectorAll(`input[name="${n}"]:checked`)].map((i) => i.value);
  const pod = document.getElementById('zab-podpowiedz'), r = pod.getBoundingClientRect();
  return { rodzaje: q('rodzaj'), osoby: q('osoby'), suma: q('suma'), ankieta: q('ankieta'), ankTak: document.getElementById('ankieta').checked,
    tekst: pod.textContent, h: r.height, pos: getComputedStyle(pod).position, wariant: pod.dataset.wariant || null,
    chipy: [...document.querySelectorAll('.zab-chip')].map((c) => c.dataset.id), cena: document.getElementById('cena').textContent,
    powod: document.getElementById('taryfa-blok').hidden || document.getElementById('taryfa-powod').hidden ? '' : document.getElementById('taryfa-powod').textContent };
});
// rejestr wpisów: podpowiedź (każdy rekord MutationObserver = jedno ogłoszenie regionu aria-live) i #calc-status
const nasluch = (p) => p.evaluate(() => {
  window.__pod = []; window.__st = [];
  const a = document.getElementById('zab-podpowiedz'), s = document.getElementById('calc-status');
  new MutationObserver((m) => m.forEach(() => window.__pod.push(a.textContent))).observe(a, { childList: true, characterData: true, subtree: true });
  new MutationObserver(() => window.__st.push(s.textContent)).observe(s, { childList: true, characterData: true, subtree: true });
});
const wpisy = async (p) => { await p.waitForTimeout(650); return p.evaluate(() => ({ pod: window.__pod.splice(0), st: window.__st.splice(0) })); };
const klik = (p, id) => p.evaluate((i) => document.getElementById(i).click(), id);
const wybierz = async (p, fraza, id) => {
  await p.fill('#zab-q', ''); await p.type('#zab-q', fraza); await p.waitForTimeout(80);
  await p.click('#zab-opt-' + id);
};
// oczekiwana podpowiedź z funkcji w Node (te same wejścia co strona)
const oczek = (s) => O.podpowiedzList({ zabiegi: s.chipy.map((id) => Z.zabiegi.find((z) => z.id === id)), rodzaje: s.rodzaje, osoby: s.osoby[0] || null,
  zabiegiAnkieta: s.ankTak ? s.ankieta : [], ankietaBezPozycji: s.ankTak && !s.ankieta.length }, T);
const wynikOcz = (s) => O.skladkaOc({ rodzaje: s.rodzaje, osoby: s.osoby[0] || null, suma: s.suma[0] || null, ochronaPrawna: false,
  zabiegiAnkieta: s.ankTak ? s.ankieta : [], zabiegi: s.chipy.map((id) => Z.zabiegi.find((z) => z.id === id)) }, T);
const cenaOcz = (s) => {
  const r = wynikOcz(s);
  // Q6 (poprawka po weryfikacji 22.12.2026): „Wykonuję…” bez pozycji a–h – portal nie pokazuje kwoty, którą liczy OcSkladka (fixture D4)
  if (r.stan === 'kwota' && s.ankTak && !s.ankieta.length) return 'Zaznacz zabiegi wymagające ankiety.';
  return r.stan === 'kwota' ? O.formatKwota(r.kwota) : r.stan === 'indywidualna' ? 'Składka do indywidualnej wyceny' : r.komunikat;
};
// jedna akcja: najwyżej jeden wpis w podpowiedzi (dokładnie jeden, gdy treść się zmieniła), #calc-status bez treści podpowiedzi
async function krok(p, opis, akcja, oczekiwane) {
  const przed = await stan(p);
  await akcja();
  const w = await wpisy(p);
  const s = await stan(p);
  const f = oczek(s);
  ok(s.tekst === f.tekst, `${opis}: podpowiedź ≠ OcSkladka.podpowiedzList: ${JSON.stringify(s.tekst)} ≠ ${JSON.stringify(f.tekst)}`);
  const zmiana = przed.tekst !== s.tekst;
  ok(w.pod.length === (zmiana ? 1 : 0), `${opis}: wpisy w podpowiedzi ${w.pod.length}, oczekiwane ${zmiana ? 1 : 0} (jedno ogłoszenie na zmianę)`);
  ok(!s.tekst || w.st.every((t) => !sp(t).includes(sp(s.tekst).slice(0, 40))), `${opis}: #calc-status powtarza podpowiedź: ${JSON.stringify(w.st)}`);
  ok(s.cena === cenaOcz(s), `${opis}: cena ${s.cena} ≠ skladkaOc ${cenaOcz(s)}`);
  // D50: przyczyna przy wyniku, gdy taryfę podnosi zabieg z innej listy (nazwy w kolejności wyboru) albo rodzaje z kilku list, a zabiegi są na
  // jednej (podpowiedź „odznacz …”); przy ankiecie (także bez pozycji) i więcej niż 8 osobach – bez przyczyny
  const r = wynikOcz(s), ind = s.ankTak || s.osoby[0] === '9+', inne = ind ? [] : r.zabiegiZInnejListy || [];
  const zRodzajow = !ind && !inne.length && f.wariant === 'obie_listy' && f.kategoriaZasady !== 'pelny';
  ok(inne.length ? /^Taryfa pełna, bo /.test(sp(s.powod)) && sp(s.powod).includes(inne[0].nazwa) : zRodzajow ? /^Taryfa pełna, bo zaznaczone rodzaje działalności są z list nr \d(?:, \d)? i \d\.$/.test(sp(s.powod)) : s.powod === '',
    `${opis}: przyczyna przy wyniku ${JSON.stringify(sp(s.powod))}, zabiegi z innej listy: ${inne.map((z) => z.nazwa)}`);
  // kto może zapłacić mniej po zmianie rodzajów, czyta wprost, co odznaczyć; przy wycenie indywidualnej – żadnej taryfy ani obietnicy składki
  ok(ind || !['inna_lista', 'obie_listy'].includes(f.wariant) || f.kategoriaZasady === 'pelny' || /odznacz /.test(s.tekst), `${opis}: podpowiedź z tańszą taryfą bez „odznacz”: ${sp(s.tekst)}`);
  // Q11 (22.12.2026): przy samym powodzie „więcej niż 8 osób” – składkę ustala ERGO Hestia na podstawie ankiety
  const kto = s.ankTak ? /składkę ustala indywidualnie ubezpieczyciel\./ : /Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia na podstawie ankiety\./;
  ok(!ind || !s.tekst || !/taryf|składka (?:jest|będzie)|odznacz/.test(s.tekst) && kto.test(sp(s.tekst)), `${opis}: wycena indywidualna, a podpowiedź mówi o taryfie: ${sp(s.tekst)}`);
  ok(!s.powod || (sp(s.tekst).match(/„[^”]*”/g) || []).every((x) => !sp(s.powod).includes(x)), `${opis}: przyczyna powtarza nazwę taryfy z podpowiedzi`);
  if (oczekiwane) {
    if (oczekiwane.rodzaje) ok(JSON.stringify(s.rodzaje) === JSON.stringify(oczekiwane.rodzaje), `${opis}: rodzaje ${s.rodzaje} ≠ ${oczekiwane.rodzaje} (podpowiedź nie zmienia zaznaczeń)`);
    if (oczekiwane.wariant !== undefined) ok(s.wariant === oczekiwane.wariant && f.wariant === oczekiwane.wariant, `${opis}: wariant ${s.wariant} ≠ ${oczekiwane.wariant}`);
    if (oczekiwane.stan) ok(f.stan === oczekiwane.stan, `${opis}: stan ${f.stan} ≠ ${oczekiwane.stan}`);
    for (const t of oczekiwane.zawiera || []) ok(sp(s.tekst).includes(t), `${opis}: tekst bez „${t}”: ${sp(s.tekst)}`);
    for (const t of oczekiwane.bez || []) ok(!sp(s.tekst).includes(t), `${opis}: tekst z „${t}”: ${sp(s.tekst)}`);
    if (oczekiwane.cena) ok(s.cena === oczekiwane.cena, `${opis}: cena ${s.cena} ≠ ${oczekiwane.cena}`);
  }
  // pusta – ukryta wizualnie, bez wysokości; z treścią – widoczna notka
  ok(s.tekst ? s.h > 20 && s.pos !== 'absolute' : s.h <= 1 && s.pos === 'absolute', `${opis}: widoczność notki (h ${s.h}, ${s.pos})`);
  return s;
}

(async () => {
  const b = await chromium.launch();
  const W = await wersja(b, PAGE), minPx = W === 'v4' ? 14 : 12;

  // ---------- 1. scenariusze (1440 px)
  {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
    const p = await ctx.newPage();
    const errs = []; p.on('pageerror', (e) => errs.push(e.message)); p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
    await p.goto(PAGE); await p.waitForTimeout(400);
    const a = await p.evaluate(() => {
      const pod = document.getElementById('zab-podpowiedz'), fs_ = document.getElementById('kalk-rodzaje');
      const kol = [...document.getElementById('zab-search').children].map((x) => x.id || x.className);
      return { live: pod.getAttribute('aria-live'), atomic: pod.getAttribute('aria-atomic'), role: pod.getAttribute('role'), kol,
        opis: fs_.getAttribute('aria-describedby'), zasada: document.getElementById('rodzaje-zasada').textContent,
        zasadaW: fs_.contains(document.getElementById('rodzaje-zasada')) };
    });
    ok(a.live === 'polite' && a.atomic === 'true', 'p#zab-podpowiedz: aria-live="polite" i aria-atomic="true": ' + JSON.stringify(a));
    ok(a.kol.indexOf('zab-podpowiedz') === a.kol.indexOf('zab-wybrane') + 1, 'podpowiedź tuż pod chipami „Wybrane zabiegi”: ' + a.kol);
    ok(a.opis.split(' ').includes('rodzaje-zasada') && a.zasadaW, 'fieldset rodzajów: aria-describedby z p#rodzaje-zasada: ' + a.opis);
    ok(sp(a.zasada) === ZASADA, 'p#rodzaje-zasada = oc_taryfa.ZASADA_JEDNEJ_LISTY: ' + sp(a.zasada));
    // brzmienie z 22.12.2026 (D50) nie ma już numerów list: „z tej listy” dwa razy, półpauza, żadnej zwykłej spacji po jednoliterowym słowie
    ok(a.zasada.split(`z${NB}tej listy`).length === 3 && a.zasada.includes(`listy${NB}– `) && !/(^|[\s„(])[aiouwz] /i.test(a.zasada),
      'zasada w polskiej typografii (twarde spacje): ' + a.zasada);
    let s = await stan(p);
    ok(s.tekst === '' && s.h <= 1 && s.pos === 'absolute', 'start: podpowiedź pusta i ukryta wizualnie: ' + JSON.stringify(s));
    const wysWyszukiwarki = () => p.evaluate(() => document.getElementById('zab-search').getBoundingClientRect().height);
    const h0 = await wysWyszukiwarki();
    await nasluch(p);

    await krok(p, 'karta „Trycholog”', () => p.click('.pro[data-rodzaj] >> text="Trycholog"'), { rodzaje: ['kosmetyczny'], wariant: null });
    await krok(p, 'trycholog + „Kosmetyczny zabieg trychologiczny”', () => wybierz(p, 'kosmetyczny zabieg tryc', ZT.id),
      { rodzaje: ['kosmetyczny'], stan: 'dowolna', wariant: 'zgodny', zawiera: ['na listach nr 1 i 2', '„Gabinety kosmetyczne i fryzjerskie”'], bez: ['obu list'] });
    await krok(p, '+ „Mezoterapia igłowa” (tylko lista nr 2)', () => wybierz(p, 'mezoterapia igl', MI.id),
      { rodzaje: ['kosmetyczny'], stan: 'jedna', wariant: 'inna_lista', zawiera: ['na liście nr 2', 'z listy nr 1, więc składka jest z taryfy pełnej', 'zaznacz rodzaj z tej listy (gabinet kosmetologiczny lub salon tatuażu) i odznacz gabinet kosmetyczny', '„Gabinety kosmetologiczne”'], bez: ['wystarczy'] });
    await krok(p, '+ gabinet kosmetologiczny', () => klik(p, 'r-kosmetologiczny'),
      { rodzaje: ['kosmetyczny', 'kosmetologiczny'], wariant: 'obie_listy', zawiera: ['odznacz gabinet kosmetyczny – wystarczy gabinet kosmetologiczny', 'na liście nr 2', '„Gabinety kosmetologiczne”', 'z taryfy pełnej'] });
    await krok(p, 'liczba osób (treść bez zmian – bez ogłoszenia)', () => klik(p, 'o-1-5'), { wariant: 'obie_listy' });
    await krok(p, 'suma 200 000 zł', () => klik(p, 's-200000'), { cena: `980,00${NB}zł` });
    // D50: sam gabinet kosmetyczny przy zabiegu z listy nr 2 – ta sama cena z powodu zabiegu (nie z rodzajów), kwota bez zmian
    await krok(p, 'odznaczenie gabinetu kosmetologicznego – cena z taryfy pełnej przez zabieg z innej listy', () => klik(p, 'r-kosmetologiczny'),
      { rodzaje: ['kosmetyczny'], wariant: 'inna_lista', cena: `980,00${NB}zł` });
    await krok(p, 'ponownie gabinet kosmetologiczny', () => klik(p, 'r-kosmetologiczny'), { wariant: 'obie_listy', cena: `980,00${NB}zł` });
    await krok(p, 'odznaczenie gabinetu kosmetycznego → taryfa kosmetologiczna', () => klik(p, 'r-kosmetyczny'),
      { rodzaje: ['kosmetologiczny'], wariant: 'zgodny', zawiera: ['„Gabinety kosmetologiczne”'], cena: `790,00${NB}zł` });
    await krok(p, '+ „Diagnoza skóry głowy i USG włosa” (tylko lista nr 1) → obie listy', () => wybierz(p, 'diagnoza skory', DG.id),
      { rodzaje: ['kosmetologiczny'], stan: 'kilka', wariant: 'brak_listy', zawiera: ['tylko na liście nr 1', 'tylko na liście nr 2', 'więc składka jest z taryfy pełnej'], bez: ['wystarczy', 'Brakuje', 'aznacz '], cena: `980,00${NB}zł` });
    await krok(p, '+ gabinet kosmetyczny → rodzaje z obu list', () => klik(p, 'r-kosmetyczny'),
      { rodzaje: ['kosmetyczny', 'kosmetologiczny'], stan: 'kilka', wariant: 'zgodny', zawiera: ['składka jest z taryfy pełnej'], cena: `980,00${NB}zł` });
    // więcej niż 8 osób: pierwszeństwo wyceny indywidualnej – podpowiedź bez taryfy, w każdym wariancie; powrót do 1–5 osób ją przywraca
    await krok(p, 'więcej niż 8 osób – kilka list', () => klik(p, 'o-9-plus'), { wariant: 'zgodny', zawiera: ['Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia na podstawie ankiety.'], cena: 'Składka do indywidualnej wyceny' });
    await krok(p, 'znowu 1–5 osób', () => klik(p, 'o-1-5'), { wariant: 'zgodny', zawiera: ['taryfy pełnej'], cena: `980,00${NB}zł` });
    // ankieta: pierwszeństwo wyceny indywidualnej – podpowiedź bez taryfy, już przy samym „Wykonuję…” (Q6: pole wyniku bez kwoty)
    await krok(p, '„Wykonuję zabiegi wymagające ankiety…”', () => klik(p, 'ankieta'), { wariant: 'zgodny', zawiera: ['Przy zabiegach wymagających ankiety składkę ustala indywidualnie ubezpieczyciel.'], bez: ['taryf'], cena: 'Zaznacz zabiegi wymagające ankiety.' });
    s = await krok(p, 'pozycja h) ankiety', () => klik(p, 'g4-02'), { zawiera: ['indywidualnie'], cena: 'Składka do indywidualnej wyceny' });
    ok(NAZWY_TARYF.every((n) => !sp(s.tekst).includes(n)), 'ankieta: podpowiedź bez nazwy taryfy: ' + sp(s.tekst));
    await krok(p, 'odznaczenie pozycji h)', () => klik(p, 'g4-02'), { zawiera: ['indywidualnie'], bez: ['taryf'] });
    await krok(p, 'odznaczenie „Wykonuję…”', () => klik(p, 'ankieta'), { wariant: 'zgodny', zawiera: ['taryfy pełnej'] });
    // usuwanie chipów: przycisk „×” (mysz) – podpowiedź się odświeża, fokus jak dotąd
    await krok(p, 'usunięcie chipa „Diagnoza skóry głowy…”', () => p.click(`.zab-chip[data-id="${DG.id}"] .zab-chip-x`),
      { stan: 'jedna', wariant: 'obie_listy', zawiera: ['wystarczy', 'odznacz gabinet kosmetyczny'] });
    await krok(p, 'więcej niż 8 osób – rodzaje z list nr 1 i 2', () => klik(p, 'o-9-plus'), { wariant: 'obie_listy', zawiera: ['rodzaj działalności z tej listy: gabinet kosmetologiczny lub salon tatuażu', 'więcej niż 8 osób'], bez: ['odznacz'] });
    await krok(p, 'znowu 1–5 osób (2)', () => klik(p, 'o-1-5'), { wariant: 'obie_listy' });
    // gabinet podologiczny (lista nr 3) jak rodzaj każdej innej listy: zabiegi z listy nr 2 – wystarczy rodzaj z listy nr 2
    await krok(p, '+ gabinet podologiczny', () => klik(p, 'r-podologiczny'),
      { wariant: 'obie_listy', zawiera: ['na liście nr 2', 'odznacz gabinet kosmetyczny i gabinet podologiczny – wystarczy gabinet kosmetologiczny', '„Gabinety kosmetologiczne”', 'z list nr 1, 2 i 3', 'z taryfy pełnej'], bez: ['niezależnie'] });
    await krok(p, 'odznaczenie gabinetu podologicznego', () => klik(p, 'r-podologiczny'), { wariant: 'obie_listy' });
    await krok(p, 'usunięcie chipa „Mezoterapia igłowa”', () => p.click(`.zab-chip[data-id="${MI.id}"] .zab-chip-x`), { stan: 'dowolna', wariant: 'obie_listy' });
    s = await krok(p, 'usunięcie ostatniego chipa', () => p.click(`.zab-chip[data-id="${ZT.id}"] .zab-chip-x`), { wariant: null, rodzaje: ['kosmetyczny', 'kosmetologiczny'] });
    ok(s.tekst === '' && s.chipy.length === 0, 'bez zabiegów: podpowiedź pusta');
    // lista nr 3 (Q1): zabieg podologiczny – rodzaj z listy nr 3 to gabinet podologiczny (taryfa pełna); podpowiedź nie zaznacza go sama
    await krok(p, '„Pedicure podologiczny…” (lista nr 3) przy rodzajach z list nr 1 i 2', () => wybierz(p, 'pedicure podolog', PP.id),
      { rodzaje: ['kosmetyczny', 'kosmetologiczny'], stan: 'jedna', wariant: 'inna_lista', zawiera: ['na liście nr 3', 'z list nr 1 i 2', 'zaznacz rodzaj z tej listy (gabinet podologiczny) i odznacz gabinet kosmetyczny i gabinet kosmetologiczny – taryfa będzie ta sama'], bez: ['obu list'] });
    await krok(p, '+ gabinet podologiczny', () => klik(p, 'r-podologiczny'),
      { rodzaje: ['kosmetyczny', 'kosmetologiczny', 'podologiczny'], wariant: 'obie_listy', zawiera: ['wystarczy gabinet podologiczny – taryfa będzie ta sama', 'taryfy pełnej', 'z list nr 1, 2 i 3'], bez: ['odznacz'] });
    await krok(p, 'odznaczenie gabinetu kosmetycznego', () => klik(p, 'r-kosmetyczny'), { rodzaje: ['kosmetologiczny', 'podologiczny'], wariant: 'obie_listy' });
    await krok(p, 'odznaczenie gabinetu kosmetologicznego → sam gabinet podologiczny', () => klik(p, 'r-kosmetologiczny'),
      { rodzaje: ['podologiczny'], wariant: 'zgodny', zawiera: ['na liście nr 3', 'z tej listy', 'taryfy pełnej'], bez: ['niezależnie', 'wystarczy'], cena: `980,00${NB}zł` });
    await krok(p, '+ „Kosmetyczny zabieg trychologiczny” (listy nr 1 i 2) → lista nr 3 i jedna z list nr 1 i 2', () => wybierz(p, 'kosmetyczny zabieg tryc', ZT.id),
      { rodzaje: ['podologiczny'], stan: 'kilka', wariant: 'brak_listy', zawiera: ['Wybrane zabiegi są na różnych listach, więc składka jest z taryfy pełnej'], bez: ['wystarczy', 'niezależnie', 'Brakuje'], cena: `980,00${NB}zł` });
    await krok(p, 'odznaczenie gabinetu podologicznego', () => klik(p, 'r-podologiczny'),
      { rodzaje: [], stan: 'kilka', wariant: 'bez_rodzaju', zawiera: ['Wybrane zabiegi są na różnych listach. Zaznacz rodzaj działalności – składka będzie z taryfy pełnej'] });
    await krok(p, 'usunięcie chipa „Pedicure podologiczny…”', () => p.click(`.zab-chip[data-id="${PP.id}"] .zab-chip-x`), { stan: 'dowolna', wariant: 'bez_rodzaju' });
    s = await krok(p, 'usunięcie ostatniego chipa (2)', () => p.click(`.zab-chip[data-id="${ZT.id}"] .zab-chip-x`), { wariant: null, rodzaje: [] });
    ok(s.tekst === '' && s.chipy.length === 0, 'bez zabiegów (po liście nr 3): podpowiedź pusta');
    // gabinet podologiczny i zabieg tylko z listy nr 1 (decyzja nr 4: o składce decyduje lista zabiegów) – podpowiedź wskazuje listę nr 1
    await krok(p, 'gabinet podologiczny', () => klik(p, 'r-podologiczny'), { rodzaje: ['podologiczny'], wariant: null });
    await krok(p, '+ „Pedicure kosmetyczny” (tylko lista nr 1) przy gabinecie podologicznym', () => wybierz(p, 'pedicure kosmet', PK.id),
      { rodzaje: ['podologiczny'], stan: 'jedna', wariant: 'inna_lista', zawiera: ['na liście nr 1', 'z listy nr 3', 'zaznacz rodzaj z tej listy (gabinet kosmetyczny, salon fryzjerski lub salon masażu) i odznacz gabinet podologiczny', '„Gabinety kosmetyczne i fryzjerskie”'], bez: ['niezależnie'], cena: `980,00${NB}zł` });
    await krok(p, '+ gabinet kosmetyczny → „odznacz gabinet podologiczny”', () => klik(p, 'r-kosmetyczny'),
      { rodzaje: ['kosmetyczny', 'podologiczny'], wariant: 'obie_listy', zawiera: ['odznacz gabinet podologiczny – wystarczy gabinet kosmetyczny', '„Gabinety kosmetyczne i fryzjerskie”', 'z list nr 1 i 3', 'z taryfy pełnej'], bez: ['niezależnie'], cena: `980,00${NB}zł` });
    await krok(p, 'odznaczenie gabinetu podologicznego → taryfa listy nr 1', () => klik(p, 'r-podologiczny'),
      { rodzaje: ['kosmetyczny'], wariant: 'zgodny', zawiera: ['„Gabinety kosmetyczne i fryzjerskie”'], cena: `500,00${NB}zł` });
    // pozycja a–h z wyszukiwarki przy wybranych zabiegach: zdanie o ankiecie tylko w podpowiedzi, #calc-status – „Zaznaczono: …”
    {
      const przed = await stan(p);
      await wybierz(p, 'toksyny botul', 'g4-02');
      const w = await wpisy(p);
      const s2 = await stan(p);
      const f = oczek(s2);
      ok(s2.tekst === f.tekst && s2.ankTak && s2.ankieta.includes('g4-02') && sp(s2.tekst).includes('indywidualnie'), 'pozycja h) z wyszukiwarki: podpowiedź z wyceną indywidualną: ' + sp(s2.tekst));
      ok(w.pod.length === (przed.tekst !== s2.tekst ? 1 : 0), `pozycja h) z wyszukiwarki: wpisy w podpowiedzi ${w.pod.length}`);
      const zdania = (t) => sp(t).split(/(?<=\.)\s+/).map((x) => x.trim()).filter(Boolean);
      const wspolne = w.st.flatMap(zdania).filter((z) => w.pod.some((t) => zdania(t).includes(z)));
      ok(w.st.length >= 1 && wspolne.length === 0, 'pozycja h) z wyszukiwarki: #calc-status powtarza zdanie podpowiedzi: ' + JSON.stringify({ st: w.st, pod: w.pod, wspolne }));
      // Q5 a: litera i brzmienie Aneksu nr 5 („h) Toksyna botulinowa”); fraza „toksyny botul” – dawne brzmienie (alias z CRM)
      ok(w.st.some((t) => sp(t).startsWith('Zaznaczono: h) Toksyna botulinowa.')), 'pozycja h) z wyszukiwarki: #calc-status bez „Zaznaczono: h) Toksyna botulinowa.”: ' + JSON.stringify(w.st));
      ok(JSON.stringify(s2.rodzaje) === JSON.stringify(['kosmetyczny']), 'pozycja h) z wyszukiwarki: rodzaje bez zmian: ' + s2.rodzaje);
    }
    await krok(p, 'odznaczenie pozycji h) (2)', () => klik(p, 'g4-02'), {});
    await krok(p, 'odznaczenie „Wykonuję…” (2)', () => klik(p, 'ankieta'), { wariant: 'zgodny' });
    s = await krok(p, 'usunięcie chipa „Pedicure kosmetyczny”', () => p.click(`.zab-chip[data-id="${PK.id}"] .zab-chip-x`), { wariant: null });
    ok(s.tekst === '' && s.chipy.length === 0, 'bez zabiegów (po „Pedicure kosmetyczny”): podpowiedź pusta');
    await klik(p, 'r-kosmetyczny'); await wpisy(p);
    // bez zabiegów: pozycja a–h z wyszukiwarki – #calc-status z pełnym zdaniem o ankiecie (podpowiedź pusta)
    {
      await wybierz(p, 'toksyny botul', 'g4-02');
      const w = await wpisy(p);
      ok(w.pod.length === 0 && w.st.some((t) => sp(t).includes('Przy zabiegach wymagających ankiety składkę ustala indywidualnie ubezpieczyciel.')),
        'pozycja h) z wyszukiwarki bez zabiegów: #calc-status ze zdaniem o ankiecie: ' + JSON.stringify(w));
      await klik(p, 'g4-02'); await klik(p, 'ankieta'); await wpisy(p);
    }
    // pusty region bez odstępu: wyszukiwarka po usunięciu wszystkich chipów ma tę samą wysokość co na starcie
    const h1 = await wysWyszukiwarki();
    ok(Math.abs(h1 - h0) < 0.5, `pusta podpowiedź bez odstępu: wysokość wyszukiwarki ${h1} ≠ ${h0} na starcie`);
    ok(errs.length === 0, 'błędy JS (1440): ' + errs.join(' | '));
    await ctx.close();
  }

  // ---------- 2. szerokości 320 / 390 / 1440: bez przewijania w poziomie, notka w wyszukiwarce, axe (WCAG 2.2 AA)
  for (const w of [320, 390, 1440]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 844 } });
    const p = await ctx.newPage();
    const errs = []; p.on('pageerror', (e) => errs.push(e.message));
    await p.goto(PAGE); await p.waitForTimeout(300);
    await klik(p, 'r-kosmetyczny'); await klik(p, 'r-kosmetologiczny');
    await wybierz(p, 'kosmetyczny zabieg tryc', ZT.id); await wybierz(p, 'mezoterapia igl', MI.id); await wybierz(p, 'diagnoza skory', DG.id);
    await klik(p, 'r-kosmetyczny');
    await p.waitForTimeout(500);
    const r = await p.evaluate(() => {
      const pod = document.getElementById('zab-podpowiedz').getBoundingClientRect(), box = document.getElementById('zab-search').getBoundingClientRect();
      return { sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, w: innerWidth, l: pod.left, r: pod.right, bl: box.left, br: box.right,
        t: document.getElementById('zab-podpowiedz').textContent.length, fs: parseFloat(getComputedStyle(document.getElementById('zab-podpowiedz')).fontSize) };
    });
    ok(r.sw <= r.w, `${w}px: przewijanie w poziomie (scrollWidth ${r.sw})`);
    ok(r.t > 0 && r.l >= r.bl - 0.5 && r.r <= r.br + 0.5, `${w}px: notka podpowiedzi w obrębie wyszukiwarki: ` + JSON.stringify(r));
    ok(r.fs >= minPx, `${w}px: tekst podpowiedzi ≥ ${minPx} px`);
    await p.addScriptTag({ path: AXE });
    const ax = await p.evaluate(() => window.axe.run({ include: [['#kalkulator-oc']] }, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } })
      .then((x) => x.violations.map((v) => v.id + ' ' + v.nodes.map((n) => n.target.join(' ')).join(', '))));
    ok(ax.length === 0, `${w}px: axe (WCAG 2.2 AA) w kalkulatorze z podpowiedzią: ` + ax.join(' | '));
    ok(errs.length === 0, `${w}px: błędy JS: ` + errs.join(' | '));
    await ctx.close();
  }

  // ---------- 3. bez JS: brak podpowiedzi (wyszukiwarka ukryta), zasada w opisie pola rodzajów
  {
    const ctx = await b.newContext({ javaScriptEnabled: false, viewport: { width: 390, height: 844 } });
    const p = await ctx.newPage();
    await p.goto(PAGE);
    const r = await p.evaluate(() => ({ pod: !!document.getElementById('zab-podpowiedz').getClientRects().length, tekst: document.getElementById('zab-podpowiedz').textContent,
      zasada: document.getElementById('rodzaje-zasada').textContent, widoczna: !!document.getElementById('rodzaje-zasada').getClientRects().length,
      opis: document.getElementById('kalk-rodzaje').getAttribute('aria-describedby') }));
    ok(!r.pod && r.tekst === '', 'bez JS: brak podpowiedzi: ' + JSON.stringify(r));
    ok(r.widoczna && sp(r.zasada) === ZASADA && r.opis === 'rodzaje-zasada', 'bez JS: zasada jednej listy w opisie pola rodzajów: ' + JSON.stringify(r));
    await ctx.close();
  }

  await b.close();
  console.log(bledy.length ? 'BŁĘDY (' + bledy.length + '):\n' + bledy.join('\n') : `OK (${asercje} asercji, strona ${W})`);
  process.exit(bledy.length ? 1 : 0);
})();
