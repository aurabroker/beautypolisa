#!/usr/bin/env node
// Test czystej funkcji wyceny OC (snippets/oc-skladka.js) na fixture kontrola/kalkulator-przypadki.json – bez frameworka.
//   * 61 przypadków (56 porównywalnych z CRM, w tym 4 z odstępstwem D45 i 6 z odstępstwem D50, + 5 stanów interfejsu portalu,
//     tylko_portal): stan,
//     kategoria, nazwa, kwota, tekst i opis w formacie portalu, opis w formacie CRM (opisCrm), powód wyceny indywidualnej,
//     komunikat braku, kafelki sum; pole odstepstwo_D45 – kwota portalu = wynik funkcji, kwota CRM inna, tylko przy połączeniu D45;
//     pole odstepstwo_D50 – to samo, tylko gdy zabieg z innej listy podnosi taryfę (zabiegi_z_innej_listy = zabiegiZInnejListy);
//   * D50 (decyzja zleceniodawcy z 22.12.2026: „jeśli conajmniej jeden zabieg jest z innej listy, składka idzie z kolumny 3!”) – reguła
//     zapisana niżej wprost (kategoriaD50, inneListy): wyniki zapowiedziane zleceniodawcy, 6–8 osób, ochrona prawna, więcej niż 8 osób,
//     ankieta, podologia, zabieg na obu listach, usunięcie zabiegu; w przeglądzie (niżej) kategoria i powód ze skladkaOc = reguła,
//     a podpowiedź z tańszą taryfą zawsze mówi z nazwy, co zaznaczyć i co odznaczyć (pole rodzajów to wielokrotny wybór) – po wykonaniu
//     wskazówki skladkaOc daje dokładnie tę taryfę; więcej niż 8 osób i „Wykonuję zabiegi wymagające ankiety…” bez pozycji a–h –
//     podpowiedź bez taryfy, z tym, kto ustala składkę; rekord zabiegu bez list – TypeError; test mutacyjny tych poprawek (MUTACJE_D50);
//   * 64 kombinacje rodzajów działalności → kategoria według reguły D45 (decyzja zleceniodawcy 16.11.2026; reguła zapisana
//     niżej wprost, niezależnie od oc-skladka.js) = fixture = OcSkladka.kategoria; odstepstwo_D45 dokładnie w 9 połączeniach,
//     w których CRM (kategoriaZRodzajow) daje taryfę kosmetologiczną; grupy T.regula_kategorii – każdy rodzaj w jednej grupie;
//   * 36 kwot taryfy (3 kategorie × 3 sumy × 1–5/6–8 osób × ochrona prawna);
//   * spójność fixture z danymi: nazwy zabiegów z ankiety = brzmienie do CRM (nazwa_crm = ZABIEGI_ANKIETA) pozycji a–h
//     w zabiegi-oc-beauty.json – na stronach nazwa = brzmienie Aneksu nr 5 pkt 2 (00, Q5 a), zabiegi z wyszukiwarki
//     (E1–E4) na wskazanych listach, stałe taryfy-oc-beauty.json użyte przez funkcję;
//   * D47 (zasada jednej listy, 18.11.2026): listyWymagane i podpowiedzList – trycholog (zabieg trychologiczny + mezoterapia igłowa
//     → lista nr 2; + „Diagnoza skóry głowy i USG włosa” → obie listy, taryfa pełna), warianty (bez rodzaju, zgodny, obie listy,
//     inna lista, brak listy), ankieta, T.regula_kategorii.listy = listy z zabiegi-oc-beauty.json;
//     lista nr 3 (Q1, 18.11.2026): zabieg z listy nr 3 wymaga gabinetu podologicznego → taryfa pełna (bez rodzaju, z gabinetem
//     podologicznym – zgodny, z innym rodzajem – inna lista, z zabiegiem z listy nr 1 albo nr 1 i 2 – kilka list, ankieta);
//     gabinet podologiczny jak rodzaj każdej innej listy (decyzja nr 4 z 18.11.2026 – o składce decyduje lista zabiegów): przy
//     zabiegach z listy nr 1 – „zaznacz rodzaj z tej listy (…) i odznacz …”, razem z rodzajem z listy nr 1 – „odznacz … – wystarczy …”, przy zabiegach z list
//     nr 1 i 3 – brak rodzaju z listy nr 1 (bez wezwania do dopisania – taryfa pełna już obowiązuje, D50); przegląd 64 zestawów rodzajów × 256 zestawów zabiegów (także z listy nr 3) × kwota / ankieta / ankieta bez pozycji / więcej niż 8 osób:
//     stan i wariant z reguły zapisanej w teście, kategoria = skladkaOc, w tekście tylko taryfy z zaznaczeń albo z zasady (podpowiedź
//     nie przeczy cenie), przy cenie z taryfy pełnej i tańszej taryfie z zasady – „odznacz” z nazwami rodzajów, twarde spacje;
//   * Q10 i Q11 (22.12.2026): więcej niż 8 osób – powód „zabiegi wykonuje więcej niż 8 osób” (odstepstwo_Q10 z brzmieniem CRM) i podpowiedź list
//     „…, składkę ustala ERGO Hestia na podstawie ankiety.”; kwoty i reguła taryfy bez zmian;
//   * Q14 (wariant bez działalności gospodarczej – Aneks nr 5 pkt 3, decyzje zleceniodawcy z 21.12.2026): stałe T.bez_dzialalnosci =
//     decyzja (350 zł, jedna suma 50 000 zł, ochrona prawna = T.ochrona_prawna – 92 zł, razem 442 zł, listy nr 1 i 2, lista nr 3
//     nieobjęta, nazwa słowami Aneksu); dzialalnosc: 'nie' – 350,00 / 442,00 zł niezależnie od rodzajów, liczby osób i sumy
//     (64 × 4 × 4 × 2), a–h – wycena indywidualna, zabieg z listy nr 3 – poza wariantem (bez kwoty, przed a–h), mieszanki list nr 1 i 2
//     – kwota wariantu (bez taryfy pełnej), podpowiedź list pusta; ścieżka gabinetu (brak odpowiedzi, null, '', 'tak') – wynik
//     skladkaOc i podpowiedzList identyczny jak bez pola dzialalnosc (przypadki fixture, 36 kwot, przegląd rodzajów × zabiegów).
// Uruchom: node narzedzia/makiety/kontrola/oc/oc-skladka.test.js   (kod wyjścia 1 przy błędzie)
'use strict';
const fs = require('fs');
const path = require('path');

const REPO = path.resolve(__dirname, '../../../..');
const SN = path.join(REPO, 'docs/koncepcja/snippets');
const T = JSON.parse(fs.readFileSync(path.join(SN, 'taryfa-oc-beauty.json'), 'utf8'));
const Z = JSON.parse(fs.readFileSync(path.join(SN, 'zabiegi-oc-beauty.json'), 'utf8'));
const F = JSON.parse(fs.readFileSync(path.resolve(__dirname, '../kalkulator-przypadki.json'), 'utf8'));
const O = require(path.join(SN, 'oc-skladka.js'));

const bledy = [];
let liczba = 0;
function rowne(opis, jest, ma) {
  liczba++;
  if (JSON.stringify(jest) !== JSON.stringify(ma)) bledy.push(`${opis}: jest ${JSON.stringify(jest)}, ma być ${JSON.stringify(ma)}`);
}

// --- mapa a–h z zabiegi-oc-beauty.json (jedno miejsce: pozycje listy „ankieta”); nazwa_crm – brzmienie do CRM (Q5 a) ---
const ankieta = Z.zabiegi
  .flatMap((z) => z.pozycje.filter((p) => p.lista === 'ankieta')
    .map((p) => ({ litera: p.nr, id: z.id, nazwa: z.nazwa, nazwa_crm: z.nazwa_crm || z.nazwa })))
  .sort((a, b) => a.litera.localeCompare(b.litera));
rowne('ankieta: litery a–h', ankieta.map((a) => a.litera).join(''), 'abcdefgh');
// Q5 a: na stronach brzmienie Aneksu nr 5 (np. „HIFU”), w fixture (lead do CRM) – brzmienie ZABIEGI_ANKIETA (nazwa_crm)
rowne('ankieta: d) = „HIFU” (Aneks nr 5), do CRM – dawne brzmienie', [ankieta[3].nazwa, ankieta[3].nazwa_crm],
  ['HIFU', 'Zabiegi urządzeniami opartymi na technologii HIFU (skupiona wiązka fal ultradźwiękowych o dużym natężeniu)']);
const nazwyAnkiety = new Set(ankieta.map((a) => a.nazwa_crm));
const naListach = (id) => {
  const z = Z.zabiegi.find((x) => x.id === id);
  return z ? z.pozycje.map((p) => p.lista) : null;
};

// --- reguła kategorii D45 (decyzja zleceniodawcy 16.11.2026) – zapisana tu wprost, bez T.regula_kategorii ---
const LISTA_1 = ['kosmetyczny', 'fryzjerski', 'masaz'], LISTA_2 = ['kosmetologiczny', 'tatuaz'];
function kategoriaD45(rodzaje) {
  if (!rodzaje.length) return null;
  const l1 = rodzaje.some((r) => LISTA_1.includes(r)), l2 = rodzaje.some((r) => LISTA_2.includes(r));
  if (rodzaje.includes('podologiczny') || (l1 && l2)) return 'pelny';
  return l2 ? 'kosmetologiczny' : 'kosmetyczny_fryzjerski';
}
// = kategoriaZRodzajow w CRM (stan przed zmianą D45) – tylko do sprawdzenia oznaczeń odstepstwo_D45
function kategoriaCrm(rodzaje) {
  if (!rodzaje.length) return null;
  const l2 = rodzaje.some((r) => LISTA_2.includes(r));
  if (rodzaje.includes('podologiczny') || (l2 && rodzaje.includes('fryzjerski'))) return 'pelny';
  return l2 ? 'kosmetologiczny' : 'kosmetyczny_fryzjerski';
}
const D45 = (rodzaje) => kategoriaD45(rodzaje) !== kategoriaCrm(rodzaje);
// połączenia D45 słowami: kosmetyczny lub masaż, bez fryzjerskiego i podologicznego, razem z kosmetologicznym lub tatuażem
const D45slowami = (r) => !r.includes('fryzjerski') && !r.includes('podologiczny')
  && (r.includes('kosmetyczny') || r.includes('masaz')) && r.some((x) => LISTA_2.includes(x));
const R = T.regula_kategorii;
rowne('regula_kategorii: grupy = reguła D45', [R.lista_1, R.lista_2, R.zawsze_pelna], [LISTA_1, LISTA_2, ['podologiczny']]);
rowne('regula_kategorii: każdy rodzaj w dokładnie jednej grupie', [...R.lista_1, ...R.lista_2, ...R.zawsze_pelna].sort(),
  T.rodzaje_gabinetu.map((r) => r.klucz).sort());
{
  liczba++;
  try { O.kategoria(['kosmetyczny'], { rodzaje_gabinetu: T.rodzaje_gabinetu }); bledy.push('kategoria bez T.regula_kategorii: brak TypeError'); }
  catch (e) { if (!(e instanceof TypeError)) bledy.push(`kategoria bez T.regula_kategorii: ${e}`); }
}

// --- reguła D50 (decyzja zleceniodawcy z 22.12.2026) – zapisana tu wprost, bez T.regula_kategorii i bez oc-skladka.js ---
const RODZ_LISTY = { kosmetyczny: 'lista-1', fryzjerski: 'lista-1', masaz: 'lista-1', kosmetologiczny: 'lista-2', tatuaz: 'lista-2', podologiczny: 'lista-3' };
const LISTY_PROGRAMU = ['lista-1', 'lista-2', 'lista-3'];
// id zabiegów (z list nr 1–3), których żadna lista nie jest listą zaznaczonego rodzaju działalności
function inneListy(rodzaje, ids) {
  if (!rodzaje.length) return [];
  const moje = new Set(rodzaje.map((r) => RODZ_LISTY[r]));
  return ids.filter((id) => {
    const l = naListach(id).filter((x) => LISTY_PROGRAMU.includes(x));
    return l.length > 0 && l.every((x) => !moje.has(x));
  });
}
const kategoriaD50 = (rodzaje, ids) => (inneListy(rodzaje, ids).length ? 'pelny' : kategoriaD45(rodzaje));
// powód, który niesie wynik: zabiegi z innej listy tylko wtedy, gdy to one podnoszą taryfę
const powodD50 = (rodzaje, ids) => (kategoriaD45(rodzaje) === 'pelny' ? [] : inneListy(rodzaje, ids));
const rekord = (id) => Z.zabiegi.find((z) => z.id === id);

