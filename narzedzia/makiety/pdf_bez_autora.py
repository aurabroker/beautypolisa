#!/usr/bin/env python3
"""Kopia PDF do publikacji bez danych osobowych w metadanych (00, Q5 c – poprawka po weryfikacji 21.12.2026).

Wzory i listy od ubezpieczyciela mają w metadanych imię i nazwisko osoby, która przygotowała plik (pole Info /Author i XMP
dc:creator). Repozytorium i portal są publiczne, więc plik, który portal wydaje (dziś: pusty wzór ankiety ERGO Hestii
w Strefie Klienta – kubełek client-forms, 11 §10.1a), jest kopią bez tych danych. Nazwiska nie przepisujemy do żadnego pliku,
commita ani raportu – ten skrypt go nie wypisuje.

  python3 -I narzedzia/makiety/pdf_bez_autora.py ŹRÓDŁO CEL     – zapisuje kopię: bez /Author w słowniku Info, bez strumienia XMP
                                                                (/Metadata katalogu) i bez obiektów nieużywanych (stary XMP
                                                                zostałby w pliku jako sierota); nagłówek wersji PDF jak w źródle;
                                                                wypisuje rozmiar, sha256 pliku i sha256 tekstu (pdftotext -raw)
  python3 -I narzedzia/makiety/pdf_bez_autora.py --sprawdz PLIK – kod 1, gdy plik ma /Author albo XMP (pdfinfo, pdfinfo -meta,
                                                                surowe bajty: dc:creator, x:xmpmeta)

Kopia wymaga pypdf (zapis; w środowisku makiet pypdf 6.17.0 – sha256 wyniku zależy od wersji biblioteki, dlatego manifest
snippets/dokumenty-produktowe.json zapisuje sha256 kopii z repozytorium, a zgodność z plikiem źródłowym – sha256 źródła
i sha256 jego tekstu). Treść stron bez zmian: tekst (pdftotext -raw i -layout) i obraz stron (render) identyczne ze źródłem –
skrypt to sprawdza i bez zgodności nie zapisuje kopii. --sprawdz używa tylko poppler-utils (pdfinfo) – jak kontrole:
check_zabiegi_pdf.py (wpis typu „ankieta”), kontrola/strefa/ankieta.js i build.py podglądu.
"""
import hashlib, io, pathlib, re, subprocess, sys


def tekst(sciezka, tryb='-raw'):
    return subprocess.run(['pdftotext', tryb, str(sciezka), '-'], check=True, capture_output=True).stdout


def bledy_metadanych(sciezka):
    """Lista problemów: pole autora w Info, strumień XMP (dc:creator) – pusta, gdy kopia nadaje się do publikacji."""
    e = []
    info = subprocess.run(['pdfinfo', str(sciezka)], capture_output=True, text=True).stdout
    if re.search(r'^Author:', info, re.M):
        e.append('pole Info /Author')
    if re.search(r'^Metadata Stream:\s+yes', info, re.M):
        e.append('strumień XMP (/Metadata)')
    if subprocess.run(['pdfinfo', '-meta', str(sciezka)], capture_output=True, text=True).stdout.strip():
        e.append('XMP w pdfinfo -meta')
    raw = pathlib.Path(sciezka).read_bytes()
    for znak in (b'dc:creator', b'x:xmpmeta', b'/Author'):
        if znak in raw:
            e.append('w bajtach pliku: %s' % znak.decode())
    return e


def kopia(zrodlo, cel):
    import pypdf   # tylko do zapisu kopii
    r = pypdf.PdfReader(str(zrodlo))
    w = pypdf.PdfWriter(clone_from=r)
    w.pdf_header = r.pdf_header
    if '/Metadata' in w._root_object:
        del w._root_object['/Metadata']
    info = w._info.get_object() if w._info is not None else None
    if info is not None and '/Author' in info:
        del info['/Author']
    w.compress_identical_objects(remove_duplicates=False, remove_unreferenced=True)
    buf = io.BytesIO()
    w.write(buf)
    dane = buf.getvalue()
    tmp = pathlib.Path(cel).with_suffix('.tmp.pdf')
    tmp.write_bytes(dane)
    try:
        for tryb in ('-raw', '-layout'):
            if tekst(zrodlo, tryb) != tekst(tmp, tryb):
                sys.exit('BŁĄD: tekst kopii (pdftotext %s) ≠ źródło – kopii nie zapisano' % tryb)
        try:
            import pypdfium2 as pdfium
            obraz = lambda p: [hashlib.sha256(s.render(scale=2).to_pil().tobytes()).hexdigest() for s in pdfium.PdfDocument(str(p))]
            if obraz(zrodlo) != obraz(tmp):
                sys.exit('BŁĄD: obraz stron kopii ≠ źródło – kopii nie zapisano')
        except ImportError:
            print('UWAGA: brak pypdfium2 – obraz stron nie porównany')
        e = bledy_metadanych(tmp)
        if e:
            sys.exit('BŁĄD: kopia nadal ma %s – kopii nie zapisano' % ', '.join(e))
        tmp.replace(cel)
    finally:
        if tmp.exists():
            tmp.unlink()
    print('zapisano %s: %d B, sha256 %s, sha256 tekstu (pdftotext -raw) %s; źródło: %d B, sha256 %s'
          % (cel, len(dane), hashlib.sha256(dane).hexdigest(), hashlib.sha256(tekst(cel)).hexdigest(),
             pathlib.Path(zrodlo).stat().st_size, hashlib.sha256(pathlib.Path(zrodlo).read_bytes()).hexdigest()))


def main(argv):
    if len(argv) == 2 and argv[0] == '--sprawdz':
        e = bledy_metadanych(argv[1])
        print('BŁĄD: %s: %s' % (argv[1], ', '.join(e)) if e else 'OK: %s – bez pola autora i bez XMP' % argv[1])
        return 1 if e else 0
    if len(argv) == 2:
        kopia(pathlib.Path(argv[0]), pathlib.Path(argv[1]))
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
