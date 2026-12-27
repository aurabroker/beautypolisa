#!/usr/bin/env node
// Kalkulator OC na makieta-v3.html przez interfejs (Playwright) – fixture kontrola/kalkulator-przypadki.json (plan „OC beauty
// po Aneksie nr 5”, rozdz. 7 i 8; krok 4).
//   * 61 przypadków: 56 porównywalnych z CRM (A–E i G, wynik policzony regułami CRM z kategorią taryfy według decyzji D45 i D50 –
//     odstępstwa od CRM oznaczone odstepstwo_D45 / odstepstwo_D50: strona pokazuje kwotę portalu, nie kwotę CRM) + 5 stanów interfejsu
//     portalu (F1–F5, tylko_portal). Grupa G i E1 (D50 – zabieg z innej listy niż zaznaczony rodzaj, składka z kolumny 3): zabiegi
//     wybierane w wyszukiwarce, kwota, kafelki sum, pasek ceny i taryfa z tej samej kategorii, przyczyna przy wyniku (#taryfa-powod).
//     Dla każdego: świeża strona, pola ustawione kliknięciami (rodzaje, osoby, suma, ochrona prawna, „Wykonuję zabiegi wymagające
//     ankiety…” i pozycje a–h, wyszukiwarka), potem porównanie: #taryfa, #cena (tekst z twardymi spacjami, jak w fixture), #cena-dop,
//     #cena-opis, druga linia kafelków sum, zdanie pod kafelkami, przycisk (tekst, aria-disabled), komunikat przy pozycjach a–h,
//     pola #lead i zdanie #kontakt-wynik po kliknięciu przycisku (albo fokus na brakującym polu, gdy przycisk jest nieaktywny).
//     Kwoty kafelków i opis wyceny indywidualnej liczone tu niezależnie od snippets/oc-skladka.js – z kwot taryfy w fixture.
//   * „Dla kogo” (decyzja zleceniodawcy 14.11.2026): kafelek profilu zaznacza rodzaj działalności – linergistka i kosmetolog →
//     Gabinet kosmetologiczny, stylistka paznokci → Gabinet kosmetyczny, fryzjer i barber → Salon fryzjerski, podolog → Gabinet
//     podologiczny, tatuażysta → Salon tatuażu, trycholog → Gabinet kosmetyczny, masażysta → Salon masażu (dwa ostatnie – uwagi
//     zleceniodawcy 16.11.2026, 00 D46 e); kwota przy do 5 osobach i sumie 200 000 zł z fixture; dwa profile – rodzaje się sumują;
//     kosmetolog + stylistka paznokci (gabinet kosmetologiczny + gabinet kosmetyczny) → pełna taryfa, 980,00 zł (D45, 16.11.2026);
//     trycholog i masażysta – podstawowa taryfa „Gabinety kosmetyczne i fryzjerskie”, 500,00 zł, także razem (oczekiwania wpisane wprost).
//   * stan startowy (z JS i bez JS): żadne pole kalkulatora nie jest zaznaczone, brak kwoty, brak plakietek przy sumach.
//   * od 21.12.2026 (00, Q14): wszystkie przypadki fixture także z odpowiedzią „Tak” na pierwsze pytanie „Prowadzisz działalność
//     gospodarczą?” – ten sam wynik co bez odpowiedzi (ścieżka gabinetu bez zmian); ścieżka „Nie” – kontrola/oc/t_bez_dzialalnosci.js.
//     Poprawka po weryfikacji (21.12.2026): bez odpowiedzi i bez pól gabinetu (bieżący krok 1 – pytanie) w stanie „brak” pole wyniku
//     i fokus po kliknięciu nieaktywnego przycisku dotyczą pierwszego pytania (oc_taryfa: brak; fokus na „Tak”) – np. F1; ze ścieżką
//     gabinetu zaczętą (np. F4) i z odpowiedzią „Tak” – komunikat z OcSkladka jak dotąd; stan startowy (z JS i bez JS) – oc_taryfa: brak.
//   * od 21.12.2026 (00, Q6 – składka OC stała tylko bez ankiety indywidualnej oceny ryzyka): w każdym przypadku z wyceną indywidualną
//     (pozycje a–h, więcej niż 8 osób) widoczny panel wyniku (#wynik – z notami) bez żadnej kwoty w zł i bez słowa „stała”; przy kwocie
//     i bez odpowiedzi nota #calc-note ze zdaniem oc_taryfa.SKLADKA_STALA (do 8 osób i bez ankiety), bez zdania o wariancie. Poprawka po
//     weryfikacji (22.12.2026): „Wykonuję…” bez pozycji a–h (D4, oczekiwane.portal_bez_kwoty) – także bez kwoty w polu wyniku, przy
//     sumach, na pasku ceny i w #calc-status.
//   * D50 (decyzja zleceniodawcy z 22.12.2026, „jeśli conajmniej jeden zabieg jest z innej listy, składka idzie z kolumny 3!”): scenariusz
//     zabiegZInnejListy – wybór zmienia kwotę od razu, bez zmiany rodzajów (500 → 980), usunięcie przywraca 500, wskazówka z podpowiedzi
//     (rodzaj z listy nr 2 zamiast nr 1) daje 790, przyczyna przy kwocie przy 1, 2 i 3 zabiegach, komunikat #calc-status z kwotą, bez
//     powtórzenia; link do wyceny: adres niesie zabiegi (?zabieg=…), otwarty na nowej stronie i po odświeżeniu daje tę samą kwotę, chipy
//     i podpowiedź; dawny link bez parametru – kwota z rodzajów; nieznane, powtórzone i spoza list nr 1–3 identyfikatory pomijane;
//     lead i zdanie #kontakt-wynik mówią o taryfie pełnej z powodu zabiegu z innej listy.
//   * zmiany po kliknięciu przycisku (weryfikacja, runda 1): pola #lead i zdanie #kontakt-wynik idą za kalkulatorem (ankieta, suma,
//     ochrona prawna, chip w wyszukiwarce), stan „brak” je czyści i wyłącza; bez przycisku kalkulatora pola OC nie idą z formularzem
//     (02: LeadInput.calc opcjonalne), także przy temacie z adresu ?produkt=oc-beauty. Runda 2: powiązanie z kalkulatorem trwa po
//     stanie „brak” (zmiana jedynego rodzaju działalności – lead z nowym wynikiem); „Wykonuję…” bez pozycji a–h (D4, oczekiwane.
//     przycisk_portalu) – przycisk nieaktywny, fokus na pozycji a), lead bez wyniku; przycisk Tax Protect przejmuje formularz.
//   * od 22.12.2026 (00, Q9 – decyzja zleceniodawcy „pełna”): sumy pełną kwotą. Scenariusz sumyPelnaKwota przy 320, 360, 390, 768 i 1280 px:
//     kafelki sum, nagłówki tabeli taryfy, wariant bez działalności (50 000 zł), hero, przykładowa polisa Strefy, opis wyniku i zdanie
//     #kontakt-wynik mają kwoty z taryfy w całości; w kalkulatorze OC, tabeli, hero i polisie nie ma skrótu „tys.”; żadna kwota
//     z separatorem tysięcy ani zakres w hero (także strona OC) nie dzieli się między wiersze, liczby hero (główna, OC, Tax Protect)
//     nie wychodzą poza swój rząd, sumy – poza kafelek, a strona nie przewija się w poziomie. Kwoty liczone tu z taryfa-oc-beauty.json.
//   * od 22.12.2026 (00, Q10 i Q11): scenariusz osobyIAnkieta przy 320, 360, 390, 768 i 1280 px – dopisek „Nie licz recepcji ani osób
//     sprzątających.” widoczny pod pytaniem o osoby i w opisie grupy (aria-describedby, drzewo dostępności); więcej niż 8 osób bez pozycji
//     a–h → nota #calc-ankieta z powodem „osoby”, bez żadnej kwoty, zdanie o ankiecie przy formularzu; pozycja a–h → nota jak dotąd (także
//     przy więcej niż 8 osobach); 6–8 i 1–5 osób → kwota, bez noty; wariant bez działalności → bez noty, opis wyniku bez wyceny przez doradcę;
//     FAQ; bez JS. Nota także przed wyborem sumy (poprawka po weryfikacji). W przypadkach fixture
//     nota i jej treść przy każdej wycenie indywidualnej. Sam scenariusz: SCENARIUSZ=osobyIAnkieta (z MAKIETA=… – testy mutacyjne).
//   * strona v4 (docs/koncepcja/design/v4/index.html przez MAKIETA=…; rozpoznanie – wersja(), po tokenie w :root): te same asercje o działaniu,
//     kwotach, tekstach i dostępności. Inne jest tylko miejsce i wygląd: zakres sum gwarancyjnych stoi na karcie OC (#oc-beauty .oc-sumy), nie
//     w hero; w jednym wierszu i w swoich ramach mają się mieścić kwota hero, wiersze cennika na karcie OC i kwoty w polach sum; dopisek
//     o osobach ma ≥ 14 px (v3: 12 px). Strony OC i Tax Protect nadal są w v3, więc przy v4 test bierze je z docs/koncepcja/design/v3.
//     Kontrast liczy barwy odczytane z canvas (także oklch), po nałożeniu półprzezroczystych teł.
//   * od 27.12.2026: scenariusz tekstyWyniku przy 390, 768, 1024 i 1440 px – wycena indywidualna przed wyborem sumy gwarancyjnej (więcej
//     niż 8 osób, potem także pozycja a–h) pokazuje naraz opis (#cena-opis) i następny krok (#wynik-krok); żadne dwa widoczne teksty
//     wyniku nie nachodzą na siebie. Sam scenariusz: SCENARIUSZ=tekstyWyniku.
// Uruchom: node narzedzia/makiety/kontrola/oc/t_kalkulator.js   (kod wyjścia 1 przy błędzie; wymaga npm install w narzedzia/makiety)
'use strict';
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const REPO = path.resolve(__dirname, '../../../..');
const SN = path.join(REPO, 'docs/koncepcja/snippets');
// MAKIETA=<ścieżka> – inna kopia strony (np. test mutacyjny); domyślnie makieta z repozytorium
const PAGE = 'file://' + (process.env.MAKIETA ? path.resolve(process.env.MAKIETA) : path.join(REPO, 'docs/koncepcja/design/v3/makieta-v3.html'));
const F = JSON.parse(fs.readFileSync(path.resolve(__dirname, '../kalkulator-przypadki.json'), 'utf8'));
const T = JSON.parse(fs.readFileSync(path.join(SN, 'taryfa-oc-beauty.json'), 'utf8'));
const Z = JSON.parse(fs.readFileSync(path.join(SN, 'zabiegi-oc-beauty.json'), 'utf8'));
const NB = ' ';
// Q11 – zdania noty #calc-ankieta według powodu i zdanie wspólne, zapisane wprost (niezależnie od oc_taryfa.py i strony)
const NOTY = {
  ankieta: 'Zabiegi wymagające ankiety wycenia ERGO Hestia na podstawie ankiety.',
  osoby: 'Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia na podstawie ankiety.',
};
const NOTA_LINK = 'Doradca Aura Expert wyśle Ci e-\u2060mail z osobistym linkiem w serwisie portal.beautypolisa.eu – wypełnisz w nim ankietę razem z analizą potrzeb (APK) i wnioskiem.';
const PODPOWIEDZ_OSOB = 'Nie licz recepcji ani osób sprzątających.';   // Q10
// Q14 – teksty pierwszego pytania z oc_taryfa.py (U+00A0), niezależnie od strony
const TX = JSON.parse(execFileSync('python3', ['-I', '-c',
  'import sys, json; sys.path.insert(0, sys.argv[1]); import oc_taryfa as o; '
  + 'print(json.dumps({k: o.tekst_bez_dzialalnosci(k, False) for k in ("brak", "brak_cta")} | {"stala": o.tekst_data_gen("oc-stala"), "stala_bez_dz": o.tekst_data_gen("oc-stala-bez-dz")}, ensure_ascii=False))',
  path.join(REPO, 'narzedzia/makiety')], { encoding: 'utf8' }));