// --- 61 przypadków ---
let crm = 0, portal = 0, odstepstwa = [], odstepstwa50 = [];
for (const p of F.przypadki) {
  p.tylko_portal ? portal++ : crm++;
  for (const n of p.zabiegi_ankieta) if (!nazwyAnkiety.has(n)) bledy.push(`${p.id}: „${n}” nie jest brzmieniem do CRM (nazwa_crm) pozycji a–h w zabiegi-oc-beauty.json`);
  if (p.ankieta_zaznaczona !== (p.zabiegi_ankieta.length > 0) && !p.oczekiwane.komunikat_ankiety) {
    bledy.push(`${p.id}: ankieta_zaznaczona bez pozycji a–h wymaga oczekiwane.komunikat_ankiety`);
  }
  // „Wykonuję…” bez pozycji a–h przy wyniku (kwota albo wycena indywidualna): przycisk portalu nieaktywny, fokus na pozycji a)
  // (CRM zatrzymuje taki wniosek walidacją – stan.svelte.ts, sprawdzWniosek; weryfikacja, runda 2)
  const bezPozycji = p.ankieta_zaznaczona && p.zabiegi_ankieta.length === 0 && p.oczekiwane.stan !== 'brak';
  rowne(`${p.id} przycisk_portalu tylko przy „Wykonuję…” bez pozycji a–h`, !!p.oczekiwane.przycisk_portalu, bezPozycji);
  if (p.oczekiwane.przycisk_portalu) {
    rowne(`${p.id} przycisk_portalu`, p.oczekiwane.przycisk_portalu,
      { tekst: 'Najpierw zaznacz zabiegi wymagające ankiety', nieaktywny: true, fokus: ankieta[0].id });
  }
  // wybrane zabiegi z list: pole zabiegi (grupa G) albo wybór w wyszukiwarce (grupa E; pozycja a–h jest w zabiegi_ankieta)
  const wyb = p.zabiegi || (p.wyszukiwarka && p.wyszukiwarka.wybrano ? [p.wyszukiwarka.wybrano] : []).filter((id) => !ankieta.some((a) => a.id === id));
  if (wyb.some((id) => !rekord(id))) { bledy.push(`${p.id}: zabieg spoza zabiegi-oc-beauty.json: ${wyb}`); continue; }
  const zabiegi = wyb.map(rekord);
  const w = O.skladkaOc(
    { rodzaje: p.rodzaje, osoby: p.osoby, suma: p.suma, ochronaPrawna: p.ochrona_prawna, zabiegiAnkieta: p.zabiegi_ankieta, zabiegi },
    T
  );
  const o = p.oczekiwane;
  // D50: powód taryfy pełnej w wyniku (zabiegi z innej listy) = reguła zapisana wprost; przy ankiecie i bez rodzaju – bez pola
  if ('zabiegiZInnejListy' in w) rowne(`${p.id} zabiegiZInnejListy`, w.zabiegiZInnejListy.map((z) => z.id), powodD50(p.rodzaje, wyb));
  rowne(`${p.id} pole zabiegiZInnejListy przy każdym wyniku z kategorią`, 'zabiegiZInnejListy' in w, !!w.kategoria);
  const od50 = p.odstepstwo_D50;
  rowne(`${p.id} odstepstwo_D50 tylko przy kwocie i zabiegu z innej listy, który podnosi taryfę`, !!od50, !p.tylko_portal && o.stan === 'kwota' && powodD50(p.rodzaje, wyb).length > 0);
  if (od50) {
    odstepstwa50.push(p.id);
    const bez = O.skladkaOc({ rodzaje: p.rodzaje, osoby: p.osoby, suma: p.suma, ochronaPrawna: p.ochrona_prawna, zabiegiAnkieta: p.zabiegi_ankieta }, T);
    rowne(`${p.id} odstepstwo_D50: zabiegi z innej listy i kwota portalu`, [od50.zabiegi_z_innej_listy, od50.kwota_portalu, w.kwota], [powodD50(p.rodzaje, wyb), o.kwota, o.kwota]);
    rowne(`${p.id} odstepstwo_D50: CRM = wynik z samych rodzajów, niższy`, [od50.kategoria_crm, od50.nazwa_crm, od50.kwota_crm, od50.opis_crm, od50.kwota_crm < od50.kwota_portalu],
      [kategoriaCrm(p.rodzaje), bez.nazwa, bez.kwota, bez.opisCrm, true]);
  }
  // Q10 (22.12.2026): więcej niż 8 osób – powód mówi o osobach wykonujących zabiegi; CRM ma do czasu zmiany inne brzmienie (odstepstwo_Q10)
  const q10 = !p.tylko_portal && o.stan === 'indywidualna' && p.osoby === '9+' && p.zabiegi_ankieta.length === 0;
  rowne(`${p.id} odstepstwo_Q10 tylko przy więcej niż 8 osobach bez pozycji a–h`, [!!p.odstepstwo_Q10, w.powodKlucz === 'osoby'], [q10, q10]);
  if (q10) rowne(`${p.id} powód Q10`, [w.powod, o.powod, p.odstepstwo_Q10.powod_crm !== o.powod], ['zabiegi wykonuje więcej niż 8 osób', 'zabiegi wykonuje więcej niż 8 osób', true]);
  // kwota z OcSkladka (jak w CRM), której portal nie pokazuje: „Wykonuję…” bez pozycji a–h (00, Q6 – strona: t_kalkulator.js)
  rowne(`${p.id} portal_bez_kwoty tylko przy kwocie i „Wykonuję…” bez pozycji a–h`, o.portal_bez_kwoty || null,
    bezPozycji && o.stan === 'kwota' ? 'Zaznacz zabiegi wymagające ankiety.' : null);
  rowne(`${p.id} stan`, w.stan, o.stan);
  // odstępstwo od CRM (D45): tylko przy wyniku z kwotą i połączeniu rodzajów, w którym reguły się różnią
  const odst = p.odstepstwo_D45;
  rowne(`${p.id} odstepstwo_D45 tylko przy kwocie i połączeniu D45`, !!odst, !p.tylko_portal && o.stan === 'kwota' && D45(p.rodzaje));
  if (odst) {
    odstepstwa.push(p.id);
    rowne(`${p.id} odstepstwo_D45: kwota portalu = wynik funkcji`, [odst.kwota_portalu, w.kwota], [o.kwota, o.kwota]);
    rowne(`${p.id} odstepstwo_D45: kategoria CRM`, [odst.kategoria_crm, odst.nazwa_crm],
      [kategoriaCrm(p.rodzaje), T.kategorie.find((k) => k.klucz === kategoriaCrm(p.rodzaje)).nazwa]);
    rowne(`${p.id} odstepstwo_D45: kwota CRM ≠ kwota portalu`, odst.kwota_crm !== odst.kwota_portalu, true);
    const wCrm = O.skladkaOc({ rodzaje: ['kosmetologiczny'], osoby: p.osoby, suma: p.suma, ochronaPrawna: p.ochrona_prawna, zabiegiAnkieta: [] }, T);
    rowne(`${p.id} odstepstwo_D45: kwota i opis CRM = taryfa „${odst.nazwa_crm}”`, [odst.kwota_crm, odst.opis_crm], [wCrm.kwota, wCrm.opisCrm]);
  }
  if (o.stan === 'kwota') {
    rowne(`${p.id} kategoria = reguła D45 i D50`, w.kategoria, kategoriaD50(p.rodzaje, wyb));
    rowne(`${p.id} kategoria`, w.kategoria, o.kategoria);
    rowne(`${p.id} nazwa`, w.nazwa, o.nazwa);
    rowne(`${p.id} kwota`, w.kwota, o.kwota);
    rowne(`${p.id} tekst`, O.formatKwota(w.kwota), o.tekst);
    rowne(`${p.id} opis`, w.opis, o.opis);
    rowne(`${p.id} opisCrm`, w.opisCrm, o.opis_crm);
  } else if (o.stan === 'indywidualna') {
    rowne(`${p.id} powód`, w.powod, o.powod);
  } else {
    rowne(`${p.id} komunikat`, w.komunikat, o.komunikat);
  }
  if (o.komunikat_ankiety) rowne(`${p.id} komunikat ankiety`, T.komunikaty_brakow.ankieta_bez_pozycji, o.komunikat_ankiety);
  if (o.kafelki) {
    for (const s of T.sumy) {
      const k = O.skladkaOc({ rodzaje: p.rodzaje, osoby: p.osoby, suma: s, ochronaPrawna: p.ochrona_prawna, zabiegiAnkieta: p.zabiegi_ankieta, zabiegi }, T);
      rowne(`${p.id} kafelek ${s}`, k.stan === 'kwota' ? O.formatKwota(k.kwota) : k.stan, o.kafelki[String(s)]);
    }
  }
  // Wyszukiwarka: wybór zabiegu z listy nie zmienia rodzajów (P2); składkę podnosi tylko zabieg z innej listy (D50 – kategoria wyżej);
  // z ankiety – zaznacza pozycję a–h.
  const sz = p.wyszukiwarka;
  if (sz) {
    if (sz.wybrano) {
      rowne(`${p.id} wybrany zabieg – listy`, naListach(sz.wybrano), sz.listy);
      const zAnk = ankieta.find((a) => a.id === sz.wybrano);
      if (zAnk) rowne(`${p.id} zabieg z ankiety w zabiegi_ankieta (nazwa_crm)`, p.zabiegi_ankieta.includes(zAnk.nazwa_crm), true);
      else {
        const bez = O.skladkaOc({ rodzaje: p.rodzaje, osoby: p.osoby, suma: p.suma, ochronaPrawna: p.ochrona_prawna, zabiegiAnkieta: [] }, T);
        rowne(`${p.id} wybór zmienia składkę tylko przy zabiegu z innej listy (na taryfę pełną)`, [w.kwota !== bez.kwota, w.kategoria],
          [powodD50(p.rodzaje, wyb).length > 0, kategoriaD50(p.rodzaje, wyb)]);
      }
    }
    for (const id of sz.podpowiedzi_zawieraja || []) {
      const z = Z.zabiegi.find((x) => x.id === id);
      rowne(`${p.id} podpowiedź ${id} zawiera frazę`, !!z && z.nazwa.toLowerCase().includes(sz.fraza.toLowerCase()), true);
    }
  }
}
rowne('przypadki: porównywalne z CRM / tylko portal', [crm, portal], [56, 5]);
rowne('przypadki tylko_portal = F1–F5', F.przypadki.filter((p) => p.tylko_portal).map((p) => p.id), ['F1', 'F2', 'F3', 'F4', 'F5']);
rowne('przypadki z odstepstwo_D45 (w tym kosmetyczny + kosmetologiczny – uwaga zleceniodawcy 16.11.2026)', odstepstwa, ['A7', 'A11', 'B17', 'G10']);
rowne('przypadki z odstepstwo_D50', odstepstwa50, ['E1', 'G1', 'G2', 'G3', 'G5', 'G7']);

// --- 64 kombinacje rodzajów (reguła D45) ---
const klucze = T.rodzaje_gabinetu.map((r) => r.klucz);
const kombinacje = new Set();
const licz = {};
let d45 = 0;
for (const k of F.kombinacje_rodzajow) {
  const opis = k.rodzaje.join('+') || '—';
  kombinacje.add(klucze.map((r) => (k.rodzaje.includes(r) ? 1 : 0)).join(''));
  rowne(`kategoria(${opis}) = reguła D45`, k.kategoria, kategoriaD45(k.rodzaje));
  rowne(`kategoria(${opis})`, O.kategoria(k.rodzaje, T), k.kategoria);
  rowne(`kategoria(${opis}) bez wybranych zabiegów = wywołanie dwuargumentowe`, [[], null, undefined].map((z) => O.kategoria(k.rodzaje, T, z)), Array(3).fill(k.kategoria));
  rowne(`kombinacja ${opis}: odstepstwo_D45 = połączenie D45`, [!!k.odstepstwo_D45, D45(k.rodzaje), D45slowami(k.rodzaje)],
    Array(3).fill(D45(k.rodzaje)));
  if (k.odstepstwo_D45) {
    d45++;
    rowne(`kombinacja ${opis}: CRM – taryfa kosmetologiczna, portal – pełna`, [k.odstepstwo_D45.kategoria_crm, k.kategoria], ['kosmetologiczny', 'pelny']);
  }
  licz[k.kategoria] = (licz[k.kategoria] || 0) + 1;
}
rowne('kombinacje: 64 różne', kombinacje.size, 64);
rowne('kombinacje: liczebność kategorii (D45)', licz, { null: 1, kosmetyczny_fryzjerski: 7, kosmetologiczny: 3, pelny: 53 });
rowne('kombinacje z odstepstwo_D45', d45, 9);
rowne('kosmetyczny + kosmetologiczny → pełna taryfa (decyzja zleceniodawcy 16.11.2026)',
  O.skladkaOc({ rodzaje: ['kosmetyczny', 'kosmetologiczny'], osoby: '1-5', suma: 200000, ochronaPrawna: false, zabiegiAnkieta: [] }, T).kwota, 980);

