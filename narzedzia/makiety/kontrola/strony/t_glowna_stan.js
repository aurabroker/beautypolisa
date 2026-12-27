// Strona główna (makieta-v3.html) – stan kalkulatorów i formularza kontaktu (raport 16, rozdz. 3.3; 17.11.2026):
//   0. hero (00, Q14 (8) – decyzja zleceniodawcy z 21.12.2026 „zostaje 400”): widoczny tekst mówi wyłącznie o OC gabinetu – lead „OC gabinetu
//      w programie z ERGO Hestią od 400 zł rocznie.”, liczby „od 400 zł” i „100 000–300 000 zł” (taryfa-oc-beauty.json), bez najniższej składki OC
//      (wariant bez działalności); trzecia liczba bez „stałej” taryfy (00, Q6); najniższa składka OC zostaje na kaflu i w przełączniku;
//   1. powrót „wstecz” bez bfcache: pola przywrócone bez zdarzenia change → pageshow przelicza OC i Tax (wynik = zaznaczenie),
//      a formularz kontaktu dostaje właściwy tekst „co dalej” (syncCalc); od 21.12.2026 (Q14) także odpowiedź „Nie” na pytanie
//      o działalność gospodarczą (kwota wariantu, pola gabinetu ukryte);
//   2. odpowiedzi kalkulatorów w adresie (?rodzaj=…&osoby=…&suma=…, ?przychody=…&sumaTax=…&spory=…) – zapis i odtworzenie przy wejściu;
//      zakładka kalkulatora w kotwicy (#kalkulator-tax) po kliknięciu;
//   3. nieaktywny przycisk OC: komunikat przy polu z brakiem (.pole-brak, aria-describedby), znika po uzupełnieniu; od poprawek po
//      weryfikacji Q14 (21.12.2026 – zmiana celowa) na starcie, bez odpowiedzi, brakiem jest pierwsze pytanie (#kalk-dzialalnosc-brak,
//      fokus na „Tak”), po „Tak” – rodzaj działalności, potem liczba osób;
//   4. formularz kontaktu: stan wysyłania (disabled, aria-busy, „Wysyłanie…”), błąd sieci (?symulacja=blad-wysylki: dane zostają,
//      role=alert z następnym krokiem), podziękowanie po sukcesie; długi tekst bez spacji nie rozpycha strony (320 px).
// Strona v4 (docs/koncepcja/design/v4/index.html przez MAKIETA=…; rozpoznanie – wersja(), po tokenie w :root): części 1–5 bez zmian, w hero (0)
//   ta sama treść w układzie v4 – zdanie z kwotą bez kropki, jedyna kwota „od 400 zł rocznie” (.hero-kwota), bez nadtytułu; wariant bez
//   działalności i zakres sum gwarancyjnych gabinetu stoją na karcie OC (#oc-beauty .oc-warianty). Tax Protect (1b) jest nadal stroną v3.
// Uruchom: node narzedzia/makiety/kontrola/strony/t_glowna_stan.js (kod 1 przy błędzie). Bez zrzutów.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
// MAKIETA=<ścieżka> – inna kopia strony głównej (np. test mutacyjny); domyślnie makieta z repozytorium
const URL = 'file://' + (process.env.MAKIETA ? path.resolve(process.env.MAKIETA) : path.resolve(__dirname, '../../../../docs/koncepcja/design/v3/makieta-v3.html'));
const NB = ' ';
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
const bledy = []; let asercje = 0;
const ok = (w, opis) => { asercje++; if (!w) bledy.push(opis); };

