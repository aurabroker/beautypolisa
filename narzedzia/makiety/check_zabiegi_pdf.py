#!/usr/bin/env python3
"""Listy zabiegów OC (snippets/zabiegi-oc-beauty.json v2) ↔ PDF programu ↔ CRM. Nic nie zapisuje.

  1. walidacja schematu i archiwum wycofanych (zabiegi_model.waliduj);
  2. PDF list nr 1, 2 i 3 z design/v3/dokumenty/oc-beauty (pdftotext -raw): nagłówki („Załącznik nr …”, „Lista zabiegów – …”)
     = listy[].zalacznik/nazwa (nagłówek listy nr 3 ma w PDF łącznik „-” – w JSON półpauza, NAGLOWEK_PDF), pozycje = brzmienie
     pozycji listy w PDF (zabiegi_model.brzmienie_pdf: nazwa_pdf przy udokumentowanym wyjątku WYJATKI_PDF, np. Q4 „Metaterapia”
     → na stronach „Mezoterapia”; inaczej nazwa na liście) co do znaku i numeru; jedyny znak nieliterowy spoza ASCII to półpauza
     U+2013; sha256 PDF = snippets/dokumenty-produktowe.json;
  3. PDF ankiety (pusty wzór – AKTUALNY: zleceniodawca 21.12.2026 „w ankiecie nie zmieniło się nic, poza uszczegółowieniem opisów
     procedur”, 00 Q5): pkt 2 wzoru wymienia te same 8 zabiegów co Aneks nr 5 pkt 2, w innym brzmieniu – jawna mapa pozycja wzoru ↔
     litera Aneksu (ANKIETA_WZOR; różnica brzmienia to nie błąd), a dla kontroli mapy brzmienie pozycji wzoru = nazwa_crm albo
     dawne brzmienie (dawne_nazwy) pozycji o tej literze (bez wielkości liter); sha256 i rozmiar = wpis typu „ankieta”
     w dokumenty-produktowe.json z dostep = „strefa-klienta” (Q5 c, 21.12.2026: pusty wzór tylko po zalogowaniu w Strefie Klienta),
     plików pod dawnymi nazwami (DAWNE_PDF_ANKIETY) w repozytorium nie ma; plik to kopia do publikacji bez danych osobowych
     w metadanych (poprawka po weryfikacji 21.12.2026): bez pola Info /Author i bez XMP (pdf_bez_autora.bledy_metadanych), sha256
     tekstu (pdftotext -raw) = tekst_sha256 wpisu (ten sam tekst co źródło od ubezpieczyciela), a pliku źródłowego z nazwiskiem
     w metadanych (zrodlo_sha256) w makietach design/v3 nie ma;
  4. Aneks nr 5 (Q5, 21.12.2026; PDF poza repozytorium – podpis i pieczęć imienna pracownika ubezpieczyciela): wyciąg
     snippets/aneks-5-wa50-003353-24-a.json – struktura (pkt 1–3, pkt 2 lit. a–h, data 06.11.2026, sha256), pozycje a–h z JSON =
     pkt 2 lit. a–h 1:1 (zabiegi_model.waliduj_aneks; wyjątek WYJATKI_ANEKS – przecinek końca wyliczenia po „Toksyna botulinowa,”),
     PDF o sha256 Aneksu nie leży w repozytorium; kompletność wyciągu także bez PDF: fragmenty wyciągu w kolejności dokumentu
     z pominiętym tekstem bloku podpisu (pominiete_w_tekscie – dziś słowo „Ubezpieczyciel”) złączone spacją = cała warstwa tekstowa
     PDF (pdftotext -raw, białe znaki złączone), sha256 tego tekstu = pdf.tekst_sha256 (tekst_wyciagu); z --aneks ŚCIEŻKA także PDF:
     sha256 pliku i liczba stron = wyciąg, sha256 tekstu PDF = pdf.tekst_sha256, tekst PDF = tekst_wyciagu co do znaku, każdy fragment
     wyciągu w tekście PDF w tej samej kolejności, a reszta tekstu po wycięciu fragmentów = pominiete_w_tekscie (miejsce i brzmienie),
     pkt 2 z PDF = wyliczenie wyciągu; bez --aneks porównanie z plikiem jest pominięte (z komunikatem), --wymagaj-aneksu zamienia
     pominięcie w błąd; test mutacyjny (MUTACJE_ANEKS) – każda mutacja danych, wyciągu albo mapy wzoru ankiety musi dać błąd, a z --aneks
     każda mutacja tekstu wyciągu – także błąd porównania z tekstem PDF (porownaj_tekst, bez sha256);
  5. CRM (crmaura/src/lib/renewals/program.ts jako tekst): ZABIEGI_LISTA_1/2 = brzmienie PDF list (CRM = PDF, także „Metaterapia”),
     ZABIEGI_ANKIETA = nazwa_crm pozycji a–h (brzmienie wysyłane w leadzie; listy nr 3 CRM nie ma – tylko odnośnik do dokumentu),
     ZABIEGI_ANKIETA_DAWNE = dawne_nazwy → nazwa_crm, ZABIEGI_ANKIETA_PODSTAWA = podstawa, ZABIEGI_LISTY (suma bez powtórzeń,
     bez wielkości liter) = rekordy list nr 1 i 2. Bez repozytorium CRM ta część jest pominięta (z komunikatem);
     --wymagaj-crm zamienia pominięcie w błąd;
  6. liczby z planu (OCZEKIWANE): 49 / 63 / 41 / 8, 20 wspólnych list nr 1 i 2, 141 aktywnych id, 11 wycofanych, 20 przywróconych
     (mapa dawnych pozycji podologicznych → lista nr 3, PRZYWROCONE), 38 aliasów slugów (17 sprzed wersji 2, 12 przywróconych
     pozycji, „metaterapia” – Q4, 8 slugów a–h w brzmieniu CRM – Q5), 9 przyciętych slugów, g2-14 z „Masaż Kobido” na liście nr 2,
     wyjątek Q4 (g2-42), wyjątek Q5 (g4-02) i nazwa_crm przy wszystkich 8 pozycjach a–h.
     Przy nowym aneksie – zaktualizować razem z danymi.

Uruchom: python3 -I narzedzia/makiety/check_zabiegi_pdf.py [--crm KATALOG] [--wymagaj-crm] [--aneks ŚCIEŻKA] [--wymagaj-aneksu]
(kod 1 przy błędzie)
"""
import copy, hashlib, json, pathlib, re, subprocess, sys, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))  # python3 -I nie dodaje katalogu skryptu
import crm_tekst
import pdf_bez_autora
import zabiegi_model as zm

