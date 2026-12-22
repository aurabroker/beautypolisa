#!/usr/bin/env python3
"""Makieta /ubezpieczenia/oc-beauty: generuje bloki strony z JSON-ów (jedno źródło prawdy).

  python3 -I gen_oc_beauty.py          # podmienia bloki <!-- GEN:… --> … <!-- /GEN:… --> w oc-beauty.html i zapisuje
                                       # snippets/schema-faq-oc-beauty.json (FAQPage = widoczne pytania)
  python3 -I gen_oc_beauty.py --check  # nic nie zapisuje; kod 1 i różnice, gdy strona albo schema-faq są nieaktualne
  python3 -I gen_oc_beauty.py --init   # historyczne: składa stronę z gen_oc_beauty.szablon.html (szablon sprzed Aneksu nr 5,
                                       # bez znacznika GEN:taryfa – dziś kończy się błędem „brak znacznika”)

Bloki: jsonld, zabiegi-skok, zabiegi, zabiegi-reguly, taryfa, klauzula, faq; poza blokami – liczby pozycji list w elementach
data-gen="liczba-lista-1", "liczba-lista-2", "liczba-lista-3", "liczba-ankieta" oraz słowo „pozycja” uzgodnione z liczbą
w data-gen="pozycje-<lista>".
Zasada jednej listy (D47, oc_taryfa.ZASADA_JEDNEJ_LISTY) – w GEN:zabiegi-reguly i w FAQ (pole {zasada_jednej_listy}); asercja dosłownego brzmienia.
Źródła (docs/koncepcja/snippets/): zabiegi-oc-beauty.json (wersja 2: listy nr 1 i 2 z PDF Aneksu nr 5, lista nr 3 – podologia
z PDF Załącznika nr 3 (Q1, 18.11.2026), ankieta a–h) i zabiegi-oc-beauty-wycofane.json (aliasy kotwic), taryfa-oc-beauty.json
(stawki, dopłata, ochrona prawna, zdania CRM),
faq-oc-beauty.json (pytania), klauzula-ochrona-prawna.json, schema-produkt-oc-beauty.json, schema-home.json.

Kotwice (plan 1.5, uwaga K2): <li id="<slug>"> przy pierwszym wystąpieniu zabiegu, <li id="<slug>-lista-2"> przy drugim;
dawne slugi (także przywróconych pozycji listy nr 3 i „metaterapia” – Q4), #grupa-1…4 i slugi pozycji z archiwum wycofanych
(→ sekcja #podologia) – puste elementy <span class="z-alias" id="…"></span> BEZ atrybutu hidden (element z hidden nie przyjmuje
przewinięcia do #fragmentu).
Wyjątek od brzmienia 1:1 (Q4, zabiegi_model.WYJATKI_PDF): pozycja z pozycje[].nazwa_pdf ma nazwę z pliku i przypis
<span class="z-pdf" data-nazwa-pdf="…">(w PDF programu: »…«)</span> (filtr listy szuka też po brzmieniu z PDF).
Sekcja #ankieta (Q5 a, decyzja zleceniodawcy z 21.12.2026): litera + brzmienie z Aneksu nr 5 pkt 2 (wyjątek przecinka:
zabiegi_model.WYJATKI_ANEKS), eyebrow „Aneks nr 5, pkt 2” i opis źródła z wyciągu Aneksu (snippets/aneks-5-wa50-003353-24-a.json:
„Lista zabiegów podlegających indywidualnej ocenie – Aneks nr 5 z 06.11.2026, pkt 2 lit. a–h.”); dawne brzmienia (nazwa_crm z CRM,
dawne_nazwy sprzed Aneksu) w atrybucie <li data-aliasy="…|…"> – filtr listy szuka też po nich, na stronie ich nie widać; dawne slugi
(także w brzmieniu CRM) – aliasy kotwic. Q5 c (21.12.2026): w nagłówku sekcji, w miejscu odnośnika „Pobierz listę” innych list – zdanie
oc_taryfa.ZDANIE_WZOR_ANKIETY (pusty wzór ankiety po zalogowaniu w Strefie Klienta, odnośnik do logowania); strona nie linkuje pliku
ankiety ani żadnego PDF z „ankiet” w nazwie (asercja).
Zakazane frazy (plan 6.8, uwaga K7) – sprawdzane w blokach tego generatora (oc_frazy.py).
Polska typografia (raport 16, 3.1): widoczny tekst bloków przez typografia.py (twarde spacje po jednoliterowych wyrazach, „nr 1”,
„poz. 5”, „8 pozycji”, „5 osób”, półpauza zamiast pauzy); brzmienie list, klauzuli i zdań CRM bez zmian, FAQPage (JSON-LD) –
tekst bez twardych spacji.
"""
import html, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import zabiegi_model as zm  # noqa: E402
import oc_taryfa as ot  # noqa: E402
import typografia as ty  # noqa: E402
from oc_frazy import sprawdz, tekst_html, raport  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]  # katalog główny repozytorium
SNIP = ROOT / 'docs/koncepcja/snippets'
V3 = ROOT / 'docs/koncepcja/design/v3'
PAGE = V3 / 'oc-beauty.html'
SCHEMA_FAQ = SNIP / 'schema-faq-oc-beauty.json'
TEMPLATE = Path(__file__).with_name('gen_oc_beauty.szablon.html')
URL = 'https://beautypolisa.eu/ubezpieczenia/oc-beauty'
OPIS_STRONY = ('OC zawodowe dla gabinetów kosmetycznych, fryzjerskich, kosmetologicznych i podologicznych. Program ERGO Hestia, '
               'sumy 100 000–300 000 zł. Oblicz składkę.')  # = meta description i og:description, limit 155 znaków (04, rozdz. 2; check())

NB = ' '
e = lambda s: html.escape(str(s), quote=True)


