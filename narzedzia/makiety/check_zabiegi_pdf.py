#!/usr/bin/env python3
"""Listy zabiegów OC (snippets/zabiegi-oc-beauty.json v2) ↔ PDF programu ↔ CRM. Nic nie zapisuje.

  1. walidacja schematu i archiwum wycofanych (zabiegi_model.waliduj);
  2. PDF list nr 1, 2 i 3 z design/v3/dokumenty/oc-beauty (pdftotext -raw): nagłówki („Załącznik nr …”, „Lista zabiegów – …”)
     = listy[].zalacznik/nazwa (nagłówek listy nr 3 ma w PDF łącznik „-” – w JSON półpauza, NAGLOWEK_PDF), pozycje = brzmienie
     pozycji listy w PDF (zabiegi_model.brzmienie_pdf: nazwa_pdf przy udokumentowanym wyjątku WYJATKI_PDF, np. Q4 „Metaterapia”
     → na stronach „Mezoterapia”; inaczej nazwa na liście) co do znaku i numeru; jedyny znak nieliterowy spoza ASCII to półpauza
     U+2013; sha256 PDF = snippets/dokumenty-produktowe.json;
  3. PDF ankiety (brzmienie sprzed Aneksu nr 5): każda z 8 pozycji = pozycja a–h z JSON albo jej dawne brzmienie
     (bez wielkości liter) – raport, które pozycje PDF ma w dawnym brzmieniu;
  4. CRM (crmaura/src/lib/renewals/program.ts jako tekst): ZABIEGI_LISTA_1/2 = brzmienie PDF list (CRM = PDF, także „Metaterapia”),
     ZABIEGI_ANKIETA = a–h (listy nr 3 CRM nie ma – tylko odnośnik do dokumentu),
     ZABIEGI_ANKIETA_DAWNE = dawne_nazwy, ZABIEGI_ANKIETA_PODSTAWA = podstawa, ZABIEGI_LISTY (suma bez powtórzeń,
     bez wielkości liter) = rekordy list nr 1 i 2. Bez repozytorium CRM ta część jest pominięta (z komunikatem);
     --wymagaj-crm zamienia pominięcie w błąd;
  5. liczby z planu (OCZEKIWANE): 49 / 63 / 41 / 8, 20 wspólnych list nr 1 i 2, 141 aktywnych id, 11 wycofanych, 20 przywróconych
     (mapa dawnych pozycji podologicznych → lista nr 3, PRZYWROCONE), 31 aliasów slugów (18 sprzed wersji 2, 12 przywróconych
     pozycji, „metaterapia” – Q4), 10 przyciętych slugów, g2-14 z „Masaż Kobido” na liście nr 2, wyjątek Q4 (g2-42).
     Przy nowym aneksie – zaktualizować razem z danymi.

Uruchom: python3 -I narzedzia/makiety/check_zabiegi_pdf.py [--crm KATALOG] [--wymagaj-crm]   (kod 1 przy błędzie)
"""
import hashlib, json, pathlib, re, sys, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))  # python3 -I nie dodaje katalogu skryptu
import crm_tekst
import zabiegi_model as zm