// --- 36 kwot taryfy ---
const RODZAJ_KAT = { kosmetyczny_fryzjerski: ['kosmetyczny'], kosmetologiczny: ['kosmetologiczny'], pelny: ['podologiczny'] };
const warianty = new Set();
for (const k of F.kwoty_taryfy) {
  warianty.add([k.kategoria, k.suma, k.osoby, k.ochrona_prawna].join('/'));
  const w = O.skladkaOc({ rodzaje: RODZAJ_KAT[k.kategoria], osoby: k.osoby, suma: k.suma, ochronaPrawna: k.ochrona_prawna, zabiegiAnkieta: [] }, T);
  rowne(`kwota ${k.kategoria}/${k.suma}/${k.osoby}/${k.ochrona_prawna ? 'OP' : '-'}`, [w.kategoria, w.kwota], [k.kategoria, k.kwota]);
}
rowne('kwoty: 36 różnych wariantów', warianty.size, 36);

// --- formaty (Q9) i odporność ---
const NB = ' ';
rowne('formatKwota 1279.5', O.formatKwota(1279.5), `1${NB}279,50${NB}zł`);
rowne('formatKwota 1250', O.formatKwota(1250), `1${NB}250,00${NB}zł`);
rowne('formatKwota 987.5', O.formatKwota(987.5), `987,50${NB}zł`);
rowne('formatKwotaCalkowita 1250', O.formatKwotaCalkowita(1250), `1${NB}250${NB}zł`);
// Q9 (decyzja zleceniodawcy z 22.12.2026: „pełna”): sumy pełną kwotą na portalu; format CRM („200.000 zł”) bez zmian
for (const [s, tekst] of [[50000, '50'], [100000, '100'], [200000, '200'], [300000, '300']]) rowne(`formatSuma ${s} – pełna kwota (Q9)`, O.formatSuma(s), `${tekst}${NB}000${NB}zł`);
rowne('formatSuma zakresu T.sumy – bez skrótu „tys.” i bez zwykłych spacji (Q9)', T.sumy.map(O.formatSuma).filter((x) => /tys| /.test(x)), []);
rowne('suma jako tekst z formularza', O.skladkaOc({ rodzaje: ['kosmetyczny'], osoby: '1-5', suma: '300000', ochronaPrawna: false, zabiegiAnkieta: [] }, T).kwota, 650);
for (const [opis, odp] of [
  ['nieznany rodzaj', { rodzaje: ['barber'], osoby: '1-5', suma: 100000 }],
  ['nieznana liczba osób', { rodzaje: ['kosmetyczny'], osoby: '2-8', suma: 100000 }],
  ['nieznana suma', { rodzaje: ['kosmetyczny'], osoby: '1-5', suma: 150000 }]
]) {
  liczba++;
  try {
    O.skladkaOc(odp, T);
    bledy.push(`${opis}: brak TypeError`);
  } catch (e) {
    if (!(e instanceof TypeError)) bledy.push(`${opis}: ${e}`);
  }
}

// --- D47: zasada jednej listy (decyzja zleceniodawcy 18.11.2026) – listyWymagane i podpowiedzList ---
// Fakty z PDF list Aneksu nr 5: „Kosmetyczna diagnostyka trychologiczna” i „Kosmetyczny zabieg trychologiczny” – obie listy;
// „Mezoterapia igłowa” – tylko lista nr 2; „Diagnoza skóry głowy i USG włosa”, „Dermabrazja i peeling skóry głowy” – tylko lista nr 1.
const zab = (nazwa) => {
  const z = Z.zabiegi.find((x) => x.nazwa === nazwa);
  if (!z) throw new Error('brak zabiegu ' + nazwa);
  return z;
};
const ZT = zab('Kosmetyczny zabieg trychologiczny'), DT = zab('Kosmetyczna diagnostyka trychologiczna'), MI = zab('Mezoterapia igłowa');
const DG = zab('Diagnoza skóry głowy i USG włosa'), DP = zab('Dermabrazja i peeling skóry głowy');
rowne('D47 fakty: listy zabiegów trychologa (PDF Aneksu nr 5)', [ZT, DT, MI, DG, DP].map((z) => naListach(z.id)),
  [['lista-1', 'lista-2'], ['lista-1', 'lista-2'], ['lista-2'], ['lista-1'], ['lista-1']]);
// dane list w taryfie: lista z zabiegi-oc-beauty.json → grupa rodzajów z regula_kategorii (Q2, wariant A)
rowne('D47: T.regula_kategorii.listy (lista nr 1 – lista_1, lista nr 2 – lista_2, lista nr 3 – zawsze_pelna)', R.listy,
  [{ lista: 'lista-1', numer: 1, grupa: 'lista_1' }, { lista: 'lista-2', numer: 2, grupa: 'lista_2' }, { lista: 'lista-3', numer: 3, grupa: 'zawsze_pelna' }]);