// --- dane pomocnicze z plików (nie z kodu strony) ---
// dosłowna nazwa CRM (fixture; pole nazwa_crm – Q5 a) → id g4-xx (mapa a–h w zabiegi-oc-beauty.json, pozycje[].nr);
// na stronie pozycja ma brzmienie Aneksu nr 5 (pole nazwa) z literą – NAZWA_STRONY: id → „h) Toksyna botulinowa”
const ANKIETA_ID = {}, NAZWA_STRONY = {};
for (const z of Z.zabiegi) for (const p of z.pozycje) if (p.lista === 'ankieta') {
  ANKIETA_ID[z.nazwa_crm || z.nazwa] = z.id; NAZWA_STRONY[z.id] = p.nr + ') ' + z.nazwa;
}
const KAT_RODZAJOW = new Map(F.kombinacje_rodzajow.map((x) => [[...x.rodzaje].sort().join(','), x.kategoria]));
const NAZWA_KAT = Object.fromEntries(T.kategorie.map((k) => [k.klucz, k.nazwa]));
const OSOBY_ID = { '1-5': '#o-1-5', '6-8': '#o-6-8', '9+': '#o-9-plus' };
function kwotaTaryfy(kat, suma, osoby, op) {
  const x = F.kwoty_taryfy.find((k) => k.kategoria === kat && k.suma === suma && k.osoby === osoby && k.ochrona_prawna === op);
  if (!x) throw new Error('brak kwoty w fixture: ' + [kat, suma, osoby, op]);
  return x.kwota;
}
// format portalu (decyzja Q9): zawsze z groszami, separator tysięcy i spacja przed „zł” twarde – niezależnie od oc-skladka.js
function zl(k) {
  const gr = Math.round(k * 100), c = String(Math.floor(gr / 100)), g = String(gr % 100).padStart(2, '0');
  return c.replace(/\B(?=(\d{3})+(?!\d))/g, NB) + ',' + g + NB + 'zł';
}
// D50 – reguła zapisana wprost (niezależnie od strony i oc-skladka.js): rodzaj działalności → lista; zabiegi z list nr 1–3 z innej listy
const RODZ_LISTY = { kosmetyczny: 'lista-1', fryzjerski: 'lista-1', masaz: 'lista-1', kosmetologiczny: 'lista-2', tatuaz: 'lista-2', podologiczny: 'lista-3' };
const ZAB = Object.fromEntries(Z.zabiegi.map((z) => [z.id, { nazwa: z.nazwa, listy: z.pozycje.map((x) => x.lista).filter((l) => /^lista-[123]$/.test(l)) }]));
const wybrane = (c) => c.zabiegi || (c.wyszukiwarka && c.wyszukiwarka.wybrano && ZAB[c.wyszukiwarka.wybrano].listy.length ? [c.wyszukiwarka.wybrano] : []);
const zInnejListy = (rodzaje, ids) => (rodzaje.length ? ids.filter((i) => ZAB[i].listy.length && !ZAB[i].listy.some((l) => rodzaje.some((r) => RODZ_LISTY[r] === l))) : []);
const katRodzajow = (rodzaje) => KAT_RODZAJOW.get([...rodzaje].sort().join(','));
const katPrzypadku = (c) => (zInnejListy(c.rodzaje, wybrane(c)).length ? 'pelny' : katRodzajow(c.rodzaje));
// przyczyna przy wyniku – gdy taryfę podnosi zabieg z innej listy albo gdy rodzaje są z kilku list, a wszystkie wybrane zabiegi na jednej
// z nich (nr 1 albo 2 – tańsza taryfa po odznaczeniu); przy więcej niż 8 osobach (wycena indywidualna) – bez przyczyny
function powodMa(rodzaje, ids, osoby) {
  if (osoby === '9+') return null;
  if (katRodzajow(rodzaje) === 'pelny') {
    const zR = ['lista-1', 'lista-2', 'lista-3'].filter((l) => rodzaje.some((r) => RODZ_LISTY[r] === l));
    const tansza = ids.length > 0 && zR.some((l) => l !== 'lista-3' && ids.every((i) => ZAB[i].listy.includes(l)));
    return tansza ? `Taryfa pełna, bo zaznaczone rodzaje działalności są z list nr ${zR.map((l) => l.slice(-1)).join(', ').replace(/, (\d)$/, ' i $1')}.` : null;
  }
  const inne = zInnejListy(rodzaje, ids);
  const poz = (i) => `${ZAB[i].nazwa} (lista nr ${ZAB[i].listy.map((l) => l.slice(-1)).join(' i ')})`;
  if (!inne.length) return null;
  if (inne.length === 1) return `Taryfa pełna, bo wybrany zabieg jest z innej listy: ${poz(inne[0])}.`;
  if (inne.length === 2) return `Taryfa pełna, bo wybrane zabiegi są z innej listy: ${inne.map(poz).join('; ')}.`;
  return `Taryfa pełna, bo ${inne.length} ${inne.length < 5 ? 'wybrane zabiegi są' : 'wybranych zabiegów jest'} z innej listy, m.in. ${poz(inne[0])}.`;
}
const sp = (s) => String(s == null ? '' : s).replace(/ /g, ' ').replace(/\s+/g, ' ').trim();
function kafelkiOczekiwane(c) {
  const out = {};
  const ankieta = c.ankieta_zaznaczona;   // także bez pozycji a–h (Q6)
  const kat = katPrzypadku(c);
  for (const s of T.sumy) {
    if (ankieta) out[s] = 'składka do wyceny';
    else if (!kat || !c.osoby) out[s] = '';
    else if (c.osoby === '9+') out[s] = 'składka do wyceny';
    else out[s] = zl(kwotaTaryfy(kat, s, c.osoby, c.ochrona_prawna)) + ' rocznie';
  }
  if (c.oczekiwane.kafelki) for (const [s, t] of Object.entries(c.oczekiwane.kafelki)) {
    if (sp(out[s]) !== sp(t + ' rocznie')) throw new Error(`${c.id}: kafelek ${s} w fixture ${t} ≠ kwota taryfy ${out[s]}`);
  }
  return out;
}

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
let V4 = false;   // ustawiane raz, przed scenariuszami

const bledy = [];
let asercje = 0;
function rowne(opis, jest, ma) {
  asercje++;
  if (JSON.stringify(jest) !== JSON.stringify(ma)) bledy.push(`${opis}: jest ${JSON.stringify(jest)}, ma być ${JSON.stringify(ma)}`);
}

async function stan(p) {
  return p.evaluate(() => {
    const $ = (id) => document.getElementById(id);
    const f = $('lead').elements;
    const cta = $('cta-oferta');
    return {
      taryfa: $('taryfa-blok').hidden ? null : $('taryfa').textContent.replace(/\u00a0/g, ' '),   // nazwa z twardymi spacjami (tw) – porównanie jak spacja
      powod: $('taryfa-powod').hidden || $('taryfa-blok').hidden ? null : $('taryfa-powod').textContent,
      podp: $('zab-podpowiedz').hidden ? '' : $('zab-podpowiedz').textContent, adres: location.search, status: $('calc-status').textContent,
      cena: $('cena').textContent, dop: $('cena-dop').textContent,
      opis: $('cena-opis').hidden ? null : $('cena-opis').textContent,
      cta: cta.textContent, ctaDis: cta.getAttribute('aria-disabled') === 'true',
      kafelki: Object.fromEntries([...document.querySelectorAll('[id^="kw-"]')].map((x) => [x.id.slice(3), x.textContent])),
      nota: $('suma-nota').textContent,
      ankietaBrak: $('ankieta-brak').hidden ? null : $('ankieta-brak').textContent,
      ankietaInfo: !$('ankieta-info').hidden,
      calcAnkieta: !$('calc-ankieta').hidden,
      // Q11: widoczna treść noty (innerText pomija zdanie z innym powodem); ukryta nota – null
      ankietaNota: $('calc-ankieta').getClientRects().length ? $('calc-ankieta').innerText : null,
      // Q6: widoczny tekst panelu wyniku (innerText pomija elementy ukryte) i noty pod wynikiem
      wynikWidoczny: $('wynik').innerText, notaKalk: $('calc-note').innerText, stanW: $('wynik').dataset.state, peek: $('calc-peek-cena').textContent,
      rodzaje: [...document.querySelectorAll('input[name="rodzaj"]:checked')].map((i) => i.value),
      ankieta: [...document.querySelectorAll('input[name="ankieta"]:checked')].map((i) => i.value),
      ankietaTak: $('ankieta').checked,
      chips: [...document.querySelectorAll('.zab-chip')].map((c) => c.dataset.id),
      lead: { rodzaje: f.rodzaje.value, osoby: f.osoby.value, suma: f.suma.value, prawna: f.prawna.value, ankieta: f.ankieta.value, zabiegi: f.zabiegi.value },
      wynikKontakt: $('kontakt-wynik').hidden ? null : $('kontakt-wynik').textContent,
      fokus: document.activeElement && document.activeElement.id,
      // P9: bez plakietek i bez wyróżnienia wariantu
      plakietka: /najczęściej wybier|polecan|rekomend/i.test(document.getElementById('kalkulator-oc').textContent),
    };
  });
}

// wybór zabiegu w wyszukiwarce: pełna nazwa → pozycja listy podpowiedzi o tym identyfikatorze
async function wybierz(p, id) {
  await p.fill('#zab-q', ZAB[id].nazwa);
  await p.waitForSelector('#zab-opt-' + id);
  await p.click('#zab-opt-' + id);
}
const usun = (p, id) => p.click(`.zab-chip[data-id="${id}"] .zab-chip-x`);

