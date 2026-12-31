/* Ruch pierwszego ekranu: światło przez okno, klapa, narzędzia. Oba szwy są w nic.js.
   Bez WebGL2 klapa unosi się w CSS, światło zostaje na zdjęciu. Przy ograniczonym ruchu ten plik nic nie robi. */
(() => {
  const H = document.documentElement, $ = s => document.querySelector(s), { kr, gl, spokojnie } = Ruch;
  if (spokojnie.matches) { H.classList.remove('wejscie'); return; }
  const rolka = $('.rolka'), klapa = $('.klapa'), okno = $('.okno'), pas = $('.pas'), podklapa = $('.podklapa');
  const gl5 = t => t * t * t * (t * (t * 6 - 15) + 10);

  /* ---------- narzędzia: w ruchu lekko się przechylają, a cień odsuwa się, bo narzędzie jest wyżej nad zamszem ---------- */
  const spr = 'cubic-bezier(.4,0,.35,1)';
  function kolysz(n, wGore) {
    const s = n % 2 ? 1 : -1, k = wGore ? 1 : .55, dl = wGore ? 760 : 560;
    document.querySelectorAll(`.narz.n${n}`).forEach(e => e.animate([{ rotate: '0deg' }, { rotate: `${-1.5 * s * k}deg`, offset: .34, easing: spr }, { rotate: `${.8 * s * k}deg`, offset: .62, easing: spr }, { rotate: `${-.22 * s * k}deg`, offset: .82, easing: spr }, { rotate: '0deg' }], { duration: dl, easing: spr }));
    document.querySelectorAll(`.cien.n${n}`).forEach(e => e.animate([{ rotate: '0deg', translate: '0 0', opacity: 1 }, { rotate: `${-1.5 * s * k}deg`, translate: `${7 * k}px ${4 * k}px`, opacity: .74, offset: .4, easing: spr }, { rotate: `${.8 * s * k}deg`, translate: `${4 * k}px ${2 * k}px`, opacity: .88, offset: .64, easing: spr }, { rotate: '0deg', translate: '0 0', opacity: 1 }], { duration: dl + 60, easing: spr }));
  }
  const stanNarz = () => [...pas.querySelectorAll('.kieszen')].map(k => { const i = k.querySelector('input'); return i.checked ? 2 : k.matches(':hover') || i.matches(':focus-visible') ? 1 : 0; });
  let poprz = stanNarz();
  const narzedzia = () => { const t = stanNarz(); t.forEach((v, i) => { if (v !== poprz[i]) kolysz(i + 1, v > poprz[i]); }); poprz = t; };
  for (const e of ['pointerover', 'pointerleave', 'change', 'focusin', 'focusout']) pas.addEventListener(e, () => requestAnimationFrame(narzedzia));
  document.addEventListener('click', () => requestAnimationFrame(narzedzia));

  /* ---------- światło ---------- */
  const swiatlo = new Swiatlo(klapa, { skora: 'foto/klapa.webp', rabek: 'foto/rabek.webp', pory: 'foto/pory.webp' });
  /* Klapę otwiera płótno albo CSS, nigdy oba. Jeden zegar: czas animacji CSS, która sama rusza po 0,9 s (--start) */
  let otwarta; const poOtwarciu = new Promise(r => { otwarta = r; }), koniecWejscia = () => { H.classList.remove('wejscie'); otwarta(); };
  const css = () => document.getAnimations().filter(a => /^(odslon|stoj|nad|cienklapy|wyjmij)$/.test(a.animationName));
  const doStartu = () => { const a = klapa.getAnimations().find(a => a.animationName === 'odslon'); return a ? a.effect.getTiming().delay - (a.currentTime ?? 0) : 0; };   // ms do ruszenia klapy w CSS
  const samCss = () => {                                               // bez płótna: klapę otwiera CSS
    if (!H.classList.contains('wejscie')) { otwarta(); return; }
    const l = css(), d = doStartu(); for (const a of l) { if (d > 100) a.currentTime = (a.currentTime ?? 0) + d - 100; if (a.playState === 'paused') a.play(); }   // jeszcze stoi: nie ma na co czekać; już jedzie albo skończyła: bez zmian
    Promise.allSettled(l.map(a => a.finished)).then(koniecWejscia); setTimeout(koniecWejscia, 3600);
  };
  if (!swiatlo.g) { samCss(); return; }
  const poswiata = new Poswiata(okno);
  let widac = true, wejscie = null, dl = { x: 0, y: 0, vx: 0, vy: 0, cx: 0, cy: 0 }, pop = 0, wolne = 0, plynne = 0;
  const telefon = matchMedia('(max-width:1180px)');

  function wymiary() {
    const W = klapa.clientWidth, dol = klapa.getBoundingClientRect().height, h = okno.clientHeight, zapas = wejscie && !wejscie.samo ? h - dol + 2 : 14;
    swiatlo.tlo = telefon.matches ? 1300 : Math.max(W, 1440);
    swiatlo.rozmiar(W, dol, zapas); poswiata.rozmiar(W, h - dol, dol);
    const o = klapa.getBoundingClientRect(), pr = (e, m, px = 0, py = 0) => { const b = e?.getBoundingClientRect(); return b?.width ? [b.x - o.x + b.width / 2, b.y - o.y + b.height / 2, b.width / 2 + px, b.height / 2 + py, m] : undefined; };
    const kb = pas.querySelector('.kieszen').getBoundingClientRect(), j = kb.height / 28.4; swiatlo.gran = [kb.bottom - o.y - 14.4 * j, kb.bottom - o.y - 11.9 * j];   // tu kończy się zamsz, a zaczyna skóra kieszeni
    const zd = document.createRange(); zd.selectNodeContents($('#zdanie'));
    swiatlo.napisy = [pr($('#tytul'), .232, 0, -8), pr($('.menu'), .140, 4, -6), pr($('#zdanie'), .140, 6, 2), pr($('.logo img'), .232, 0, 0)]; nazwa();
  }
  function nazwa() {                                                   // napis wybranej kieszeni, względem płótna poświaty
    const n = pas.querySelector('.kieszen:has(:checked) .kieszen__nazwa'); if (!n) { poswiata.napis = undefined; return; }
    const r = document.createRange(); r.selectNodeContents(n); const b = r.getBoundingClientRect(), o = okno.getBoundingClientRect();
    poswiata.napis = [b.x - o.x + b.width / 2, b.y - o.y - swiatlo.dol + b.height / 2, b.width / 2, b.height / 2];
  }
  function ustaw(t = 1e9) {
    const k = kr(0, 3, t), p = wejscie ? 1 - (1 - k) ** 1.9 * (1 + .55 * k) : 1;
    swiatlo.slonce(p, dl.x, dl.y);
    swiatlo.sila = wejscie ? 1 + .16 * Math.sin(Math.PI * kr(.3, 3, t)) : 1;
    swiatlo.rysuj(); poswiata.rysuj(swiatlo);
  }

  /* ---------- klapa: pięć punktów brzegu na sprężynach. Ręka ciągnie w środku, boki są cięższe i zostają w tyle ---------- */
  function tor(D, W) {
    const dt = 1 / 240, N = Math.ceil(1.6 / dt), m = Math.min(1, .3 + W / 1440 * .7), w = [16.5, 19, 21.5, 20, 17.5], z = [.66, .70, .74, .71, .67], y = Array(5).fill(D), v = Array(5).fill(0), T = [];
    for (let i = 0; i <= N; i++) {
      const t = i * dt, cel = D * (1 - gl5(kr(.10, .92, t))) - 5 * m * gl(0, .2, t) * (1 - gl(.2, .4, t));
      T.push([...y, (v[1] + v[2] + v[3]) / 3]);
      for (let k = 0; k < 5; k++) { const s = ((y[k - 1] ?? y[k + 1]) + (y[k + 1] ?? y[k - 1])) / 2 - y[k], wk = w[k] + (1 - m) * 6; v[k] += (wk * wk * (cel - y[k]) - 2 * z[k] * wk * v[k] + 90 * s) * dt; }
      for (let k = 0; k < 5; k++) y[k] += v[k] * dt;
    }
    return T;
  }
  function klapaW(t) {
    const T = wejscie.tor, f = Math.min(T.length - 1.001, Math.max(0, t * 240)), i = Math.floor(f), a = T[i], b = T[i + 1], q = f - i, k = wejscie.k;
    const g = 1 - gl(1.05, 1.42, t);                                   // pod koniec resztka ruchu gaśnie do zera
    swiatlo.brzeg = [0, 1, 2, 3, 4].map(n => (a[n] + (b[n] - a[n]) * q) * g);
    swiatlo.sciag = Math.max(-10, Math.min(26, -(a[5] + (b[5] - a[5]) * q) * .021)) * g;
    swiatlo.uniesienie = gl(.02, .26, t) * (.80 * gl(-.01, .40, swiatlo.brzeg[2] / wejscie.D) + .20 * (1 - gl(.8, 1.2, t)));   // klapa opada razem z brzegiem, więc cień schodzi z narzędzi za nim, a nie po czasie
    swiatlo.cienie = 1 - gl(.92, 1.2, t); podklapa.style.opacity = gl(.92, 1.2, t);
    swiatlo.moc = gl(0, .35, t);
    if (!k.z && t >= 1.12) { k.z = 1; klapa.style.zIndex = 2; }
    if (!k.n && t >= .92) { k.n = 1; H.classList.remove('wejscie'); if (stanNarz()[0]) kolysz(1, true); }
  }

  function otworz() {                                                   // stan końcowy: klapa uniesiona, bez cienia z ruchu
    if (H.classList.contains('wejscie')) koniecWejscia();
    swiatlo.brzeg = [0, 0, 0, 0, 0]; swiatlo.uniesienie = swiatlo.sciag = swiatlo.cienie = 0; swiatlo.moc = 1; podklapa.style.opacity = klapa.style.zIndex = '';
    swiatlo.rozmiar(swiatlo.szer, swiatlo.dol, 14);
  }

  function klatka(ts) {
    const d = pop ? Math.min(50, ts - pop) / 1000 : 1 / 60; let dalej = false;
    if (pop && ts - pop > 34) { plynne = 0; if (++wolne > 6 && swiatlo.R > .8) { wolne = 0; swiatlo.tempo = (swiatlo.tempo ?? 1) * .72; swiatlo.rozmiar(swiatlo.szer, swiatlo.dol, swiatlo.zapas); } }   // słaba karta: mniejsze płótno zamiast zacinania
    else if (++plynne > 24) wolne = 0;                                  // pojedyncze zacięcia się nie sumują
    pop = ts;
    if (wejscie) {
      const t = (ts - (wejscie.t0 ??= ts)) / 1000;
      if (wejscie.samo) swiatlo.moc = gl(0, .6, t);
      else if (t < 1.6) klapaW(t);
      else if (!wejscie.k.koniec) { wejscie.k.koniec = 1; otworz(); }
      ustaw(t); dalej = true;
      if (t >= 3) wejscie = null;
    } else {
      const w = telefon.matches ? 7 : 2.4;                             // kursor: słońce idzie powoli; palec: bliżej przewijania
      dl.vx += (w * w * (dl.cx - dl.x) - 2 * w * dl.vx) * d; dl.vy += (w * w * (dl.cy - dl.y) - 2 * w * dl.vy) * d; dl.x += dl.vx * d; dl.y += dl.vy * d;
      if (swiatlo.moc < 1) swiatlo.moc = Math.min(1, swiatlo.moc + d / .4);
      dalej = Math.hypot(dl.cx - dl.x, dl.cy - dl.y) > .25 || Math.hypot(dl.vx, dl.vy) > 1 || swiatlo.moc < 1;
      if (!dalej) { dl.x = dl.cx; dl.y = dl.cy; dl.vx = dl.vy = 0; }
      ustaw();
    }
    if (dalej && widac) return true; pop = 0; return false;
  }
  const idzie = () => Ruch.trwa(klatka), rusz = () => { if (!idzie() && widac && swiatlo.gotowe) { pop = 0; Ruch.klatka(klatka); } };

  const zKursora = e => {
    if (e.pointerType !== 'mouse' || telefon.matches) return;
    dl.cx = (e.clientX / innerWidth - .5) * swiatlo.szer * .46; dl.cy = (Math.min(1, e.clientY / innerHeight) - .45) * 130; if (!wejscie) rusz();
  };
  const zPrzewijania = () => { if (!telefon.matches || !swiatlo.szer) return; const q = Math.max(0, Math.min(1, scrollY / rolka.offsetHeight)); dl.cx = q * swiatlo.szer * .85; dl.cy = q * swiatlo.dol * .5; if (!wejscie) rusz(); };
  const poNazwie = () => { if (swiatlo.gotowe) { nazwa(); if (!idzie()) ustaw(); } };
  pas.addEventListener('change', poNazwie); pas.addEventListener('scroll', poNazwie, { passive: true, capture: true });
  /* okno, nie sama klapa: przy zamkniętej klapie jej brzeg leży niżej niż spoczynkowy. Gdy całe okno zejdzie z ekranu w trakcie wejścia, klapa jest od razu otwarta */
  Ruch.naEkranie(okno, { zmiana: w => { widac = w; if (!w && wejscie) { otworz(); wejscie = null; ustaw(); } if (w) { addEventListener('pointermove', zKursora, { passive: true }); zPrzewijania(); rusz(); } else removeEventListener('pointermove', zKursora); }, przewijanie: zPrzewijania });
  new ResizeObserver(() => { if (swiatlo.gotowe) { wymiary(); if (!idzie()) ustaw(); } }).observe(klapa);
  new MutationObserver(() => { if (swiatlo.gotowe) { wymiary(); if (!idzie()) ustaw(); } }).observe($('#zdanie'), { childList: true, characterData: true, subtree: true });

  /* utrata karty graficznej: płótna znikają, a otwieranie klapy kończy CSS od miejsca, w którym była */
  swiatlo.c.addEventListener('webglcontextlost', () => {
    const y = swiatlo.brzeg[2], zamk = wejscie && !wejscie.samo && H.classList.contains('wejscie');
    poswiata.c.remove(); Ruch.stoj(klatka); wejscie = null; podklapa.style.opacity = klapa.style.zIndex = '';
    if (!zamk) { if (H.classList.contains('wejscie')) koniecWejscia(); return; }
    const l = css(), o = l.find(a => a.animationName === 'odslon'); if (!o) { koniecWejscia(); return; }
    const d = o.effect.getTiming().delay; let a = d, b = d + 1000;
    for (let i = 0; i < 9; i++) { o.currentTime = (a + b) / 2; if (new DOMMatrix(getComputedStyle(klapa).transform).f > y) a = o.currentTime; else b = o.currentTime; }
    for (const x of l) { x.currentTime = b; x.play(); }
    Promise.allSettled(l.map(x => x.finished)).then(koniecWejscia); setTimeout(koniecWejscia, 3000);
  });

  const wejdz = H.classList.contains('wejscie'); let minelo = false; const samo = () => { if (minelo || wejscie || !H.classList.contains('wejscie')) return; minelo = true; samCss(); };   // klapa już jedzie w CSS
  swiatlo.wczytaj(async () => {                                        // zdjęcia są, jeszcze przed wysłaniem ich do karty
    if (wejdz && H.classList.contains('wejscie')) {
      if (scrollY >= 40) koniecWejscia();
      else if (doStartu() > 0) { for (const a of css()) a.pause(); wejscie = { k: {} }; }   // CSS jeszcze nie ruszył: klapę bierze płótno
      else samo();
    }
    if (minelo) await poOtwarciu;                                      // płótno wchodzi dopiero, gdy CSS skończy
    wymiary();
  }).then(ok => {
    if (!ok) { wejscie = null; samCss(); return; }
    if (wejscie && scrollY >= 40) { wejscie = null; koniecWejscia(); }
    else if (minelo && scrollY < 40 && performance.now() < 5000) wejscie = { k: {}, samo: true };   // zdjęcia doszły późno: klapę otworzył CSS, a słońce i tak przechodzi
    wymiary();
    if (wejscie && !wejscie.samo) { wejscie.D = okno.clientHeight - swiatlo.dol; wejscie.tor = tor(wejscie.D, swiatlo.szer); klapaW(0); } else swiatlo.moc = 0;
    zPrzewijania(); if (!wejscie) { dl.x = dl.cx; dl.y = dl.cy; }
    ustaw(0); klapa.append(swiatlo.c); klapa.classList.add('klapa--gl'); rusz();
    document.fonts.ready.then(() => { wymiary(); if (!idzie()) ustaw(); });
  });
  if (wejdz) setTimeout(samo, Math.max(0, doStartu()) + 40);           // zdjęcia nie zdążyły
})();
