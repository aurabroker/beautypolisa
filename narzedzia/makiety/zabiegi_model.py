#!/usr/bin/env python3
"""Wspólny odczyt i walidacja listy zabiegów OC w wersji 2 (snippets/zabiegi-oc-beauty.json) i archiwum wycofanych
pozycji (snippets/zabiegi-oc-beauty-wycofane.json). Importują go generatory i kontrole – zamiast osobnych asercji
„117 pozycji / 40-38-31-8” w każdym skrypcie.

Model (plan „OC beauty po Aneksie nr 5”, 1.1–1.4; lista nr 3 – decyzja zleceniodawcy z 18.11.2026, Q1):
  * listy[]   – lista-1, lista-2 (Załączniki nr 1 i 2 w brzmieniu Aneksu nr 5), lista-3 (Załącznik nr 3 – podologia, bez zmian
                w Aneksie nr 5; kotwica sekcji #podologia) – numery 1..N z PDF; ankieta (litery a–h);
  * zabiegi[] – rekord = zabieg; pozycje[] = wystąpienia {lista, nr[, nazwa][, nazwa_pdf]}; zabieg z identycznym brzmieniem
                (bez wielkości liter) na kilku listach to jeden rekord z kilkoma pozycjami; pozycje[].nazwa tylko, gdy brzmienie
                na tej liście różni się wielkością liter; nazwa = brzmienie pierwszego wystąpienia;
  * nazwa_pdf – brzmienie pozycji w PDF, gdy portal pokazuje inne (udokumentowany wyjątek z WYJATKI_PDF, np. Q4: „Metaterapia”
                w PDF listy nr 2 → na stronach „Mezoterapia” z przypisem); kontrole 1:1 porównują PDF z nazwa_pdf;
  * id        – ^g[1-4]-NN$, stałe (prefiks historyczny, nie oznacza listy); id wycofany wraca tylko przy pozycji o tej samej treści
                (archiwum: przywrocone), nowa pozycja dostaje nowe id;
  * slug      – transliteracja nazwy, najwyżej 80 znaków (przycięcie na granicy słowa); drugie wystąpienie na stronie
                ma kotwicę <slug>-<klucz listy>; dawne_slugi – kotwice-aliasy (sprzed wersji 2, przywróconych pozycji, Q4);
  * ankieta  – nazwa = brzmienie Aneksu nr 5 z 06.11.2026, pkt 2 lit. a–h (decyzja zleceniodawcy z 21.12.2026, 00 Q5 a; wyciąg
                snippets/aneks-5-wa50-003353-24-a.json – PDF poza repozytorium, dane osobowe); wyjątek: WYJATKI_ANEKS (przecinek końca
                wyliczenia po „Toksyna botulinowa,” – na stronach bez niego);
  * nazwa_crm – tylko w ankiecie: brzmienie pozycji w CRM (ZABIEGI_ANKIETA) – portal wysyła je w leadzie do CRM (CRM bez komunikatu
                pomija nazwy spoza swojej listy), dopóki CRM nie zmieni ZABIEGI_ANKIETA na brzmienie Aneksu (brief
                docs/koncepcja/do-crm/2026-12-21-Q5-zabiegi-ankiety-aneks-5.md); wyszukiwarki znajdują pozycję także po nim; wszystkie
                pozycje ankiety mają nazwa_crm albo żadna (CRM zmienia listę naraz) – po zmianie w CRM pole znika, a dotychczasowe
                brzmienia przechodzą do dawne_nazwy (= ZABIEGI_ANKIETA_DAWNE);
  * dawne_nazwy – tylko w ankiecie: brzmienia sprzed Aneksu nr 5 (= klucze ZABIEGI_ANKIETA_DAWNE w CRM); alias wyszukiwania;
  * wycofane  – archiwum: id, slug i nazwa pozycji usuniętych z listy (wyświetlanie w starych ogłoszeniach, aliasy kotwic);
  * przywrocone – archiwum: id, dawny slug i dawna nazwa pozycji, które wróciły na listę (mapa dawna pozycja → pozycja listy).

Uruchom: python3 -I narzedzia/makiety/zabiegi_model.py   – walidacja obu plików, zgodność a–h z wyciągiem Aneksu nr 5 (waliduj_aneks)
         i podsumowanie (kod 1 przy błędzie).
"""
import json, pathlib, re, subprocess, sys