async function przypadek(b, c, tak = false) {
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
  const errs = [];
  p.on('pageerror', (e) => errs.push(e.message));
  // błędy skryptu strony; brak zasobu (obraz, czcionka) przy kopii strony poza repozytorium – pomijany
  p.on('console', (m) => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errs.push(m.text()); });
  await p.goto(PAGE, { waitUntil: 'load' });
  // Q14 (21.12.2026): drugi przebieg z odpowiedzią „Tak” na pytanie „Prowadzisz działalność gospodarczą?” – ścieżka gabinetu bez zmian
  const id = (tak ? 'Tak/' : '') + c.id;
  if (tak) {
    await p.check('#d-tak');
    const pola = await p.evaluate(() => ['kalk-rodzaje', 'kalk-osoby', 'kalk-sumy'].every((i) => document.getElementById(i).getClientRects().length > 0));
    rowne(`${id}: po „Tak” pola gabinetu widoczne`, pola, true);
    if (!pola) { await p.close(); return; }
  }
  for (const r of c.rodzaje) await p.check('#r-' + r);
  if (c.osoby) await p.check(OSOBY_ID[c.osoby]);
  if (c.suma) await p.check('#s-' + c.suma);
  if (c.ochrona_prawna) await p.check('#prawna');
  const w = c.wyszukiwarka;
  const przezWyszukiwarke = w && w.wybrano && w.listy[0] === 'ankieta' ? w.wybrano : null;
  if (w) {
    const przed = await stan(p);
    await p.fill('#zab-q', w.fraza);
    await p.waitForSelector('#zab-lista [role="option"]');
    const opcje = await p.$$eval('#zab-lista [role="option"]', (l) => l.map((x) => x.id.replace('zab-opt-', '')));
    for (const z of w.podpowiedzi_zawieraja || []) rowne(`${id}: podpowiedzi zawierają ${z}`, opcje.includes(z), true);
    if (w.wybrano) {
      rowne(`${id}: podpowiedzi zawierają ${w.wybrano}`, opcje.includes(w.wybrano), true);
      const plak = (await p.textContent(`#zab-opt-${w.wybrano} .zab-badge`)).replace(/\u00a0/g, ' ');  // twarda spacja = spacja (runda 2: „nr\u00a01”)
      const plakMa = w.listy[0] === 'ankieta' ? null : w.listy.length > 1 ? 'Listy nr 1 i 2' : 'Lista nr ' + w.listy[0].slice(-1);
      if (plakMa) rowne(`${id}: plakietka podpowiedzi`, plak, plakMa);
      else rowne(`${id}: plakietka podpowiedzi (ankieta, pozycja)`, /^Ankieta, poz\. [a-h]\)$/.test(plak), true);
      await p.click('#zab-opt-' + w.wybrano);
      const po = await stan(p);
      if (!przezWyszukiwarke) {
        // P2: wybór zabiegu z listy nie zmienia rodzajów; składkę zmienia od razu tylko zabieg z innej listy (D50) – na taryfę pełną
        rowne(`${id}: wyszukiwarka nie zmienia rodzajów`, po.rodzaje, przed.rodzaje);
        rowne(`${id}: wybór zmienia składkę tylko przy zabiegu z innej listy`, [przed.cena, po.cena],
          [katRodzajow(c.rodzaje), katPrzypadku(c)].map((k) => zl(kwotaTaryfy(k, c.suma, c.osoby, c.ochrona_prawna))));
        rowne(`${id}: chip wybranego zabiegu`, po.chips, [w.wybrano]);
      } else {
        rowne(`${id}: wybór pozycji a–h zaznacza „Wykonuję…”`, po.ankietaTak, true);
        rowne(`${id}: wybór pozycji a–h zaznacza tę pozycję`, po.ankieta, [przezWyszukiwarke]);
        rowne(`${id}: pozycja a–h bez chipa`, po.chips, []);
      }
    }
  }
  if (c.zabiegi) {
    for (const z of [...c.zabiegi, ...(c.zabiegi_usuniete || [])]) await wybierz(p, z);
    const zk = await stan(p);
    rowne(`${id}: zabiegi nie zmieniają rodzajów, chipy w kolejności wyboru`, [[...zk.rodzaje].sort(), zk.chips], [[...c.rodzaje].sort(), [...c.zabiegi, ...(c.zabiegi_usuniete || [])]]);
    if (c.zabiegi_usuniete) rowne(`${id}: przed usunięciem – taryfa pełna`, zk.taryfa, NAZWA_KAT.pelny);
    for (const z of c.zabiegi_usuniete || []) await usun(p, z);
  }
  if (c.ankieta_zaznaczona && !przezWyszukiwarke) {
    await p.check('#ankieta');
    for (const n of c.zabiegi_ankieta) {
      if (!ANKIETA_ID[n]) throw new Error(`${id}: nazwa spoza ankiety a–h: ${n}`);
      await p.check('#' + ANKIETA_ID[n]);
    }
  }
  await p.waitForTimeout(50);
  const s = await stan(p);
  const o = c.oczekiwane;
  const kat = katPrzypadku(c);
  // bieżący krok 1 (pytanie o działalność): bez odpowiedzi i bez pól gabinetu – brak dotyczy pytania (Q14, poprawka po weryfikacji)
  const pytanie = !tak && o.stan === 'brak' && !c.rodzaje.length && !c.osoby && !c.suma;
  // „Wykonuję…” bez pozycji a–h (D4): bez kwoty (Q6), przycisk nieaktywny – jak walidacja wniosku w CRM
  const przycisk = o.przycisk_portalu ? [o.przycisk_portalu.tekst, o.przycisk_portalu.nieaktywny] : null;
  rowne(`${id}: kafelki sum`, s.kafelki, Object.fromEntries(Object.entries(kafelkiOczekiwane(c)).map(([k, v]) => [String(k), v])));
  // zdanie pod kafelkami: przy więcej niż 8 osobach (z rodzajem działalności) – zdanie z noty wyniku: składkę ustala ERGO Hestia na podstawie
  // ankiety (00, Q11 – decyzja zleceniodawcy z 22.12.2026; dawniej „… Doradca przygotuje wycenę …”)
  rowne(`${id}: zdanie pod kafelkami`, sp(s.nota), c.ankieta_zaznaczona
    ? 'Przy zabiegach wymagających ankiety składkę ustala indywidualnie ubezpieczyciel.'
    : kat && c.osoby === '9+'
      ? NOTY.osoby
      : 'Składki według taryfy programu' + (c.ochrona_prawna ? ', z ochroną prawną' : '') + '.');
  rowne(`${id}: komunikat przy pozycjach a–h`, s.ankietaBrak, o.komunikat_ankiety || null);
  rowne(`${id}: dokumenty przy pozycjach a–h`, s.ankietaInfo, c.ankieta_zaznaczona && c.zabiegi_ankieta.length > 0);
  rowne(`${id}: bez plakietek przy wariantach`, s.plakietka, false);
  // D50: przyczyna taryfy pełnej przy wyniku – według reguły powodMa, gdy taryfa jest widoczna; nigdy przy więcej niż 8 osobach
  rowne(`${id}: przyczyna przy wyniku (#taryfa-powod)`, s.powod === null ? null : sp(s.powod), s.taryfa ? powodMa(c.rodzaje, wybrane(c), c.osoby) : null);
  rowne(`${id}: zabiegi w adresie`, new URLSearchParams(s.adres).getAll('zabieg'), wybrane(c));
  if (c.odstepstwo_D50) {
    const od = c.odstepstwo_D50;
    rowne(`${id}: odstępstwo D50 – kwota portalu, nie CRM`, [s.cena === zl(od.kwota_portalu), s.cena === zl(od.kwota_crm), s.taryfa === od.nazwa_crm],
      [true, false, false]);
  }
  if (c.odstepstwo_D45) {
    // D45: strona liczy według decyzji zleceniodawcy, nie według obecnej reguły CRM (kategoriaZRodzajow)
    const od = c.odstepstwo_D45;
    rowne(`${id}: odstępstwo D45 – kwota portalu, nie CRM`, [s.cena === zl(od.kwota_portalu), s.cena === zl(od.kwota_crm), s.taryfa === od.nazwa_crm],
      [true, false, false]);
  }
  if (o.portal_bez_kwoty) {
    rowne(`${id}: Q6 – „Wykonuję…” bez pozycji a–h: pole wyniku bez kwoty`, [s.cena, s.dop, s.opis, s.taryfa, s.stanW], [o.portal_bez_kwoty, '', null, null, 'empty']);
    rowne(`${id}: przycisk`, [sp(s.cta), s.ctaDis], przycisk);
    rowne(`${id}: Q6 – panel wyniku i pasek ceny bez kwoty i bez „stałej”`, [s.wynikWidoczny, s.peek].map((x) => [/\d[\s\u00a0]*(?:tys\.[\s\u00a0]*)?zł/i.test(x), /stał/i.test(x)]), [[false, false], [false, false]]);
    rowne(`${id}: Q6 – nota bez zdań o taryfie`, sp(s.notaKalk), 'Zakres i wyłączenia określają warunki ubezpieczenia programu.');
  } else if (o.stan === 'kwota') {
    rowne(`${id}: taryfa`, s.taryfa, o.nazwa);
    rowne(`${id}: kwota (tekst z twardymi spacjami)`, s.cena, o.tekst);
    rowne(`${id}: kwota = taryfa z fixture`, s.cena, zl(kwotaTaryfy(o.kategoria, c.suma, c.osoby, c.ochrona_prawna)));
    rowne(`${id}: „rocznie”`, s.dop, 'rocznie');
    rowne(`${id}: opis wyliczenia`, sp(s.opis), sp(o.opis));
    rowne(`${id}: przycisk`, [sp(s.cta), s.ctaDis], przycisk || ['Poproś o polisę', false]);
    rowne(`${id}: bez noty o ankiecie w panelu`, s.calcAnkieta, false);
  } else if (o.stan === 'indywidualna') {
    const ank = c.zabiegi_ankieta.length > 0;   // powód: pozycje a–h (pierwszeństwo) albo więcej niż 8 osób
    rowne(`${id}: taryfa`, s.taryfa, ank ? null : (kat ? NAZWA_KAT[kat] : null));
    rowne(`${id}: cena`, s.cena, 'Składka do indywidualnej wyceny');
    rowne(`${id}: opis (powód)`, sp(s.opis), o.powod.charAt(0).toUpperCase() + o.powod.slice(1) + '. Doradca skontaktuje się z Tobą.');
    rowne(`${id}: przycisk`, [sp(s.cta), s.ctaDis], przycisk || ['Poproś o wycenę indywidualną', false]);
    // Q11: nota przy każdej wycenie indywidualnej gabinetu, z tekstem pasującym do powodu
    rowne(`${id}: nota o ankiecie w panelu`, [s.calcAnkieta, sp(s.ankietaNota)], [true, NOTY[ank ? 'ankieta' : 'osoby'] + ' ' + NOTA_LINK]);
    // Q6: wycena indywidualna – w widocznym wyniku i notach żadnej kwoty ani „stałej” składki / taryfy
    rowne(`${id}: Q6 – panel wyniku bez kwoty i bez „stałej”`, [/\d[\s\u00a0]*(?:tys\.[\s\u00a0]*)?zł/i.test(s.wynikWidoczny), /stał/i.test(s.wynikWidoczny)], [false, false]);
    rowne(`${id}: Q6 – nota bez zdań o taryfie`, sp(s.notaKalk), 'Zakres i wyłączenia określają warunki ubezpieczenia programu.');
  } else {
    rowne(`${id}: komunikat braku`, s.cena, pytanie ? TX.brak : o.komunikat);
    if (pytanie) rowne(`${id}: przycisk – pierwsze pytanie`, s.cta, TX.brak_cta);
    rowne(`${id}: bez opisu`, s.opis, null);
    rowne(`${id}: przycisk nieaktywny`, s.ctaDis, true);
    rowne(`${id}: taryfa`, s.taryfa, kat ? NAZWA_KAT[kat] : null);
  }
  if (o.stan !== 'indywidualna' && !o.portal_bez_kwoty) {
    rowne(`${id}: Q6 – nota: składka stała tylko z warunkiem (do 8 osób, bez ankiety), bez zdania o wariancie`,
      [sp(s.notaKalk).includes(sp(TX.stala)), sp(s.notaKalk).includes(sp(TX.stala_bez_dz))], [true, false]);
  }
  // przycisk → formularz kontaktu (albo fokus na brakującym polu)
  await p.click('#cta-oferta', { force: true });  // aria-disabled: Playwright bez force czeka na „enabled”
  await p.waitForTimeout(50);
  const l = await stan(p);
  if (o.stan === 'brak' || o.przycisk_portalu) {
    rowne(`${id}: nieaktywny przycisk nie wypełnia formularza`, [l.lead, l.wynikKontakt], [{ rodzaje: '', osoby: '', suma: '', prawna: '', ankieta: '', zabiegi: '' }, null]);
    const pole = o.przycisk_portalu ? o.przycisk_portalu.fokus : pytanie ? 'd-tak' : !kat ? 'r-' + T.rodzaje_gabinetu[0].klucz : !c.osoby ? 'o-1-5' : 's-' + T.sumy[0];
    rowne(`${id}: fokus na brakującym polu`, l.fokus, pole);
  } else {
    const ank = c.ankieta_zaznaczona ? c.zabiegi_ankieta.map((n) => ANKIETA_ID[n]) : [];
    const ankStrony = [...document_order(ank)];
    rowne(`${id}: pola #lead`, l.lead, {
      rodzaje: T.rodzaje_gabinetu.map((r) => r.klucz).filter((k) => c.rodzaje.includes(k)).join(','),
      osoby: c.osoby || '', suma: c.suma ? String(c.suma) : '', prawna: c.ochrona_prawna ? '1' : '0',
      ankieta: ankStrony.join(','), zabiegi: wybrane(c).join(','),
    });
    const zd = sp(l.wynikKontakt);
    if (o.stan === 'kwota') rowne(`${id}: zdanie #kontakt-wynik z kwotą`, zd.includes(sp(o.tekst) + ' rocznie') && zd.includes(o.nazwa), true);
    const zInnej = o.stan === 'kwota' && katRodzajow(c.rodzaje) !== 'pelny' && zInnejListy(c.rodzaje, wybrane(c)).length > 0;
    rowne(`${id}: zdanie #kontakt-wynik – taryfa pełna przez zabieg z innej listy tylko przy kwocie`,
      [/Taryfa pełna, bo (?:co najmniej jednego )?wybranego zabiegu nie ma na liście dla zaznaczon(?:ego rodzaju|ych rodzajów) działalności\./.test(zd), zd.includes('Taryfa pełna')], [zInnej, zInnej]);
    if (o.stan !== 'kwota') rowne(`${id}: zdanie #kontakt-wynik z powodem`, zd.startsWith('Wynik kalkulatora: składka do indywidualnej wyceny – ' + o.powod + '.'), true);
    // Q11: przy samym powodzie „więcej niż 8 osób” zdanie przy formularzu mówi o ankiecie (przy a–h wymienia pozycje)
    rowne(`${id}: zdanie #kontakt-wynik – ankieta przy więcej niż 8 osobach`, zd.includes('Składkę ustala ERGO Hestia na podstawie ankiety.'), o.stan === 'indywidualna' && !c.zabiegi_ankieta.length);
  }
  rowne(`${id}: błędy JS`, errs, []);
  await p.close();
}
// kolejność pozycji a–h jak na stronie (a, b, …) – id z mapy w zabiegi-oc-beauty.json
const KOLEJNOSC_A_H = Z.zabiegi.flatMap((z) => z.pozycje.filter((p) => p.lista === 'ankieta').map((p) => [p.nr, z.id]))
  .sort((a, b) => a[0].localeCompare(b[0])).map((x) => x[1]);
