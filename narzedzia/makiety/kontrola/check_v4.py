#!/usr/bin/env python3
"""Kontrola strony głównej v4 (docs/koncepcja/design/v4/index.html) względem v3 (docs/koncepcja/design/v3/makieta-v3.html).

Nic nie zapisuje. Kod wyjścia: 0 – zgodne, 1 – są błędy. Bez zależności, bez przeglądarki.
  a) gen_v4.py --check: index.html jest aktualny
  b) każde id z body v3 jest w v4 (wyjątki: BEZ_ID), żadne się nie powtarza, a każde odwołanie (#kotwica, for, aria-…) ma swój cel
  c) każdy adres href z v3 jest w v4 (adresy względne po dopisaniu ../v3/)
  d) każde pole formularza (znacznik, id, name, type, value) i każdy atrybut data-… z v3 jest w v4 co najmniej tyle samo razy
  e) tekst: zdania v3 i v4 są takie same i tyle samo razy, poza zamkniętą listą ROZNICE; tak samo opisy dla czytników (alt, aria-label,
     placeholder, title). Kwoty przy zawodach („Dla kogo”) są liczone z taryfy programu. Odstępy i twarde spacje bez znaczenia
  f) każdy plik z href, src, srcset, url() i ze skryptów istnieje, a kotwica w innym pliku ma swoje id
  g) bez style="", obcych krojów i arkuszy; kolory i kroje wpisane wprost tylko w 00-tokeny.css
  h) stempel w pierwszej linii CSS
  i) skrypty i dane v3 (także JSON-LD) są w v4 bez zmian, w tej samej kolejności; różnią się najwyżej dopisanym ../v3/
  j) pary: przy tej samej rzeczy stoją te same wartości co w v3 – ubezpieczenie (nazwa, partner, opis, cena, adresy, data-produkt), zawód (nazwa,
     data-rodzaj, zabiegi, kwota z taryfy), etykieta i kwota (dt/dd), link (tekst, adres, atrybuty), pole i jego etykieta, opcja listy,
     pytanie i odpowiedź, data-gen i treść
  k) head: title, meta, canonical i ikony jak w v3 (różnice: HEAD_ROZNICE, HEAD_WLASNE); każdy dopisany znacznik, np. noindex, jest błędem
  l) poziomy nagłówków jak w v3 (różnice: NAGLOWKI_ROZNICE), jeden h1, bez przeskoku o więcej niż jeden poziom
  m) atrybuty: element z id ma w v4 te same co w v3 (poza class); aria-live, role, rel, required, autocomplete itd. także bez id
  n) obce adresy: linki tylko do DOMENY, a obrazy, arkusze, skrypty i ramki tylko z własnych plików
  o) CSS nie dopisuje treści: content tylko z listy CONTENT
  p) informacja RODO, zgody, informacje o agencie i warunki składek (CHRONIONE) są widoczne: nie chowa ich ani HTML, ani żadna reguła CSS
     dla nich, ich części albo elementu nadrzędnego (display:none, visibility:hidden, opacity:0, font-size:0, clip, przesunięcie poza ekran)

Uruchomienie: python3 -I check_v4.py [--plik PLIK] [--mutacje]
  --plik: podgląd zapisany przez gen_v4.py --wyjscie zamiast index.html (wtedy bez punktu a)
  --mutacje: sprawdza w pamięci, że kontrola wykrywa celowo wstawione błędy
"""
import re, subprocess, sys
from collections import Counter
from functools import lru_cache
from html.parser import HTMLParser
from pathlib import Path

MAKIETY = Path(__file__).resolve().parents[1]
REPO = MAKIETY.parents[1]
V3 = REPO / 'docs/koncepcja/design/v3/makieta-v3.html'
V4 = REPO / 'docs/koncepcja/design/v4/index.html'
STYL = MAKIETY / 'v4/styl'
sys.path.insert(0, str(MAKIETY)); sys.dont_write_bytecode = True
import oc_taryfa   # taryfa programu OC: kwoty przy zawodach

# ---------- dozwolone różnice (KIERUNEK v4: bez nadtytułów, numerów rozdziałów, strzałek i ikon ozdobnych) ----------
BEZ_ID = {   # id z v3, których v4 celowo nie ma: powód
    r'lux-[\w-]+': 'symbole ikon ozdobnych; v4 nie ma ikon przy ubezpieczeniach i zawodach',
}
BEZ_HREF = {r'#lux-[\w-]+': 'odwołania do ikon ozdobnych'}
BEZ_DATA = {('data-tone', 'dark'): 'v3: nagłówek przezroczysty nad ciemną sekcją; w v4 pasek jest zawsze jasny'}
ROZNICE = [   # (powód, zdania z v3, zdania w v4) – lista zamknięta: każda inna różnica jest błędem, a wpis bez różnicy też
    ('nadtytuły sekcji i numery rozdziałów', [
        'OC dla salonów beauty · program z ERGO Hestią', 'I', 'I Dzień w salonie', 'II', 'II Ubezpieczenia', 'III', 'III Składka', 'IV', 'IV Dla kogo', 'V', 'V Jak to działa',
        'VI', 'VI Strefa Klienta', 'Pytania', 'Na otwarcie portalu', 'VII Gdy coś się wydarzy', 'Epilog Na koniec dnia', 'OC dla branży beauty · rozszerzenie'], []),
    ('pierwszy ekran: cena jest częścią zdania, bez rzędu liczb i kropki', [
        'OC gabinetu w programie z ERGO Hestią od 400 zł rocznie.', 'Składka OC gabinetu rocznie', 'od 400 zł', 'Składka w kalkulatorze', 'z taryfy', 'Ubezpieczyciele i partnerzy'], [
        'OC gabinetu w programie z ERGO Hestią od 400 zł rocznie', 'Ubezpieczyciele i partnerzy:']),
    ('dwa wiersze cennika pod ceną OC', [], ['OC gabinetu', 'od 400 zł rocznie', 'Bez działalności gospodarczej', '350 zł rocznie', 'suma gwarancyjna 50 000 zł']),
    ('kropka środkowa i strzałka', ['ENEL-MED · LUX MED', 'Listy zabiegów programu →'], ['ENEL-MED, LUX MED', 'Listy zabiegów programu']),
    ('ozdobny zegar dnia (aria-hidden)', ['rano wieczór'], []),
    ('oba słowa przycisku chwili w HTML, widoczne jest jedno', ['Odsłoń'] * 6, ['Odsłoń Zwiń'] * 6),
    ('„Dla kogo” jak cennik: kwota z taryfy, warunek nad listą', [
        'Kosmetolog Mezoterapia igłowa; Różnorodne peelingi chemiczne Rodzaj: Gabinet kosmetologiczny', 'Fryzjer i barber Koloryzacja i dekoloryzacja włosów; Przedłużanie włosów Rodzaj: Salon fryzjerski',
        'Podolog Pedicure podologiczny (medyczny) całościowy; Ozonoterapia Rodzaj: Gabinet podologiczny', 'Linergistka Makijaż permanentny; Microblading Rodzaj: Gabinet kosmetologiczny',
        'Stylistka paznokci Manicure; Pedicure kosmetyczny Rodzaj: Gabinet kosmetyczny', 'Tatuażysta Tatuaż Rodzaj: Salon tatuażu',
        'Trycholog Kosmetyczny zabieg trychologiczny; Diagnoza skóry głowy i USG włosa Rodzaj: Gabinet kosmetyczny', 'Masażysta Masaż manualny ciała, w tym masaż głowy i twarzy; Masaż kobido Rodzaj: Salon masażu'], [
        'Składka roczna OC gabinetu według taryfy programu: do 5 osób wykonujących zabiegi, suma gwarancyjna 100 000 zł.',
        'Kosmetolog od 650 zł rocznie Mezoterapia igłowa; Różnorodne peelingi chemiczne Rodzaj: Gabinet kosmetologiczny', 'Fryzjer i barber od 400 zł rocznie Koloryzacja i dekoloryzacja włosów; Przedłużanie włosów Rodzaj: Salon fryzjerski',
        'Podolog od 850 zł rocznie Pedicure podologiczny (medyczny) całościowy; Ozonoterapia Rodzaj: Gabinet podologiczny', 'Linergistka od 650 zł rocznie Makijaż permanentny; Microblading Rodzaj: Gabinet kosmetologiczny',
        'Stylistka paznokci od 400 zł rocznie Manicure; Pedicure kosmetyczny Rodzaj: Gabinet kosmetyczny', 'Tatuażysta od 650 zł rocznie Tatuaż Rodzaj: Salon tatuażu',
        'Trycholog od 400 zł rocznie Kosmetyczny zabieg trychologiczny; Diagnoza skóry głowy i USG włosa Rodzaj: Gabinet kosmetyczny', 'Masażysta od 400 zł rocznie Masaż manualny ciała, w tym masaż głowy i twarzy; Masaż kobido Rodzaj: Salon masażu']),
]
OPISY_USUNIETE = set()
HEAD_ROZNICE = {('theme-color', '#F7F3EC'): ('theme-color', '#F5F7FB')}   # kolor paska przeglądarki = grunt strony
HEAD_WLASNE = {'preload'}   # link rel, które v4 ma własne; kroje v4 są w @font-face, więc bez preconnect i arkusza Google
NAGLOWKI_ROZNICE = {   # w v3 h4 stoi zaraz pod h2; w v4 bez przeskoku
    'h3 „Dam pracę”': 'h4 „Dam pracę”', 'h3 „Szukam pracy”': 'h4 „Szukam pracy”', 'h3 Szkolenia w katalogu': 'h4 Szkolenia w katalogu',
}
PARTNER_ROZNICE = {'opieka-medyczna': ('ENEL-MED · LUX MED', 'ENEL-MED, LUX MED')}   # bez kropki środkowej
LINKI_ROZNICE = {'Listy zabiegów programu →': 'Listy zabiegów programu'}   # bez strzałki
DLDD_USUNIETE = {'Składka OC gabinetu rocznie', 'Składka w kalkulatorze'}   # rząd liczb z pierwszego ekranu v3
DOPISANE_ATRYBUTY = {('div', 'role', 'group')}   # lista zawodów z nazwą i warunkiem (aria-describedby)
DOMENY = {'beautyrazem.pl', 'bit.ly', 'www.auraexpert.pl', 'rpu.knf.gov.pl', 'www.rf.gov.pl'}   # dokąd mogą prowadzić linki
CONTENT = {'""', "''", 'none', 'normal', '", "', '"Teraz"', '"Teraz" / ""'}   # kształty, przecinek między partnerami, oznaczenie kroku
CHRONIONE = {   # klasa albo #id: co to jest
    'lead-notice': 'informacja RODO', 'consent': 'zgoda', 'legal': 'informacje o agencie', '#pro-warunek': 'warunki składek przy zawodach',
}
UKRYTE_CELOWO = {   # (selektor, warunek): powód
    ('.kontakt .lead-form', '@media print'): 'wydruk bez formularza',
    ('body:has(.klauzula[open]) :is(.skip, .hero-plakat, main > :not(#kalkulator), .site-footer, #kalkulator .container > :not(.klauzula))', '@media print'): 'wydruk samej klauzuli przy otwartym oknie',
}