def lamanie(s):
    """<wbr> po ukośniku w słowach od 25 znaków („klamrze/rekonstrukcji/opatrunku”) – przy 320 px słowo nie rozpycha strony; tekst bez zmian."""
    return ' '.join(w.replace('/', '/<wbr>') if '/' in w and len(html.unescape(w)) >= 25 else w for w in s.split(' '))


def eh(s):
    """Escapowanie z twardą spacją jako &nbsp; (czytelne źródło HTML)."""
    return e(s).replace(NB, '&nbsp;')


def load(name):
    with open(SNIP / name, encoding='utf-8') as f:
        return json.load(f)


Z = zm.wczytaj()
WYC = zm.wczytaj_wycofane()
_bledy = zm.waliduj(Z, WYC)
if _bledy:
    sys.exit('zabiegi-oc-beauty.json / archiwum wycofanych:\n' + '\n'.join(_bledy))
L = zm.listy(Z)
T = ot.T
K = load('klauzula-ochrona-prawna.json')
S = load('schema-produkt-oc-beauty.json')
H = load('schema-home.json')
F = load('faq-oc-beauty.json')
LISTY_NUM = [l for l in Z['listy'] if l.get('numer')]           # listy nr 1, 2 i 3 (numery pozycji z PDF)
ANKIETA = zm.ankieta(Z)                                         # jedna mapa a–h: litera, id, nazwa, nazwa_crm, slug
ANEKS = zm.wczytaj_aneks()                                      # wyciąg Aneksu nr 5 (PDF poza repozytorium – dane osobowe; Q5)
_bledy = zm.waliduj_aneks(Z, ANEKS)
if _bledy:
    sys.exit('pozycje a–h ≠ Aneks nr 5 pkt 2:\n' + '\n'.join(_bledy))
DATA_ANEKSU = '.'.join(reversed(ANEKS['obowiazuje_od'].split('-')))   # 06.11.2026
LICZBY = {l['klucz']: len(zm.pozycje_listy(Z, l['klucz'])) for l in Z['listy']}


def plural(n, one, few, many):
    d, h = n % 10, n % 100
    return one if n == 1 else few if 2 <= d <= 4 and not 12 <= h <= 14 else many


def pozycji(n):
    return '%d %s' % (n, plural(n, 'pozycja', 'pozycje', 'pozycji'))


def strip_tags(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).replace(NB, ' ')


# ---------- FAQ (snippets/faq-oc-beauty.json): wartości wstawiane z danych ----------
def pole(k):
    p = k.split('.')
    if k == 'program.numer':
        return Z['program']['numer_programu']
    if k == 'wspolne':
        return str(zm.podsumowanie(Z)['wspolne_1_2'])
    if k == 'doplata':
        return ot.doplata_proc()
    if k == 'op.skladka':
        return ot.zl(T['ochrona_prawna']['skladka'])
    if k == 'op.limit':          # Q8 (22.12.2026): limit ochrony prawnej – z taryfy (oc_taryfa.LIMIT_OP; na stronie także data-gen op-limit)
        return ot.zl(T['ochrona_prawna']['limit'])
    if k == 'reguly_kategorii':   # bez warunku o zabiegu – w tej samej odpowiedzi mówi go {zasada_jednej_listy} (D50)
        return ot.reguly_kategorii(zabiegi=False)
    if k == 'zasada_jednej_listy':
        return ot.ZASADA_JEDNEJ_LISTY
    if k == 'lista_3_pelna':
        return ot.ZDANIE_LISTA_3_PELNA
    if k == 'oc.stala':          # Q6 (21.12.2026): kiedy składka OC jest stała (warunek o ankiecie indywidualnej oceny ryzyka)
        return ot.SKLADKA_STALA
    # Q14 (3/3): wariant bez działalności gospodarczej – teksty z oc_taryfa (TEKSTY_BEZ_DZIALALNOSCI), kwoty z taryfy (bez_dzialalnosci)
    if p[0] == 'bd' and len(p) == 2:
        B = ot.BEZ_DZIALALNOSCI
        if p[1] == 'skladka':
            return ot.zl(B['skladka'])
        if p[1] == 'suma':
            return ot.suma_pelna(B['suma'])
        if p[1] == 'razem':
            return ot.zl(ot.KWOTA_BEZ_DZIALALNOSCI_OP)
        if p[1] in ot.TEKSTY_BEZ_DZIALALNOSCI:
            return ot.TEKSTY_BEZ_DZIALALNOSCI[p[1]]
    if p[0] in L and len(p) == 2:
        if p[1] == 'liczba':
            return str(LICZBY[p[0]])
        if p[1] == 'pozycji':
            return pozycji(LICZBY[p[0]])
        if p[1] == 'nazwa':
            return L[p[0]]['nazwa']
        if p[0] == 'ankieta':
            hit = [a for a in ANKIETA if a['litera'] == p[1]]
            if hit:
                return hit[0]['nazwa']
    if p[0] == 'kategoria' and len(p) == 2:
        return ot.KAT[p[1]]['nazwa']
    if p[0] == 'stawka' and len(p) == 3:
        return ot.zl(ot.stawka(p[1], int(p[2])))
    if p[0] == 'kwota_6_8' and len(p) == 3:
        return ot.zl_gr(ot.kwota(p[1], int(p[2]), '6-8'))
    if p[0] == 'suma' and len(p) == 2:
        assert int(p[1]) in T['sumy'], k
        return ot.suma_pelna(int(p[1]))
    raise KeyError('faq-oc-beauty.json: nieznane pole {%s}' % k)


# pola z odnośnikiem (HTML): odesłanie do doradcy w wariancie bez działalności – „Zapytaj doradcę” → formularz kontaktu z tematem OC
# (jak w kalkulatorze – gen_kalkulator_dane.ODESLANIE_A); tekst pola = oc_taryfa.ZDANIE_DORADCA_BEZ_DZIALALNOSCI
ODESLANIE = 'Zapytaj doradcę'
POLA_HTML = {'bd.doradca_link': lambda: eh(ot.ZDANIE_DORADCA_BEZ_DZIALALNOSCI).replace(
    ODESLANIE, '<a href="makieta-v3.html?produkt=oc-beauty#kontakt">%s</a>' % ODESLANIE)}