for (const l of R.listy) {
  const zl = Z.listy.find((x) => x.klucz === l.lista);
  rowne(`D47: ${l.lista} jest w zabiegi-oc-beauty.json z numerem ${l.numer}`, zl ? zl.numer : null, l.numer);
}
const NAZWA_KAT = Object.fromEntries(T.kategorie.map((k) => [k.klucz, k.nazwa]));
const P = (zabiegi, rodzaje, ankieta, inne) => O.podpowiedzList(Object.assign({ zabiegi, rodzaje, zabiegiAnkieta: ankieta || [] }, inne), T);
// tekst bez twardych spacji – do wyszukiwania nazw taryf i fraz (typografię sprawdza przegląd niżej)
const sp = (p) => p.tekst.replace(/\u00a0/g, ' ');
const sedno = (p) => ({ stan: p.stan, wariant: p.wariant, lista: p.lista, wymagane: p.wymagane, brakujace: p.brakujace, kategoria: p.kategoria, kategoriaZasady: p.kategoriaZasady });
{
  // brak zabiegów (także same pozycje ankiety) → brak tekstu
  rowne('D47: brak zabiegów → stan brak, bez tekstu', [P([], ['kosmetyczny']).stan, P([], ['kosmetyczny']).tekst], ['brak', '']);
  rowne('D47: tylko pozycja ankiety (bez list) → stan brak', O.listyWymagane([zab('Toksyna botulinowa')], T).stan, 'brak');
  rowne('D47: ankieta bez zabiegów z list → bez tekstu', P([], [], ['g4-02']).tekst, '');
  // trycholog: zabieg trychologiczny + mezoterapia igłowa → lista nr 2
  rowne('D47 trycholog: zabieg trychologiczny + mezoterapia igłowa → lista nr 2', O.listyWymagane([ZT, MI], T),
    { stan: 'jedna', opcje: [['lista-2']], wymagane: ['lista-2'], liczba: 2 });
  rowne('D47 trycholog: bez rodzaju', sedno(P([ZT, MI], [])),
    { stan: 'jedna', wariant: 'bez_rodzaju', lista: 'lista-2', wymagane: ['lista-2'], brakujace: ['lista-2'], kategoria: null, kategoriaZasady: 'kosmetologiczny' });
  rowne('D47 trycholog: karta „Trycholog” (gabinet kosmetyczny) – rodzaj z innej listy', sedno(P([ZT, MI], ['kosmetyczny'])),
    { stan: 'jedna', wariant: 'inna_lista', lista: 'lista-2', wymagane: ['lista-2'], brakujace: ['lista-2'], kategoria: 'pelny', kategoriaZasady: 'kosmetologiczny' });
  const il = P([ZT, MI], ['kosmetyczny']);
  rowne('D50 trycholog: gabinet kosmetyczny – powód (listy nr 2 i 1), taryfa pełna i wskazówka z tańszą taryfą', sp(il),
    'Wszystkie wybrane zabiegi są na liście nr 2, a zaznaczony rodzaj działalności jest z listy nr 1, więc składka jest z taryfy pełnej '
    + `„${NAZWA_KAT.pelny}”. Jeśli wszystkie Twoje zabiegi są na liście nr 2, zaznacz rodzaj z tej listy (gabinet kosmetologiczny lub salon tatuażu) i odznacz gabinet kosmetyczny – `
    + `składka będzie z taryfy „${NAZWA_KAT.kosmetologiczny}”.`);
  const ob = P([ZT, MI], ['kosmetyczny', 'kosmetologiczny']);
  rowne('D47 trycholog: kosmetyczny + kosmetologiczny – zaznaczone obie listy, wystarczy lista nr 2', sedno(ob),
    { stan: 'jedna', wariant: 'obie_listy', lista: 'lista-2', wymagane: ['lista-2'], brakujace: [], kategoria: 'pelny', kategoriaZasady: 'kosmetologiczny' });
  // rodzaj dopisany bez odznaczenia: cena dalej z taryfy pełnej, więc podpowiedź mówi z nazwy, co odznaczyć (poprawka po weryfikacji D50)
  rowne('D47 trycholog: rodzaje z list nr 1 i 2 – powód taryfy pełnej, „odznacz” z nazwą rodzaju i tańsza taryfa', sp(ob),
    'Wszystkie wybrane zabiegi są na liście nr 2, a zaznaczone rodzaje działalności są z list nr 1 i 2, więc składka jest z taryfy pełnej '
    + `„${NAZWA_KAT.pelny}”. Jeśli wszystkie Twoje zabiegi są na liście nr 2, odznacz gabinet kosmetyczny – wystarczy gabinet kosmetologiczny, `
    + `a składka będzie z taryfy „${NAZWA_KAT.kosmetologiczny}”.`);
  rowne('D50: dwa rodzaje spoza listy – oba w „odznacz”', [sp(P([MI], ['kosmetyczny', 'masaz', 'tatuaz'])).includes('odznacz gabinet kosmetyczny i salon masażu – wystarczy salon tatuażu'),
    sp(P([MI], ['kosmetyczny', 'fryzjerski', 'masaz'])).includes('i odznacz gabinet kosmetyczny, salon fryzjerski i salon masażu – składka będzie')], [true, true]);
  rowne('D50: zabieg na listach nr 1 i 2, rodzaje z obu – jedna lista i „odznacz pozostałe”', sp(P([ZT], ['kosmetyczny', 'kosmetologiczny'])),
    `Wybrany zabieg jest na listach nr 1 i 2, a zaznaczone rodzaje działalności są z list nr 1 i 2, więc składka jest z taryfy pełnej „${NAZWA_KAT.pelny}”. `
    + 'Jeśli wszystkie Twoje zabiegi są na jednej z tych list, zostaw zaznaczony rodzaj z tej listy (gabinet kosmetyczny albo gabinet kosmetologiczny) i odznacz pozostałe – składka będzie z jej taryfy.');
  // po odznaczeniu gabinetu kosmetycznego: zgodnie z zasadą – składka z taryfy listy nr 2 (= skladkaOc)
  const zg = P([ZT, MI], ['kosmetologiczny']);
  const sk = O.skladkaOc({ rodzaje: ['kosmetologiczny'], osoby: '1-5', suma: 200000, ochronaPrawna: false, zabiegiAnkieta: [] }, T);
  rowne('D47 trycholog: po odznaczeniu kosmetycznego – zgodny, taryfa „Gabinety kosmetologiczne” = skladkaOc (790 zł)',
    [zg.wariant, zg.kategoria, sk.kategoria, sk.kwota, sp(zg).includes(`„${sk.nazwa}”`)], ['zgodny', 'kosmetologiczny', 'kosmetologiczny', 790, true]);
  // + „Diagnoza skóry głowy i USG włosa” (tylko lista nr 1) → obie listy, taryfa pełna
  rowne('D47 trycholog: + diagnoza skóry głowy → obie listy', O.listyWymagane([ZT, MI, DG], T),
    { stan: 'kilka', opcje: [['lista-1', 'lista-2']], wymagane: ['lista-1', 'lista-2'], liczba: 3 });
  const ki = P([ZT, MI, DG], ['kosmetyczny']);
  rowne('D47 trycholog: + diagnoza, tylko gabinet kosmetyczny – brak rodzaju z listy nr 2, taryfa pełna', sedno(ki),
    { stan: 'kilka', wariant: 'brak_listy', lista: null, wymagane: ['lista-1', 'lista-2'], brakujace: ['lista-2'], kategoria: 'pelny', kategoriaZasady: 'pelny' });
  rowne('D50 trycholog: + diagnoza – zabiegi na różnych listach, taryfa pełna, bez wezwania do dopisania rodzaju', sp(ki),
    `Część wybranych zabiegów jest tylko na liście nr 1, a część – tylko na liście nr 2, więc składka jest z taryfy pełnej „${NAZWA_KAT.pelny}”.`);
  rowne('D50 trycholog: + diagnoza, bez rodzaju – zaznacz rodzaj, składka będzie z taryfy pełnej', sp(P([ZT, MI, DG], [])),
    `Część wybranych zabiegów jest tylko na liście nr 1, a część – tylko na liście nr 2. Zaznacz rodzaj działalności – składka będzie z taryfy pełnej „${NAZWA_KAT.pelny}”.`);
  const ki2 = P([ZT, MI, DG], ['kosmetyczny', 'kosmetologiczny']);
  rowne('D47 trycholog: + diagnoza, rodzaje z obu list – zgodny, taryfa pełna = skladkaOc',
    [ki2.wariant, ki2.kategoria, O.skladkaOc({ rodzaje: ['kosmetyczny', 'kosmetologiczny'], osoby: '1-5', suma: 200000, zabiegiAnkieta: [] }, T).kwota], ['zgodny', 'pelny', 980]);
  // wszystkie zabiegi na obu listach → wystarczy rodzaj z jednej z nich
  rowne('D47: zabiegi na obu listach → dowolna', O.listyWymagane([ZT, DT], T), { stan: 'dowolna', opcje: [['lista-1'], ['lista-2']], wymagane: [], liczba: 2 });
  const dw = P([ZT, DT], []);
  rowne('D47: zabiegi na obu listach, bez rodzaju – „wystarczy rodzaj … z jednej z nich”', [dw.wariant, dw.opcje, /wystarczy rodzaj działalności z\u00a0jednej z\u00a0nich/.test(dw.tekst)],
    ['bez_rodzaju', ['lista-1', 'lista-2'], true]);
  rowne('D47: zabiegi na obu listach, salon masażu – zgodny (lista nr 1)', [P([ZT, DT], ['masaz']).wariant, P([ZT, DT], ['masaz']).kategoriaZasady], ['zgodny', 'kosmetyczny_fryzjerski']);
  rowne('D47: zabiegi na obu listach, rodzaje z obu list – obie_listy, taryfa pełna', [P([ZT], ['masaz', 'tatuaz']).wariant, P([ZT], ['masaz', 'tatuaz']).kategoria], ['obie_listy', 'pelny']);
  // gabinet podologiczny (lista nr 3) jak rodzaj każdej innej listy – decyzja zleceniodawcy nr 4 z 18.11.2026 (Q2, wariant A):
  // o składce decyduje lista zabiegów, nie nazwa gabinetu; cena (skladkaOc) przy gabinecie podologicznym – taryfa pełna
  const PK = zab('Pedicure kosmetyczny');
  rowne('D47: „Pedicure kosmetyczny” tylko na liście nr 1', naListach(PK.id), ['lista-1']);
  for (const [opis, zz, rr, oczek, zawiera] of [
    ['gabinet podologiczny + zabieg tylko z listy nr 1 – zaznacz rodzaj z listy nr 1', [PK], ['podologiczny'],
      { stan: 'jedna', wariant: 'inna_lista', lista: 'lista-1', wymagane: ['lista-1'], brakujace: ['lista-1'], kategoria: 'pelny', kategoriaZasady: 'kosmetyczny_fryzjerski' },
      ['a zaznaczony rodzaj działalności jest z listy nr 3, więc składka jest z taryfy pełnej', 'Jeśli wszystkie Twoje zabiegi są na liście nr 1, zaznacz rodzaj z tej listy (gabinet kosmetyczny, salon fryzjerski lub salon masażu) i odznacz gabinet podologiczny', `składka będzie z taryfy „${NAZWA_KAT.kosmetyczny_fryzjerski}”`]],
    ['gabinet kosmetyczny + gabinet podologiczny + zabieg z listy nr 1 – wystarczy lista nr 1', [PK], ['kosmetyczny', 'podologiczny'],
      { stan: 'jedna', wariant: 'obie_listy', lista: 'lista-1', wymagane: ['lista-1'], brakujace: [], kategoria: 'pelny', kategoriaZasady: 'kosmetyczny_fryzjerski' },
      ['odznacz gabinet podologiczny – wystarczy gabinet kosmetyczny', `„${NAZWA_KAT.kosmetyczny_fryzjerski}”`, 'z list nr 1 i 3', `z taryfy pełnej „${NAZWA_KAT.pelny}”`]],
    ['gabinet podologiczny + zabieg tylko z listy nr 2 – zaznacz rodzaj z listy nr 2', [MI], ['podologiczny'],
      { stan: 'jedna', wariant: 'inna_lista', lista: 'lista-2', wymagane: ['lista-2'], brakujace: ['lista-2'], kategoria: 'pelny', kategoriaZasady: 'kosmetologiczny' },
      ['zaznacz rodzaj z tej listy (gabinet kosmetologiczny lub salon tatuażu) i odznacz gabinet podologiczny', `składka będzie z taryfy „${NAZWA_KAT.kosmetologiczny}”`]],
    ['gabinet podologiczny + zabieg z list nr 1 i 2 – zaznacz rodzaj z jednej z list nr 1 i 2', [ZT], ['podologiczny'],
      { stan: 'dowolna', wariant: 'inna_lista', lista: null, wymagane: [], brakujace: ['lista-1', 'lista-2'], kategoria: 'pelny', kategoriaZasady: null },
      ['Jeśli wszystkie Twoje zabiegi są na jednej z tych list, zaznacz rodzaj z listy nr 1 (gabinet kosmetyczny, salon fryzjerski lub salon masażu) albo nr 2 (gabinet kosmetologiczny lub salon tatuażu) i odznacz gabinet podologiczny', 'składka będzie z jej taryfy']],
    ['gabinet podologiczny + gabinet kosmetyczny + zabieg z list nr 1 i 2 – wystarczy lista nr 1', [ZT], ['podologiczny', 'kosmetyczny'],
      { stan: 'dowolna', wariant: 'obie_listy', lista: null, wymagane: [], brakujace: [], kategoria: 'pelny', kategoriaZasady: 'kosmetyczny_fryzjerski' },
      ['są na liście nr 1, odznacz gabinet podologiczny – wystarczy gabinet kosmetyczny', `„${NAZWA_KAT.kosmetyczny_fryzjerski}”`, 'z list nr 1 i 3']],
    ['gabinet podologiczny + zabiegi tylko z list nr 1 i nr 2 – brak rodzajów z list nr 1 i 2', [MI, DG], ['podologiczny'],
      { stan: 'kilka', wariant: 'brak_listy', lista: null, wymagane: ['lista-1', 'lista-2'], brakujace: ['lista-1', 'lista-2'], kategoria: 'pelny', kategoriaZasady: 'pelny' },
      ['tylko na liście nr 1, a część – tylko na liście nr 2, więc składka jest z taryfy pełnej']],
  ]) {
    const pp = P(zz, rr);
    rowne(`D47: ${opis}`, [sedno(pp), zawiera.every((x) => sp(pp).includes(x)), /niezależnie/.test(pp.tekst)], [oczek, true, false]);
  }
  // ankieta – pierwszeństwo wyceny indywidualnej; podpowiedź jej nie przeczy (bez taryfy)
  const an = P([ZT, MI], ['kosmetyczny'], ['g4-02']);
  rowne('D47: ankieta – wycena indywidualna, bez nazwy taryfy', [an.ankieta, an.kategoria, /indywidualnie/.test(an.tekst), T.kategorie.some((k) => sp(an).includes(`„${k.nazwa}”`))],
    [true, null, true, false]);
  // więcej niż 8 osób i „Wykonuję zabiegi wymagające ankiety…” bez pozycji a–h: wycena indywidualna, więc bez obietnicy składki z taryfy
  // (poprawka po weryfikacji D50)
  for (const [opis, inne, ind, zdanie] of [['więcej niż 8 osób', { osoby: '9+' }, 'osoby', 'Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia na podstawie ankiety.'],
    ['„Wykonuję…” bez pozycji a–h', { ankietaBezPozycji: true }, 'ankieta', 'Przy zabiegach wymagających ankiety składkę ustala indywidualnie ubezpieczyciel.'],
    ['ankieta przed liczbą osób', { ankietaBezPozycji: true, osoby: '9+' }, 'ankieta', 'Przy zabiegach wymagających ankiety składkę ustala indywidualnie ubezpieczyciel.']]) {
    const pi = P([MI], ['kosmetyczny'], [], inne);
    rowne(`D50: ${opis} – podpowiedź bez taryfy`, [pi.wariant, pi.indywidualna, pi.ankieta, pi.kategoria, sp(pi)],
      ['inna_lista', ind, ind === 'ankieta', null, 'Wybrany zabieg jest na liście nr 2 – rodzaj działalności z tej listy: gabinet kosmetologiczny lub salon tatuażu. ' + zdanie]);
  }
  rowne('D50: do 8 osób – podpowiedź jak bez liczby osób', [P([MI], ['kosmetyczny'], [], { osoby: '6-8' }), P([MI], ['kosmetyczny'], [], { osoby: null })], [P([MI], ['kosmetyczny']), P([MI], ['kosmetyczny'])]);
  // lista nr 3 (podologia; Q1 – decyzja zleceniodawcy z 18.11.2026): rodzaj działalności z tej listy – gabinet podologiczny, taryfa pełna
  const PP = zab('Pedicure podologiczny (medyczny) całościowy'), OZ = zab('Ozonoterapia');
  rowne('Q1: pozycje listy nr 3 tylko na liście nr 3', [PP, OZ].map((z) => naListach(z.id)), [['lista-3'], ['lista-3']]);
  rowne('Q1: lista nr 3 → jedna', O.listyWymagane([PP, OZ], T), { stan: 'jedna', opcje: [['lista-3']], wymagane: ['lista-3'], liczba: 2 });
  const p3 = P([PP], []);
  rowne('Q1: zabieg z listy nr 3, bez rodzaju – zaznacz gabinet podologiczny, taryfa pełna', [sedno(p3), sp(p3).includes('Zaznacz rodzaj działalności z tej listy (gabinet podologiczny)'), sp(p3).includes(`taryfy pełnej „${NAZWA_KAT.pelny}”`)],
    [{ stan: 'jedna', wariant: 'bez_rodzaju', lista: 'lista-3', wymagane: ['lista-3'], brakujace: ['lista-3'], kategoria: null, kategoriaZasady: 'pelny' }, true, true]);
  const p3z = P([PP], ['podologiczny']);
  rowne('Q1: zabieg z listy nr 3 + gabinet podologiczny – zgodny, taryfa pełna = skladkaOc (980 zł)',
    [p3z.wariant, p3z.kategoria, p3z.kategoriaZasady, /wystarczy|niezależnie/.test(p3z.tekst), sp(p3z).includes(`„${NAZWA_KAT.pelny}”`),
      O.skladkaOc({ rodzaje: ['podologiczny'], osoby: '1-5', suma: 200000, zabiegiAnkieta: [] }, T).kwota], ['zgodny', 'pelny', 'pelny', false, true, 980]);
  const p3k = P([PP], ['kosmetyczny']);
  rowne('Q1: zabieg z listy nr 3 + tylko gabinet kosmetyczny – inna lista, zaznacz gabinet podologiczny', [p3k.wariant, p3k.brakujace, sp(p3k).includes('zaznacz rodzaj z tej listy (gabinet podologiczny) i odznacz gabinet kosmetyczny – taryfa będzie ta sama.'), p3k.kategoria],
    ['inna_lista', ['lista-3'], true, 'pelny']);
  const p3kk = P([PP], ['kosmetyczny', 'kosmetologiczny']);
  rowne('Q1: rodzaje z list nr 1 i 2 przy zabiegu z listy nr 3 – „z list nr 1 i 2” (trzy listy: bez „obu”)', [p3kk.wariant, sp(p3kk).includes('z list nr 1 i 2'), /obu/.test(p3kk.tekst)], ['inna_lista', true, false]);
  const p3o = P([PP], ['podologiczny', 'kosmetyczny']);
  rowne('Q1: gabinet podologiczny + gabinet kosmetyczny przy zabiegu z listy nr 3 – obie_listy, taryfa pełna, bez odznaczania', [p3o.wariant, p3o.kategoria, sp(p3o).includes('z list nr 1 i 3'), sp(p3o).endsWith('wystarczy gabinet podologiczny – taryfa będzie ta sama.')], ['obie_listy', 'pelny', true, true]);
  const p31 = P([PP, DG], ['kosmetyczny']);
  rowne('Q1: zabieg z listy nr 3 + zabieg tylko z listy nr 1, gabinet kosmetyczny – brak rodzaju z listy nr 3', [sedno(p31), sp(p31).includes('tylko na liście nr 1, a część – tylko na liście nr 3, więc składka jest z taryfy pełnej')],
    [{ stan: 'kilka', wariant: 'brak_listy', lista: null, wymagane: ['lista-1', 'lista-3'], brakujace: ['lista-3'], kategoria: 'pelny', kategoriaZasady: 'pelny' }, true]);
  const p31p = P([PP, DG], ['podologiczny']);
  rowne('Q1: zabieg z listy nr 3 + zabieg tylko z listy nr 1, gabinet podologiczny – brak rodzaju z listy nr 1', [sedno(p31p), p31p.tekst === p31.tekst, /Brakuje|Zaznacz|zaznacz/.test(p31p.tekst)],
    [{ stan: 'kilka', wariant: 'brak_listy', lista: null, wymagane: ['lista-1', 'lista-3'], brakujace: ['lista-1'], kategoria: 'pelny', kategoriaZasady: 'pelny' }, true, false]);
  rowne('Q1: zabieg z listy nr 3 + zabieg tylko z listy nr 1, gabinety kosmetyczny i podologiczny – zgodny, taryfa pełna', [P([PP, DG], ['kosmetyczny', 'podologiczny']).wariant, P([PP, DG], ['kosmetyczny', 'podologiczny']).kategoria], ['zgodny', 'pelny']);
  // zabieg z listy nr 3 i zabieg z list nr 1 i 2 – dwie opcje: lista nr 3 i jedna z list nr 1 i 2
  rowne('Q1: lista nr 3 + zabieg z list nr 1 i 2 → kilka, wspólna lista nr 3', O.listyWymagane([PP, ZT], T),
    { stan: 'kilka', opcje: [['lista-1', 'lista-3'], ['lista-2', 'lista-3']], wymagane: ['lista-3'], liczba: 2 });
  const p3d = P([PP, ZT], []);
  rowne('Q1: lista nr 3 + zabieg z list nr 1 i 2, bez rodzaju – różne listy, składka będzie z taryfy pełnej', [p3d.wariant, sp(p3d)],
    ['bez_rodzaju', `Wybrane zabiegi są na różnych listach. Zaznacz rodzaj działalności – składka będzie z taryfy pełnej „${NAZWA_KAT.pelny}”.`]);
  // sam gabinet podologiczny: obie opcje równie bliskie – brakuje rodzaju z jednej z list nr 1 i 2 (nie wskazujemy jednej z nich)
  const p3dp = P([PP, ZT], ['podologiczny']);
  rowne('Q1: lista nr 3 + zabieg z list nr 1 i 2, gabinet podologiczny – brak rodzaju z jednej z list nr 1 i 2', [p3dp.wariant, p3dp.brakujace, sp(p3dp)],
    ['brak_listy', ['lista-1', 'lista-2'], `Wybrane zabiegi są na różnych listach, więc składka jest z taryfy pełnej „${NAZWA_KAT.pelny}”.`]);
  rowne('Q1: lista nr 3 + zabieg z list nr 1 i 2, ankieta – „z listy nr 3 i z jednej z list nr 1 i 2”', sp(P([PP, ZT], [], ['g4-01'])).includes('z listy nr 3 i z jednej z list nr 1 i 2'), true);
  rowne('D50: trzy listy – „tylko na liście nr 1, część – tylko na liście nr 2, a część – tylko na liście nr 3”', sp(P([MI, DG, PP], ['kosmetyczny'])),
    `Część wybranych zabiegów jest tylko na liście nr 1, część – tylko na liście nr 2, a część – tylko na liście nr 3, więc składka jest z taryfy pełnej „${NAZWA_KAT.pelny}”.`);
  rowne('Q1: lista nr 3 + zabieg z list nr 1 i 2, gabinet kosmetologiczny – brak rodzaju z listy nr 3 (cel: listy nr 2 i 3)', [P([PP, ZT], ['kosmetologiczny']).wariant, P([PP, ZT], ['kosmetologiczny']).brakujace, P([PP, ZT], ['kosmetologiczny']).kategoria === 'pelny'],
    ['brak_listy', ['lista-3'], true]);
  rowne('Q1: lista nr 3 + zabieg z list nr 1 i 2, ankieta – bez taryfy', [/indywidualnie/.test(P([PP, ZT], [], ['g4-01']).tekst), T.kategorie.some((k) => sp(P([PP, ZT], [], ['g4-01'])).includes(`„${k.nazwa}”`))], [true, false]);
  // dwie listy w T → „obu listach”; trzy → numery („na listach nr 1 i 2”)
  rowne('Q1: zabiegi z list nr 1 i 2 przy trzech listach – „na listach nr 1 i 2”', sp(P([ZT, DT], [])).startsWith('Wszystkie wybrane zabiegi są na listach nr 1 i 2'), true);
  // format zabiegów: dane strony (#zabiegi-data – pole listy) = JSON v2 (pozycje[].lista)
  const jakStrona = (z) => ({ id: z.id, slug: z.slug, nazwa: z.nazwa, listy: z.pozycje.map((x) => x.lista) });
  rowne('D47: listy z #zabiegi-data = pozycje z JSON v2', P([ZT, MI, DG].map(jakStrona), ['kosmetyczny']), P([ZT, MI, DG], ['kosmetyczny']));
  // czysta funkcja: wejście bez zmian (podpowiedź nigdy nie zmienia zaznaczeń)
  const wej = { zabiegi: [jakStrona(ZT), jakStrona(MI)], rodzaje: ['kosmetyczny', 'kosmetologiczny'], zabiegiAnkieta: [] };
  const kopia = JSON.stringify(wej);
  O.podpowiedzList(wej, T);
  rowne('D47: podpowiedzList nie zmienia wejścia', JSON.stringify(wej), kopia);
  liczba++;
  try { O.podpowiedzList({ zabiegi: [ZT], rodzaje: [] }, { regula_kategorii: { lista_1: [] } }); bledy.push('podpowiedzList bez T.regula_kategorii.listy: brak TypeError'); }
  catch (e) { if (!(e instanceof TypeError)) bledy.push(`podpowiedzList bez T.regula_kategorii.listy: ${e}`); }
}
// --- D50: zabieg z innej listy → taryfa pełna (kolumna 3) – kwoty wpisane wprost (wyniki zapowiedziane zleceniodawcy) ---
{
  const PP = zab('Pedicure podologiczny (medyczny) całościowy'), MA = zab('Manicure');
  const S = (rodzaje, zabiegi, inne) => O.skladkaOc(Object.assign({ rodzaje, osoby: '1-5', suma: 200000, ochronaPrawna: false, zabiegiAnkieta: [], zabiegi }, inne), T);
  for (const [opis, rr, zz, inne, kwota, kat, powod] of [
    ['gabinet kosmetyczny bez zabiegów', ['kosmetyczny'], [], {}, 500, 'kosmetyczny_fryzjerski', []],
    ['gabinet kosmetyczny + zabieg tylko z listy nr 2 (było 500 zł)', ['kosmetyczny'], [MI], {}, 980, 'pelny', [MI]],
    ['gabinet kosmetologiczny + zabieg tylko z listy nr 1 (było 790 zł)', ['kosmetologiczny'], [DG], {}, 980, 'pelny', [DG]],
    ['suma 100 000 zł', ['kosmetyczny'], [MI], { suma: 100000 }, 850, 'pelny', [MI]],
    ['suma 300 000 zł', ['kosmetyczny'], [MI], { suma: 300000 }, 1250, 'pelny', [MI]],
    ['6–8 osób – dopłata 25% od stawki z kolumny 3', ['kosmetyczny'], [MI], { osoby: '6-8' }, 1225, 'pelny', [MI]],
    ['ochrona prawna', ['kosmetyczny'], [MI], { ochronaPrawna: true }, 1072, 'pelny', [MI]],
    ['6–8 osób i ochrona prawna', ['kosmetyczny'], [MI], { osoby: '6-8', ochronaPrawna: true }, 1317, 'pelny', [MI]],
    ['zabieg z listy nr 3 przy gabinecie kosmetycznym', ['kosmetyczny'], [PP], {}, 980, 'pelny', [PP]],
    ['zabieg z listy nr 1 przy gabinecie podologicznym – pełna już z rodzaju', ['podologiczny'], [DG], {}, 980, 'pelny', []],
    ['zabieg na obu listach nie podnosi składki – gabinet kosmetyczny', ['kosmetyczny'], [MA], {}, 500, 'kosmetyczny_fryzjerski', []],
    ['zabieg na obu listach nie podnosi składki – gabinet kosmetologiczny', ['kosmetologiczny'], [MA], {}, 790, 'kosmetologiczny', []],
    ['zabieg z list nr 1 i 2 przy gabinecie podologicznym – pełna już z rodzaju', ['podologiczny'], [MA], {}, 980, 'pelny', []],
    ['trycholog: wszystko na liście nr 2, gabinet kosmetologiczny', ['kosmetologiczny'], [ZT, MI], {}, 790, 'kosmetologiczny', []],
    ['dwa zabiegi z różnych list, gabinet kosmetyczny', ['kosmetyczny'], [DG, MI], {}, 980, 'pelny', [MI]],
    ['trzy zabiegi, dwa z innych list – powód w kolejności wejścia', ['kosmetyczny'], [PP, DG, MI], {}, 980, 'pelny', [PP, MI]],
    ['rodzaje z list nr 1 i 2 – pełna z rodzajów (D45), bez powodu z zabiegów', ['kosmetyczny', 'kosmetologiczny'], [MI, PP], {}, 980, 'pelny', []],
    ['pozycja a–h przekazana jako zabieg (bez list nr 1–3) – pomijana', ['kosmetyczny'], [zab('Toksyna botulinowa')], {}, 500, 'kosmetyczny_fryzjerski', []],
  ]) {
    const w = S(rr, zz, inne);
    rowne(`D50: ${opis}`, [w.stan, w.kwota, w.kategoria, w.nazwa, w.zabiegiZInnejListy.map((z) => z.id)], ['kwota', kwota, kat, NAZWA_KAT[kat], powod.map((z) => z.id)]);
  }
  rowne('D50: opis i opis do CRM – format bez zmian, stawka z kolumny 3', [S(['kosmetyczny'], [MI]).opis.replace(/\u00a0/g, ' '), S(['kosmetyczny'], [MI], { osoby: '6-8', ochronaPrawna: true }).opisCrm],
    [`${NAZWA_KAT.pelny}, suma 200 000 zł: 980 zł`, `${NAZWA_KAT.pelny}, suma 200.000 zł: 980 zł, +25% (6–8 osób), +92 zł ochrona prawna`]);
  // pierwszeństwo wyceny indywidualnej; braki danych – kategoria i powód jak przy kwocie; bez rodzaju – brak wyniku
  const i9 = S(['kosmetyczny'], [MI], { osoby: '9+' }), an = S(['kosmetyczny'], [MI], { zabiegiAnkieta: ['g4-02'] });
  rowne('D50: więcej niż 8 osób – wycena indywidualna z taryfą pełną', [i9.stan, i9.powodKlucz, i9.kategoria, i9.zabiegiZInnejListy.length], ['indywidualna', 'osoby', 'pelny', 1]);
  rowne('D50: ankieta – wycena indywidualna bez kategorii', [an.stan, an.powodKlucz, an.kategoria, 'zabiegiZInnejListy' in an], ['indywidualna', 'ankieta', null, false]);
  for (const [pole, inne] of [['osoby', { osoby: null }], ['suma', { suma: null }]]) {
    const w = S(['kosmetyczny'], [MI], inne);
    rowne(`D50: brak pola ${pole} – kategoria pełna i powód`, [w.stan, w.pole, w.kategoria, w.zabiegiZInnejListy.map((z) => z.id)], ['brak', pole, 'pelny', [MI.id]]);
  }
  rowne('D50: bez rodzaju działalności – brak wyniku, zabieg nic nie zmienia', S([], [MI]), S([], []));
  // zabiegiZInnejListy: wszystkie rekordy z innej listy, także przy taryfie pełnej z rodzajów; bez rodzaju – []
  rowne('D50: zabiegiZInnejListy', [O.zabiegiZInnejListy(['kosmetyczny'], [MA, MI, DG, PP], T).map((z) => z.id), O.zabiegiZInnejListy(['podologiczny'], [MI, PP], T).map((z) => z.id), O.zabiegiZInnejListy([], [MI], T)],
    [[MI.id, PP.id], [MI.id], []]);
  // rekordy strony (pole listy) = rekordy z JSON (pozycje[].lista); wejście bez zmian
  const jakStrona = (z) => ({ id: z.id, nazwa: z.nazwa, listy: z.pozycje.map((x) => x.lista) });
  rowne('D50: rekord z #zabiegi-data = rekord z JSON', S(['kosmetyczny'], [jakStrona(MI)]).kwota, 980);
  const wej = { rodzaje: ['kosmetyczny'], osoby: '1-5', suma: 200000, zabiegiAnkieta: [], zabiegi: [jakStrona(DG), jakStrona(MI)] }, kopia = JSON.stringify(wej);
  O.skladkaOc(wej, T);
  rowne('D50: skladkaOc nie zmienia wejścia', JSON.stringify(wej), kopia);
  // sam identyfikator zamiast rekordu – TypeError (bez list składka byłaby po cichu za niska)
  // to samo z rekordem bez list – np. { id, listy: z.listy } zbudowany z rekordu zabiegi-oc-beauty.json, który ma pozycje[].lista (poprawka
  // po weryfikacji: wcześniej 500 zł zamiast 980 zł, bez błędu)
  for (const zl of ['g2-16', null, { id: 'g2-16' }, { id: 'g2-16', listy: undefined }, { id: 'g2-16', listy: [] }, { id: 'g2-16', pozycje: [] }]) {
    for (const [opis, fn] of [['skladkaOc', () => S(['kosmetyczny'], [zl])], ['kategoria', () => O.kategoria(['kosmetyczny'], T, [zl])], ['podpowiedzList', () => P([zl], ['kosmetyczny'])]]) {
      liczba++;
      const co = `D50: ${opis} z zabiegiem ${JSON.stringify(zl)} (bez list)`;
      try { fn(); bledy.push(`${co}: brak TypeError`); } catch (e) { if (!(e instanceof TypeError)) bledy.push(`${co}: ${e}`); }
    }
  }
  // każdy zabieg z list nr 1–3 × każdy pojedynczy rodzaj działalności (6): kwota z taryfy listy rodzaju albo z kolumny 3
  const KW = { 'lista-1': 500, 'lista-2': 790, 'lista-3': 980 }, zle = [];
  let par = 0;
  for (const z of Z.zabiegi) {
    const l = naListach(z.id).filter((x) => LISTY_PROGRAMU.includes(x));
    if (!l.length) continue;
    for (const r of Object.keys(RODZ_LISTY)) {
      par++;
      const w = S([r], [z]), ma = l.includes(RODZ_LISTY[r]) ? KW[RODZ_LISTY[r]] : 980;
      if (w.kwota !== ma) zle.push(`${r} + ${z.id}: ${w.kwota} ≠ ${ma}`);
    }
  }
  rowne('D50: każdy zabieg z list × każdy rodzaj działalności', [par > 600, zle.slice(0, 5)], [true, []]);
}
// przegląd: 64 zestawy rodzajów × 256 zestawów zabiegów × 4 tryby (kwota, ankieta, „Wykonuję…” bez pozycji, więcej niż 8 osób) – stan z niezależnej reguły (zapisanej tu wprost), kategoria
// = skladkaOc, nazwy taryf w tekście tylko te, które wynikają z zaznaczeń albo z zasady (podpowiedź nie przeczy cenie), polska typografia
{
  const PULA = [ZT, MI, DG, DT, DP, zab('Manicure'), zab('Microblading'), zab('Pedicure podologiczny (medyczny) całościowy')];
  const LISTY = R.listy.map((l) => l.lista);
  const RODZ = T.rodzaje_gabinetu.map((r) => r.klucz);
  // rodzaj działalności → lista zabiegów: RODZ_LISTY zapisane wprost (decyzja zleceniodawcy nr 4, Q2 – wariant A; niezależnie od regula_kategorii)
  rowne('D47 przegląd: rodzaje → listy (zapis wprost) obejmują wszystkie rodzaje z taryfy', Object.keys(RODZ_LISTY).sort(), [...RODZ].sort());
  const PELNA_TXT = /taryf\w* pełn/;
  const zle = [];
  let n = 0, wskazowki = 0;
  for (let mz = 0; mz < (1 << PULA.length); mz++) {
    const zz = PULA.filter((_, i) => mz & (1 << i));
    // stan z reguły zapisanej wprost: ile list obejmuje wszystkie wybrane zabiegi (0 – kilka list, 1 – jedna, więcej – dowolna)
    const obejmuja = LISTY.filter((k) => zz.every((z) => naListach(z.id).includes(k))).length;
    const stanOcz = !zz.length ? 'brak' : obejmuja > 1 ? 'dowolna' : obejmuja === 1 ? 'jedna' : 'kilka';
    const tylko3 = zz.length > 0 && zz.every((z) => naListach(z.id).includes('lista-3'));   // zabiegi tylko z listy nr 3
    for (let mr = 0; mr < 64; mr++) {
      const rr = RODZ.filter((_, i) => mr & (1 << i));
      // ind – powód wyceny indywidualnej w tym trybie: podpowiedź jest wtedy bez taryfy; ank – pozycje a–h
      for (const [ank, ind, inne] of [[[], null, {}], [['g4-02'], 'ankieta', {}], [[], 'ankieta', { ankietaBezPozycji: true }], [[], 'osoby', { osoby: '9+' }]]) {
        n++;
        const p = P(zz, rr, ank, inne);
        const s = O.skladkaOc({ rodzaje: rr, osoby: '1-5', suma: 200000, ochronaPrawna: false, zabiegiAnkieta: ank, zabiegi: zz }, T);
        const opis = `${zz.map((z) => z.id).join('+') || '—'} | ${rr.join('+') || '—'}${ind ? ` | ${ind}${ank.length ? '' : ' bez pozycji a–h'}` : ''}`;
        const e = [];
        if (p.stan !== stanOcz) e.push(`stan ${p.stan} ≠ ${stanOcz}`);
        if ((p.tekst === '') !== (p.stan === 'brak')) e.push('tekst pusty ≠ brak zabiegów');
        const nazwy = T.kategorie.filter((k) => sp(p).includes(`„${k.nazwa}”`)).map((k) => k.klucz);
        const katCena = s.stan === 'kwota' ? s.kategoria : s.stan === 'brak' && s.pole !== 'rodzaje' ? s.kategoria : null;
        if (p.kategoria !== (ind ? null : katCena)) e.push(`kategoria ${p.kategoria} ≠ skladkaOc ${katCena}`);
        if (p.indywidualna !== ind || p.ankieta !== (ind === 'ankieta')) e.push(`powód wyceny indywidualnej ${p.indywidualna} ≠ ${ind}`);
        // D50: kategoria i powód ze skladkaOc = reguła zapisana wprost; kwota przy sumie 200 000 zł, do 5 osób – z tej kategorii
        const ids = zz.map((z) => z.id), katReg = ank.length ? null : kategoriaD50(rr, ids);
        if (katCena !== katReg) e.push(`skladkaOc ${katCena} ≠ reguła D50 ${katReg}`);
        if (s.stan === 'kwota' && s.kwota !== { kosmetyczny_fryzjerski: 500, kosmetologiczny: 790, pelny: 980 }[katReg]) e.push(`kwota ${s.kwota} ≠ taryfa ${katReg}`);
        if (s.stan === 'kwota' && JSON.stringify(s.zabiegiZInnejListy.map((z) => z.id)) !== JSON.stringify(powodD50(rr, ids))) e.push('zabiegiZInnejListy ≠ reguła D50');
        // D50: zabieg z innej listy podnosi taryfę – podpowiedź mówi „więc składka jest z taryfy pełnej”
        if (!ind && s.stan === 'kwota' && s.zabiegiZInnejListy.length && !/więc składka jest z taryfy pełnej „/.test(sp(p))) e.push('taryfa pełna przez zabieg z innej listy bez wyjaśnienia w podpowiedzi');
        // D50: podpowiedź z tańszą taryfą mówi, co zaznaczyć (nazwy rodzajów), a po wykonaniu wskazówki skladkaOc daje dokładnie tę taryfę
        if (!ind && p.kategoria === 'pelny' && ['jedna', 'dowolna'].includes(p.stan) && p.kategoriaZasady !== 'pelny') {
          wskazowki++;
          // co odznaczyć – z nazwy każdy zaznaczony rodzaj spoza listy (przy wyborze jednej z kilku list: „odznacz pozostałe”)
          const zdj = sp(p).split('odznacz ')[1] || '', cel = p.stan === 'jedna' ? [p.lista] : p.wariant === 'obie_listy' ? p.opcje.filter((k) => rr.some((r) => RODZ_LISTY[r] === k)) : [];
          const doOdzn = rr.filter((r) => !cel.includes(RODZ_LISTY[r])).map((r) => T.rodzaje_gabinetu.find((x) => x.klucz === r).nazwa).map((x) => x[0].toLowerCase() + x.slice(1));
          if (cel.length > 1 ? !zdj.startsWith('pozostałe') : !doOdzn.length || doOdzn.some((x) => !zdj.split(' – ')[0].includes(x))) e.push(`bez „odznacz” z nazwami: ${doOdzn}`);
          const cele = p.stan === 'jedna' ? [p.lista] : p.wariant === 'inna_lista' ? p.brakujace : p.opcje.filter((k) => rr.some((r) => RODZ_LISTY[r] === k));
          for (const k of cele) {
            // obie_listy – zostają zaznaczone rodzaje z tej listy (reszta odznaczona); inna_lista – zamiast nich dowolny rodzaj z tej listy
            const zListy = Object.keys(RODZ_LISTY).filter((r) => RODZ_LISTY[r] === k && (p.wariant !== 'obie_listy' || rr.includes(r)));
            const nazwyR = zListy.map((r) => T.rodzaje_gabinetu.find((x) => x.klucz === r).nazwa).map((x) => x[0].toLowerCase() + x.slice(1));
            if (nazwyR.some((x) => !sp(p).includes(x))) e.push(`wskazówka bez nazwy rodzaju z ${k}: ${nazwyR}`);
            const tansza = k === 'lista-1' ? 'kosmetyczny_fryzjerski' : 'kosmetologiczny';
            for (const nowe of p.wariant === 'obie_listy' ? [zListy] : zListy.map((r) => [r])) {
              const po = O.skladkaOc({ rodzaje: nowe, osoby: '1-5', suma: 200000, ochronaPrawna: false, zabiegiAnkieta: [], zabiegi: zz }, T);
              if (po.kategoria !== tansza || po.zabiegiZInnejListy.length) e.push(`po wskazówce (${nowe}) ${po.kategoria} ≠ ${tansza}`);
              if (p.kategoriaZasady && po.kategoria !== p.kategoriaZasady) e.push(`po wskazówce ${po.kategoria} ≠ taryfa z podpowiedzi ${p.kategoriaZasady}`);
            }
          }
          if (p.kategoriaZasady && !nazwy.includes(p.kategoriaZasady)) e.push('tańsza taryfa bez nazwy w podpowiedzi');
        }
        const wolno = [p.kategoria, p.kategoriaZasady].filter(Boolean);
        if (nazwy.some((k) => !wolno.includes(k))) e.push(`taryfy w tekście ${nazwy} spoza ${wolno}`);
        // Q11 (22.12.2026): przy więcej niż 8 osobach zdanie mówi, na jakiej podstawie ERGO Hestia ustala składkę
        const kto = ind === 'osoby' ? /składkę ustala ERGO Hestia na podstawie ankiety\./ : /składkę ustala indywidualnie ubezpieczyciel\./;
        if (ind && (nazwy.length || /taryf|składka (?:jest|będzie)/.test(p.tekst) || !kto.test(sp(p))) && p.stan !== 'brak') e.push('wycena indywidualna: taryfa albo obietnica składki w tekście, albo brak wyceny indywidualnej');
        if (ind && p.stan !== 'brak' && /więcej niż 8/.test(sp(p)) !== (ind === 'osoby')) e.push(`powód w tekście ≠ ${ind}`);
        if (PELNA_TXT.test(sp(p)) !== nazwy.includes('pelny')) e.push('„taryfa pełna” bez nazwy pełnej taryfy albo odwrotnie');
        if (!ind && ['zgodny', 'obie_listy'].includes(p.wariant) && !nazwy.includes(p.kategoria)) e.push(`wariant ${p.wariant} bez taryfy z ceny`);
        if (!ind && p.wariant === 'zgodny' && p.stan === 'jedna' && p.kategoria !== p.kategoriaZasady) e.push('zgodny, ale taryfa ≠ taryfa listy');
        // gabinet podologiczny (lista nr 3) jak rodzaj każdej innej listy (decyzja nr 4): bez wyjątku „niezależnie od list zabiegów”
        if (!['bez_rodzaju', 'zgodny', 'obie_listy', 'inna_lista', 'brak_listy', null].includes(p.wariant)) e.push(`wariant ${p.wariant} spoza zasady jednej listy`);
        if (/niezależnie/.test(p.tekst)) e.push('„niezależnie od list” – wyjątek sprzeczny z zasadą jednej listy');
        // wariant z reguły zapisanej wprost: listy zaznaczonych rodzajów (słownie) wobec list wymaganych przez zabiegi
        const zaz = LISTY.filter((k) => rr.some((r) => RODZ_LISTY[r] === k));
        if (p.stan === 'jedna' || p.stan === 'dowolna') {
          const pasuja = LISTY.filter((k) => zz.every((z) => naListach(z.id).includes(k)));
          const w = !zaz.length ? 'bez_rodzaju' : !zaz.some((k) => pasuja.includes(k)) ? 'inna_lista' : zaz.length > 1 ? 'obie_listy' : 'zgodny';
          if (p.wariant !== w) e.push(`wariant ${p.wariant} ≠ ${w} z reguły`);
          if (w === 'inna_lista' && !ind && !/, zaznacz rodzaj z (?:tej )?listy .* i odznacz /.test(sp(p))) e.push('inna lista bez „zaznacz rodzaj z tej listy (…) i odznacz …”');
        }
        if (p.brakujace.some((k) => zaz.includes(k))) e.push(`brakująca lista ${p.brakujace} wśród zaznaczonych ${zaz}`);
        // D50: przy zabiegach z różnych list cena już jest z taryfy pełnej – bez wezwania do dopisania brakującego rodzaju
        if (p.stan === 'kilka' && rr.length && !ind && (p.kategoria !== 'pelny' || /Brakuje|[Zz]aznacz /.test(p.tekst))) e.push('kilka list: taryfa ≠ pełna albo wezwanie do dopisania rodzaju');
        // cena z taryfy pełnej, a zasada daje tańszą taryfę (albo wybór listy) – podpowiedź wskazuje drogę (wyżej), a tylko wtedy każe coś odznaczyć
        if (/odznacz /.test(p.tekst) && (ind || p.kategoria !== 'pelny' || p.kategoriaZasady === 'pelny' && p.wariant !== 'inna_lista')) e.push('„odznacz” bez wpływu na taryfę');
        if (rr.includes('podologiczny') && tylko3 && !['zgodny', 'obie_listy'].includes(p.wariant)) e.push('lista nr 3 z gabinetem podologicznym: wariant ≠ zgodny / obie_listy');
        if (tylko3 && !rr.includes('podologiczny') && rr.length && p.wariant !== 'inna_lista') e.push('lista nr 3 bez gabinetu podologicznego: wariant ≠ inna_lista');
        if (p.stan !== 'brak' && zz.some((z) => naListach(z.id).includes('lista-3')) && p.kategoriaZasady !== 'pelny') e.push('zabieg z listy nr 3 bez taryfy pełnej w zasadzie');
        if (/obu list/.test(p.tekst)) e.push('„obu list” przy trzech listach');
        // zasada jednej listy: rodzaje tylko z wymaganej listy dają taryfę tej listy (stan jedna) – zgodnie z ceną
        if (p.stan === 'jedna') {
          const grupa = R.listy.find((l) => l.lista === p.lista).grupa;
          if (O.kategoria(R[grupa], T) !== p.kategoriaZasady) e.push('kategoriaZasady ≠ taryfa listy');
        }
        if (p.stan === 'kilka' && p.kategoriaZasady !== 'pelny') e.push('kilka list bez taryfy pełnej');
        // typografia: twarda spacja po jednoliterowych wyrazach, przed półpauzą i po „nr”
        if (/(^|[\s(„])[aiouwzAIOUWZ] /.test(p.tekst) || / –/.test(p.tekst) || /\bnr /.test(p.tekst)) e.push('typografia: ' + p.tekst);
        if (e.length) zle.push(opis + ': ' + e.join('; '));
      }
    }
  }
  liczba++;
  if (zle.length) bledy.push(`D47 przegląd (${zle.length} z ${n}):\n  ` + zle.slice(0, 15).join('\n  '));
  rowne('D47 przegląd: liczba kombinacji', n, 256 * 64 * 4);
  rowne('D50 przegląd: są podpowiedzi z tańszą taryfą (sprawdzone wskazówki)', wskazowki > 500, true);
}
// --- D50, poprawki po weryfikacji: test mutacyjny – każda zmiana w źródle funkcji musi dać inny wynik co najmniej jednego przypadku ---
{
  const zrodlo = fs.readFileSync(path.join(SN, 'oc-skladka.js'), 'utf8');
  const z = (src) => { const m = { exports: {} }; new Function('module', 'exports', 'self', src)(m, m.exports, undefined); return m.exports; };
  const przypadki = (F_) => [
    [[MI], ['kosmetyczny'], {}], [[MI], ['kosmetyczny', 'kosmetologiczny'], {}], [[ZT], ['kosmetyczny', 'kosmetologiczny'], {}], [[ZT], ['podologiczny'], {}],
    [[MI], ['kosmetyczny'], { osoby: '9+' }], [[MI], ['kosmetyczny'], { ankietaBezPozycji: true }], [[{ id: 'g2-16' }], ['kosmetyczny'], {}], [[{ id: 'g2-16', listy: undefined, pozycje: [] }], ['kosmetyczny'], {}]
  ].map(([zabiegi, rodzaje, inne]) => { try { return F_.podpowiedzList(Object.assign({ zabiegi, rodzaje, zabiegiAnkieta: [] }, inne), T).tekst; } catch (e) { return e instanceof TypeError ? 'TypeError' : String(e); } });
  const wzor = JSON.stringify(przypadki(O));
  rowne('MUTACJE_D50: przypadki z „odznacz”, bez taryfy i z TypeError', [przypadki(O).slice(0, 4).every((t) => /odznacz /.test(t)), przypadki(O).slice(4, 6).every((t) => !/taryf/.test(t)), przypadki(O).slice(6)], [true, true, ['TypeError', 'TypeError']]);
  for (const [opis, a, b] of [
    ['inna_lista bez „odznacz”', "+ odznacz() + NB + '– ' + (out", "+ NB + '– ' + (out"],
    ['obie_listy bez „odznacz”', ": odznacz(k) + NB + '– wystarczy '", ": 'wystarczy '"],
    ['obie_listy (listy do wyboru) bez „odznacz pozostałe”', "+ 'odznacz pozostałe' +", '+'],
    ['odznacz także rodzaje z wymaganej listy', '(!k || R[lista(k).grupa].indexOf(r.klucz) < 0)', 'true'],
    ['więcej niż 8 osób z taryfą', "odp.osoby === '9+' ? 'osoby' : null", 'null'],
    ['„Wykonuję…” bez pozycji z taryfą', '|| odp.ankietaBezPozycji === true', ''],
    ['rekord bez list przepuszczony', "throw new TypeError('Zabieg bez list (listy albo pozycje[].lista): ' + (z && z.id ? z.id : z));", 'return [];']
  ]) {
    liczba++;
    if (zrodlo.split(a).length !== 2) bledy.push(`MUTACJE_D50: „${opis}” – brak punktu zaczepienia (zmienione źródło?)`);
    else if (JSON.stringify(przypadki(z(zrodlo.replace(a, () => b)))) === wzor) bledy.push(`MUTACJE_D50: „${opis}” – nie wykryto`);
  }
}

// --- Q14: wariant bez działalności gospodarczej (Aneks nr 5 pkt 3; decyzje zleceniodawcy z 21.12.2026 – 00, Q14) ---
// Decyzja zapisana tu wprost (niezależnie od taryfy): „350 zł rocznie, suma gwarancyjna 50.000 zł”, ochrona prawna „jak w OC gabinetu:
// 92 zł” (razem 442 zł), „listy nr 1 i 2”, lista nr 3 (podologia) nieobjęta, a–h – ankieta i wycena indywidualna.
let q14 = 0;
{
  const A5 = JSON.parse(fs.readFileSync(path.join(SN, 'aneks-5-wa50-003353-24-a.json'), 'utf8'));
  const pkt3 = A5.punkty.find((p) => p.nr === 3).tekst;
  const B = T.bez_dzialalnosci;
  const q = (opis, jest, ma) => { q14++; rowne('Q14 ' + opis, jest, ma); };
  q('stałe wariantu = decyzja zleceniodawcy z 21.12.2026',
    [B.klucz, B.skladka, B.suma, B.osoby, B.doplata_6_8_osob, B.listy, B.listy_nieobjete, B.ankieta, B.w_crm],
    ['bez_dzialalnosci', 350, 50000, 1, false, ['lista-1', 'lista-2'], ['lista-3'], 'indywidualna', false]);
  q('ochrona prawna wariantu = ochrona prawna OC gabinetu (92 zł, limit 100 000 zł)',
    [B.ochrona_prawna, T[B.ochrona_prawna].skladka, T[B.ochrona_prawna].limit], ['ochrona_prawna', 92, 100000]);
  q('listy wariantu + nieobjęte = listy programu (regula_kategorii.listy)', [...B.listy, ...B.listy_nieobjete].sort(), R.listy.map((l) => l.lista).sort());
  q('nazwa wariantu słowami Aneksu nr 5 pkt 3', pkt3.includes(B.nazwa.charAt(0).toLowerCase() + B.nazwa.slice(1)), true);
  q('wariant poza kategoriami taryfy gabinetu (sumy, kategorie bez 350 zł i 50 000 zł)',
    [T.sumy.includes(B.suma), T.kategorie.some((k) => k.klucz === B.klucz)], [false, false]);

  // wariantOc: brak odpowiedzi i „tak” – gabinet, „nie” – wariant; inna wartość – TypeError
  q('wariantOc', [undefined, null, '', 'tak', 'nie'].map((d) => O.wariantOc({ dzialalnosc: d })),
    ['gabinet', 'gabinet', 'gabinet', 'gabinet', 'bez_dzialalnosci']);
  q('wariantOc bez obiektu', O.wariantOc(undefined), 'gabinet');
  for (const zla of ['Nie', 'NIE', true, false, 0, 'x']) {
    let e = null;
    try { O.skladkaOc({ dzialalnosc: zla }, T); } catch (err) { e = err; }
    q(`dzialalnosc ${JSON.stringify(zla)} – TypeError`, e instanceof TypeError, true);
  }
  {
    const bezSekcji = Object.fromEntries(Object.entries(T).filter(([k]) => k !== 'bez_dzialalnosci'));
    let e = null;
    try { O.skladkaOc({ dzialalnosc: 'nie' }, bezSekcji); } catch (err) { e = err; }
    q('dzialalnosc „nie” bez T.bez_dzialalnosci – TypeError', e instanceof TypeError, true);
    q('ścieżka gabinetu działa bez T.bez_dzialalnosci',
      O.skladkaOc({ rodzaje: ['kosmetyczny'], osoby: '1-5', suma: 200000, dzialalnosc: 'tak' }, bezSekcji).kwota, 500);
  }

  // kwota wariantu: 350,00 zł; z ochroną prawną 442,00 zł; opis portalu i CRM
  const W = (o) => O.skladkaOc(Object.assign({ dzialalnosc: 'nie' }, o), T);
  const w0 = W({}), w1 = W({ ochronaPrawna: true });
  q('kwota bez ochrony prawnej', [w0.stan, w0.wariantOc, w0.kategoria, w0.suma, w0.baza, w0.kwota, w0.ochronaPrawna, O.formatKwota(w0.kwota)],
    ['kwota', 'bez_dzialalnosci', null, 50000, 350, 350, 0, `350,00${NB}zł`]);
  q('kwota z ochroną prawną (+92 zł)', [w1.stan, w1.kwota, w1.ochronaPrawna, O.formatKwota(w1.kwota)], ['kwota', 442, 92, `442,00${NB}zł`]);
  q('suma wariantu w formacie portalu', O.formatSuma(w0.suma), `50${NB}000${NB}zł`);
  q('opis (portal)', [w0.opis, w1.opis], [`${B.nazwa}, suma 50${NB}000${NB}zł: 350${NB}zł`, `${B.nazwa}, suma 50${NB}000${NB}zł: 350${NB}zł, +92${NB}zł ochrona prawna`]);
  q('opisCrm (format CRM – notatka w leadzie)', [w0.opisCrm, w1.opisCrm],
    [`${B.nazwa}, suma 50.000 zł: 350 zł`, `${B.nazwa}, suma 50.000 zł: 350 zł, +92 zł ochrona prawna`]);
  q('lista objętych list w wyniku', [w0.listy, w1.listy], [['lista-1', 'lista-2'], ['lista-1', 'lista-2']]);
  q('ochronaPrawna tylko === true', [W({ ochronaPrawna: 'tak' }).kwota, W({ ochronaPrawna: 1 }).kwota], [350, 350]);

  // brak wpływu rodzajów działalności, liczby osób i sumy (pola ukryte w kalkulatorze): 64 × 4 × 4 × 2
  {
    const RODZ = T.rodzaje_gabinetu.map((r) => r.klucz);
    let n = 0; const zle = [];
    for (let mr = 0; mr < 64; mr++) {
      const rr = RODZ.filter((_, i) => mr & (1 << i));
      for (const osoby of [undefined, '1-5', '6-8', '9+']) {
        for (const suma of [undefined, 100000, 200000, 300000]) {
          for (const op of [false, true]) {
            n++;
            const w = W({ rodzaje: rr, osoby, suma, ochronaPrawna: op });
            const ok = w.stan === 'kwota' && w.kwota === (op ? 442 : 350) && w.suma === 50000 && w.kategoria === null && w.baza === 350;
            if (!ok) zle.push(`${rr.join('+') || '—'}/${osoby}/${suma}/${op}: ${JSON.stringify(w)}`);
          }
        }
      }
    }
    q('rodzaje, liczba osób i suma nie zmieniają wyniku (64 × 4 × 4 × 2)', [n, zle.slice(0, 3)], [2048, []]);
    q('stała suma przy sumie spoza wariantu (dawna wartość z formularza gabinetu)', W({ suma: 300000, osoby: '9+' }).kwota, 350);
  }

  // a–h: wycena indywidualna (jak w OC gabinetu), bez kwoty – każda pozycja, z ochroną prawną i bez
  for (const a of ankieta) {
    for (const op of [false, true]) {
      const w = W({ zabiegiAnkieta: [a.id], ochronaPrawna: op, rodzaje: ['kosmetyczny'], osoby: '1-5', suma: 100000 });
      q(`${a.litera}) ${op ? '+ ochrona prawna ' : ''}– wycena indywidualna`, [w.stan, w.powodKlucz, w.powod, 'kwota' in w, w.wariantOc, w.suma],
        ['indywidualna', 'ankieta', T.powody_wyceny_indywidualnej.ankieta, false, 'bez_dzialalnosci', 50000]);
    }
  }
  q('a–h po nazwie do CRM (nazwa_crm) też wycena indywidualna', W({ zabiegiAnkieta: [ankieta[7].nazwa_crm] }).stan, 'indywidualna');
  q('a–h razem z zabiegami z list nr 1 i 2 – wycena indywidualna', W({ zabiegiAnkieta: ['g4-02'], zabiegi: [ZT, MI, DG] }).stan, 'indywidualna');

  // lista nr 3: zabieg poza wariantem – bez kwoty, przed a–h; każdy z 41 zabiegów listy nr 3 (dane w formacie pozycje[] i listy[])
  const L3 = Z.zabiegi.filter((z) => z.pozycje.some((p) => p.lista === 'lista-3'));
  q('lista nr 3: 41 zabiegów, żaden na liście nr 1 ani 2', [L3.length, L3.filter((z) => z.pozycje.some((p) => p.lista !== 'lista-3')).length], [41, 0]);
  {
    const zle = [];
    for (const z of L3) {
      for (const rek of [z, { id: z.id, slug: z.slug, nazwa: z.nazwa, listy: ['lista-3'] }]) {
        const w = W({ zabiegi: [rek], ochronaPrawna: true });
        if (w.stan !== 'poza_wariantem' || 'kwota' in w || w.poza.length !== 1 || w.poza[0].id !== z.id
            || JSON.stringify(w.listyNieobjete) !== '["lista-3"]') zle.push(z.id);
      }
    }
    q('każdy zabieg z listy nr 3 – poza wariantem, bez kwoty', zle, []);
  }
  const PP = zab('Pedicure podologiczny (medyczny) całościowy');
  {
    const w = W({ zabiegi: [ZT, PP, MI], zabiegiAnkieta: ['g4-02'] });
    q('lista nr 3 + a–h + listy nr 1 i 2 – poza wariantem (przed a–h), poza = tylko zabieg z listy nr 3',
      [w.stan, w.poza.map((z) => z.id)], ['poza_wariantem', [PP.id]]);
    const zakres = O.zakresBezDzialalnosci([ZT, PP, MI, zab('Toksyna botulinowa')], T);
    q('zakresBezDzialalnosci', [zakres.listy, zakres.listyNieobjete, zakres.poza.map((z) => z.id)], [['lista-1', 'lista-2'], ['lista-3'], [PP.id]]);
    // rekord a–h w postaci z danych kalkulatora (#zabiegi-data: litera w polu ankieta, bez pola listy) – pomijany, nie błąd
    const Zk = { id: 'g4-02', slug: 'toksyna-botulinowa', nazwa: 'Toksyna botulinowa', ankieta: 'h' };
    q('zakresBezDzialalnosci: rekord a–h z danych kalkulatora', O.zakresBezDzialalnosci([ZT, PP, Zk], T).poza.map((z) => z.id), [PP.id]);
    q('zabiegiZInnejListy: rekord a–h z danych kalkulatora', O.zabiegiZInnejListy(['kosmetyczny'], [Zk], T), []);
    q('zakresBezDzialalnosci bez zabiegów', O.zakresBezDzialalnosci(undefined, T), { listy: ['lista-1', 'lista-2'], listyNieobjete: ['lista-3'], poza: [] });
  }

  // mieszanki list nr 1 i 2 (w gabinecie – taryfa pełna przy rodzajach z obu list; w wariancie – jedna kwota): każdy zabieg z list nr 1 i 2,
  // wszystkie naraz, pary „tylko lista nr 1” + „tylko lista nr 2”
  {
    const L12 = Z.zabiegi.filter((z) => z.pozycje.some((p) => p.lista === 'lista-1' || p.lista === 'lista-2'));
    q('listy nr 1 i 2: 92 zabiegi (49 + 63 − 20 wspólnych)', L12.length, 92);
    const zle = L12.filter((z) => { const w = W({ zabiegi: [z] }); return w.stan !== 'kwota' || w.kwota !== 350; }).map((z) => z.id);
    q('każdy zabieg z list nr 1 i 2 – 350 zł', zle, []);
    const wsz = W({ zabiegi: L12, ochronaPrawna: true });
    q('wszystkie zabiegi z list nr 1 i 2 naraz – 442 zł z ochroną prawną', [wsz.stan, wsz.kwota], ['kwota', 442]);
    q('„tylko lista nr 1” + „tylko lista nr 2” (DG + MI) – 350 zł, nie taryfa pełna', [W({ zabiegi: [DG, MI] }).kwota, W({ zabiegi: [DG, MI], ochronaPrawna: true }).kwota], [350, 442]);
    q('trycholog (ZT + MI + DG) – 350 zł', W({ zabiegi: [ZT, MI, DG], rodzaje: ['kosmetyczny', 'kosmetologiczny'] }).kwota, 350);
  }

  // podpowiedź list (zasada jednej listy dotyczy rodzajów działalności) – w wariancie pusta
  {
    const p = O.podpowiedzList({ dzialalnosc: 'nie', zabiegi: [DG, MI], rodzaje: ['kosmetyczny'] }, T);
    q('podpowiedzList w wariancie – pusta', [p.stan, p.tekst, p.wariant, p.kategoria], ['brak', '', null, null]);
  }

  // ścieżka gabinetu bez zmian: brak odpowiedzi, null, '' i „tak” – wynik identyczny jak bez pola dzialalnosc
  {
    const zle = [];
    const por = (opis, odp, fn) => {
      const bez = JSON.stringify(fn(odp));
      for (const d of [undefined, null, '', 'tak']) {
        const z = JSON.stringify(fn(Object.assign({}, odp, { dzialalnosc: d })));
        if (z !== bez) zle.push(`${opis} [${JSON.stringify(d)}]`);
      }
    };
    const S = (o) => O.skladkaOc(o, T);
    for (const p of F.przypadki) {
      por(p.id, { rodzaje: p.rodzaje, osoby: p.osoby, suma: p.suma, ochronaPrawna: p.ochrona_prawna, zabiegiAnkieta: p.zabiegi_ankieta }, S);
      // z polem zabiegi (także z listy nr 3; D50) – odpowiedź „tak” i brak odpowiedzi dają ten sam wynik
      por(`${p.id} z polem zabiegi`, { rodzaje: p.rodzaje, osoby: p.osoby, suma: p.suma, ochronaPrawna: p.ochrona_prawna, zabiegiAnkieta: p.zabiegi_ankieta, zabiegi: [PP, MI] }, S);
    }
    const RODZ_KAT = { kosmetyczny_fryzjerski: ['kosmetyczny'], kosmetologiczny: ['kosmetologiczny'], pelny: ['podologiczny'] };
    for (const k of F.kwoty_taryfy) por(`kwota ${k.kategoria}/${k.suma}/${k.osoby}`, { rodzaje: RODZ_KAT[k.kategoria], osoby: k.osoby, suma: k.suma, ochronaPrawna: k.ochrona_prawna, zabiegiAnkieta: [] }, S);
    const PULA = [ZT, MI, DG, DP, PP, zab('Manicure')];
    const RODZ = T.rodzaje_gabinetu.map((r) => r.klucz);
    for (let mz = 0; mz < (1 << PULA.length); mz++) {
      const zz = PULA.filter((_, i) => mz & (1 << i));
      for (let mr = 0; mr < 64; mr++) {
        const rr = RODZ.filter((_, i) => mr & (1 << i));
        for (const ank of [[], ['g4-02']]) {
          por(`podpowiedź ${mz}/${mr}/${ank.length}`, { zabiegi: zz, rodzaje: rr, zabiegiAnkieta: ank }, (o) => O.podpowiedzList(o, T));
          por(`składka ${mz}/${mr}/${ank.length}`, { rodzaje: rr, osoby: '6-8', suma: 300000, ochronaPrawna: true, zabiegiAnkieta: ank, zabiegi: zz }, S);
        }
      }
    }
    q('ścieżka gabinetu: brak odpowiedzi / null / \'\' / „tak” = wynik bez pola dzialalnosc (fixture, 36 kwot, 64 × 64 × 2)', zle.slice(0, 5), []);
    q('ścieżka gabinetu: wynik bez pola wariantOc', 'wariantOc' in O.skladkaOc({ rodzaje: ['tatuaz'], osoby: '1-5', suma: 100000, dzialalnosc: 'tak' }, T), false);
  }
}

console.log(bledy.length ? bledy.map((b) => 'BŁĄD: ' + b).join('\n') : 'OK');
console.log(`asercji: ${liczba}; przypadki: ${F.przypadki.length} (CRM ${crm}, w tym odstępstwo D45: ${odstepstwa.length}, D50: ${odstepstwa50.length}; tylko portal ${portal}); kombinacje: ${F.kombinacje_rodzajow.length} (odstępstwo D45: ${d45}); kwoty: ${F.kwoty_taryfy.length}; D47 i lista nr 3: przegląd 65 536 kombinacji; Q14 (wariant bez działalności): ${q14}`);
process.exit(bledy.length ? 1 : 0);