DOKUMENTY = zm.SN / 'dokumenty-produktowe.json'
# pusty formularz ankiety – wzór aktualny (zleceniodawca 21.12.2026, 00 Q5); do pobrania tylko po zalogowaniu w Strefie Klienta (Q5 c –
# link wyłącznie w strefa/panel.html; stron publicznych pilnuje kontrola/check_oc_spojnosc.py, część H). Nazwa od 21.12.2026 (Q5 c);
# 15.11–21.12.2026: ankieta-oceny-ryzyka-wa50-003353-24-a-sprzed-aneksu-5.pdf, do 15.11.2026: ankieta-oceny-ryzyka-grupa-4-wa50-003353-24-a.pdf
# (treść i sha256 bez zmian)
PDF_ANKIETY = 'dokumenty/oc-beauty/ankieta-oceny-ryzyka-wa50-003353-24-a.pdf'
DAWNE_PDF_ANKIETY = ('ankieta-oceny-ryzyka-wa50-003353-24-a-sprzed-aneksu-5.pdf', 'ankieta-oceny-ryzyka-grupa-4-wa50-003353-24-a.pdf')
# pkt 2 wzoru ankiety: pozycja wzoru (kolejność w PDF) ↔ litera Aneksu nr 5 pkt 2 – ten sam zabieg, inne (krótsze albo węższe) brzmienie;
# opisy procedur uszczegółowił Aneks nr 5 (zleceniodawca 21.12.2026). Mapa jawna – nie wynika z porównania nazw.
ANKIETA_WZOR = [
    ('zabiegi urządzeniami opartymi na technologii HIFU (skupiona wiązka fal ultradźwiękowych o dużym natężeniu)', 'd'),
    ('zabiegi z użyciem toksyny botulinowej', 'h'),
    ('zabiegi z użyciem osocza bogatopłytkowego', 'c'),
    ('zabiegi z użyciem urządzeń wykorzystujących technologię PLASMA', 'e'),
    ('zabiegi z użyciem wypełniaczy na bazie kwasu hialuronowego', 'a'),
    ('zabiegi z użyciem nici PDO', 'g'),
    ('zabiegi lipolizy iniekcyjnej', 'b'),
    ('zabiegi laserem ablacyjnym', 'f'),
]
SHA_HEX = re.compile(r'^[0-9a-f]{64}$')
OCZEKIWANE = {
    'pozycje': {'lista-1': 49, 'lista-2': 63, 'lista-3': 41, 'ankieta': 8},
    'wspolne_1_2': 20, 'tylko_lista_1': 29, 'tylko_lista_2': 43, 'tylko_lista_3': 41, 'wspolne_3_z_1_2': 0,
    'aktywne_id': 141, 'wycofane_id': 11, 'przywrocone_id': 20, 'aliasy_slugow': 38,
    'przyciete_slugi': ['g1-34', 'g1-39', 'g2-34', 'g2-36', 'g3-32', 'g3-19', 'g3-17', 'g3-28', 'g3-44'],
}
# Q1 (decyzja zleceniodawcy z 18.11.2026): dawne id pozycji podologicznych (wersja 1) wracają przy pozycji listy nr 3 o tej samej
# treści (dopuszczalne doprecyzowanie w nawiasie, zapis „/” i kreski); id → nr pozycji na liście nr 3. Pozostałe g3-01…g3-31 – archiwum.
PRZYWROCONE = {'g3-01': 6, 'g3-02': 7, 'g3-03': 8, 'g3-05': 2, 'g3-06': 4, 'g3-10': 18, 'g3-11': 27, 'g3-12': 15, 'g3-13': 16,
               'g3-15': 17, 'g3-16': 38, 'g3-17': 25, 'g3-19': 19, 'g3-21': 35, 'g3-22': 39, 'g3-23': 30, 'g3-26': 32, 'g3-28': 26,
               'g3-29': 20, 'g3-30': 11}
# Nagłówki list w PDF, które portal pisze z półpauzą (typografia; brzmienie pozycji bez zmian): lista nr 3 – „Lista zabiegów - podologia”.
NAGLOWEK_PDF = {'lista-3': 'Lista zabiegów - podologia'}
MYSLNIKI = {'‐', '‑', '‒', '—', '―', '−'}  # wszystko poza „-” i „–” to pomyłka

bledy, info = [], []