def wypelnij(s):
    """Tekst HTML z polami {…} → HTML (wartości escapowane, twarda spacja jako &nbsp;; pola z POLA_HTML – gotowy HTML z odnośnikiem)."""
    return re.sub(r'\{([a-z0-9_.-]+)\}', lambda m: POLA_HTML[m.group(1)]() if m.group(1) in POLA_HTML else eh(pole(m.group(1))), s)


def teksty_crm(klucz):
    """Zdania CRM przytaczane dosłownie – jedna implementacja dla obu stron (oc_taryfa.teksty_crm; K16)."""
    return ot.teksty_crm(klucz)


def bez_pauzy(t):
    """FAQPage = widoczne pytania: ta sama półpauza co w widocznym tekście (typografia.py: „ — ” → „ – ”), bez twardych spacji."""
    return t.replace(' — ', ' – ')


def faq():
    """[(pytanie, html odpowiedzi, tekst odpowiedzi do FAQPage)] – jedna lista dla widocznych pytań, GEN:jsonld i schema-faq."""
    out = []
    # „od … do …” w pytaniu o cenę: najniższa i najwyższa stawka taryfy (kontrola, że tekst nie rozjedzie się z taryfą)
    st = [v for k in T['kategorie'] for v in k['skladka'].values()]
    assert ot.stawka('kosmetyczny_fryzjerski', 100000) == min(st) and ot.stawka('pelny', 300000) == max(st)
    for q in F['pytania']:
        h, t = [], []
        for b in q['odpowiedz']:
            if isinstance(b, str):
                x = wypelnij(b)
                h.append('<p>%s</p>' % ty.html(x))
                t.append(bez_pauzy(strip_tags(x)))
            else:
                items = teksty_crm(b['crm'])
                h.append('<ul>' + ' '.join('<li>%s</li>' % ty.html(eh(i)) for i in items) + '</ul>')
                t.append(bez_pauzy(' '.join(items)))
        pyt = re.sub(r'\{([a-z0-9_.-]+)\}', lambda m: pole(m.group(1)), q['pytanie'])   # pytanie z polem (Q14: {bd.faq_pytanie})
        out.append((pyt, ' '.join(h), ' '.join(t)))  # spacja między blokami: tekst DOM = tekst FAQPage
    return out


FAQ = faq()


# ---------- bloki ----------
def block_jump():
    out = ['<nav class="zjump" aria-labelledby="z-skok-tytul">', '  <p id="z-skok-tytul">Przejdź do listy</p>', '  <ul>']
    for l in Z['listy']:
        n = LICZBY[l['klucz']]
        etyk = 'Lista nr %d' % l['numer'] if l.get('numer') else ('Ankieta' if l['klucz'] == 'ankieta' else 'Podologia')
        if n:
            out.append(f'    <li><a href="#{e(l["kotwica"])}">{ty.html(etyk)} <span>{n}</span>'
                       f'<span class="sr-only"> {plural(n, "pozycja", "pozycje", "pozycji")}</span></a></li>')
        else:
            out.append(f'    <li><a href="#{e(l["kotwica"])}">{ty.html(etyk)}</a></li>')
    out += ['  </ul>', '</nav>']
    return out


def _wystapienia():
    """{(id, lista): kotwica} i {id: [(lista, nr)]} – dla odnośników „także na liście nr …”."""
    kot = {(i, lst): k for i, lst, k in zm.kotwice_wystapien(Z)}
    poz = {z['id']: [(p['lista'], p['nr']) for p in z['pozycje']] for z in Z['zabiegi']}
    return kot, poz


def _alias(i, ind):
    return f'{ind}<span class="z-alias" id="{e(i)}"></span>'


# opis pod nazwą listy (poza nagłówkiem z PDF); ankieta – źródło z Aneksu nr 5 (Q5 a: pkt 2 lit. a–h, data z wyciągu)
OPIS_LISTY = {
    'ankieta': 'Lista zabiegów podlegających indywidualnej ocenie – Aneks nr 5 z %s, pkt 2 lit. a–h. Przy tych zabiegach całą składkę '
               'wycenia indywidualnie ubezpieczyciel na podstawie ankiety.' % DATA_ANEKSU,
    'lista-3': 'Aneks nr 5 tej listy nie zmienił – zmienił tylko listy nr 1 i 2. ' + ot.ZDANIE_LISTA_3_PELNA,
}


def przypis_pdf(p):
    """Q4 (WYJATKI_PDF): przypis z brzmieniem pozycji w PDF – na stronie nazwa poprawiona, obok brzmienie dokumentu."""
    if 'nazwa_pdf' not in p:
        return ''
    return (f' <span class="z-pdf" data-nazwa-pdf="{e(p["nazwa_pdf"])}">'
            f'{ty.esc("(w PDF programu: »%s«)" % p["nazwa_pdf"])}</span>')