PUSTE = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
BLOKI = {'a', 'address', 'article', 'aside', 'blockquote', 'body', 'button', 'caption', 'dd', 'details', 'dialog', 'div', 'dl', 'dt', 'fieldset', 'figcaption', 'figure', 'footer', 'form', 'h1', 'h2',
         'h3', 'h4', 'h5', 'h6', 'header', 'hr', 'label', 'legend', 'li', 'main', 'nav', 'noscript', 'ol', 'option', 'p', 'section', 'select', 'summary', 'table', 'tbody', 'td', 'tfoot', 'th', 'thead', 'tr', 'ul', 'br'}
POLA = {'input', 'select', 'option', 'textarea', 'button'}
OPISY = ('alt', 'aria-label', 'placeholder', 'title')
ODWOLANIA = ('for', 'aria-labelledby', 'aria-describedby', 'aria-controls', 'aria-errormessage', 'aria-owns', 'list', 'form')
NAZWY_BARW = r'white|black|red|green|blue|navy|grey|gray|silver|gold|beige|pink|purple|orange|yellow|brown|ivory|crimson|teal|snow|linen|tan'


def lista_roznic():
    l3, l4 = Counter(), Counter()
    for _, stare, nowe in ROZNICE:
        l3.update(scal(x) for x in stare); l4.update(scal(x) for x in nowe)
    return l3, l4


def scal(s):
    """Tekst do porównań: bez odstępów, twardych spacji i znaków zerowej szerokości."""
    return re.sub(r'[\s\u00a0\u2009\u200b\u2060\u00ad]+', '', s)


class Strona(HTMLParser):
    """Znaczniki z atrybutami i bloki tekstu body (skrypty, style i svg pominięte)."""
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.elementy = []; self.bloki = []; self.teraz = []; self.pomin = 0; self.linki = []; self.link = None
        self.feed(re.sub(r'<!--.*?-->', '', html, flags=re.S)); self.close(); self.koniec_bloku()

    def koniec_bloku(self):
        t = scal(''.join(self.teraz)); self.teraz = []
        if t: self.bloki.append(t)

    def handle_starttag(self, tag, attrs):
        self.elementy.append((tag, dict(attrs)))
        if tag in ('script', 'style', 'svg'): self.pomin += 1
        if tag in BLOKI: self.koniec_bloku()
        if tag == 'a': self.link = [dict(attrs), '']

    def handle_startendtag(self, tag, attrs):
        self.elementy.append((tag, dict(attrs)))

    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'svg'): self.pomin = max(0, self.pomin - 1)
        if tag in BLOKI: self.koniec_bloku()
        if tag == 'a' and self.link: self.linki.append((self.link[0], scal(self.link[1]))); self.link = None

    def handle_data(self, d):
        if self.pomin: return
        self.teraz.append(d)
        if self.link: self.link[1] += d


class Wezel:
    __slots__ = ('tag', 'a', 'rodzic', 'dzieci')

    def __init__(self, tag, a=(), rodzic=None):
        self.tag = tag; self.a = dict(a); self.rodzic = rodzic; self.dzieci = []

    @property
    def klasy(self): return (self.a.get('class') or '').split()

    def nad(self):
        w = self.rodzic
        while w: yield w; w = w.rodzic

    def pod(self):
        for d in self.dzieci:
            if isinstance(d, Wezel): yield d; yield from d.pod()

    def rodzenstwo(self): return [d for d in self.rodzic.dzieci if isinstance(d, Wezel)] if self.rodzic else [self]

    def wszystkie(self, *co):
        """Elementy o znaczniku „a” albo klasie „.pro”, w kolejności dokumentu."""
        return [w for w in self.pod() if any(c[1:] in w.klasy if c[0] == '.' else c == w.tag for c in co)]

    def tekst(self, bez=lambda w: False):
        return ''.join(d if isinstance(d, str) else '' if d.tag in ('script', 'style', 'svg') or bez(d) else d.tekst(bez) for d in self.dzieci)


class Drzewo(HTMLParser):
    """Cały dokument jako drzewo: do porównań „co przy czym stoi” i do sprawdzania selektorów CSS."""
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.korzen = self.teraz = Wezel('#dokument')
        self.feed(re.sub(r'<!--.*?-->', '', html, flags=re.S)); self.close()
        self.wezly = list(self.korzen.pod()); self.klasy = {k for w in self.wezly for k in w.klasy}

    def handle_starttag(self, tag, attrs):
        w = Wezel(tag, attrs, self.teraz); self.teraz.dzieci.append(w)
        if tag not in PUSTE and tag not in ('path', 'circle', 'rect', 'use', 'line', 'ellipse', 'polyline', 'polygon'): self.teraz = w

    def handle_startendtag(self, tag, attrs): self.teraz.dzieci.append(Wezel(tag, attrs, self.teraz))

    def handle_endtag(self, tag):
        w = self.teraz
        while w.rodzic and w.tag != tag: w = w.rodzic
        if w.rodzic: self.teraz = w.rodzic

    def handle_data(self, d): self.teraz.dzieci.append(d)


drzewo = lru_cache(maxsize=4)(Drzewo)      # v3 jest przy każdej mutacji to samo
strona = lru_cache(maxsize=4)(Strona)


def body(html):
    return html[html.index('<body'):]


def adres(u):
    """Adres z v3 widziany z katalogu v4 (ta sama zasada co w gen_v4.py)."""
    return u if re.match(r'(?:[a-z]+:|/|#|\.\./|fonty/|data:|$)', u) else '../v3/' + u


def zdania(blok):
    return [z for z in re.split(r'(?<=[.!?])(?=[A-ZĄĆĘŁŃÓŚŹŻ„(\[])', blok) if z]


def pasuje(wzory, x):
    return any(re.fullmatch(w, x) for w in wzory)


