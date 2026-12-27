#!/usr/bin/env python3
"""Strona główna v4 (rewizja designu, 26.12.2026): składa docs/koncepcja/design/v4/index.html.

Nowa kompozycja (v4/strona.html i części v4/sekcje/*.html) i nowy styl (v4/styl/*.css, w kolejności nazw) – treść ofertowa, kalkulatory, formularz, dane i skrypty są
pobierane z docs/koncepcja/design/v3/makieta-v3.html, czyli z tego samego miejsca, które aktualizują pozostałe generatory.
Dlatego uruchamiaj go jako ostatni, po każdej zmianie v3, taryfy albo plików v4/.

Składki OC, kalkulatory, listy zabiegów, formularz i skrypty nie mają w v4 ręcznych kopii. Zdania opisowe i kwoty, które także w v3 są
wpisane ręcznie, są w sekcjach przepisane. Przy zmianie popraw v3 i sekcję (różnicę wykrywa kontrola/check_v4.py):
  ubezpieczenia.html   Tax Protect 1 532 zł, NNW dla dzieci 40 zł, grupowe 58 zł i 57 zł
  kalkulator.html      dopłata 92 zł i limit 100 000 zł pod klauzulą ochrony prawnej
  na-otwarcie.html     szkolenia w katalogu: 10 000 zł i 1 000 zł
  strefa-klienta.html  karta przykładowa: suma 200 000 zł, składka 882,00 zł
  dla-kogo.html        zdanie o warunkach składek („do 5 osób…, suma gwarancyjna 100 000 zł”); same składki liczy {{kwota:X}}

Dyrektywy w szablonie:
  {{meta}}        title, meta i link (canonical, ikony) z head v3, bez wpisów z HEAD_WLASNE: te v4 ma własne w strona.html
  {{id:X}}        element o id=X z v3 (z zawartością)
  {{blok:X}}      zawartość bloku gen:X z v3                    {{gen:X}}      <span data-gen="X"> z v3
  {{cena:X}}      jak {{gen:X}}, gdy treść to „od … zł”: sama kwota w <b>
  {{klasa:X}}     pierwszy element z klasą X w obrębie main albo footer (z zawartością), gdy element nie ma id
  {{skrypty}}     wszystkie skrypty strony z v3, w kolejności    {{jsonld}}     dane strukturalne z v3
  {{sekcja:X}}    plik v4/sekcje/X.html                          {{styl}}       v4/styl/*.css
  {{kwota:X}}     składka „… zł” dla rodzaju działalności X (oc_taryfa.py: do 5 osób wykonujących zabiegi, najniższa suma)
  {{suma:bez-dzialalnosci}}  suma gwarancyjna „… zł” wariantu OC bez działalności gospodarczej (taryfa)
Adresy względne z v3 (img/…, strefa/…, oc-beauty.html …) generator przepisuje na ../v3/…; w szablonach pisz je tak jak w v3.
Własne pliki v4 (fonty/…) zostają bez zmian. Dyrektywa z literówką albo z nieznaną nazwą zatrzymuje generator (poza komentarzami HTML).
Uruchomienie: python3 -I gen_v4.py [--check | --wyjscie PLIK]
"""
import re, sys
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python3 -I nie dodaje katalogu skryptu
import oc_taryfa as oc  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
V3 = REPO / 'docs/koncepcja/design/v3/makieta-v3.html'
TU = Path(__file__).resolve().parent / 'v4'
CEL = REPO / 'docs/koncepcja/design/v4/index.html'
HEAD_WLASNE = {'theme-color', 'preconnect', 'preload', 'stylesheet'}   # kolor paska przeglądarki, kroje i zdjęcie pierwszego ekranu są w v4 inne
PUSTE = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr', 'path', 'circle', 'rect', 'use', 'line', 'ellipse', 'polyline', 'polygon'}


