#!/usr/bin/env python3
"""Paczka podglądu na Cloudflare Workers (statyczne pliki + hasło w Workerze).
Wyjście: public/ obok skryptu – pełne dokumenty HTML (z własnym <head>), linki przepięte na makiety.

Strony: makieta-v3.html (jako index.html), strony z listy STRONY (produkty, opieka medyczna, słownik pojęć) i wszystkie
strefa/*.html (logowanie, panel, Dam pracę, szkolenia). PDF-y z design/v3/dokumenty/ – tylko te, do których prowadzą linki
ze stron (od 19.12.2026: 3 listy zabiegów z oc-beauty.html – także lista nr 3, podologia – ok. 290 KB; od 21.12.2026 pusty wzór
ankiety ERGO Hestii – wyłącznie jako cel odnośnika z kart „Wzory dokumentów” w widokach Strefy, 00 Q5 c: strefa/panel.html, od poprawek
po weryfikacji 21.12.2026 także strefa/dam-prace.html i strefa/szkolenia.html – każde konto Strefy; podgląd jest za hasłem, a strony
publiczne pliku nie linkują – asercja niżej); całego katalogu (25 plików, ok. 10,6 MB) nie – limit rozmiaru Workera, patrz README,
„Rozmiar paczki”. --bez-pdf: paczka bez PDF-ów.
Propozycja nowego wyglądu strony głównej (design/v4/index.html) jest w paczce jako v4.html, obok obecnej (index.html = v3); kroje
z design/v4/fonty/ → fonty/, wspólne zdjęcia i podstrony – z v3.
Wybrany kierunek wyglądu (design/kierunki/, 00 D53): kierunki/index.html i kierunki/szyta-na-miare/ z własnymi zdjęciami, krojem
i skryptami; odnośniki do Strefy (../../v3/…) prowadzą do makiet z paczki. Pozostałe kierunki (a/, a-klosze/, b/, c/,
zamiast-flakonow/ i ich zrzuty) zostają tylko w repozytorium: razem paczka przekroczyłaby limit 10 MB po kompresji.
Na końcu raport: złe ścieżki (repozytorium, makieta-v3.html), linki względne do plików, których nie ma w paczce, i strony
z odnośnikiem do pliku ankiety – dokładnie STRONY_Z_WZOREM (inaczej kod 1, także gdy karta zniknie); plik ankiety w paczce to kopia
do publikacji bez pola autora i bez XMP (narzedzia/makiety/pdf_bez_autora.py; sha256 = wpis w snippets/dokumenty-produktowe.json)."""
import hashlib, json, re, shutil, sys, pathlib
REPO = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / 'narzedzia/makiety'))   # python3 -I nie dodaje ścieżek
import pdf_bez_autora
# Q5 c (00): strony Strefy z kartą „Wzory dokumentów” (odnośnik do pliku ankiety; w produkcji – trasa z podpisanym URL, 11 §10.1a)
STRONY_Z_WZOREM = ['strefa/dam-prace.html', 'strefa/panel.html', 'strefa/szkolenia.html']
V3 = REPO / 'docs/koncepcja/design/v3'
V4 = REPO / 'docs/koncepcja/design/v4'
KIERUNKI = REPO / 'docs/koncepcja/design/kierunki'
KIERUNKI_W_PACZCE = ('index.html', 'szyta-na-miare', 'podglad/szyta-na-miare.webp')   # reszta katalogu tylko w repozytorium (D53)
OUT = pathlib.Path(__file__).resolve().parent / 'public'
Z_PDF = '--bez-pdf' not in sys.argv
if OUT.exists(): shutil.rmtree(OUT)
(OUT / 'img').mkdir(parents=True); (OUT / 'strefa').mkdir()
# zdjęcia scen (.webp), logo 320×48, ikony strony i obraz udostępniania (.png, .jpg – raport 15, Z24 i Z25)
for p in (V3 / 'img').iterdir():
    if p.suffix in ('.webp', '.png', '.jpg'): shutil.copy(p, OUT / 'img' / p.name)
shutil.copy(REPO / 'BeautyPolisa_logo_podstawowe_poziome.png', OUT / 'logo.png')
shutil.copy(V3 / 'strefa/strefa.css', OUT / 'strefa/strefa.css')
shutil.copy(V3 / 'strefa/zakladki.js', OUT / 'strefa/zakladki.js')   # „Zakładki w Strefie” – wspólny skrypt panel/dam-prace/szkolenia
shutil.copy(V3 / 'strefa/strefa.js', OUT / 'strefa/strefa.js')       # wspólne wzorce Strefy (raport 16, 3.3) – wszystkie 4 strony
# strony obok index.html; produkty mają produkcyjnie adres /ubezpieczenia/<nazwa> (mapowany na plik podglądu)
PRODUKTY = ['oc-beauty', 'tax-protect', 'utrata-dochodu', 'nnw-dzieci', 'grupowe-ergo', 'opieka-medyczna']
STRONY = PRODUKTY + ['slownik']