def porownaj(v3, v4):
    """Punkty b–e: lista błędów."""
    b = []
    a, c = strona(body(v3)), strona(body(v4))

    # b) identyfikatory
    id3 = Counter(x['id'] for _, x in a.elementy if x.get('id')); id4 = Counter(x['id'] for _, x in c.elementy if x.get('id'))
    b += [f'b) brak id z v3: {i}' for i in id3 if i not in id4 and not pasuje(BEZ_ID, i)]
    b += [f'b) id powtórzone w v4: {i} ({n} razy)' for i, n in id4.items() if n > 1]
    for tag, x in c.elementy:
        for k in ODWOLANIA:
            for i in (x.get(k) or '').split():
                if i not in id4: b.append(f'b) <{tag}> {k}="{i}" wskazuje nieistniejące id')
        h = x.get('href') or ''
        if h.startswith('#') and len(h) > 1 and h[1:] not in id4: b.append(f'b) <{tag}> href="{h}" wskazuje nieistniejące id')

    # c) adresy
    h3 = Counter(adres(x['href']) for _, x in a.elementy if x.get('href')); h4 = Counter(x['href'] for _, x in c.elementy if x.get('href'))
    for h, n in h3.items():
        if h4[h] < 1 and not pasuje(BEZ_HREF, h): b.append(f'c) brak adresu z v3: {h} (w v3 {n} razy)')

    # d) pola i atrybuty data-
    pole = lambda t, x: (t, x.get('id'), x.get('name'), x.get('type'), x.get('value'), 'disabled' in x, 'hidden' in x)
    p3 = Counter(pole(t, x) for t, x in a.elementy if t in POLA); p4 = Counter(pole(t, x) for t, x in c.elementy if t in POLA)
    b += [f'd) brak pola z v3: <{p[0]}> id={p[1]} name={p[2]} type={p[3]} value={p[4]} (v3 {n}, v4 {p4[p]})' for p, n in p3.items() if p4[p] < n]
    dane = lambda s: Counter((k, v) for _, x in s.elementy for k, v in x.items() if k.startswith('data-'))
    d3, d4 = dane(a), dane(c)
    b += [f'd) {k}="{v}": w v3 {n} razy, w v4 {d4[(k, v)]}' for (k, v), n in d3.items() if d4[(k, v)] < n and (k, v) not in BEZ_DATA]

    # e) tekst: różnice zdań v3 → v4 muszą być dokładnie takie, jak na liście ROZNICE
    z3 = Counter(z for x in a.bloki for z in zdania(x)); z4 = Counter(z for x in c.bloki for z in zdania(x))
    lista3, lista4 = lista_roznic()
    for nazwa, jest, lista in (('brak tekstu z v3', z3 - z4, lista3), ('tekst, którego nie ma w v3', z4 - z3, lista4)):
        b += [f'e) {nazwa} ({n} razy): {z[:160]}' for z, n in (jest - lista).items()]
        b += [f'e) lista ROZNICE nieaktualna, zdanie bez różnicy: {z[:160]}' for z in (lista - jest)]
    for x, t in c.linki:   # kwoty przy zawodach wprost z taryfy programu
        if 'pro' in (x.get('class') or '').split():
            ma = scal(f"od {oc_taryfa.zl(oc_taryfa.stawka(oc_taryfa.kategoria([x['data-rodzaj']]), min(oc_taryfa.T['sumy'])))} rocznie")
            if t.count(ma) != 1 or len(re.findall(r'zł', t)) != 1: b.append(f'e) kwota przy zawodzie inna niż w taryfie ({ma}): {t[:80]}')
    o3 = Counter((k, scal(x[k])) for _, x in a.elementy for k in OPISY if x.get(k)); o4 = Counter((k, scal(x[k])) for _, x in c.elementy for k in OPISY if x.get(k))
    b += [f'e) brak opisu z v3: {k}="{v}" (v3 {n}, v4 {o4[(k, v)]})' for (k, v), n in o3.items() if o4[(k, v)] < n and (k, v) not in OPISY_USUNIETE]
    b += [f'e) opis, którego nie ma w v3: {k}="{v}"' for (k, v) in o4 if (k, v) not in o3]
    return b


def pliki(v4):
    """Punkt f: pliki na dysku i kotwice w innych plikach."""
    b = []; s = Strona(v4); adresy = set()
    for _, x in s.elementy:
        adresy |= {x[k] for k in ('href', 'src', 'poster', 'action') if x.get(k)}
        for k in ('srcset', 'imagesrcset'): adresy |= {p.split()[0] for p in (x.get(k) or '').split(',') if p.strip()}
    adresy |= {m[1] for m in re.finditer(r'url\(["\']?([^"\')]+)', v4)}
    adresy |= {m[1] for t in re.findall(r'<script\b[^>]*>(.*?)</script>', v4, re.S) for m in re.finditer(r'["\']([\w./-]+\.html#[\w-]+)["\']', t)}
    tresc = {}
    for u in sorted(adresy):
        if re.match(r'(?:[a-z]+:|//|#|/)', u): continue
        plik, _, kotwica = u.partition('#'); p = (V4.parent / plik.partition('?')[0]).resolve()
        if not p.is_file(): b.append(f'f) nie ma pliku: {u}'); continue
        if kotwica and p.suffix == '.html':
            if p not in tresc: tresc[p] = set(re.findall(r'\sid="([^"]+)"', p.read_text(encoding='utf-8')))
            if kotwica not in tresc[p]: b.append(f'f) w {plik} nie ma kotwicy #{kotwica}')
    return b


def skrypty(v3, v4):
    """Punkt i."""
    lista = lambda s: [x.strip().replace('../v3/', '') for x in re.findall(r'<script\b[^>]*>(.*?)</script>', re.sub(r'<!--.*?-->', '', s, flags=re.S), re.S)]
    a, b = lista(v3), lista(v4)
    if len(a) != len(b): return [f'i) liczba skryptów: v3 {len(a)}, v4 {len(b)}']
    return [f'i) skrypt nr {n} różni się od v3: {x[:60]!r}' for n, (x, y) in enumerate(zip(a, b), 1) if x != y]


def styl(arkusze, v4):
    """Punkty g i h."""
    b = []
    if re.search(r'<[^>]+\sstyle\s*=', re.sub(r'<(script|style)\b.*?</\1>|<!--.*?-->', '', v4, flags=re.S)): b.append('g) atrybut style="" w HTML')
    for w in ('fonts.googleapis', 'fonts.gstatic'):
        if w in v4: b.append(f'g) obcy adres: {w}')
    b += [f'g) obcy arkusz albo skrypt: {u}' for u in re.findall(r'<(?:script|link rel="stylesheet")[^>]*(?:src|href)="(https?:[^"]+)"', v4)]
    if '@import' in ''.join(arkusze.values()): b.append('g) @import w stylach')
    for nazwa, css in arkusze.items():
        if nazwa == '00-tokeny.css': continue
        css = re.sub(r'/\*.*?\*/', lambda m: '\n' * m[0].count('\n'), css, flags=re.S)
        for nr, w in enumerate(css.split('\n'), 1):
            for m in re.finditer(r'(?<![\w-])([\w-]+)\s*:\s*([^;{}]+)(?=[;}])', w):
                cecha, wart = m[1], m[2]; gdzie = f'{nazwa}:{nr}'
                x = re.search(r'#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?|oklch|oklab|lab|lch|hwb|color)\((?!from var\()', wart)
                if x: b.append(f'g) kolor wpisany wprost: {gdzie}: {cecha}: {wart.strip()[:80]}')
                if re.search(r'color|background|border|outline|shadow|fill|stroke', cecha) and re.search(rf'(?<![\w-])(?:{NAZWY_BARW})(?![\w-])', wart): b.append(f'g) nazwa koloru: {gdzie}: {cecha}: {wart.strip()[:80]}')
                if cecha == 'font-family' and not re.fullmatch(r'var\(--font-[\w-]+\)|inherit', wart.strip()): b.append(f'g) krój wpisany wprost: {gdzie}: {wart.strip()[:80]}')
                if cecha == 'font' and not re.search(r'var\(--font-[\w-]+\)$|^inherit$', wart.strip()): b.append(f'g) krój wpisany wprost: {gdzie}: {wart.strip()[:80]}')
                if cecha == 'transition' and re.match(r'all\b', wart): b.append(f'g) transition: all: {gdzie}')
    pierwszy = re.search(r'<style>\s*([^\n]*)', v4)
    for opis, linia in (('00-tokeny.css', next(iter(arkusze.values())).split('\n')[0]), ('index.html', pierwszy[1] if pierwszy else '')):
        if not re.match(r'/\* Hallmark · .*\*/$', linia): b.append(f'h) brak stempla w pierwszej linii CSS: {opis}')
    return b


