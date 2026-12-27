/*
 * Wycena OC beauty (program WA50/003353/24/A) – czysta funkcja wspólna dla makiety, aplikacji i testów.
 * Przepisanie reguł CRM (crmaura/src/lib/renewals/program.ts): skladkaProgramu – ta sama kolejność działań i zaokrąglenie;
 * wycenaNowej – ten sam wynik dla kompletu odpowiedzi. Kategoria taryfy – reguła portalu według decyzji zleceniodawcy D45
 * (16.11.2026; 00) i D50 (22.12.2026: zabieg z innej listy – taryfa pełna), ODSTĘPSTWO od kategoriaZRodzajow w CRM (opis przy funkcji
 * kategoria). Stałe nie są tu wpisane: przychodzą jako T = snippets/taryfa-oc-beauty.json (grupy rodzajów i listy – T.regula_kategorii).
 *
 * Dla kompletu odpowiedzi (rodzaje, osoby, suma) wynik jest taki sam jak w CRM – kwota do grosza, powód wyceny
 * indywidualnej (przy więcej niż 8 osobach brzmienie portalu – 00, Q10 z 22.12.2026: liczą się osoby wykonujące zabiegi; CRM ma do czasu
 * zmiany dawne brzmienie – odstępstwo opisuje check_zgodnosc_crm.py), opis (pole opisCrm) – z wyjątkiem 9 połączeń rodzajów z D45: tam portal liczy pełną taryfę, a CRM do czasu
 * zmiany kategoriaZRodzajow – taryfę „Gabinety kosmetologiczne” (fixture: pole odstepstwo_D45 z kwotą CRM; opisCrm = opis
 * w formacie CRM dla kategorii portalu) – i z wyjątkiem zabiegów z innej listy (D50): CRM liczy taryfę tylko z rodzajów działalności
 * (fixture: pole odstepstwo_D50). Przy brakach – stany interfejsu portalu (fixture F1–F5, tylko_portal): w CRM bez
 * sumy nie ma wyceny (wycenaNowej zwraca null), a taki wniosek zatrzymuje walidacja.
 * Kolejność sprawdzeń w portalu: zabiegi wymagające ankiety (cała składka do wyceny indywidualnej), rodzaje, osoby,
 * więcej niż 8 osób, suma – wycenaNowej w CRM najpierw sprawdza sumę.
 * Każda wycena indywidualna w programie odbywa się na podstawie ankiety ERGO Hestii (decyzja zleceniodawcy z 22.12.2026 – 00, Q11):
 * także powodKlucz 'osoby' (więcej niż 8 osób bez pozycji a–h), a nie tylko 'ankieta' (pozycje a–h).
 *
 * Wejście po walidacji (jak w CRM po listOf/oneOf): rodzaje – klucze z T.rodzaje_gabinetu, osoby – klucz
 * z T.liczba_osob albo pusty, suma – wartość z T.sumy albo pusta, zabiegiAnkieta – wybrane pozycje a–h
 * (identyfikatory g4-xx albo nazwy z CRM; funkcja liczy tylko, czy są), zabiegi – wybrane zabiegi z list nr 1–3 (rekordy
 * z zabiegi-oc-beauty.json – pozycje[].lista – albo z danych strony #zabiegi-data – listy; bez zabiegów taryfa wynika z samych
 * rodzajów). Nieznana wartość i rekord zabiegu bez list = błąd programisty (TypeError).
 *
 * Zabieg z innej listy (D50, 22.12.2026; 00): rodzaj działalności to deklaracja listy, więc jeśli co najmniej jeden wybrany zabieg jest
 * z innej listy niż listy zaznaczonych rodzajów, składka jest z taryfy pełnej (kolumna 3) – zabiegiZInnejListy i kategoria.
 * Zasada jednej listy (D47, 18.11.2026; 00): listyWymagane i podpowiedzList – z wybranych zabiegów (listy nr 1, 2 i 3) i zaznaczonych
 * rodzajów działalności opisują, skąd jest taryfa i z której listy wystarczy rodzaj działalności; nie zmieniają zaznaczeń, a taryfę biorą
 * z tej samej funkcji co skladkaOc (podpowiedź w wyszukiwarce zabiegów kalkulatora; ta sama funkcja może zasilić wniosek w CRM –
 * docs/koncepcja/do-crm/).
 *
 * Wariant bez działalności gospodarczej (Aneks nr 5 pkt 3; decyzje zleceniodawcy z 21.12.2026 – 00, Q14): pierwsze pytanie kalkulatora
 * „Prowadzisz działalność gospodarczą?” – pole dzialalnosc: 'tak' | 'nie' | brak. Brak odpowiedzi i 'tak' – ścieżka gabinetu, wynik
 * dokładnie jak dotąd (dawne odnośniki i stany działają); 'nie' – stałe z T.bez_dzialalnosci (wariantOc, zakresBezDzialalnosci; opis
 * przy skladkaBezDzialalnosci). CRM tego wariantu jeszcze nie zna – opisCrm wariantu to opis w formacie CRM do notatki w leadzie.
 *
 * Plik działa jako zwykły skrypt w przeglądarce (globalny OcSkladka) i jako moduł CommonJS w Node.
 */