def block_listy():
    kot, poz = _wystapienia()
    pierwsze = {z['id']: z['slug'] for z in Z['zabiegi']}
    out = []
    for l in Z['listy']:
        k, a = l['klucz'], l['kotwica']
        items = zm.pozycje_listy(Z, k)
        n = len(items)
        assert n == (l['liczba_pozycji'] or 0), (k, n)
        etyk = ' data-z-lista="lista nr %d"' % l['numer'] if l.get('numer') else ''
        dok = ' zlista--dokument' if not n else ''
        out.append(f'<section class="zlista{dok} glass glass--tint" id="{e(a)}" aria-labelledby="{e(a)}-tytul"{etyk}>')
        out += [_alias(d, '  ') for d in l.get('dawne_kotwice', [])]
        if a == zm.KOTWICA_WYCOFANYCH:  # aliasy slugów pozycji z archiwum wycofanych – prowadzą do sekcji listy nr 3 (#podologia)
            out += [_alias(w['slug'], '  ') for w in WYC['wycofane']]
        out.append('  <div class="zlista-head">')
        out.append('    <div class="zlista-title">')
        if l.get('numer'):
            m = re.match(r'(Załącznik nr \d+)\b', l['zalacznik'])
            assert m, l['zalacznik']
            out.append(f'      <p class="eyebrow">{ty.esc(m.group(1) + " · " + pozycji(n))}</p>')
        elif n:
            out.append(f'      <p class="eyebrow">{ty.esc("Aneks nr 5, pkt 2 · " + pozycji(n))}</p>')
        else:
            out.append('      <p class="eyebrow">Dokumenty programu</p>')
        out.append(f'      <h3 id="{e(a)}-tytul">{ty.esc(l["nazwa"])}</h3>')
        if k in OPIS_LISTY:
            out.append('      <p class="zlista-desc">%s</p>' % ty.esc(OPIS_LISTY[k]))
        out.append('    </div>')
        if l.get('dokument'):
            nr = ('&nbsp;nr&nbsp;%d' % l['numer']) if l.get('numer') else ''  # spacje twarde: „nr 2” i „nr 5” bez łamania (390 px)
            # „Aneks nr 5” tylko przy listach w brzmieniu aneksu (nr 1 i 2); lista nr 3 – Załącznik nr 3 bez zmian (Q1)
            aneks = ', Aneks&nbsp;nr&nbsp;5' if l['dokument'].endswith('-aneks-5.pdf') else ''
            out.append(f'    <p class="zlista-doc"><a class="link-lux" href="{e(l["dokument"])}">Pobierz listę{nr} (PDF{aneks})</a></p>')
        elif k == 'ankieta':   # Q5 c: pusty wzór ankiety tylko po zalogowaniu – zdanie z odnośnikiem do logowania, nie do pliku
            out.append('    <p class="zlista-doc zlista-doc--strefa" id="ankieta-wzor">%s</p>' % ty.html(ot.ZDANIE_WZOR_ANKIETY))
        out.append('  </div>')
        if n:
            litery = l.get('numeracja') == 'litery'
            co = ('listy nr %d' % l['numer']) if l.get('numer') else ('%s–%s' % (items[0][0], items[-1][0]))
            out.append('  <details class="zdetails" open>')
            out.append(f'    <summary><span>{ty.esc("Pozycje " + co)} (<span data-z-ile>{n}</span>)</span></summary>')
            out.append('    <ol class="zlist"%s>' % (' type="a"' if litery else ''))
            for idx, (nr, nazwa, z) in enumerate(items, 1):
                kotw = kot[(z['id'], k)]
                poz_k = next(p for p in z['pozycje'] if p['lista'] == k)
                aliasy = ''.join(f'<span class="z-alias" id="{e(s)}"></span>' for s in z.get('dawne_slugi', []) if kotw == pierwsze[z['id']])
                znak = f'{nr})' if litery else f'{nr}.'
                inne = ''
                for lst, nr2 in poz[z['id']]:
                    if lst != k:
                        inne += (f' <a class="z-inna" href="#{e(kot[(z["id"], lst)])}">także na liście nr&nbsp;{L[lst]["numer"]}, '
                                 f'poz.&nbsp;{nr2}</a>')
                dawne = '|'.join(zm.aliasy_wyszukiwania(z)) if litery else ''   # Q5 a: dawne brzmienia a–h – tylko dla filtra
                atr_dawne = f' data-aliasy="{e(dawne)}"' if dawne else ''
                out.append(f'      <li id="{e(kotw)}" value="{idx if litery else nr}"{atr_dawne}>{aliasy}<span class="z-nr">{znak}</span> '
                           f'<span class="z-name">{lamanie(ty.esc(nazwa))}</span>{przypis_pdf(poz_k)}{inne}</li>')
            out.append('    </ol>')
            out.append('    <p class="zback"><a class="link-quiet" href="#zabiegi">Wróć na początek listy</a></p>')
            out.append('  </details>')
        out.append('</section>')
    return out


def block_rules():
    zdania = [
        eh(ot.reguly_kategorii(zabiegi=False)),   # warunek o zabiegu z innej listy (D50) mówi następny punkt – reguła w widoku raz
        eh(ot.ZASADA_JEDNEJ_LISTY),   # D47 (18.11.2026), D50 (22.12.2026) – jedno brzmienie zasady jednej listy (oc_taryfa)
        '6–8&nbsp;osób wykonujących zabiegi – składka z&nbsp;taryfy wyższa o&nbsp;%s (ochrona prawna +%d&nbsp;zł bez tej dopłaty).'
        % (ot.doplata_proc(), T['ochrona_prawna']['skladka']),
        'Więcej niż 8&nbsp;osób wykonujących zabiegi – wycena indywidualna na podstawie ankiety ERGO Hestii.',   # Q11 (22.12.2026)
        'Zabiegi wymagające ankiety ERGO Hestii – cała składka do indywidualnej wyceny.',
        eh(ot.regula_bez_dzialalnosci()),   # Q14 (3/3): wariant bez działalności gospodarczej – cena, suma, zakres list, a–h (oc_taryfa)
    ]
    return ['<ul>'] + [f'  <li>{ty.html(s)}</li>' for s in zdania] + ['</ul>']


def block_taryfa():
    return ot.tabela_taryfy('Taryfa OC dla branży beauty')