(async () => {
  const b = await chromium.launch();
  const W = await wersja(b, URL), v4 = W === 'v4';
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(e.message));

  // 0. hero – wyłącznie OC gabinetu (Q14 (8)), bez „stałej” taryfy (Q6); oczekiwania z taryfy, nie ze strony
  const T = JSON.parse(fs.readFileSync(path.resolve(__dirname, '../../../../docs/koncepcja/snippets/taryfa-oc-beauty.json'), 'utf8'));
  const odGab = Math.min(...T.kategorie.flatMap((k) => Object.values(k.skladka))), odOc = T.bez_dzialalnosci.skladka;
  const sumy = `${Math.min(...T.sumy) / 1000}${NB}000–${Math.max(...T.sumy) / 1000}${NB}000${NB}zł`;
  await p.goto(URL, { waitUntil: 'load' });
  const h = await p.evaluate((v4) => {
    const e = document.querySelector('main .scene--hero'), t = (s) => { const x = e.querySelector(s); return x && x.textContent; };
    return { h1: t('h1'), eyebrow: t('.eyebrow'), lead: t(v4 ? '.hero-lead' : '.lead'), tekst: e.innerText, kwota: t('.hero-kwota'),
      liczby: [...(v4 ? document.querySelectorAll('#oc-beauty .oc-warianty > div') : e.querySelectorAll('.figures > div'))].map((d) => [d.querySelector('dt').textContent, d.querySelector('dd').textContent]),
      kafel: document.querySelector('#oc-beauty .product-price').textContent, tab: document.getElementById('tab-oc').textContent };
  }, v4);
  const zw = (x) => String(x).replace(/\s+/g, ' ').trim(), H1 = 'Ochrona szyta na miarę Twojego salonu';
  ok(h.lead.replace(/\u00a0/g, ' ') === `OC gabinetu w programie z ERGO Hestią od ${odGab} zł rocznie${v4 ? '' : '.'}`, '0. lead hero – OC gabinetu z taryfy: ' + h.lead);
  if (v4) {
    const karta = [['OC gabinetu', `od ${odGab} zł rocznie`], ['Bez działalności gospodarczej', `${odOc} zł rocznie`], ['Sumy gwarancyjne gabinetu', zw(sumy)]];
    const kwotyHero = (h.tekst.match(/\d[\d\s]*zł/g) || []).map(zw);
    ok(zw(h.kwota) === `od ${odGab} zł rocznie` && kwotyHero.join() === `${odGab} zł` && JSON.stringify(h.liczby.map((x) => x.map(zw))) === JSON.stringify(karta),
      '0. jedyna kwota hero – OC gabinetu; warianty i sumy na karcie OC: ' + JSON.stringify([h.kwota, kwotyHero, h.liczby]));
  } else ok(h.liczby.length === 3 && h.liczby[0][1] === `od ${odGab}${NB}zł` && h.liczby[1][1] === sumy && /gabinetu/.test(h.liczby[0][0]) && /gabinetu/.test(h.liczby[1][0]), '0. liczby hero – OC gabinetu: ' + JSON.stringify(h.liczby));
  ok(odGab === 400 && odOc === 350 && !new RegExp('\\b' + odOc + '\\b').test(h.tekst), '0. hero bez najniższej składki OC (wariant bez działalności): ' + h.tekst);
  ok(!/stał/i.test(h.tekst), '0. hero bez „stałej” taryfy / składki (warunek o ankiecie – przy kalkulatorze i w FAQ): ' + h.tekst);
  // v4: H1 z twardą spacją, bez nadtytułu – H1 jest pierwszym tekstem hero
  ok(v4 ? zw(h.h1) === H1 && h.eyebrow === null && zw(h.tekst).startsWith(H1) : h.h1 === H1 && /^OC dla salonów beauty/.test(h.eyebrow), '0. hero mówi do salonów (eyebrow, H1): ' + h.eyebrow + ' / ' + h.h1);
  ok(h.kafel.includes(String(odOc)) && h.tab.includes(`od ${odOc}${NB}zł`), '0. najniższa składka OC na kaflu produktu i w przełączniku kalkulatora: ' + h.kafel + ' / ' + h.tab);

  // 1. pola przywrócone bez change (jak przeglądarka po powrocie bez bfcache) → pageshow
  await p.goto(URL, { waitUntil: 'load' });
  await p.evaluate(() => {
    ['r-kosmetologiczny', 'o-1-5', 's-200000'].forEach((id) => { document.getElementById(id).checked = true; });
    // Tax Protect bez wartości domyślnych od 19.12.2026 (00 D46 d – zmiana celowa): trzy odpowiedzi, także liczba sporów
    document.getElementById('t-r3').checked = true; document.getElementById('t-s2').checked = true; document.getElementById('t-d1').checked = true;
    document.getElementById('l-produkt').value = 'tax-protect';
    window.dispatchEvent(new PageTransitionEvent('pageshow', { persisted: false }));
  });
  let st = await p.evaluate(() => ({
    oc: document.getElementById('cena').textContent, cta: document.getElementById('cta-oferta').getAttribute('aria-disabled'),
    tax: document.getElementById('tax-cena').textContent, taxT: document.getElementById('tax-taryfa').textContent,
    next: document.getElementById('lead-next').textContent,
  }));
  ok(st.oc === `790,00${NB}zł` && st.cta === null, '1. OC po pageshow: ' + JSON.stringify(st));
  ok(st.tax === `2${NB}701${NB}zł` && /do 1.mln.zł/.test(st.taxT), '1. Tax po pageshow: ' + JSON.stringify(st));
  ok(/skontaktuje się z.Tobą i.poprowadzi wniosek/.test(st.next) && !/Przy OC/.test(st.next), '1. „co dalej” po pageshow: ' + st.next);

  // 1b. prawdziwy powrót „wstecz” (zaznaczenia przez kliknięcie, przejście na podstronę i powrót)
  await p.goto(URL, { waitUntil: 'load' });
  for (const id of ['r-fryzjerski', 'o-6-8', 's-300000']) await p.locator('#' + id).click();
  await p.goto('file://' + path.resolve(__dirname, '../../../../docs/koncepcja/design/v3/tax-protect.html'), { waitUntil: 'load' });
  await p.goBack({ waitUntil: 'load' }); await p.waitForTimeout(300);
  st = await p.evaluate(() => ({ oc: document.getElementById('cena').textContent, q: location.search,
    zazn: ['r-fryzjerski', 'o-6-8', 's-300000'].every((id) => document.getElementById(id).checked) }));
  ok(st.zazn && st.oc === `812,50${NB}zł`, '1b. powrót wstecz: wynik = zaznaczenie: ' + JSON.stringify(st));

  // 1c. Q14 (21.12.2026): odpowiedź „Nie” przywrócona bez change (jak po powrocie bez bfcache) – pageshow przelicza wariant bez działalności
  //     i ukrywa pola gabinetu (stan pól gabinetu zostaje, ale nie liczy się do wyniku)
  const zPowrotu = st;
  await p.evaluate(() => { document.getElementById('d-nie').checked = true; window.dispatchEvent(new PageTransitionEvent('pageshow', { persisted: false })); });
  st = await p.evaluate(() => ({ oc: document.getElementById('cena').textContent, ukryte: ['kalk-rodzaje', 'kalk-osoby', 'kalk-sumy'].every((id) => document.getElementById(id).hidden),
    opis: !document.getElementById('bez-dzialalnosci').hidden }));
  ok(st.oc === `350,00${NB}zł` && st.ukryte && st.opis, '1c. „Nie” po pageshow: kwota wariantu, pola gabinetu ukryte: ' + JSON.stringify(st));
  st = zPowrotu;

  // 2. adres: zapis i odtworzenie
  ok(/rodzaj=fryzjerski/.test(st.q) && /osoby=6-8/.test(st.q) && /suma=300000/.test(st.q), '2. odpowiedzi OC w adresie: ' + st.q);
  await p.goto(URL + '?rodzaj=kosmetyczny&rodzaj=tatuaz&osoby=1-5&suma=100000&prawna=1&przychody=r500&sumaTax=t100&spory=1&produkt=oc-beauty', { waitUntil: 'load' });
  st = await p.evaluate(() => ({ oc: document.getElementById('cena').textContent, tax: document.getElementById('tax-cena').textContent,
    prawna: document.getElementById('prawna').checked, sel: document.getElementById('l-produkt').value }));
  ok(st.oc === `942,00${NB}zł` && st.prawna, '2. odtworzenie OC z adresu: ' + JSON.stringify(st));
  ok(st.tax === `2${NB}581${NB}zł`, '2. odtworzenie Tax z adresu: ' + JSON.stringify(st));
  ok(st.sel === 'oc-beauty', '2. ?produkt= zostaje: ' + st.sel);
  await p.goto(URL + '?rodzaj=<script>&osoby=99&suma=1', { waitUntil: 'load' });
  st = await p.evaluate(() => ({ n: document.querySelectorAll('#calc input:checked').length, cta: document.getElementById('cta-oferta').getAttribute('aria-disabled') }));
  ok(st.n === 0 && st.cta === 'true', '2. nieznane wartości w adresie pominięte: ' + JSON.stringify(st));
  await p.goto(URL, { waitUntil: 'load' });
  await p.locator('#tab-tax').click();
  ok((await p.evaluate(() => location.hash)) === '#kalkulator-tax', '2. zakładka Tax w kotwicy');
  await p.keyboard.press('ArrowLeft');
  ok((await p.evaluate(() => location.hash)) === '#kalkulator-oc', '2. zakładka OC (strzałka) w kotwicy');

  // 3. komunikat braku przy polu – na starcie pierwsze pytanie (Q14, poprawka po weryfikacji), po „Tak” rodzaj działalności
  await p.goto(URL, { waitUntil: 'load' });
  await p.locator('#cta-oferta').click({ force: true });
  st = await p.evaluate(() => { const b = document.getElementById('kalk-dzialalnosc-brak'), a = document.activeElement;
    return { vis: !!b && !b.hidden, rodz: !!document.getElementById('kalk-rodzaje-brak'), fokus: a.id, opis: a.getAttribute('aria-describedby') || '' }; });
  ok(st.vis && !st.rodz && st.fokus === 'd-tak' && st.opis.split(' ').includes('kalk-dzialalnosc-brak'), '3. start: brak odpowiedzi na pierwsze pytanie przy polu: ' + JSON.stringify(st));
  await p.locator('#d-tak').click();
  st = await p.evaluate(() => { const b = document.getElementById('kalk-dzialalnosc-brak'); return { hid: !b || b.hidden, opis: document.getElementById('d-tak').getAttribute('aria-describedby') || '' }; });
  ok(st.hid && !st.opis.includes('kalk-dzialalnosc-brak'), '3. komunikat przy pytaniu znika po „Tak”: ' + JSON.stringify(st));
  await p.locator('#cta-oferta').click({ force: true });
  st = await p.evaluate(() => { const b = document.getElementById('kalk-rodzaje-brak'), a = document.activeElement;
    return { vis: !!b && !b.hidden, txt: b && b.textContent, fokus: a.id, opis: a.getAttribute('aria-describedby') || '' }; });
  ok(st.vis && st.fokus === 'r-kosmetyczny' && st.opis.split(' ').includes('kalk-rodzaje-brak'), '3. brak rodzaju przy polu: ' + JSON.stringify(st));
  await p.locator('#r-kosmetyczny').click();
  st = await p.evaluate(() => { const b = document.getElementById('kalk-rodzaje-brak');
    return { hid: b.hidden, opis: document.getElementById('r-kosmetyczny').getAttribute('aria-describedby') || '' }; });
  ok(st.hid && !st.opis.includes('kalk-rodzaje-brak'), '3. komunikat znika po uzupełnieniu: ' + JSON.stringify(st));
  await p.locator('#cta-oferta').click({ force: true });
  st = await p.evaluate(() => ({ b: !!document.getElementById('kalk-osoby-brak') && !document.getElementById('kalk-osoby-brak').hidden, fokus: document.activeElement.id }));
  ok(st.b && st.fokus === 'o-1-5', '3. brak liczby osób przy polu: ' + JSON.stringify(st));

  // 4. formularz: wysyłanie i błąd sieci
  for (const [sym, wynik] of [['blad-wysylki', 'blad'], ['', 'ok']]) {
    await p.goto(URL + (sym ? '?symulacja=' + sym : '') + '#kontakt', { waitUntil: 'load' });
    await p.selectOption('#l-produkt', 'oc-beauty');
    await p.fill('#l-imie', 'Anna Nowak'); await p.fill('#l-email', 'anna@salon.example');
    await p.locator('#lead button[type=submit]').click();
    st = await p.evaluate(() => { const f = document.getElementById('lead'), btn = f.querySelector('button[type=submit]');
      return { busy: f.getAttribute('aria-busy'), dis: btn.disabled, t: btn.textContent.trim() }; });
    ok(st.busy === 'true' && st.dis && st.t === 'Wysyłanie…', `4. ${wynik}: stan wysyłania: ` + JSON.stringify(st));
    await p.waitForTimeout(900);
    st = await p.evaluate(() => { const f = document.getElementById('lead'), btn = f.querySelector('button[type=submit]'), a = document.getElementById('lead-blad');
      return { hidden: f.hidden, busy: f.getAttribute('aria-busy'), dis: btn.disabled, alert: a.getAttribute('role'), blad: a.textContent,
        imie: document.getElementById('l-imie').value, status: document.getElementById('lead-status').textContent, fokus: document.activeElement.id || document.activeElement.tagName }; });
    if (wynik === 'blad') ok(!st.hidden && st.busy === 'false' && !st.dis && st.alert === 'alert' && /spróbuj ponownie/.test(st.blad) && st.imie === 'Anna Nowak', '4. błąd sieci: ' + JSON.stringify(st));
    else ok(st.hidden && /^Dziękujemy, Anna\./.test(st.status) && st.fokus === 'lead-status', '4. wysłano: ' + JSON.stringify(st));
  }

  // 5. długi tekst bez spacji przy 320 px (wyszukiwarka i podziękowanie)
  await p.setViewportSize({ width: 320, height: 640 });
  await p.goto(URL, { waitUntil: 'load' });
  await p.fill('#zab-q', 'x'.repeat(60));
  await p.waitForTimeout(100);
  ok((await p.evaluate(() => document.documentElement.scrollWidth)) <= 320, '5. 320 px: długa fraza w wyszukiwarce bez przewijania w poziomie');
  await p.selectOption('#l-produkt', 'oc-beauty'); await p.fill('#l-imie', 'a'.repeat(70) + '@salon.example'); await p.fill('#l-email', 'anna@salon.example');
  await p.locator('#lead button[type=submit]').click(); await p.waitForTimeout(900);
  ok((await p.evaluate(() => document.documentElement.scrollWidth)) <= 320, '5. 320 px: długie imię w podziękowaniu bez przewijania w poziomie');
  ok(errs.length === 0, 'błędy JS: ' + errs.join('; '));

  await b.close();
  console.log(`strona ${W}; asercje: ${asercje}`);
  console.log(bledy.length ? 'BŁĘDY (' + bledy.length + '):\n' + bledy.join('\n') : 'OK');
  process.exit(bledy.length ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
