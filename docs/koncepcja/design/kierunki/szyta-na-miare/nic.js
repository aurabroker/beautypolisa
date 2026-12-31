/* Nić: jeden moduł dla obu szwów strony.
   Nitka     igła ze zdjęcia, nić ze zdjęcia i jej fizyka; nie wie, który szew szyje, dostaje tylko tor (dziurki)
   szew 1    złączenie skóry przy sześciu ubezpieczeniach, szyte w tempie przewijania; przewijanie w górę pruje
   szew 2    brzeg teczki z kalkulatorem, szyty odpowiedziami
   Bez skryptu i przy ograniczonym ruchu oba szwy są gotowe i nie ma igły. */
(() => {
  const { kr, gl, hyp, obraz, spokojnie } = Ruch, H = document.documentElement, $ = s => document.querySelector(s);

  /* ---------- zdjęcia igły i nici, wspólne ---------- */
  let igla, cienIgly, przedza;
  const przybory = () => przybory.p ??= Promise.all([obraz('foto/igla.webp'), obraz('foto/nitka.webp')]).then(([i, n]) => {
    igla = i; przedza = n;
    const m = 14, k = .5, c = cienIgly = document.createElement('canvas'); c.width = i.width * k; c.height = (i.height + 2 * m) * k; const g = c.getContext('2d');
    for (const [dy, a] of [[-5, .16], [-2.5, .26], [0, .34], [2.5, .26], [5, .16]]) { g.globalAlpha = a; g.drawImage(i, 0, (m + dy) * k, i.width * k, i.height * k); }
    g.globalAlpha = 1; g.globalCompositeOperation = 'source-in'; g.fillStyle = '#03060f'; g.fillRect(0, 0, c.width, c.height);
  });

  /* ---------- igła z nicią ----------
     tor: N dziurek, L długość, dz(i) dziurka, naU(droga) punkt, uS(nr) droga, igla długość, nic grubość, odstep ucha od ostatniego szwu, luz zapas nici, strona, na którą opada pętla (1 albo -1), zamkniety */
  const NW = 17, NO = 8, CIENI = 9;
  class Nitka {
    constructor(plotno) { this.c = plotno; this.g = plotno.getContext('2d'); this.lina = []; this.ogon = []; this.brud = null; this.S = { s: 0, lead: 40, luz: 24, th: 0, h: 0, nurek: 0, v: 0, ucho: [0, 0], tarcie: 0, widac: 1e4 }; }
    naTor(T, dpr) {
      this.T = T; this.dpr = dpr;                                      // pasmo nici w docelowej grubości i jego odbicie: światło pada zawsze z lewej góry, więc zależnie od kierunku jaśniejszy jest inny brzeg
      const h = Math.max(4, Math.ceil(T.nic * dpr * 1.14)), k = h / przedza.height, W = Math.round(przedza.width * k);
      this.pasma = Array.from({ length: CIENI }, (_, n) => [1, -1].map(z => {                        // im bliżej dziurki, tym nić ciemniejsza: kremowa, brązowa, prawie granatowa
        const p = document.createElement('canvas'), g = p.getContext('2d'); p.width = W; p.height = h; g.imageSmoothingQuality = 'high'; g.setTransform(1, 0, 0, z, 0, z < 0 ? h : 0); g.drawImage(przedza, 0, 0, W, h);
        if (n) { const f = 1 - n / CIENI; g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'multiply'; g.fillStyle = `rgb(${255 * f ** .82} ${255 * f} ${255 * f ** 1.22})`; g.fillRect(0, 0, W, h); g.globalCompositeOperation = 'destination-in'; g.setTransform(1, 0, 0, z, 0, z < 0 ? h : 0); g.drawImage(przedza, 0, 0, W, h); }
        return p; }));
    }
    cel() {                                                            // gdzie jest ucho i dokąd patrzy ostrze
      const { T, S } = this, u = T.uS(S.s), ku = T.zamkniety ? Math.min(T.L - 2, u + S.lead) : u + S.lead, E = T.naU(ku), tol = T.nic * 1.05;
      /* igła jest prosta, a szew skręca. Na skórze leży tylko tyle igły, ile mieści się na szwie; dalej ostrze jest już pod skórą. Przy ostatnim ściegu wchodzi w pierwszą dziurkę i nie wychodzi */
      const max = T.zamkniety ? Math.min(T.igla, T.L - ku) : T.igla, pasuje = d => { const [x, y] = T.naU(ku + d), dx = x - E[0], dy = y - E[1], c = hyp(dx, dy); if (c < d * .8) return false; for (const t of [.2, .4, .6, .8]) { const p = T.naU(ku + d * t); if (Math.abs((p[0] - E[0]) * dy - (p[1] - E[1]) * dx) > tol * c) return false; } return true; };
      let d = max; if (max > 6 && !pasuje(max)) { let a = 4, b = max; for (let i = 0; i < 6; i++) { const m = (a + b) / 2; if (pasuje(m)) a = m; else b = m; } d = a; }
      this.ile = d >= T.igla - .5 ? 1e4 : d; if (d < 6) return [E, S.th]; const F = T.naU(ku + d); return [E, Math.atan2(F[1] - E[1], F[0] - E[0])];
    }
    odNowa() {
      this.S.tarcie = 0; const { T, S } = this, [E, k] = this.cel(); S.th = k; S.ucho = E; S.widac = this.ile; const A = T.dz(Math.floor(S.s + 1e-6)), nx = -Math.sin(k), ny = Math.cos(k), o = T.nic / 3.2, z = T.strona || 1;
      this.lina = Array.from({ length: NW }, (_, i) => { const t = i / (NW - 1), b = Math.sin(Math.PI * t) * 13 * z; return { x: A[0] + (E[0] - A[0]) * t + nx * b, y: A[1] + (E[1] - A[1]) * t + ny * b }; });
      const og = [{ x: E[0], y: E[1] }]; for (let i = 1, q = k + Math.PI + .5 * z; i < NO; i++, q -= .34 * z) og.push({ x: og[i - 1].x + Math.cos(q) * 5 * o, y: og[i - 1].y + Math.sin(q) * 5 * o }); this.ogon = og;
      for (const p of [...this.lina, ...og]) { p.a = p.x; p.b = p.y; }
      for (let i = 0; i < 160; i++) this.fizyka(1 / 120);
    }
    fizyka(dt) {
      const { T, S, lina, ogon } = this, [E, k] = this.cel(); let d = k - S.th; d = Math.atan2(Math.sin(d), Math.cos(d)); S.th += d * Math.min(1, dt * (S.widac < T.igla * .8 ? 90 : S.nurek ? 40 : 24 + Math.min(40, Math.abs(S.v) * .9))); d = Math.abs(Math.sin(k - S.th));
      S.widac = Math.min(this.ile, T.nic * 1.7 / Math.max(d, .001), Math.min(S.widac, T.igla) + dt * T.igla * 5.5);   // ostrze nigdy nie wychodzi poza szew: ani na zakręcie, ani gdy igła dopiero się obraca; potem wysuwa się ze skóry, a nie pojawia
      if (T.niesie) { const dx = (E[0] - S.ucho[0]) * T.niesie, dy = (E[1] - S.ucho[1]) * T.niesie; for (const q of [lina, ogon]) for (const p of q) { p.x += dx; p.y += dy; p.a += dx; p.b += dy; } }   // szybkie przewijanie: nić jedzie za igłą, a nie rozciąga się
      S.ucho = E; for (const q of [lina, ogon]) for (const p of q) { p.c = p.x; p.d = p.y; }
      const A = T.dz(Math.floor(S.s + 1e-6)), dl = hyp(E[0] - A[0], E[1] - A[1]) + S.luz, nx = -Math.sin(S.th), ny = Math.cos(S.th), tar = .86, z = T.strona || 1; if (T.lagodnie) { const p = lina[NW - 2], o = dl / (NW - 1); p.x += (E[0] - Math.cos(S.th) * o - p.x) * .5; p.y += (E[1] - Math.sin(S.th) * o - p.y) * .5; }   // z ucha nić wychodzi do tyłu
      for (const [q, m] of [[lina, .5 * z], [ogon, T.strona ? .1 * z : 0]]) for (const p of q) { const vx = (p.x - p.a) * tar, vy = (p.y - p.b) * tar; p.a = p.x; p.b = p.y; p.x += vx + nx * m * .06; p.y += vy + ny * m * .06; }
      const a = lina[0], e = lina[NW - 1]; a.st = e.st = 1; a.x = A[0]; a.y = A[1]; e.x = E[0]; e.y = E[1]; ogon[0].st = 1; ogon[0].x = E[0]; ogon[0].y = E[1];
      wiezy(lina, dl / (NW - 1), .12, T.lagodnie); wiezy(ogon, Math.max(.2, T.igla * (T.koncowka || .046) * (S.zamyka ? 1 - 2.4 * S.nurek : 1)), .06, T.lagodnie);
      if (S.tarcie) for (const q of [lina, ogon]) for (const p of q) if (!p.st && hyp(p.x - p.c, p.y - p.d) < S.tarcie) { p.x = p.a = p.c; p.y = p.b = p.d; }   // nić leży na skórze: po zatrzymaniu nie pełznie
    }
    spokoj() { let m = 0; for (const q of [this.lina, this.ogon]) for (const p of q) if (!p.st) m = Math.max(m, Math.abs(p.x - p.c) + Math.abs(p.y - p.d)); return m; }

    /* nić: miękki cień, a na nim kawałki fotografii nici ułożone wzdłuż krzywej.
       a, b: długość zwężenia na początku i na końcu (nić wchodzi w dziurkę), 0 = bez zwężenia */
    nic(q, wys, a = 0, b = 0, strzep = 0) {
      const g = this.g, w = this.T.nic, D = this.dpr, h = this.pasma[0][0].height, sz0 = this.pasma[0][0].width; g.lineCap = 'butt'; g.lineJoin = 'round';
      const K = gesto(q), krok = Math.max(1, w * .26), hh = h / D, ile = Math.ceil(K.L / krok), kd = K.L / ile, sz = kd + .9, sw = sz * D; let sx = 0;
      if (a || b || strzep) { g.lineCap = 'round'; g.setLineDash([Math.max(.1, K.L - (a ? w * .8 : 0) - (b || strzep ? w * 1.2 : 0)), 1e5]); } g.lineDashOffset = a ? -w * .8 : 0;
      for (const [s, al] of [[1.7, .13], [1.15, .22], [.8, .2]]) { przezPunkty(g, q, 1 + wys * 1.6, 1.7 + wys * 2.6); g.strokeStyle = `rgb(3 6 16/${al})`; g.lineWidth = w * s; g.stroke(); }
      g.setLineDash([]); g.lineDashOffset = 0;
      if (strzep) this.wlokna(K, w);
      for (let i = 0; i < ile; i++) {
        const d = (i + .5) * kd, [x, y, c, s] = K.w(d), e = Math.min(a ? kr(0, a, d) : 1, b ? kr(0, b, K.L - d) : 1), st = strzep ? kr(0, strzep, K.L - d) : 1, wz = (e < 1 ? .30 + .70 * Math.sqrt(1 - (1 - e) ** 2) : 1) * (.42 + .58 * Math.sqrt(st)), sw2 = kr(-.3, .3, .52 * s - .62 * c); if (sx + sw > sz0) sx = 0;
        const [P, Q] = this.pasma[Math.min(CIENI - 1, Math.floor((1 - e) ** 1.35 * CIENI))], kryj = kr(0, .16, e) * (st < 1 ? .12 + .88 * gl(0, .8, st) : 1);
        g.save(); g.transform(c, s, -s * wz, c * wz, x, y); if (sw2 < 1) { g.globalAlpha = kryj; g.drawImage(P, sx, 0, sw, h, -sz / 2, -hh / 2, sz, hh); } if (sw2 > 0) { g.globalAlpha = sw2 * kryj; g.drawImage(Q, sx, 0, sw, h, -sz / 2, -hh / 2, sz, hh); }
        g.restore(); sx += kd * D;
      }
    }
    /* rozskubany koniec: kilka włókien, każde trochę inaczej wygięte i coraz cieńsze */
    wlokna(K, w) {
      const g = this.g; g.save(); g.lineCap = 'round';
      for (const [od, bok, dl, wyg, kol] of [[1.5, -.26, 2.0, -.75, '232 219 192'], [1.1, -.08, 2.35, .30, '250 242 224'], [1.2, .12, 1.9, .62, '214 198 168'], [1.7, .28, 1.55, 1.25, '240 229 205'], [.9, .02, 1.7, -.32, '226 212 184']]) {
        const [x, y, c, s] = K.w(Math.max(0, K.L - od * w)), n = [-s, c], P = t => { const a = dl * w * t, b = bok * w + wyg * w * .55 * t * t; return [x + c * a + n[0] * b, y + s * a + n[1] * b]; };
        for (let i = 0; i < 5; i++) { const p = P(i / 5), q = P((i + 1.1) / 5); g.strokeStyle = `rgb(${kol}/${.95 - .15 * i})`; g.lineWidth = Math.max(.32, w * .15 * (1 - i * .15)); g.beginPath(); g.moveTo(...p); g.lineTo(...q); g.stroke(); }
      } g.restore();
    }

    /* okno: igła wchodzi w dziurkę i wychodzi następną; przy ostatnim ściegu szwu zamkniętego wchodzi i już nie wychodzi */
    rysuj() {
      const { T, S, g, lina, ogon } = this, [ex, ey] = S.ucho, L = T.igla, w = L * igla.height / igla.width * (T.gruba || 1), c = Math.cos(S.th), s = Math.sin(S.th), rzut = p => (p[0] - ex) * c + (p[1] - ey) * s, bok = p => Math.abs(-(p[0] - ex) * s + (p[1] - ey) * c);
      g.imageSmoothingQuality = 'high'; let a1 = L, a2 = L, we, wy; const nur = S.widac < L - 1;
      if (nur) {                                                       // zakręt albo ostatni ścieg: ostrze schodzi pod skórę w najdalszej dziurce, do której igła leży na szwie
        a1 = 0; for (let i = Math.floor(S.s) + 1, k = i + 40; i < k && i <= T.N; i++) { const p = T.dz(i), r = rzut(p); if (r > S.widac + 2) break; if (r > 3 && bok(p) < T.nic * 1.6) { we = p; a1 = r; } }
      } else if (S.h < .12) {
        let i = Math.floor(S.s) + 1; const kon = Math.floor(S.s) + 40; while (i < kon && i < T.N && rzut(T.dz(i)) < L * .46) i++;
        if (i < T.N - 1 && bok(T.dz(i)) < T.nic && bok(T.dz(i + 1)) < T.nic && rzut(T.dz(i + 1)) < L - 8) { we = T.dz(i); wy = T.dz(i + 1); a1 = rzut(we); a2 = rzut(wy); }
      }
      const wys = a => { const p = S.h * 5; if (nur) return (p + 1.7) * (1 - a / Math.max(a1, 1)); if (!we) return p + 1.3; return p + (a < a1 ? 1.9 * (1 - a / Math.max(a1, 1)) : a > a2 ? 1.5 * (a - a2) / Math.max(L - a2, 1) : 0); };
      /* wypukła skóra nad schowanym odcinkiem */
      if (we && wy) { const mx = (we[0] + wy[0]) / 2, my = (we[1] + wy[1]) / 2, dl = (a2 - a1) / 2; for (const [o, k, e] of [[1.5, '3 6 16', .42], [-1.1, '168 190 236', .17]]) { g.save(); g.translate(mx - s * o * (s < 0 ? 1 : -1) * .9 + o * .3, my + o * .8); g.rotate(S.th); const q = g.createRadialGradient(0, 0, 0, 0, 0, 1); q.addColorStop(0, `rgb(${k}/${e})`); q.addColorStop(.6, `rgb(${k}/${e * .55})`); q.addColorStop(1, `rgb(${k}/0)`); g.scale(dl * 1.15, w * .62); g.fillStyle = q; g.beginPath(); g.arc(0, 0, 1, 0, 7); g.fill(); g.restore(); } }
      /* cień igły: odsuwa się tym dalej, im wyżej jest dany odcinek */
      const cz = [[0, a1]]; if (a2 < L && !nur) cz.push([a2, L]);
      for (const [od, dk] of cz) {                                     // wysokość zmienia się na odcinku równo, więc wystarcza jedno pochylone zdjęcie
        if (dk - od < .3) continue; const h1 = wys(od + 1e-3), h2 = wys(dk - 1e-3), k = (h2 - h1) / (dk - od), h0 = h1 - k * od, wc = w * cienIgly.height * igla.width / (igla.height * cienIgly.width);
        g.save(); g.globalAlpha = .62 / (1 + (h1 + h2) * .05); g.transform(c + k * .75, s + k * 1.15, -s, c, ex + .3 + h0 * .75, ey + .5 + h0 * 1.15);
        g.drawImage(cienIgly, od / L * cienIgly.width, 0, (dk - od) / L * cienIgly.width, cienIgly.height, od, -wc / 2, dk - od, wc); g.restore();
      }
      if (lina.length && S.nurek < 1) { if (a1 > 4 && !S.nurek) this.nic(ogon, T.wysoko || .5, 0, 0, T.nic * 1.5); this.nic(lina, (T.wysoko || .35) * (1 - S.nurek) + S.h * .8, T.nic * 1.1, a1 > 4 ? 0 : T.nic * 1.1); }
      for (const [od, dk] of cz) { g.save(); g.translate(ex, ey); g.rotate(S.th); g.drawImage(igla, od / L * igla.width, 0, (dk - od) / L * igla.width, igla.height, od, -w / 2, dk - od, w); g.restore(); }
      /* w miejscu wejścia i wyjścia igła gaśnie w dziurce */
      const lip = (p, zw) => { g.save(); g.translate(p[0], p[1]); g.rotate(S.th); const gr = g.createLinearGradient(0, 0, -zw * 7, 0); gr.addColorStop(0, 'rgb(4 7 17/.7)'); gr.addColorStop(1, 'rgb(4 7 17/0)'); g.fillStyle = gr; g.fillRect(zw > 0 ? -7 : 0, -w * .36, 7, w * .72); g.fillStyle = 'rgb(7 11 24/.86)'; g.beginPath(); g.ellipse(zw * .6, 0, 1.15, w * .36, 0, 0, 7); g.fill(); g.restore(); };
      if (we && a1 > 1) lip(we, 1); if (wy) lip(wy, -1);
    }
    /* prostokąt, w którym jest teraz igła z nicią */
    zasieg(m = 26) { const { S, T, lina, ogon } = this, [ex, ey] = S.ucho, xs = [ex, ex + Math.cos(S.th) * T.igla, ...lina.map(p => p.x), ...ogon.map(p => p.x)], ys = [ey, ey + Math.sin(S.th) * T.igla, ...lina.map(p => p.y), ...ogon.map(p => p.y)]; return [Math.min(...xs) - m, Math.min(...ys) - m, Math.max(...xs) + m, Math.max(...ys) + m]; }
  }
  function wiezy(q, od, sztyw, lagodnie) {                             // stała długość odcinków i niechęć nici do ostrych zagięć; gruba nić zgina się szerzej
    for (let it = 0; it < 14; it++) {
      for (let i = 0; i < q.length - 1; i++) { const a = q[i], b = q[i + 1], dx = b.x - a.x, dy = b.y - a.y, d = hyp(dx, dy) || 1e-3, f = (d - od) / d * (d < od ? .35 : .5); if (!a.st) { a.x += dx * f; a.y += dy * f; } if (!b.st) { b.x -= dx * f; b.y -= dy * f; } }
      for (let i = 0; i < q.length - 2; i++) { const a = q[i], b = q[i + 2], dx = b.x - a.x, dy = b.y - a.y, d = hyp(dx, dy) || 1e-3, m = od * 1.93; if (d < m) { const f = (d - m) / d * sztyw; if (!a.st) { a.x += dx * f; a.y += dy * f; } if (!b.st) { b.x -= dx * f; b.y -= dy * f; } } }
      if (lagodnie) for (let i = 0; i < q.length - 4; i++) { const a = q[i], b = q[i + 4], dx = b.x - a.x, dy = b.y - a.y, d = hyp(dx, dy) || 1e-3, m = od * 3.66; if (d < m) { const f = (d - m) / d * lagodnie; if (!a.st) { a.x += dx * f; a.y += dy * f; } if (!b.st) { b.x -= dx * f; b.y -= dy * f; } } }
    }
  }
  function przezPunkty(g, q, ox = 0, oy = 0) { g.beginPath(); g.moveTo(q[0].x + ox, q[0].y + oy); for (let i = 1; i < q.length - 1; i++) g.quadraticCurveTo(q[i].x + ox, q[i].y + oy, (q[i].x + q[i + 1].x) / 2 + ox, (q[i].y + q[i + 1].y) / 2 + oy); const e = q[q.length - 1]; g.lineTo(e.x + ox, e.y + oy); }
  function gesto(q) {                                                  // ta sama krzywa jako droga: punkt i kierunek w danej odległości od początku
    const X = [q[0].x], Y = [q[0].y], D = [0]; let px = q[0].x, py = q[0].y;
    const dodaj = (x, y) => { const d = hyp(x - px, y - py); if (d < .02) return; X.push(x); Y.push(y); D.push(D.at(-1) + d); px = x; py = y; };
    for (let i = 1; i < q.length - 1; i++) { const x0 = px, y0 = py, cx = q[i].x, cy = q[i].y, x1 = (cx + q[i + 1].x) / 2, y1 = (cy + q[i + 1].y) / 2; for (let j = 1; j <= 4; j++) { const t = j / 4, u = 1 - t; dodaj(u * u * x0 + 2 * u * t * cx + t * t * x1, u * u * y0 + 2 * u * t * cy + t * t * y1); } }
    dodaj(q.at(-1).x, q.at(-1).y); let j = 0; const n = D.length;
    return { L: D[n - 1], w(d) { while (j < n - 2 && D[j + 1] < d) j++; while (j && D[j] > d) j--; if (n < 2) return [X[0], Y[0], 1, 0]; const l = D[j + 1] - D[j], t = (d - D[j]) / l; return [X[j] + (X[j + 1] - X[j]) * t, Y[j] + (Y[j + 1] - Y[j]) * t, (X[j + 1] - X[j]) / l, (Y[j + 1] - Y[j]) / l]; } };
  }

  /* =====================================================================================================
     szew 1: sześć ubezpieczeń. Obraz zależy od numeru szwu, a numer od przewinięcia, więc w górę nić się pruje
     ===================================================================================================== */
  (() => {
    const sek = $('.szesc'), lada = $('.lada'), dom = $('.nitka'); if (!dom || !window.SZEW) return;
    const waski = matchMedia('(max-width:700px)'), PI2 = Math.PI * 2;
    const POCZ = .50, PACZKA = 4, LUZNE = 3;                           // wysokość ekranu, na której powstaje szew; co ile szwów gotowe schodzą z płótna; ile ostatnich jest jeszcze niedociągniętych
    let U, n, k, m, s, dpr, plan, szwy = [], lezy = 0, atlas, tor, nitka, ost = 0, ruszyl = 0, reszta = 0, stoi = 0, cisza = 0, blisko = false, szer = 0;

    const px = i => i < 0 ? U.p[0] + i * (U.p[2] - U.p[0]) : i > n ? U.p[2 * n] + (i - n) * (U.p[2 * n] - U.p[2 * n - 2]) : U.p[2 * i], py = i => i < 0 ? U.p[1] + i * (U.p[3] - U.p[1]) : i > n ? U.p[2 * n + 1] + (i - n) * (U.p[2 * n + 1] - U.p[2 * n - 1]) : U.p[2 * i + 1];
    function uklad() {
      U = window.SZEW[waski.matches ? 't' : 'k']; n = U.p.length / 2 - 1; k = U.k; m = U.m; szer = lada.clientWidth; s = szer / U.w; dpr = Math.min(devicePixelRatio || 1, 2);
      /* droga przewijania dla każdej dziurki: wygładzona wysokość, dzięki czemu poziome odcinki też mają swój czas */
      const L = [], zap = 24; for (let i = -zap; i <= n + zap; i++) L.push(i < 0 ? U.p[1] + i * k * .5 : i > n ? U.p[2 * n + 1] + (i - n) * k * .3 : U.p[2 * i + 1]);
      let kon = n; while (kon && Math.abs(U.p[2 * kon + 1] - U.p[2 * kon - 1]) < 1.5) kon--;         // ostatnia prosta, na której igła wychodzi poza ekran
      L.forEach((_, i) => { if (i - zap > kon) L[i] += (Math.min(i - zap, n) - kon) * k * .26; });
      let a = L; for (let r = 0; r < 3; r++) a = a.map((_, i) => { let q = 0; for (let j = -5; j <= 5; j++) { const v = a[i + j]; q += v !== undefined ? v : i + j < 0 ? a[0] + (i + j) * k * .5 : a.at(-1) + (i + j - a.length + 1) * k * .3; } return q / 11; });
      plan = a; plan.zap = zap;
      const tel = waski.matches, pkt = i => [px(i) * s, py(i) * s], K = k * s;
      tor = { N: n, L: n * K, dz: pkt, naU: u => { const v = u / K, i = Math.floor(v), q = v - i, a = pkt(i), b = pkt(i + 1); return [a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q]; }, uS: x => x * K, igla: tel ? m * s * Math.min(78, 68 + 10 * kr(360, 390, innerWidth)) : Math.max(90, 138 * m * s), nic: Math.max(3.6, 6.7 * m * s), odstep: 1.75 * K, luz: (tel ? 14 : 17) * m * s, strona: tel ? -1 : 1, koncowka: tel ? .042 : .046, niesie: .9, lagodnie: .3, gruba: 1.12, wysoko: .8 };
    }
    const doSzwu = y => { let a = 0, b = plan.length - 1; if (y <= plan[0]) return -plan.zap; if (y >= plan[b]) return b - plan.zap; while (b - a > 1) { const c = a + b >> 1; plan[c] <= y ? a = c : b = c; } return a - plan.zap + (y - plan[a]) / (plan[b] - plan[a]); };
    const policz = () => Math.round(doSzwu((-lada.getBoundingClientRect().top + innerHeight * POCZ) / s));           // zawsze cały szew: igła nie zastyga w połowie ruchu

    /* gotowy ścieg: małe elementy z jednego pliku, więc zaciągnięte szwy nie kosztują nic w każdej klatce */
    const kafel = i => { const th = Math.atan2(py(i + 1) - py(i), px(i + 1) - px(i)), kk = Math.round(th / (PI2 / 24)); return { x: (px(i) + px(i + 1)) / 2, y: (py(i) + py(i + 1)) / 2, r: th - kk * PI2 / 24, ax: (kk + 24) % 24 * 88, ay: (i * 5 + i % 3) % 4 * 88 }; };
    function zbuduj() {
      dom.textContent = ''; lezy = 0; szwy = [];
      for (let i = 0; i < n; i++) { const o = kafel(i), e = document.createElement('i'); e.style.cssText = `background-position:${-o.ax}px ${-o.ay}px;transform:translate(${(o.x * s).toFixed(2)}px,${(o.y * s).toFixed(2)}px) rotate(${o.r.toFixed(4)}rad) scale(${(k / 60 * s).toFixed(4)})`; szwy.push(e); dom.append(e); }
    }
    const poloz = ile => { while (lezy < ile) szwy[lezy++].style.visibility = 'visible'; while (lezy > ile) szwy[--lezy].style.visibility = ''; };
    const szum = i => { const v = Math.sin(i * 127.1 + 3.7) * 43758.5453; return v - Math.floor(v); };

    /* jeszcze niedociągnięty szew: łuk nici między dwiema dziurkami, z każdym następnym szwem niższy */
    function luzny(i, za) {
      const A = tor.dz(i), B = tor.dz(i + 1), d = hyp(B[0] - A[0], B[1] - A[1]), tx = (B[0] - A[0]) / d, ty = (B[1] - A[1]) / d, a = 5.4 * m * s * Math.pow(1 - za / LUZNE, 1.3) * (.7 + .6 * szum(i)), w = tor.nic, P = [];
      for (let j = 0; j <= 8; j++) { const t = j / 8, x = d * t, y = tor.strona * a * Math.sin(Math.PI * t) + w * .06 * Math.sin(PI2 * t); P.push({ x: A[0] + tx * x - ty * y, y: A[1] + ty * x + tx * y }); }
      nitka.nic(P, .1 + a / 14, w * 1.05, w * 1.05);
    }
    function maluj() {
      const S = nitka.S, ile = Math.floor(S.s + 1e-6), got = ile - LUZNE, pel = got >= n ? n : Math.max(0, got - ((got % PACZKA) + PACZKA) % PACZKA), c = nitka.c, g = nitka.g;
      poloz(pel);
      let [ax, ay, bx, by] = nitka.zasieg(24); const M = 26 * m * s; for (let i = Math.max(0, pel); i <= Math.min(n, ile + 1); i++) { const [x, y] = tor.dz(i); ax = Math.min(ax, x - M); ay = Math.min(ay, y - M); bx = Math.max(bx, x + M); by = Math.max(by, y + M); }
      if (bx < -20 || by < 0 || S.s >= n + 6) { c.style.display = 'none'; return; }
      ax = Math.floor(ax * dpr) / dpr; ay = Math.floor(ay * dpr) / dpr; const W = Math.ceil((bx - ax) * dpr), Y = Math.ceil((by - ay) * dpr);
      g.setTransform(1, 0, 0, 1, 0, 0); if (c.width < W || c.height < Y) { c.width = Math.max(c.width, Math.ceil(W * 1.15)); c.height = Math.max(c.height, Math.ceil(Y * 1.15)); c.style.width = c.width / dpr + 'px'; c.style.height = c.height / dpr + 'px'; } else g.clearRect(0, 0, c.width, c.height);
      c.style.display = ''; c.style.transform = `translate(${ax}px,${ay}px)`; g.setTransform(dpr, 0, 0, dpr, -ax * dpr, -ay * dpr); g.imageSmoothingQuality = 'high';
      for (let i = Math.max(0, pel); i < Math.min(n, ile); i++) {
        const za = S.s - i - 1, gotowy = gl(LUZNE - 1, LUZNE, za); if (gotowy < 1) luzny(i, za);
        if (gotowy > 0) { const o = kafel(i), q = k / 60 * s; g.save(); g.globalAlpha = gotowy; g.translate(o.x * s, o.y * s); g.rotate(o.r); g.scale(q, q); g.drawImage(atlas, o.ax, o.ay, 88, 88, -44, -44, 88, 88); g.restore(); }
      }
      nitka.rysuj();
    }

    function krok(dt, cel) {
      const S = nitka.S, roz = cel - S.s, st = S.s, naraz = 1 - Math.exp(-dt / .11); S.s = Math.abs(roz) < .004 ? cel : S.s + roz * naraz; S.v += ((S.s - st) / dt - S.v) * Math.min(1, dt * 20);
      const v = Math.abs(S.v), r = S.s - Math.floor(S.s), wolno = 1 - gl(9, 30, v), T = tor, ruch = gl(.15, 1.2, v), pruje = S.v < -.3;
      S.h += ((pruje ? .35 : 0) * ruch + gl(14, 46, v) * .55 - S.h) * Math.min(1, dt * 16);
      const lead = T.odstep * (1 + (pruje ? .16 : -.06) * ruch) + wolno * ruch * .55 * k * s * Math.sin(Math.PI * r) ** 2; S.lead += (lead - S.lead) * Math.min(1, dt * 16);
      const luz = pruje ? T.luz * 1.35 : T.luz * (1 - ruch * (.30 + .62 * wolno * gl(.45, .95, r))); S.luz += (luz - S.luz) * Math.min(1, dt * 18);
      nitka.fizyka(dt);
    }
    function klatka(t) {
      const dt = ruszyl ? Math.min(.05, (t - ruszyl) / 1000) : 1 / 60; ruszyl = t; const cel = policz();
      if (Math.abs(cel - nitka.S.s) * k * s > innerHeight * 2) { skok(cel); ost = cel; }
      cisza = nitka.S.s === cel ? cisza + dt : 0; nitka.S.tarcie = .09 * gl(.2, .8, cisza); reszta += dt; while (reszta >= 1 / 120) { krok(1 / 120, cel); reszta -= 1 / 120; }
      const S = nitka.S; maluj(); stoi = S.s === cel && nitka.spokoj() < .02 && Math.abs(S.v) < .2 ? stoi + 1 : 0;
      if (blisko && stoi < 4) return true; ruszyl = reszta = stoi = cisza = 0; return false;
    }
    function skok(cel) { const S = nitka.S; S.s = cel; S.v = S.h = 0; S.lead = tor.odstep; S.luz = tor.luz; nitka.odNowa(); }
    const rusz = () => { if (blisko && nitka && !Ruch.trwa(klatka)) { stoi = 0; Ruch.klatka(klatka); } };
    function ustaw() { uklad(); zbuduj(); const c = document.createElement('canvas'); c.width = c.height = 8; dom.append(c); nitka = new Nitka(c); nitka.naTor(tor, dpr); skok(policz()); maluj(); }
    const calosc = () => { uklad(); zbuduj(); poloz(n); };             // ograniczony ruch: gotowy szew, bez igły

    let wczytane;
    const wczytaj = () => wczytane ??= Promise.all([obraz('foto/sciegi.webp'), przybory()]).then(([a]) => { atlas = a; if (!spokojnie.matches) ustaw(); }, () => calosc());
    if (spokojnie.matches) calosc();
    Ruch.naEkranie(sek, { zapas: '70%', przewijanie: rusz, zmiana: w => { blisko = w; if (!w || spokojnie.matches) return; if (nitka) { if (Math.abs(policz() - nitka.S.s) > 20) { skok(policz()); maluj(); } rusz(); } else wczytaj().then(rusz); } });
    new ResizeObserver(() => { if (lada.clientWidth === szer) { rusz(); return; } if (spokojnie.matches) calosc(); else if (nitka) ustaw(); }).observe(lada);
    spokojnie.addEventListener('change', () => { Ruch.stoj(klatka); nitka = null; if (spokojnie.matches) calosc(); else { wczytane = null; wczytaj().then(rusz); } });
  })();

  /* =====================================================================================================
     szew 2: brzeg teczki z kalkulatorem. Każda odpowiedź dokłada odcinek, zmiana wcześniejszej pruje do jej początku,
     ostatnia zamyka szew. Na komputerze odsłaniają się ściegi ze zdjęcia (foto/rant.webp to ten sam brzeg bez nici),
     więc zamknięty szew jest dokładnie zdjęciem. Na telefonie szew obejmuje pytania.
     ===================================================================================================== */
  (() => {
    const teczka = $('.teczka'), pytania = $('.pytania'), kartka = $('.kartka'), licz = $('#kalkulator');
    const koniec = () => H.classList.remove('szyte');
    if (spokojnie.matches || !H.classList.contains('szyte') || !teczka) { koniec(); return; }
    const RANT = { x: 170, y: 64, w: 1052, h: 1270, T: 2560, d: [437,219,32,-15,36,-4,40,-2,43,0,44,0,44,-1,43,1,43,0,36,1,44,0,43,0,44,0,46,0,45,0,42,0,41,0,35,0,37,0,42,0,45,1,43,0,46,-1,47,0,43,1,51,0,45,0,46,-1,47,0,44,0,45,-1,46,0,45,0,50,-1,43,2,47,-1,46,0,43,0,43,0,44,0,41,-1,43,0,41,-1,43,0,42,0,37,8,3,42,0,40,-1,47,1,47,0,43,-1,48,1,44,0,39,-1,49,0,44,0,48,0,45,0,47,0,42,0,39,0,43,-1,43,0,42,0,45,0,43,0,44,-1,46,0,40,0,42,1,45,-1,41,0,40,0,47,0,39,0,40,0,44,-1,43,1,41,-1,39,1,38,-1,43,0,42,0,42,0,36,0,34,0,42,0,45,0,47,0,46,0,45,0,42,0,41,0,44,0,40,0,43,-1,45,1,41,0,42,-1,34,0,44,-4,36,-40,4,-46,0,-44,0,-44,0,-44,0,-43,0,-69,-1,-47,1,-50,0,-43,0,-39,0,-47,0,-43,0,-41,-1,-43,1,-44,0,-38,0,-42,-1,-41,0,-41,1,-43,-1,-43,0,-40,1,-41,0,-40,0,-42,0,-40,0,-43,0,-43,0,-41,0,-47,0,-42,1,-44,0,-43,-1,-39,1,-40,1,-43,0,-42,0,-44,0,-41,0,-45,0,-44,2,-58,-1,-37,-5,-33,-16,-16,-28,-5,-40,1,-42,0,-45,0,-44,1,-46,0,-46,1,-45,1,-41,0,-36,1,-46,0,-40,0,-45,0,-42,1,-39,0,-44,1,-42,0,-44,0,-45,1,-43,-1,-43,1,-44,1,-43,-1,-44,1,-45,1,-41,-1,-43,1,-44,0,-42,0,-45,0,-45,2,-37,0,-31,0,-64,0,-33,0,-41,0,-49,0,-41,0,-44,1,-44,-1,-44,0,-36,1,-27,0,-43,0,-45,0,-40,1,-49,0,-41,1,-42,-1,-44,1,-32,0,-38,1,-34,0,-35,1,-34,4,-35] };              /* dziurki na zdjęciu: różnice w pół pikselach, od lewego górnego rogu zgodnie z zegarem */
    const plotno = (kl, przed) => { const c = document.createElement('canvas'); c.className = kl; c.setAttribute('aria-hidden', 'true'); teczka.insertBefore(c, przed); return c; };
    const cBrzeg = plotno('szew szew--brzeg', pytania), cIgla = plotno('szew szew--igla', null), gB = cBrzeg.getContext('2d'), nitka = new Nitka(cIgla), S = nitka.S;
    const komputer = matchMedia('(min-width:1181px)');
    let G = null, rant, szwy, cienSzwow;

    /* ---------- geometria: dziurki, kąty i narożniki ---------- */
    function geometria() {
      const T = teczka.clientWidth, dpr = Math.min(2, devicePixelRatio || 1), g = { T, dpr, foto: komputer.matches };
      if (g.foto) {
        const z = T / RANT.T; let x = 0, y = 0; g.p = [];
        for (let i = 0; i < RANT.d.length; i += 2) { x += RANT.d[i]; y += RANT.d[i + 1]; g.p.push([x / 2 * z, y / 2 * z]); }
        g.brzeg = [RANT.x * z, RANT.y * z, RANT.w * z, RANT.h * z]; g.igla = Math.max(100, T * .081); g.nic = 6.3 * z;
        g.rogi = [[1187 * z, 100 * z], [1187 * z, 1297 * z], [201 * z, 1297 * z]];
      } else {
        const o = 8.5, W = T - 2 * o, dol = kartka.offsetTop - 15, h = dol - o, R = 15, kr4 = Math.PI * R / 2, L = 2 * (W + h) - 4 * R + 2 * kr4;
        const pkt = u => {                                                                     /* prostokąt zaokrąglony u góry, na dole prosty: tam przechodzi w szew wokół kartki */
          const a = [[W - 2 * R, t => [o + R + t, o]], [kr4, t => [o + W - R + R * Math.sin(t / R), o + R - R * Math.cos(t / R)]], [h - R, t => [o + W, o + R + t]], [W, t => [o + W - t, dol]], [h - R, t => [o, dol - t]], [kr4, t => [o + R - R * Math.cos(t / R), o + R - R * Math.sin(t / R)]]];
          for (const [d, f] of a) { if (u <= d) return f(u); u -= d; } return [o + R, o]; };
        const L2 = W * 2 + 2 * h - 4 * R + 2 * kr4, n = Math.round(L2 / 12.6); g.p = Array.from({ length: n }, (_, i) => pkt(i * L2 / n));
        g.brzeg = [0, 0, T, teczka.clientHeight]; g.igla = 56; g.nic = 3.2; g.dol = dol; g.rogi = [[o + W, o], [o + W, dol], [o, dol]];
        const H2 = teczka.clientHeight - o, boki = [], R2 = 15, k = (H2 - R2 - dol) / Math.round((H2 - R2 - dol) / 12.6);
        for (let y = dol; y < H2 - R2 + .1; y += k) boki.push(y);
        const l = boki.map(y => [o, y]), p = boki.map(y => [o + W, y]), nl = Math.round((W - 2 * R2) / 12.6), d = Array.from({ length: nl + 1 }, (_, i) => [o + R2 + (W - 2 * R2) * i / nl, H2]);
        const rog = (x, y, a0) => [[x + R2 * Math.cos(a0), y + R2 * Math.sin(a0)]];
        g.stale = [...l, ...rog(o + R2, H2 - R2, Math.PI * .75), ...d, ...rog(o + W - R2, H2 - R2, Math.PI * .25), ...p.reverse()];
      }
      g.N = g.p.length; g.u = [0];
      for (let i = 1; i <= g.N; i++) { const a = g.p[i - 1], b = g.p[i % g.N]; g.u.push(g.u[i - 1] + hyp(b[0] - a[0], b[1] - a[1])); }
      g.L = g.u[g.N]; g.skok = g.L / g.N;
      g.pw = g.rogi.map(([x, y]) => { let m = 0, d = 1e9; g.p.forEach((p, i) => { const e = hyp(p[0] - x, p[1] - y); if (e < d) { d = e; m = i; } }); return g.u[m]; });
      return Object.assign(g, zamkniety, g.foto ? null : { strona: -1, luz: 11 });   // telefon: pętla opada na zewnątrz panelu, nie na „Zmień”, i mieści się na marginesie strony
    }
    const zamkniety = { zamkniety: true, odstep: 40, luz: 24, dz: i => dz(i), naU: u => naU(u), uS: s => uS(s) };
    const dz = i => G.p[((i % G.N) + G.N) % G.N];
    const naU = u => { u = Math.max(0, Math.min(G.L * 1.2, u)); let v = u % G.L, a = 0, b = G.N; while (b - a > 1) { const m = a + b >> 1; if (G.u[m] <= v) a = m; else b = m; } const q = (v - G.u[a]) / (G.u[a + 1] - G.u[a]), p = dz(a), n = dz(a + 1); return [p[0] + (n[0] - p[0]) * q, p[1] + (n[1] - p[1]) * q]; };
    const uS = s => { const i = Math.min(G.N, Math.floor(s)); return i >= G.N ? G.L : G.u[i] + (G.u[i + 1] - G.u[i]) * (s - i); };

    /* granica odcinka k z n; zaparkowana igła nie może leżeć na narożniku, więc granica odsuwa się od niego */
    const ODSTEP = 40;
    function granica(k, n) {
      if (k <= 0) return 0; if (k >= n) return G.N;
      let u = G.L * k / n; const dl = ODSTEP + G.igla + 14;
      for (const r of G.pw) if (u < r + 8 && u + dl > r) { const w = r - dl, p = r + 10; u = u - w < p - u && w > 40 ? w : p; }
      if (u + dl > G.L) u = G.L - dl;
      let i = 0; while (G.u[i] < u) i++; return i;
    }

    /* ---------- brzeg: ściegi i dziurki ---------- */
    function dziurka(g, x, y, kat, m) {
      g.save(); g.translate(x, y); g.rotate(kat + .55);
      g.fillStyle = 'rgb(150 170 215/.32)'; g.beginPath(); g.ellipse(.5 * m, .75 * m, 2.3 * m, 1.4 * m, 0, 0, 7); g.fill();
      g.fillStyle = 'rgb(7 11 24/.92)'; g.beginPath(); g.ellipse(0, 0, 2 * m, 1.05 * m, 0, 0, 7); g.fill(); g.restore();
    }
    const kat = i => { const a = dz(i), b = dz(i + 1); return Math.atan2(b[1] - a[1], b[0] - a[0]); };
    function scieg(g, a, b, nr) {                                                                /* ścieg od dziurki a do b, z obrazka nici */
      const d = hyp(b[0] - a[0], b[1] - a[1]), s = d * .84 / 100, w = 176 * s, h = 72 * s * 1.3;
      g.save(); g.translate((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); const k = Math.atan2(b[1] - a[1], b[0] - a[0]), z = (nr * 5 + nr % 3) % 8 * 176; g.save(); g.translate(.5, 1); g.rotate(k); g.globalAlpha = .55; g.drawImage(cienSzwow, z, 0, 176, 72, -w * .52, -h * .56, w * 1.04, h * 1.12); g.restore(); g.rotate(k); g.drawImage(szwy, z, 0, 176, 72, -w / 2, -h / 2, w, h); g.restore();
    }
    function rowek(g, p, zam) {                                                                 /* skóra wgnieciona szwem: miękki cień z lewej u góry, światło z prawej u dołu */
      g.beginPath(); p.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); if (zam) g.closePath(); g.lineJoin = 'round';
      for (const [d, k, l] of [[1.5, '150 172 220/.045', 5], [1.5, '150 172 220/.05', 3], [0, '5 9 22/.09', 6.5], [0, '5 9 22/.10', 4.6], [0, '5 9 22/.12', 2.8]]) { g.save(); g.translate(d, d * 1.2); g.strokeStyle = `rgb(${k})`; g.lineWidth = l; g.stroke(); g.restore(); }
    }
    let narysowane = -1;
    function brzeg(ile) {
      if (ile === narysowane) return; narysowane = ile;
      const g = gB, [x, y, w, h] = G.brzeg;
      if (G.foto) {
        g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, cBrzeg.width, cBrzeg.height);
        if (ile >= G.N) return;
        g.drawImage(rant, 0, 0, cBrzeg.width, cBrzeg.height);
        g.setTransform(G.dpr, 0, 0, G.dpr, -x * G.dpr, -y * G.dpr); g.globalCompositeOperation = 'destination-out'; g.lineCap = 'butt'; g.lineJoin = 'round'; g.lineWidth = 28 * G.T / RANT.T; g.strokeStyle = '#000';
        if (ile > 0) { g.beginPath(); for (let i = 0; i <= ile; i++) g.lineTo(...dz(i)); g.stroke(); }
        g.globalCompositeOperation = 'source-over'; return;
      }
      g.setTransform(G.dpr, 0, 0, G.dpr, 0, 0); g.imageSmoothingQuality = 'high'; g.clearRect(0, 0, w, h);
      rowek(g, G.p, true); rowek(g, G.stale);
      for (let i = 0; i < G.stale.length - 1; i++) scieg(g, G.stale[i], G.stale[i + 1], i + 3);
      for (let i = 0; i < G.N; i++) { const p = dz(i); if (i >= ile || i === 0) dziurka(g, p[0], p[1], kat(i), .92); }
      for (let i = 0; i < ile; i++) scieg(g, dz(i), dz(i + 1), i);
    }

    function rysujIgle() {
      const g = nitka.g, D = G.dpr; g.setTransform(1, 0, 0, 1, 0, 0); if (nitka.brud) { g.clearRect(...nitka.brud); nitka.brud = null; }
      if (S.s >= G.N && S.nurek >= 1) return;
      g.setTransform(D, 0, 0, D, -G.ig[0] * D, -G.ig[1] * D); nitka.rysuj();
      const [ax, ay, bx, by] = nitka.zasieg(); nitka.brud = [Math.floor((ax - G.ig[0]) * D), Math.floor((ay - G.ig[1]) * D), Math.ceil((bx - ax) * D) + 2, Math.ceil((by - ay) * D) + 2];
    }

    /* ---------- ruch: plan złożony z odcinków szycia, prucia i zamknięcia ---------- */
    const TAB = 240;
    const profil = f => { const t = [0]; for (let i = 0; i < TAB; i++) t.push(t[i] + f((i + .5) / TAB)); return t.map(x => x / t[TAB]); };
    const szycie = profil(t => gl(0, .16, t) * Math.pow(1 - gl(.38, 1, t), 1.5) + .02 * (1 - t)), prucie = profil(t => gl(0, .22, t) * (1 - gl(.55, 1, t)) + .01);
    const zTab = (t, x) => { x = kr(0, 1, x) * TAB; const i = Math.min(TAB - 1, Math.floor(x)); return t[i] + (t[i + 1] - t[i]) * (x - i); };
    let plan = [], etap = null, pop = 0, reszta = 0, widac = false, cel = 0, ost = null, poKoncu = null;
    const ruchDo = (s, czas) => { const od = plan.length ? plan.at(-1).do : S.s; if (Math.abs(s - od) > .01) plan.push({ do: s, szyje: s > od, czas }); };
    function krok(dt) {
      if (!etap && plan.length) {
        etap = plan.shift(); etap.od = S.s; etap.t = 0; const n = Math.abs(etap.do - S.s);
        etap.T = etap.czas ?? (etap.rodzaj ? (etap.rodzaj === 'otworz' ? .24 : .46) : etap.szyje ? Math.min(1.25, .5 + n * .017) : Math.min(.95, .34 + n * .0075));
      }
      if (etap) {
        etap.t += dt; const x = kr(0, etap.T, etap.t), stare = S.s;
        if (etap.rodzaj === 'zamknij') { S.zamyka = true; S.nurek = x; const e = x * x * (3 - 2 * x); S.lead = etap.l0 ??= S.lead; S.lead = etap.l0 + (G.L - uS(S.s) - etap.l0 - 2) * Math.min(1, e * 1.25); S.luz = 3 * (1 - x); S.h = 0; if (x >= 1) S.s = G.N; }
        else if (etap.rodzaj === 'otworz') { S.s = G.N - 1; S.zamyka = x < .5; S.nurek = x < .5 ? 1 - x * 2 : 0; S.lead = 4; S.luz = 3 * x; S.h = x > .5 ? (x - .5) * 2 : 0; if (x >= 1) S.zamyka = false; }
        else {
          S.s = etap.od + (etap.do - etap.od) * zTab(etap.szyje ? szycie : prucie, x); S.v = Math.abs(S.s - stare) / dt;
          const wolno = 1 - gl(7, 20, S.v), r = S.s - Math.floor(S.s);
          const h = etap.szyje ? gl(8, 20, S.v) * (.45 + .3 * Math.sin(S.s * 2.1)) : Math.sin(Math.PI * Math.min(1, x * 1.05)) * .9 + (x < .9 ? .2 : 0);
          S.h += (h - S.h) * Math.min(1, dt * 26);
          const l = etap.szyje ? ODSTEP * (1 - .35 * gl(5, 25, S.v)) + wolno * 13 * Math.sin(Math.PI * r) ** 2 * gl(0, .2, x) * (1 - gl(.93, 1, x)) : ODSTEP * (1 + .3 * Math.sin(Math.PI * x));
          S.lead += (l - S.lead) * Math.min(1, dt * 18);
          const napiete = etap.czas || plan[0]?.rodzaj === 'zamknij', swoboda = gl(.15, .8, S.widac / G.igla);      // gdy igła jest pod skórą albo szew zaraz się domknie, nić nie ma z czego zrobić pętli
          const lz = etap.szyje ? 1.2 + (napiete ? 0 : (G.luz - 1.2) * gl(.84, 1, x)) : etap.czas ? 5 : 3 + (G.luz - 3 + 2.1 * G.luz * Math.sin(Math.PI * x) ** 1.2) * swoboda;
          S.luz += (lz - S.luz) * Math.min(1, dt * 14);
        }
        if (x >= 1) { if (etap.do !== undefined && !etap.rodzaj) S.s = etap.do; const kon = etap; etap = null; poKoncu = .5; kon.po?.(); }
      } else { S.v = 0; const q = Math.min(1, dt * 12); S.h += (0 - S.h) * q; S.lead += (ODSTEP - S.lead) * q; S.luz += (G.luz - S.luz) * q; poKoncu -= dt; }
      nitka.fizyka(dt);
    }
    function klatka(ts) {
      const d = pop ? Math.min(.05, (ts - pop) / 1000) : 1 / 60; pop = ts; reszta += d;
      while (reszta >= 1 / 120) { krok(1 / 120); reszta -= 1 / 120; }
      brzeg(Math.floor(S.s + 1e-6)); rysujIgle();
      if (etap || plan.length || (poKoncu > 0 && S.s < G.N)) return true;
      pop = 0; if (S.s < G.N) spocznij(); return false;
    }
    function spocznij() { S.h = 0; S.lead = ODSTEP; S.luz = G.luz; S.zamyka = false; S.nurek = 0; rysujIgle(); }
    const rusz = () => { if (!Ruch.trwa(klatka)) { pop = 0; reszta = 0; Ruch.klatka(klatka); } };

    /* ---------- stan: które odpowiedzi są już wszyte ---------- */
    const stan = { oc: 4, tax: 1 };                                                              /* strona startuje z wybranym zawodem, liczbą osób i sumą */
    const sciezka = () => licz.dataset.produkt || 'oc';
    const kroki = () => [...licz.querySelectorAll(`.kroki[data-sciezka="${sciezka()}"] .krok`)].filter(k => !k.hidden);
    const jestKwota = () => !$('.skladka span').hidden;
    function odcinki() { const k = kroki(), brakWariantu = sciezka() === 'oc' && $('input[name="firma"]:checked').value === 'nie' && !jestKwota(); return k.length + (brakWariantu ? 1 : 0); }
    const POPRAWKA = 3;                                                                          /* zmiana odpowiedzi w tym samym kroku: tyle szwów pruje się i od razu szyje, razem ok. pół sekundy */
    function doStanu(popraw) {
      if (!G) return; const n = odcinki(), ile = Math.min(stan[sciezka()], jestKwota() ? n : n - 1), s = granica(ile, n); cel = s; ost = [ile, n];
      if (!widac) { plan = []; etap = null; ustawOdRazu(s); return; }
      plan = []; if (etap?.rodzaj) { S.s = etap.rodzaj === 'zamknij' ? G.N - 1 : S.s; S.zamyka = false; S.nurek = 0; } etap = null;
      const otworz = () => { if (S.s >= G.N) { plan.push({ rodzaj: 'otworz', do: G.N - 1 }); } };
      if (popraw && S.s > POPRAWKA) {
        if (S.s >= G.N) { if (s >= G.N) { plan.push({ rodzaj: 'otworz', do: G.N - 1, czas: .10 }); ruchDo(G.N - 1 - POPRAWKA, .12); ruchDo(G.N - 1, .16); plan.push({ rodzaj: 'zamknij', do: G.N, po: przybij, czas: .14 }); rusz(); return; } }
        else if (Math.abs(S.s - s) < 1) { ruchDo(s - POPRAWKA, .18); ruchDo(s, .30); rusz(); return; }
      }
      if (s >= G.N) { if (S.s < G.N || plan.length) { ruchDo(G.N - 1); plan.push({ rodzaj: 'zamknij', do: G.N, po: przybij }); } }
      else { if (!plan.length) otworz(); ruchDo(s); }
      if (plan.length) rusz();
    }
    function ustawOdRazu(s) { S.s = s; S.zamyka = false; S.nurek = s >= G.N ? 1 : 0; S.h = 0; S.lead = ODSTEP; S.luz = G.luz; narysowane = -1; if (s < G.N) nitka.odNowa(); brzeg(Math.floor(s)); rysujIgle(); }
    /* szew zamknięty: kwota dostaje krótki akcent (tekst jest w niej od razu po odpowiedzi) */
    const przybij = () => { const k = $('.skladka strong'); k.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.045)', offset: .3, easing: 'cubic-bezier(.3,0,.2,1)' }, { transform: 'scale(1)' }], { duration: 420, easing: 'cubic-bezier(.2,.7,.3,1)' }); };

    function przelicz() {
      const n = odcinki(), byl = G, f = byl ? S.s / byl.N : null, nowa = geometria();
      if (byl && byl.T === nowa.T && byl.dol === nowa.dol && byl.brzeg[3] === nowa.brzeg[3] && byl.foto === nowa.foto && byl.dpr === nowa.dpr) return;
      G = nowa; nitka.naTor(G, G.dpr); const [x, y, w, h] = G.brzeg, D = G.dpr;
      Object.assign(cBrzeg.style, { left: x + 'px', top: y + 'px', width: w + 'px', height: h + 'px' }); cBrzeg.width = Math.round(w * D); cBrzeg.height = Math.round(h * D);
      const bok = Math.max(0, Math.min(24, Math.floor(teczka.getBoundingClientRect().left)));
      G.ig = G.foto ? [x - 60, y - 120, w + 120, h + 160] : [-bok, -110, w + 2 * bok, G.dol + 134];   // zapas na igłę wystającą poza skórę przy narożniku
      Object.assign(cIgla.style, { left: G.ig[0] + 'px', top: G.ig[1] + 'px', width: G.ig[2] + 'px', height: G.ig[3] + 'px' }); cIgla.width = Math.round(G.ig[2] * D); cIgla.height = Math.round(G.ig[3] * D); nitka.brud = null; narysowane = -1;
      const wart = ost && ost[1] === n ? granica(...ost) : null; if (wart !== null) cel = wart;            // inny rozmiar to inna liczba dziurek: cel liczony od nowa z liczby odpowiedzi
      if (f === null || !(etap || plan.length)) { const ile = Math.min(stan[sciezka()], jestKwota() ? n : n - 1); ustawOdRazu(wart ?? (f !== null && widac ? Math.min(G.N, Math.round(f * G.N)) : granica(ile, n))); }
      else { for (const p of [etap, ...plan]) if (p) { if (p.od !== undefined) p.od = Math.round(p.od * G.N / byl.N); p.do = p.rodzaj === 'otworz' ? G.N - 1 : p.do >= byl.N ? G.N : p.do === byl.N - 1 ? G.N - 1 : Math.min(G.N, Math.round(p.do * G.N / byl.N)); } const kon = plan.at(-1) ?? etap; if (wart !== null && !kon.rodzaj) kon.do = wart; S.s = S.s * G.N / byl.N; nitka.odNowa(); brzeg(Math.floor(S.s)); rysujIgle(); }
    }

    /* zdarzenia kalkulatora: skrypt.js zdążył już przerysować pytania, bo słucha niżej w drzewie.
       Klik w odpowiedź, która była już zaznaczona, nie daje zdarzenia change, a też jest odpowiedzią */
    let czeka = null;
    function odpowiedz(t, nowa) { const i = kroki().indexOf(t.closest('.krok')), p = sciezka(); if (i < 0) return; const zas = stan[p] > i; stan[p] = i + 1; przelicz(); doStanu(nowa && zas); }
    document.addEventListener('click', e => {
      if (!G) return; const t = e.target, p = sciezka();
      if (t.closest('[data-popros]')) { if (jestKwota()) { stan[p] = 9; przelicz(); doStanu(); } return; }
      if (t.closest('a[data-produkt]')) { przelicz(); doStanu(); return; }
      const k = t.closest?.('.krok'); if (!k || !licz.contains(k)) return;
      const i = kroki().indexOf(k); if (i < 0) return;
      if (t.closest('.wiersz')) { stan[p] = i; przelicz(); doStanu(); }
      else if (t.closest('.dalej')) { stan[p] = Math.max(stan[p], i + 1); przelicz(); doStanu(); }
      else if (t.matches('input[type=radio]')) { czeka = t; setTimeout(() => { if (czeka === t) { czeka = null; odpowiedz(t, false); } }); }
    });
    document.addEventListener('submit', e => { if (licz.contains(e.target) && jestKwota() && G) { stan[sciezka()] = 9; doStanu(); } });
    document.addEventListener('change', e => { if (!G || !licz.contains(e.target)) return; if (e.target.name === 'produkt') { przelicz(); doStanu(); } else if (e.target.closest('.krok')) { czeka = null; odpowiedz(e.target, true); } });

    /* powrót „Wstecz”: szew od razu w stanie zgodnym z odtworzonymi odpowiedziami */
    document.addEventListener('odtworzone', e => { if (e.detail.oc) stan.oc = 9; if (e.detail.tax) stan.tax = 9; if (!G) return; przelicz(); plan = []; etap = null; const n = odcinki(); ustawOdRazu(granica(Math.min(stan[sciezka()], jestKwota() ? n : n - 1), n)); });

    Promise.all([obraz('foto/szwy.webp'), obraz('foto/rant.webp'), przybory()]).then(([s, r]) => {
      szwy = s; rant = r;
      const q = cienSzwow = document.createElement('canvas'); q.width = s.width; q.height = s.height; const f = q.getContext('2d'); f.drawImage(s, 0, 0); f.globalCompositeOperation = 'source-in'; f.fillStyle = '#03060f'; f.fillRect(0, 0, q.width, q.height);
      przelicz(); const o = new ResizeObserver(() => przelicz()); o.observe(teczka); o.observe(pytania); komputer.addEventListener('change', () => przelicz());
      Ruch.naEkranie(teczka, { zmiana: w => { widac = w; if (w) przelicz(); else if (Ruch.trwa(klatka)) { Ruch.stoj(klatka); pop = 0; plan = []; etap = null; ustawOdRazu(cel); } } });
    }).catch(() => { cBrzeg.remove(); cIgla.remove(); koniec(); });
    spokojnie.addEventListener('change', () => { if (spokojnie.matches) { Ruch.stoj(klatka); cBrzeg.remove(); cIgla.remove(); koniec(); } });
  })();
})();
