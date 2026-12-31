(() => {
  const NB = '\u00a0', $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const OC = { A: [400, 500, 650], B: [650, 790, 950], C: [850, 980, 1250] };
  const LISTA = ['B', 'A', 'C', 'B', 'A', 'B', 'A', 'A'];           // kolejność jak kieszenie
  const BEZ_FIRMY = { skladka: 350, zawody: ['0'] };                // wariant tylko dla kosmetyczek i kosmetologów
  const TAX = [[1532, 2501], [1612, 2581], [1732, 2701], [1932, 2901]];
  const spokojnie = matchMedia('(prefers-reduced-motion: reduce)');
  const zl = k => { const g = Math.round(k * 100), c = String(Math.floor(g / 100)).replace(/\B(?=(\d{3})+$)/g, NB); return c + (g % 100 ? ',' + String(g % 100).padStart(2, '0') : '') + NB + 'zł'; };
  const licz = $('#kalkulator'), kartka = $('.kartka'), pas = $('.pas'), okno = $('.okno'), zdanie = $('#zdanie'), warunek = $('#warunek'), wybor = $('#wybor');
  const lamowka = $('.lamowka p'), LAMOWKA = lamowka.textContent, WARUNEK = warunek.textContent;
  const pole = n => $(`input[name="${n}"]:checked`, licz), tekst = n => pole(n).dataset.t;
  const otwarte = { oc: 'suma', tax: 'przychod' }, zaszle = { oc: 3, tax: 0 };
  $$('fieldset[disabled]', licz).forEach(f => { f.disabled = false; });

  const napisz = (el, t) => { if (el.textContent === t) return; el.textContent = t; el.classList.remove('nowe'); void el.offsetWidth; el.classList.add('nowe'); };

  /* jeden wynik dla kartki, paska w telefonie i podsumowania przy doradcy */
  function wynik() {
    const p = pole('produkt').value;
    if (p === 'tax') {
      const i = +pole('przychod').value, w = TAX[i], suma = tekst('sumatax');
      return {
        p, stawki: w, kwota: w ? w[+pole('sumatax').value] : null, slowo: 'Wycena indywidualna', skrot: 'wycena indywidualna',
        wiersze: [['Przychody firmy', tekst('przychod')], ['Suma ubezpieczenia', suma], [`Spory podatkowe w${NB}roku`, '1']],
        warunek: w ? `Kwota dla${NB}jednego sporu podatkowego w${NB}roku. Przy${NB}2\u2060–\u20604${NB}sporach wycenę przygotuje doradca.` : `Przy przychodach powyżej 3${NB}000${NB}000${NB}zł wycenę przygotuje doradca.`,
        opis: ['Tax Protect', `przychody ${tekst('przychod')}`, `suma ${suma}`]
      };
    }
    const firma = pole('firma').value === 'tak', z = pole('praca'), os = pole('osoby').value, pr = +pole('prawna').value;
    const prawna = ['Ochrona prawna', zaszle.oc < 4 ? 'do wyboru' : tekst('prawna')], zPrawna = pr ? [`ochrona prawna do${NB}100${NB}000${NB}zł`] : [];
    if (!firma) {
      const wariant = BEZ_FIRMY.zawody.includes(z.value), s50 = `50${NB}000${NB}zł`, bez = 'bez działalności gospodarczej';
      return {
        p, firma, wariant, kwota: wariant ? BEZ_FIRMY.skladka + pr : null, slowo: 'Zapytaj doradcę', skrot: 'zapytaj doradcę',
        wiersze: [['Działalność gospodarcza', 'nie'], ['Zawód', z.dataset.t], ...(wariant ? [['Suma gwarancyjna', s50], prawna] : [])],
        warunek: wariant ? `Kwota bez zabiegów podologicznych i${NB}bez zabiegów wymagających ankiety ERGO Hestii.` : `Wariant bez działalności gospodarczej jest dla${NB}kosmetyczek i${NB}kosmetologów.`,
        opis: wariant ? ['OC', z.dataset.t, bez, s50, ...zPrawna] : ['OC', z.dataset.t, bez]
      };
    }
    const st = OC[LISTA[+z.value]].map(k => os === '8' ? k * 1.25 : k), ankieta = os === '9';
    return {
      p, firma, stawki: ankieta ? null : st, kwota: ankieta ? null : st[+pole('suma').value] + pr, slowo: `Składkę ustali ERGO${NB}Hestia na${NB}podstawie ankiety`, skrot: 'po ankiecie', zdaniem: ankieta,
      wiersze: [['Zawód', z.dataset.t], ['Osoby wykonujące zabiegi', tekst('osoby')], ['Suma gwarancyjna', tekst('suma')], prawna],
      warunek: ankieta ? '' : WARUNEK,
      opis: ['OC', z.dataset.t, ...(os === '5' ? [] : [`${tekst('osoby')} osób`]), tekst('suma'), ...zPrawna]
    };
  }

  function rysuj() {
    const p = pole('produkt').value, oc = p === 'oc', firma = pole('firma').value === 'tak';
    licz.dataset.produkt = p;
    $$('.kroki').forEach(k => { k.hidden = k.dataset.sciezka !== p; });
    const tor = $(`.kroki[data-sciezka="${p}"]`), wszystkie = $$('.krok', tor);
    zaszle[p] = Math.max(zaszle[p], wszystkie.findIndex(k => k.dataset.krok === otwarte[p]));   // przed wynikiem: kartka pokazuje kroki, do których doszło
    const w = wynik();
    if (oc) {
      for (const k of ['osoby', 'suma']) $(`[data-krok="${k}"]`, tor).hidden = !firma;
      $('[data-krok="prawna"]', tor).hidden = !firma && !w.wariant;
      $('.wariant', tor).hidden = firma;
      const dalej = $('[data-krok="praca"] .dalej', tor);
      dalej.textContent = firma ? 'Dalej: liczba osób' : 'Dalej: ochrona prawna'; dalej.hidden = !firma && !w.wariant;
    }
    wszystkie.forEach((k, i) => {
      const n = k.dataset.krok, teraz = n === otwarte[p], byl = i <= zaszle[p];
      k.classList.toggle('krok--teraz', teraz);
      k.classList.toggle('krok--potem', !byl);
      $('.wiersz', k).setAttribute('aria-expanded', teraz);
      $('.wiersz b', k).textContent = n === 'prawna' && !byl ? `+92${NB}zł rocznie` : tekst(n);
      $('.wiersz i', k).textContent = byl ? 'Zmień' : 'Wybierz';
    });
    $$(oc ? '[data-krok="suma"] small' : '[data-krok="sumatax"] small', tor).forEach((s, i) => { s.hidden = !w.stawki; if (w.stawki) s.textContent = zl(w.stawki[i]) + ' rocznie'; });

    $('h3', kartka).textContent = oc ? `Polisa OC dla${NB}branży beauty` : 'Polisa Tax Protect';
    $('.kto', kartka).textContent = oc ? 'ERGO Hestia' : 'Colonnade';
    const dl = $('dl', kartka), stare = $$('dd', dl).map(d => d.textContent);
    dl.replaceChildren(...w.wiersze.map(([a, b], i) => {
      const d = document.createElement('div'), t = document.createElement('dt'), v = document.createElement('dd');
      t.textContent = a; v.textContent = b; if (stare[i] !== b) v.className = 'nowe'; d.append(t, v); return d;
    }));
    const brak = w.kwota === null, wKartce = $('.skladka strong'), wPasku = $('.przyklejka strong');
    $('.skladka span').hidden = brak; $('.przyklejka span').hidden = brak;
    wKartce.classList.toggle('slowo', brak); wKartce.classList.toggle('slowo--zdanie', !!w.zdaniem); wPasku.classList.toggle('slowo', brak);
    napisz(wKartce, brak ? w.slowo : zl(w.kwota)); napisz(wPasku, brak ? w.skrot : zl(w.kwota));
    $('.przyklejka span').textContent = oc && !firma ? `Rocznie, bez${NB}działalności` : 'Składka roczna';
    warunek.textContent = w.warunek; warunek.hidden = !w.warunek;

    /* łatka i pierwszy ekran mówią to samo co kartka */
    $('[data-lata]').textContent = firma ? `od${NB}400${NB}zł rocznie` : BEZ_FIRMY.zawody.includes(pole('praca').value) ? `${zl(BEZ_FIRMY.skladka)}${NB}rocznie bez${NB}działalności` : 'zapytaj doradcę';
    lamowka.textContent = firma ? LAMOWKA : `Składki OC przy działalności gospodarczej, rocznie: do${NB}5 osób, suma gwarancyjna 100${NB}000${NB}zł.`;
    if (!firma) napisz(zdanie, `OC bez działalności gospodarczej: 350${NB}zł rocznie dla${NB}kosmetyczek i${NB}kosmetologów.`);
    else if (zdanie.dataset.bezFirmy) zawod(pole('praca').value);
    if (firma) delete zdanie.dataset.bezFirmy; else zdanie.dataset.bezFirmy = '1';
    $$('[data-zawod]').forEach(b => b.setAttribute('aria-pressed', b.dataset.zawod === pole('praca').value));
    if (!wybor.hidden) podsumuj(w);
  }

  const podsumuj = (w = wynik()) => { wybor.textContent = `Twoja polisa: ${[...w.opis, w.kwota === null ? (w.zdaniem ? `składka po${NB}ankiecie ERGO${NB}Hestii` : 'wycena u doradcy') : zl(w.kwota) + ' rocznie'].join(', ')}`; };

  /* „Poproś o polisę”: wybór zostaje i pojawia się przy telefonie doradcy */
  function popros(e) {
    e.preventDefault();
    podsumuj(); wybor.hidden = false;
    $('#kontakt').scrollIntoView({ behavior: spokojnie.matches ? 'auto' : 'smooth', block: 'start' });
    $('#t4').focus({ preventScroll: true });
  }
  $('form', licz).addEventListener('submit', popros);
  $$('[data-popros]').forEach(a => a.addEventListener('click', popros));

  /* czytnik słyszy jedną zmianę naraz: z kieszeni zdanie w nagłówku, z kalkulatora składkę na kartce */
  const skladka = $('.skladka'), glos = el => [zdanie, skladka].forEach(x => x.setAttribute('aria-live', x === el ? 'polite' : 'off'));

  /* zawód z kieszeni i zawód z kalkulatora to jeden wybór */
  function zawod(v, odRazu) {
    const r = $(`input[value="${v}"]`, pas), k = r.closest('.kieszen');
    pas.classList.add('ruszone');
    r.checked = true;
    $(`input[name="praca"][value="${v}"]`, licz).checked = true;
    const t = `OC dla${NB}${r.dataset.dla} od${NB}${zl(+r.dataset.od)} rocznie.`;
    if (!zdanie.textContent.startsWith(t)) {
      const dalej = (kl, x) => { const e = document.createElement('span'); e.className = kl; e.textContent = x; return e; };
      napisz(zdanie, t);
      zdanie.append(dalej('dluzej', ` Sumę i${NB}zakres wybierzesz w${NB}kalkulatorze.`));
      if (r.dataset.dla.length < 14) zdanie.append(dalej('krocej', ` Sumę wybierzesz w${NB}kalkulatorze.`));   // na telefonie najwyżej dwa wiersze
    }
    okno.scrollTo({ left: k.offsetLeft + k.offsetWidth / 2 - okno.clientWidth / 2, behavior: odRazu || spokojnie.matches ? 'auto' : 'smooth' });
  }
  const zKieszeni = v => { glos(zdanie); zawod(v); $('input[name="firma"][value="tak"]', licz).checked = true; rysuj(); };
  pas.addEventListener('change', e => zKieszeni(e.target.value));
  $$('[data-zawod]').forEach(b => b.addEventListener('click', () => { zKieszeni(b.dataset.zawod); $('#zawody').hidePopover?.(); }));

  function otworz(sciezka, n) {
    otwarte[sciezka] = n; rysuj();
    const k = $(`.kroki[data-sciezka="${sciezka}"] [data-krok="${n}"]`);
    $('input:checked', k).focus({ preventScroll: true });
    if (k.getBoundingClientRect().top < 0) k.scrollIntoView({ block: 'start' });
  }
  licz.addEventListener('change', e => { glos(skladka); if (e.target.name === 'praca') zawod(e.target.value); rysuj(); });
  licz.addEventListener('click', e => {
    const w = e.target.closest('.wiersz'), d = e.target.closest('.dalej');
    if (!w && !d) return;
    const k = (w || d).closest('.krok'), sciezka = k.parentElement.dataset.sciezka;
    if (w) { otworz(sciezka, k.dataset.krok); return; }
    const reszta = $$('.krok', k.parentElement).filter(x => !x.hidden);
    otworz(sciezka, reszta[reszta.indexOf(k) + 1].dataset.krok);
  });
  $$('a[data-produkt]').forEach(a => a.addEventListener('click', () => { glos(skladka); $(`input[name="produkt"][value="${a.dataset.produkt}"]`).checked = true; rysuj(); }));
  $$('#spis a').forEach(a => a.addEventListener('click', () => $('#spis').hidePopover?.()));

  /* telefon: składka pod ręką, dopóki nie widać jej na kartce */
  const bar = $('.przyklejka'), widac = new Map();
  const io = new IntersectionObserver(l => {
    l.forEach(x => widac.set(x.target.className, x.isIntersecting));
    bar.hidden = !(widac.get('pytania') && !widac.get('skladka'));
  }, { rootMargin: '-15% 0px -60px' });
  io.observe($('.pytania')); io.observe(skladka);
  rysuj();

  /* powrót „Wstecz”: przeglądarka sama zaznacza dawne odpowiedzi, więc reszta strony raz dopasowuje się do nich, bez ruchu i bez ogłaszania */
  let dotkniete = false; document.addEventListener('change', () => { dotkniete = true; }, { once: true, capture: true });
  addEventListener('pageshow', e => {
    if (e.persisted || dotkniete || ![...$$('input', pas), ...$$('input', licz)].some(i => i.checked !== i.defaultChecked)) return;
    const inne = n => !pole(n).defaultChecked;
    glos(null);
    if (inne('prawna')) { zaszle.oc = 4; otwarte.oc = 'prawna'; }
    if (inne('sumatax')) { zaszle.tax = 1; otwarte.tax = 'sumatax'; }
    if (inne('firma')) otwarte.oc = 'firma';
    if (inne('praca')) zawod(pole('praca').value, true); else $(`input[value="${pole('praca').value}"]`, pas).checked = true;
    rysuj();
    document.dispatchEvent(new CustomEvent('odtworzone', { detail: { oc: inne('prawna'), tax: inne('sumatax') } }));
  });
})();
