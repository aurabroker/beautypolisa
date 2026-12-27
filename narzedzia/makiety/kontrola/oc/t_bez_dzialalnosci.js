#!/usr/bin/env node
// Kalkulator OC na makieta-v3.html – pierwsze pytanie „Prowadzisz działalność gospodarczą?” i ścieżka „Nie” (wariant dla
// kosmetyczek/kosmetologów nieprowadzących działalności gospodarczej; Aneks nr 5 pkt 3, decyzje zleceniodawcy z 21.12.2026 – 00, Q14).
// Oczekiwania liczone tu z plików źródłowych, nie z kodu strony: kwoty – snippets/taryfa-oc-beauty.json (bez_dzialalnosci.skladka,
// ochrona_prawna.skladka), teksty – narzedzia/makiety/oc_taryfa.py (tekst_bez_dzialalnosci), pozycje – snippets/zabiegi-oc-beauty.json.
//   * start: Tak / Nie (fieldset z legendą, radio), żadna odpowiedź nie jest zaznaczona; pytanie przed rodzajami działalności; opis
//     wariantu ukryty; brak odpowiedzi = ścieżka gabinetu jak dotąd (wynik, pola);
//   * „Nie”: rodzaje działalności, liczba osób, sumy, podpowiedź list (#zab-podpowiedz) i opis wyszukiwarki ukryte; od razu kwota
//     350,00 zł rocznie (suma gwarancyjna 50 000 zł w opisie wariantu), nazwa wariantu słowami Aneksu; ochrona prawna +92 zł → 442,00 zł;
//     ukryte pola (zaznaczone wcześniej w ścieżce gabinetu) nie zmieniają wyniku, adresu ani leadu; teksty opisu = oc_taryfa.py;
//   * wyszukiwarka: pozycja z listy nr 3 widoczna z plakietką „poza wariantem”, po wyborze – bez kwoty („Zabieg spoza wariantu”),
//     zdanie o liście nr 3 i neutralne odesłanie do doradcy (#zab-wariant, aria-live), przycisk „Zapytaj doradcę”; usunięcie – powrót
//     kwoty; pozycje z list nr 1 i 2 – bez zmiany kwoty; a–h – wycena indywidualna jak w OC gabinetu (zdanie o pustym wzorze ankiety
//     w Strefie zostaje); lista nr 3 + a–h – poza wariantem (pierwszeństwo);
//   * „Tak” ↔ „Nie”: powrót do „Tak” przywraca pola gabinetu i ich stan (kwota, kafelki sum, podpowiedź);
//   * przewodnik: krok 1 w obu ścieżkach; „Nie” – 1 krok („Krok 1 z 1 · Gotowe”, bez aria-current), ścieżka gabinetu – 4; jedno
//     ogłoszenie #calc-status na zmianę (żadne przy ponownym kliknięciu tej samej odpowiedzi), #calc-status nie powtarza #zab-wariant;
//     cofnięcie ścieżki gabinetu bez odpowiedzi – „Krok 1 z 4. Odpowiedz, czy prowadzisz działalność gospodarczą.”;
//   * poprawki po weryfikacji (21.12.2026): stan startowy bez odpowiedzi – pole wyniku, przycisk, pasek ceny i przewodnik wskazują
//     pierwsze pytanie (oc_taryfa: brak, brak_cta), kliknięcie nieaktywnego przycisku – fokus na „Tak” i komunikat przy pytaniu
//     (brak_pole); po rozpoczęciu ścieżki gabinetu bez odpowiedzi – przycisk jak dotąd (liczba osób); kafelek „Dla kogo” przy „Nie” –
//     komunikat bez „Tak” (profil + doradca); przy zabiegu z listy nr 3 #zab-wariant z odnośnikiem do formularza (temat OC), opis
//     wyniku – samo zdanie o liście nr 3 (odesłanie – przycisk „Zapytaj doradcę”); nota o ankiecie z linkiem do APK (#calc-ankieta)
//     tylko w ścieżce gabinetu;
//   * adres: ?dzialalnosc=nie (z prawna=1), ?dzialalnosc=tak, dawne odnośniki bez parametru (ścieżka gabinetu, kwota na pasku ceny),
//     nieznana wartość pominięta, pola gabinetu w adresie przy „nie” – bez wpływu na wynik i usunięte z adresu po zmianie;
//   * lead (#lead, #kontakt-wynik) po przycisku: dzialalnosc=nie, rodzaje / osoby / suma puste (OcCalcInput z lead-schema.ts: variant
//     "bez_dzialalnosci" bez businessTypes, teamSize i sumy gabinetu), zdanie wyniku wariantu, „co dalej” bez linku do APK; lead idzie
//     za kalkulatorem („Tak” → wynik gabinetu i znowu link do APK); kafelek „Dla kogo” przy „Nie” nie zaznacza ukrytego rodzaju;
//   * od 21.12.2026 (00, Q6 – składka OC stała tylko bez ankiety indywidualnej oceny ryzyka): przy kwocie wariantu nota #calc-note ze zdaniem
//     oc_taryfa.SKLADKA_STALA_BEZ_DZIALALNOSCI (poprawka po weryfikacji 22.12.2026: bez liczby osób i bez „Przy działalności gospodarczej…”),
//     po „Tak” – zdanie gabinetu; „Wykonuję…” bez pozycji a–h – bez kwoty wariantu; przy a–h i przy zabiegu z listy nr 3 widoczny panel wyniku bez kwoty w zł i bez słowa „stała”;
//   * bez JS: pytanie i opis wariantu (kwoty stałe wariantu) widoczne, w polu wyniku bez kwoty;
//   * 320 / 360 / 390 / 1280 px: brak przewijania w poziomie (obie ścieżki), Tak / Nie obok siebie, axe (WCAG 2.2 AA) przy 320 i 1280 px
//     (start, „Nie”, „Nie” + lista nr 3), bez błędów JS; zrzuty 390 i 1280 px obu ścieżek (ZRZUTY=<katalog>, domyślnie kontrola/wyniki/oc).
// Uruchom: node narzedzia/makiety/kontrola/oc/t_bez_dzialalnosci.js   (kod wyjścia 1 przy błędzie; MAKIETA=<ścieżka> – inna kopia strony)
'use strict';
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const REPO = path.resolve(__dirname, '../../../..');
const SN = path.join(REPO, 'docs/koncepcja/snippets');
const PAGE = 'file://' + (process.env.MAKIETA ? path.resolve(process.env.MAKIETA) : path.join(REPO, 'docs/koncepcja/design/v3/makieta-v3.html'));
const ZRZUTY = process.env.ZRZUTY ? path.resolve(process.env.ZRZUTY) : path.join(__dirname, '../wyniki/oc');
const AXE = require.resolve('axe-core/axe.min.js');
const T = JSON.parse(fs.readFileSync(path.join(SN, 'taryfa-oc-beauty.json'), 'utf8'));
const Z = JSON.parse(fs.readFileSync(path.join(SN, 'zabiegi-oc-beauty.json'), 'utf8'));
const B = T.bez_dzialalnosci;
// teksty wariantu z oc_taryfa.py (z typografią – U+00A0), niezależnie od strony
const TX = JSON.parse(execFileSync('python3', ['-I', '-c',
  'import sys, json; sys.path.insert(0, sys.argv[1]); import oc_taryfa as o; '
  + 'print(json.dumps({k: o.tekst_bez_dzialalnosci(k, False) for k in o.TEKSTY_BEZ_DZIALALNOSCI} | {"stala": o.tekst_data_gen("oc-stala"), "stala_bez_dz": o.tekst_data_gen("oc-stala-bez-dz")}, ensure_ascii=False))',
  path.join(REPO, 'narzedzia/makiety')], { encoding: 'utf8' }));