(function (root, fabryka) {
  var api = fabryka();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.OcSkladka = api;
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';
  var NB = ' ', WJ = '\u2060';

  // Kategoria taryfy z rodzajów działalności – decyzja zleceniodawcy D45 (16.11.2026): podologia – zawsze pełna; rodzaj
  // z listy nr 1 (kosmetyczny, fryzjerski, masaż) razem z rodzajem z listy nr 2 (kosmetologiczny, tatuaż) – pełna; same
  // rodzaje z listy nr 2 – kosmetologiczna; same rodzaje z listy nr 1 – kosmetyczna i fryzjerska; brak rodzaju – null.
  // Grupy rodzajów: T.regula_kategorii. ODSTĘPSTWO od CRM (kategoriaZRodzajow w program.ts): tam pełną taryfę z listą nr 2
  // daje tylko salon fryzjerski, więc gabinet kosmetyczny lub salon masażu razem z gabinetem kosmetologicznym lub salonem
  // tatuażu (9 połączeń) ma w CRM taryfę kosmetologiczną – do zmiany w CRM (docs/koncepcja/do-crm/, 14 §4.7).
  // zabiegi (opcjonalnie) – decyzja zleceniodawcy D50 (22.12.2026): „jeśli conajmniej jeden zabieg jest z innej listy, składka idzie
  // z kolumny 3!” – co najmniej jeden zabieg z innej listy (zabiegiZInnejListy) – pełna, także przy jednym rodzaju działalności.
  // Wywołanie bez zabiegów – taryfa z samych rodzajów, jak dotąd. CRM tej reguły jeszcze nie zna (brief w docs/koncepcja/do-crm/).
  function kategoria(rodzaje, T, zabiegi) {
    if (!rodzaje.length) return null;
    var R = T && T.regula_kategorii;
    if (!R) throw new TypeError('Brak T.regula_kategorii (snippets/taryfa-oc-beauty.json)');
    if (zabiegi && zabiegiZInnejListy(rodzaje, zabiegi, T).length) return 'pelny';
    var ma = function (grupa) {
      return grupa.some(function (x) { return rodzaje.indexOf(x) >= 0; });
    };
    if (ma(R.zawsze_pelna) || (ma(R.lista_1) && ma(R.lista_2))) return 'pelny';
    if (ma(R.lista_2)) return 'kosmetologiczny';
    return 'kosmetyczny_fryzjerski';
  }

  // Zabiegi z innej listy (D50): rekordy z wejścia z co najmniej jedną listą z T.regula_kategorii.listy (nr 1–3), z których żadna nie
  // należy do list zaznaczonych rodzajów działalności – w kolejności wejścia. Zabieg z kilku list, także z listy zaznaczonego rodzaju –
  // nie jest z innej listy; pozycja a–h (bez listy z T) – pomijana; bez rodzaju działalności – [] (nie ma listy do porównania).
  function zabiegiZInnejListy(rodzaje, zabiegi, T) {
    if (!rodzaje.length) return [];
    var L = listyT(T), R = T.regula_kategorii;
    var nazwy = L.map(function (l) { return l.lista; });
    var zazn = L.filter(function (l) {
      return R[l.grupa].some(function (r) { return rodzaje.indexOf(r) >= 0; });
    }).map(function (l) { return l.lista; });
    return (zabiegi || []).filter(function (z) {
      var zl = listyZabiegu(z).filter(function (x) { return nazwy.indexOf(x) >= 0; });
      return zl.length > 0 && !zl.some(function (x) { return zazn.indexOf(x) >= 0; });
    });
  }

  function klucze(lista) {
    return lista.map(function (x) { return x.klucz; });
  }

  function kategoriaT(T, k) {
    for (var i = 0; i < T.kategorie.length; i++) if (T.kategorie[i].klucz === k) return T.kategorie[i];
    throw new TypeError('Nieznana kategoria: ' + k);
  }

  function pusta(v) {
    return v === null || v === undefined || v === '';
  }

  // Grupowanie tysięcy spacją twardą (1 279,50 zł; 1 250 zł).
  function grupuj(n) {
    return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, NB);
  }

  // Kwota wyniku kalkulatora – zawsze z groszami: „987,50 zł”, „1 279,50 zł”, „1 250,00 zł” (spacje twarde).
  function formatKwota(kwota) {
    var gr = Math.round(kwota * 100);
    var zl = Math.floor(gr / 100), reszta = gr % 100;
    return grupuj(zl) + ',' + (reszta < 10 ? '0' : '') + reszta + NB + 'zł';
  }

  // Kwota całkowita (tabele taryfy, stawka w opisie): „790 zł”, „1 250 zł”.
  function formatKwotaCalkowita(kwota) {
    return grupuj(kwota) + NB + 'zł';
  }

  // Suma gwarancyjna pełną kwotą: „200 000 zł” (00, Q9 – decyzja zleceniodawcy z 22.12.2026: „pełna”).
  function formatSuma(suma) {
    return grupuj(suma) + NB + 'zł';
  }

  // Formaty CRM (program.ts: formatSuma) – tylko do opisu identycznego z CRM (opisCrm).
  function formatSumaCrm(suma) {
    return Math.round(suma).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.') + ' zł';
  }

  // Wycena: { rodzaje, osoby, suma, ochronaPrawna, zabiegiAnkieta, dzialalnosc, zabiegi } → wynik.
  //   { stan: 'brak', pole: 'rodzaje'|'osoby'|'suma', komunikat }
  //   { stan: 'indywidualna', powodKlucz: 'ankieta'|'osoby', powod, kategoria (null przy ankiecie), nazwa }
  //   { stan: 'kwota', kategoria, nazwa, suma, baza, kwota, opis, opisCrm }
  // Każdy wynik z kategorią (kwota, więcej niż 8 osób, brak liczby osób albo sumy) ma też pole zabiegiZInnejListy – zabiegi, przez które
  // taryfa jest pełna (D50; rekordy z wejścia, w kolejności wejścia); [] – taryfa wynika z samych rodzajów działalności (także pełna).
  // dzialalnosc: 'nie' – wariant bez działalności gospodarczej (skladkaBezDzialalnosci, wynik z polem wariantOc); brak albo 'tak' – ścieżka
  // gabinetu (pole zabiegi – wybrane zabiegi z list nr 1–3: zabieg z innej listy niż zaznaczony rodzaj – taryfa pełna).
  function skladkaOc(odp, T) {
    if (wariantOc(odp) === 'bez_dzialalnosci') return skladkaBezDzialalnosci(odp, T);
    var rodzaje = odp.rodzaje || [];
    var dozwolone = klucze(T.rodzaje_gabinetu);
    rodzaje.forEach(function (r) {
      if (dozwolone.indexOf(r) < 0) throw new TypeError('Nieznany rodzaj działalności: ' + r);
    });
    var osoby = pusta(odp.osoby) ? null : odp.osoby;
    if (osoby !== null && klucze(T.liczba_osob).indexOf(osoby) < 0) throw new TypeError('Nieznana liczba osób: ' + osoby);
    var suma = pusta(odp.suma) ? null : Number(odp.suma);
    if (suma !== null && T.sumy.indexOf(suma) < 0) throw new TypeError('Nieznana suma gwarancyjna: ' + odp.suma);
    var ochronaPrawna = odp.ochronaPrawna === true;
    var ankieta = odp.zabiegiAnkieta || [];

    // = wycenaNowej (program.ts): zabiegi z ankiety – cała składka do indywidualnej wyceny, przed rodzajem i osobami.
    if (ankieta.length) {
      return { stan: 'indywidualna', powodKlucz: 'ankieta', powod: T.powody_wyceny_indywidualnej.ankieta, kategoria: null, nazwa: null };
    }
    var k = kategoria(rodzaje, T, odp.zabiegi);
    if (!k) return { stan: 'brak', pole: 'rodzaje', komunikat: T.komunikaty_brakow.rodzaje };
    var kat = kategoriaT(T, k);
    var zInnej = k === kategoria(rodzaje, T) ? [] : zabiegiZInnejListy(rodzaje, odp.zabiegi, T);
    if (!osoby) return { stan: 'brak', pole: 'osoby', komunikat: T.komunikaty_brakow.osoby, kategoria: k, nazwa: kat.nazwa, zabiegiZInnejListy: zInnej };
    // = skladkaProgramu (program.ts): więcej niż 8 osób – wycena indywidualna, na podstawie ankiety ERGO Hestii (Q11).
    if (osoby === '9+') {
      return { stan: 'indywidualna', powodKlucz: 'osoby', powod: T.powody_wyceny_indywidualnej.osoby, kategoria: k, nazwa: kat.nazwa, zabiegiZInnejListy: zInnej };
    }
    if (suma === null) return { stan: 'brak', pole: 'suma', komunikat: T.komunikaty_brakow.suma, kategoria: k, nazwa: kat.nazwa, zabiegiZInnejListy: zInnej };

    // = skladkaProgramu: stawka × 1,25 tylko przy 6–8 osobach, potem + ochrona prawna (bez dopłaty), zaokrąglenie do grosza.
    var baza = kat.skladka[String(suma)];
    var zDoplata = osoby === '6-8' ? baza * (1 + T.doplata_6_8_osob) : baza;
    var kwota = Math.round((zDoplata + (ochronaPrawna ? T.ochrona_prawna.skladka : 0)) * 100) / 100;

    var crm = [kat.nazwa + ', suma ' + formatSumaCrm(suma) + ': ' + baza + ' zł'];
    var portal = [kat.nazwa + ', suma ' + formatSuma(suma) + ': ' + formatKwotaCalkowita(baza)];
    if (osoby === '6-8') {
      crm.push('+25% (6–8 osób)');
      // łącznik słowa (U+2060) po półpauzie: „6–8 osób” nie łamie się na wąskim ekranie
      portal.push('+' + Math.round(T.doplata_6_8_osob * 100) + '% (6–' + WJ + '8' + NB + 'osób)');
    }
    if (ochronaPrawna) {
      crm.push('+' + T.ochrona_prawna.skladka + ' zł ochrona prawna');
      portal.push('+' + T.ochrona_prawna.skladka + NB + 'zł ochrona prawna');
    }
    return {
      stan: 'kwota', kategoria: k, nazwa: kat.nazwa, zabiegiZInnejListy: zInnej, suma: suma, baza: baza, kwota: kwota,
      opis: portal.join(', '), opisCrm: crm.join(', ')
    };
  }

  // ---------------------------------------------------------------------------------------------------------------------------
  // Zasada jednej listy – decyzja zleceniodawcy D47 (18.11.2026; 00): „jeśli trycholog robi oba zabiegi czyli zabieg/diagnostykę
  // trychologiczną + mezo to robi to z JEDNEJ listy! czyli składka z tej listy”. Lista zabiegów → grupa rodzajów działalności:
  // T.regula_kategorii.listy (Q2, wariant A: lista nr 1 – gabinet kosmetyczny, salon fryzjerski, salon masażu; lista nr 2 – gabinet
  // kosmetologiczny, salon tatuażu; lista nr 3 – gabinet podologiczny, grupa zawsze_pelna – Q1, 18.11.2026); listy zabiegu – pole
  // listy (dane #zabiegi-data w makiecie) albo pozycje[].lista (snippets/zabiegi-oc-beauty.json).
  // Funkcje tylko opisują stan: nie zmieniają zaznaczeń. Taryfę w podpowiedzi liczy ta sama funkcja co w skladkaOc (kategoria z rodzajów
  // i zabiegów, D50), więc podpowiedź i kwota zawsze mówią to samo.

  // twarde spacje po jednoliterowych wyrazach – także w nazwach z T („Gabinety kosmetyczne i fryzjerskie”); dwa przebiegi: „i w”
  var JEDNOLITEROWE = /(^|[\s(„])([aiouwzAIOUWZ]) /g;
  function twarde(s) {
    return s.replace(JEDNOLITEROWE, '$1$2' + NB).replace(JEDNOLITEROWE, '$1$2' + NB);
  }

  function listyT(T) {
    var R = T && T.regula_kategorii;
    if (!R || !R.listy) throw new TypeError('Brak T.regula_kategorii.listy (snippets/taryfa-oc-beauty.json)');
    return R.listy;
  }

  // Rekord zabiegu z polem listy (kalkulator) albo pozycje[].lista (zabiegi-oc-beauty.json). Sam identyfikator i rekord bez niepustej
  // tablicy listy ani pozycje – błąd programisty: bez list zabieg z innej listy dałby po cichu za niską składkę (D50). Pozycja a–h
  // ma listę „ankieta” (pozycje[].lista) albo – w danych kalkulatora (#zabiegi-data) – samą literę w polu ankieta; jest spoza
  // T.regula_kategorii.listy, więc pomijana, nie błąd.
  function listyZabiegu(z) {
    var pelna = function (t) { return Array.isArray(t) && t.length > 0; };
    if (z && pelna(z.listy)) return z.listy;
    if (z && pelna(z.pozycje)) return z.pozycje.map(function (p) { return p.lista; });
    if (z && typeof z.ankieta === 'string' && z.ankieta) return ['ankieta'];
    throw new TypeError('Zabieg bez list (listy albo pozycje[].lista): ' + (z && z.id ? z.id : z));
  }

  // Najmniejsze zestawy list, które obejmują wszystkie zabiegi (zabieg bez listy z T – np. pozycja ankiety – pomijany).
  //   { stan: 'brak' | 'jedna' | 'dowolna' | 'kilka', opcje: [[lista…]…], wymagane: [lista…], liczba: zabiegi z list }
  //   jedna – wszystkie zabiegi są na jednej liście i tylko ta jedna je obejmuje (wymagane = [ta lista]);
  //   dowolna – każda z kilku list obejmuje wszystkie zabiegi (wystarczy jedna z nich; wymagane = []);
  //   kilka – żadna lista nie obejmuje wszystkich (np. część zabiegów tylko na liście nr 1, część tylko na liście nr 2).
  function listyWymagane(zabiegi, T) {
    var L = listyT(T).map(function (l) { return l.lista; });
    var zest = [];
    (zabiegi || []).forEach(function (z) {
      var zl = listyZabiegu(z).filter(function (x) { return L.indexOf(x) >= 0; });
      if (zl.length) zest.push(zl);
    });
    if (!zest.length) return { stan: 'brak', opcje: [], wymagane: [], liczba: 0 };
    var opcje = [];
    for (var k = 1; k <= L.length && !opcje.length; k++) {
      for (var m = 1; m < (1 << L.length); m++) {
        var S = L.filter(function (_, i) { return m & (1 << i); });
        if (S.length !== k) continue;
        var obejmuje = zest.every(function (zl) { return zl.some(function (x) { return S.indexOf(x) >= 0; }); });
        if (obejmuje) opcje.push(S);
      }
    }
    var wymagane = opcje[0].filter(function (x) {
      return opcje.every(function (S) { return S.indexOf(x) >= 0; });
    });
    var stan = opcje[0].length > 1 ? 'kilka' : opcje.length > 1 ? 'dowolna' : 'jedna';
    return { stan: stan, opcje: opcje, wymagane: stan === 'dowolna' ? [] : wymagane, liczba: zest.length };
  }

  // Podpowiedź list w wyszukiwarce zabiegów kalkulatora OC (D47, wariant B): z wybranych zabiegów (listy nr 1, 2 i 3) i zaznaczonych
  // rodzajów działalności. Wycena indywidualna ma pierwszeństwo (jak w skladkaOc): zabiegi wymagające ankiety (zabiegiAnkieta albo
  // ankietaBezPozycji: true – zaznaczone „Wykonuję zabiegi wymagające ankiety…” bez pozycji a–h) i więcej niż 8 osób (osoby: '9+') –
  // podpowiedź mówi wtedy tylko, z której listy jest rodzaj działalności i kto ustala składkę, bez taryfy.
  //   { stan (jak listyWymagane), wariant, lista, opcje, wymagane, zaznaczone, brakujace, ankieta, indywidualna, kategoria, kategoriaZasady, tekst }
  //   wariant: null (brak zabiegów) | 'bez_rodzaju' | 'zgodny' | 'obie_listy' (rodzaje z wymaganej listy i z innej – wystarczy jedna) |
  //            'inna_lista' (rodzaje tylko spoza wymaganej listy) | 'brak_listy' (stan kilka: brak rodzaju z części list);
  //   lista nr 3 (gabinet podologiczny, grupa zawsze_pelna) jak każda inna lista (decyzja zleceniodawcy z 18.11.2026 – Q2, wariant A:
  //   o składce decyduje lista zabiegów, nie nazwa gabinetu): gabinet podologiczny przy zabiegach z listy nr 1 – inna_lista; razem
  //   z rodzajem z listy nr 1 – obie_listy („wystarczy” rodzaj z listy nr 1); zabiegi z list nr 1 i 3 – brak_listy albo zgodny;
  //   brakujace – listy bez zaznaczonego rodzaju (w stanie dowolna i przy remisie w stanie kilka – do wyboru jedna z nich);
  //   indywidualna – powód wyceny indywidualnej: 'ankieta' | 'osoby' | null (= powodKlucz w skladkaOc); ankieta – true przy 'ankieta';
  //   kategoria – taryfa składki przy tych rodzajach i zabiegach (= skladkaOc, D50; null bez rodzaju i przy wycenie indywidualnej); kategoriaZasady –
  //   taryfa, którą daje zasada jednej listy (jedna – taryfa tej listy, kilka – pełna, dowolna – taryfa listy zaznaczonego rodzaju albo null).
  //   Teksty (D50): inna_lista i obie_listy – dlaczego składka jest z taryfy pełnej i co zaznaczyć i odznaczyć (z nazwy – pole rodzajów
  //   to wielokrotny wybór, więc samo dopisanie rodzaju ceny nie zmienia), jeśli wszystkie zabiegi są na jednej liście; brak_listy – taryfa pełna już obowiązuje, więc tekst nie wzywa do dopisania brakującego rodzaju; podpowiedź nigdy nie wybiera
  //   za klienta. Pełna nazwa każdej taryfy – najwyżej raz.
  //   W wariancie bez działalności gospodarczej (dzialalnosc: 'nie') nie ma rodzajów działalności – podpowiedź pusta (stan 'brak',
  //   tekst ''); zakres list wariantu opisuje zakresBezDzialalnosci, a zabieg spoza wariantu – wynik skladkaOc (stan 'poza_wariantem').
  function podpowiedzList(odp, T) {
    var ankieta = (odp.zabiegiAnkieta || []).length > 0 || odp.ankietaBezPozycji === true;
    if (wariantOc(odp) === 'bez_dzialalnosci') {
      return { stan: 'brak', wariant: null, lista: null, opcje: [], wymagane: [], zaznaczone: [], brakujace: [],
        ankieta: ankieta, indywidualna: ankieta ? 'ankieta' : null, kategoria: null, kategoriaZasady: null, tekst: '' };
    }
    var R = T.regula_kategorii, LI = listyT(T);
    var rodzaje = odp.rodzaje || [], zabiegi = odp.zabiegi || [];
    var indywidualna = ankieta ? 'ankieta' : odp.osoby === '9+' ? 'osoby' : null;
    var w = listyWymagane(zabiegi, T);
    var out = {
      stan: w.stan, wariant: null, lista: w.stan === 'jedna' ? w.wymagane[0] : null,
      opcje: w.stan === 'dowolna' ? w.opcje.map(function (S) { return S[0]; }) : [],
      wymagane: w.wymagane.slice(), zaznaczone: [], brakujace: [], ankieta: ankieta, indywidualna: indywidualna,
      kategoria: indywidualna || !rodzaje.length ? null : kategoria(rodzaje, T, zabiegi), kategoriaZasady: null, tekst: ''
    };
    if (w.stan === 'brak') return out;
    var ma = function (grupa) { return grupa.some(function (r) { return rodzaje.indexOf(r) >= 0; }); };
    var lista = function (k) { for (var i = 0; i < LI.length; i++) if (LI[i].lista === k) return LI[i]; };
    var nazwaKat = function (k) { return kategoriaT(T, k).nazwa; };
    var katListy = function (k) { return kategoria(R[lista(k).grupa], T); };
    var PELNA = kategoria(R.zawsze_pelna, T);
    out.zaznaczone = LI.filter(function (l) { return ma(R[l.grupa]); }).map(function (l) { return l.lista; });
    var zazn = out.zaznaczone;
    var zaznaczona = function (k) { return zazn.indexOf(k) >= 0; };

    // teksty: twarde spacje po jednoliterowych wyrazach i przed półpauzą, „nr 2”, nazwy rodzajów i taryf z T
    var nr = function (k) { return 'nr' + NB + lista(k).numer; };
    var nrListy = function (ks) {
      var n = ks.map(function (k) { return String(lista(k).numer); });
      return 'nr' + NB + (n.length > 1 ? n.slice(0, -1).join(', ') + ' i' + NB + n[n.length - 1] : n[0]);
    };
    var wyliczenie = function (t, spojnik) { return t.length > 1 ? t.slice(0, -1).join(', ') + ' ' + spojnik + ' ' + t[t.length - 1] : t[0]; };
    var nazwyRodzajow = function (warunek) {
      return T.rodzaje_gabinetu.filter(warunek).map(function (r) { return r.nazwa.charAt(0).toLowerCase() + r.nazwa.slice(1); });
    };
    var rodzajeListy = function (k, tylkoZaznaczone) {
      return wyliczenie(nazwyRodzajow(function (r) {
        return R[lista(k).grupa].indexOf(r.klucz) >= 0 && (!tylkoZaznaczone || rodzaje.indexOf(r.klucz) >= 0);
      }), 'lub');
    };
    // zaznaczone rodzaje spoza listy k – do odznaczenia („odznacz gabinet kosmetyczny i salon masażu”; bez k – wszystkie zaznaczone)
    var odznacz = function (k) {
      return 'odznacz ' + wyliczenie(nazwyRodzajow(function (r) {
        return rodzaje.indexOf(r.klucz) >= 0 && (!k || R[lista(k).grupa].indexOf(r.klucz) < 0);
      }), 'i');
    };
    var taryfy = function (k) { return (k === PELNA ? 'taryfy pełnej' : 'taryfy') + ' „' + nazwaKat(k) + '”'; };
    var wszystkie = w.liczba === 1 ? 'Wybrany zabieg jest' : 'Wszystkie wybrane zabiegi są';
    // „obu list” tylko przy dwóch listach w T; przy trzech – numery („list nr 1 i 2”, „list nr 1, 2 i 3”)
    var obuList = function (ks) { return ks.length === 2 && LI.length === 2 ? 'obu list' : 'list ' + nrListy(ks); };
    var zListy = function (ks) { return (ks.length > 1 ? 'list ' : 'listy ') + nrListy(ks); };
    // więcej niż 8 osób – to samo zdanie co w nocie wyniku (oc_taryfa.NOTY_ANKIETY; Q11, 22.12.2026)
    var INDYWIDUALNIE = indywidualna === 'osoby' ? 'Gdy zabiegi wykonuje więcej niż 8' + NB + 'osób, składkę ustala ERGO' + NB + 'Hestia na podstawie ankiety.'
      : 'Przy zabiegach wymagających ankiety składkę ustala indywidualnie ubezpieczyciel.';
    // D50: „…, a zaznaczony rodzaj działalności jest z listy nr 1, więc składka jest z taryfy pełnej „…”.”
    var wiecPelna = function () {
      return ', a' + NB + (rodzaje.length > 1 ? 'zaznaczone rodzaje działalności są' : 'zaznaczony rodzaj działalności jest') + ' z' + NB + zListy(zazn)
        + ', więc składka jest z' + NB + taryfy(out.kategoria) + '.';
    };
    // obie_listy przy jednej wymaganej liście: co odznaczyć i która taryfa będzie; ta sama taryfa (lista nr 3) – bez odznaczania i nazwy
    var wystarczyLista = function (k) {
      return ' Jeśli wszystkie Twoje zabiegi są na liście ' + nr(k) + ', ' + (out.kategoriaZasady === out.kategoria
        ? 'wystarczy ' + rodzajeListy(k, true) + NB + '– taryfa będzie ta sama.'
        : odznacz(k) + NB + '– wystarczy ' + rodzajeListy(k, true) + ', a' + NB + 'składka będzie z' + NB + taryfy(out.kategoriaZasady) + '.');
    };
    var t;

    if (w.stan === 'jedna') {
      var X = out.lista, nX = R[lista(X).grupa].filter(function (r) { return rodzaje.indexOf(r) >= 0; }).length;
      var naX = wszystkie + ' na liście ' + nr(X);
      out.kategoriaZasady = katListy(X);
      out.wariant = !zazn.length ? 'bez_rodzaju' : !zaznaczona(X) ? 'inna_lista' : zazn.length > 1 ? 'obie_listy' : 'zgodny';
      out.brakujace = zaznaczona(X) ? [] : [X];
      if (indywidualna) t = naX + NB + '– rodzaj działalności z' + NB + 'tej listy: ' + rodzajeListy(X) + '. ' + INDYWIDUALNIE;
      else if (out.wariant === 'bez_rodzaju') {
        t = naX + '. Zaznacz rodzaj działalności z' + NB + 'tej listy (' + rodzajeListy(X) + ')' + NB + '– składka będzie z' + NB + taryfy(out.kategoriaZasady) + '.';
      } else if (out.wariant === 'zgodny') {
        t = naX + NB + '– ' + (nX > 1 ? 'zaznaczone rodzaje działalności są' : 'zaznaczony rodzaj działalności jest') + ' z' + NB + 'tej listy, składka z' + NB + taryfy(out.kategoriaZasady) + '.';
      } else if (out.wariant === 'obie_listy') t = naX + wiecPelna() + wystarczyLista(X);
      else {
        t = naX + wiecPelna() + ' Jeśli wszystkie Twoje zabiegi są na liście ' + nr(X) + ', zaznacz rodzaj z' + NB + 'tej listy (' + rodzajeListy(X) + ') i' + NB
          + odznacz() + NB + '– ' + (out.kategoriaZasady === out.kategoria ? 'taryfa będzie ta sama' : 'składka będzie z' + NB + taryfy(out.kategoriaZasady)) + '.';
      }
    } else if (w.stan === 'dowolna') {
      var opc = out.opcje, wOp = opc.filter(zaznaczona);
      var naO = wszystkie + ' na ' + (opc.length === 2 && LI.length === 2 ? 'obu listach' : 'listach ' + nrListy(opc));
      var wystarczy = naO + NB + '– wystarczy rodzaj działalności z' + NB + 'jednej z' + NB + 'nich.';
      // rodzaje z kilku list (także z listy spoza opcji, np. gabinet podologiczny przy zabiegach z list nr 1 i 2) – obie_listy
      out.wariant = !zazn.length ? 'bez_rodzaju' : !wOp.length ? 'inna_lista' : zazn.length > 1 ? 'obie_listy' : 'zgodny';
      out.brakujace = wOp.length ? [] : opc.slice();
      if (wOp.length === 1) out.kategoriaZasady = katListy(wOp[0]);
      if (indywidualna) t = wystarczy + ' ' + INDYWIDUALNIE;
      else if (out.wariant === 'zgodny') {
        var nO = R[lista(wOp[0]).grupa].filter(function (r) { return rodzaje.indexOf(r) >= 0; }).length;
        t = naO + NB + '– ' + (nO > 1 ? 'zaznaczone rodzaje działalności' : 'zaznaczony rodzaj działalności') + ' z' + NB + 'listy ' + nr(wOp[0])
          + (nO > 1 ? ' wystarczą' : ' wystarczy') + ', składka z' + NB + taryfy(out.kategoriaZasady) + '.';
      } else if (out.wariant === 'obie_listy' && wOp.length === 1) t = naO + wiecPelna() + wystarczyLista(wOp[0]);
      else if (out.wariant === 'obie_listy') {
        t = naO + wiecPelna() + ' Jeśli wszystkie Twoje zabiegi są na jednej z' + NB + 'tych list, zostaw zaznaczony rodzaj z' + NB + 'tej listy ('
          + wOp.map(function (k) { return rodzajeListy(k, true); }).join(' albo ') + ') i' + NB + 'odznacz pozostałe' + NB + '– składka będzie z' + NB + 'jej taryfy.';
      } else if (out.wariant === 'inna_lista') {
        t = naO + wiecPelna() + ' Jeśli wszystkie Twoje zabiegi są na jednej z' + NB + 'tych list, zaznacz rodzaj z' + NB + 'listy '
          + opc.map(function (k) { return nr(k) + ' (' + rodzajeListy(k) + ')'; }).join(' albo ') + ' i' + NB + odznacz() + NB + '– składka będzie z' + NB + 'jej taryfy.';
      } else t = wystarczy;
    } else {
      // kilka list: najmniejsze zestawy list (opcje, każdy z co najmniej dwóch list); wymagane – listy wspólne wszystkich opcji.
      // Przy jednej opcji (np. lista nr 1 i lista nr 2) – jak dotąd; przy kilku (np. zabieg z listy nr 3 i zabieg z list nr 1 i 2)
      // – lista wspólna i jedna z pozostałych. cel – opcja najbliższa zaznaczeniom (do „brakuje rodzaju z listy …”).
      var OP = w.opcje, W = out.wymagane;
      var alt = LI.map(function (l) { return l.lista; }).filter(function (k) {
        return W.indexOf(k) < 0 && OP.some(function (S) { return S.indexOf(k) >= 0; });
      });
      var cel = OP[0];
      OP.forEach(function (S) { if (S.filter(zaznaczona).length > cel.filter(zaznaczona).length) cel = S; });
      var brak = cel.filter(function (k) { return !zaznaczona(k); });
      // remis: kilka opcji równie bliskich zaznaczeniom i każdej brakuje jednej listy (np. sam gabinet podologiczny przy zabiegu z listy
      // nr 3 i zabiegu z list nr 1 i 2) – brakuje rodzaju z jednej z tych list (brakujace – do wyboru, jak w stanie dowolna)
      var celOp = OP.filter(function (S) { return S.filter(zaznaczona).length === cel.filter(zaznaczona).length; });
      var brakJednej = brak.length === 1 && celOp.length > 1 && celOp.every(function (S) { return S.filter(function (k) { return !zaznaczona(k); }).length === 1; })
        ? celOp.map(function (S) { return S.filter(function (k) { return !zaznaczona(k); })[0]; }) : null;
      var wylacznie = OP.length === 1 && W.length > 1 && W.every(function (k) {
        return zabiegi.some(function (z) { var zl = listyZabiegu(z); return zl.length === 1 && zl[0] === k; });
      });
      var czesc = wylacznie
        ? 'Część wybranych zabiegów jest tylko na liście ' + W.map(function (k, i) {
          return (!i ? '' : (i === W.length - 1 ? ', a' + NB : ', ') + 'część' + NB + '– tylko na liście ') + nr(k);
        }).join('')
        : 'Wybrane zabiegi są na różnych listach';
      var zestaw = OP.length === 1 ? obuList(W)
        : W.length ? zListy(W) + ' i' + NB + 'z' + NB + 'jednej z' + NB + 'list ' + nrListy(alt)
          : 'dwóch list (' + OP.map(nrListy).join(' albo ') + ')';
      out.kategoriaZasady = PELNA;
      out.brakujace = brakJednej || brak;
      out.wariant = !zazn.length ? 'bez_rodzaju' : brak.length ? 'brak_listy' : 'zgodny';
      if (indywidualna) t = czesc + '. Rodzaje działalności zaznacz z' + NB + zestaw + '. ' + INDYWIDUALNIE;
      else if (out.wariant === 'bez_rodzaju') {
        t = czesc + '. Zaznacz rodzaj działalności' + NB + '– składka będzie z' + NB + taryfy(PELNA) + '.';
      } else {
        // brak_listy i zgodny: żadna lista nie obejmuje wszystkich zabiegów, więc przy każdym rodzaju działalności obowiązuje taryfa pełna
        // (D50 – zabieg z innej listy; D45 – rodzaje z kilku list); brakujący rodzaj nie jest warunkiem ceny, stąd bez wezwania
        t = czesc + ', więc składka jest z' + NB + taryfy(PELNA) + '.';
      }
    }
    out.tekst = twarde(t);
    return out;
  }

  // ---------------------------------------------------------------------------------------------------------------------------
  // Wariant bez działalności gospodarczej – Aneks nr 5 pkt 3: „Rozszerza się wariant ubezpieczenia dla kosmetyczek/kosmetologów
  // nieprowadzących działalności gospodarczej o listę zabiegów dla kosmetyczek/kosmetologów nr 2.”; decyzje zleceniodawcy z 21.12.2026
  // (00, Q14): pełny wariant w kalkulatorze, pierwsze pytanie „Prowadzisz działalność gospodarczą?”, „350 zł rocznie, suma gwarancyjna
  // 50.000 zł”, ochrona prawna „jak w OC gabinetu: 92 zł”, „listy nr 1 i 2”. Stałe: T.bez_dzialalnosci (skladka, suma, listy,
  // listy_nieobjete; ochrona_prawna – klucz sekcji T ze stałymi ochrony prawnej, dziś T.ochrona_prawna – ta sama klauzula i dopłata).
  // Wariant roboczy portalu (00, Q14): jedna osoba, bez dopłaty za 6–8 osób; rodzaje działalności, liczba osób i suma z odp są pomijane
  // (kalkulator je ukrywa – nie walidujemy ich, bo po zmianie odpowiedzi na „Nie” mogą zostać w stanie strony).

  // Odpowiedź na pierwsze pytanie: brak (null, undefined, '') albo 'tak' → 'gabinet' (ścieżka jak dotąd); 'nie' → 'bez_dzialalnosci'.
  // Inna wartość – błąd programisty (TypeError), jak przy pozostałych polach.
  var DZIALALNOSC = ['tak', 'nie'];
  function wariantOc(odp) {
    var d = odp ? odp.dzialalnosc : null;
    if (pusta(d)) return 'gabinet';
    if (DZIALALNOSC.indexOf(d) < 0) throw new TypeError('Nieznana odpowiedź o działalności gospodarczej: ' + d);
    return d === 'nie' ? 'bez_dzialalnosci' : 'gabinet';
  }

  function bezDzialalnosciT(T) {
    var B = T && T.bez_dzialalnosci;
    if (!B) throw new TypeError('Brak T.bez_dzialalnosci (snippets/taryfa-oc-beauty.json)');
    if (!T[B.ochrona_prawna]) throw new TypeError('T.bez_dzialalnosci.ochrona_prawna wskazuje nieistniejącą sekcję: ' + B.ochrona_prawna);
    return B;
  }

  // Zakres list wariantu: { listy – objęte (lista-1, lista-2), listyNieobjete (lista-3), poza – zabiegi z wejścia (rekordy z polem listy
  // albo pozycje[].lista) tylko z list nieobjętych, w kolejności wejścia }. Zabieg bez listy z T.regula_kategorii.listy (pozycja a–h)
  // nie jest „poza” – a–h obsługuje zabiegiAnkieta (wycena indywidualna jak w OC gabinetu).
  function zakresBezDzialalnosci(zabiegi, T) {
    var B = bezDzialalnosciT(T);
    var L = listyT(T).map(function (l) { return l.lista; });
    var poza = (zabiegi || []).filter(function (z) {
      var zl = listyZabiegu(z).filter(function (x) { return L.indexOf(x) >= 0; });
      return zl.length > 0 && !zl.some(function (x) { return B.listy.indexOf(x) >= 0; });
    });
    return { listy: B.listy.slice(), listyNieobjete: B.listy_nieobjete.slice(), poza: poza };
  }

  // Wycena wariantu (skladkaOc z dzialalnosc: 'nie'). Kolejność: zabieg z listy nieobjętej (lista nr 3) – wariant go nie obejmuje,
  // bez kwoty; pozycje a–h – cała składka do wyceny indywidualnej (jak w OC gabinetu); inaczej kwota = round2(skladka + ochrona prawna).
  // Każdy wynik: wariantOc 'bez_dzialalnosci', kategoria null (bez taryfy gabinetu), nazwa, suma (jedna – T.bez_dzialalnosci.suma), listy.
  //   { stan: 'poza_wariantem', listyNieobjete, poza }
  //   { stan: 'indywidualna', powodKlucz: 'ankieta', powod }
  //   { stan: 'kwota', baza, kwota, ochronaPrawna (dopłata albo 0), opis (format portalu), opisCrm (format CRM – do notatki w leadzie) }
  function skladkaBezDzialalnosci(odp, T) {
    var B = bezDzialalnosciT(T), OP = T[B.ochrona_prawna];
    var zakres = zakresBezDzialalnosci(odp.zabiegi, T);
    var w = function (o) {
      var out = { stan: o.stan, wariantOc: B.klucz, kategoria: null, nazwa: B.nazwa, suma: B.suma, listy: zakres.listy };
      for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) out[k] = o[k];
      return out;
    };
    if (zakres.poza.length) return w({ stan: 'poza_wariantem', listyNieobjete: zakres.listyNieobjete, poza: zakres.poza });
    if ((odp.zabiegiAnkieta || []).length) {
      return w({ stan: 'indywidualna', powodKlucz: 'ankieta', powod: T.powody_wyceny_indywidualnej.ankieta });
    }
    var dop = odp.ochronaPrawna === true ? OP.skladka : 0;
    var kwota = Math.round((B.skladka + dop) * 100) / 100;
    var crm = [B.nazwa + ', suma ' + formatSumaCrm(B.suma) + ': ' + B.skladka + ' zł'];
    var portal = [B.nazwa + ', suma ' + formatSuma(B.suma) + ': ' + formatKwotaCalkowita(B.skladka)];
    if (dop) {
      crm.push('+' + OP.skladka + ' zł ochrona prawna');
      portal.push('+' + OP.skladka + NB + 'zł ochrona prawna');
    }
    return w({ stan: 'kwota', baza: B.skladka, kwota: kwota, ochronaPrawna: dop, opis: portal.join(', '), opisCrm: crm.join(', ') });
  }

  return {
    kategoria: kategoria,
    zabiegiZInnejListy: zabiegiZInnejListy,
    skladkaOc: skladkaOc,
    listyWymagane: listyWymagane,
    podpowiedzList: podpowiedzList,
    wariantOc: wariantOc,
    zakresBezDzialalnosci: zakresBezDzialalnosci,
    formatKwota: formatKwota,
    formatKwotaCalkowita: formatKwotaCalkowita,
    formatSuma: formatSuma
  };
});