class Mapa(HTMLParser):
    """Położenia elementów: id -> (początek, początek wnętrza, koniec wnętrza, koniec); tak samo klasy (pierwszy element w main albo footer)."""
    def __init__(self, s):
        super().__init__(convert_charrefs=False)
        self.s = s; self.w = [0]
        for m in re.finditer('\n', s): self.w.append(m.end())
        self.stos = []; self.id = {}; self.gen = {}; self.klasa = {}
        self.feed(s); self.close()

    def poz(self):
        l, k = self.getpos(); return self.w[l - 1] + k

    def klasy(self, a, poz):
        if not any(t[0] in ('main', 'footer') for t in self.stos): return
        for k in (a.get('class') or '').split():   # element zewnętrzny zamyka się po wewnętrznym, więc decyduje początek
            if k not in self.klasa or poz[0] < self.klasa[k][0]: self.klasa[k] = poz

    def handle_starttag(self, tag, attrs):
        a = dict(attrs); p = self.poz(); q = p + len(self.get_starttag_text())
        if tag in PUSTE:
            if a.get('id'): self.id.setdefault(a['id'], (p, q, q, q))
            self.klasy(a, (p, q, q, q))
            return
        self.stos.append((tag, p, q, a))

    def handle_startendtag(self, tag, attrs):
        a = dict(attrs); p = self.poz(); q = p + len(self.get_starttag_text())
        if a.get('id'): self.id.setdefault(a['id'], (p, q, q, q))
        self.klasy(a, (p, q, q, q))

    def handle_endtag(self, tag):
        if tag in PUSTE: return
        for k in range(len(self.stos) - 1, -1, -1):
            if self.stos[k][0] == tag:
                t, p, q, a = self.stos[k]; del self.stos[k:]
                e = self.poz(); f = self.s.index('>', e) + 1
                if a.get('id'): self.id.setdefault(a['id'], (p, q, e, f))
                if a.get('data-gen'): self.gen.setdefault(a['data-gen'], (p, q, e, f))
                self.klasy(a, (p, q, e, f))
                return


def usun_klasy(s):
    """Klasy samej dekoracji v3 (szkło, ramki, wejścia sekcji) nie przechodzą do v4."""
    def f(m):
        k = [x for x in m.group(1).split() if not re.fullmatch(r'glass(--\w+)?|frame|rv-\w+|scene(--[\w-]+)?|btn-ivory|lux-icon--\w+', x)]
        return f' class="{" ".join(k)}"' if k else ''
    return re.sub(r' class="([^"]*)"', f, s)


def oczysc(s):
    s = re.sub(r'<!--(?!\[).*?-->\n?', '', s, flags=re.S)
    s = usun_klasy(s)
    s = re.sub(r'<span aria-hidden="true">(?:&nbsp;)?→</span>', '', s)
    s = re.sub(r'<svg class="lux-icon"[^>]*><use href="#lux-[\w-]+"/></svg>', '', s)
    s = re.sub(r'(?<=\bbeautyrazem\.pl/)(?=polisa\b[^">]*<)', '<wbr>', s)   # długi adres łamie się po ukośniku
    s = re.sub(r'<span (translate="no">(?:ENEL|LUX)\b)', r'<span class="nazwa-sieci" \1', s)   # nazwa sieci pisana wersalikami nie łamie się w środku
    s = re.sub(r'[ \t]+\n', '\n', s)
    return re.sub(r'\n{2,}', '\n', s).strip('\n')


def nierozdzielne(s):
    """„e-mail” i kod pocztowy bez podziału na łączniku: U+2060 po nim. Tylko tekst, bez znaczników (adresy mailto:) i skryptów."""
    czesci = re.split(r'(<script\b.*?</script>|<[^>]*>)', s, flags=re.S)
    for k in range(0, len(czesci), 2):
        czesci[k] = re.sub(r'\b[eE]-(?=mail)|(?<!\d)\d\d-(?=\d{3}(?!\d))', r'\g<0>&#8288;', czesci[k])
    return ''.join(czesci)