const NB = '\u00a0';
const zl = (k) => { const gr = Math.round(k * 100), c = String(Math.floor(gr / 100)), g = String(gr % 100).padStart(2, '0'); return c.replace(/\B(?=(\d{3})+(?!\d))/g, NB) + ',' + g + NB + 'zł'; };
const KWOTA = zl(B.skladka), KWOTA_OP = zl(B.skladka + T[B.ochrona_prawna].skladka);   // 350,00 zł / 442,00 zł
const sp = (s) => String(s == null ? '' : s).replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim();
const POZA = Z.zabiegi.find((z) => z.nazwa === 'Ozonoterapia');                    // lista nr 3
const L2 = Z.zabiegi.find((z) => z.nazwa === 'Mezoterapia igłowa');               // lista nr 2
const GABINET = ['kalk-rodzaje', 'kalk-osoby', 'kalk-sumy', 'zab-podpowiedz', 'zab-opis'];
const KROKI = ['kalk-dzialalnosc', 'kalk-rodzaje', 'kalk-osoby', 'kalk-sumy'];
const NEXT_INNE = 'Doradca Aura Expert skontaktuje się z Tobą i poprowadzi wniosek.';
const bledy = [];
let asercje = 0;
const ok = (war, opis) => { asercje++; if (!war) bledy.push(opis); };
const pokaz = (x) => JSON.stringify(x).replace(/[\u00a0\u2060\u202f]/g, (c) => "\\u" + c.charCodeAt(0).toString(16).padStart(4, "0"));
const rowne = (opis, jest, ma) => ok(JSON.stringify(jest) === JSON.stringify(ma), `${opis}: jest ${pokaz(jest)}, ma być ${pokaz(ma)}`);
if (!POZA || !L2 || POZA.pozycje.map((p) => p.lista).join() !== 'lista-3' || L2.pozycje.map((p) => p.lista).join() !== 'lista-2') {
  console.error('dane testu: brak pozycji „Ozonoterapia” (lista nr 3) albo „Mezoterapia igłowa” (lista nr 2)'); process.exit(1);
}
rowne('dane: kwoty wariantu (taryfa = decyzja z 21.12.2026)', [B.skladka, B.suma, T[B.ochrona_prawna].skladka], [350, 50000, 92]);

const stan = (p) => p.evaluate((a) => {
  const $ = (i) => document.getElementById(i), vis = (e) => !!e && e.getClientRects().length > 0;
  const f = $('lead').elements;
  return {
    dz: [...document.querySelectorAll('#calc input[name="dzialalnosc"]:checked')].map((i) => i.value).join(),
    ukryte: a.GABINET.filter((id) => !vis($(id))), bez: vis($('bez-dzialalnosci')),
    taryfa: $('taryfa-blok').hidden ? null : $('taryfa').textContent, cena: $('cena').textContent, dop: $('cena-dop').textContent,
    opis: $('cena-opis').hidden ? null : $('cena-opis').textContent, stanW: $('wynik').dataset.state,
    cta: $('cta-oferta').textContent, ctaDis: $('cta-oferta').getAttribute('aria-disabled') === 'true',
    wariant: $('zab-wariant').textContent, pod: $('zab-podpowiedz').textContent, calcAnk: !$('calc-ankieta').hidden,
    coDalej: vis($('co-dalej')) ? $('co-dalej').textContent : vis($('co-dalej-bez')) ? $('co-dalej-bez').textContent : null,
    kroki: a.KROKI.map((id) => { const e = $(id); return (e.dataset.krokStan || '') + '|' + (e.getAttribute('aria-current') || '') + '|' + ((e.querySelector('.krok-stan') || {}).textContent || ''); }),
    wk: $('wynik-krok').hidden ? null : $('wynik-krok').textContent, pasek: $('wynik-krok').querySelectorAll('.rk-pasek span').length,
    peek: { k: document.querySelector('#calc .calc-peek').dataset.krok || null, txt: $('calc-peek-cena').textContent },
    q: location.search,
    lead: { dzialalnosc: f.dzialalnosc.value, rodzaje: f.rodzaje.value, osoby: f.osoby.value, suma: f.suma.value, prawna: f.prawna.value, ankieta: f.ankieta.value, zabiegi: f.zabiegi.value,
      wyl: ['dzialalnosc', 'rodzaje', 'osoby', 'suma', 'prawna', 'ankieta', 'zabiegi'].filter((n) => f[n].disabled) },
    kontakt: $('kontakt-wynik').hidden ? null : $('kontakt-wynik').textContent, leadNext: $('lead-next').textContent,
    tekst: document.getElementById('kalkulator-oc').textContent,
  };
}, { GABINET, KROKI });
const nasluch = (p) => p.evaluate(() => {
  window.__ogl = []; window.__war = [];
  const s = document.getElementById('calc-status'), w = document.getElementById('zab-wariant');
  new MutationObserver(() => window.__ogl.push(s.textContent)).observe(s, { childList: true, characterData: true, subtree: true });
  new MutationObserver(() => window.__war.push(w.textContent)).observe(w, { childList: true, characterData: true, subtree: true });
});
const ogl = (p) => p.evaluate(() => window.__ogl.slice());
const war = (p) => p.evaluate(() => window.__war.filter(Boolean));
// Q6: widoczny panel wyniku (innerText pomija ukryte) – bez kwoty w zł i bez „stałej” składki albo taryfy, gdy wynik nie jest z taryfy
const bezKwotyIStalej = async (p, opis) => {
  const t = await p.evaluate(() => document.getElementById('wynik').innerText);
  ok(!/\d[\s\u00a0]*(?:tys\.[\s\u00a0]*)?zł/i.test(t) && !/stał/i.test(t), `${opis}: panel wyniku bez kwoty i bez „stałej”: ${sp(t)}`);
};
const klik = async (p, id) => { await p.evaluate((i) => document.getElementById(i).click(), id); await p.waitForTimeout(650); };
const szukaj = async (p, fraza) => {
  await p.fill('#zab-q', fraza); await p.waitForTimeout(150);
  return p.evaluate(() => [...document.querySelectorAll('#zab-lista [role=option]')].map((o) => ({ id: o.id, txt: o.textContent, badge: [...o.querySelectorAll('.zab-badge')].map((b) => b.textContent) })));
};
// przycisk pod wynikiem; brak klikalnego przycisku (np. pusty, nieaktywny) – błąd asercji zamiast przerwania kontroli
const cta = async (p) => { try { await p.locator('#cta-oferta').click({ timeout: 5000 }); } catch (e) { ok(false, 'przycisk pod wynikiem nie da się kliknąć: ' + e.message.split('\n')[0]); } };
const wybierz = async (p) => { await p.focus('#zab-q'); await p.keyboard.press('ArrowDown'); await p.keyboard.press('Enter'); await p.waitForTimeout(650); };
const axe = async (p, opis) => {
  await p.addScriptTag({ path: AXE });
  const v = await p.evaluate(async () => (await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } })).violations
    .map((x) => x.id + ' (' + x.nodes.length + '): ' + x.nodes.slice(0, 3).map((n) => n.target.join(' ')).join(' | ')));
  ok(v.length === 0, `${opis}: axe WCAG 2.2 AA – ${v.join('; ')}`);
};
// zrzut panelu kalkulatora OC – na czas zrzutu bez przyklejonego nagłówka strony (zasłaniał pola na zrzucie elementu)
const zrzut = async (p, plik) => {
  const st = await p.addStyleTag({ content: '.site-header{visibility:hidden!important}' });
  await (await p.$('#kalkulator-oc')).screenshot({ path: path.join(ZRZUTY, plik), animations: 'disabled' });
  await st.evaluate((e) => e.remove());
};
const nowa = async (b, opt = {}) => {
  const ctx = await b.newContext({ viewport: { width: opt.w || 1280, height: opt.h || 900 }, reducedMotion: 'reduce', javaScriptEnabled: opt.js !== false });
  const p = await ctx.newPage();
  p._errs = [];
  p.on('pageerror', (e) => p._errs.push(e.message));
  p.on('console', (m) => { if (m.type() === 'error' && !/Failed to load resource|net::ERR/.test(m.text())) p._errs.push(m.text()); });
  await p.goto(PAGE + (opt.q || ''), { waitUntil: 'load' });
  await p.waitForTimeout(400);
  return { ctx, p };
};