def block_clause():
    out = ['<header class="clause-head">',
           '  <p class="clause-label">Pełna treść klauzuli</p>',
           f'  <h3 id="klauzula-tytul">{ty.esc(K["tytul"])}</h3>']
    out.append('</header>')
    out.append('<ol class="clause-text">')
    for p in K['punkty']:
        if p.get('wyliczenie'):
            out.append(f'  <li>{ty.esc(p["tekst"])}')
            out.append('    <ul>')
            out += [f'      <li>{ty.esc(w)}</li>' for w in p['wyliczenie']]
            out.append('    </ul>')
            out.append('  </li>')
        else:
            out.append(f'  <li>{ty.esc(p["tekst"])}</li>')
    out.append('</ol>')
    out.append('<p class="clause-foot">%s</p>' % ty.esc('Klauzula do programu ubezpieczenia OC dla branży beauty nr %s (ERGO Hestia). '
                                                     'Pozostałe postanowienia umowy określają Warunki Ubezpieczenia programu.' % Z['program']['numer_programu']))
    return out


def block_faq():
    return [f'<details id="pytanie-{i}"><summary>{ty.esc(q)}</summary>{a}</details>' for i, (q, a, _) in enumerate(FAQ, 1)]


def home_node(suffix, keys):
    g = H.get('@graph', [])
    n = next(x for x in g if x.get('@id') == 'https://beautypolisa.eu/#' + suffix)
    return {k: n[k] for k in keys if k in n}


def faq_page():
    return {'@type': 'FAQPage', '@id': URL + '#faq', 'url': URL, 'inLanguage': 'pl-PL', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, _, t in FAQ]}


def schema_faq_text():
    """snippets/schema-faq-oc-beauty.json – ten sam FAQPage co w GEN:jsonld (samodzielny dokument z @context)."""
    return json.dumps({'@context': 'https://schema.org', **faq_page()}, ensure_ascii=False, indent=2) + '\n'


def block_jsonld():
    service = {k: v for k, v in S.items() if k != '@context'}
    org = home_node('organization', ('@type', '@id', 'name', 'legalName', 'alternateName', 'description', 'url', 'identifier', 'address'))
    agency = home_node('agency', ('@type', '@id', 'name', 'alternateName', 'description', 'url', 'address', 'parentOrganization'))
    assert '11229690/A' in json.dumps(org) and 'broker' not in json.dumps([org, agency])
    assert service['@id'] == URL + '#service' and 'broker' not in json.dumps(service)
    graph = [
        {'@type': 'WebPage', '@id': URL + '#webpage', 'url': URL, 'inLanguage': 'pl-PL',
         'name': 'OC dla branży beauty (ERGO Hestia) | BeautyPolisa',
         'description': OPIS_STRONY,
         'breadcrumb': {'@id': URL + '#breadcrumb'}, 'mainEntity': {'@id': URL + '#service'},
         'publisher': {'@id': 'https://beautypolisa.eu/#organization'}},
        {'@type': 'BreadcrumbList', '@id': URL + '#breadcrumb', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Strona główna', 'item': 'https://beautypolisa.eu/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Ubezpieczenia', 'item': 'https://beautypolisa.eu/ubezpieczenia'},
            {'@type': 'ListItem', 'position': 3, 'name': 'OC dla branży beauty', 'item': URL}]},
        service,
        org,
        agency,
        faq_page(),
    ]
    doc = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=1).replace('</', '<\\/')
    return ['<!-- JSON-LD: WebPage, BreadcrumbList, Service (= snippets/schema-produkt-oc-beauty.json, bez „broker”), Organization i InsuranceAgency '
            '(minimalne węzły z snippets/schema-home.json – cel odwołań publisher/offeredBy), FAQPage (= widoczne pytania '
            '= snippets/schema-faq-oc-beauty.json, oba z snippets/faq-oc-beauty.json) -->',
            '<script type="application/ld+json">'] + doc.split('\n') + ['</script>']


BLOCKS = {'jsonld': block_jsonld, 'zabiegi-skok': block_jump, 'zabiegi': block_listy,
          'zabiegi-reguly': block_rules, 'taryfa': block_taryfa, 'klauzula': block_clause, 'faq': block_faq}
# data-gen="…" → liczba pozycji listy; minimalna liczba znaczników na stronie
LICZNIKI = {'liczba-lista-1': ('lista-1', 2), 'liczba-lista-2': ('lista-2', 2), 'liczba-lista-3': ('lista-3', 2), 'liczba-ankieta': ('ankieta', 1)}


def inject(src):
    for name, fn in BLOCKS.items():
        pat = re.compile(r'([ \t]*)<!-- GEN:' + re.escape(name) + r'(?: [^>]*)? -->.*?<!-- /GEN:' + re.escape(name) + r' -->', re.S)
        m = pat.search(src)
        if not m:
            sys.exit(f'brak znacznika GEN:{name}')
        ind = m.group(1)
        body = '\n'.join(ind + line for line in fn())
        new = f'{ind}<!-- GEN:{name} (wygenerowane – narzedzia/makiety/gen_oc_beauty.py; nie edytować ręcznie) -->\n{body}\n{ind}<!-- /GEN:{name} -->'
        src = src[:m.start()] + new + src[m.end():]
    if 'data-gen="liczba-zabiegow"' in src:
        sys.exit('na stronie został znacznik data-gen="liczba-zabiegow" (wersja 1 listy) – zastąp go liczbą pozycji listy: '
                 + ', '.join('data-gen="%s"' % k for k in LICZNIKI))
    for dg, (lst, minimum) in LICZNIKI.items():
        src, k = re.subn(r'(<[a-z]+ data-gen="%s">)[^<]*(</[a-z]+>)' % dg, lambda m: f'{m.group(1)}{LICZBY[lst]}{m.group(2)}', src)
        if k < minimum:
            sys.exit(f'za mało znaczników data-gen="{dg}" ({k}, minimum {minimum})')
    # data-gen="pozycje-<lista>" – słowo „pozycja” w formie uzgodnionej z liczbą pozycji tej listy (np. tekst dla czytnika ekranu
    # po „49 + 63 + 41” w hero: rzeczownik uzgadnia się z ostatnią liczbą – „41 pozycji”)
    for lst, n in LICZBY.items():
        src = re.sub(r'(<[a-z]+ data-gen="pozycje-%s"[^>]*>)[^<]*(</[a-z]+>)' % re.escape(lst),
                     lambda m, n=n: f'{m.group(1)} {plural(n, "pozycja", "pozycje", "pozycji")}{m.group(2)}', src)
    # Q14 (3/3): najniższa składka OC, zakres sum i cena wariantu bez działalności w tekstach pisanych ręcznie (hero) – z taryfy
    # (oc_taryfa.DATA_GEN: OC ogólnie „od 350 zł”, OC gabinetu „od 400 zł”, sumy „50 000–300 000 zł”, wariant „350 zł rocznie, suma …”)
    try:
        src = ot.wypelnij_data_gen(src, DATA_GEN_MIN)
    except ValueError as x:
        sys.exit('oc-beauty.html: %s' % x)
    return src