def meta(v3):
    """Znaczniki z head v3, w kolejności: title, meta i link. Dzięki temu zmiana tytułu, opisu albo canonical w v3 przechodzi do v4."""
    head = re.sub(r'<!--.*?-->|<(script|style|noscript)\b.*?</\1>', '', v3[:v3.index('</head>')], flags=re.S)
    def wlasny(t):
        return any(w in HEAD_WLASNE for m in re.findall(r'\s(?:name|rel)="([^"]*)"', t) for w in m.split())
    lista = [m[0] for m in re.finditer(r'<title>.*?</title>|<(?:meta|link)\b[^>]*>', head, re.S) if not wlasny(m[0])]
    for wzor in ('<title>', 'name="description"', 'rel="canonical"', 'property="og:title"'):
        assert sum(wzor in t for t in lista) == 1, f'head v3: oczekiwany jeden znacznik {wzor}'
    return '\n'.join(lista)


def niewypelnione(s):
    """Pozostałe dyrektywy, także z literówką („{{gn:…}}”, „{{cena:…}”). Komentarze HTML mogą o dyrektywach pisać."""
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    bez = re.sub(r'<(script|style)\b.*?</\1>', '', s, flags=re.S)   # w CSS i JSON „}}” jest zwykłym zapisem
    return sorted(set(re.findall(r'\{\{[^{}<\n]{0,60}\}{0,2}', s) + re.findall(r'[^{}<>\n]{0,60}\}\}', re.sub(r'\{\{[^{}<\n]*\}{0,2}', '', bez))))


def adresy(s):
    """Adresy względne z v3 → ../v3/…; bez zmian: kotwice, adresy bezwzględne i własne pliki v4 (fonty/)."""
    def nowy(u):
        return u if re.match(r'(?:[a-z]+:|/|#|\.\./|fonty/|data:|$)', u) else '../v3/' + u
    def srcset(w):
        return ', '.join(' '.join([nowy(c.split()[0])] + c.split()[1:]) for c in w.split(','))
    czesci = re.split(r'(<script\b.*?</script>)', s, flags=re.S)
    for k in range(0, len(czesci), 2):
        t = re.sub(r'(\s(?:href|src|action|poster)=")([^"]*)(")', lambda m: m[1] + nowy(m[2]) + m[3], czesci[k])
        t = re.sub(r'(\s(?:srcset|imagesrcset)=")([^"]*)(")', lambda m: m[1] + srcset(m[2]) + m[3], t)
        czesci[k] = re.sub(r'url\((["\']?)([^"\')]+)\1\)', lambda m: f'url({m[1]}{nowy(m[2])}{m[1]})', t)
    for k in range(1, len(czesci), 2):   # adresy podstron w danych (hasła słownika) i w skrypcie kalkulatora
        czesci[k] = re.sub(r'(["\'])((?:slownik|oc-beauty)\.html#)', r'\1../v3/\2', czesci[k])
    return ''.join(czesci)


def kwota(rodzaj):
    """Składka z taryfy programu dla jednego rodzaju działalności: do 5 osób wykonujących zabiegi, najniższa suma gwarancyjna."""
    assert rodzaj in oc.RODZAJE, f'nieznany rodzaj działalności: {rodzaj}'   # oc.kategoria() dałaby kwotę także dla literówki
    n = oc.stawka(oc.kategoria([rodzaj]), min(oc.T['sumy']))
    return oc.zl(n).replace('\u00a0', '&nbsp;')


def suma(wariant):
    """Suma gwarancyjna wariantu OC bez działalności gospodarczej z taryfy programu."""
    assert wariant == 'bez-dzialalnosci', f'nieznany wariant: {wariant}'
    return oc.zl(oc.T['bez_dzialalnosci']['suma']).replace('\u00a0', '&nbsp;')