def roznica(punkt, a, c, przed='', po=''):
    """Różnica dwóch multizbiorów opisana zdaniami; elementy to krotki albo teksty."""
    pokaz = lambda x: (' | '.join(str(y) for y in x if y not in (None, '', ())) if isinstance(x, tuple) else str(x))[:230]
    return [f'{punkt}) {przed} jest w v3, nie ma w v4: {pokaz(x)}' for x in (a - c)] + [f'{punkt}) {po or przed} jest w v4, nie ma w v3: {pokaz(x)}' for x in (c - a)]


def link(w):
    """Link jako całość: tekst, adres i atrybuty, które decydują o tym, co zrobi."""
    return (scal(w.tekst()), adres(w.a.get('href') or ''), *(w.a.get(k) for k in ('target', 'rel', 'data-produkt', 'data-calc', 'data-termin')))


def pary_dl(d):
    """[(dt, dd, dd…)] ze wszystkich list dl, w kolejności dokumentu."""
    wynik = []
    for dl in d.korzen.wszystkie('dl'):
        for w in dl.wszystkie('dt', 'dd'):
            if w.tag == 'dt': wynik.append((scal(w.tekst()),))
            elif wynik: wynik[-1] += (scal(w.tekst()),)
    return wynik


def pary(v3, v4):
    """Punkt j: porównanie na strukturze. Zbiór tekstów i adresów może się zgadzać, a mimo to cena stać przy innym ubezpieczeniu."""
    b = []; a, c = drzewo(v3), drzewo(v4)

    def ubezpieczenia(d):
        r = {}
        for w in d.korzen.wszystkie('.product'):
            pierwszy = lambda *co: next(iter(w.wszystkie(*co)), Wezel('brak'))
            opis = w.wszystkie('.product-opis') or [x for x in w.wszystkie('p') if not x.klasy]
            r[w.a.get('id')] = {
                'nazwa': (scal(pierwszy('.product-link').tekst()), adres(pierwszy('.product-link').a.get('href') or '')), 'partner': scal(pierwszy('.tag').tekst()),
                'opis': ''.join(scal(x.tekst()) for x in opis), 'cena': ''.join(scal(x.tekst()) for x in w.wszystkie('.product-price', '.product-druga')),
                'akcje': [link(y) for x in w.wszystkie('.product-actions') for y in x.wszystkie('a')]}
        return r
    u3, u4 = ubezpieczenia(a), ubezpieczenia(c)
    if list(u3) != list(u4): b.append(f'j) ubezpieczenia: v3 {list(u3)}, v4 {list(u4)}')
    for i in u3.keys() & u4.keys():
        for pole, x in u3[i].items():
            y = u4[i][pole]
            if pole == 'partner' and i in PARTNER_ROZNICE and (x, y) == tuple(map(scal, PARTNER_ROZNICE[i])): continue
            if x != y: b.append(f'j) ubezpieczenie {i}, {pole}: v3 {x}, v4 {y}')
        for w in u4[i]['akcje']:
            if w[4] not in (None, i): b.append(f'j) ubezpieczenie {i}: przycisk ma data-produkt="{w[4]}"')

    def zawody(d):
        return [(scal(''.join(x.tekst() for x in w.wszystkie('strong'))), w.a.get('data-rodzaj'), w.a.get('href'), scal(''.join(x.tekst() for x in w.wszystkie('small'))),
                 scal(''.join(x.tekst() for x in w.wszystkie('.pro-zabiegi') or [y for y in w.wszystkie('span') if not y.klasy])),
                 [scal(x.tekst()) for x in w.wszystkie('.cennik-cena')]) for w in d.korzen.wszystkie('.pro')]
    z3, z4 = zawody(a), zawody(c)
    if len(z3) != len(z4): b.append(f'j) liczba zawodów: v3 {len(z3)}, v4 {len(z4)}')
    for x, y in zip(z3, z4):
        if x[:5] != y[:5]: b.append(f'j) zawód: v3 {" | ".join(x[:5])}, v4 {" | ".join(map(str, y[:5]))}')
        ma = [scal(f"od {oc_taryfa.zl(oc_taryfa.stawka(oc_taryfa.kategoria([x[1]]), min(oc_taryfa.T['sumy'])))} rocznie")]   # rodzaj z v3, nie z v4
        if y[5] != ma: b.append(f'j) zawód {x[0]}: kwota {y[5]}, z taryfy {ma}')

    # etykieta i kwota; wiersze pod ceną OC mają tylko v4, więc są liczone z taryfy
    bd = oc_taryfa.T['bez_dzialalnosci']; tg = oc_taryfa.DATA_GEN
    wiersze = [('OC gabinetu', tg['oc-gabinet-od'] + ' rocznie'), ('Bez działalności gospodarczej', oc_taryfa.zl(bd['skladka']) + ' rocznie', 'suma gwarancyjna ' + oc_taryfa.zl(bd['suma']))]
    d3 = Counter(x for x in pary_dl(a) if x[0] not in set(map(scal, DLDD_USUNIETE))) + Counter(tuple(map(scal, x)) for x in wiersze)
    b += roznica('j', d3, Counter(pary_dl(c)), 'para etykieta–kwota')

    # linki: tekst, adres i atrybuty razem (zawody mają w v4 dopisaną kwotę i są sprawdzone wyżej)
    bez_strzalki = {scal(x): scal(y) for x, y in LINKI_ROZNICE.items()}
    linki = lambda d: Counter((bez_strzalki.get(x[0], x[0]), *x[1:]) for x in (link(w) for w in d.korzen.wszystkie('a') if 'pro' not in w.klasy))
    l3, l4 = linki(a), linki(c); lista = lambda l: {x: 1 for x in l}   # ile razy link się powtarza, pilnuje punkt e
    b += roznica('j', Counter(lista(l3)), Counter(lista(l4)), 'link')

    etykiety = lambda d: Counter((w.a.get('for'), scal(w.tekst())) for w in d.korzen.wszystkie('label') if w.a.get('for'))
    b += roznica('j', etykiety(a), etykiety(c), 'pole i etykieta')
    opcje = lambda d: Counter((s.a.get('id'), n, o.a.get('value'), scal(o.tekst())) for s in d.korzen.wszystkie('select') for n, o in enumerate(s.wszystkie('option')))
    b += roznica('j', opcje(a), opcje(c), 'opcja listy')
    dane = lambda d: {(w.a['data-gen'], scal(w.tekst())) for w in d.wezly if w.a.get('data-gen')}
    b += [f'j) data-gen="{k}" ma w v4 treść spoza v3: {t[:120]}' for k, t in dane(c) - dane(a)]

    def rozwijane(d):   # pytanie i odpowiedź, godzina i ubezpieczenie
        r = Counter()
        for w in d.korzen.wszystkie('details'):
            if 'menu' in w.klasy: continue
            s = next(iter(w.wszystkie('summary')), Wezel('brak'))
            ozdoba = lambda x: x.a.get('aria-hidden') == 'true' or x is s
            r[(scal(s.tekst(ozdoba)), scal(w.tekst(ozdoba)), tuple(adres(x.a.get('href') or '') for x in w.wszystkie('a')))] += 1
        return r
    return b + [x[:400] for x in roznica('j', rozwijane(a), rozwijane(c), 'rozwijany opis')]


def head(v3, v4):
    """Punkt k. Znaczniki meta są szukane w całym dokumencie: Google czyta robots także z body."""
    b = []; a, c = drzewo(v3), drzewo(v4)
    def znaczniki(d):
        r = Counter()
        for w in d.korzen.wszystkie('title', 'meta', 'link', 'base'):
            if w.tag == 'title':
                if any(x.tag == 'svg' for x in w.nad()): continue
                r[('title', scal(w.tekst()))] += 1
            elif w.tag == 'meta': r[(w.a.get('name') or w.a.get('property') or w.a.get('http-equiv') or 'charset', w.a.get('content') or w.a.get('charset'))] += 1
            else: r[(w.a.get('rel') or w.tag, adres(w.a.get('href') or ''), w.a.get('sizes'), w.a.get('type'), w.a.get('hreflang'))] += 1
        return r
    z3 = Counter({HEAD_ROZNICE.get(k, k): n for k, n in znaczniki(a).items() if k[0] not in ('preconnect', 'stylesheet', 'preload')})
    z4 = Counter({k: n for k, n in znaczniki(c).items() if k[0] not in HEAD_WLASNE})
    b += roznica('k', z3, z4, 'znacznik head')
    for w in ('html', 'body'):
        x, y = ({k: v for k, v in d.korzen.wszystkie(w)[0].a.items() if k != 'class'} for d in (a, c))
        if x != y: b.append(f'k) atrybuty <{w}>: v3 {x}, v4 {y}')
    if '<meta charset="utf-8">' not in v4[:1024]: b.append('k) brak <meta charset="utf-8"> w pierwszych 1024 znakach')
    return b