DOKUMENTY = zm.SN / 'dokumenty-produktowe.json'
# pusty formularz ankiety sprzed Aneksu nr 5 (do 15.11.2026: ankieta-oceny-ryzyka-grupa-4-wa50-003353-24-a.pdf – nazwa
# zmieniona po D43 bez zmiany treści i sha256)
PDF_ANKIETY = 'dokumenty/oc-beauty/ankieta-oceny-ryzyka-wa50-003353-24-a-sprzed-aneksu-5.pdf'
OCZEKIWANE = {
    'pozycje': {'lista-1': 49, 'lista-2': 63, 'lista-3': 41, 'ankieta': 8},
    'wspolne_1_2': 20, 'tylko_lista_1': 29, 'tylko_lista_2': 43, 'tylko_lista_3': 41, 'wspolne_3_z_1_2': 0,
    'aktywne_id': 141, 'wycofane_id': 11, 'przywrocone_id': 20, 'aliasy_slugow': 31,
    'przyciete_slugi': ['g1-34', 'g1-39', 'g2-34', 'g2-36', 'g3-32', 'g3-19', 'g3-17', 'g3-28', 'g3-44', 'g4-01'],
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

    # 3. PDF ankiety (sprzed Aneksu nr 5)
    t = zm.pdf_tekst(zm.V3 / PDF_ANKIETY)
    m = re.search(r'zaznaczenie zabiegów.*?:\n(.*?)\nInny', t, re.S)
    pdf_ank = [s.strip() for s in m.group(1).split('\n') if s.strip()] if m else []
    if len(pdf_ank) != 8:
        bledy.append('PDF ankiety: %d pozycji zamiast 8' % len(pdf_ank))
    dawne_w_pdf = []
    mapa = {}
    for a in zm.ankieta(J):
        mapa[a['nazwa'].lower()] = (a['litera'], False)
        for d in a['dawne_nazwy']:
            mapa[d.lower()] = (a['litera'], True)
    trafione = set()
    for s in pdf_ank:
        if s.lower() not in mapa:
            bledy.append('PDF ankiety: pozycja „%s” bez odpowiednika a–h w JSON' % s)
            continue
        lit, dawna = mapa[s.lower()]
        trafione.add(lit)
        if dawna:
            dawne_w_pdf.append(lit)
    if trafione != set('abcdefgh'):
        bledy.append('PDF ankiety: brak odpowiedników pozycji %s' % sorted(set('abcdefgh') - trafione))
    info.append('PDF ankiety (sprzed Aneksu nr 5): 8 pozycji, w dawnym brzmieniu: %s' % ', '.join(sorted(dawne_w_pdf)))

    # 4. CRM
    crm = crm_tekst.katalog_crm(argv)
    if (crm / crm_tekst.PROGRAM).is_file():
        src = crm_tekst.czytaj(crm)
        porownaj('lista-1 ↔ CRM ZABIEGI_LISTA_1', nazwy_pdf['lista-1'], crm_tekst.ts_lista(src, 'ZABIEGI_LISTA_1'))
        porownaj('lista-2 ↔ CRM ZABIEGI_LISTA_2', nazwy_pdf['lista-2'], crm_tekst.ts_lista(src, 'ZABIEGI_LISTA_2'))
        porownaj('ankieta ↔ CRM ZABIEGI_ANKIETA', nazwy_json['ankieta'], crm_tekst.ts_lista(src, 'ZABIEGI_ANKIETA'))
        dawne = {d: a['nazwa'] for a in zm.ankieta(J) for d in a['dawne_nazwy']}
        porownaj('dawne_nazwy ↔ CRM ZABIEGI_ANKIETA_DAWNE', dawne, crm_tekst.ts_slownik_napisow(src, 'ZABIEGI_ANKIETA_DAWNE'))
        porownaj('podstawa ↔ CRM ZABIEGI_ANKIETA_PODSTAWA', J['podstawa'], crm_tekst.ts_stala(src, 'ZABIEGI_ANKIETA_PODSTAWA'))
        unia = {n.lower() for k in ('ZABIEGI_LISTA_1', 'ZABIEGI_LISTA_2') for n in crm_tekst.ts_lista(src, k)}
        rek = sum(1 for z in J['zabiegi'] if {p['lista'] for p in z['pozycje']} & {'lista-1', 'lista-2'})
        porownaj('rekordy list nr 1 i 2 ↔ CRM ZABIEGI_LISTY (bez powtórzeń)', rek, len(unia))
        info.append('CRM: listy nr 1 i 2, ankieta a–h, dawne brzmienia i podstawa zgodne (%s)' % crm_tekst.PROGRAM)
    elif '--wymagaj-crm' in argv:
        bledy.append('brak repozytorium CRM: %s' % crm)
    else:
        info.append('CRM: pominięto – brak %s (podaj --crm KATALOG albo CRMAURA_DIR)' % (crm / crm_tekst.PROGRAM))

    # 5. Liczby z planu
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