def porownaj(opis, jest, ma):
    if jest == ma:
        return
    if isinstance(jest, list) and isinstance(ma, list):
        for i in range(max(len(jest), len(ma))):
            a = jest[i] if i < len(jest) else None
            b = ma[i] if i < len(ma) else None
            if a != b:
                bledy.append('%s, poz. %d: JSON %r ≠ %r' % (opis, i + 1, a, b))
        return
    bledy.append('%s: JSON %r ≠ %r' % (opis, jest, ma))


def nieliterowe(nazwy):
    return sorted({'U+%04X' % ord(c) for n in nazwy for c in n if ord(c) > 127 and not c.isalpha()})


def mapa_wzoru(J, pdf_ank, mapa):
    """Pkt 2 wzoru ankiety ↔ litery Aneksu nr 5: pozycje wzoru = mapa (kolejność i brzmienie), litery a–h po jednej, a brzmienie pozycji
    wzoru to nazwa_crm albo dawne brzmienie pozycji o tej literze (kontrola mapy; inne brzmienie niż w Aneksie nie jest błędem)."""
    e = []
    if [s for s, _ in mapa] != pdf_ank:
        e.append('PDF ankiety: pkt 2 wzoru %s ≠ ANKIETA_WZOR %s' % (pdf_ank, [s for s, _ in mapa]))
    if sorted(l for _, l in mapa) != list('abcdefgh'):
        e.append('ANKIETA_WZOR: litery %s – oczekiwane a–h po jednej' % sorted(l for _, l in mapa))
    lit = {a['litera']: a for a in zm.ankieta(J)}
    for i, (s, l) in enumerate(mapa, 1):
        a = lit.get(l)
        znane = [a['nazwa_crm']] + a['dawne_nazwy'] if a else []
        if s.lower() not in [n.lower() for n in znane]:
            e.append('ANKIETA_WZOR poz. %d („%s”) → %s): brzmienie wzoru nie jest nazwa_crm ani dawnym brzmieniem tej pozycji (%s)'
                     % (i, s, l, znane))
    return e


def waliduj_wyciag(A):
    """Struktura wyciągu Aneksu nr 5 (snippets/aneks-5-wa50-003353-24-a.json) i kompletność: tekst_wyciagu(A) ma sha256 = pdf.tekst_sha256
    (sha256 warstwy tekstowej PDF – obcięty albo pusty fragment, brakujący punkt czy inny pominięty tekst dają błąd także bez PDF)."""
    e = []
    pdf = A.get('pdf', {})
    if (not SHA_HEX.match(pdf.get('sha256', '')) or not SHA_HEX.match(pdf.get('tekst_sha256', '')) or pdf.get('strony') != 1
            or pdf.get('w_repozytorium') is not False):
        e.append('wyciąg Aneksu: pole pdf (sha256 i tekst_sha256 – 64 znaki hex, strony 1, w_repozytorium false)')
    klucze = [k for k, _ in fragmenty_wyciagu(A)] if not _bledna_struktura(A) else []
    pom = A.get('pominiete_w_tekscie')
    if (not isinstance(pom, list) or not pom
            or any(not isinstance(x, dict) or x.get('przed') not in klucze + ['koniec'] or not str(x.get('tekst', '')).strip() for x in pom)):
        e.append('wyciąg Aneksu: pominiete_w_tekscie – lista {przed: klucz fragmentu albo „koniec”, tekst: niepusty}')
    if _bledna_struktura(A):
        e.append('wyciąg Aneksu: brak albo pusty fragment (%s)' % _bledna_struktura(A))
    elif not e and hashlib.sha256(tekst_wyciagu(A).encode('utf-8')).hexdigest() != pdf['tekst_sha256']:
        e.append('wyciąg Aneksu: fragmenty z pominiętym tekstem ≠ warstwa tekstowa PDF (sha256 tekstu ≠ pdf.tekst_sha256) – wyciąg niepełny '
                 'albo zmieniony (porównaj z PDF: --aneks ŚCIEŻKA)')
    if [p.get('nr') for p in A.get('punkty', [])] != [1, 2, 3]:
        e.append('wyciąg Aneksu: punkty ≠ 1, 2, 3')
    if A.get('obowiazuje_od') != '2026-11-06' or A.get('miejsce_i_data') != 'Warszawa, dnia 06.11.2026 r.' or 'z dniem 06.11.2026 r.' not in A.get('wstep', ''):
        e.append('wyciąg Aneksu: data 06.11.2026 (obowiazuje_od, miejsce_i_data, wstęp)')
    if A.get('numer_programu') != 'WA50/003353/24/A':
        e.append('wyciąg Aneksu: numer programu')
    return e


def _bledna_struktura(A):
    """Pola tekstowe wyciągu, których brakuje albo są puste (nazwy pól) – wtedy tekstu wyciągu nie składamy."""
    zle = [k for k in ('ubezpieczyciel', 'wstep', 'zakonczenie', 'miejsce_i_data', 'stopka') if not str(A.get(k) or '').strip()]
    if not A.get('naglowek') or any(not str(x).strip() for x in A['naglowek']):
        zle.append('naglowek')
    for p in A.get('punkty') or []:
        if not str(p.get('tekst') or '').strip() or any(not str(w.get('tekst') or '').strip() for w in p.get('wyliczenie', [])):
            zle.append('punkty[%s]' % p.get('nr'))
    return ', '.join(zle)


def fragmenty_wyciagu(A):
    """Fragmenty wyciągu w kolejności dokumentu (tak jak w tekście PDF: „1. …”, „a. …”) jako (klucz, tekst)."""
    f = [('naglowek[%d]' % i, t) for i, t in enumerate(A['naglowek'])] + [('ubezpieczyciel', A['ubezpieczyciel']), ('wstep', A['wstep'])]
    for p in A['punkty']:
        f.append(('pkt %d' % p['nr'], '%d. %s' % (p['nr'], p['tekst'])))
        f += [('pkt %d lit. %s' % (p['nr'], w['lit']), '%s. %s' % (w['lit'], w['tekst'])) for w in p.get('wyliczenie', [])]
    return f + [('zakonczenie', A['zakonczenie']), ('miejsce_i_data', A['miejsce_i_data']), ('stopka', A['stopka'])]