def map_products(html, prefix):
    for name in PRODUKTY:
        if (V3 / f'{name}.html').exists():
            html = re.sub(r'href="/ubezpieczenia/%s(#[^"]*)?"' % name, lambda m: f'href="{prefix}{name}.html{m.group(1) or ""}"', html)
    return html

def finish(html, prefix):
    html = html.replace('makieta-v3.html', prefix + 'index.html')
    html = re.sub(r'href="/"', f'href="{prefix}index.html"', html)
    html = map_products(html, prefix)
    # podstrony docelowego serwisu, których jeszcze nie ma – nie wyprowadzają z podglądu
    html = re.sub(r'href="/(?!/)[^"]*"', 'href="#" data-podglad="podstrona w przygotowaniu"', html)
    if '<meta name="robots"' not in html:
        html = html.replace('<title>', '<meta name="robots" content="noindex, nofollow">\n<title>', 1)
    return html

s = (V3 / 'makieta-v3.html').read_text(encoding='utf-8').replace('../../../../BeautyPolisa_logo_podstawowe_poziome.png', 'logo.png')
(OUT / 'index.html').write_text(finish(s, ''), encoding='utf-8')
for name in STRONY:
    f = V3 / f'{name}.html'
    assert f.exists(), f
    s = f.read_text(encoding='utf-8').replace('../../../../BeautyPolisa_logo_podstawowe_poziome.png', 'logo.png')
    (OUT / f'{name}.html').write_text(finish(s, ''), encoding='utf-8')
# v4 (propozycja wyglądu, 26.12.2026): adresy ../v3/… → pliki podglądu; logo i strona główna prowadzą do v4.html, reszta – na podstrony v3
s = (V4 / 'index.html').read_text(encoding='utf-8')
assert 'makieta-v3.html' not in s, 'v4 linkuje makietę v3 – dopisz przepięcie'
s = re.sub(r'href="/"', 'href="v4.html"', s.replace('../v3/', ''))
(OUT / 'v4.html').write_text(finish(s, ''), encoding='utf-8')
(OUT / 'fonty').mkdir()
for p in sorted((V4 / 'fonty').iterdir()): shutil.copy(p, OUT / 'fonty' / p.name)   # .woff2 i teksty licencji OFL
# wybrany kierunek wyglądu (D53): pliki bez zmian, tylko adresy ../../v3/ → pliki podglądu i noindex
for w in KIERUNKI_W_PACZCE: assert (KIERUNKI / w).exists(), w
for p in sorted(x for x in KIERUNKI.rglob('*') if x.is_file()):
    if not any(p.relative_to(KIERUNKI).is_relative_to(w) for w in KIERUNKI_W_PACZCE): continue
    cel = OUT / 'kierunki' / p.relative_to(KIERUNKI)
    cel.parent.mkdir(parents=True, exist_ok=True)
    if p.suffix != '.html': shutil.copy(p, cel); continue
    s = p.read_text(encoding='utf-8').replace('../../v3/makieta-v3.html', '../../index.html').replace('../../v3/', '../../')
    s = s.replace('../v3/makieta-v3.html', '../index.html').replace('../v4/index.html', '../v4.html')
    cel.write_text(finish(s, '../../'), encoding='utf-8')
for f in sorted((V3 / 'strefa').glob('*.html')):
    s = f.read_text(encoding='utf-8').replace('../../../../../BeautyPolisa_logo_podstawowe_poziome.png', '../logo.png')
    s = s.replace('../makieta-v3.html', '../index.html')
    (OUT / 'strefa' / f.name).write_text(finish(s.replace('../index.html', '__IDX__'), '../').replace('__IDX__', '../index.html'), encoding='utf-8')

# linki względne (href/src) z pominięciem kotwic, adresów zewnętrznych i ścieżek bezwzględnych
def wzgledne(p):
    for m in re.finditer(r'(?:src|href)="([^"]+)"', p.read_text(encoding='utf-8')):
        u = m.group(1).split('#')[0].split('?')[0]
        if u and not re.match(r'(?:[a-z]+:|/)', u):
            yield (p.parent / u).resolve()