function document_order(ids) { return KOLEJNOSC_A_H.filter((i) => ids.includes(i)); }

const DLA_KOGO = [  // decyzja zleceniodawcy 14.11.2026; trycholog i masażysta – uwagi zleceniodawcy 16.11.2026 (00 D46 e)
  ['Kosmetolog', 'kosmetologiczny'], ['Fryzjer i barber', 'fryzjerski'], ['Podolog', 'podologiczny'],
  ['Linergistka', 'kosmetologiczny'], ['Stylistka paznokci', 'kosmetyczny'], ['Tatuażysta', 'tatuaz'],
  ['Trycholog', 'kosmetyczny'], ['Masażysta', 'masaz'],
];
async function dlaKogo(b) {
  for (const [zawod, rodzaj] of DLA_KOGO) {
    const p = await b.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
    await p.goto(PAGE, { waitUntil: 'load' });
    await p.click(`.pro[data-rodzaj] >> text="${zawod}"`);
    await p.check('#o-1-5'); await p.check('#s-200000');
    const s = await stan(p);
    const kat = KAT_RODZAJOW.get(rodzaj);
    rowne(`Dla kogo – ${zawod}: zaznaczony rodzaj`, s.rodzaje, [rodzaj]);
    rowne(`Dla kogo – ${zawod}: podpis kafelka`, sp(await p.textContent(`.pro[data-rodzaj] >> text="${zawod}" >> xpath=ancestor::a//small`)),
      'Rodzaj: ' + T.rodzaje_gabinetu.find((r) => r.klucz === rodzaj).nazwa);
    rowne(`Dla kogo – ${zawod}: taryfa i kwota`, [s.taryfa, s.cena], [NAZWA_KAT[kat], zl(kwotaTaryfy(kat, 200000, '1-5', false))]);
    await p.close();
  }
  // dwa profile: rodzaje się sumują (kosmetolog + fryzjer → gabinet kosmetologiczny + salon fryzjerski)
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
  await p.goto(PAGE, { waitUntil: 'load' });
  await p.click('.pro[data-rodzaj] >> text="Kosmetolog"');
  await p.click('.pro[data-rodzaj] >> text="Fryzjer i barber"');
  await p.check('#o-1-5'); await p.check('#s-200000');
  const s = await stan(p);
  const kat = KAT_RODZAJOW.get(['fryzjerski', 'kosmetologiczny'].join(','));
  rowne('Dla kogo – dwa profile: rodzaje się sumują', s.rodzaje, ['fryzjerski', 'kosmetologiczny']);
  rowne('Dla kogo – dwa profile: taryfa i kwota', [s.taryfa, s.cena], [NAZWA_KAT[kat], zl(kwotaTaryfy(kat, 200000, '1-5', false))]);
  rowne('Dla kogo – liczba profili z rodzajem', await p.locator('.pro[data-rodzaj]').count(), DLA_KOGO.length);
  await p.close();
  // D45 (decyzja zleceniodawcy 16.11.2026): kosmetolog + stylistka paznokci = gabinet kosmetologiczny + gabinet kosmetyczny → pełna
  // taryfa; oczekiwania wpisane wprost (nie z fixture), żeby test pilnował samej decyzji
  const q = await b.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
  await q.goto(PAGE, { waitUntil: 'load' });
  await q.click('.pro[data-rodzaj] >> text="Kosmetolog"');
  await q.click('.pro[data-rodzaj] >> text="Stylistka paznokci"');
  await q.check('#o-1-5'); await q.check('#s-200000');
  const d = await stan(q);
  rowne('D45 – kosmetolog + stylistka paznokci: rodzaje, taryfa i kwota', [d.rodzaje, d.taryfa, d.cena],
    [['kosmetyczny', 'kosmetologiczny'], NAZWA_KAT.pelny, `980,00${NB}zł`]);
  rowne('D45 – kafelki sum: pełna taryfa', d.kafelki, { 100000: `850,00${NB}zł rocznie`, 200000: `980,00${NB}zł rocznie`, 300000: `1${NB}250,00${NB}zł rocznie` });
  await q.close();
  // trycholog i masażysta (uwagi zleceniodawcy 16.11.2026, 00 D46 e): rodzaje z listy nr 1 → podstawowa taryfa, każdy osobno i razem;
  // oczekiwania wpisane wprost (nie z fixture)
  for (const profile of [['Trycholog'], ['Masażysta'], ['Trycholog', 'Masażysta']]) {
    const r = await b.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
    await r.goto(PAGE, { waitUntil: 'load' });
    for (const z of profile) await r.click(`.pro[data-rodzaj] >> text="${z}"`);
    await r.check('#o-1-5'); await r.check('#s-200000');
    const t = await stan(r);
    const oczek = { Trycholog: 'kosmetyczny', 'Masażysta': 'masaz' };
    rowne(`Dla kogo – ${profile.join(' + ')}: rodzaje, podstawowa taryfa i kwota`, [t.rodzaje, t.taryfa, t.cena],
      [profile.map((z) => oczek[z]).sort(), NAZWA_KAT.kosmetyczny_fryzjerski, `500,00${NB}zł`]);
    rowne(`Dla kogo – ${profile.join(' + ')}: kafelki sum`, t.kafelki, { 100000: `400,00${NB}zł rocznie`, 200000: `500,00${NB}zł rocznie`, 300000: `650,00${NB}zł rocznie` });
    await r.close();
  }
}