REPO = pathlib.Path(__file__).resolve().parents[2]
SN = REPO / 'docs/koncepcja/snippets'
V3 = REPO / 'docs/koncepcja/design/v3'
ZAB = SN / 'zabiegi-oc-beauty.json'
WYC = SN / 'zabiegi-oc-beauty-wycofane.json'
ANEKS = SN / 'aneks-5-wa50-003353-24-a.json'   # wyciąg treści Aneksu nr 5 (PDF poza repozytorium – dane osobowe; 00, Q5)

ID = re.compile(r'^g[1-4]-\d{2}$')
SLUG = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
SLUG_MAX = 80
LITERY = 'abcdefghijklmnopqrstuvwxyz'
# Kotwice sekcji strony /ubezpieczenia/oc-beauty, które nie są generowane z listy (plan 1.5).
KOTWICE_STRONY = {'zabiegi', 'taryfa', 'ochrona-prawna', 'faq'}
# Sekcja strony OC, do której prowadzą aliasy slugów pozycji z archiwum wycofanych (dawne pozycje podologiczne – lista nr 3).
KOTWICA_WYCOFANYCH = 'podologia'

POLA_LISTY = {'klucz', 'numer', 'zalacznik', 'nazwa', 'zrodlo', 'liczba_pozycji', 'kotwica', 'dawne_kotwice', 'dokument', 'numeracja'}
POLA_ZABIEGU = {'id', 'slug', 'nazwa', 'nazwa_crm', 'pozycje', 'dawne_slugi', 'dawne_nazwy'}
POLA_WYCOFANEGO = {'id', 'slug', 'nazwa', 'wersja_listy', 'wycofano_w_wersji', 'powod'}
POLA_PRZYWROCONEGO = {'id', 'slug', 'nazwa', 'lista', 'nr', 'przywrocono', 'zmiana'}
# Udokumentowane wyjątki od brzmienia 1:1 z PDF: id → powód (pozycje[].nazwa_pdf = brzmienie PDF, nazwa = brzmienie na stronach).
WYJATKI_PDF = {
    'g2-42': 'Q4 (decyzja zleceniodawcy z 18.11.2026, wariant B): w PDF listy nr 2 poz. 29 „Metaterapia” – oczywista literówka; '
             'na stronach „Mezoterapia” z przypisem „w PDF programu: »Metaterapia«”, dawny slug metaterapia – alias kotwicy',
}

# Udokumentowane wyjątki od brzmienia 1:1 z Aneksu nr 5 (pkt 2 lit. a–h): id → (brzmienie w Aneksie, powód); nazwa = brzmienie na
# stronach. Dozwolona tylko różnica końcowego przecinka (znak końca wyliczenia) – waliduj_aneks().
WYJATKI_ANEKS = {
    'g4-02': ('Toksyna botulinowa,',
              'Q5 a (decyzja zleceniodawcy z 21.12.2026): przecinek po „Toksyna botulinowa,” w Aneksie nr 5 pkt 2 lit. h to znak końca '
              'wyliczenia (po nim zaczyna się pkt 3) – na stronach pozycja h) bez niego; ten sam wzór co Q4 (WYJATKI_PDF)'),
}

_TR = str.maketrans('ąćęłńóśźżĄĆĘŁŃÓŚŹŻ', 'acelnoszzACELNOSZZ')


def slug(nazwa, maxlen=SLUG_MAX):
    """Transliteracja nazwy na kotwicę; dłuższa niż maxlen – przycięta na granicy słowa."""
    s = re.sub(r'[^a-z0-9]+', '-', nazwa.translate(_TR).lower()).strip('-')
    if len(s) <= maxlen:
        return s
    cut = s[:maxlen + 1]
    return cut[:cut.rfind('-')]


def wczytaj(sciezka=ZAB):
    return json.loads(pathlib.Path(sciezka).read_text(encoding='utf-8'))


def wczytaj_wycofane(sciezka=WYC):
    return json.loads(pathlib.Path(sciezka).read_text(encoding='utf-8'))


def wczytaj_aneks(sciezka=ANEKS):
    return json.loads(pathlib.Path(sciezka).read_text(encoding='utf-8'))


def zapisz_json(sciezka, dane):
    """Format plików w snippets/: wcięcie 1, UTF-8 bez ucieczek, bez końcowego znaku nowej linii."""
    pathlib.Path(sciezka).write_text(json.dumps(dane, ensure_ascii=False, indent=1), encoding='utf-8')