if Z_PDF:   # tylko PDF-y, do których prowadzą strony
    for p in sorted(OUT.rglob('*.html')):
        for t in wzgledne(p):
            if t.suffix == '.pdf' and not t.exists():
                rel = t.relative_to(OUT.resolve())
                (OUT / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(V3 / rel, OUT / rel)
(OUT / 'robots.txt').write_text('User-agent: *\nDisallow: /\n')
# kierunki/szyta-na-miare leży dwa poziomy niżej, więc ../../ jest tam poprawne – cele sprawdza lista „brak” niżej
bad = [(p.name, m) for p in OUT.rglob('*.html') if p.relative_to(OUT).parts[0] != 'kierunki' for m in re.findall(r'(?:src|href)="([^"]*(?:\.\./\.\./|makieta-v3)[^"]*)"', p.read_text(encoding='utf-8'))]
bad += [('v4.html', m) for m in re.findall(r'[^\s"\'(]*\.\./v3/[^\s"\')]*', (OUT / 'v4.html').read_text(encoding='utf-8'))]
bad += [('v4.html', u) for u in re.findall(r'url\(["\']?([^"\')]+)', (OUT / 'v4.html').read_text(encoding='utf-8'))
        if not re.match(r'(?:data:|#)', u) and not (OUT / u).exists()]
bad += [(str(p.relative_to(OUT)), u) for p in (OUT / 'kierunki').rglob('*.html')
        for u in re.findall(r'url\(["\']?([^"\')]+)|[^\s"\'(]*(\.\./v[34]/[^\s"\')]*)', p.read_text(encoding='utf-8'))
        for u in [''.join(u)] if u.startswith('../v') or (not re.match(r'(?:data:|#|[a-z]+:)', u) and not (p.parent / u).exists())]
# zdjęcia i kroje wskazane w arkuszach i skryptach kierunku (skrypty wczytują foto/… względem strony)
bad += [(str(p.relative_to(OUT)), u) for p in (OUT / 'kierunki').rglob('*') if p.suffix in ('.css', '.js')
        for u in re.findall(r'(?:foto|fonty)/[\w.-]+\.(?:webp|png|jpg|woff2)', p.read_text(encoding='utf-8')) if not (p.parent / u).exists()]
print('złe ścieżki:', bad[:5])
brak = sorted({(str(p.relative_to(OUT)), str(t.relative_to(OUT.resolve()))) for p in OUT.rglob('*.html') for t in wzgledne(p) if not t.exists()})
print('linki do plików spoza paczki (w podglądzie: 404 „Nie ma takiej strony”):', brak)
# Q5 c (21.12.2026): pusty wzór ankiety ERGO Hestii – tylko po zalogowaniu; w paczce wyłącznie jako cel odnośnika ze Strefy
ankieta = sorted({str(p.relative_to(OUT)) for p in OUT.rglob('*.html') for t in wzgledne(p)
                  if t.suffix == '.pdf' and 'ankiet' in t.name.lower()})
print('strony z odnośnikiem do pliku ankiety (Q5 c – tylko karty „Wzory dokumentów” w Strefie):', ankieta)
pliki = sorted(p for p in OUT.rglob('*') if p.is_file())
print(len(pliki), 'plików,', sum(p.stat().st_size for p in pliki), 'B:', [str(p.relative_to(OUT)) for p in pliki])
# lista nie zależy od --bez-pdf (wzgledne() zwraca cele odnośników także bez plików); inna lista – strona spoza Strefy linkuje plik
# albo karta „Wzory dokumentów” zniknęła ze strony Strefy
if ankieta != STRONY_Z_WZOREM:
    sys.exit('BŁĄD Q5 c: strony z odnośnikiem do pliku ankiety %s ≠ %s (strona spoza Strefy albo brak karty wzoru)' % (ankieta, STRONY_Z_WZOREM))
# plik ankiety w paczce: kopia do publikacji (bez imienia i nazwiska w metadanych), sha256 = manifest
wpis = next(d for d in json.loads((REPO / 'docs/koncepcja/snippets/dokumenty-produktowe.json').read_text(encoding='utf-8'))['dokumenty']
            if d['typ'] == 'ankieta')
for f in sorted(OUT.rglob('*ankiet*.pdf')):
    if pdf_bez_autora.bledy_metadanych(f) or hashlib.sha256(f.read_bytes()).hexdigest() != wpis['sha256']:
        sys.exit('BŁĄD Q5 c: %s – nie kopia do publikacji (metadane: %s; sha256 ≠ manifest?)'
                 % (f.relative_to(OUT), pdf_bez_autora.bledy_metadanych(f) or 'bez uwag'))