(async () => {
  const b = await chromium.launch();

  // ---------- 1. start i ścieżka „Nie”: ukrycie pól, kwota 350 / 442, przewodnik, ogłoszenia, lead
  {
    const { ctx, p } = await nowa(b);
    const h = await p.evaluate(() => {
      const fsd = document.getElementById('kalk-dzialalnosc'), form = document.getElementById('calc');
      const fsy = [...form.querySelectorAll('fieldset[id^="kalk-"]')].map((f) => f.id);
      return { fsy, legend: fsd.querySelector('legend').textContent.replace(/\s+/g, ' ').trim(), radia: [...fsd.querySelectorAll('input')].map((i) => i.type + ':' + i.name + ':' + i.value + ':' + i.checked),
        etyk: [...fsd.querySelectorAll('label')].map((l) => l.textContent.trim()), w: document.querySelector('#bez-dzialalnosci').closest('fieldset').id };
    });
    rowne('start: pytanie o działalność to pierwsze pole kalkulatora OC (przed rodzajami)', h.fsy.slice(0, 2), ['kalk-dzialalnosc', 'kalk-rodzaje']);
    ok(/^(\d|✓)?\s*Prowadzisz działalność gospodarczą\?$/.test(h.legend), 'start: legenda pytania: ' + h.legend);
    rowne('start: Tak / Nie – radio name="dzialalnosc", nic nie zaznaczone', h.radia, ['radio:dzialalnosc:tak:false', 'radio:dzialalnosc:nie:false']);
    rowne('start: etykiety Tak / Nie', h.etyk, [TX.tak, TX.nie]);
    ok(h.w === 'kalk-dzialalnosc', 'opis wariantu w fieldsecie pytania: ' + h.w);
    let s = await stan(p);
    ok(s.dz === '' && !s.bez && s.ukryte.length === 0, 'start: brak odpowiedzi – pola gabinetu widoczne, opis wariantu ukryty: ' + JSON.stringify([s.dz, s.bez, s.ukryte]));
    ok(s.cena === TX.brak && s.ctaDis && s.cta === TX.brak_cta && s.coDalej && /APK/.test(s.coDalej), 'start: pole wyniku i przycisk – pierwsze pytanie (krok 1), „Co dalej?” gabinetu: ' + JSON.stringify([s.cena, s.cta, s.ctaDis, s.coDalej]));
    ok(!/rodzaj/i.test(s.cena + s.cta), 'start: pole wyniku i przycisk nie wskazują rodzaju działalności (krok 2): ' + JSON.stringify([s.cena, s.cta]));
    rowne('start: przewodnik – krok 1 z 4 bieżący', s.kroki, [`teraz|step|Krok 1 z${NB}4 · Teraz: odpowiedz „Tak” albo „Nie”`, `dalej||Krok 2 z${NB}4`, `dalej||Krok 3 z${NB}4`, `dalej||Krok 4 z${NB}4`]);
    ok(s.wk === `Krok 1 z${NB}4: działalność gospodarcza` && s.pasek === 4, 'start: wskazówka pod wynikiem (4 odcinki paska): ' + JSON.stringify([s.wk, s.pasek]));
    // nieaktywny przycisk: fokus na „Tak”, komunikat przy pytaniu (nie przy rodzajach działalności)
    await p.evaluate(() => document.getElementById('cta-oferta').click());
    await p.waitForTimeout(100);
    const brak0 = await p.evaluate(() => ({ fokus: document.activeElement.id, przy: [...document.querySelectorAll('#calc .pole-brak:not([hidden])')].map((e) => e.closest('fieldset').id + ':' + e.textContent),
      opis: document.getElementById('d-tak').getAttribute('aria-describedby') }));
    rowne('start: kliknięcie nieaktywnego przycisku – fokus na „Tak”, komunikat przy pytaniu', [brak0.fokus, brak0.przy], ['d-tak', ['kalk-dzialalnosc:' + TX.brak_pole]]);
    ok(/kalk-dzialalnosc-brak/.test(brak0.opis || ''), 'start: komunikat przy pytaniu powiązany z odpowiedziami (aria-describedby): ' + brak0.opis);
    // „co dalej” w formularzu przy temacie OC bez wyniku kalkulatora: link do APK tylko przy OC gabinetu, wariant – kontakt doradcy
    await p.selectOption('#l-produkt', 'oc-beauty');
    const nx0 = await p.evaluate(() => document.getElementById('lead-next').textContent);
    const bezWj = (x) => sp(String(x).replace(/\u2060/g, ''));
    rowne('temat OC bez wyniku: „co dalej” – OC gabinetu i wariant (oc_taryfa: zakup_gabinet, zakup_bez)', bezWj(nx0), bezWj(TX.zakup_gabinet + ' ' + TX.zakup_bez));
    await nasluch(p);
    // wcześniejsze odpowiedzi w ścieżce gabinetu zostają w formularzu, ale po „Nie” nie wpływają na wynik, adres ani lead
    await klik(p, 'r-kosmetyczny');
    s = await stan(p);
    // ścieżka gabinetu zaczęta bez odpowiedzi – przycisk i pole wyniku jak dotąd (liczba osób), komunikat przy pytaniu znika
    ok(s.cta === 'Najpierw podaj liczbę osób' && s.cena === T.komunikaty_brakow.osoby && (await p.evaluate(() => !document.querySelector('#kalk-dzialalnosc .pole-brak:not([hidden])'))),
      'ścieżka gabinetu bez odpowiedzi: przycisk i pole wyniku – liczba osób, bez komunikatu przy pytaniu: ' + JSON.stringify([s.cta, s.cena]));
    for (const id of ['o-6-8', 's-300000']) await klik(p, id);
    s = await stan(p);
    ok(s.cena === `812,50${NB}zł`, 'ścieżka gabinetu bez odpowiedzi: kwota z taryfy gabinetu (650 zł × 1,25 – 6–8 osób, suma 300 000 zł): ' + s.cena);
    let o0 = (await ogl(p)).length;
    await klik(p, 'd-nie');
    s = await stan(p);
    rowne('„Nie”: ukryte pola gabinetu, podpowiedź list i opis wyszukiwarki', s.ukryte, GABINET);
    ok(s.bez && s.dz === 'nie', '„Nie”: opis wariantu widoczny');
    rowne('„Nie”: taryfa = nazwa wariantu (słowa Aneksu nr 5 pkt 3)', sp(s.taryfa), B.nazwa);
    rowne('„Nie”: kwota od razu, z groszami', [s.cena, s.dop, s.stanW], [KWOTA, 'rocznie', 'price']);
    rowne('„Nie”: opis wyliczenia bez nazwy wariantu', sp(s.opis), `Suma ${B.suma / 1000} 000 zł: ${B.skladka} zł`);
    ok(s.cta === `Poproś o${NB}polisę` && !s.ctaDis, '„Nie”: przycisk aktywny: ' + s.cta);
    rowne('„Nie”: przewodnik – 1 krok, gotowy, kroki gabinetu poza ścieżką', s.kroki, [`gotowe||Krok 1 z${NB}1 · Gotowe`, ...s.kroki.slice(1).map((k) => k.startsWith('poza||') ? k : 'BŁĄD:' + k)]);
    ok(s.kroki.slice(1).every((k) => k.startsWith('poza||')) && s.wk === null, '„Nie”: kroki 2–4 poza ścieżką, bez wskazówki pod wynikiem: ' + JSON.stringify(s.kroki));
    ok(s.coDalej === NEXT_INNE.replace(/ (z|i) /g, ` $1${NB}`).replace('Aura Expert', `Aura${NB}Expert`), '„Nie”: „Co dalej?” bez linku do APK: ' + s.coDalej);
    ok(/[?&]dzialalnosc=nie(&|$)/.test(s.q) && !/rodzaj=|osoby=|suma=/.test(s.q), '„Nie”: adres z dzialalnosc=nie, bez pól gabinetu: ' + s.q);
    let o = await ogl(p);
    rowne('„Nie”: jedno ogłoszenie (wynik, bez numeru kroku)', o.slice(o0), [`Taryfa: ${B.nazwa}. Składka roczna: ${KWOTA}.`]);
    // opis wariantu = oc_taryfa.py
    const opisW = await p.evaluate(() => ({ nazwa: document.getElementById('bez-dz-nazwa').textContent, cena: document.getElementById('bez-dz-cena').textContent,
      ochrona: document.getElementById('bez-dz-ochrona').textContent, listy: document.getElementById('bez-dz-listy').textContent, l3: document.getElementById('bez-dz-lista-3').textContent,
      ank: document.getElementById('bez-dz-ankieta').textContent, dor: document.getElementById('bez-dz-doradca').textContent,
      a: [...document.querySelectorAll('#bez-dzialalnosci a')].map((a) => a.getAttribute('href') + ' ' + a.dataset.produkt) }));
    rowne('opis wariantu = oc_taryfa.py', opisW, { nazwa: TX.nazwa, cena: TX.cena, ochrona: TX.ochrona, listy: TX.listy, l3: TX.lista_3, ank: TX.ankieta, dor: TX.doradca, a: ['#kontakt oc-beauty'] });
    ok(opisW.cena === `${B.skladka}${NB}zł rocznie, suma gwarancyjna 50${NB}000${NB}zł` && /\+92.zł rocznie, razem 442.zł\./.test(opisW.ochrona), 'opis wariantu: 350 zł rocznie, suma 50 000 zł, +92 zł → 442 zł: ' + JSON.stringify([opisW.cena, opisW.ochrona]));
    // ponowne kliknięcie „Nie” – bez ogłoszenia
    o0 = (await ogl(p)).length;
    await klik(p, 'd-nie');
    ok((await ogl(p)).length === o0, 'ponowne „Nie”: bez ogłoszenia');
    // ochrona prawna → 442
    await klik(p, 'prawna');
    s = await stan(p);
    rowne('„Nie” + ochrona prawna: kwota', [s.cena, sp(s.opis)], [KWOTA_OP, `Suma ${B.suma / 1000} 000 zł: ${B.skladka} zł, +${T[B.ochrona_prawna].skladka} zł ochrona prawna`]);
    o = await ogl(p);
    rowne('„Nie” + ochrona prawna: jedno ogłoszenie', o.slice(o0), [`Taryfa: ${B.nazwa}. Składka roczna: ${KWOTA_OP}.`]);
    ok(/prawna=1/.test(s.q) && /dzialalnosc=nie/.test(s.q), 'adres: ochrona prawna i dzialalnosc=nie: ' + s.q);
    // lead po przycisku: wariant, bez pól gabinetu
    await cta(p);
    await p.waitForTimeout(300);
    s = await stan(p);
    rowne('lead „Nie”: pola', { ...s.lead, wyl: s.lead.wyl }, { dzialalnosc: 'nie', rodzaje: '', osoby: '', suma: '', prawna: '1', ankieta: '', zabiegi: '', wyl: [] });
    rowne('lead „Nie”: zdanie wyniku', sp(s.kontakt), `Wynik kalkulatora: ${B.nazwa}, suma gwarancyjna ${B.suma / 1000} 000 zł, z ochroną prawną – ${sp(KWOTA_OP)} rocznie.`);
    ok(sp(s.leadNext) === NEXT_INNE, 'lead „Nie”: „co dalej” bez APK: ' + s.leadNext);
    // OcCalcInput (lead-schema.ts, 02 §2.3): variant z dzialalnosc, w wariancie bez businessTypes, teamSize i sumy gabinetu
    const calc = { variant: s.lead.dzialalnosc === 'nie' ? 'bez_dzialalnosci' : 'gabinet', businessTypes: s.lead.rodzaje ? s.lead.rodzaje.split(',') : [],
      teamSize: s.lead.osoby || undefined, sumInsured: s.lead.suma ? Number(s.lead.suma) : undefined };
    ok(calc.variant === 'bez_dzialalnosci' && calc.businessTypes.length === 0 && calc.teamSize === undefined && (calc.sumInsured === undefined || calc.sumInsured === B.suma),
      'lead „Nie”: OcCalcInput zgodny z regułą wariantu (lead-schema.ts): ' + JSON.stringify(calc));
    // lead idzie za kalkulatorem: „Tak” → wynik gabinetu (ukryte pola wracają), znowu link do APK
    await klik(p, 'd-tak');
    s = await stan(p);
    ok(s.ukryte.length === 0 && !s.bez, '„Tak”: pola gabinetu znowu widoczne, opis wariantu ukryty');
    const zazn = await p.evaluate(() => ['r-kosmetyczny', 'o-6-8', 's-300000', 'prawna'].map((i) => document.getElementById(i).checked));
    rowne('„Tak”: stan pól gabinetu przywrócony', zazn, [true, true, true, true]);
    ok(s.cena === `904,50${NB}zł` && sp(s.taryfa) === T.kategorie[0].nazwa, '„Tak”: kwota gabinetu (812,50 + 92 zł): ' + JSON.stringify([s.cena, s.taryfa]));
    const kaf = await p.evaluate(() => [...document.querySelectorAll('[id^="kw-"]')].map((x) => x.textContent));
    ok(kaf.every((x) => /zł rocznie$/.test(x)), '„Tak”: kafelki sum z kwotami: ' + kaf);
    rowne('„Tak”: przewodnik – 4 kroki, wszystkie gotowe', s.kroki.map((k) => k.split('|').slice(0, 2).join('|')), ['gotowe|', 'gotowe|', 'gotowe|', 'gotowe|']);
    ok(s.kroki[0].endsWith(`Krok 1 z${NB}4 · Gotowe`), '„Tak”: krok 1 z 4: ' + s.kroki[0]);
    rowne('lead „Tak”: pola gabinetu', [s.lead.dzialalnosc, s.lead.rodzaje, s.lead.osoby, s.lead.suma, s.lead.prawna], ['tak', 'kosmetyczny', '6-8', '300000', '1']);
    ok(/^Wynik kalkulatora: Gabinety kosmetyczne i.fryzjerskie \(gabinet kosmetyczny\)/.test(s.kontakt) && /APK/.test(s.leadNext), 'lead „Tak”: zdanie gabinetu i „co dalej” z APK: ' + JSON.stringify([s.kontakt, s.leadNext]));
    ok(/dzialalnosc=tak/.test(s.q) && /rodzaj=kosmetyczny/.test(s.q) && /osoby=6-8/.test(s.q) && /suma=300000/.test(s.q), '„Tak”: adres z polami gabinetu: ' + s.q);
    o = await ogl(p);
    ok(o.length === o0 + 2 && /^Taryfa: Gabinety kosmetyczne i.fryzjerskie\. Składka roczna: 904,50.zł\.$/.test(o[o.length - 1]), '„Tak”: jedno ogłoszenie kwoty gabinetu: ' + JSON.stringify(o.slice(o0)));
    // znowu „Nie” – lead z wariantem
    await klik(p, 'd-nie');
    s = await stan(p);
    ok(s.lead.dzialalnosc === 'nie' && !s.lead.rodzaje && !s.lead.osoby && !s.lead.suma && /^Wynik kalkulatora: Wariant/.test(sp(s.kontakt)) && sp(s.leadNext) === NEXT_INNE,
      '„Nie” po przycisku: lead znowu z wariantem: ' + JSON.stringify([s.lead, s.kontakt]));
    ok(p._errs.length === 0, '1: błędy JS: ' + p._errs.join('; '));
    await ctx.close();
  }

  // ---------- 2. wyszukiwarka w ścieżce „Nie”: lista nr 3 (poza wariantem), lista nr 2, a–h, lista nr 3 + a–h
  {
    const { ctx, p } = await nowa(b, { q: '?dzialalnosc=nie' });
    await nasluch(p);
    let r = await szukaj(p, 'ozono');
    ok(r.length >= 1 && r[0].id === 'zab-opt-' + POZA.id && r[0].badge.join() === 'Lista nr' + NB + '3,poza wariantem', 'lista nr 3 w wynikach: plakietki „Lista nr 3” i „poza wariantem”: ' + JSON.stringify(r[0]));
    r = await szukaj(p, 'mezoterapia igl');
    ok(r.length >= 1 && r[0].id === 'zab-opt-' + L2.id && r[0].badge.join() === 'Lista nr' + NB + '2', 'lista nr 2 w wynikach: bez plakietki „poza wariantem”: ' + JSON.stringify(r[0]));
    await wybierz(p);
    let s = await stan(p);
    ok(s.cena === KWOTA && s.wariant === TX.listy, 'zabieg z listy nr 2: kwota bez zmian, zdanie o zakresie list: ' + JSON.stringify([s.cena, s.wariant]));
    let o = await ogl(p);
    rowne('zabieg z listy nr 2: jedno ogłoszenie wyszukiwarki', o, [`${L2.nazwa} – lista nr${NB}2. Składka bez zmian.`]);
    ok(new URLSearchParams(s.q).getAll('zabieg').join() === L2.id && /dzialalnosc=nie/.test(s.q), '„Nie”: wybrany zabieg w adresie (D50): ' + s.q);
    await szukaj(p, 'ozono');
    await wybierz(p);
    s = await stan(p);
    rowne('lista nr 3: wynik bez kwoty', [s.cena, s.dop, s.stanW, /\d/.test(s.cena)], ['Zabieg spoza wariantu', '', 'outside', false]);
    rowne('lista nr 3: opis – zdanie o liście nr 3 (odesłanie – przycisk „Zapytaj doradcę” pod opisem)', sp(s.opis), sp(TX.lista_3));
    rowne('lista nr 3: przycisk aktywny „Zapytaj doradcę”', [s.cta, s.ctaDis], ['Zapytaj doradcę', false]);
    rowne('lista nr 3: #zab-wariant', s.wariant, TX.lista_3 + ' ' + TX.doradca);
    // „Zapytaj doradcę” w #zab-wariant – odnośnik do formularza z tematem OC (nie zwykły tekst)
    const wa = await p.evaluate(() => [...document.querySelectorAll('#zab-wariant a')].map((a) => [a.getAttribute('href'), a.dataset.produkt, a.textContent]));
    rowne('lista nr 3: #zab-wariant – odnośnik „Zapytaj doradcę” do formularza (temat OC)', wa, [['#kontakt', 'oc-beauty', 'Zapytaj doradcę']]);
    await p.evaluate(() => { document.getElementById('lead').elements.product.value = ''; document.querySelector('#zab-wariant a').click(); });
    ok((await p.evaluate(() => document.getElementById('lead').elements.product.value)) === 'oc-beauty', 'lista nr 3: odnośnik w #zab-wariant ustawia temat formularza OC');
    ok(sp(s.taryfa) === B.nazwa, 'lista nr 3: nazwa wariantu w wyniku');
    o = await ogl(p);
    rowne('lista nr 3: jedno ogłoszenie wyszukiwarki (bez powtórzenia #zab-wariant)', o.slice(1), [`${POZA.nazwa} – lista nr${NB}3. Zabieg spoza wariantu – bez kwoty.`]);
    ok(!o.some((t) => t.includes(TX.lista_3)), '#calc-status nie powtarza zdania #zab-wariant');
    rowne('#zab-wariant: wpis tylko przy zmianie treści', await war(p), [TX.listy, TX.lista_3 + ' ' + TX.doradca]);
    ok(s.peek.txt === 'poza wariantem', 'pasek ceny: „poza wariantem”: ' + s.peek.txt);
    await bezKwotyIStalej(p, 'Q6: „Nie” + lista nr 3');
    // lead z wynikiem „poza wariantem”
    await cta(p); await p.waitForTimeout(300);
    s = await stan(p);
    ok(s.lead.dzialalnosc === 'nie' && s.lead.zabiegi === [L2.id, POZA.id].join(',') && !s.lead.rodzaje && !s.lead.suma
      && sp(s.kontakt).startsWith(`Wynik kalkulatora: ${B.nazwa} – ${sp(TX.lista_3).charAt(0).toLowerCase()}${sp(TX.lista_3).slice(1)}`), 'lead „poza wariantem”: ' + JSON.stringify([s.lead, s.kontakt]));
    // lista nr 3 + a–h: pierwszeństwo „poza wariantem”
    await klik(p, 'ankieta'); await klik(p, 'g4-02');
    s = await stan(p);
    ok(s.cena === 'Zabieg spoza wariantu', 'lista nr 3 + a–h: poza wariantem ma pierwszeństwo: ' + s.cena);
    // usunięcie zabiegu z listy nr 3 → a–h: wycena indywidualna (jak w OC gabinetu)
    await p.evaluate((id) => document.querySelector(`.zab-chip[data-id="${id}"] .zab-chip-x`).click(), POZA.id);
    await p.waitForTimeout(650);
    s = await stan(p);
    // nota #calc-ankieta (e-mail z linkiem do APK) – tylko w ścieżce gabinetu (poprawka po weryfikacji: CRM wariantu nie zna – 00 Q14 (7))
    rowne('a–h w wariancie: wycena indywidualna, bez noty z linkiem do APK', [s.cena, s.stanW, sp(s.taryfa), s.cta, s.calcAnk], ['Składka do indywidualnej wyceny', 'individual', B.nazwa, `Poproś o${NB}wycenę indywidualną`, false]);
    await bezKwotyIStalej(p, 'Q6: „Nie” + a–h');
    const apk = await p.evaluate(() => document.getElementById('wynik').innerText + ' | ' + document.getElementById('ankieta-info').innerText);
    ok(!/APK|osobistym linkiem/.test(apk), 'a–h w wariancie: w panelu wyniku i w nocie a–h bez obietnicy linku do APK: ' + apk);
    ok(s.wariant === TX.listy, 'po usunięciu zabiegu z listy nr 3: zdanie o zakresie list: ' + s.wariant);
    o = await ogl(p);
    ok(sp(o[o.length - 1]) === `Usunięto z wybranych: ${POZA.nazwa}. Taryfa: ${B.nazwa}. Składka do indywidualnej wyceny – ${T.powody_wyceny_indywidualnej.ankieta}.`, 'usunięcie: jedno ogłoszenie z nowym wynikiem: ' + o[o.length - 1]);
    const wzor = await p.evaluate(() => { const w = document.getElementById('ankieta-wzor'); return w.getClientRects().length > 0 && /po zalogowaniu w.Strefie Klienta/.test(w.textContent); });
    ok(wzor, 'a–h w wariancie: zdanie o pustym wzorze ankiety w Strefie widoczne');
    s = await stan(p);
    ok(sp(s.kontakt) === `Wynik kalkulatora: ${B.nazwa}, składka do indywidualnej wyceny – ${T.powody_wyceny_indywidualnej.ankieta}. Zabiegi wymagające ankiety: h) Toksyna botulinowa. Wybrane zabiegi: ${L2.nazwa} (lista nr 2).`,
      'lead a–h w wariancie (idzie za kalkulatorem): ' + s.kontakt);
    // „Wykonuję…” bez pozycji a–h (Q6): bez kwoty wariantu, przycisk nieaktywny
    await klik(p, 'g4-02');
    s = await stan(p);
    rowne('„Nie” + „Wykonuję…” bez pozycji a–h: bez kwoty', [s.cena, s.dop, s.opis, s.stanW, s.peek.txt, s.cta, s.ctaDis, s.kontakt],
      ['Zaznacz zabiegi wymagające ankiety.', '', null, 'empty', 'Zaznacz zabiegi wymagające ankiety.', 'Najpierw zaznacz zabiegi wymagające ankiety', true, null]);
    await bezKwotyIStalej(p, 'Q6: „Nie” + „Wykonuję…” bez pozycji a–h');
    await klik(p, 'g4-02');
    // w ścieżce gabinetu zdanie o osobistym linku (span#ankieta-info-link) wraca
    await klik(p, 'd-tak');
    ok(await p.evaluate(() => { const e = document.getElementById('ankieta-info-link'); return !!e && e.getClientRects().length > 0 && /APK/.test(e.textContent); }), '„Tak” + a–h: zdanie o osobistym linku do APK w nocie a–h widoczne');
    await klik(p, 'd-nie');
    // bez a–h: znowu kwota wariantu
    await klik(p, 'ankieta');
    s = await stan(p);
    ok(s.cena === KWOTA && s.stanW === 'price', 'bez a–h: kwota wariantu: ' + s.cena);
    const nota6 = await p.evaluate(() => document.getElementById('calc-note').innerText);
    ok(sp(nota6).includes(sp(TX.stala_bez_dz)) && !sp(nota6).includes(sp(TX.stala)) && !/osób|Przy działalności/.test(nota6), 'Q6: przy kwocie wariantu nota ze zdaniem o wariancie (warunek o ankiecie, bez liczby osób i bez zdań gabinetu): ' + sp(nota6));
    await klik(p, 'd-tak');
    const notaT = await p.evaluate(() => document.getElementById('calc-note').innerText);
    ok(sp(notaT).includes(sp(TX.stala)) && !sp(notaT).includes(sp(TX.stala_bez_dz)) && /Przy działalności gospodarczej/.test(sp(notaT)), 'Q6: po „Tak” nota gabinetu: ' + sp(notaT));
    await klik(p, 'd-nie');
    ok(!/orientacyjn|szacunkow|około|najczęściej|polecan|rekomend|do potwierdzenia/i.test(s.tekst), 'kalkulator OC w ścieżce „Nie”: bez słów o niepewności kwoty i rekomendacji');
    ok(!/zrobiłaś|zrobiłeś|(?<!\p{L})prowadząc[ay](?!\p{L})|\(-?[ay]\)/u.test(s.tekst), 'kalkulator OC w ścieżce „Nie”: formy neutralne');
    ok(p._errs.length === 0, '2: błędy JS: ' + p._errs.join('; '));
    await ctx.close();
  }

  // ---------- 2b. pozycje a–h w wyszukiwarce na ścieżce „Nie”: ta sama lista wyników co na „Tak”, wybór zaznacza pozycję i daje wycenę
  //            indywidualną (dawniej „toksyna”, „nici”, „hifu” i „kwas” kończyły się błędem skryptu – rekord a–h bez pola listy)
  {
    const { ctx, p } = await nowa(b, { w: 390, h: 844 });
    const FRAZY = ['toksyna', 'nici', 'hifu', 'kwas'];
    const wyniki = async (id) => {
      await klik(p, id);
      const w = {};
      for (const f of FRAZY) w[f] = await szukaj(p, f);
      return w;
    };
    const tak = await wyniki('d-tak'), nie = await wyniki('d-nie');
    for (const f of FRAZY) {
      ok(tak[f].some((o) => /^zab-opt-g4-/.test(o.id)), `dane testu: „${f}” na „Tak” pokazuje pozycję a–h: ` + pokaz(tak[f]));
      rowne(`„Nie”, „${f}”: te same wyniki co na „Tak”`, nie[f].map((o) => o.id), tak[f].map((o) => o.id));
    }
    ok(p._errs.length === 0, '2b: wyszukiwanie pozycji a–h bez błędów JS: ' + p._errs.join('; '));
    const t = await szukaj(p, 'toksyna');
    ok(t.length === 1 && t[0].badge.join() === `Ankieta, poz.${NB}h)`, '„Nie”, „toksyna”: jedna pozycja z plakietką ankiety, bez „poza wariantem”: ' + pokaz(t));
    if (t.length) {
      await wybierz(p);
      const s = await stan(p);
      ok(await p.evaluate(() => document.getElementById('ankieta').checked && document.getElementById('g4-02').checked), '„Nie”, wybór toksyny: zaznaczone pole ankiety i pozycja h)');
      rowne('„Nie”, wybór toksyny: wycena indywidualna', [s.cena, s.stanW], ['Składka do indywidualnej wyceny', 'individual']);
      await bezKwotyIStalej(p, 'Q6: „Nie” + toksyna z wyszukiwarki');
    }
    ok(p._errs.length === 0, '2b: błędy JS: ' + p._errs.join('; '));
    await ctx.close();
  }

  // ---------- 3. przewodnik: brak odpowiedzi, cofnięcie ścieżki gabinetu, „Tak”, „Nie” – jedno ogłoszenie na zmianę
  {
    const { ctx, p } = await nowa(b);
    await nasluch(p);
    await klik(p, 'r-kosmetyczny');
    await klik(p, 'r-kosmetyczny');
    let o = await ogl(p);
    rowne('cofnięcie ścieżki gabinetu bez odpowiedzi: krok 1 i brak odpowiedzi na pytanie', o, [`Krok 3 z${NB}4. Podaj liczbę osób wykonujących zabiegi.`, `Krok 1 z${NB}4. ${TX.brak}`]);
    await klik(p, 'd-tak');
    let s = await stan(p);
    o = await ogl(p);
    rowne('„Tak”: krok 2 z 4 i jedno ogłoszenie', [s.kroki[1].split('|')[1], o.slice(2)], ['step', [`Krok 2 z${NB}4. Zaznacz rodzaj działalności.`]]);
    await klik(p, 'd-tak');
    ok((await ogl(p)).length === 3, 'ponowne „Tak”: bez ogłoszenia');
    await klik(p, 'd-nie');
    await klik(p, 'd-tak');
    o = await ogl(p);
    rowne('„Nie” → „Tak”: po jednym ogłoszeniu (kwota wariantu, potem krok 2)', o.slice(3), [`Taryfa: ${B.nazwa}. Składka roczna: ${KWOTA}.`, `Krok 2 z${NB}4. Zaznacz rodzaj działalności.`]);
    // klawiatura: strzałka w grupie Tak / Nie zmienia odpowiedź
    await p.focus('#d-tak'); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(650);
    s = await stan(p);
    ok(s.dz === 'nie' && s.cena === KWOTA && (await p.evaluate(() => document.activeElement.id)) === 'd-nie', 'klawiatura: strzałka → „Nie”, fokus zostaje w grupie');
    // „Dla kogo” przy „Nie”: kafelek nie zaznacza ukrytego rodzaju, fokus na odpowiedzi, komunikat
    await p.evaluate(() => document.querySelector('.pro[data-rodzaj="kosmetologiczny"]').click());
    await p.waitForTimeout(650);
    s = await stan(p);
    const dk = await p.evaluate(() => ({ zazn: document.getElementById('r-kosmetologiczny').checked, fokus: document.activeElement.id }));
    ok(!dk.zazn && dk.fokus === 'd-nie' && s.cena === KWOTA && s.dz === 'nie', '„Dla kogo” przy „Nie”: bez zaznaczenia ukrytego rodzaju, fokus na „Nie”: ' + JSON.stringify(dk));
    o = await ogl(p);
    // komunikat neutralny: bez wskazywania odpowiedzi „Tak” (inny zawód bez działalności – 00 Q14), zdania z oc_taryfa (profil, doradca)
    const prof = await p.evaluate(() => document.querySelector('.pro[data-rodzaj="kosmetologiczny"] strong').textContent);
    rowne('„Dla kogo” przy „Nie”: komunikat (oc_taryfa: profil, doradca)', o[o.length - 1], `Wybrano profil: ${prof}. ${TX.profil} ${TX.doradca}`);
    ok(!/Tak/.test(o[o.length - 1]), '„Dla kogo” przy „Nie”: komunikat nie wskazuje odpowiedzi „Tak”: ' + o[o.length - 1]);
    ok(p._errs.length === 0, '3: błędy JS: ' + p._errs.join('; '));
    await ctx.close();
  }

  // ---------- 3b. D50 (22.12.2026): zabieg z innej listy a przełączenie „Tak” ↔ „Nie” – 980 zł → 350 zł → 980 zł, zabieg i rodzaj zostają
  {
    const { ctx, p } = await nowa(b, { q: `?dzialalnosc=tak&rodzaj=kosmetyczny&osoby=1-5&suma=200000&zabieg=${L2.id}` });
    const kwoty = [];
    for (const id of ['', 'd-nie', 'd-tak']) {
      if (id) await klik(p, id);
      const s = await stan(p);
      kwoty.push([s.cena, await p.evaluate(() => document.getElementById('taryfa-powod').hidden), new URLSearchParams(s.q).getAll('zabieg').join()]);
    }
    rowne('D50: „Tak” → „Nie” → „Tak” z zabiegiem z listy nr 2 (kwota, przyczyna ukryta, zabieg w adresie)', kwoty,
      [[`980,00${NB}zł`, false, L2.id], [KWOTA, true, L2.id], [`980,00${NB}zł`, false, L2.id]]);
    ok(p._errs.length === 0, 'D50, „Tak” ↔ „Nie”: błędy JS: ' + p._errs.join('; '));
    await ctx.close();
  }

  // ---------- 4. adres i dawne odnośniki
  for (const [q, oczek] of [
    ['?dzialalnosc=nie', { dz: 'nie', cena: KWOTA, prawna: false }],
    ['?dzialalnosc=nie&prawna=1', { dz: 'nie', cena: KWOTA_OP, prawna: true }],
    ['?dzialalnosc=nie&rodzaj=kosmetyczny&osoby=6-8&suma=300000', { dz: 'nie', cena: KWOTA, prawna: false }],
    // D50: zabiegi w adresie – w wariancie listy nr 1 i 2 jedną składką, zabieg z listy nr 3 poza wariantem; w ścieżce gabinetu taryfa pełna
    [`?dzialalnosc=nie&zabieg=${L2.id}`, { dz: 'nie', cena: KWOTA, prawna: false }],
    [`?dzialalnosc=nie&rodzaj=kosmetyczny&zabieg=${L2.id}`, { dz: 'nie', cena: KWOTA, prawna: false }],
    [`?dzialalnosc=tak&rodzaj=kosmetyczny&osoby=1-5&suma=200000&zabieg=${L2.id}`, { dz: 'tak', cena: `980,00${NB}zł`, prawna: false }],
    ['?dzialalnosc=tak&rodzaj=kosmetyczny&osoby=1-5&suma=200000', { dz: 'tak', cena: `500,00${NB}zł`, prawna: false }],
    ['?rodzaj=kosmetyczny&osoby=1-5&suma=200000', { dz: '', cena: `500,00${NB}zł`, prawna: false }],
    ['?dzialalnosc=moze&rodzaj=kosmetologiczny&osoby=1-5&suma=100000', { dz: '', cena: `650,00${NB}zł`, prawna: false }],
  ]) {
    const { ctx, p } = await nowa(b, { q, w: 390, h: 844 });
    let s = await stan(p);
    const prawna = await p.evaluate(() => document.getElementById('prawna').checked);
    rowne(`adres ${q}`, { dz: s.dz, cena: s.cena, prawna }, oczek);
    ok(s.ukryte.length === (oczek.dz === 'nie' ? GABINET.length : 0), `adres ${q}: pola gabinetu ${oczek.dz === 'nie' ? 'ukryte' : 'widoczne'}`);
    // dawne odnośniki bez parametru: przewodnik nie zatrzymuje się na pytaniu – kwota na pasku ceny
    if (oczek.dz !== 'nie') ok(s.peek.k === null && s.peek.txt === oczek.cena && s.kroki.every((k) => k.startsWith('gotowe||')), `adres ${q}: przewodnik bez bieżącego kroku, kwota na pasku ceny: ` + JSON.stringify([s.peek, s.kroki]));
    else ok(s.peek.k === null && s.peek.txt === oczek.cena, `adres ${q}: kwota wariantu na pasku ceny: ` + JSON.stringify(s.peek));
    if (q.includes('rodzaj=') && oczek.dz === 'nie') {
      await klik(p, 'prawna');
      s = await stan(p);
      ok(!/rodzaj=|osoby=|suma=/.test(s.q) && /dzialalnosc=nie/.test(s.q), `adres ${q}: po zmianie bez pól gabinetu: ` + s.q);
    }
    if (q.includes('moze')) ok(!/dzialalnosc=/.test((await (async () => { await klik(p, 'prawna'); return (await stan(p)).q; })())), 'nieznana wartość dzialalnosc pominięta (bez zapisu w adresie)');
    ok(p._errs.length === 0, `adres ${q}: błędy JS: ` + p._errs.join('; '));
    await ctx.close();
  }

  // ---------- 5. bez JS: pytanie i opis wariantu widoczne, w polu wyniku bez kwoty
  {
    const { ctx, p } = await nowa(b, { js: false, w: 390, h: 844 });
    const r = await p.evaluate(() => {
      const vis = (e) => !!e && e.getClientRects().length > 0;
      return { pyt: vis(document.getElementById('kalk-dzialalnosc')), radia: [...document.querySelectorAll('#calc input[name="dzialalnosc"]')].map((i) => vis(i.nextElementSibling) && !i.checked),
        bez: vis(document.getElementById('bez-dzialalnosci')), cenaW: document.getElementById('bez-dz-cena').textContent,
        wynik: document.getElementById('wynik').textContent, cena: document.getElementById('cena').textContent,
        ns: [...document.querySelectorAll('#wynik noscript')].map((n) => n.textContent).join(' ') };
    });
    ok(r.pyt && r.radia.join() === 'true,true', 'bez JS: pytanie i odpowiedzi widoczne, nic nie zaznaczone: ' + JSON.stringify(r.radia));
    ok(r.bez && r.cenaW === TX.cena, 'bez JS: opis wariantu z kwotą wariantu widoczny: ' + r.cenaW);
    ok(r.cena === TX.brak && !/\d+,\d\d.zł/.test(r.wynik), 'bez JS: w polu wyniku bez kwoty – pierwsze pytanie: ' + r.cena);
    ok(/wariantu bez działalności gospodarczej/.test(r.ns), 'bez JS: notka – gdzie jest składka wariantu: ' + r.ns);
    await ctx.close();
  }

  // ---------- 6. szerokości: przewijanie w poziomie, Tak / Nie obok siebie, axe, zrzuty
  fs.mkdirSync(ZRZUTY, { recursive: true });
  for (const w of [320, 360, 390, 1280]) {
    const { ctx, p } = await nowa(b, { w, h: w < 1000 ? 844 : 900 });
    const poziom = () => p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    const obok = await p.evaluate(() => { const l = [...document.querySelectorAll('#kalk-dzialalnosc .opt label')].map((x) => x.getBoundingClientRect()); return Math.abs(l[0].top - l[1].top) < 1 && l[0].right <= l[1].left; });
    ok(obok, `${w}: Tak / Nie obok siebie`);
    ok((await poziom()) <= 0, `${w}: start – przewijanie w poziomie (${await poziom()} px)`);
    if (w === 320 || w === 1280) await axe(p, `${w} start`);
    if (w === 390 || w === 1280) await zrzut(p, `q14-kalkulator-${w}-gabinet.png`);
    await klik(p, 'd-nie');
    ok((await poziom()) <= 0, `${w}: „Nie” – przewijanie w poziomie (${await poziom()} px)`);
    const przelew = await p.evaluate(() => [...document.querySelectorAll('#bez-dzialalnosci p, #kalk-dzialalnosc .opt label, #wynik .tariff, #wynik .price, #cena-opis')].filter((e) => e.scrollWidth > e.clientWidth + 1).map((e) => e.id || e.className));
    ok(przelew.length === 0, `${w}: „Nie” – tekst bez przelewania: ${przelew}`);
    if (w === 320 || w === 1280) await axe(p, `${w} „Nie”`);
    if (w === 390 || w === 1280) {
      await klik(p, 'prawna');
      await zrzut(p, `q14-kalkulator-${w}-bez-dzialalnosci.png`);
      await klik(p, 'prawna');
    }
    await szukaj(p, 'ozono'); await wybierz(p);
    ok((await poziom()) <= 0, `${w}: „Nie” + lista nr 3 – przewijanie w poziomie (${await poziom()} px)`);
    if (w === 320 || w === 1280) await axe(p, `${w} „Nie” + lista nr 3`);
    if (w === 390 || w === 1280) await zrzut(p, `q14-kalkulator-${w}-poza-wariantem.png`);
    await szukaj(p, 'ozono');
    ok((await poziom()) <= 0, `${w}: lista wyników z plakietką „poza wariantem” – przewijanie w poziomie`);
    if (w === 320) await axe(p, `${w} lista wyników („poza wariantem”)`);
    ok(p._errs.length === 0, `${w}: błędy JS: ` + p._errs.join('; '));
    await ctx.close();
  }

  await b.close();
  console.log(`asercje: ${asercje}`);
  console.log(bledy.length ? 'BŁĘDY (' + bledy.length + '):\n' + bledy.join('\n') : 'OK');
  process.exit(bledy.length ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