# data-gen (oc_taryfa.DATA_GEN) → minimalna liczba elementów na stronie OC: lead i figura w hero, OC gabinetu w leadzie, sumy, wariant w nocie
# i warunek stałości składki w leadzie sekcji taryfy (oc-stala – Q6); limit ochrony prawnej w akapicie i w fakcie sekcji #ochrona-prawna (op-limit – Q8)
DATA_GEN_MIN = {'oc-od': 2, 'oc-gabinet-od': 1, 'oc-sumy': 1, 'bd-cena': 1, 'oc-stala': 1, 'op-limit': 2}


def init():
    mk = (V3 / 'makieta-v3.html').read_text(encoding='utf-8')
    a = mk.index('/* ---------- fonty zastępcze')
    b = mk.index('/* ---------- prolog: hero')
    base = mk[a:b].rstrip() + '\n'
    used = sorted(set(re.findall(r'href="#(lux-[a-z-]+)"', TEMPLATE.read_text(encoding='utf-8'))))
    syms = [re.search(r'^\s*<symbol id="' + u + r'".*?</symbol>$', mk, re.M | re.S).group(0) for u in used]
    sprite = ('<svg class="sprite" xmlns="http://www.w3.org/2000/svg" width="0" height="0" aria-hidden="true" focusable="false">\n'
              '  <!-- BeautyPolisa v3 – ikony old money (kopie symboli z makieta-v3.html, tylko używane tutaj). -->\n'
              + '\n'.join(syms) + '\n</svg>')
    t = TEMPLATE.read_text(encoding='utf-8').replace('/*@@BASE_CSS@@*/', base).replace('<!--@@SPRITE@@-->', sprite)
    return t


def bloki(src):
    """{nazwa: treść} bloków GEN:* na stronie."""
    return dict(re.findall(r'<!-- GEN:([a-z-]+)(?: [^>]*)? -->\n(.*?)<!-- /GEN:\1 -->', src, flags=re.S))