// D50: zabieg z innej listy → składka z kolumny 3; oczekiwania wpisane wprost (wyniki zapowiedziane zleceniodawcy)
async function zabiegZInnejListy(b) {
  const KW = { p: `980,00${NB}zł`, k: `500,00${NB}zł`, l: `790,00${NB}zł` };
  const PELNE = { 100000: `850,00${NB}zł rocznie`, 200000: `980,00${NB}zł rocznie`, 300000: `1${NB}250,00${NB}zł rocznie` };
  for (const szer of [1280, 390]) {
    const p = await b.newPage({ viewport: { width: szer, height: 900 }, reducedMotion: 'reduce' });
    const errs = [], t = `D50 (${szer} px)`;
    p.on('pageerror', (e) => errs.push(e.message));
    await p.goto(PAGE, { waitUntil: 'load' });
    await p.check('#d-tak'); await p.check('#r-kosmetyczny'); await p.check('#o-1-5'); await p.check('#s-200000');
    await p.waitForTimeout(700);
    const s0 = await stan(p);
    rowne(`${t}: przed wyborem – 500 zł, bez przyczyny`, [s0.cena, s0.peek, s0.powod, s0.podp], [KW.k, KW.k, null, '']);
    // komunikaty #calc-status: zmiany treści od wyboru zabiegu (jedno ogłoszenie na wybór)
    await p.evaluate(() => { window.__st = []; new MutationObserver(() => { const x = document.getElementById('calc-status').textContent; if (x) window.__st.push(x); }).observe(document.getElementById('calc-status'), { childList: true, characterData: true, subtree: true }); });
    await wybierz(p, 'g2-16');
    const s1 = await stan(p);
    rowne(`${t}: wybór zabiegu z listy nr 2 – kwota, pasek ceny, kafelki i taryfa od razu z kolumny 3, rodzaje bez zmian`, [s1.cena, s1.peek, s1.kafelki, s1.taryfa, s1.rodzaje],
      [KW.p, KW.p, PELNE, NAZWA_KAT.pelny, ['kosmetyczny']]);
    rowne(`${t}: przyczyna przy kwocie`, sp(s1.powod), 'Taryfa pełna, bo wybrany zabieg jest z innej listy: Mezoterapia igłowa (lista nr 2).');
    rowne(`${t}: podpowiedź – co zaznaczyć i tańsza taryfa`, [/zaznacz rodzaj z tej listy \(gabinet kosmetologiczny lub salon tatuażu\) i odznacz gabinet kosmetyczny –/.test(sp(s1.podp)), sp(s1.podp).includes(`„${NAZWA_KAT.kosmetologiczny}”`)], [true, true]);
    await p.waitForTimeout(900);
    rowne(`${t}: jeden komunikat dla czytnika ekranu – z nową kwotą, bez powtórzenia przyczyny`, [...new Set((await p.evaluate(() => window.__st)).map(sp))], ['Mezoterapia igłowa – lista nr 2. Składka roczna: 980,00 zł.']);
    rowne(`${t}: przyczyna przy kwocie nie jest drugim regionem aria-live`, await p.evaluate(() => { const x = document.getElementById('taryfa-powod').closest('[aria-live], [role="status"], [role="alert"]'); return x ? x.id : null; }), null);
    rowne(`${t}: bez przewijania w poziomie`, await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
    // link do wyceny: ten sam wynik na nowej stronie i po odświeżeniu
    const link = await p.evaluate(() => location.href);
    rowne(`${t}: adres niesie zabieg`, new URLSearchParams(s1.adres).getAll('zabieg'), ['g2-16']);
    const q = await b.newPage({ viewport: { width: szer, height: 900 }, reducedMotion: 'reduce' });
    q.on('pageerror', (e) => errs.push(e.message));
    for (const krok of ['otwarty link', 'odświeżenie']) {
      if (krok === 'otwarty link') await q.goto(link, { waitUntil: 'load' }); else await q.reload({ waitUntil: 'load' });
      await q.waitForTimeout(100);
      const l = await stan(q);
      rowne(`${t}: ${krok} – ta sama kwota, przyczyna, chip, podpowiedź i adres`, [l.cena, l.peek, l.kafelki, l.powod, l.chips, l.podp, l.adres, l.rodzaje],
        [s1.cena, s1.peek, s1.kafelki, s1.powod, s1.chips, s1.podp, s1.adres, s1.rodzaje]);
    }
    await q.close();
    // usunięcie przywraca poprzednią kwotę
    await usun(p, 'g2-16');
    await p.waitForTimeout(700);   // komunikat #calc-status – po chwili od ostatniej zmiany
    const s2 = await stan(p);
    rowne(`${t}: usunięcie zabiegu – znowu 500 zł, bez przyczyny i podpowiedzi, adres bez zabiegu`, [s2.cena, s2.peek, s2.kafelki, s2.taryfa, s2.powod, s2.podp, s2.adres], [s0.cena, s0.peek, s0.kafelki, s0.taryfa, null, '', s0.adres]);
    rowne(`${t}: komunikat po usunięciu – taryfa i kwota`, sp(s2.status), 'Usunięto z wybranych: Mezoterapia igłowa. Taryfa: Gabinety kosmetyczne i fryzjerskie. Składka roczna: 500,00 zł.');
    // wskazówka z podpowiedzi: rodzaj z listy nr 2 zamiast nr 1 → 790 zł
    await wybierz(p, 'g2-16');
    await p.check('#r-kosmetologiczny');
    const s3 = await stan(p);
    // rodzaj dopisany bez odznaczenia: kwota bez zmian, przyczyna przy niej i czynność z nazwą rodzaju w podpowiedzi (poprawka po weryfikacji)
    rowne(`${t}: + gabinet kosmetologiczny – taryfa pełna z rodzajów (D45), przyczyna z rodzajów i „odznacz” w podpowiedzi`, [s3.cena, sp(s3.powod), sp(s3.podp).includes('odznacz gabinet kosmetyczny –')],
      [KW.p, 'Taryfa pełna, bo zaznaczone rodzaje działalności są z list nr 1 i 2.', true]);
    await p.uncheck('#r-kosmetyczny');
    const s4 = await stan(p);
    rowne(`${t}: po wykonaniu wskazówki – 790 zł z taryfy listy nr 2`, [s4.cena, s4.taryfa, s4.powod], [KW.l, NAZWA_KAT.kosmetologiczny, null]);
    // więcej niż 8 osób: wycena indywidualna ma pierwszeństwo – bez przyczyny taryfy pełnej i bez składki z taryfy w podpowiedzi
    await p.check('#r-kosmetyczny'); await p.uncheck('#r-kosmetologiczny'); await p.check('#o-9-plus');
    const s49 = await stan(p);
    rowne(`${t}: więcej niż 8 osób – bez przyczyny i bez taryfy w podpowiedzi`, [s49.cena, s49.powod, /taryf|składka (?:jest|będzie)/.test(s49.podp), sp(s49.podp).endsWith('Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia na podstawie ankiety.')],
      ['Składka do indywidualnej wyceny', null, false, true]);
    await p.check('#o-1-5'); await p.check('#r-kosmetologiczny'); await p.uncheck('#r-kosmetyczny');
    // gabinet kosmetologiczny + zabieg tylko z listy nr 1 → 980 zł; dwa i trzy zabiegi z innych list – zwięzła przyczyna
    await usun(p, 'g2-16'); await wybierz(p, 'g1-05');
    const s5 = await stan(p);
    rowne(`${t}: gabinet kosmetologiczny + zabieg tylko z listy nr 1 – 980 zł`, [s5.cena, sp(s5.powod)], [KW.p, powodMa(['kosmetologiczny'], ['g1-05'])]);
    await p.waitForTimeout(700);
    await wybierz(p, 'g3-22'); await p.waitForTimeout(700);
    const s6 = await stan(p);
    rowne(`${t}: dwa zabiegi z innych list`, [s6.cena, sp(s6.powod), sp(s6.status)], [KW.p, powodMa(['kosmetologiczny'], ['g1-05', 'g3-22']), 'Ozonoterapia – lista nr 3. Składka bez zmian.']);
    await wybierz(p, 'g1-25');
    const s7 = await stan(p);
    rowne(`${t}: trzy zabiegi z innych list – liczba i pierwszy z nich`, [s7.cena, sp(s7.powod)], [KW.p, powodMa(['kosmetologiczny'], ['g1-05', 'g3-22', 'g1-25'])]);
    // zabieg na obu listach nie podnosi składki
    for (const z of ['g1-05', 'g3-22', 'g1-25']) await usun(p, z);
    await p.waitForTimeout(700);
    await wybierz(p, 'g1-17'); await p.waitForTimeout(700);
    const s8 = await stan(p);
    rowne(`${t}: zabieg z list nr 1 i 2 – 790 zł, bez przyczyny`, [s8.cena, s8.powod, sp(s8.status)], [KW.l, null, 'Manicure – listy nr 1 i 2. Składka bez zmian.']);
    // odznaczenie wszystkich rodzajów – brak wyniku; zabieg zostaje w adresie
    await p.uncheck('#r-kosmetologiczny');
    const s9 = await stan(p);
    rowne(`${t}: bez rodzaju działalności – brak wyniku`, [s9.cena, s9.taryfa, s9.powod, s9.stanW, new URLSearchParams(s9.adres).getAll('zabieg')], [T.komunikaty_brakow.rodzaje, null, null, 'empty', ['g1-17']]);
    rowne(`${t}: błędy JS`, errs, []);
    await p.close();
  }
  // adres: dawny link bez parametru, nieznane / powtórzone / spoza list identyfikatory, kilka zabiegów, wycena indywidualna
  const BAZA = '?dzialalnosc=tak&rodzaj=kosmetyczny&osoby=1-5&suma=200000';
  for (const [opis, adres, cena, chipy] of [
    ['dawny link bez zabiegów', BAZA, KW.k, []],
    ['nieznany identyfikator', BAZA + '&zabieg=g9-99&zabieg=%3Cb%3E&zabieg=', KW.k, []],
    ['pozycja a–h w parametrze zabieg', BAZA + '&zabieg=g4-02', KW.k, []],
    ['powtórzony identyfikator', BAZA + '&zabieg=g2-16&zabieg=g2-16', KW.p, ['g2-16']],
    ['zabieg z obu list', BAZA + '&zabieg=g1-17', KW.k, ['g1-17']],
    ['kilka zabiegów – kolejność z adresu', BAZA + '&zabieg=g1-17&zabieg=g9-99&zabieg=g3-22&zabieg=g2-16', KW.p, ['g1-17', 'g3-22', 'g2-16']],
  ]) {
    const p = await b.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
    const errs = [];
    p.on('pageerror', (e) => errs.push(e.message));
    await p.goto(PAGE + adres, { waitUntil: 'load' });
    await p.waitForTimeout(100);
    const l = await stan(p);
    rowne(`D50, link – ${opis}`, [l.cena, l.chips, l.powod === null ? null : sp(l.powod), errs], [cena, chipy, powodMa(['kosmetyczny'], chipy), []]);
    // po pierwszej zmianie w kalkulatorze adres ma tylko rozpoznane zabiegi, bez powtórzeń
    await p.check('#s-300000');
    rowne(`D50, link – ${opis}: adres po zmianie`, new URLSearchParams((await stan(p)).adres).getAll('zabieg'), chipy);
    await p.close();
  }
  // lead: przycisk przy taryfie pełnej z powodu zabiegu; dopisanie i usunięcie zabiegu po przycisku zmienia zdanie i kwotę
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
  await p.goto(PAGE + BAZA, { waitUntil: 'load' });
  await wybierz(p, 'g2-16');
  await p.click('#cta-oferta'); await p.waitForTimeout(50);
  let l = await stan(p);
  rowne('D50, lead: pola i zdanie z taryfą pełną, kwotą i powodem', [l.lead, sp(l.wynikKontakt).includes(NAZWA_KAT.pelny), sp(l.wynikKontakt).includes('980,00 zł rocznie'),
    sp(l.wynikKontakt).includes('Taryfa pełna, bo wybranego zabiegu nie ma na liście dla zaznaczonego rodzaju działalności.')],
  [{ rodzaje: 'kosmetyczny', osoby: '1-5', suma: '200000', prawna: '0', ankieta: '', zabiegi: 'g2-16' }, true, true, true]);
  await wybierz(p, 'g1-17'); await p.waitForTimeout(50);
  l = await stan(p);
  rowne('D50, lead: dwa wybrane, jeden z innej listy – „co najmniej jednego wybranego zabiegu”', [l.lead.zabiegi, sp(l.wynikKontakt).includes('Taryfa pełna, bo co najmniej jednego wybranego zabiegu nie ma na liście dla zaznaczonego rodzaju działalności.')], ['g2-16,g1-17', true]);
  // więcej niż 8 osób po przycisku: zdanie o wycenie indywidualnej, bez „Taryfa pełna” (poprawka po weryfikacji)
  await p.check('#o-9-plus'); await p.waitForTimeout(50);
  l = await stan(p);
  rowne('D50, lead: więcej niż 8 osób – wycena indywidualna bez zdania o taryfie pełnej', [l.lead.osoby, sp(l.wynikKontakt).startsWith('Wynik kalkulatora: składka do indywidualnej wyceny'), sp(l.wynikKontakt).includes('Taryfa pełna')], ['9+', true, false]);
  await p.check('#o-1-5'); await p.waitForTimeout(50);
  await usun(p, 'g2-16'); await p.waitForTimeout(50);
  l = await stan(p);
  rowne('D50, lead: po usunięciu zabiegu z innej listy – 500 zł, bez zdania o taryfie pełnej', [l.lead.zabiegi, sp(l.wynikKontakt).includes('500,00 zł rocznie'), sp(l.wynikKontakt).includes('Taryfa pełna')], ['g1-17', true, false]);
  await p.close();
}

async function poPrzycisku(b) {
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
  const errs = [];
  p.on('pageerror', (e) => errs.push(e.message));
  await p.goto(PAGE, { waitUntil: 'load' });
  const lead = () => p.evaluate(() => {
    const f = document.getElementById('lead').elements, w = document.getElementById('kontakt-wynik');
    const pola = ['rodzaje', 'osoby', 'suma', 'prawna', 'ankieta', 'zabiegi'];
    return { pola: Object.fromEntries(pola.map((n) => [n, f[n].value])), wyl: pola.map((n) => f[n].disabled),
      wynik: w.hidden ? null : w.textContent, produkt: w.dataset.produkt || null, temat: f.product.value };
  });
  const H = Object.entries(ANKIETA_ID).find(([, idz]) => Z.zabiegi.find((z) => z.id === idz).pozycje[0].nr === 'h');
  const powodAnk = T.powody_wyceny_indywidualnej.ankieta;
  const kat = KAT_RODZAJOW.get('kosmetologiczny');
  await p.check('#r-kosmetologiczny'); await p.check('#o-1-5'); await p.check('#s-200000');
  await p.click('#cta-oferta'); await p.waitForTimeout(50);
  let l = await lead();
  rowne('po przycisku: pola #lead', l.pola, { rodzaje: 'kosmetologiczny', osoby: '1-5', suma: '200000', prawna: '0', ankieta: '', zabiegi: '' });
  rowne('po przycisku: pola włączone, temat OC', [l.wyl.every((x) => !x), l.temat, l.produkt], [true, 'oc-beauty', 'oc-beauty']);
  rowne('po przycisku: zdanie z kwotą', sp(l.wynik).endsWith(sp(zl(kwotaTaryfy(kat, 200000, '1-5', false))) + ' rocznie.'), true);
  // zabieg z ankiety po kliknięciu przycisku → wycena indywidualna także w formularzu (pole ankieta i zdanie)
  await p.check('#ankieta'); await p.check('#' + H[1]); await p.waitForTimeout(50);
  l = await lead();
  rowne('ankieta po przycisku: pole ankieta', l.pola.ankieta, H[1]);
  rowne('ankieta po przycisku: zdanie bez brzmienia CRM (nazwa_crm tylko w leadzie do CRM)', sp(l.wynik).includes(H[0]), false);
  // Q5 a: zdanie #kontakt-wynik (tylko do wyświetlenia) – litera i brzmienie Aneksu nr 5, nie brzmienie CRM; do CRM idzie id (serwer → nazwa_crm)
  rowne('ankieta po przycisku: zdanie z „h) Toksyna botulinowa” (Aneks nr 5)', [sp(l.wynik).startsWith('Wynik kalkulatora: składka do indywidualnej wyceny – ' + powodAnk + '.'),
    sp(l.wynik).includes('Zabiegi wymagające ankiety: ' + NAZWA_STRONY[H[1]] + '.'), NAZWA_STRONY[H[1]]], [true, true, 'h) Toksyna botulinowa']);
  await p.uncheck('#ankieta'); await p.waitForTimeout(50);
  l = await lead();
  rowne('odznaczenie ankiety: pole ankieta puste, kwota wraca', [l.pola.ankieta, sp(l.wynik).endsWith(sp(zl(kwotaTaryfy(kat, 200000, '1-5', false))) + ' rocznie.')], ['', true]);
  // suma i ochrona prawna po przycisku
  await p.check('#s-300000'); await p.check('#prawna'); await p.waitForTimeout(50);
  l = await lead();
  rowne('suma i ochrona prawna po przycisku', [l.pola.suma, l.pola.prawna, sp(l.wynik).endsWith(sp(zl(kwotaTaryfy(kat, 300000, '1-5', true))) + ' rocznie.')], ['300000', '1', true]);
  // inny temat formularza: pola się aktualizują, zdanie ukryte; powrót tematu OC – zdanie z nową kwotą
  await p.selectOption('#l-produkt', 'utrata-dochodu');
  await p.check('#s-100000'); await p.waitForTimeout(50);
  l = await lead();
  rowne('inny temat: zdanie ukryte, pola OC wyłączone, suma zaktualizowana', [l.wynik, l.wyl.every((x) => x), l.pola.suma], [null, true, '100000']);
  await p.selectOption('#l-produkt', 'oc-beauty'); await p.waitForTimeout(50);
  l = await lead();
  rowne('powrót tematu OC: zdanie z kwotą przy sumie 100 000 zł, pola włączone', [sp(l.wynik).endsWith(sp(zl(kwotaTaryfy(kat, 100000, '1-5', true))) + ' rocznie.'), l.wyl.every((x) => !x)], [true, true]);
  // chip w wyszukiwarce: dodanie i usunięcie odświeżają pole zabiegi
  await p.fill('#zab-q', 'mezoterapia ig'); await p.waitForSelector('#zab-opt-g2-16');
  await p.click('#zab-opt-g2-16'); await p.waitForTimeout(50);
  l = await lead();
  rowne('chip po przycisku: pole zabiegi i zdanie', [l.pola.zabiegi, sp(l.wynik).includes('Wybrane zabiegi: Mezoterapia igłowa')], ['g2-16', true]);
  await p.click('.zab-chip-x'); await p.waitForTimeout(50);
  l = await lead();
  rowne('usunięcie chipa po przycisku: pole zabiegi puste', [l.pola.zabiegi, sp(l.wynik).includes('Wybrane zabiegi')], ['', false]);
  // stan „brak” (odznaczony rodzaj): pola wyczyszczone i wyłączone, zdanie ukryte, bez data-produkt
  await p.uncheck('#r-kosmetologiczny'); await p.waitForTimeout(50);
  l = await lead();
  rowne('stan „brak” po przycisku: formularz bez wyniku kalkulatora', l,
    { pola: { rodzaje: '', osoby: '', suma: '', prawna: '', ankieta: '', zabiegi: '' }, wyl: [true, true, true, true, true, true], wynik: null, produkt: null, temat: 'oc-beauty' });
  // powrót z „brak” do kwoty: powiązanie z kalkulatorem trwa (data-powiazany) – pola i zdanie wracają z nowym wynikiem
  await p.check('#r-kosmetologiczny'); await p.waitForTimeout(50);
  l = await lead();
  rowne('po stanie „brak” formularz wraca do wyniku kalkulatora', [l.pola, l.wyl.every((x) => !x), l.produkt, sp(l.wynik).endsWith(sp(zl(kwotaTaryfy(kat, 100000, '1-5', true))) + ' rocznie.')],
    [{ rodzaje: 'kosmetologiczny', osoby: '1-5', suma: '100000', prawna: '1', ankieta: '', zabiegi: '' }, true, 'oc-beauty', true]);
  // weryfikacja, runda 2: przycisk → odznaczenie jedynego rodzaju → zaznaczenie innego → lead z nowym wynikiem
  await p.uncheck('#r-kosmetologiczny'); await p.check('#r-fryzjerski'); await p.waitForTimeout(50);
  l = await lead();
  const katF = KAT_RODZAJOW.get('fryzjerski');
  rowne('zmiana jedynego rodzaju po przycisku: lead z nowym wynikiem', [l.pola.rodzaje, l.wyl.every((x) => !x), l.produkt, sp(l.wynik).endsWith(sp(zl(kwotaTaryfy(katF, 100000, '1-5', true))) + ' rocznie.')],
    ['fryzjerski', true, 'oc-beauty', true]);
  // „Wykonuję…” bez pozycji a–h po przycisku: przycisk nieaktywny, lead bez wyniku; pozycja a–h – wycena indywidualna w leadzie
  // (pozycja h) jest jeszcze zaznaczona z wcześniejszego kroku – odznaczenie jej zostawia „Wykonuję…” bez pozycji)
  await p.check('#ankieta'); await p.uncheck('#' + H[1]); await p.waitForTimeout(50);
  l = await lead();
  const ctaAnk = await p.evaluate(() => { const c = document.getElementById('cta-oferta'); return [c.textContent, c.getAttribute('aria-disabled')]; });
  rowne('„Wykonuję…” bez pozycji po przycisku: przycisk nieaktywny, lead bez wyniku', [ctaAnk, l.pola, l.wynik, l.produkt],
    [['Najpierw zaznacz zabiegi wymagające ankiety', 'true'], { rodzaje: '', osoby: '', suma: '', prawna: '', ankieta: '', zabiegi: '' }, null, null]);
  // Q6: bez kwoty w polu wyniku, przy sumach, na pasku ceny i w komunikacie dla czytnika (poprawka po weryfikacji)
  await p.waitForTimeout(600);
  const bezK = await p.evaluate(() => ['cena', 'calc-peek-cena', 'calc-status', 'kw-100000', 'suma-nota'].map((i) => document.getElementById(i).textContent));
  rowne('„Wykonuję…” bez pozycji: bez kwoty (wynik, pasek ceny, komunikat, sumy)', bezK, ['Zaznacz zabiegi wymagające ankiety.', 'Zaznacz zabiegi wymagające ankiety.',
    'Zaznacz zabiegi wymagające ankiety (albo odznacz tę pozycję).', 'składka do wyceny', 'Przy zabiegach wymagających ankiety składkę ustala indywidualnie ubezpieczyciel.']);
  await p.click('#cta-oferta', { force: true }); await p.waitForTimeout(50);
  rowne('„Wykonuję…” bez pozycji: fokus na pozycji a)', await p.evaluate(() => document.activeElement.id), KOLEJNOSC_A_H[0]);
  await p.check('#' + KOLEJNOSC_A_H[0]); await p.waitForTimeout(50);
  l = await lead();
  rowne('pozycja a–h po przycisku: lead z wyceną indywidualną', [l.pola.ankieta, l.produkt, sp(l.wynik).startsWith('Wynik kalkulatora: składka do indywidualnej wyceny – ' + powodAnk + '.')],
    [KOLEJNOSC_A_H[0], 'oc-beauty', true]);
  await p.uncheck('#ankieta'); await p.waitForTimeout(50);
  // przycisk Tax Protect przejmuje formularz – zmiany w kalkulatorze OC go nie nadpisują; przycisk OC wraca do OC
  // Tax Protect bez wartości domyślnych od 19.12.2026 (00 D46 d – zmiana celowa): przycisk aktywny dopiero po trzech odpowiedziach
  await p.click('#tab-tax'); for (const id of ['t-r1', 't-s1', 't-d1']) await p.check('#' + id);
  await p.click('#tax-cta'); await p.waitForTimeout(50);
  await p.click('#tab-oc'); await p.check('#s-200000'); await p.waitForTimeout(50);
  l = await lead();
  rowne('po przycisku Tax Protect zmiana OC nie nadpisuje formularza', [l.produkt, l.temat, sp(l.wynik).startsWith('Wynik kalkulatora Tax Protect'), l.wyl.every((x) => x)], ['tax-protect', 'tax-protect', true, true]);
  await p.click('#cta-oferta'); await p.waitForTimeout(50);
  l = await lead();
  rowne('przycisk OC po Tax Protect: wynik OC', [l.produkt, l.temat, l.pola.suma, sp(l.wynik).endsWith(sp(zl(kwotaTaryfy(katF, 200000, '1-5', true))) + ' rocznie.')], ['oc-beauty', 'oc-beauty', '200000', true]);
  rowne('po przycisku: błędy JS', errs, []);
  await p.close();
  // temat OC bez kalkulatora (?produkt=oc-beauty): pola kalkulatora OC nie idą z formularzem (LeadInput.calc opcjonalne)
  const q = await b.newPage({ viewport: { width: 1280, height: 900 } });
  await q.goto(PAGE + '?produkt=oc-beauty#kontakt', { waitUntil: 'load' });
  const bez = await q.evaluate(() => {
    const f = document.getElementById('lead').elements;
    return { temat: f.product.value, wyl: ['rodzaje', 'osoby', 'suma', 'prawna', 'ankieta', 'zabiegi'].every((n) => f[n].disabled) };
  });
  rowne('temat OC bez kalkulatora: pola kalkulatora wyłączone', bez, { temat: 'oc-beauty', wyl: true });
  await q.close();
}

async function startowy(b) {
  for (const js of [true, false]) {
    const ctx = await b.newContext({ javaScriptEnabled: js, viewport: { width: 390, height: 844 } });
    const p = await ctx.newPage();
    await p.goto(PAGE, { waitUntil: 'load' });
    const r = await p.evaluate(() => ({
      zaznaczone: [...document.querySelectorAll('#calc input:checked')].map((i) => i.id),
      cena: document.getElementById('cena').textContent,
      kafelki: [...document.querySelectorAll('[id^="kw-"]')].map((x) => x.textContent),
      tekst: document.getElementById('kalkulator-oc').textContent,
    }));
    const tryb = js ? 'z JS' : 'bez JS';
    rowne(`stan startowy ${tryb}: żadne pole nie jest zaznaczone (P9)`, r.zaznaczone, []);
    rowne(`stan startowy ${tryb}: bez kwoty – brak odpowiedzi na pierwsze pytanie`, r.cena, TX.brak);
    rowne(`stan startowy ${tryb}: kafelki sum puste`, r.kafelki, ['', '', '']);
    rowne(`stan startowy ${tryb}: bez plakietek i słów o niepewności kwoty`, /najczęściej wybier|orientacyjn|szacunkow|do potwierdzenia/i.test(r.tekst), false);
    await ctx.close();
  }
}

// Q9: sumy pełną kwotą na stronie głównej i w hero stron OC i Tax Protect – treść i układ przy 5 szerokościach
const pelna = (n) => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, NB) + NB + 'zł';
async function sumyPelnaKwota(b) {
  const sumy = T.sumy.map(pelna), zakres = (od) => pelna(od).replace(NB + 'zł', '') + '–' + pelna(Math.max(...T.sumy));
  // strony OC i Tax Protect: przy v3 obok badanej strony, przy v4 z katalogu v3 (tam prowadzą jej odnośniki)
  const KATALOG = V4 ? 'file://' + path.join(REPO, 'docs/koncepcja/design/v3') + '/' : PAGE.replace(/[^/]*$/, '');
  // zakres sum gwarancyjnych gabinetu: v3 – druga liczba hero, v4 – karta OC w sekcji ubezpieczeń
  const ZAKRES = V4 ? { opis: 'karta OC', dd: '#oc-beauty .oc-sumy dd', nr: 0 } : { opis: 'hero', dd: '.scene--hero .figures dd', nr: 1 };
  // układ: kwoty podzielone między wiersze, treść liczb hero (v4: wierszy cennika na karcie OC) poza rzędem, sumy poza kafelkiem, przewijanie strony
  const uklad = (p) => p.evaluate(() => {
    const wiersze = (n, a, z) => { const g = document.createRange(); g.setStart(n, a); g.setEnd(n, z); return new Set([...g.getClientRects()].filter((r) => r.width > 0).map((r) => Math.round(r.top))).size; };
    const pod = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n; (n = w.nextNode());) {
      if (/^(SCRIPT|STYLE)$/.test(n.parentElement.tagName)) continue;
      const rx = /\d{1,3}(?:\u00a0\d{3})+(?:\u00a0zł)?/g;
      for (let m; (m = rx.exec(n.data));) if (wiersze(n, m.index, m.index + m[0].length) > 1) pod.push(m[0]);
    }
    const prawy = (e) => { const g = document.createRange(); g.selectNodeContents(e); return Math.max(...[...g.getClientRects()].map((r) => r.right)); };
    // .figures – liczby hero w v3 i na stronach produktów, .oc-warianty – cennik na karcie OC w v4; strona bez jednych i drugich to błąd
    const rzedy = document.querySelectorAll('.figures, #oc-beauty .oc-warianty');
    if (!rzedy.length) pod.push('brak rzędu liczb (.figures albo .oc-warianty)');
    rzedy.forEach((f) => f.querySelectorAll('dt, dd').forEach((e) => { if (prawy(e) > f.getBoundingClientRect().right + 1) pod.push('poza rzędem: ' + e.textContent); }));
    document.querySelectorAll(':is(.figures, .oc-warianty) dd[data-gen^="oc-sumy"]').forEach((e) => { if (wiersze(e.firstChild, 0, e.firstChild.length) > 1) pod.push('zakres w dwóch wierszach: ' + e.textContent); });
    document.querySelectorAll('.hero-kwota').forEach((e) => { const g = document.createRange(); g.selectNodeContents(e); if (new Set([...g.getClientRects()].map((r) => Math.round(r.bottom))).size > 1 || prawy(e) > document.documentElement.clientWidth) pod.push('kwota hero nie w jednym wierszu: ' + e.textContent); });
    document.querySelectorAll('#kalk-sumy .opt label').forEach((l) => l.querySelectorAll('.opt-suma, .opt-kwota').forEach((e) => { if (prawy(e) > l.getBoundingClientRect().right) pod.push('poza kafelkiem: ' + l.textContent); }));
    return { pod, przewijanie: document.documentElement.scrollWidth - document.documentElement.clientWidth };
  });
  for (const w of [320, 360, 390, 768, 1280]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 }, reducedMotion: 'reduce' });
    await p.goto(PAGE, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    for (const id of ['r-kosmetologiczny', 'o-6-8', 's-200000']) await p.evaluate((i) => document.getElementById(i).click(), id);
    await p.evaluate(() => { document.getElementById('taryfa-tabela').open = true; });
    const r = await p.evaluate(({ zakres, v4 }) => {
      const t = (s) => [...document.querySelectorAll(s)].map((e) => e.textContent);
      return {
        kafelki: t('#kalk-sumy .opt-suma'), naglowki: t('#taryfa-tabela thead th').slice(1), wariant: t('#taryfa-tabela .tariff-bd td')[0],
        zakres: t(zakres.dd)[zakres.nr], polisa: t('.member-card dd')[1], opis: document.getElementById('cena-opis').textContent,
        skrot: ['#kalkulator-oc', '#taryfa-tabela', '.scene--hero', '.member-card', ...(v4 ? ['#oc-beauty'] : [])].filter((s) => /tys\./.test(document.querySelector(s).textContent)),
      };
    }, { zakres: ZAKRES, v4: V4 });
    rowne(`Q9 ${w} px: kafelki sum pełną kwotą`, r.kafelki, sumy);
    rowne(`Q9 ${w} px: nagłówki tabeli taryfy pełną kwotą`, r.naglowki, sumy);
    rowne(`Q9 ${w} px: wariant bez działalności – suma pełną kwotą`, r.wariant, pelna(T.bez_dzialalnosci.suma));
    rowne(`Q9 ${w} px: ${ZAKRES.opis} – zakres sum OC gabinetu`, r.zakres, zakres(Math.min(...T.sumy)));
    rowne(`Q9 ${w} px: przykładowa polisa Strefy – suma pełną kwotą`, r.polisa, pelna(200000));
    rowne(`Q9 ${w} px: opis wyniku – suma pełną kwotą`, sp(r.opis).includes('suma 200 000 zł: 790 zł'), true);
    rowne(`Q9 ${w} px: bez skrótu „tys.” przy sumach OC`, r.skrot, []);
    rowne(`Q9 ${w} px: strona główna – kwoty w jednym wierszu, bez przewijania w poziomie`, await uklad(p), { pod: [], przewijanie: 0 });
    await p.evaluate(() => document.getElementById('cta-oferta').click());
    rowne(`Q9 ${w} px: zdanie przy formularzu – suma pełną kwotą`, sp((await stan(p)).wynikKontakt).includes('suma gwarancyjna 200 000 zł'), true);
    for (const [plik, s, ma] of [['oc-beauty.html', '.figures dd[data-gen="oc-sumy"]', zakres(T.bez_dzialalnosci.suma)], ['tax-protect.html', '.figures > div:nth-child(2) dd', '50' + NB + '000 lub 100' + NB + '000' + NB + 'zł']]) {
      await p.goto(KATALOG + plik, { waitUntil: 'load' });
      await p.evaluate(() => document.fonts.ready);
      rowne(`Q9 ${w} px: ${plik} – sumy w hero`, await p.evaluate((x) => document.querySelector(x).textContent, s), ma);
      rowne(`Q9 ${w} px: ${plik} – kwoty w jednym wierszu, bez przewijania w poziomie`, await uklad(p), { pod: [], przewijanie: 0 });
    }
    await p.close();
  }
}

