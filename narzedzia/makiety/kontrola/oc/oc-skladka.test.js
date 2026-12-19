#!/usr/bin/env node
// Test czystej funkcji wyceny OC (snippets/oc-skladka.js) na fixture kontrola/kalkulator-przypadki.json – bez frameworka.
//   * 49 przypadków (44 porównywalne z CRM, w tym 3 z odstępstwem D45, + 5 stanów interfejsu portalu, tylko_portal): stan,
//     kategoria, nazwa, kwota, tekst i opis w formacie portalu, opis w formacie CRM (opisCrm), powód wyceny indywidualnej,
//     komunikat braku, kafelki sum; pole odstepstwo_D45 – kwota portalu = wynik funkcji, kwota CRM inna, tylko przy połączeniu D45;
//   * 64 kombinacje rodzajów działalności → kategoria według reguły D45 (decyzja zleceniodawcy 16.11.2026; reguła zapisana
//     niżej wprost, niezależnie od oc-skladka.js) = fixture = OcSkladka.kategoria; odstepstwo_D45 dokładnie w 9 połączeniach,
//     w których CRM (kategoriaZRodzajow) daje taryfę kosmetologiczną; grupy T.regula_kategorii – każdy rodzaj w jednej grupie;
//   * 36 kwot taryfy (3 kategorie × 3 sumy × 1–5/6–8 osób × ochrona prawna);
//   * spójność fixture z danymi: nazwy zabiegów z ankiety = pozycje a–h w zabiegi-oc-beauty.json, zabiegi z wyszukiwarki
//     (E1–E4) na wskazanych listach, stałe taryfy-oc-beauty.json użyte przez funkcję;
//   * D47 (zasada jednej listy, 18.11.2026): listyWymagane i podpowiedzList – trycholog (zabieg trychologiczny + mezoterapia igłowa
//     → lista nr 2; + „Diagnoza skóry głowy i USG włosa” → obie listy, taryfa pełna), warianty (bez rodzaju, zgodny, obie listy,
//     inna lista, brak listy, gabinet podologiczny), ankieta, T.regula_kategorii.listy = listy z zabiegi-oc-beauty.json;
//     lista nr 3 (Q1, 18.11.2026): zabieg z listy nr 3 wymaga gabinetu podologicznego → taryfa pełna (bez rodzaju, z gabinetem
//     podologicznym – zgodny, z innym rodzajem – inna lista, z zabiegiem z listy nr 1 albo nr 1 i 2 – kilka list, ankieta); przegląd
//     64 zestawów rodzajów × 256 zestawów zabiegów (także z listy nr 3) × ankieta: stan z reguły zapisanej w teście, kategoria =
//     skladkaOc, w tekście tylko taryfy z zaznaczeń albo z zasady (podpowiedź nie przeczy cenie), twarde spacje.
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

// --- mapa a–h z zabiegi-oc-beauty.json (jedno miejsce: pozycje listy „ankieta”) ---
const ankieta = Z.zabiegi
  .flatMap((z) => z.pozycje.filter((p) => p.lista === 'ankieta').map((p) => ({ litera: p.nr, id: z.id, nazwa: z.nazwa })))
  .sort((a, b) => a.litera.localeCompare(b.litera));
rowne('ankieta: litery a–h', ankieta.map((a) => a.litera).join(''), 'abcdefgh');
const nazwyAnkiety = new Set(ankieta.map((a) => a.nazwa));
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