def naglowki(v3, v4):
    """Punkt l."""
    b = []
    lista = lambda d: [(w.tag, scal(w.tekst())) for w in d.korzen.wszystkie('h1', 'h2', 'h3', 'h4', 'h5', 'h6')]
    n3, n4 = lista(drzewo(v3)), lista(drzewo(v4)); inaczej = {scal(v): scal(k) for k, v in NAGLOWKI_ROZNICE.items()}
    b += roznica('l', Counter(inaczej.get(''.join(x), ''.join(x)) for x in n3), Counter(''.join(x) for x in n4), 'nagłówek')
    if sum(t == 'h1' for t, _ in n4) != 1: b.append('l) strona ma mieć jeden h1')
    b += [f'l) przeskok z {x[0]} na {y[0]}: {y[1][:80]}' for x, y in zip(n4, n4[1:]) if int(y[0][1]) > int(x[0][1]) + 1]
    return b


def atrybuty(v3, v4):
    """Punkt m."""
    b = []; a, c = drzewo(v3), drzewo(v4)
    id3, id4 = ({w.a['id']: w for w in d.wezly if w.a.get('id')} for d in (a, c))
    wartosc = lambda w, k: 'brak' if k not in w.a else adres(w.a[k]) if k in ('href', 'src') and w.a[k] else w.a[k] or 'jest'
    for i, w in id3.items():
        if i not in id4: continue   # punkt b
        y = id4[i]
        if w.tag != y.tag: b.append(f'm) #{i}: v3 <{w.tag}>, v4 <{y.tag}>')
        b += [f'm) #{i} {k}: v3 {wartosc(w, k)}, v4 {wartosc(y, k)}' for k in sorted({*w.a, *y.a} - {'class'}) if wartosc(w, k) != wartosc(y, k)]
    WAZNE = {'aria-live', 'aria-atomic', 'role', 'rel', 'target', 'required', 'autocomplete', 'inputmode', 'autocapitalize', 'spellcheck', 'minlength', 'maxlength', 'pattern', 'novalidate',
             'aria-required', 'aria-invalid', 'aria-expanded', 'aria-haspopup', 'aria-current', 'scope', 'lang', 'tabindex', 'hidden', 'inert', 'disabled', 'checked', 'autofocus', 'method'}
    licz = lambda d, tez=(): Counter((w.tag, k, v) for w in d.wezly if w.tag != 'link' for k, v in w.a.items() if k in WAZNE or k in tez)   # link: punkt k
    b += [f'm) <{t} {k}="{v}">: v3 {licz(a)[(t, k, v)]} razy, v4 {licz(c)[(t, k, v)]}' for t, k, v in licz(a) - licz(c)]
    # dopisane atrybuty mogą coś ukryć albo wyłączyć, więc też są błędem
    b += [f'm) atrybut, którego nie ma w v3: <{t} {k}="{v}">' for t, k, v in licz(c, ('aria-hidden',)) - licz(a, ('aria-hidden',)) if (t, k, v) not in DOPISANE_ATRYBUTY]
    b += [f'm) <{w.tag} {k}>: skrypt w atrybucie' for w in c.wezly for k in w.a if k.startswith('on')]
    return b


def domeny(v4, arkusze):
    """Punkt n."""
    b = []
    obcy = lambda u: re.match(r'(?:[a-z][a-z+.-]*:|//)', u.strip(), re.I) and not re.match(r'data:image/', u)
    for w in drzewo(v4).wezly:
        if any(x.tag == 'head' for x in w.nad()) and w.tag == 'link' and w.a.get('rel') in ('canonical', 'icon', 'apple-touch-icon'): continue   # punkt k
        if w.tag in ('a', 'area'):
            u = w.a.get('href') or ''; m = re.match(r'https://([^/?#]+)', u)
            if obcy(u) and not u.startswith(('mailto:', 'tel:')) and not (m and m[1] in DOMENY): b.append(f'n) link do adresu spoza listy DOMENY: {u}')
            continue
        for k in ('src', 'href', 'poster', 'action', 'formaction', 'data', 'srcset', 'imagesrcset', 'xlink:href'):
            for u in re.split(r',\s+', w.a.get(k) or '') if 'srcset' in k else [w.a.get(k) or '']:
                if obcy(u): b.append(f'n) <{w.tag} {k}> z obcej domeny: {u}')
    for nazwa, css in [*arkusze.items(), ('index.html', ''.join(re.findall(r'<style>(.*?)</style>', v4, re.S)))]:
        b += [f'n) obcy adres w CSS: {nazwa}: {u}' for u in re.findall(r'(?:url\(|@import)\s*["\']?([^"\')\s;]+)', css) if obcy(u)]
    return b


# ---------- CSS: reguły i selektory (punkty o i p) ----------
@lru_cache(maxsize=64)
def reguly(css):
    """([(selektor, [(cecha, wartość)], warunek @media itd., numer wiersza)], {nazwa @keyframes: treść})"""
    css = re.sub(r'/\*.*?\*/', lambda m: '\n' * m[0].count('\n'), css, flags=re.S)
    wynik, klatki, stos, bufor, wiersz = [], {}, [], '', 1
    for m in re.finditer(r'"[^"\n]*"|\'[^\'\n]*\'|url\([^)"\']*\)|[{};]|[^{};"\'u]+|u', css):
        t = m[0]
        if t == '{':
            sel = ' '.join(bufor.split()); nr = wiersz - bufor[len(bufor) - len(bufor.lstrip()):].count('\n')
            stos.append([sel, [], nr]); bufor = ''
        elif t in ';}':
            if ':' in bufor and stos: k, w = bufor.split(':', 1); stos[-1][1].append((k.strip().lower(), ' '.join(w.replace('!important', '').split())))
            bufor = ''
            if t == '}' and stos:
                sel, dekl, nr = stos.pop(); wyzej = [x[0] for x in stos]
                if any(x.startswith('@keyframes') for x in wyzej): klatki.setdefault(wyzej[0].split()[1], []).extend(dekl)
                elif not sel.startswith('@') or dekl: wynik.append((sel, dekl, ' '.join(wyzej), nr))
        else: bufor += t
        wiersz += t.count('\n')
    return wynik, klatki


def dziel(s, znak=','):
    """Podział na przecinkach poza nawiasami."""
    r, n = [''], 0
    for z in s:
        n += (z in '([') - (z in ')]')
        if z == znak and n == 0: r.append('')
        else: r[-1] += z
    return [x.strip() for x in r]


@lru_cache(maxsize=4096)
def czlony(sel):
    """Selektor → [(łącznik, [(rodzaj, nazwa, reszta)])], od lewej."""
    wynik, lacz, i, teraz = [], '', 0, []
    while i < len(sel):
        m = re.compile(r'\s*([>+~])\s*|\s+').match(sel, i)
        if m:
            if teraz: wynik.append((lacz, teraz)); teraz = []
            lacz = m[1] or ' '; i = m.end(); continue
        m = re.compile(r'([#.]?)([\w*-]+)|\[([\w-]+)\s*(?:([~|^$*]?=)\s*"?([^"\]]*)"?\s*)?\]|(::?)([\w-]+)').match(sel, i)
        assert m, f'nieczytelny selektor: {sel}'
        i = m.end()
        if m[2]: teraz.append((m[1] or 'tag', m[2], ''))
        elif m[3]: teraz.append(('[', m[3], (m[4], m[5])))
        else:
            arg = ''
            if sel[i:i + 1] == '(':
                n, j = 1, i + 1
                while n: n += (sel[j] == '(') - (sel[j] == ')'); j += 1
                arg = sel[i + 1:j - 1]; i = j
            teraz.append((m[6], m[7], arg))
    return wynik + [(lacz, teraz)]


STRUKTURA = {'first-child', 'last-child', 'only-child', 'nth-child', 'nth-last-child', 'first-of-type', 'last-of-type', 'nth-of-type', 'nth-last-of-type'}


