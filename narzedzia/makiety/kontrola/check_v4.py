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

Uruchomienie: python3 -I check_v4.py [--mutacje]    (--mutacje: sprawdza w pamięci, że kontrola wykrywa celowo wstawione błędy)
"""
import re, subprocess, sys
from collections import Counter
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
    ('dwa wiersze cennika pod ceną OC', [], ['OC gabinetu', 'od 400 zł rocznie', 'Bez działalności gospodarczej', '350 zł rocznie']),
    ('kropka środkowa i strzałka', ['ENEL-MED · LUX MED', 'Listy zabiegów programu →'], ['ENEL-MED, LUX MED', 'Listy zabiegów programu']),
    ('ozdobny zegar dnia (aria-hidden)', ['rano wieczór'], []),
    ('oba słowa przycisku chwili w HTML, widoczne jest jedno', ['Odsłoń'] * 6, ['Odsłoń Zwiń'] * 6),
    ('„Dla kogo” jak cennik: kwota z taryfy, warunek nad listą, przecinek zamiast średnika', [
        'Kosmetolog Mezoterapia igłowa; Różnorodne peelingi chemiczne Rodzaj: Gabinet kosmetologiczny', 'Fryzjer i barber Koloryzacja i dekoloryzacja włosów; Przedłużanie włosów Rodzaj: Salon fryzjerski',
        'Podolog Pedicure podologiczny (medyczny) całościowy; Ozonoterapia Rodzaj: Gabinet podologiczny', 'Linergistka Makijaż permanentny; Microblading Rodzaj: Gabinet kosmetologiczny',
        'Stylistka paznokci Manicure; Pedicure kosmetyczny Rodzaj: Gabinet kosmetyczny', 'Tatuażysta Tatuaż Rodzaj: Salon tatuażu',
        'Trycholog Kosmetyczny zabieg trychologiczny; Diagnoza skóry głowy i USG włosa Rodzaj: Gabinet kosmetyczny', 'Masażysta Masaż manualny ciała, w tym masaż głowy i twarzy; Masaż kobido Rodzaj: Salon masażu'], [
        'Składka roczna OC gabinetu według taryfy programu: do 5 osób wykonujących zabiegi, suma gwarancyjna 100 000 zł.',
        'Kosmetolog od 650 zł rocznie Mezoterapia igłowa, różnorodne peelingi chemiczne Rodzaj: Gabinet kosmetologiczny', 'Fryzjer i barber od 400 zł rocznie Koloryzacja i dekoloryzacja włosów, przedłużanie włosów Rodzaj: Salon fryzjerski',
        'Podolog od 850 zł rocznie Pedicure podologiczny (medyczny) całościowy, ozonoterapia Rodzaj: Gabinet podologiczny', 'Linergistka od 650 zł rocznie Makijaż permanentny, microblading Rodzaj: Gabinet kosmetologiczny',
        'Stylistka paznokci od 400 zł rocznie Manicure, pedicure kosmetyczny Rodzaj: Gabinet kosmetyczny', 'Tatuażysta od 650 zł rocznie Tatuaż Rodzaj: Salon tatuażu',
        'Trycholog od 400 zł rocznie Kosmetyczny zabieg trychologiczny, diagnoza skóry głowy i USG włosa Rodzaj: Gabinet kosmetyczny', 'Masażysta od 400 zł rocznie Masaż manualny ciała, w tym masaż głowy i twarzy, masaż kobido Rodzaj: Salon masażu']),
]
OPISY_USUNIETE = set()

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
    a, c = Strona(body(v3)), Strona(body(v4))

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


def wszystko(v3, v4, arkusze):
    return porownaj(v3, v4) + pliki(v4) + styl(arkusze, v4) + skrypty(v3, v4)


def mutacje(v3, v4, arkusze):
    """Każda zmiana musi dać nowy błąd we wskazanym punkcie."""
    def raz(s, z, na):
        assert z in s, f'mutacja nie ma czego zmienić: {z}'
        return s.replace(z, na, 1)
    css = lambda n, dopisek: {**arkusze, n: arkusze[n] + dopisek}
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
    ]
    zle = 0; przed = set(wszystko(v3, v4, arkusze))
    for nazwa, punkt, m4, mstyl in proby:
        nowe = [x for x in wszystko(v3, m4, mstyl) if x not in przed]
        ok = any(x.startswith(punkt + ')') for x in nowe); zle += not ok
        print(('  wykryta    ' if ok else '  NIEWYKRYTA ') + nazwa + (': ' + next(x for x in nowe if x.startswith(punkt + ')'))[:150] if ok else ''))
    print(f'check_v4 --mutacje: {len(proby) - zle} z {len(proby)} wykrytych')
    return zle


def main():
    v3, v4 = V3.read_text(encoding='utf-8'), V4.read_text(encoding='utf-8')
    arkusze = {f.name: f.read_text(encoding='utf-8') for f in sorted(STYL.glob('*.css'))}
    if '--mutacje' in sys.argv: return 1 if mutacje(v3, v4, arkusze) else 0
    b = []
    g = subprocess.run([sys.executable, '-I', str(MAKIETY / 'gen_v4.py'), '--check'], capture_output=True, text=True)
    if g.returncode: b.append('a) ' + (g.stdout + g.stderr).strip().split('\n')[-1])
    b += wszystko(v3, v4, arkusze)
    for x in b: print('BŁĄD', x)
    s3, s4 = Strona(body(v3)), Strona(body(v4))
    print(f'check_v4: {len(b)} błędów' if b else f'check_v4: OK (id {sum("id" in x for _, x in s4.elementy)}, adresy {sum("href" in x for _, x in s4.elementy)}, bloki tekstu v3 {len(s3.bloki)}, v4 {len(s4.bloki)})')
    return 1 if b else 0


if __name__ == '__main__':
    sys.exit(main())