// --- 49 przypadków ---
let crm = 0, portal = 0, odstepstwa = [];
for (const p of F.przypadki) {
  p.tylko_portal ? portal++ : crm++;
  for (const n of p.zabiegi_ankieta) if (!nazwyAnkiety.has(n)) bledy.push(`${p.id}: „${n}” nie jest pozycją a–h w zabiegi-oc-beauty.json`);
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
  const w = O.skladkaOc(
    { rodzaje: p.rodzaje, osoby: p.osoby, suma: p.suma, ochronaPrawna: p.ochrona_prawna, zabiegiAnkieta: p.zabiegi_ankieta },
    T
  );
  const o = p.oczekiwane;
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
    rowne(`${p.id} kategoria = reguła D45`, w.kategoria, kategoriaD45(p.rodzaje));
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
      const k = O.skladkaOc({ rodzaje: p.rodzaje, osoby: p.osoby, suma: s, ochronaPrawna: p.ochrona_prawna, zabiegiAnkieta: p.zabiegi_ankieta }, T);
      rowne(`${p.id} kafelek ${s}`, k.stan === 'kwota' ? O.formatKwota(k.kwota) : k.stan, o.kafelki[String(s)]);
    }
  }
  // Wyszukiwarka: wybór zabiegu z list nr 1 i 2 nie zmienia składki ani rodzajów (P2); z ankiety – zaznacza pozycję a–h.
  const sz = p.wyszukiwarka;
  if (sz) {
    if (sz.wybrano) {
      rowne(`${p.id} wybrany zabieg – listy`, naListach(sz.wybrano), sz.listy);
      const zAnk = ankieta.find((a) => a.id === sz.wybrano);
      if (zAnk) rowne(`${p.id} zabieg z ankiety w zabiegi_ankieta`, p.zabiegi_ankieta.includes(zAnk.nazwa), true);
      else {
        const bez = O.skladkaOc({ rodzaje: p.rodzaje, osoby: p.osoby, suma: p.suma, ochronaPrawna: p.ochrona_prawna, zabiegiAnkieta: [] }, T);
        rowne(`${p.id} wybór z listy nie zmienia składki`, w.kwota, bez.kwota);
      }
    }
    for (const id of sz.podpowiedzi_zawieraja || []) {
      const z = Z.zabiegi.find((x) => x.id === id);
      rowne(`${p.id} podpowiedź ${id} zawiera frazę`, !!z && z.nazwa.toLowerCase().includes(sz.fraza.toLowerCase()), true);
    }
  }
}
rowne('przypadki: porównywalne z CRM / tylko portal', [crm, portal], [44, 5]);
rowne('przypadki tylko_portal = F1–F5', F.przypadki.filter((p) => p.tylko_portal).map((p) => p.id), ['F1', 'F2', 'F3', 'F4', 'F5']);
rowne('przypadki z odstepstwo_D45 (w tym kosmetyczny + kosmetologiczny – uwaga zleceniodawcy 16.11.2026)', odstepstwa, ['A7', 'A11', 'B17']);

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
rowne('formatSuma 200000', O.formatSuma(200000), `200${NB}tys.${NB}zł`);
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
const P = (zabiegi, rodzaje, ankieta) => O.podpowiedzList({ zabiegi, rodzaje, zabiegiAnkieta: ankieta || [] }, T);
// tekst bez twardych spacji – do wyszukiwania nazw taryf i fraz (typografię sprawdza przegląd niżej)
const sp = (p) => p.tekst.replace(/\u00a0/g, ' ');
const sedno = (p) => ({ stan: p.stan, wariant: p.wariant, lista: p.lista, wymagane: p.wymagane, brakujace: p.brakujace, kategoria: p.kategoria, kategoriaZasady: p.kategoriaZasady });
{
  // brak zabiegów (także same pozycje ankiety) → brak tekstu
  rowne('D47: brak zabiegów → stan brak, bez tekstu', [P([], ['kosmetyczny']).stan, P([], ['kosmetyczny']).tekst], ['brak', '']);
  rowne('D47: tylko pozycja ankiety (bez list) → stan brak', O.listyWymagane([zab('Zabiegi z użyciem toksyny botulinowej')], T).stan, 'brak');
  rowne('D47: ankieta bez zabiegów z list → bez tekstu', P([], [], ['g4-02']).tekst, '');
  // trycholog: zabieg trychologiczny + mezoterapia igłowa → lista nr 2
  rowne('D47 trycholog: zabieg trychologiczny + mezoterapia igłowa → lista nr 2', O.listyWymagane([ZT, MI], T),
    { stan: 'jedna', opcje: [['lista-2']], wymagane: ['lista-2'], liczba: 2 });
  rowne('D47 trycholog: bez rodzaju', sedno(P([ZT, MI], [])),
    { stan: 'jedna', wariant: 'bez_rodzaju', lista: 'lista-2', wymagane: ['lista-2'], brakujace: ['lista-2'], kategoria: null, kategoriaZasady: 'kosmetologiczny' });
  rowne('D47 trycholog: karta „Trycholog” (gabinet kosmetyczny) – rodzaj z innej listy', sedno(P([ZT, MI], ['kosmetyczny'])),
    { stan: 'jedna', wariant: 'inna_lista', lista: 'lista-2', wymagane: ['lista-2'], brakujace: ['lista-2'], kategoria: 'kosmetyczny_fryzjerski', kategoriaZasady: 'kosmetologiczny' });
  const ob = P([ZT, MI], ['kosmetyczny', 'kosmetologiczny']);
  rowne('D47 trycholog: kosmetyczny + kosmetologiczny – zaznaczone obie listy, wystarczy lista nr 2', sedno(ob),
    { stan: 'jedna', wariant: 'obie_listy', lista: 'lista-2', wymagane: ['lista-2'], brakujace: [], kategoria: 'pelny', kategoriaZasady: 'kosmetologiczny' });
  rowne('D47 trycholog: tekst „wystarczy … lista nr 2” i obie taryfy', [/wystarczy/.test(ob.tekst), ob.tekst.includes(`liście nr${NB}2`),
    sp(ob).includes(`„${NAZWA_KAT.kosmetologiczny}”`), sp(ob).includes(`taryfa pełna „${NAZWA_KAT.pelny}”`)], [true, true, true, true]);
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
    { stan: 'kilka', wariant: 'brak_listy', lista: null, wymagane: ['lista-1', 'lista-2'], brakujace: ['lista-2'], kategoria: 'kosmetyczny_fryzjerski', kategoriaZasady: 'pelny' });
  rowne('D47 trycholog: + diagnoza – tekst z nazwą brakującej listy i taryfą pełną', [ki.tekst.includes(`listy nr${NB}2`), sp(ki).includes(`taryfa pełna „${NAZWA_KAT.pelny}”`), /wystarczy/.test(ki.tekst)],
    [true, true, false]);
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
  // gabinet podologiczny – taryfa pełna niezależnie od list, bez „wystarczy”
  for (const [zz, rr] of [[[MI], ['podologiczny']], [[ZT], ['podologiczny', 'kosmetyczny']], [[MI, DG], ['podologiczny']]]) {
    const pp = P(zz, rr);
    rowne(`D47: gabinet podologiczny (${rr.join('+')}) – taryfa pełna, bez „wystarczy”`, [pp.wariant, pp.kategoria, pp.kategoriaZasady, /wystarczy/.test(pp.tekst), sp(pp).includes(`taryfa pełna „${NAZWA_KAT.pelny}”`)],
      ['zawsze_pelna', 'pelny', 'pelny', false, true]);
  }
  // ankieta – pierwszeństwo wyceny indywidualnej; podpowiedź jej nie przeczy (bez taryfy)
  const an = P([ZT, MI], ['kosmetyczny'], ['g4-02']);
  rowne('D47: ankieta – wycena indywidualna, bez nazwy taryfy', [an.ankieta, an.kategoria, /indywidualnie/.test(an.tekst), T.kategorie.some((k) => sp(an).includes(`„${k.nazwa}”`))],
    [true, null, true, false]);
  // lista nr 3 (podologia; Q1 – decyzja zleceniodawcy z 18.11.2026): zabieg z listy nr 3 wymaga gabinetu podologicznego – taryfa pełna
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
  rowne('Q1: zabieg z listy nr 3 + tylko gabinet kosmetyczny – inna lista, zaznacz gabinet podologiczny', [p3k.wariant, p3k.brakujace, sp(p3k).includes('Zaznacz rodzaj z listy nr 3: gabinet podologiczny'), p3k.kategoria],
    ['inna_lista', ['lista-3'], true, 'kosmetyczny_fryzjerski']);
  const p3kk = P([PP], ['kosmetyczny', 'kosmetologiczny']);
  rowne('Q1: rodzaje z list nr 1 i 2 przy zabiegu z listy nr 3 – „z list nr 1 i 2” (trzy listy: bez „obu”)', [p3kk.wariant, sp(p3kk).includes('z list nr 1 i 2'), /obu/.test(p3kk.tekst)], ['inna_lista', true, false]);
  const p3o = P([PP], ['podologiczny', 'kosmetyczny']);
  rowne('Q1: gabinet podologiczny + gabinet kosmetyczny przy zabiegu z listy nr 3 – obie_listy, taryfa pełna', [p3o.wariant, p3o.kategoria, sp(p3o).includes('z list nr 1 i 3')], ['obie_listy', 'pelny', true]);
  const p31 = P([PP, DG], ['kosmetyczny']);
  rowne('Q1: zabieg z listy nr 3 + zabieg tylko z listy nr 1, gabinet kosmetyczny – brak rodzaju z listy nr 3', [sedno(p31), sp(p31).includes('Brakuje rodzaju z listy nr 3 (gabinet podologiczny)')],
    [{ stan: 'kilka', wariant: 'brak_listy', lista: null, wymagane: ['lista-1', 'lista-3'], brakujace: ['lista-3'], kategoria: 'kosmetyczny_fryzjerski', kategoriaZasady: 'pelny' }, true]);
  rowne('Q1: zabieg z listy nr 3 + zabieg tylko z listy nr 1, gabinet podologiczny – taryfa pełna niezależnie od list', [P([PP, DG], ['podologiczny']).wariant, P([PP, DG], ['podologiczny']).kategoria], ['zawsze_pelna', 'pelny']);
  // zabieg z listy nr 3 i zabieg z list nr 1 i 2 – dwie opcje: lista nr 3 i jedna z list nr 1 i 2
  rowne('Q1: lista nr 3 + zabieg z list nr 1 i 2 → kilka, wspólna lista nr 3', O.listyWymagane([PP, ZT], T),
    { stan: 'kilka', opcje: [['lista-1', 'lista-3'], ['lista-2', 'lista-3']], wymagane: ['lista-3'], liczba: 2 });
  const p3d = P([PP, ZT], []);
  rowne('Q1: lista nr 3 + zabieg z list nr 1 i 2, bez rodzaju – „z listy nr 3 i z jednej z list nr 1 i 2”', [p3d.wariant, sp(p3d).includes('z listy nr 3 i z jednej z list nr 1 i 2'), sp(p3d).includes(`taryfa pełna „${NAZWA_KAT.pelny}”`)],
    ['bez_rodzaju', true, true]);
  rowne('Q1: lista nr 3 + zabieg z list nr 1 i 2, gabinet kosmetologiczny – brak rodzaju z listy nr 3 (cel: listy nr 2 i 3)', [P([PP, ZT], ['kosmetologiczny']).wariant, P([PP, ZT], ['kosmetologiczny']).brakujace, sp(P([PP, ZT], ['kosmetologiczny'])).includes('z rodzajami z list nr 2 i 3')],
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
// przegląd: 64 zestawy rodzajów × 128 zestawów zabiegów × ankieta tak/nie – stan z niezależnej reguły (zapisanej tu wprost), kategoria
// = skladkaOc, nazwy taryf w tekście tylko te, które wynikają z zaznaczeń albo z zasady (podpowiedź nie przeczy cenie), polska typografia
{
  const PULA = [ZT, MI, DG, DT, DP, zab('Manicure'), zab('Microblading'), zab('Pedicure podologiczny (medyczny) całościowy')];
  const LISTY = R.listy.map((l) => l.lista);
  const RODZ = T.rodzaje_gabinetu.map((r) => r.klucz);
  const PELNA_TXT = /taryf\w* pełn/;
  const zle = [];
  let n = 0;
  for (let mz = 0; mz < (1 << PULA.length); mz++) {
    const zz = PULA.filter((_, i) => mz & (1 << i));
    // stan z reguły zapisanej wprost: ile list obejmuje wszystkie wybrane zabiegi (0 – kilka list, 1 – jedna, więcej – dowolna)
    const obejmuja = LISTY.filter((k) => zz.every((z) => naListach(z.id).includes(k))).length;
    const stanOcz = !zz.length ? 'brak' : obejmuja > 1 ? 'dowolna' : obejmuja === 1 ? 'jedna' : 'kilka';
    const tylko3 = zz.length > 0 && zz.every((z) => naListach(z.id).includes('lista-3'));   // zabiegi tylko z listy nr 3
    for (let mr = 0; mr < 64; mr++) {
      const rr = RODZ.filter((_, i) => mr & (1 << i));
      for (const ank of [[], ['g4-02']]) {
        n++;
        const p = P(zz, rr, ank);
        const s = O.skladkaOc({ rodzaje: rr, osoby: '1-5', suma: 200000, ochronaPrawna: false, zabiegiAnkieta: ank }, T);
        const opis = `${zz.map((z) => z.id).join('+') || '—'} | ${rr.join('+') || '—'}${ank.length ? ' | ankieta' : ''}`;
        const e = [];
        if (p.stan !== stanOcz) e.push(`stan ${p.stan} ≠ ${stanOcz}`);
        if ((p.tekst === '') !== (p.stan === 'brak')) e.push('tekst pusty ≠ brak zabiegów');
        const katCena = s.stan === 'kwota' ? s.kategoria : s.stan === 'brak' && s.pole !== 'rodzaje' ? s.kategoria : null;
        if (p.kategoria !== (ank.length ? null : katCena)) e.push(`kategoria ${p.kategoria} ≠ skladkaOc ${katCena}`);
        const nazwy = T.kategorie.filter((k) => sp(p).includes(`„${k.nazwa}”`)).map((k) => k.klucz);
        const wolno = [p.kategoria, p.kategoriaZasady].filter(Boolean);
        if (nazwy.some((k) => !wolno.includes(k))) e.push(`taryfy w tekście ${nazwy} spoza ${wolno}`);
        if (ank.length && (nazwy.length || !/indywidualnie/.test(p.tekst)) && p.stan !== 'brak') e.push('ankieta: taryfa w tekście albo brak wyceny indywidualnej');
        if (PELNA_TXT.test(sp(p)) !== nazwy.includes('pelny')) e.push('„taryfa pełna” bez nazwy pełnej taryfy albo odwrotnie');
        if (!ank.length && ['zgodny', 'obie_listy', 'zawsze_pelna'].includes(p.wariant) && !nazwy.includes(p.kategoria)) e.push(`wariant ${p.wariant} bez taryfy z ceny`);
        if (!ank.length && p.wariant === 'zgodny' && p.stan === 'jedna' && p.kategoria !== p.kategoriaZasady) e.push('zgodny, ale taryfa ≠ taryfa listy');
        if (p.wariant === 'zawsze_pelna' && /wystarczy/.test(p.tekst)) e.push('gabinet podologiczny z „wystarczy”');
        // gabinet podologiczny: przy zabiegach spoza listy nr 3 – zawsze_pelna; przy zabiegach z listy nr 3 to rodzaj „z tej listy”
        if (rr.includes('podologiczny') && p.stan !== 'brak' && !tylko3 && p.wariant !== 'zawsze_pelna') e.push('podologiczny bez wariantu zawsze_pelna');
        if (rr.includes('podologiczny') && tylko3 && !['zgodny', 'obie_listy'].includes(p.wariant)) e.push('lista nr 3 z gabinetem podologicznym: wariant ≠ zgodny / obie_listy');
        if (tylko3 && !rr.includes('podologiczny') && rr.length && p.wariant !== 'inna_lista') e.push('lista nr 3 bez gabinetu podologicznego: wariant ≠ inna_lista');
        if (p.stan !== 'brak' && zz.some((z) => naListach(z.id).includes('lista-3')) && p.kategoriaZasady !== 'pelny') e.push('zabieg z listy nr 3 bez taryfy pełnej w zasadzie');
        if (/obu list/.test(p.tekst)) e.push('„obu list” przy trzech listach');
        // zasada jednej listy: rodzaje tylko z wymaganej listy dają taryfę tej listy (stan jedna) – zgodnie z ceną
        if (p.stan === 'jedna') {
          const grupa = R.listy.find((l) => l.lista === p.lista).grupa;
          if (O.kategoria(R[grupa], T) !== p.kategoriaZasady && !rr.includes('podologiczny')) e.push('kategoriaZasady ≠ taryfa listy');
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
  rowne('D47 przegląd: liczba kombinacji', n, 256 * 64 * 2);
}

console.log(bledy.length ? bledy.map((b) => 'BŁĄD: ' + b).join('\n') : 'OK');
console.log(`asercji: ${liczba}; przypadki: ${F.przypadki.length} (CRM ${crm}, w tym odstępstwo D45: ${odstepstwa.length}; tylko portal ${portal}); kombinacje: ${F.kombinacje_rodzajow.length} (odstępstwo D45: ${d45}); kwoty: ${F.kwoty_taryfy.length}; D47 i lista nr 3: przegląd 32 768 kombinacji`);
process.exit(bledy.length ? 1 : 0);