def tekst_json(dane):
    return json.dumps(dane, ensure_ascii=False, indent=1)


def listy(J):
    return {l['klucz']: l for l in J['listy']}


def _klucz_nr(nr):
    return (0, nr, '') if isinstance(nr, int) else (1, 0, nr)


def nazwa_pozycji(z, p):
    return p.get('nazwa', z['nazwa'])


def nazwa_w_pdf(z, p):
    """Brzmienie pozycji w PDF listy: nazwa_pdf (udokumentowany wyjątek, WYJATKI_PDF) albo nazwa na liście."""
    return p.get('nazwa_pdf', nazwa_pozycji(z, p))


def brzmienie_pdf(J, klucz):
    """Brzmienie pozycji listy tak jak w PDF (kolejność numerów) – do porównań 1:1 z PDF i CRM."""
    return [nazwa_w_pdf(z, p) for _, _, z, p in _wystapienia_listy(J, klucz)]


def _wystapienia_listy(J, klucz):
    out = [(p['nr'], nazwa_pozycji(z, p), z, p) for z in J['zabiegi'] for p in z['pozycje'] if p['lista'] == klucz]
    return sorted(out, key=lambda x: _klucz_nr(x[0]))


def pozycje_listy(J, klucz):
    """Wystąpienia na liście w kolejności numerów: [(nr, nazwa na liście, rekord zabiegu)]."""
    out = [(p['nr'], nazwa_pozycji(z, p), z) for z in J['zabiegi'] for p in z['pozycje'] if p['lista'] == klucz]
    return sorted(out, key=lambda x: _klucz_nr(x[0]))


def nazwa_crm(z):
    """Brzmienie pozycji ankiety wysyłane do CRM (ZABIEGI_ANKIETA): nazwa_crm do czasu zmiany listy w CRM, potem nazwa."""
    return z.get('nazwa_crm', z['nazwa'])


def aliasy_wyszukiwania(z):
    """Inne brzmienia pozycji ankiety, po których wyszukiwarki ją znajdują: nazwa_crm (dotychczasowe brzmienie z CRM)
    i dawne_nazwy (sprzed Aneksu nr 5) – bez powtórzeń, bez nazwy; lista pusta dla pozycji list nr 1–3."""
    out = []
    for n in ([z['nazwa_crm']] if 'nazwa_crm' in z else []) + z.get('dawne_nazwy', []):
        if n != z['nazwa'] and n not in out:
            out.append(n)
    return out


def ankieta(J):
    """Jedna mapa a–h: [{litera, id, nazwa, nazwa_crm, slug, dawne_nazwy}] w kolejności liter."""
    return [{'litera': nr, 'id': z['id'], 'nazwa': n, 'nazwa_crm': nazwa_crm(z), 'slug': z['slug'],
             'dawne_nazwy': z.get('dawne_nazwy', [])}
            for nr, n, z in pozycje_listy(J, 'ankieta')]


def brzmienie_aneksu(J):
    """Pozycje ankiety tak jak w Aneksie nr 5 pkt 2: [(litera, brzmienie)] – nazwa, a przy WYJATKI_ANEKS brzmienie z Aneksu."""
    return [(nr, WYJATKI_ANEKS[z['id']][0] if z['id'] in WYJATKI_ANEKS else n) for nr, n, z in pozycje_listy(J, 'ankieta')]


def aneks_pkt2(A):
    """Wyciąg Aneksu nr 5 → [(litera, brzmienie)] z pkt 2 (lista zabiegów podlegająca indywidualnej ocenie)."""
    pk = [p for p in A.get('punkty', []) if p.get('nr') == 2]
    return [(w['lit'], w['tekst']) for w in pk[0].get('wyliczenie', [])] if pk else []


