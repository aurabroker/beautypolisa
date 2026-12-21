// oc-beauty.html: odnośnik #slug przy aktywnym filtrze – przewinięcie i czyszczenie filtra (raport); dawny slug pozycji g) w brzmieniu
// z CRM (alias, Q5 a – 21.12.2026) → „Nici PDO, PLLA i PLA/CL” (werdykt). Uruchom: node narzedzia/makiety/kontrola/oc/t_deeplink.js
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
  await b.close();
  // raport (pomiary wyżej); werdykt tylko dla aliasu Q5 a – dawny slug pozycji a–h w brzmieniu CRM
  console.log(bledy.length ? 'BŁĘDY (' + bledy.length + '):\n' + bledy.join('\n') : 'OK – alias Q5 a (#zabiegi-z-uzyciem-nici-pdo-plla-i-pla-cl → poz. g) przy aktywnym filtrze');
  process.exit(bledy.length ? 1 : 0);
})();