// Q10 i Q11 (22.12.2026): kogo liczyć w pytaniu o osoby i ankieta przy każdej wycenie indywidualnej – treść, widoczność i powiązania
async function osobyIAnkieta(b) {
  const KWOTA = /\d[\s\u00a0]*zł/, BRAK_KWOTY = { 100000: 'składka do wyceny', 200000: 'składka do wyceny', 300000: 'składka do wyceny' };
  const uklad = (p) => p.evaluate(() => {
    // elementy z tekstem poza oknem albo poza swoim panelem; przewijanie strony
    const poza = [];
    for (const [id, panel] of [['calc-ankieta', 'wynik'], ['osoby-podpowiedz', 'kalk-osoby']]) {
      const e = document.getElementById(id), g = document.createRange(), r = document.getElementById(panel).getBoundingClientRect();
      if (!e.getClientRects().length) continue;
      g.selectNodeContents(e);
      if ([...g.getClientRects()].some((x) => x.width && (x.right > Math.min(r.right, innerWidth) + 1 || x.left < r.left - 1))) poza.push(id);
    }
    return { poza, przewijanie: document.documentElement.scrollWidth - document.documentElement.clientWidth };
  });
  for (const w of [320, 360, 390, 768, 1280]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 }, reducedMotion: 'reduce' });
    const errs = [], t = `Q10/Q11 ${w} px`;
    p.on('pageerror', (e) => errs.push(e.message));
    await p.goto(PAGE, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const klik = async (id) => { await p.evaluate((i) => document.getElementById(i).click(), id); await p.waitForTimeout(40); };
    // Q10: dopisek widoczny, jeden raz, między pytaniem a odpowiedziami, czytelny (v3: 12 px, v4: 14 px; kontrast 4,5:1) i w opisie grupy
    const d = await p.evaluate(({ tekst, minPx }) => {
      const f = document.getElementById('kalk-osoby'), e = document.getElementById('osoby-podpowiedz'), sp = (s) => s.replace(/\s+/g, ' ').trim();
      const cz = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), ile = [];
      for (let n; (n = cz.nextNode());) if (!/^(SCRIPT|STYLE)$/.test(n.parentElement.tagName) && sp(n.data).includes(tekst)) ile.push(n.parentElement.id);
      // barwa, którą widać: tła przodków nałożone od korzenia, na nich tekst – z canvas, więc niezależnie od zapisu w CSS (rgb(), rgba(), oklch())
      const plotno = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true });
      const barwa = (warstwy) => { for (const c of ['#fff', ...warstwy]) { plotno.fillStyle = c; plotno.fillRect(0, 0, 1, 1); } return [...plotno.getImageData(0, 0, 1, 1).data].slice(0, 3); };
      const lum = (c) => { const v = c.map((x) => x / 255).map((x) => (x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4)); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
      const tla = []; for (let x = e; x; x = x.parentElement) tla.unshift(getComputedStyle(x).backgroundColor);
      const [a, z] = [lum(barwa([...tla, getComputedStyle(e).color])), lum(barwa(tla))].sort((x, y) => y - x);
      const r = e.getBoundingClientRect(), l = f.querySelector('legend').getBoundingClientRect(), o = f.querySelector('.opt-grid').getBoundingClientRect();
      return { tekst: sp(e.textContent), ile, wGrupie: f.contains(e), opis: (f.getAttribute('aria-describedby') || '').split(' ').map((i) => (document.getElementById(i) ? i : 'brak: ' + i)),
        widoczny: r.width > 0 && r.height > 0, miejsce: r.top >= l.bottom - 1 && r.bottom <= o.top + 1, px: parseFloat(getComputedStyle(e).fontSize) >= minPx, kontrast: (a + 0.05) / (z + 0.05) >= 4.5 };
    }, { tekst: PODPOWIEDZ_OSOB, minPx: V4 ? 14 : 12 });
    rowne(`${t}: dopisek o osobach – treść, raz na stronie, w grupie pytania`, [d.tekst, d.ile, d.wGrupie], [PODPOWIEDZ_OSOB, ['osoby-podpowiedz'], true]);
    rowne(`${t}: dopisek widoczny pod pytaniem, przed odpowiedziami, czytelny`, [d.widoczny, d.miejsce, d.px, d.kontrast], [true, true, true, true]);
    rowne(`${t}: dopisek w opisie grupy (aria-describedby) razem ze stanem kroku`, d.opis, ['krok-stan-3', 'osoby-podpowiedz']);
    // nazwa i opis grupy tak, jak dostaje je czytnik ekranu (drzewo dostępności przeglądarki)
    const cdp = await p.context().newCDPSession(p);
    const { nodes } = await cdp.send('Accessibility.getFullAXTree');
    const gr = nodes.find((n) => n.role && n.role.value === 'group' && n.name && /Ile osób wykonuje zabiegi/.test(n.name.value));
    rowne(`${t}: czytnik ekranu dostaje dopisek jako opis grupy pytania`, [!!gr, gr && sp((gr.description || {}).value).includes(PODPOWIEDZ_OSOB), gr && sp(gr.name.value).includes('Nie licz')], [true, true, false]);
    // więcej niż 8 osób bez pozycji a–h: nota o ankiecie z właściwym powodem, żadnej kwoty
    // – także przed wyborem sumy gwarancyjnej (wynik „do indywidualnej wyceny” jest już wtedy)
    for (const id of ['d-tak', 'r-kosmetyczny', 'o-9-plus']) await klik(id);
    let s = await stan(p);
    rowne(`${t}: więcej niż 8 osób, przed wyborem sumy – nota z powodem „osoby”, bez kwoty`, [sp(s.ankietaNota), s.cena, KWOTA.test(s.wynikWidoczny), s.stanW],
      [NOTY.osoby + ' ' + NOTA_LINK, 'Składka do indywidualnej wyceny', false, 'individual']);
    await klik('s-200000');
    s = await stan(p);
    rowne(`${t}: więcej niż 8 osób – widoczna nota z powodem „osoby”`, sp(s.ankietaNota), NOTY.osoby + ' ' + NOTA_LINK);
    rowne(`${t}: więcej niż 8 osób – bez kwoty w wyniku, na pasku ceny i przy sumach`, [KWOTA.test(s.wynikWidoczny), KWOTA.test(s.peek), KWOTA.test(s.nota), s.cena, s.dop, s.kafelki, s.stanW],
      [false, false, false, 'Składka do indywidualnej wyceny', '', BRAK_KWOTY, 'individual']);
    rowne(`${t}: więcej niż 8 osób – powód, zdanie pod sumami i przycisk`, [sp(s.opis), sp(s.nota), sp(s.cta), s.ctaDis],
      ['Zabiegi wykonuje więcej niż 8 osób. Doradca skontaktuje się z Tobą.', NOTY.osoby, 'Poproś o wycenę indywidualną', false]);
    rowne(`${t}: nota bez odnośnika do wzoru ankiety (Q5 c)`, await p.evaluate(() => [document.querySelectorAll('#calc-ankieta a').length, /\.pdf/i.test(document.getElementById('kalkulator-oc').innerHTML)]), [0, false]);
    rowne(`${t}: więcej niż 8 osób – nota i dopisek mieszczą się, bez przewijania w poziomie`, await uklad(p), { poza: [], przewijanie: 0 });
    await klik('cta-oferta');
    s = await stan(p);
    rowne(`${t}: więcej niż 8 osób – formularz: osoby 9+, bez pozycji a–h, zdanie o ankiecie`, [s.lead.osoby, s.lead.ankieta, sp(s.wynikKontakt).startsWith('Wynik kalkulatora: składka do indywidualnej wyceny – zabiegi wykonuje więcej niż 8 osób. Składkę ustala ERGO Hestia na podstawie ankiety.')], ['9+', '', true]);
    // „Wykonuję zabiegi wymagające ankiety…” bez pozycji, więcej niż 8 osób: ankieta i tak jest potrzebna – powód „osoby”, przycisk czeka na pozycję
    await klik('ankieta');
    s = await stan(p);
    rowne(`${t}: więcej niż 8 osób i „Wykonuję…” bez pozycji`, [sp(s.ankietaNota), KWOTA.test(s.wynikWidoczny), s.ctaDis], [NOTY.osoby + ' ' + NOTA_LINK, false, true]);
    // pozycja a–h: nota jak dotąd – także przy więcej niż 8 osobach (pierwszeństwo ankiety)
    await klik(KOLEJNOSC_A_H[0]);
    for (const [opis, id] of [['więcej niż 8 osób', 'o-9-plus'], ['do 5 osób', 'o-1-5'], ['6–8 osób', 'o-6-8']]) {
      if (id !== 'o-9-plus') await klik(id);
      s = await stan(p);
      rowne(`${t}: zabieg z pozycji a–h, ${opis} – nota jak dotąd, bez kwoty`, [sp(s.ankietaNota), KWOTA.test(s.wynikWidoczny), s.kafelki], [NOTY.ankieta + ' ' + NOTA_LINK, false, BRAK_KWOTY]);
    }
    rowne(`${t}: zabieg z pozycji a–h – układ`, await uklad(p), { poza: [], przewijanie: 0 });
    // 6–8 osób bez ankiety: kwota z taryfy, bez noty; 1–5 osób tak samo
    await klik('ankieta');
    for (const [id, os] of [['o-6-8', '6-8'], ['o-1-5', '1-5']]) {
      await klik(id);
      s = await stan(p);
      rowne(`${t}: ${os} osób – kwota z taryfy, bez noty o ankiecie`, [s.cena, s.dop, s.calcAnkieta, s.ankietaNota, sp(s.cta)],
        [zl(kwotaTaryfy('kosmetyczny_fryzjerski', 200000, os, false)), 'rocznie', false, null, 'Poproś o polisę']);
    }
    // wariant bez działalności: bez pytania o osoby i bez noty z linkiem; opis przy pozycji a–h bez „Doradca przygotuje wycenę” – obok stoi
    // zdanie wariantu, że składkę ustala indywidualnie ubezpieczyciel na podstawie ankiety (poprawka po weryfikacji)
    await klik('o-9-plus'); await klik('d-nie');
    s = await stan(p);
    rowne(`${t}: bez działalności – kwota wariantu, bez noty`, [s.cena, s.calcAnkieta, await p.evaluate(() => document.getElementById('osoby-podpowiedz').getClientRects().length)], [zl(T.bez_dzialalnosci.skladka), false, 0]);
    await klik('ankieta');   // pozycja a) jest nadal zaznaczona z wcześniejszego kroku
    s = await stan(p);
    rowne(`${t}: bez działalności, pozycja a–h – opis bez wyceny przez doradcę, bez noty`, [sp(s.opis), s.calcAnkieta], ['Zabiegi wymagające ankiety podlegają ocenie ubezpieczyciela. Doradca skontaktuje się z Tobą.', false]);
    rowne(`${t}: bez działalności, pozycja a–h – zdanie wariantu o ankiecie widoczne`, await p.evaluate(() => { const e = document.getElementById('bez-dz-ankieta'); return [e.getClientRects().length > 0, /składkę ustala indywidualnie ubezpieczyciel na podstawie ankiety\.$/.test(e.textContent.replace(/\s+/g, ' ').trim())]; }), [true, true]);
    // powrót do gabinetu z więcej niż 8 osobami – nota z powodem „osoby” wraca
    await klik('ankieta'); await klik('d-tak');
    s = await stan(p);
    rowne(`${t}: znowu gabinet, więcej niż 8 osób – nota z powodem „osoby”`, sp(s.ankietaNota), NOTY.osoby + ' ' + NOTA_LINK);
    // FAQ: kogo liczyć i kto ustala składkę
    const faq = await p.evaluate(() => { const x = [...document.querySelectorAll('#faq details, details')].find((e) => /Co, jeśli zabiegi wykonuje więcej niż 8/.test(e.querySelector('summary').textContent)); return x.querySelector('p').textContent; });
    rowne(`${t}: FAQ o więcej niż 8 osobach`, [/^Liczą się tylko osoby wykonujące zabiegi, łącznie z Tobą – bez recepcji i osób sprzątających\. /.test(sp(faq)), sp(faq).includes('składkę ustala indywidualnie ERGO Hestia na podstawie ankiety'), /doradca przygotuje wycenę/i.test(faq)], [true, true, false]);
    rowne(`${t}: błędy JS`, errs, []);
    await p.close();
  }
  // bez JS: dopisek widoczny (treść strony), nota ukryta (nie ma wyniku)
  const ctx = await b.newContext({ javaScriptEnabled: false, viewport: { width: 390, height: 844 } });
  const p = await ctx.newPage();
  await p.goto(PAGE, { waitUntil: 'load' });
  rowne('Q10/Q11 bez JS: dopisek widoczny i w opisie grupy, nota ukryta', [await p.isVisible('#osoby-podpowiedz'), await p.getAttribute('#kalk-osoby', 'aria-describedby'), await p.isVisible('#calc-ankieta')], [true, 'osoby-podpowiedz', false]);
  await ctx.close();
}