def waliduj_aneks(J, A):
    """Pozycje a–h z JSON = Aneks nr 5 pkt 2 lit. a–h 1:1 (wyjątek: WYJATKI_ANEKS – tylko końcowy przecinek). Lista błędów."""
    e = []
    rek = {z['id']: z for z in J.get('zabiegi', [])}
    for i, (an, powod) in WYJATKI_ANEKS.items():
        z = rek.get(i)
        if not z or [p['lista'] for p in z['pozycje']] != ['ankieta']:
            e.append('WYJATKI_ANEKS %s: id nie jest pozycją ankiety' % i)
        elif not (an != z['nazwa'] and an.rstrip(',') == z['nazwa']):
            e.append('WYJATKI_ANEKS %s: dozwolona tylko różnica końcowego przecinka (Aneks %r, nazwa %r)' % (i, an, z['nazwa']))
        if not powod:
            e.append('WYJATKI_ANEKS %s: brak powodu' % i)
    jest, ma = brzmienie_aneksu(J), aneks_pkt2(A)
    if [l for l, _ in ma] != list(LITERY[:len(ma)]):
        e.append('wyciąg Aneksu: litery pkt 2 ≠ a, b, c…: %s' % [l for l, _ in ma])
    for i in range(max(len(jest), len(ma))):
        a = jest[i] if i < len(jest) else None
        b = ma[i] if i < len(ma) else None
        if a != b:
            e.append('ankieta ↔ Aneks nr 5 pkt 2, poz. %d: JSON %r ≠ Aneks %r' % (i + 1, a, b))
    if A.get('obowiazuje_od') != '2026-11-06' or J.get('podstawa') != 'Aneks nr 5 z 06.11.2026 r.':
        e.append('data Aneksu: wyciąg %r, podstawa w JSON %r (oczekiwane 2026-11-06 / „Aneks nr 5 z 06.11.2026 r.”)'
                 % (A.get('obowiazuje_od'), J.get('podstawa')))
    return e


def wyjatki_fraz(J, W=None):
    """Napisy wyłączone z kontroli zakazanych fraz (oc_frazy.sprawdz): brzmienie pozycji list (1:1 z PDF – tekst dokumentu programu,
    nie portalu; np. lista nr 3 poz. 31 „…zabiegi u osób z grup ryzyka”), dawne brzmienia ankiety i nazwy z archiwum."""
    out = [n for z in J['zabiegi'] for n in z.get('dawne_nazwy', []) + ([z['nazwa_crm']] if 'nazwa_crm' in z else [])]
    out += [n for z in J['zabiegi'] for p in z['pozycje'] for n in (nazwa_pozycji(z, p), nazwa_w_pdf(z, p))]
    if W:
        out += [w['nazwa'] for k in ('wycofane', 'przywrocone') for w in W.get(k, [])]
    return sorted(set(out))


def aktywne_ids(J):
    return [z['id'] for z in J['zabiegi']]


def kotwice_wystapien(J):
    """Kotwice <li> na stronie OC: pierwsze wystąpienie – slug, kolejne – <slug>-<klucz listy>."""
    kolej = [l['klucz'] for l in J['listy']]
    out = []
    for z in J['zabiegi']:
        poz = sorted(z['pozycje'], key=lambda p: (kolej.index(p['lista']), _klucz_nr(p['nr'])))
        for i, p in enumerate(poz):
            out.append((z['id'], p['lista'], z['slug'] if i == 0 else '%s-%s' % (z['slug'], p['lista'])))
    return out


def pdf_tekst(sciezka):
    return subprocess.run(['pdftotext', '-raw', str(sciezka), '-'], check=True, capture_output=True, text=True).stdout


def pdf_lista(sciezka):
    """PDF listy zabiegów (pdftotext -raw) → (wiersz „Załącznik nr …”, wiersz „Lista zabiegów – …”, [(nr, nazwa)]).
    Zawinięte wiersze pozycji sklejone spacją – bez spacji, gdy wiersz kończy się kreską tuż po literze (wyraz złożony przeniesiony
    po kresce: „odciążająco–” + „korygujących”, lista nr 3 poz. 28); powtórzony na kolejnych stronach nagłówek „Załącznik nr …”
    pominięty."""
    zal = naz = None
    poz = []
    for ln in pdf_tekst(sciezka).split('\n'):
        s = ln.replace('\f', '').strip()
        if not s:
            continue
        if s.startswith('Załącznik nr'):
            if zal is None:
                zal = s
            elif s != zal:
                raise ValueError('%s: inny nagłówek na kolejnej stronie: %r' % (sciezka, s))
            continue
        if s.startswith('Lista zabiegów'):
            if naz is None:
                naz = s
            continue
        m = re.match(r'^(\d+)\.\s+(.*)$', s)
        if m:
            poz.append([int(m.group(1)), m.group(2)])
        elif poz:
            poz[-1][1] += ('' if re.search(r'\w[–-]$', poz[-1][1]) else ' ') + s
        else:
            raise ValueError('%s: tekst przed pierwszą pozycją: %r' % (sciezka, s))
    return zal, naz, [tuple(p) for p in poz]


