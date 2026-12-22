// oc-beauty.html: odnośnik #slug przy aktywnym filtrze – przewinięcie i czyszczenie filtra (raport); dawny slug pozycji g) w brzmieniu
// z CRM (alias, Q5 a – 21.12.2026) → „Nici PDO, PLLA i PLA/CL” (werdykt). makieta-v3.html: link do wyceny OC z wybranym zabiegiem
// z innej listy (D50, 21.12.2026: ?zabieg=…) → 980 zł, a po przejściu na stronę OC i powrocie („Wstecz”) – ten sam wynik, zabieg,
// podpowiedź i przyczyna; po usunięciu zabiegu i powrocie – 500 zł, bez zabiegu (werdykt). Uruchom: node narzedzia/makiety/kontrola/oc/t_deeplink.js
const { chromium } = require('playwright');
const REPO = require('path').resolve(__dirname, '../../../..');  // katalog główny repozytorium
const FILE = 'file://' + REPO + '/docs/koncepcja/design/v3/oc-beauty.html';
const bledy = [];
(async () => {
  const b = await chromium.launch();
  for (const motion of ['no-preference', 'reduce']) for (const [w, h] of [[1440, 900], [390, 844]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, reducedMotion: motion });
    const p = await ctx.newPage();
    await p.goto(FILE, { waitUntil: 'networkidle' });
    await p.fill('#z-szukaj', 'henna'); await p.waitForTimeout(450);
    await p.evaluate(() => { location.hash = 'klamry-ortonyksyjne-aplikacja-i-aktywacje' });
    const res = [];
    for (const t of [300, 1500]) { await p.waitForTimeout(t); res.push(await p.evaluate(() => { const t = document.getElementById('klamry-ortonyksyjne-aplikacja-i-aktywacje'); const r = t.getBoundingClientRect(); return { y: Math.round(scrollY), top: Math.round(r.top), inView: r.top >= 0 && r.bottom <= innerHeight, q: document.getElementById('z-szukaj').value } })) }
    // ten sam scenariusz przez kliknięcie linku w treści (np. link do #grupa-4 przy filtrze ukrywającym grupę 4)
    await p.fill('#z-szukaj', 'henna'); await p.waitForTimeout(450);
    await p.evaluate(() => { location.hash = '' });
    await p.evaluate(() => { const a = document.createElement('a'); a.href = '#zabiegi-z-uzyciem-nici-pdo'; a.id = '__t'; a.textContent = 'x'; document.body.prepend(a) });
    await p.evaluate(() => document.getElementById('__t').click()); await p.waitForTimeout(1500);
    res.push(await p.evaluate(() => { const t = document.getElementById('zabiegi-z-uzyciem-nici-pdo'); const r = t.getBoundingClientRect(); return { click: true, top: Math.round(r.top), inView: r.top >= 0 && r.bottom <= innerHeight, hidden: !!t.closest('[hidden]'), q: document.getElementById('z-szukaj').value } }));
    // Q5 a (21.12.2026): dawny slug pozycji g) w brzmieniu CRM (alias) – przy aktywnym filtrze prowadzi do „Nici PDO, PLLA i PLA/CL”
    await p.fill('#z-szukaj', 'henna'); await p.waitForTimeout(450);
    await p.evaluate(() => { location.hash = '' });
    await p.evaluate(() => { const a = document.createElement('a'); a.href = '#zabiegi-z-uzyciem-nici-pdo-plla-i-pla-cl'; a.id = '__t2'; a.textContent = 'x'; document.body.prepend(a) });
    await p.evaluate(() => document.getElementById('__t2').click()); await p.waitForTimeout(1500);
    const q5 = await p.evaluate(() => { const li = document.getElementById('zabiegi-z-uzyciem-nici-pdo-plla-i-pla-cl').closest('li'); const r = li.getBoundingClientRect(); return { q5: true, li: li.id, top: Math.round(r.top), inView: r.top >= 0 && r.bottom <= innerHeight, hidden: !!li.closest('[hidden]'), q: document.getElementById('z-szukaj').value } });
    res.push(q5);
    if (q5.li !== 'nici-pdo-plla-i-pla-cl' || !q5.inView || q5.hidden || q5.q) bledy.push(`${motion} ${w}: alias Q5 ${JSON.stringify(q5)}`);
    console.log(motion, w, JSON.stringify(res));
    await ctx.close();
  }
  // D50: link do wyceny niesie wybrane zabiegi, więc kwota po otwarciu i po powrocie jest ta sama, co przed skopiowaniem linku
  {
    const p = await b.newPage({ viewport: { width: 390, height: 844 } });
    const errs = []; p.on('pageerror', (e) => errs.push(e.message));
    const MAK = process.env.MAKIETA ? 'file://' + require('path').resolve(process.env.MAKIETA) : 'file://' + REPO + '/docs/koncepcja/design/v3/makieta-v3.html';
    const stan = () => p.evaluate(() => ({ cena: document.getElementById('cena').textContent.replace(/\u00a0/g, ' '), peek: document.getElementById('calc-peek-cena').textContent.replace(/\u00a0/g, ' '),
      powod: document.getElementById('taryfa-powod').hidden ? '' : document.getElementById('taryfa-powod').textContent.replace(/\u00a0/g, ' '),
      podp: document.getElementById('zab-podpowiedz').dataset.wariant || '', chipy: [...document.querySelectorAll('.zab-chip')].map((c) => c.dataset.id).join(),
      rodzaje: [...document.querySelectorAll('input[name="rodzaj"]:checked')].map((i) => i.value).join(), adres: new URLSearchParams(location.search).getAll('zabieg').join() }));
    const PELNA = { cena: '980,00 zł', peek: '980,00 zł', powod: 'Taryfa pełna, bo wybrany zabieg jest z innej listy: Mezoterapia igłowa (lista nr 2).', podp: 'inna_lista', chipy: 'g2-16', rodzaje: 'kosmetyczny', adres: 'g2-16' };
    const Z_RODZAJU = { cena: '500,00 zł', peek: '500,00 zł', powod: '', podp: '', chipy: '', rodzaje: 'kosmetyczny', adres: '' };
    const por = (opis, jest, ma) => { if (JSON.stringify(jest) !== JSON.stringify(ma)) bledy.push(`${opis}: ${JSON.stringify(jest)}, ma być ${JSON.stringify(ma)}`); };
    const wroc = async () => { await p.goto(FILE); await p.goBack(); await p.waitForTimeout(400); };
    await p.goto(MAK + '?dzialalnosc=tak&rodzaj=kosmetyczny&osoby=1-5&suma=200000&zabieg=g2-16#kalkulator'); await p.waitForTimeout(300);
    por('link z zabiegiem z innej listy', await stan(), PELNA);
    await wroc();
    por('powrót na stronę z zabiegiem', await stan(), PELNA);
    await p.click('.zab-chip-x'); await p.waitForTimeout(100);
    por('usunięcie zabiegu z linku', await stan(), Z_RODZAJU);
    await wroc();
    por('powrót po usunięciu zabiegu', await stan(), Z_RODZAJU);
    await p.goto(MAK + '?rodzaj=kosmetyczny&osoby=1-5&suma=200000'); await p.waitForTimeout(300);
    por('dawny link bez zabiegów', await stan(), Z_RODZAJU);
    if (errs.length) bledy.push('kalkulator: błędy JS ' + errs.join('; '));
    await p.close();
  }
  await b.close();
  // raport (pomiary wyżej); werdykt dla aliasu Q5 a (dawny slug pozycji a–h w brzmieniu CRM) i linku do wyceny z zabiegiem (D50)
  console.log(bledy.length ? 'BŁĘDY (' + bledy.length + '):\n' + bledy.join('\n') : 'OK – alias Q5 a (#zabiegi-z-uzyciem-nici-pdo-plla-i-pla-cl → poz. g) przy aktywnym filtrze; link do wyceny z zabiegiem z innej listy (D50)');
  process.exit(bledy.length ? 1 : 0);
})();