def check(src):
    ids = re.findall(r'\sid="([^"]+)"', src)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    assert not dup, f'powtórzone id: {dup}'
    idset = set(ids)
    # kotwice: wystąpienia, dawne slugi, sekcje i ich dawne kotwice, slugi wycofanych
    wymagane = [k for _, _, k in zm.kotwice_wystapien(Z)] + [s for z in Z['zabiegi'] for s in z.get('dawne_slugi', [])]
    wymagane += [l['kotwica'] for l in Z['listy']] + [d for l in Z['listy'] for d in l.get('dawne_kotwice', [])]
    wymagane += [w['slug'] for w in WYC['wycofane']]
    brak = [k for k in wymagane if k not in idset]
    assert not brak, f'brak kotwic na stronie: {brak}'
    # K2: aliasy bez hidden (inaczej przeglądarka nie przewinie do #fragmentu)
    assert not re.search(r'<span class="z-alias"[^>]*\shidden', src), 'alias kotwicy z atrybutem hidden'
    B = bloki(src)
    # listy 1:1: kolejność, numery i brzmienie pozycji = JSON (= PDF, check_zabiegi_pdf.py)
    for l in Z['listy']:
        sek = re.search(r'<section class="zlista[^"]*"[^>]* id="%s"[^>]*>(.*?)</section>' % re.escape(l['kotwica']), B['zabiegi'], re.S)
        assert sek, l['kotwica']
        li = re.findall(r'<li id="[^"]+" value="(\d+)"(?: data-aliasy="[^"]*")?>(?:<span class="z-alias"[^>]*></span>)*<span class="z-nr">([^<]+)</span> '
                        r'<span class="z-name">((?:[^<]|<wbr>)*)</span>', sek.group(1))
        ocz = [(str(i if isinstance(nr, str) else nr), (f'{nr})' if isinstance(nr, str) else f'{nr}.'), lamanie(ty.esc(n)))
               for i, (nr, n, _) in enumerate(zm.pozycje_listy(Z, l['klucz']), 1)]
        assert li == ocz, f'lista {l["klucz"]}: pozycje na stronie ≠ JSON'
        # Q4: przypis z brzmieniem PDF przy pozycjach z nazwa_pdf (i tylko przy nich)
        for _, _, z in zm.pozycje_listy(Z, l['klucz']):
            p = next(q for q in z['pozycje'] if q['lista'] == l['klucz'])
            ma = f'data-nazwa-pdf="{e(p["nazwa_pdf"])}">{ty.esc("(w PDF programu: »%s«)" % p["nazwa_pdf"])}</span>' if 'nazwa_pdf' in p else None
            if ma:
                assert ma in sek.group(1), f'Q4: brak przypisu „w PDF programu” przy {z["id"]}'
        assert sek.group(1).count('class="z-pdf"') == sum(1 for _, _, z in zm.pozycje_listy(Z, l['klucz'])
                                                         for p in z['pozycje'] if p['lista'] == l['klucz'] and 'nazwa_pdf' in p)
        assert 'bp-termin' not in sek.group(1), f'lista {l["klucz"]}: oznaczenie pojęcia w nazwie pozycji (K3)'
        # Q5 a: dawne brzmienia pozycji a–h (nazwa_crm, dawne_nazwy) w data-aliasy – tylko w sekcji ankiety, każda pozycja
        al = re.findall(r'<li id="[^"]+" value="\d+" data-aliasy="([^"]*)">', sek.group(1))
        ocz_al = ['|'.join(zm.aliasy_wyszukiwania(z)) for _, _, z in zm.pozycje_listy(Z, l['klucz'])] if l['klucz'] == 'ankieta' else []
        assert [html.unescape(a) for a in al] == [a for a in ocz_al if a], f'lista {l["klucz"]}: data-aliasy ≠ dawne brzmienia (Q5 a)'
    # Q5 a: źródło pozycji a–h – Aneks nr 5 z datą i punktem z wyciągu
    assert ty.esc(OPIS_LISTY['ankieta']) in B['zabiegi'], 'Q5: brak opisu źródła pozycji a–h (Aneks nr 5, pkt 2 lit. a–h)'
    # Q5 c: zdanie o pustym wzorze ankiety w nagłówku sekcji #ankieta (odnośnik tylko do logowania); strona nie linkuje pliku ankiety
    sek_a = re.search(r'<section class="zlista[^"]*" id="ankieta".*?</section>', B['zabiegi'], re.S)
    wz = re.search(r'<p class="zlista-doc zlista-doc--strefa" id="ankieta-wzor">(.*?)</p>', sek_a.group(0) if sek_a else '', re.S)
    assert wz and wz.group(1) == ty.html(ot.ZDANIE_WZOR_ANKIETY) and re.findall(r'href="([^"]+)"', wz.group(1)) == [ot.LOGOWANIE_STREFY], \
        'Q5 c: brak zdania o pustym wzorze ankiety (odnośnik do logowania) w sekcji #ankieta'
    assert src.count('id="ankieta-wzor"') == 1, 'Q5 c: zdanie o pustym wzorze ankiety – dokładnie raz'
    pdf_ank = [u for u in re.findall(r'(?:href|src|action|data-[\w-]+)\s*=\s*["\']([^"\']*)["\']', src) if re.search(r'ankiet[^/]*\.pdf', u, re.I)]
    assert not pdf_ank and 'ankieta-oceny-ryzyka' not in src, 'Q5 c: strona publiczna linkuje plik ankiety: %s' % pdf_ank
    assert 'data-syn' not in src and 'z-via' not in src, 'lista 1:1: bez synonimów'
    # klauzula słowo w słowo (z polską typografią – twarde spacje nie zmieniają brzmienia)
    for p in K['punkty']:
        assert ty.esc(p['tekst']) in src
        for w in p.get('wyliczenie', []):
            assert ty.esc(w) in src
    # zakazane frazy (6.8, K7) w blokach generatora; wyjątki: dawne brzmienia ankiety, nazwy z archiwum wycofanych
    wyjatki = zm.wyjatki_fraz(Z, WYC)
    traf = [(n, t) for n, b in B.items() for t in sprawdz(tekst_html(b), wyjatki)]
    assert not traf, '\n'.join(raport('oc-beauty.html GEN:' + n, [t]) for n, t in traf)
    # cała strona – słowa, których nie było już przed Aneksem nr 5 (dawny zestaw)
    for bad in ('orientacyjn', 'szacunkow', 'poglądow', 'przykładowa składka', 'polecamy', 'najlepszy wybór', 'rekomendacj',
                'najczęściej wybier'):
        assert bad not in src.lower(), bad
    # opis strony: meta description i og:description = WebPage.description w GEN:jsonld
    for wz in (r'<meta name="description" content="([^"]*)">', r'<meta property="og:description" content="([^"]*)">'):
        mm = re.search(wz, src)
        assert mm and html.unescape(mm.group(1)) == OPIS_STRONY, 'opis strony (%s) ≠ OPIS_STRONY w generatorze' % wz[:30]
    assert len(OPIS_STRONY) <= 155, 'opis strony: %d znaków, limit 155 (04, rozdz. 2)' % len(OPIS_STRONY)
    # K12 (rozstrzygnięcie): pierwsze zdanie komunikatu CRM o zabiegach z innej listy – dosłownie w sekcji list zabiegów
    tekst = html.unescape(re.sub(r'<[^>]+>', '', src)).replace('\u00a0', ' ')
    assert ot.zdanie_z_innej_listy() in tekst, 'K12: brak zdania CRM o zabiegach z innej listy'
    # D47: zasada jednej listy dosłownie w zasadach pod listami i w FAQ (widoczne pytania i FAQPage)
    for blok_ in ('zabiegi-reguly', 'faq'):
        assert ot.ZASADA_JEDNEJ_LISTY in html.unescape(re.sub(r'<[^>]+>', '', B[blok_])).replace('\u00a0', ' '), 'D47: brak zasady jednej listy w GEN:%s' % blok_
    assert any(ot.ZASADA_JEDNEJ_LISTY in t for _, _, t in FAQ), 'D47: brak zasady jednej listy w FAQPage'
    # FAQ: widoczne pytania = FAQPage
    assert len(re.findall(r'<details id="pytanie-\d+">', B['faq'])) == len(F['pytania'])
    # Q8 (decyzja zleceniodawcy z 22.12.2026): limit ochrony prawnej w sekcji #ochrona-prawna (akapit i fakt „Suma ubezpieczenia”), w FAQ
    # i w FAQPage – kwota z taryfy; dopłata w sekcji = taryfa; dosłowna treść klauzuli limitu nie podaje (D30)
    op = re.search(r'<section[^>]* id="ochrona-prawna".*?<!-- GEN:klauzula', src, re.S)
    opt = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', op.group(0) if op else '')).replace(NB, ' '))
    assert 'za %s rocznie. %s' % (ot.zl(T['ochrona_prawna']['skladka']).replace(NB, ' '), ot.ZDANIE_LIMITU_OP) in opt, \
        'Q8: akapit sekcji #ochrona-prawna bez zdania „%s” po cenie klauzuli (oc_taryfa.ZDANIE_LIMITU_OP)' % ot.ZDANIE_LIMITU_OP
    assert '<dt>Suma ubezpieczenia</dt><dd>do&nbsp;<span data-gen="op-limit">%s</span></dd>' % eh(ot.zl(T['ochrona_prawna']['limit'])) in src, \
        'Q8: fakt „Suma ubezpieczenia” bez „do %s”' % ot.LIMIT_OP
    assert any(ot.ZDANIE_LIMITU_OP in t for q, _, t in FAQ if q.startswith('Czym jest klauzula ochrony prawnej')), 'Q8: FAQ o klauzuli bez limitu ({op.limit})'
    assert ot.LIMIT_OP not in strip_tags(B['klauzula']), 'Q8, D30: limit dopisany do dosłownej treści klauzuli'
    # Q14 (3/3, decyzje zleceniodawcy z 21.12.2026): wariant bez działalności gospodarczej na stronie OC – tabela wariantu w GEN:taryfa
    # (nazwa słowami Aneksu, suma, składka, składka z ochroną prawną = taryfa), zdanie w zasadach pod listami, pytanie FAQ (= FAQPage) i cena
    # w FAQ „Ile kosztuje…”; najniższa składka OC w tekstach ręcznych z data-gen (bez „od 400 zł” poza OC gabinetu)
    tb = re.search(r'<div class="table-scroll tariff-bd"[^>]*>(.*?)</div>', B['taryfa'], re.S)
    assert tb, 'Q14: brak tabeli wariantu bez działalności w GEN:taryfa'
    tbt = html.unescape(re.sub(r'<[^>]+>', ' ', tb.group(1))).replace(NB, ' ')
    BD = ot.BEZ_DZIALALNOSCI
    for o in (BD['nazwa'].replace('/', '/ '), ot.suma_pelna(BD['suma']).replace(NB, ' '), '%d zł' % BD['skladka'], '%d zł' % ot.KWOTA_BEZ_DZIALALNOSCI_OP):
        assert o in re.sub(r'/\s+', '/ ', re.sub(r'\s+', ' ', tbt)), 'Q14: tabela wariantu bez „%s” (taryfa-oc-beauty.json → bez_dzialalnosci)' % o
    reg = html.unescape(re.sub(r'<[^>]+>', '', B['zabiegi-reguly'])).replace(NB, ' ')
    assert ot.regula_bez_dzialalnosci() in reg, 'Q14: brak zdania o wariancie bez działalności w zasadach pod listami'
    pyt = [q for q, _, _ in FAQ]
    assert ot.PYTANIE_FAQ_BEZ_DZIALALNOSCI in pyt and pyt[-1] == ot.PYTANIE_FAQ_BEZ_DZIALALNOSCI, \
        'Q14: pytanie FAQ o wariant bez działalności – ostatnie (dawne kotwice #pytanie-1…5 bez zmian)'
    odp_bd = FAQ[-1][2]
    for k in ('cena', 'ochrona', 'zakres', 'kalkulator', 'doradca'):
        assert ot.TEKSTY_BEZ_DZIALALNOSCI[k] in odp_bd, 'Q14: odpowiedź FAQ o wariant bez działalności bez zdania „%s” (oc_taryfa)' % k
    assert ot.DLA_KOGO_BEZ_DZIALALNOSCI in odp_bd, 'Q14: odpowiedź FAQ bez nazwy wariantu słowami Aneksu nr 5 pkt 3'
    koszt = next(t for q, _, t in FAQ if q.startswith('Ile kosztuje'))
    assert ot.ZDANIE_CENY_BEZ_DZIALALNOSCI in koszt and ot.DLA_KOGO_BEZ_DZIALALNOSCI in koszt, \
        'Q14: FAQ „Ile kosztuje…” bez ceny wariantu bez działalności (oc_taryfa.ZDANIE_CENY_BEZ_DZIALALNOSCI)'
    widoczny = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<(script|style)\b.*?</\1>', '', src, flags=re.S))).replace(NB, ' ')
    for m in re.finditer(r'od (\d[\d ]*) zł', widoczny):
        kw = int(m.group(1).replace(' ', ''))
        if kw == ot.SKLADKA_OD_GABINETU:   # „od 400 zł” – tylko wyraźnie o OC gabinetu (zdanie z „gabinet”)
            zd = widoczny[max(0, widoczny.rfind('.', 0, m.start()) + 1):widoczny.find('.', m.end()) + 1]
            assert re.search(r'[Gg]abinet', zd), 'Q14: „od %d zł” poza zdaniem o OC gabinetu: %r' % (kw, zd.strip()[:160])