def nty(w, nazwa, arg):
    r = w.rodzenstwo()
    if 'type' in nazwa: r = [x for x in r if x.tag == w.tag]
    if nazwa == 'only-child': return len(r) == 1
    if 'last' in nazwa: r = r[::-1]
    n = next(k for k, x in enumerate(r, 1) if x is w); arg = {'odd': '2n+1', 'even': '2n', '': '1'}.get(arg, arg).replace(' ', '')
    m = re.fullmatch(r'([+-]?\d*)n([+-]\d+)?', arg)
    if not m: return arg.lstrip('+').isdigit() and n == int(arg)
    a, c = int(m[1] + '1' if m[1] in ('', '+', '-') else m[1]), int(m[2] or 0)
    return n == c if a == 0 else (n - c) % a == 0 and (n - c) // a >= 0


def trafia(d, w, sel, k=None, scisle=False):
    """Czy selektor może trafić w element. W razie wątpliwości (stan, klasa dopisywana skryptem) odpowiedź brzmi „tak”; ściśle liczy tylko :not()."""
    cz = czlony(sel); k = len(cz) - 1 if k is None else k; podmiot = k == len(cz) - 1; pewne = False
    for rodzaj, nazwa, reszta in cz[k][1]:
        if rodzaj == 'tag': ok = nazwa in ('*', w.tag)
        elif rodzaj == '#': ok = w.a.get('id') == nazwa
        elif rodzaj == '.':
            ok = nazwa in w.klasy
            if not ok and not scisle and nazwa not in d.klasy: continue   # klasy nie ma w HTML: dopisuje ją skrypt
        elif rodzaj == '[':
            v, (op, szukane) = w.a.get(nazwa), reszta
            ok = nazwa in w.a and (not op or {'=': v == szukane, '~=': szukane in (v or '').split(), '^=': (v or '').startswith(szukane), '$=': (v or '').endswith(szukane),
                                              '*=': szukane in (v or ''), '|=': v == szukane or (v or '').startswith(szukane + '-')}[op])
            if not ok and not scisle and re.match(r'data-|aria-|hidden$|open$|inert$', nazwa): continue   # stan zmienia skrypt
        elif rodzaj == '::': return False   # ::before i podobne: znika ozdoba, nie treść
        elif nazwa in ('is', 'where'): ok = any(trafia(d, w, x, None, scisle) for x in dziel(reszta))
        elif nazwa == 'not':
            if any(trafia(d, w, x, None, True) for x in dziel(reszta)): return False
            pewne = True; continue
        elif nazwa == 'root': ok = w.tag == 'html'
        elif nazwa == 'empty': ok = not w.dzieci
        elif nazwa in STRUKTURA: ok = nty(w, nazwa, reszta)
        elif scisle: return False
        else: continue   # :hover, :checked, :has() …
        if not ok: return False
        pewne = True
    if podmiot and not pewne: return False
    if k == 0: return True
    lacz = cz[k][0]; r = w.rodzenstwo(); n = next(i for i, x in enumerate(r) if x is w)
    kto = {' ': w.nad(), '>': [w.rodzic] if w.rodzic else [], '+': r[max(0, n - 1):n], '~': r[:n]}[lacz]
    return any(trafia(d, x, sel, k - 1, scisle) for x in kto if x.tag != '#dokument')


def ukrywa(cecha, wart):
    """Czy deklaracja chowa element przed wzrokiem."""
    w = wart.lower(); liczby = [(float(x), j) for x, j in re.findall(r'(?<![\w#.-])(-?\d*\.?\d+)([a-z%]*)', w)]
    daleko = any(abs(x) >= {'px': 999, 'rem': 60, 'em': 60, 'vw': 100, 'vh': 100, '%': 100}.get(j, 1e9) for x, j in liczby)
    maly = lambda px, rem: any(x < {'px': px, 'rem': rem, 'em': rem, '%': rem * 100, '': 1e-9}.get(j, 0) for x, j in liczby[:1])
    if cecha == 'display': return w == 'none'
    if cecha in ('visibility', 'content-visibility'): return w in ('hidden', 'collapse')
    if cecha == 'opacity': return any(x <= (10 if j == '%' else 0.1) for x, j in liczby[:1])
    if cecha == 'font-size': return maly(9, 0.55)
    if cecha == 'font': return bool(re.search(r'(?:^|\s)0?\.?0(?:px|rem|em|%)?(?:/|\s)', w))
    if cecha in ('clip', 'clip-path', '-webkit-clip-path'): return w not in ('none', 'auto')
    if cecha in ('color', '-webkit-text-fill-color'): return w == 'transparent'
    if cecha in ('width', 'height', 'max-width', 'max-height', 'inline-size', 'block-size', 'max-inline-size', 'max-block-size'): return re.fullmatch(r'0|0?\.?[01](?:px|rem|em|%)', w) is not None
    if cecha == 'scale' or cecha == 'transform' and 'scale' in w: return re.search(r'(?:^|scale\w*\()\s*0?\.?0*(?=[\s,)]|$)', w) is not None
    if re.fullmatch(r'left|right|top|bottom|inset(?:-\w+)*|margin(?:-\w+)*|text-indent|translate|transform', cecha): return daleko
    return False


def zrodla_css(arkusze, v4):
    """Arkusze i pozostałe bloki <style> z index.html (pierwszy to złożone arkusze, pilnuje go punkt a)."""
    return [*arkusze.items(), *(('index.html, <style> w head', x) for x in re.findall(r'<style\b[^>]*>(.*?)</style>', v4, re.S)[1:])]


def tresc_css(arkusze, v4):
    """Punkt o."""
    b = []
    for nazwa, css in zrodla_css(arkusze, v4):
        for sel, dekl, _, nr in reguly(css)[0]:
            for k, w in dekl:
                if k == 'content' and w not in CONTENT or k in ('list-style', 'list-style-type', 'quotes') and re.search(r'["\']', w):
                    b.append(f'o) tekst dopisany w CSS: {nazwa}:{nr}: {sel[:80]} {{ {k}: {w[:80]} }}')
    return b


def widoczne(v3, v4, arkusze):
    """Punkt p."""
    b = []; a, c = drzewo(v3), drzewo(v4)
    znajdz = lambda d, k: [w for w in d.wezly if (w.a.get('id') == k[1:] if k[0] == '#' else k in w.klasy)]
    chowa_html = lambda w: {f'{k} na <{x.tag}>' for x in (w, *w.nad()) for k in ('hidden', 'inert', 'aria-hidden') if k in x.a and x.a[k] != 'false'} | {f'<{x.tag}>' for x in w.nad() if x.tag in ('details', 'template', 'noscript', 'dialog')}
    wezly = {}   # element do sprawdzenia: nazwa chronionej treści
    for k, co in CHRONIONE.items():
        w3, w4 = znajdz(a, k), znajdz(c, k)
        if not w4 or len(w4) < len(w3): b.append(f'p) {co} ({k}): v3 {len(w3)}, v4 {len(w4)}'); continue
        wolno = set().union(*map(chowa_html, w3))
        for w in w4:
            b += [f'p) {co} ({k}) jest ukryta w HTML: {x}' for x in sorted(chowa_html(w) - wolno)]
            if not w.tekst().strip(): b.append(f'p) {co} ({k}) jest pusta')
            for x in (*w.nad(), w, *w.pod()):
                if x.tag != '#dokument': wezly.setdefault(id(x), (x, f'{co} ({k})'))
    zrodla = zrodla_css(arkusze, v4)
    zmienne = {k: w for _, css in zrodla for _, dekl, _, _ in reguly(css)[0] for k, w in dekl if k.startswith('--')}
    klatki = {n for _, css in zrodla for n, dekl in reguly(css)[1].items() if any(ukrywa(k, w) for k, w in dekl if k in ('opacity', 'visibility', 'display'))}
    for nazwa, css in zrodla:
        for sel, dekl, warunek, nr in reguly(css)[0]:
            if sel.startswith('@'): continue
            if any('{' in x or not x.startswith('@') for x in [warunek] if x): b.append(f'p) reguła w regule, kontrola jej nie czyta: {nazwa}:{nr}: {warunek} {sel}'); continue
            wart = [(k, re.sub(r'var\((--[\w-]+)[^)]*\)', lambda m: zmienne.get(m[1], ''), w)) for k, w in dekl]
            zle = [f'{k}: {w}' for k, w in wart if ukrywa(k, w) or k in ('animation', 'animation-name') and klatki & set(re.findall(r'[\w-]+', w))]
            if not zle: continue
            for s in dziel(sel):
                if (s, warunek) in UKRYTE_CELOWO: continue
                kogo = next((co for w, co in wezly.values() if trafia(c, w, s)), None)
                if kogo: b.append(f'p) {kogo}: chowa {nazwa}:{nr}: {warunek} {s} {{ {"; ".join(zle)} }}')
    return b