def tekst_wyciagu(A):
    """Cała warstwa tekstowa PDF odtworzona z wyciągu: fragmenty w kolejności dokumentu, a przed fragmentem „przed” – pominięty tekst
    (pominiete_w_tekscie: blok podpisu), złączone spacją. Dla Aneksu nr 5 = tekst PDF (pdftotext -raw, białe znaki złączone)."""
    pom = A.get('pominiete_w_tekscie') or []
    out = []
    for k, t in fragmenty_wyciagu(A):
        out += [x['tekst'] for x in pom if x.get('przed') == k] + [t]
    return ' '.join(out + [x['tekst'] for x in pom if x.get('przed') == 'koniec'])


def porownaj_tekst(A, n):
    """Tekst PDF (n – białe znaki złączone) ↔ wyciąg bez sha256: fragmenty w kolejności, reszta po ich wycięciu = pominiete_w_tekscie
    (brzmienie i miejsce), całość = tekst_wyciagu(A). Lista błędów."""
    e = []
    poz, luki = 0, []
    for k, f in fragmenty_wyciagu(A):
        i = n.find(f, poz) if f.strip() else -1
        if i < 0:
            e.append('Aneks nr 5 (PDF): fragmentu wyciągu nie ma w tekście PDF (albo stoi w innej kolejności): %s „%s…”' % (k, f[:70]))
            continue
        if n[poz:i].strip():
            luki.append({'przed': k, 'tekst': n[poz:i].strip()})
        poz = i + len(f)
    if n[poz:].strip():
        luki.append({'przed': 'koniec', 'tekst': n[poz:].strip()})
    if not e and luki != A.get('pominiete_w_tekscie'):
        e.append('Aneks nr 5 (PDF): tekst PDF spoza wyciągu %s ≠ pominiete_w_tekscie %s – wyciąg niepełny (np. obcięty fragment)'
                 % (luki, A.get('pominiete_w_tekscie')))
    if not e and n != tekst_wyciagu(A):
        e.append('Aneks nr 5 (PDF): tekst PDF ≠ tekst_wyciagu (fragmenty z pominiętym tekstem)')
    return e


def tekst_pdf(t):
    """pdftotext -raw → jeden wiersz: białe znaki (także podział strony) złączone w spację."""
    return re.sub(r'\s+', ' ', t.replace('\f', ' ')).strip()


def aneks_pdf(A, sciezka):
    """--aneks: PDF Aneksu nr 5 (poza repozytorium) = wyciąg – sha256, liczba stron, fragmenty w kolejności, pkt 2 lit. a–h."""
    e = []
    if not sciezka.is_file():
        return ['--aneks: brak pliku %s' % sciezka]
    if hashlib.sha256(sciezka.read_bytes()).hexdigest() != A['pdf']['sha256']:
        e.append('Aneks nr 5 (PDF): sha256 ≠ wyciąg (inny plik albo nowa wersja Aneksu)')
    info_pdf = subprocess.run(['pdfinfo', str(sciezka)], capture_output=True, text=True).stdout
    m = re.search(r'^Pages:\s+(\d+)', info_pdf, re.M)
    if not m or int(m.group(1)) != A['pdf']['strony']:
        e.append('Aneks nr 5 (PDF): liczba stron ≠ wyciąg')
    t = zm.pdf_tekst(sciezka)
    n = tekst_pdf(t)
    if hashlib.sha256(n.encode('utf-8')).hexdigest() != A['pdf'].get('tekst_sha256'):
        e.append('Aneks nr 5 (PDF): sha256 warstwy tekstowej ≠ pdf.tekst_sha256 wyciągu')
    e += porownaj_tekst(A, n)
    pkt2 = [(a, b.strip()) for a, b in re.findall(r'^([a-z])\. (.+)$', t, re.M)]
    if pkt2 != zm.aneks_pkt2(A):
        e.append('Aneks nr 5 (PDF): pkt 2 lit. a–h z PDF %s ≠ wyciąg %s' % (pkt2, zm.aneks_pkt2(A)))
    return e


def _mut_dane(J, lit, f):
    J = copy.deepcopy(J)
    z = next(z for z in J['zabiegi'] if z['pozycje'][0] == {'lista': 'ankieta', 'nr': lit})
    f(z)
    return J


def _mut_wyciag(A, f):
    A = copy.deepcopy(A)
    f(A)
    return A


def _pkt2(A):
    return next(p for p in A['punkty'] if p['nr'] == 2)['wyliczenie']