def zloz():
    v3 = V3.read_text(encoding='utf-8')
    m = Mapa(v3)

    def el(i):
        assert i in m.id, f'brak id w v3: {i}'
        a, _, _, d = m.id[i]; return oczysc(v3[a:d])

    def klasa(k):
        assert k in m.klasa, f'brak klasy w main i footer v3: {k}'
        a, _, _, d = m.klasa[k]; return nierozdzielne(oczysc(v3[a:d]))   # nie w {{id:…}}: tam jest formularz, a tekst zgód zostaje co do znaku

    def blok(n):
        r = re.search(rf'<!-- gen:{re.escape(n)} -->\n?(.*?)<!-- /gen:{re.escape(n)} -->', v3, re.S)
        assert r, f'brak bloku gen:{n} w v3'
        return oczysc(r.group(1))

    def gen(n):
        assert n in m.gen, f'brak data-gen w v3: {n}'
        a, _, _, d = m.gen[n]; return v3[a:d]

    def cena(n):
        t, ile = re.subn(r'>od (\d(?:\d|&nbsp;)*zł)<', r'>od <b>\1</b><', gen(n))
        assert ile == 1, f'gen:{n} nie ma postaci „od … zł”'
        return t

    cialo = v3[v3.index('<body'):]
    bez_kom = re.sub(r'<!--.*?-->', '', cialo, flags=re.S)
    skrypty = [s for s in re.findall(r'<script\b[^>]*>.*?</script>', bez_kom, re.S) if 'id="dzialalnosc-teksty"' not in s]
    jsonld = '\n'.join(re.findall(r'<script type="application/ld\+json">.*?</script>', v3[:v3.index('<body')], re.S))

    s = (TU / 'strona.html').read_text(encoding='utf-8')
    s = re.sub(r'\{\{sekcja:([\w-]+)\}\}', lambda r: (TU / 'sekcje' / f'{r.group(1)}.html').read_text(encoding='utf-8').rstrip('\n'), s)
    s = s.replace('{{styl}}', '\n'.join(f.read_text(encoding='utf-8').rstrip('\n') for f in sorted((TU / 'styl').glob('*.css'))))
    zrodla = {'id': el, 'klasa': klasa, 'blok': blok, 'gen': gen, 'cena': cena, 'kwota': kwota, 'suma': suma}
    s = re.sub(r'\{\{(' + '|'.join(zrodla) + r'):([\w-]+)\}\}', lambda r: zrodla[r.group(1)](r.group(2)), s)
    for d in ('{{meta}}', '{{jsonld}}', '{{skrypty}}'): assert s.count(d) == 1, f'strona.html: {d} ma wystąpić dokładnie raz'
    s = s.replace('{{meta}}', meta(v3))
    # Cały dokument, zanim wejdą skrypty i dane z v3: ich nawiasy to nie dyrektywy.
    zle = niewypelnione(s.replace('{{jsonld}}', '').replace('{{skrypty}}', ''))
    assert not zle, 'niewypełniona dyrektywa: ' + ', '.join(zle)
    s = s.replace('{{skrypty}}', '\n'.join(skrypty)).replace('{{jsonld}}', jsonld)
    return v3, adresy(s) + '\n'


if __name__ == '__main__':
    v3, s = zloz()
    if '--check' in sys.argv:
        ok = CEL.exists() and CEL.read_text(encoding='utf-8') == s
        print('gen_v4: ' + ('aktualne' if ok else 'NIEAKTUALNE – uruchom gen_v4.py')); sys.exit(0 if ok else 1)
    cel = Path(sys.argv[sys.argv.index('--wyjscie') + 1]).resolve() if '--wyjscie' in sys.argv else CEL   # szkic roboczy obok index.html
    cel.parent.mkdir(parents=True, exist_ok=True); cel.write_text(s, encoding='utf-8'); print('zapisano', cel, len(s))