def main():
    if '--check' in sys.argv:  # suchy przebieg (dawniej kontrola/oc/gen_dry.py): te same inject() i check(), bez zapisu
        old = PAGE.read_text(encoding='utf-8')
        new = inject(old)
        check(new)
        if new != old:
            import difflib
            for line in list(difflib.unified_diff(old.splitlines(), new.splitlines(), 'oc-beauty.html', 'wygenerowane', lineterm='', n=0))[:40]:
                print(line)
        sf_old = SCHEMA_FAQ.read_text(encoding='utf-8') if SCHEMA_FAQ.is_file() else ''
        if sf_old != schema_faq_text():
            print('RÓŻNICA: snippets/schema-faq-oc-beauty.json ≠ FAQ z faq-oc-beauty.json')
        ok = new == old and sf_old == schema_faq_text()
        print('OK' if ok else 'RÓŻNICA – uruchom bez --check')
        sys.exit(0 if ok else 1)
    src = init() if '--init' in sys.argv else PAGE.read_text(encoding='utf-8')
    src = inject(src)
    check(src)
    PAGE.write_text(src, encoding='utf-8')
    SCHEMA_FAQ.write_text(schema_faq_text(), encoding='utf-8')
    print('OK', PAGE, len(src), 'B;', SCHEMA_FAQ.name, '– FAQPage', len(FAQ), 'pytań')


if __name__ == '__main__':
    main()