# Test mutacyjny (Q5): (opis, dane, wyciąg, mapa wzoru) – każda mutacja musi dać co najmniej jeden błąd.
def MUTACJE_ANEKS(J, A):
    zam = lambda a, b: _mut_wyciag(A, lambda x: _pkt2(x).__setitem__(slice(None), [dict(w, lit=b if w['lit'] == a else a if w['lit'] == b else w['lit']) for w in _pkt2(x)]))
    return [
        ('nazwa d) „Hifu” zamiast „HIFU”', _mut_dane(J, 'd', lambda z: z.__setitem__('nazwa', 'Hifu')), A, ANKIETA_WZOR),
        ('nazwa e) dawnym brzmieniem CRM', _mut_dane(J, 'e', lambda z: z.__setitem__('nazwa', z['nazwa_crm'])), A, ANKIETA_WZOR),
        ('nazwa h) z przecinkiem Aneksu', _mut_dane(J, 'h', lambda z: z.__setitem__('nazwa', 'Toksyna botulinowa,')), A, ANKIETA_WZOR),
        ('nazwa g) bez „PLA/CL”', _mut_dane(J, 'g', lambda z: z.__setitem__('nazwa', 'Nici PDO, PLLA')), A, ANKIETA_WZOR),
        ('wyciąg: lit. h bez przecinka', J, _mut_wyciag(A, lambda x: _pkt2(x)[7].__setitem__('tekst', 'Toksyna botulinowa')), ANKIETA_WZOR),
        ('wyciąg: lit. c i d zamienione', J, zam('c', 'd'), ANKIETA_WZOR),
        ('wyciąg: 7 pozycji pkt 2', J, _mut_wyciag(A, lambda x: _pkt2(x).pop()), ANKIETA_WZOR),
        ('wyciąg: inna data', J, _mut_wyciag(A, lambda x: x.__setitem__('obowiazuje_od', '2026-11-07')), ANKIETA_WZOR),
        ('wyciąg: PDF „w repozytorium”', J, _mut_wyciag(A, lambda x: x['pdf'].__setitem__('w_repozytorium', True)), ANKIETA_WZOR),
        ('wyciąg: pkt 3 obcięty do „Rozszerza się wariant ubezpieczenia”', J,
         _mut_wyciag(A, lambda x: x['punkty'][2].__setitem__('tekst', 'Rozszerza się wariant ubezpieczenia')), ANKIETA_WZOR),
        ('wyciąg: pusta stopka', J, _mut_wyciag(A, lambda x: x.__setitem__('stopka', '')), ANKIETA_WZOR),
        ('wyciąg: stopka obcięta o ostatnie zdanie', J,
         _mut_wyciag(A, lambda x: x.__setitem__('stopka', x['stopka'].split(' Spółka posiada')[0])), ANKIETA_WZOR),
        ('wyciąg: bez pominiętego „Ubezpieczyciel”', J, _mut_wyciag(A, lambda x: x.__setitem__('pominiete_w_tekscie', [])), ANKIETA_WZOR),
        ('wyciąg: pominięty tekst w innym miejscu', J,
         _mut_wyciag(A, lambda x: x.__setitem__('pominiete_w_tekscie', [{'przed': 'miejsce_i_data', 'tekst': 'Ubezpieczyciel'}])), ANKIETA_WZOR),
        ('mapa wzoru: poz. 1 → c (zamiast d)', J, A, [('zabiegi urządzeniami opartymi na technologii HIFU (skupiona wiązka fal '
                                                     'ultradźwiękowych o dużym natężeniu)', 'c')] + ANKIETA_WZOR[1:]),
        ('mapa wzoru: lasery → g', J, A, ANKIETA_WZOR[:7] + [('zabiegi laserem ablacyjnym', 'g')]),
        ('nazwa_crm usunięta przy b)', _mut_dane(J, 'b', lambda z: z.pop('nazwa_crm')), A, ANKIETA_WZOR),
    ]


def test_mutacyjny(J, A, pdf_ank, n_aneksu=None):
    """n_aneksu – tekst PDF Aneksu (z --aneks): mutacja tekstu wyciągu musi dać też błąd porownaj_tekst (bez sha256 tekstu)."""
    e = []
    for opis, Jm, Am, mapa in MUTACJE_ANEKS(J, A):
        bl = zm.waliduj(Jm) + zm.waliduj_aneks(Jm, Am) + waliduj_wyciag(Am) + mapa_wzoru(Jm, pdf_ank, mapa)
        if not bl:
            e.append('test mutacyjny Q5: mutacja „%s” nie dała błędu' % opis)
        if (n_aneksu is not None and not _bledna_struktura(Am) and tekst_wyciagu(Am) != tekst_wyciagu(A)
                and not porownaj_tekst(Am, n_aneksu)):
            e.append('test mutacyjny Q5: mutacja tekstu „%s” nie dała błędu porównania z tekstem PDF' % opis)
        if n_aneksu is not None and _bledna_struktura(Am) and not porownaj_tekst(Am, n_aneksu):
            e.append('test mutacyjny Q5: mutacja „%s” (pusty fragment) nie dała błędu porównania z tekstem PDF' % opis)
    if porownaj_tekst(A, n_aneksu) if n_aneksu is not None else False:
        e.append('test mutacyjny Q5: wyciąg bez mutacji ≠ tekst PDF')
    return e