def waliduj(J, W=None, pliki=True):
    """Lista błędów schematu v2 (pusta = poprawny). W – archiwum wycofanych (opcjonalnie)."""
    e = []
    if J.get('wersja') != 2:
        e.append('wersja ≠ 2')
    L = J.get('listy', [])
    kl = [l.get('klucz') for l in L]
    if len(set(kl)) != len(kl):
        e.append('listy: powtórzony klucz')
    for l in L:
        if set(l) - POLA_LISTY:
            e.append('lista %s: pola spoza schematu %s' % (l.get('klucz'), sorted(set(l) - POLA_LISTY)))
        for pole in ('klucz', 'nazwa', 'kotwica', 'dawne_kotwice'):
            if pole not in l:
                e.append('lista %s: brak pola %s' % (l.get('klucz'), pole))
        if pliki and l.get('dokument') and not (V3 / l['dokument']).is_file():
            e.append('lista %s: brak pliku %s' % (l['klucz'], l['dokument']))
    litery = {l['klucz'] for l in L if l.get('numeracja') == 'litery'}

    ids, slugi = [], []
    for z in J.get('zabiegi', []):
        zid = z.get('id', '?')
        if set(z) - POLA_ZABIEGU:
            e.append('%s: pola spoza schematu %s' % (zid, sorted(set(z) - POLA_ZABIEGU)))
        if not ID.match(zid):
            e.append('%s: id poza wzorcem ^g[1-4]-NN$' % zid)
        ids.append(zid)
        n = z.get('nazwa', '')
        if not n or n != n.strip() or '  ' in n:
            e.append('%s: pusta nazwa albo zbędne spacje' % zid)
        if z.get('slug') != slug(n):
            e.append('%s: slug %r ≠ %r (transliteracja nazwy)' % (zid, z.get('slug'), slug(n)))
        slugi.append(z.get('slug'))
        P = z.get('pozycje') or []
        if not P:
            e.append('%s: brak pozycji' % zid)
        listy_z = [p.get('lista') for p in P]
        if len(set(listy_z)) != len(listy_z):
            e.append('%s: dwie pozycje na tej samej liście' % zid)
        if 'ankieta' in listy_z and len(P) > 1:
            e.append('%s: pozycja ankiety razem z pozycją listy' % zid)
        for p in P:
            if p.get('lista') not in kl:
                e.append('%s: nieznana lista %r' % (zid, p.get('lista')))
            elif p['lista'] in litery:
                if not (isinstance(p.get('nr'), str) and len(p['nr']) == 1 and p['nr'] in LITERY):
                    e.append('%s: numer na liście %s nie jest literą' % (zid, p['lista']))
            elif not (isinstance(p.get('nr'), int) and p['nr'] >= 1):
                e.append('%s: numer na liście %s nie jest liczbą ≥ 1' % (zid, p['lista']))
            if set(p) - {'lista', 'nr', 'nazwa', 'nazwa_pdf'}:
                e.append('%s: pola pozycji spoza schematu' % zid)
            if 'nazwa' in p and not (p['nazwa'] != n and p['nazwa'].lower() == n.lower()):
                e.append('%s: pozycje[].nazwa dozwolona tylko przy innej wielkości liter' % zid)
            if 'nazwa_pdf' in p:
                if zid not in WYJATKI_PDF:
                    e.append('%s: pozycje[].nazwa_pdf bez udokumentowanego wyjątku (WYJATKI_PDF)' % zid)
                if not p['nazwa_pdf'] or p['nazwa_pdf'].lower() == nazwa_pozycji(z, p).lower():
                    e.append('%s: pozycje[].nazwa_pdf pusta albo równa nazwie (bez wielkości liter)' % zid)
        if P and P[0].get('lista') in kl:
            kolej = sorted(P, key=lambda p: (kl.index(p['lista']) if p['lista'] in kl else 99, _klucz_nr(p.get('nr', 0))))
            if P != kolej:
                e.append('%s: pozycje nie w kolejności list' % zid)
            if 'nazwa' in kolej[0]:
                e.append('%s: nazwa rekordu ≠ brzmienie pierwszego wystąpienia' % zid)
        for pole in ('dawne_nazwy', 'nazwa_crm'):
            if pole in z and listy_z != ['ankieta']:
                e.append('%s: %s tylko w ankiecie' % (zid, pole))
        if 'nazwa_crm' in z:
            nc = z['nazwa_crm']
            if not isinstance(nc, str) or not nc or nc != nc.strip() or '  ' in nc:
                e.append('%s: nazwa_crm pusta albo ze zbędnymi spacjami' % zid)
            elif nc == n:
                e.append('%s: nazwa_crm równa nazwie – pole zbędne' % zid)
            elif nc in z.get('dawne_nazwy', []):
                e.append('%s: nazwa_crm powtórzona w dawne_nazwy' % zid)
        for pole in ('dawne_slugi', 'dawne_nazwy'):
            if pole in z and (not z[pole] or not all(isinstance(x, str) and x for x in z[pole])):
                e.append('%s: %s – pusta lista albo zły typ' % (zid, pole))
        for s in z.get('dawne_slugi', []):
            if not SLUG.match(s):
                e.append('%s: dawny slug %r poza wzorcem' % (zid, s))

    if len(set(ids)) != len(ids):
        e.append('powtórzone id: %s' % sorted({i for i in ids if ids.count(i) > 1}))
    # nazwa_crm (Q5 a): wszystkie pozycje ankiety albo żadna (CRM zmienia ZABIEGI_ANKIETA naraz); brzmienia CRM bez powtórzeń
    ank = [z for z in J.get('zabiegi', []) if [p.get('lista') for p in z.get('pozycje', [])] == ['ankieta']]
    z_crm = [z for z in ank if 'nazwa_crm' in z]
    if z_crm and len(z_crm) != len(ank):
        e.append('nazwa_crm: tylko w części pozycji ankiety (%s) – wszystkie albo żadna' % sorted(z['id'] for z in z_crm))
    crm = [nazwa_crm(z) for z in ank if 'nazwa' in z]
    if len({c.lower() for c in crm}) != len(crm):
        e.append('nazwa_crm: powtórzone brzmienie do CRM')
    wyj = {z['id'] for z in J.get('zabiegi', []) for p in z.get('pozycje', []) if 'nazwa_pdf' in p}
    if wyj != set(WYJATKI_PDF):
        e.append('wyjątki od brzmienia PDF: pozycje z nazwa_pdf %s ≠ WYJATKI_PDF %s' % (sorted(wyj), sorted(WYJATKI_PDF)))
    for s in slugi:
        if not (isinstance(s, str) and SLUG.match(s) and len(s) <= SLUG_MAX):
            e.append('slug %r poza wzorcem albo dłuższy niż %d' % (s, SLUG_MAX))

    # Numeracja każdej listy: 1..N (albo a..) bez luk i powtórzeń; liczba = liczba_pozycji.
    for l in L:
        nr = [p[0] for p in pozycje_listy(J, l['klucz'])]
        ocz = list(LITERY[:len(nr)]) if l['klucz'] in litery else list(range(1, len(nr) + 1))
        if nr != ocz:
            e.append('lista %s: numeracja z lukami albo powtórzeniami' % l['klucz'])
        if l.get('liczba_pozycji') != (len(nr) if nr else None):
            e.append('lista %s: liczba_pozycji %r ≠ %d pozycji' % (l['klucz'], l.get('liczba_pozycji'), len(nr)))

    # Kolejność rekordów: według pierwszego wystąpienia (kolejność list, potem numer).
    def pierwsze(z):
        p = z['pozycje'][0]
        return (kl.index(p['lista']) if p['lista'] in kl else 99, _klucz_nr(p['nr']))
    try:
        if J['zabiegi'] != sorted(J['zabiegi'], key=pierwsze):
            e.append('zabiegi nie w kolejności pierwszego wystąpienia')
    except (KeyError, IndexError, TypeError):
        pass

    # Wszystkie kotwice na stronie unikalne: wystąpienia, aliasy, kotwice sekcji, archiwum.
    kotwice = []
    try:
        kotwice += [k for _, _, k in kotwice_wystapien(J)]
    except (KeyError, ValueError):
        pass
    kotwice += [s for z in J.get('zabiegi', []) for s in z.get('dawne_slugi', [])]
    kotwice += [l.get('kotwica') for l in L] + [k for l in L for k in l.get('dawne_kotwice', [])]
    kotwice += sorted(KOTWICE_STRONY)
    if W is not None:
        if set(W) - {'$comment', 'wycofane', 'przywrocone'}:
            e.append('archiwum: pola spoza schematu')
        wid = []
        for w in W.get('wycofane', []):
            if set(w) - POLA_WYCOFANEGO or not POLA_WYCOFANEGO <= set(w):
                e.append('wycofane %s: pola ≠ %s' % (w.get('id'), sorted(POLA_WYCOFANEGO)))
            if not ID.match(w.get('id', '')):
                e.append('wycofane %s: id poza wzorcem' % w.get('id'))
            if w.get('id') in ids:
                e.append('wycofane %s: id jest też aktywne' % w.get('id'))
            if not SLUG.match(w.get('slug', '')):
                e.append('wycofane %s: slug poza wzorcem' % w.get('id'))
            wid.append(w.get('id'))
            kotwice.append(w.get('slug'))
        if len(set(wid)) != len(wid):
            e.append('archiwum: powtórzone id')
        # przywrócone: id aktywne, pozycja (lista, nr) w rekordzie, dawny slug = slug rekordu albo jego dawny slug
        rek = {z.get('id'): z for z in J.get('zabiegi', [])}
        pid = []
        for w in W.get('przywrocone', []):
            i = w.get('id')
            pid.append(i)
            if set(w) != POLA_PRZYWROCONEGO:
                e.append('przywrócone %s: pola ≠ %s' % (i, sorted(POLA_PRZYWROCONEGO)))
            z = rek.get(i)
            if not z:
                e.append('przywrócone %s: id nie jest aktywne' % i)
                continue
            if i in wid:
                e.append('przywrócone %s: id jest też w wycofanych' % i)
            if {'lista': w.get('lista'), 'nr': w.get('nr')} not in [{'lista': p['lista'], 'nr': p['nr']} for p in z['pozycje']]:
                e.append('przywrócone %s: brak pozycji %s/%s w rekordzie' % (i, w.get('lista'), w.get('nr')))
            if w.get('slug') != z['slug'] and w.get('slug') not in z.get('dawne_slugi', []):
                e.append('przywrócone %s: dawny slug %r ani slugiem, ani aliasem rekordu' % (i, w.get('slug')))
        if len(set(pid)) != len(pid):
            e.append('archiwum: powtórzone id przywróconych')
    pow_ = sorted({k for k in kotwice if kotwice.count(k) > 1})
    if pow_:
        e.append('kolizje kotwic: %s' % pow_)
    return e