def wszystko(v3, v4, arkusze):
    return (porownaj(v3, v4) + pliki(v4) + styl(arkusze, v4) + skrypty(v3, v4) + pary(v3, v4) + head(v3, v4) + naglowki(v3, v4) + atrybuty(v3, v4)
            + domeny(v4, arkusze) + tresc_css(arkusze, v4) + widoczne(v3, v4, arkusze))


def mutacje(v3, v4, arkusze):
    """Każda zmiana musi dać nowy błąd we wskazanym punkcie."""
    def raz(s, z, na):
        assert z in s, f'mutacja nie ma czego zmienić: {z}'
        return s.replace(z, na, 1)
    def wzor(s, w, na):
        assert re.search(w, s, re.S), f'mutacja nie ma czego zmienić: {w}'
        return re.sub(w, na, s, count=1, flags=re.S)
    def zamien(s, w1, w2):
        """Zamienia miejscami dwa fragmenty (grupa 1 każdego wzorca)."""
        x, y = sorted((re.search(w, s, re.S) or raz('', w, '') for w in (w1, w2)), key=lambda m: m.start(1))
        assert x.end(1) <= y.start(1) and x[1] != y[1], f'nie ma czego zamieniać: {w1}, {w2}'
        return s[:x.start(1)] + y[1] + s[x.end(1):y.start(1)] + x[1] + s[y.end(1):]
    w_poz = lambda i, w: rf'<article [^>]*id="{i}">(?:(?!</article>).)*?{w}'   # wzorzec w obrębie jednego ubezpieczenia
    css = lambda n, dopisek: {**arkusze, n: arkusze[n] + dopisek}
    chowa = lambda regula: css('90-stopka.css', '\n' + regula)
    proby = [
        ('usunięte id', 'b', raz(v4, ' id="kalk-rodzaje"', ''), arkusze),
        ('powtórzone id', 'b', raz(v4, '<main id="tresc">', '<main id="tresc"><i id="faq"></i>'), arkusze),
        ('usunięty adres', 'c', raz(v4, 'href="../v3/oc-beauty.html#ankieta"', 'href="#faq"'), arkusze),
        ('usunięta wartość pola', 'd', raz(v4, 'value="200000"', 'value="250000"'), arkusze),
        ('usunięty data-produkt', 'd', raz(v4, 'data-produkt="utrata-dochodu"', ''), arkusze),
        ('zmieniona kwota w cenniku', 'e', raz(v4, '<b>1&nbsp;532&nbsp;zł</b>', '<b>1&nbsp;523&nbsp;zł</b>'), arkusze),
        ('zmieniona kwota przy zawodzie', 'e', raz(v4, '<b>850&nbsp;zł</b>', '<b>851&nbsp;zł</b>'), arkusze),
        ('dopisane zdanie', 'e', raz(v4, 'Jeden doradca.', 'Jeden doradca. Zaufało nam 500 salonów.'), arkusze),
        ('brak zdjęcia', 'f', raz(v4, 'img/tlo-jedwab.webp', 'img/tlo-jedwabX.webp'), arkusze),
        ('zła kotwica strony', 'f', raz(v4, 'logowanie.html#s-rs-email', 'logowanie.html#s-rs-emailX'), arkusze),
        ('atrybut style', 'g', raz(v4, '<main id="tresc">', '<main id="tresc" style="color:red">'), arkusze),
        ('kolor szesnastkowy', 'g', v4, css('50-dla-kogo.css', '\n.pro { color: #2A3B68; }')),
        ('kolor oklch', 'g', v4, css('50-dla-kogo.css', '\n.pro { background: oklch(50% 0.1 20); }')),
        ('nazwa koloru', 'g', v4, css('50-dla-kogo.css', '\n.pro { background: white; }')),
        ('krój wpisany wprost', 'g', v4, css('50-dla-kogo.css', '\n.pro { font: 500 1rem/1 Georgia, serif; }')),
        ('zmieniony skrypt', 'i', raz(v4, 'addEventListener(', 'addEventListener ('), arkusze),
        ('brak stempla', 'h', v4, {**arkusze, '00-tokeny.css': '\n' + arkusze['00-tokeny.css']}),
        # j) wartości prawidłowe, ale przy innej rzeczy
        ('zamiana cen: NNW i grupowe', 'j', zamien(v4, w_poz('nnw-dzieci', r'(<p class="product-price">.*?</p>)'), w_poz('grupowe-ergo', r'(<p class="product-price">.*?</p>)')), arkusze),
        ('zamiana nazw partnerów', 'j', zamien(v4, w_poz('tax-protect', r'(<p class="tag".*?</p>)'), w_poz('grupowe-ergo', r'(<p class="tag".*?</p>)')), arkusze),
        ('zamiana stron ubezpieczeń', 'j', zamien(v4, w_poz('nnw-dzieci', r'href="([^"]*)"'), w_poz('grupowe-ergo', r'href="([^"]*)"')), arkusze),
        ('zamiana tematów przycisków', 'j', zamien(v4, w_poz('utrata-dochodu', r'data-produkt="([^"]*)"'), w_poz('opieka-medyczna', r'data-produkt="([^"]*)"')), arkusze),
        ('zamiana etykiet pod ceną OC', 'j', zamien(v4, r'<dt[^>]*>(OC gabinetu)</dt>', r'<dt[^>]*>(Bez działalności gospodarczej)</dt>'), arkusze),
        ('inna suma wariantu bez działalności', 'j', wzor(v4, r'(<dl class="oc-warianty">.*?suma gwarancyjna )50&nbsp;000', r'\g<1>100&nbsp;000'), arkusze),
        ('inna suma wariantu bez działalności (tekst)', 'e', wzor(v4, r'(<dl class="oc-warianty">.*?suma gwarancyjna )50&nbsp;000', r'\g<1>100&nbsp;000'), arkusze),
        ('zamiana data-rodzaj zawodów', 'j', zamien(v4, r'data-rodzaj="([^"]*)"(?=[^\n]*>Trycholog<)', r'data-rodzaj="([^"]*)"(?=[^\n]*>Masażysta<)'), arkusze),
        ('zamiana kwot zawodów', 'j', zamien(v4, r'>Podolog<[^\n]*?(<b>[^\n]*?</b>)', r'>Linergistka<[^\n]*?(<b>[^\n]*?</b>)'), arkusze),
        ('zamiana cen ogłoszeń o szkoleniach', 'j', zamien(v4, r'12&nbsp;miesięcy</dt><dd[^>]*>(.*?)</dd>', r'1&nbsp;miesiąc</dt><dd[^>]*>(.*?)</dd>'), arkusze),
        ('zamiana adresów w stopce', 'j', zamien(v4, r'href="([^"]*)">O&nbsp;nas<', r'href="([^"]*)">Polityka prywatności<'), arkusze),
        ('zamiana etykiet pól', 'j', zamien(v4, r'<label for="(r-kosmetyczny)">', r'<label for="(r-fryzjerski)">'), arkusze),
        ('zamiana wartości opcji', 'j', zamien(v4, r'<option value="(nnw-dzieci)">', r'<option value="(grupowe-ergo)">'), arkusze),
        ('zamiana ubezpieczeń w dniu w salonie', 'j', zamien(v4, r'datetime="13:30".*?<div class="clue-answer">(.*?)</div>', r'datetime="15:05".*?<div class="clue-answer">(.*?)</div>'), arkusze),
        ('zamieniona kolejność ubezpieczeń', 'j) ubezpieczenia', zamien(v4, r'(<article [^>]*id="nnw-dzieci">.*?</article>)', r'(<article [^>]*id="grupowe-ergo">.*?</article>)'), arkusze),
        ('usunięty zawód', 'j) liczba zawodów', wzor(v4, r'<a class="pro"[^>]*>(?:(?!</a>).)*Trycholog.*?</a>', ''), arkusze),
        ('inna treść przy data-gen', 'j) data-gen', wzor(v4, r'(data-gen="oc-gabinet-od">od )400', r'\g<1>350'), arkusze),
        # k) head
        ('zmieniony tytuł', 'k', wzor(v4, r'<title>.*?</title>', '<title>Najlepsze OC dla salonów</title>'), arkusze),
        ('inny canonical', 'k', raz(v4, '<link rel="canonical" href="https://beautypolisa.eu/">', '<link rel="canonical" href="https://beautypolisa.eu/v4">'), arkusze),
        ('usunięty opis strony', 'k', wzor(v4, r'<meta name="description"[^>]*>', ''), arkusze),
        ('dopisany noindex', 'k', raz(v4, '</title>', '</title><meta name="robots" content="noindex">'), arkusze),
        ('noindex w body', 'k', raz(v4, '<main id="tresc">', '<main id="tresc"><meta name="robots" content="noindex">'), arkusze),
        ('zmieniony język strony', 'k) atrybuty <html>', raz(v4, '<html lang="pl"', '<html lang="en"'), arkusze),
        ('kodowanie za daleko', 'k) brak <meta charset', raz(v4, '<meta charset="utf-8">', '<!--' + ' ' * 1024 + '--><meta charset="utf-8">'), arkusze),
        # l) i m)
        ('drugi h1', 'l) strona ma mieć', wzor(v4, r'<h2 id="pro-title">(.*?)</h2>', r'<h1 id="pro-title">\1</h1>'), arkusze),
        ('przeskok poziomów', 'l) przeskok', wzor(v4, r'<h2 id="pro-title">(.*?)</h2>', r'<h4 id="pro-title">\1</h4>'), arkusze),
        ('skrypt w atrybucie', 'm) <body onload>', raz(v4, '<body', '<body onload="x()"'), arkusze),
        ('h2 na h4', 'l', wzor(v4, r'<h2 id="pro-title">(.*?)</h2>', r'<h4 id="pro-title">\1</h4>'), arkusze),
        ('usunięte aria-live', 'm', raz(v4, ' aria-live="polite"', ''), arkusze),
        ('usunięte rel', 'm', raz(v4, ' rel="noopener"', ''), arkusze),
        ('usunięte required', 'm', wzor(v4, r'(<input id="l-email"[^>]*?) required', r'\1'), arkusze),
        ('usunięte autocomplete', 'm', wzor(v4, r'(<input id="l-imie"[^>]*?) autocomplete="name"', r'\1'), arkusze),
        ('zgoda zaznaczona z góry', 'm', raz(v4, 'id="l-zgoda-tel"', 'id="l-zgoda-tel" checked'), arkusze),
        # n) i o)
        ('obraz z obcej domeny', 'n', raz(v4, '<main id="tresc">', '<main id="tresc"><img src="https://example.com/a.webp" alt="">'), arkusze),
        ('link do obcej domeny', 'n', raz(v4, 'https://bit.ly/', 'https://example.com/'), arkusze),
        ('tło CSS z obcej domeny', 'n', v4, chowa('.legal { background-image: url("https://example.com/a.webp"); }')),
        ('tekst w CSS', 'o', v4, chowa('.product--oc::before { content: "Najczęściej wybierany"; }')),
        # p) ukryta informacja RODO, zgoda, informacje o agencie
        ('RODO: display:none', 'p', v4, chowa('@media (max-width: 40rem) { .lead-form .lead-notice { display: none; } }')),
        ('RODO: visibility:hidden na elemencie nadrzędnym', 'p', v4, chowa('.kontakt-arkusz { visibility: hidden; }')),
        ('RODO: ukrycie po klasie ze skryptu', 'p', v4, chowa('.has-pasek .lead-form > p { display: none; }')),
        ('zgoda: opacity:0', 'p', v4, chowa('.consent > span { opacity: 0; }')),
        ('agent: font-size:0', 'p', v4, chowa('.site-footer .container > :last-child { font-size: 0; }')),
        ('RODO: clip-path', 'p', v4, chowa('p:not(.lead-next, .lead-blad, .lead-calc)[class^="lead-"] { clip-path: inset(50%); }')),
        ('zgoda: poza ekranem', 'p', v4, chowa('label.check-row.consent { position: absolute; left: -9999px; }')),
        ('agent: poza ekranem przez transform', 'p', v4, chowa('.legal { transform: translateX(-200vw); }')),
        ('RODO: atrybut hidden', 'p', raz(v4, '<p class="lead-notice">', '<p class="lead-notice" hidden>'), arkusze),
        ('RODO: klasa sr-only', 'p', raz(v4, '<p class="lead-notice">', '<p class="lead-notice sr-only">'), arkusze),
        ('RODO: w zamkniętym details', 'p', wzor(v4, r'(<p class="lead-notice">.*?</p>)', r'<details><summary>Dane</summary>\1</details>'), arkusze),
        ('usunięta zgoda', 'p) zgoda (consent): v3', wzor(v4, r'<label class="[^"]*\bconsent\b.*?</label>', ''), arkusze),
        ('pusta informacja RODO', 'p) informacja RODO (lead-notice) jest pusta', wzor(v4, r'<p class="lead-notice">.*?</p>', '<p class="lead-notice"></p>'), arkusze),
        ('reguła w regule', 'p) reguła w regule', v4, chowa('.lead-form { color: inherit; .lead-notice { display: none; } }')),
        ('RODO: ukrycie zmienną', 'p', v4, chowa(':root { --rodo: none; } .lead-notice { display: var(--rodo); }')),
        ('RODO: ukrycie animacją', 'p', v4, chowa('@keyframes znika { to { opacity: 0; } } .lead-notice { animation: znika 1s forwards; }')),
        ('warunek składek: display:none w druku', 'p', v4, chowa('@media print { #pro-warunek { display: none; } }')),
    ]
    # pozostałe sposoby ukrycia, każdy osobno
    for d in ('content-visibility: hidden', 'font: 0/0 serif', 'clip: rect(0 0 0 0)', 'color: transparent', 'max-height: 0', 'width: 1px', 'text-indent: -999em', 'margin-left: -100vw',
              'inset-inline-start: -5000px', 'translate: 0 -200vh', 'scale: 0', 'transform: scale(0)', 'top: -9999px !important'):
        proby.append((f'RODO: {d}', 'p', v4, chowa(f'.lead-notice {{ {d}; }}')))
    zle = 0; przed = set(wszystko(v3, v4, arkusze))
    # zmiana w samym v3, której v4 jeszcze nie ma
    proby.append(('nowy tytuł w v3', 'k', v4, arkusze, wzor(v3, r'<title>.*?</title>', '<title>Nowy tytuł</title>')))
    proby.append(('nowy opis w v3', 'k', v4, arkusze, wzor(v3, r'(<meta name="description" content=")', r'\1Nowy opis. ')))
    for nazwa, punkt, m4, mstyl, *m3 in proby:
        nowe = [x for x in wszystko(m3[0] if m3 else v3, m4, mstyl) if x not in przed]
        trafione = [x for x in nowe if x.startswith(punkt if ')' in punkt else punkt + ')')]; zle += not trafione   # punkt albo początek konkretnego komunikatu
        print(f'  wykryta    {nazwa}: {trafione[0][:150]}' if trafione else f'  NIEWYKRYTA {nazwa}')
    print(f'check_v4 --mutacje: {len(proby) - zle} z {len(proby)} wykrytych')
    return zle