def main(argv):
    J = zm.wczytaj()
    W = zm.wczytaj_wycofane()
    bledy.extend(zm.waliduj(J, W))
    L = zm.listy(J)
    nazwy_json = {k: [n for _, n, _ in zm.pozycje_listy(J, k)] for k in L}
    nazwy_pdf = {k: zm.brzmienie_pdf(J, k) for k in L}      # brzmienie PDF (nazwa_pdf przy wyjątku Q4)

    # 2. PDF list
    dok = {d['sciezka']: d for d in json.loads(DOKUMENTY.read_text(encoding='utf-8'))['dokumenty']}
    for k in ('lista-1', 'lista-2', 'lista-3'):
        l = L[k]
        przed = len(bledy)
        sciezka = zm.V3 / l['dokument']
        zal, naz, poz = zm.pdf_lista(sciezka)
        porownaj('%s: nagłówek „Załącznik”' % k, l['zalacznik'], zal)
        if k in NAGLOWEK_PDF:   # nagłówek z łącznikiem w PDF – w JSON z półpauzą (jedyna różnica)
            porownaj('%s: nazwa listy w PDF' % k, NAGLOWEK_PDF[k], naz)
            porownaj('%s: nazwa listy (półpauza zamiast „ - ”)' % k, l['nazwa'], naz.replace(' - ', ' – '))
        else:
            porownaj('%s: nazwa listy' % k, l['nazwa'], naz)
        porownaj('%s: numeracja PDF' % k, [n for n, _ in poz], list(range(1, len(poz) + 1)))
        porownaj('%s ↔ PDF' % k, nazwy_pdf[k], [n for _, n in poz])
        nr_json = [nr for nr, _, _ in zm.pozycje_listy(J, k)]
        porownaj('%s: numery pozycji ↔ PDF' % k, nr_json, [n for n, _ in poz])
        znaki = nieliterowe(n for _, n in poz)
        if znaki != ['U+2013']:
            bledy.append('%s: znaki nieliterowe spoza ASCII w PDF: %s (oczekiwana tylko półpauza U+2013)' % (k, znaki))
        zle = sorted({'U+%04X %s' % (ord(c), unicodedata.name(c)) for n in nazwy_json[k] + nazwy_pdf[k] for c in n if c in MYSLNIKI})
        if zle:
            bledy.append('%s: niedozwolone myślniki w JSON: %s' % (k, zle))
        rel = 'docs/koncepcja/design/v3/' + l['dokument']
        sha = hashlib.sha256(sciezka.read_bytes()).hexdigest()
        if rel not in dok:
            bledy.append('%s: PDF nie ma wpisu w dokumenty-produktowe.json' % k)
        elif dok[rel]['sha256'] != sha:
            bledy.append('%s: sha256 PDF ≠ dokumenty-produktowe.json' % k)
        info.append('%s: PDF %d pozycji – %s' % (k, len(poz), 'nagłówki, brzmienie, numery i sha256 zgodne' if len(bledy) == przed
                                               else 'różnice: %d (BŁĄD wyżej)' % (len(bledy) - przed)))

    # 3. PDF ankiety – wzór aktualny; pkt 2 ↔ litery Aneksu nr 5 (ANKIETA_WZOR); sha256 = dokumenty-produktowe.json (wpis typu „ankieta”,
    #    dostęp: tylko po zalogowaniu w Strefie Klienta – Q5 c); dawnych nazw pliku nie ma w repozytorium
    rel = 'docs/koncepcja/design/v3/' + PDF_ANKIETY
    wpis = dok.get(rel)
    if not wpis or wpis.get('typ') != 'ankieta':
        bledy.append('PDF ankiety: brak wpisu typu „ankieta” w dokumenty-produktowe.json dla %s' % rel)
    elif wpis['sha256'] != hashlib.sha256((zm.V3 / PDF_ANKIETY).read_bytes()).hexdigest():
        bledy.append('PDF ankiety: sha256 ≠ dokumenty-produktowe.json')
    elif wpis.get('dostep') != 'strefa-klienta':
        bledy.append('PDF ankiety: dokumenty-produktowe.json – dostep ≠ „strefa-klienta” (Q5 c: tylko po zalogowaniu)')
    elif wpis.get('rozmiar_bajty') != (zm.V3 / PDF_ANKIETY).stat().st_size:
        bledy.append('PDF ankiety: rozmiar_bajty ≠ rozmiar pliku')
    # kopia do publikacji (poprawka po weryfikacji Q5 c, 21.12.2026): bez danych osobowych w metadanych, tekst = źródło
    if wpis:
        meta = pdf_bez_autora.bledy_metadanych(zm.V3 / PDF_ANKIETY)
        if meta:
            bledy.append('PDF ankiety: metadane z danymi osobowymi (%s) – wydawany plik ma być kopią bez autora '
                         '(narzedzia/makiety/pdf_bez_autora.py)' % ', '.join(meta))
        if wpis.get('tekst_sha256') != hashlib.sha256(pdf_bez_autora.tekst(zm.V3 / PDF_ANKIETY)).hexdigest():
            bledy.append('PDF ankiety: sha256 tekstu (pdftotext -raw) ≠ tekst_sha256 wpisu – treść inna niż źródło')
        if not SHA_HEX.match(wpis.get('zrodlo_sha256') or '') or not wpis.get('metadane'):
            bledy.append('PDF ankiety: wpis bez zrodlo_sha256 (plik źródłowy) albo bez opisu metadane')
        else:
            # w makietach (design/v3 – stąd pliki trafiają na strony i do podglądu); AnkietaBPEH.pdf w katalogu głównym to plik
            # starej strony (indeksowt.html, 03) – poza makietami, opis w dokumenty-produktowe.json (pole zrodlo)
            zr = sorted(str(p.relative_to(zm.REPO)) for p in zm.V3.rglob('*.pdf')
                        if hashlib.sha256(p.read_bytes()).hexdigest() == wpis['zrodlo_sha256'])
            if zr:
                bledy.append('PDF ankiety: plik źródłowy z nazwiskiem w metadanych (zrodlo_sha256) w makietach: %s' % zr)
            # test kontroli metadanych: plik źródłowy (ten sam wzór z nazwiskiem w metadanych – AnkietaBPEH.pdf starej strony) musi dać błąd
            st = zm.REPO / 'AnkietaBPEH.pdf'
            if st.is_file() and hashlib.sha256(st.read_bytes()).hexdigest() == wpis['zrodlo_sha256'] and not pdf_bez_autora.bledy_metadanych(st):
                bledy.append('test kontroli metadanych: plik źródłowy (zrodlo_sha256) nie dał błędu pdf_bez_autora.bledy_metadanych')
    stare = sorted(str(p.relative_to(zm.REPO)) for p in zm.REPO.rglob('*.pdf') if p.name in DAWNE_PDF_ANKIETY
                   and '.git' not in p.parts and 'node_modules' not in p.parts)
    if stare:
        bledy.append('PDF ankiety pod dawną nazwą: %s' % stare)
    t = zm.pdf_tekst(zm.V3 / PDF_ANKIETY)
    m = re.search(r'zaznaczenie zabiegów.*?:\n(.*?)\nInny', t, re.S)
    pdf_ank = [s.strip() for s in m.group(1).split('\n') if s.strip()] if m else []
    bledy.extend(mapa_wzoru(J, pdf_ank, ANKIETA_WZOR))
    info.append('PDF ankiety (wzór aktualny, 00 Q5): pkt 2 – %d pozycji, mapa pozycja wzoru ↔ litera Aneksu nr 5: %s; kopia do publikacji '
                'bez pola autora i XMP, tekst = źródło (tekst_sha256)'
                % (len(pdf_ank), ', '.join('%d→%s)' % (i, l) for i, (_, l) in enumerate(ANKIETA_WZOR, 1))))

    # 4. Aneks nr 5 – wyciąg (PDF poza repozytorium) i zgodność a–h
    A = zm.wczytaj_aneks()
    przed = len(bledy)
    bledy.extend(waliduj_wyciag(A))
    bledy.extend(zm.waliduj_aneks(J, A))
    dom = sorted(str(p.relative_to(zm.REPO)) for p in zm.REPO.rglob('*.pdf')
                 if '.git' not in p.parts and 'node_modules' not in p.parts and hashlib.sha256(p.read_bytes()).hexdigest() == A['pdf']['sha256'])
    if dom:
        bledy.append('PDF Aneksu nr 5 w repozytorium (dane osobowe – ma być poza repozytorium): %s' % dom)
    info.append('Aneks nr 5: wyciąg %s – pozycje a–h = pkt 2 lit. a–h %s (wyjątek WYJATKI_ANEKS: %s)'
                % (zm.ANEKS.name, 'zgodne' if len(bledy) == przed else 'RÓŻNICE (BŁĄD wyżej)', ', '.join(sorted(zm.WYJATKI_ANEKS))))
    sciezka_aneksu = argv[argv.index('--aneks') + 1] if '--aneks' in argv and argv.index('--aneks') + 1 < len(argv) else None
    n_aneksu = tekst_pdf(zm.pdf_tekst(pathlib.Path(sciezka_aneksu))) if sciezka_aneksu and pathlib.Path(sciezka_aneksu).is_file() else None
    if sciezka_aneksu:
        przed = len(bledy)
        bledy.extend(aneks_pdf(A, pathlib.Path(sciezka_aneksu)))
        info.append('Aneks nr 5 (PDF): sha256 pliku i tekstu, liczba stron, tekst (fragmenty, reszta = pominiete_w_tekscie) i pkt 2 = wyciąg – %s'
                    % ('zgodne' if len(bledy) == przed else 'RÓŻNICE (BŁĄD wyżej)'))
    elif '--wymagaj-aneksu' in argv:
        bledy.append('brak PDF Aneksu nr 5 (podaj --aneks ŚCIEŻKA)')
    else:
        info.append('Aneks nr 5 (PDF): pominięto porównanie wyciągu z PDF – PDF poza repozytorium (podaj --aneks ŚCIEŻKA)')
    bledy.extend(test_mutacyjny(J, A, pdf_ank, n_aneksu))
    info.append('test mutacyjny Q5: %d mutacji%s' % (len(MUTACJE_ANEKS(J, A)), ' (z porównaniem z tekstem PDF Aneksu)' if n_aneksu else ''))

    # 5. CRM
    crm = crm_tekst.katalog_crm(argv)
    if (crm / crm_tekst.PROGRAM).is_file():
        src = crm_tekst.czytaj(crm)
        porownaj('lista-1 ↔ CRM ZABIEGI_LISTA_1', nazwy_pdf['lista-1'], crm_tekst.ts_lista(src, 'ZABIEGI_LISTA_1'))
        porownaj('lista-2 ↔ CRM ZABIEGI_LISTA_2', nazwy_pdf['lista-2'], crm_tekst.ts_lista(src, 'ZABIEGI_LISTA_2'))
        porownaj('ankieta (nazwa_crm) ↔ CRM ZABIEGI_ANKIETA', [a['nazwa_crm'] for a in zm.ankieta(J)], crm_tekst.ts_lista(src, 'ZABIEGI_ANKIETA'))
        dawne = {d: a['nazwa_crm'] for a in zm.ankieta(J) for d in a['dawne_nazwy']}
        porownaj('dawne_nazwy ↔ CRM ZABIEGI_ANKIETA_DAWNE', dawne, crm_tekst.ts_slownik_napisow(src, 'ZABIEGI_ANKIETA_DAWNE'))
        porownaj('podstawa ↔ CRM ZABIEGI_ANKIETA_PODSTAWA', J['podstawa'], crm_tekst.ts_stala(src, 'ZABIEGI_ANKIETA_PODSTAWA'))
        unia = {n.lower() for k in ('ZABIEGI_LISTA_1', 'ZABIEGI_LISTA_2') for n in crm_tekst.ts_lista(src, k)}
        rek = sum(1 for z in J['zabiegi'] if {p['lista'] for p in z['pozycje']} & {'lista-1', 'lista-2'})
        porownaj('rekordy list nr 1 i 2 ↔ CRM ZABIEGI_LISTY (bez powtórzeń)', rek, len(unia))
        info.append('CRM: listy nr 1 i 2, ankieta a–h (nazwa_crm), dawne brzmienia i podstawa zgodne (%s)' % crm_tekst.PROGRAM)
    elif '--wymagaj-crm' in argv:
        bledy.append('brak repozytorium CRM: %s' % crm)
    else:
        info.append('CRM: pominięto – brak %s (podaj --crm KATALOG albo CRMAURA_DIR)' % (crm / crm_tekst.PROGRAM))

    # 6. Liczby z planu
    pod = zm.podsumowanie(J, W)
    for k, v in OCZEKIWANE.items():
        if pod[k] != v:
            bledy.append('%s: %r ≠ oczekiwane %r' % (k, pod[k], v))
    g214 = next((z for z in J['zabiegi'] if z['id'] == 'g2-14'), None)
    if not g214 or g214['nazwa'] != 'Masaż kobido' or g214['pozycje'][1:] != [{'lista': 'lista-2', 'nr': 25, 'nazwa': 'Masaż Kobido'}]:
        bledy.append('g2-14: oczekiwane „Masaż kobido” (L1/45) i „Masaż Kobido” (L2/25)')
    # Q4 – udokumentowany wyjątek od brzmienia PDF (jedyny): g2-42 „Mezoterapia”, w PDF „Metaterapia”, dawny slug jako alias
    g242 = next((z for z in J['zabiegi'] if z['id'] == 'g2-42'), None)
    if (set(zm.WYJATKI_PDF) != {'g2-42'} or not g242 or g242['nazwa'] != 'Mezoterapia' or g242['slug'] != 'mezoterapia'
            or g242['pozycje'] != [{'lista': 'lista-2', 'nr': 29, 'nazwa_pdf': 'Metaterapia'}] or g242.get('dawne_slugi') != ['metaterapia']):
        bledy.append('Q4: oczekiwane g2-42 „Mezoterapia” (L2/29, nazwa_pdf „Metaterapia”, alias metaterapia) jako jedyny wyjątek WYJATKI_PDF')
    else:
        info.append('Q4: jedyny wyjątek od brzmienia PDF – g2-42 „Mezoterapia” (w PDF listy nr 2 poz. 29 „Metaterapia”; porównanie z PDF '
                    'przez pozycje[].nazwa_pdf, zabiegi_model.WYJATKI_PDF)')
    # Q5 a – jedyny wyjątek od brzmienia Aneksu: g4-02 (przecinek końca wyliczenia); brzmienie CRM przy wszystkich pozycjach a–h
    ank = zm.ankieta(J)
    if set(zm.WYJATKI_ANEKS) != {'g4-02'} or zm.WYJATKI_ANEKS['g4-02'][0] != 'Toksyna botulinowa,':
        bledy.append('Q5: oczekiwany jedyny wyjątek WYJATKI_ANEKS – g4-02 „Toksyna botulinowa,” (przecinek końca wyliczenia)')
    bez_crm = [a['litera'] for a in ank if a['nazwa_crm'] == a['nazwa']]
    if bez_crm:
        bledy.append('Q5: pozycje a–h bez nazwa_crm (brzmienie do CRM = brzmienie Aneksu): %s – CRM nie zmienił jeszcze ZABIEGI_ANKIETA '
                     '(brief docs/koncepcja/do-crm/2026-12-21-Q5-zabiegi-ankiety-aneks-5.md); po zmianie w CRM zaktualizuj tę kontrolę' % bez_crm)
    else:
        info.append('Q5: pozycje a–h w brzmieniu Aneksu nr 5, do CRM – nazwa_crm (8 pozycji; jedyny wyjątek od brzmienia Aneksu – g4-02 bez '
                    'końcowego przecinka, zabiegi_model.WYJATKI_ANEKS)')
    # Q1 – mapa przywróconych id (lista nr 3) = archiwum „przywrocone”; pozostałe dawne g3 – w archiwum wycofanych
    prz = {w['id']: (w['lista'], w['nr']) for w in W.get('przywrocone', [])}
    if prz != {i: ('lista-3', n) for i, n in PRZYWROCONE.items()}:
        bledy.append('Q1: archiwum „przywrocone” ≠ mapa PRZYWROCONE (%s)' % sorted(set(prz) ^ set(PRZYWROCONE)))
    dawne = {'g3-%02d' % i for i in range(1, 32)}
    if set(PRZYWROCONE) | {w['id'] for w in W['wycofane']} != dawne or set(PRZYWROCONE) & {w['id'] for w in W['wycofane']}:
        bledy.append('Q1: dawne g3-01…g3-31 ≠ przywrócone + wycofane (rozłącznie)')
    nowe = sorted(z['id'] for z in J['zabiegi'] if z['id'].startswith('g3-') and z['id'] not in PRZYWROCONE)
    if nowe != ['g3-%02d' % i for i in range(32, 53)]:
        bledy.append('Q1: nowe id listy nr 3 ≠ g3-32…g3-52: %s' % nowe)
    info.append('Q1: lista nr 3 – %d pozycji; przywrócone id: %d, nowe id: %d (g3-32…g3-52), w archiwum wycofanych: %d'
                % (pod['pozycje']['lista-3'], len(prz), len(nowe), len(W['wycofane'])))

    print('\n'.join('BŁĄD: ' + b for b in bledy) or 'OK')
    print(json.dumps(pod, ensure_ascii=False))
    print('\n'.join('INFO: ' + i for i in info))
    return 1 if bledy else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