// Teksty pola wyniku nie nachodzą na siebie. Najwięcej jest ich naraz przy wycenie indywidualnej przed wyborem sumy gwarancyjnej: opis
// („Doradca skontaktuje się z Tobą”) i następny krok („Krok 4 z 4: …”). W v4 stały w jednym polu siatki, jeden na drugim.
async function tekstyWyniku(b) {
  const uklad = (p) => p.evaluate(() => {
    const w = document.createTreeWalker(document.getElementById('wynik'), NodeFilter.SHOW_TEXT), wiersze = [];
    for (let n; (n = w.nextNode());) {
      const e = n.parentElement, cs = getComputedStyle(e);
      if (!n.data.trim() || cs.visibility !== 'visible' || e.closest('.sr-only, script, style')) continue;
      const g = document.createRange(); g.selectNodeContents(n);
      // wiersz tekstu ma wysokość interlinii: samo pole kroju bywa od niej wyższe, choć litery się nie stykają
      const lh = parseFloat(cs.lineHeight) || Infinity;
      for (const r of g.getClientRects()) if (r.width > 1) {
        const h = Math.min(r.height, lh), y = r.top + r.height / 2;
        wiersze.push({ n, t: n.data.replace(/\s+/g, ' ').trim().slice(0, 40), l: r.left, p: r.right, g: y - h / 2, d: y + h / 2 });
      }
    }
    const pary = new Set();
    wiersze.forEach((a, i) => wiersze.slice(i + 1).forEach((c) => {
      const x = Math.min(a.p, c.p) - Math.max(a.l, c.l), y = Math.min(a.d, c.d) - Math.max(a.g, c.g);
      if (a.n !== c.n && x > 1 && y > 1) pary.add(`„${a.t}” i „${c.t}”`);
    }));
    const widac = (id) => { const e = document.getElementById(id); return e.getClientRects().length ? e.textContent.replace(/\s+/g, ' ').trim() : null; };
    return { opis: widac('cena-opis'), krok: widac('wynik-krok'), nachodza: [...pary] };
  });
  for (const w of [390, 768, 1024, 1440]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 }, reducedMotion: 'reduce' });
    const errs = [];
    p.on('pageerror', (e) => errs.push(e.message));
    await p.goto(PAGE, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const klik = async (...ids) => { for (const id of ids) await p.evaluate((i) => document.getElementById(i).click(), id); await p.waitForTimeout(40); };
    await klik('d-tak', 'r-kosmetologiczny', 'o-9-plus');
    rowne(`wynik ${w} px: więcej niż 8 osób, przed wyborem sumy – opis i następny krok widoczne, żadne dwa teksty nie nachodzą na siebie`, await uklad(p),
      { opis: 'Zabiegi wykonuje więcej niż 8 osób. Doradca skontaktuje się z Tobą.', krok: 'Krok 4 z 4: suma gwarancyjna', nachodza: [] });
    await klik('ankieta', KOLEJNOSC_A_H[0]);
    rowne(`wynik ${w} px: więcej niż 8 osób i pozycja a–h, przed wyborem sumy – opis i następny krok widoczne, żadne dwa teksty nie nachodzą na siebie`, await uklad(p),
      { opis: 'Zabiegi wymagające ankiety podlegają ocenie ubezpieczyciela. Doradca skontaktuje się z Tobą.', krok: 'Krok 4 z 4: suma gwarancyjna', nachodza: [] });
    rowne(`wynik ${w} px: błędy JS`, errs, []);
    await p.close();
  }
}