def podsumowanie(J, W=None):
    na = {z['id']: {p['lista'] for p in z['pozycje']} for z in J['zabiegi']}
    return {
        'pozycje': {l['klucz']: len(pozycje_listy(J, l['klucz'])) for l in J['listy']},
        'wspolne_1_2': sum(1 for s in na.values() if {'lista-1', 'lista-2'} <= s),
        'tylko_lista_1': sum(1 for s in na.values() if s == {'lista-1'}),
        'tylko_lista_2': sum(1 for s in na.values() if s == {'lista-2'}),
        'tylko_lista_3': sum(1 for s in na.values() if s == {'lista-3'}),
        'wspolne_3_z_1_2': sum(1 for s in na.values() if 'lista-3' in s and s & {'lista-1', 'lista-2'}),
        'aktywne_id': len(J['zabiegi']),
        'wycofane_id': len(W['wycofane']) if W else None,
        'przywrocone_id': len(W.get('przywrocone', [])) if W else None,
        'aliasy_slugow': sum(len(z.get('dawne_slugi', [])) for z in J['zabiegi']),
        'przyciete_slugi': [z['id'] for z in J['zabiegi'] if len(slug(z['nazwa'], 10 ** 6)) > SLUG_MAX],
        'najdluzszy_slug': max(len(z['slug']) for z in J['zabiegi']),
    }


def main():
    J = wczytaj()
    W = wczytaj_wycofane() if WYC.is_file() else None
    e = waliduj(J, W)
    if ANEKS.is_file():   # pozycje a–h = Aneks nr 5 pkt 2 (Q5 a); pełna kontrola wyciągu i PDF – check_zabiegi_pdf.py
        e += waliduj_aneks(J, wczytaj_aneks())
    else:
        e.append('brak wyciągu Aneksu nr 5: %s' % ANEKS)
    print('\n'.join('BŁĄD: ' + x for x in e) or 'OK')
    if not e:
        print(json.dumps(podsumowanie(J, W), ensure_ascii=False))
    return 1 if e else 0


if __name__ == '__main__':
    sys.exit(main())