def main():
    global V4
    if '--plik' in sys.argv: V4 = Path(sys.argv[sys.argv.index('--plik') + 1]).resolve()
    v3, v4 = V3.read_text(encoding='utf-8'), V4.read_text(encoding='utf-8')
    arkusze = {f.name: f.read_text(encoding='utf-8') for f in sorted(STYL.glob('*.css'))}
    if '--mutacje' in sys.argv: return 1 if mutacje(v3, v4, arkusze) else 0
    b = []
    if '--plik' not in sys.argv:
        g = subprocess.run([sys.executable, '-I', str(MAKIETY / 'gen_v4.py'), '--check'], capture_output=True, text=True)
        if g.returncode: b.append('a) ' + (g.stdout + g.stderr).strip().split('\n')[-1])
    b += wszystko(v3, v4, arkusze)
    for x in b: print('BŁĄD', x)
    s3, s4 = strona(body(v3)), strona(body(v4))
    print(f'check_v4: {len(b)} błędów' if b else f'check_v4: OK (id {sum("id" in x for _, x in s4.elementy)}, adresy {sum("href" in x for _, x in s4.elementy)}, bloki tekstu v3 {len(s3.bloki)}, v4 {len(s4.bloki)})')
    return 1 if b else 0


if __name__ == '__main__':
    sys.exit(main())