(async () => {
  const b = await chromium.launch();
  V4 = (await wersja(b, PAGE)) === 'v4';
  let crm = 0, portal = 0;
  // SCENARIUSZ=osobyIAnkieta – sam scenariusz Q10/Q11 (testy mutacyjne na kopii strony: MAKIETA=…)
  if (process.env.SCENARIUSZ) {
    await { osobyIAnkieta, zabiegZInnejListy, poPrzycisku, startowy, sumyPelnaKwota, tekstyWyniku }[process.env.SCENARIUSZ](b);
    await b.close();
    console.log(`scenariusz ${process.env.SCENARIUSZ}; strona ${V4 ? 'v4' : 'v3'}; asercje: ${asercje}` + (bledy.length ? '\nBŁĘDY (' + bledy.length + '):\n' + bledy.join('\n') : '\nOK'));
    process.exit(bledy.length ? 1 : 0);
  }
  for (const c of F.przypadki) {
    const przed = bledy.length;
    await przypadek(b, c);
    if (bledy.length === przed) { if (c.tylko_portal) portal++; else crm++; }
  }
  // Q14: te same przypadki z odpowiedzią „Tak” (brak odpowiedzi i „Tak” – ta sama ścieżka gabinetu; ścieżka „Nie” – t_bez_dzialalnosci.js)
  let tak = 0;
  for (const c of F.przypadki) {
    const przed = bledy.length;
    await przypadek(b, c, true);
    if (bledy.length === przed) tak++;
  }
  await dlaKogo(b);
  await zabiegZInnejListy(b);
  await poPrzycisku(b);
  await startowy(b);
  await sumyPelnaKwota(b);
  await osobyIAnkieta(b);
  await tekstyWyniku(b);
  await b.close();
  const wszystkie = F.przypadki.length, crmMax = F.przypadki.filter((c) => !c.tylko_portal).length;
  console.log(`przypadki fixture: ${crm}/${crmMax} porównywalnych z CRM + ${portal}/${wszystkie - crmMax} stanów interfejsu portalu (tylko_portal); z odpowiedzią „Tak” (Q14): ${tak}/${wszystkie}; „Dla kogo”: ${DLA_KOGO.length} profili + 2 profile razem + D45 (kosmetolog + stylistka paznokci) + trycholog i masażysta (osobno i razem); D50 – zabieg z innej listy (kwota, przyczyna, link, lead); zmiany po przycisku; sumy pełną kwotą – 5 szerokości (Q9); osoby i ankieta przy wycenie indywidualnej – 5 szerokości (Q10, Q11); teksty wyniku nie nachodzą na siebie – 4 szerokości; strona ${V4 ? 'v4' : 'v3'}; asercje: ${asercje}`);
  if (bledy.length) {
    console.log('BŁĘDY (' + bledy.length + '):\n' + bledy.join('\n'));
    process.exit(1);
  }
  console.log('OK');
})();
