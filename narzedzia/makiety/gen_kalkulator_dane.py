#!/usr/bin/env python3
"""Generuje w makieta-v3.html bloki kalkulatora OC z plików źródłowych (bez ręcznego przepisywania):
  <!-- gen:zabiegi-data -->   <script type="application/json" id="zabiegi-data"> z snippets/zabiegi-oc-beauty.json (wersja 2):
                             tablica w kolejności pliku – pozycje list nr 1, 2 i 3: {id, slug, nazwa, listy:["lista-1","lista-2"]}
                             (+ nazwa_pdf przy udokumentowanym wyjątku od brzmienia PDF – Q4, wyszukiwarka szuka też po nim),
                             pozycje ankiety: {id, slug, nazwa, ankieta:"a"…"h", aliasy:[…]} – nazwa = brzmienie Aneksu nr 5 pkt 2
                             (Q5 a, 21.12.2026), aliasy = dawne brzmienia (nazwa_crm z CRM i dawne_nazwy sprzed Aneksu;
                             zabiegi_model.aliasy_wyszukiwania) – wyszukiwarka znajduje pozycję także po nich
  <!-- gen:taryfa-data -->    <script type="application/json" id="taryfa-data"> = snippets/taryfa-oc-beauty.json bez pól $comment,
                             teksty_crm i opisów źródeł (zrodlo, limit_zrodlo – ścieżki kodu CRM)
                             (stawki, dopłata, ochrona prawna, rodzaje, osoby, pytania, powody, komunikaty)
  <!-- gen:oc-skladka -->     <script> z treścią snippets/oc-skladka.js (globalny OcSkladka – ta sama funkcja co w testach)
  <!-- gen:taryfa -->         tabela „Pełna taryfa OC” i nota pod nią (oc_taryfa.py – ta sama co GEN:taryfa na oc-beauty.html)
  <!-- gen:klauzula -->       tytuł + <ol> 12 punktów (wyliczenia jako <ul>) z snippets/klauzula-ochrona-prawna.json
Pola kalkulatora (krok 4 planu „OC beauty po Aneksie nr 5”, rozdz. 2) – generowane, gdy w makiecie są ich znaczniki:
  <!-- gen:kalk-dzialalnosc -->  pierwsze pytanie (Q14 – Aneks nr 5 pkt 3, decyzje zleceniodawcy z 21.12.2026): legenda
                             oc_taryfa.PYTANIE_DZIALALNOSC i 2 pola radio name="dzialalnosc" (tak / nie = pole dzialalnosc w OcSkladka,
                             id d-tak / d-nie), bez zaznaczenia domyślnego; fieldset#kalk-dzialalnosc stoi w formularzu przed rodzajami (asercja)
  <!-- gen:kalk-bez-dzialalnosci --> opis wariantu bez działalności gospodarczej w div#bez-dzialalnosci (w fieldsecie pytania, za polami):
                             nazwa (słowami Aneksu – taryfa), zdanie ceny (350 zł rocznie, suma gwarancyjna 50 000 zł), ochrona prawna
                             (+92 zł, razem 442 zł), zakres list (nr 1 i 2; lista nr 3 – poza wariantem; a–h – ankieta i wycena indywidualna)
                             w spanach z id (skrypt kalkulatora bierze z nich zdania do wyniku i do #zab-wariant) i neutralne odesłanie do
                             doradcy (#kontakt, temat OC); teksty – oc_taryfa.tekst_bez_dzialalnosci, kwoty – taryfa-oc-beauty.json; bez JS
                             widoczny (bez atrybutu hidden – asercja), ze skryptem – po odpowiedzi „Nie”
  <!-- gen:kalk-rodzaje -->   legenda (pytanie APK z CRM) i 6 pól checkbox name="rodzaj" (klucze i etykiety z taryfy = CRM, id r-<klucz>),
                             bez zaznaczenia domyślnego; pod nimi p#rodzaje-zasada – zasada jednej listy (D47, oc_taryfa.ZASADA_JEDNEJ_LISTY),
                             opis grupy (fieldset aria-describedby="rodzaje-zasada" – asercja)
  <!-- gen:kalk-osoby -->     legenda (pytanie APK z CRM – 1:1), pod nią p#osoby-podpowiedz – kogo nie liczyć (Q10 z 22.12.2026: „liczymy tylko
                             osoby zabiegowe a nie recepcję czy sprzątające”; taryfa-oc-beauty.json → pytania.osoby_podpowiedz, CRM dopisku nie
                             ma), opis grupy (fieldset aria-describedby="osoby-podpowiedz" – asercja), i 3 pola radio name="osoby"
                             (1-5, 6-8, 9+), bez zaznaczenia domyślnego
  <!-- gen:kalk-sumy -->      3 pola radio name="suma" (100000, 200000, 300000; etykiety pełną kwotą „100 000 zł” – Q9), druga linia kafelka span#kw-<suma>
                             (kwotę wpisuje skrypt), bez zaznaczenia domyślnego i bez plakietek (P9)
  <!-- gen:kalk-ankieta -->   8 pól checkbox name="ankieta" (value = id g4-xx, litery a)–h), brzmienie Aneksu nr 5 pkt 2 z JSON
                             (Q5 a; do leadu idą id – serwer zamienia je na nazwa_crm, brzmienie ZABIEGI_ANKIETA w CRM)
  <!-- gen:kalk-ankieta-info --> zdanie o ankiecie i wymagane dokumenty – dosłownie z CRM (teksty_crm, uwaga K16, oc_taryfa.teksty_crm)
  <!-- gen:kalk-ankieta-wzor --> pod pozycjami a–h (w #ankieta-pozycje, za #ankieta-info – widoczne razem z pozycjami, także bez JS): zdanie,
                             że pusty wzór ankiety ERGO Hestii pobierzesz po zalogowaniu w Strefie Klienta, z odnośnikiem do logowania
                             (00, Q5 c – decyzja zleceniodawcy 21.12.2026: plik tylko po zalogowaniu; strona publiczna nie linkuje PDF,
                             asercja; bez aria-live – #calc-status i podpowiedź list zdania nie powtarzają)
  <!-- gen:kalk-ankieta-nota --> nota wyniku p#calc-ankieta (ukryta – skrypt pokazuje ją przy każdej wycenie indywidualnej gabinetu, Q11
                             z 22.12.2026: „tak, wycena indywidualna w naszym programie to zawsze ankieta”): zdanie zależne od powodu – spany
                             #calc-ankieta-ankieta (pozycje a–h) i #calc-ankieta-osoby (więcej niż 8 osób), klucz = powodKlucz z OcSkladka –
                             i wspólne zdanie o e-mailu z osobistym linkiem; teksty – oc_taryfa.NOTY_ANKIETY i NOTA_ANKIETY_LINK. Skrypt bierze
                             ze spana „osoby” także zdanie przy kafelkach sum
  <!-- gen:faq-ankieta-dokumenty --> te same dokumenty w FAQ strony głównej
  <!-- gen:faq-zasada-listy --> zasada jednej listy (D47) w FAQ „Jak sprawdzić, czy mój zabieg jest na liście programu?”
Podpowiedź list pod chipami „Wybrane zabiegi” (p#zab-podpowiedz, aria-live) wypełnia skrypt kalkulatora z OcSkladka.podpowiedzList –
generator sprawdza, że pusty akapit stoi pod chipami; lead „Dla kogo” – zdanie zgodne z zasadą (bez „kolejne rodzaje możesz dodać
samodzielnie”).
Liczby pozycji list w tekstach ręcznych: <span data-gen="liczba-lista-1|liczba-lista-2|liczba-lista-3|liczba-ankieta">N</span> – z JSON.
Tryb przejściowy: dopóki w makiecie nie ma znacznika gen:kalk-rodzaje (stary układ kalkulatora z kafelkami grup), bloki pól są
pomijane, a teksty ręczne sprawdzane są według starego układu; od kroku 4 obowiązują wszystkie znaczniki i nowe teksty
(link „Listy zabiegów programu”, „Klauzula ochrony prawnej (+92 zł/rok)” z opisem i limitem, limit w stopce dialogu klauzuli i w FAQ
o ochronie prawnej – data-gen="op-limit" z taryfy, Q8,
zdanie CRM o zabiegach z innej listy – K12, kafelki „Dla kogo” z rodzajem działalności) oraz zakazane frazy w całej strefie
kalkulatora OC.
Podmienia wyłącznie treść między znacznikami (idempotentnie). Uruchom: python3 -I gen_kalkulator_dane.py [--check]
--check: nic nie zapisuje, kończy się kodem 1, gdy blok w makiecie różni się od wygenerowanego.
"""
import html, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import zabiegi_model as zm  # noqa: E402
import oc_taryfa as ot  # noqa: E402
import typografia as ty  # noqa: E402
from oc_frazy import sprawdz, tekst_html, raport  # noqa: E402

ROOT = str(pathlib.Path(__file__).resolve().parents[2] / 'docs/koncepcja')  # repozytorium/docs/koncepcja
PAGE = ROOT + '/design/v3/makieta-v3.html'
KLA = ROOT + '/snippets/klauzula-ochrona-prawna.json'
SKLADKA_JS = ROOT + '/snippets/oc-skladka.js'
NB = ' '
# ikony rodzajów działalności (plan 2.1); „Gabinet kosmetyczny” i „Salon masażu” – do dorysowania w kroku 4
IKONY = {'kosmetyczny': 'lux-gabinet-kosmetyczny', 'fryzjerski': 'lux-fryzjer', 'kosmetologiczny': 'lux-kosmetolog',
         'podologiczny': 'lux-podolog', 'masaz': 'lux-salon-masazu', 'tatuaz': 'lux-tatuazysta'}
BLOKI_POL = ('kalk-rodzaje', 'kalk-osoby', 'kalk-sumy', 'kalk-ankieta', 'kalk-ankieta-info', 'kalk-ankieta-wzor', 'faq-ankieta-dokumenty',
             'faq-zasada-listy', 'kalk-dzialalnosc', 'kalk-bez-dzialalnosci', 'kalk-ankieta-nota')
# Q5 c (21.12.2026): pusty wzór ankiety ERGO Hestii tylko po zalogowaniu w Strefie Klienta – strona publiczna linkuje logowanie, nie plik
LOGOWANIE = ot.LOGOWANIE_STREFY
# „Dla kogo” (decyzja zleceniodawcy 14.11.2026; trycholog i masażysta – uwagi zleceniodawcy 16.11.2026, 00 D46 e):
# ikona profilu → rodzaj działalności, który zaznacza kliknięcie kafelka
DLA_KOGO = {'lux-kosmetolog': 'kosmetologiczny', 'lux-fryzjer': 'fryzjerski', 'lux-podolog': 'podologiczny',
            'lux-linergistka': 'kosmetologiczny', 'lux-stylistka-paznokci': 'kosmetyczny', 'lux-tatuazysta': 'tatuaz',
            'lux-trycholog': 'kosmetyczny', 'lux-masazysta': 'masaz'}


SEP_PRZYKLADOW = '; '


def rozbij_przyklady(t, nazwy):
    """Przykłady zabiegów „A; B” → lista nazw pozycji. Separator – średnik (weryfikacja 17.11.2026): nazwa pozycji może sama mieć
    przecinek („Masaż manualny ciała, w tym masaż głowy i twarzy; Masaż kobido” – przy przecinku czytało się to jak trzy pozycje).
    None – pusty tekst albo element spoza podanych nazw pozycji."""
    czesci = t.split(SEP_PRZYKLADOW) if t else []
    return czesci if czesci and all(c in nazwy for c in czesci) else None


def esc(s):
    return html.escape(s, quote=False)


def eh(s):
    return html.escape(s, quote=True).replace(NB, '&nbsp;')


def sierotki(h):
    """Polska typografia fragmentu HTML (wspólny moduł typografia.py: twarde spacje po jednoliterowych wyrazach – także kilku
    z rzędu – w „12 miesięcy”, „5 osób”, „nr 5”, przed półpauzą; raport 16, 3.1)."""
    return ty.html(h)


def wcinaj(linie, ind):
    return '\n'.join(' ' * ind + l for l in linie)


def dane_json(obj, el_id):
    body = json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')  # nic nie zamknie <script>
    return '<script type="application/json" id="%s">\n%s\n</script>' % (el_id, body)


def zabiegi_block(J):
    rows = []
    for z in J['zabiegi']:
        lst = [p['lista'] for p in z['pozycje']]
        item = {'id': z['id'], 'slug': z['slug'], 'nazwa': z['nazwa']}
        if lst == ['ankieta']:
            item['ankieta'] = z['pozycje'][0]['nr']
            if zm.aliasy_wyszukiwania(z):  # Q5 a: dawne brzmienia (CRM, sprzed Aneksu) – wyszukiwarka znajduje pozycję także po nich
                item['aliasy'] = zm.aliasy_wyszukiwania(z)
        else:
            assert set(lst) <= {'lista-1', 'lista-2', 'lista-3'}, (z['id'], lst)
            item['listy'] = lst
            pdf = sorted({p['nazwa_pdf'] for p in z['pozycje'] if 'nazwa_pdf' in p})
            if pdf:  # Q4 (WYJATKI_PDF): brzmienie z PDF – wyszukiwarka znajduje pozycję także po nim
                item['nazwa_pdf'] = pdf[0]
        rows.append(json.dumps(item, ensure_ascii=False, separators=(',', ':')))
    body = '[\n' + ',\n'.join(rows) + '\n]'
    body = body.replace('<', '\\u003c')  # nic nie zamknie <script> przedwcześnie
    return '<script type="application/json" id="zabiegi-data">\n' + body + '\n</script>'


def bez_komentarzy(o):
    if isinstance(o, dict):
        return {k: bez_komentarzy(v) for k, v in o.items() if k != '$comment'}
    if isinstance(o, list):
        return [bez_komentarzy(v) for v in o]
    return o


# Pola taryfy, których skrypt kalkulatora nie używa, a które nie powinny trafić do publicznego źródła strony: zdania CRM w całości
# (teksty_crm – z końcówką o ekranie CRM i polem {termin}; strony biorą je przetworzone z oc_taryfa.teksty_crm) i opisy źródeł
# (zrodlo, limit_zrodlo – ścieżki i nazwy stałych w kodzie CRM).
POMIN_W_DANYCH = {'teksty_crm'}


def bez_zrodel(o):
    if isinstance(o, dict):
        return {k: bez_zrodel(v) for k, v in o.items() if k not in POMIN_W_DANYCH and not k.endswith('zrodlo')}
    if isinstance(o, list):
        return [bez_zrodel(v) for v in o]
    return o


def taryfa_data_block():
    blok = dane_json(bez_zrodel(bez_komentarzy(ot.T)), 'taryfa-data')
    for zakazane in ('crmaura', '.svelte', 'program.ts', '{termin}', 'nową składkę widzisz'):
        assert zakazane not in blok, 'taryfa-data: %s w publicznym źródle strony' % zakazane
    return blok


def oc_skladka_block():
    src = open(SKLADKA_JS, encoding='utf-8').read().rstrip('\n')
    assert '</script' not in src.lower()
    return ('<!-- = snippets/oc-skladka.js (wycena jak w CRM: skladkaProgramu, wycenaNowej; kategoria taryfy – reguły D45 i D50, odstępstwo od kategoriaZRodzajow; powód przy więcej niż 8 osobach – Q10) – globalny OcSkladka -->\n'
            '<script>\n' + src + '\n</script>')


def taryfa_block():
    return '\n'.join('        ' + l for l in ot.tabela_taryfy('Pełna taryfa OC'))


def rodzaje_block(page):
    P = ot.T['pytania']
    out = ['<legend>%s<small>%s</small></legend>' % (sierotki(eh(P['rodzaje'])), sierotki(eh(P['rodzaje_podpowiedz']))),
           '<div class="opt-grid opt-grid--2">']
    for r in ot.T['rodzaje_gabinetu']:
        k = r['klucz']
        ik = IKONY.get(k)
        svg = ('<svg class="lux-icon lux-icon--md" aria-hidden="true"><use href="#%s"/></svg>' % ik
               if ik and ('<symbol id="%s"' % ik) in page else '')
        out.append('  <div class="opt opt--check"><input type="checkbox" id="r-%s" name="rodzaj" value="%s"><label for="r-%s">%s<span>%s</span></label></div>'
                   % (k, k, k, svg, sierotki(eh(r['nazwa']))))
    out.append('</div>')
    # D47: zasada jednej listy – opis pola rodzajów (fieldset#kalk-rodzaje aria-describedby="rodzaje-zasada"; jedno brzmienie: oc_taryfa)
    out.append('<p class="rodzaje-zasada" id="rodzaje-zasada">%s</p>' % sierotki(eh(ot.ZASADA_JEDNEJ_LISTY)))
    return wcinaj(out, 12)


def faq_zasada_block():
    """D47: zasada jednej listy w FAQ strony głównej „Jak sprawdzić, czy mój zabieg jest na liście programu?” (blok w akapicie)."""
    return sierotki(eh(ot.ZASADA_JEDNEJ_LISTY))


# Q14 – poprawki po weryfikacji: teksty skryptu kalkulatora przy pierwszym pytaniu (oc_taryfa.TEKSTY_BEZ_DZIALALNOSCI – samokontrola):
# brak odpowiedzi przy bieżącym kroku 1 (pole wyniku, przycisk, komunikat przy polu) i kafelek „Dla kogo” przy „Nie”
TEKSTY_PYTANIA = (('brak', 'brak'), ('cta', 'brak_cta'), ('pole', 'brak_pole'), ('profil', 'profil'))


def dzialalnosc_block():
    """Q14: pierwsze pytanie kalkulatora – „Prowadzisz działalność gospodarczą?” Tak / Nie (radio, bez zaznaczenia domyślnego) i dane
    script#dzialalnosc-teksty (teksty skryptu – TEKSTY_PYTANIA, z twardymi spacjami U+00A0)."""
    out = ['<legend>%s</legend>' % ot.tekst_bez_dzialalnosci('pytanie'), '<div class="opt-grid opt-grid--2">']
    for k, etyk in ot.ODPOWIEDZI_DZIALALNOSC:
        out.append('  <div class="opt opt--center"><input type="radio" id="d-%s" name="dzialalnosc" value="%s"><label for="d-%s">%s</label></div>'
                   % (k, k, k, ty.esc(etyk)))
    out.append('</div>')
    out += dane_json({k: ot.tekst_bez_dzialalnosci(z, False) for k, z in TEKSTY_PYTANIA}, 'dzialalnosc-teksty').split('\n')
    return wcinaj(out, 12)


# „Zapytaj doradcę” w zdaniu odesłania (oc_taryfa.ZDANIE_DORADCA_BEZ_DZIALALNOSCI) → odnośnik do formularza kontaktu z tematem OC
ODESLANIE = 'Zapytaj doradcę'
ODESLANIE_A = '<a href="#kontakt" data-produkt="oc-beauty">%s</a>' % ODESLANIE


def bez_dzialalnosci_block():
    """Q14: opis wariantu bez działalności gospodarczej (div#bez-dzialalnosci). Zdania z oc_taryfa (typografia – typografia.py), kwoty
    z taryfy; kwota wariantu w <strong>. Spany z id – źródło zdań dla skryptu kalkulatora (wynik przy zabiegu z listy nr 3, #zab-wariant)."""
    B = ot.BEZ_DZIALALNOSCI
    t = ot.tekst_bez_dzialalnosci
    cena = t('cena')
    kw = ty.esc(ot._PL_ZL(B['skladka']))
    assert cena.startswith(kw), 'zdanie ceny wariantu nie zaczyna się od kwoty: %r' % cena
    doradca = t('doradca')
    assert doradca.count(ODESLANIE) == 1, 'zdanie odesłania bez „%s”: %r' % (ODESLANIE, doradca)
    # nazwa łamie się po ukośniku („kosmetyczek/<wbr>kosmetologów”) – treść bez zmian, bez przewijania w poziomie przy 320 px
    out = ['<p class="bez-dz-nazwa" id="bez-dz-nazwa">%s</p>' % t('nazwa').replace('/', '/<wbr>'),
           '<p class="bez-dz-cena" id="bez-dz-cena"><strong>%s</strong>%s</p>' % (kw, cena[len(kw):]),
           '<p class="bez-dz-opis" id="bez-dz-ochrona">%s</p>' % t('ochrona'),
           '<p class="bez-dz-opis" id="bez-dz-zakres"><span id="bez-dz-listy">%s</span> <span id="bez-dz-lista-3">%s</span> '
           '<span id="bez-dz-ankieta">%s</span></p>' % (t('listy'), t('lista_3'), t('ankieta')),
           '<p class="bez-dz-opis" id="bez-dz-doradca">%s</p>' % doradca.replace(ODESLANIE, ODESLANIE_A)]
    return wcinaj(out, 14)


def osoby_block():
    ids = {'1-5': 'o-1-5', '6-8': 'o-6-8', '9+': 'o-9-plus'}
    out = ['<legend>%s</legend>' % sierotki(eh(ot.T['pytania']['osoby'])),
           '<p class="osoby-podpowiedz" id="osoby-podpowiedz">%s</p>' % sierotki(eh(ot.OSOBY_PODPOWIEDZ)), '<div class="opt-grid opt-grid--3">']
    for o in ot.T['liczba_osob']:
        etyk = re.sub(r' (osób)$', NB + r'\1', o['nazwa'])
        out.append('  <div class="opt opt--center"><input type="radio" id="%s" name="osoby" value="%s"><label for="%s">%s</label></div>'
                   % (ids[o['klucz']], o['klucz'], ids[o['klucz']], sierotki(eh(etyk))))
    out.append('</div>')
    return wcinaj(out, 12)


def sumy_block():
    out = ['<div class="opt-grid opt-grid--3">']
    for s in ot.T['sumy']:
        out.append('  <div class="opt opt--center opt--suma"><input type="radio" id="s-%d" name="suma" value="%d"><label for="s-%d">'
                   '<span class="opt-suma">%s</span><span class="opt-kwota" id="kw-%d"></span></label></div>' % (s, s, s, eh(ot.suma_pelna(s)), s))
    out.append('</div>')
    return wcinaj(out, 12)


def ankieta_block(J):
    out = ['<ul class="ankieta-lista">']  # litery a)–h) w etykiecie (jak w Aneksie nr 5); lista bez własnej numeracji
    for a in zm.ankieta(J):
        out.append('  <li><label class="check-row"><input type="checkbox" id="%s" name="ankieta" value="%s"> <span><span class="ankieta-lit">%s)</span> %s</span></label></li>'
                   % (a['id'], a['id'], a['litera'], ty.esc(a['nazwa'], quote=True)))
    out.append('</ul>')
    return wcinaj(out, 18)


def dokumenty_ul(klasa=''):
    """Wymagane dokumenty przy zabiegach z ankiety – dosłownie z CRM (KrokKwalifikacje.svelte), bez daty: K16."""
    return (['<ul%s>' % klasa] + ['  <li>%s</li>' % sierotki(eh(t)) for t in ot.teksty_crm('dokumenty_przy_zabiegach_z_ankiety')] + ['</ul>'])


def ankieta_info_block():
    # Q14 – poprawka po weryfikacji: zdanie o osobistym linku (APK i wniosek) w span#ankieta-info-link – skrypt kalkulatora ukrywa je
    # w ścieżce „Nie” (CRM wariantu nie zna – 00 Q14 (7)); zdanie o ankiecie i dokumenty zostają w obu ścieżkach
    out = ['<p>%s <span id="ankieta-info-link">%s</span> %s</p>' % (
        ty.html('Te zabiegi wymagają ankiety ERGO Hestii.'),
        ty.html('Wypełnisz ją pod osobistym linkiem od doradcy, razem z analizą potrzeb (APK) i wnioskiem.'),
        ty.html('Dołączysz dokumenty:'))] + dokumenty_ul()
    return wcinaj(out, 18)


def ankieta_wzor_block():
    """Q5 c: zdanie pod pozycjami a–h – pusty wzór ankiety tylko po zalogowaniu (odnośnik do logowania, nie do PDF)."""
    return wcinaj(['<p class="ankieta-wzor" id="ankieta-wzor">%s</p>' % ty.html(ot.ZDANIE_WZOR_ANKIETY)], 16)


def ankieta_nota_block():
    """Q11: nota wyniku przy wycenie indywidualnej gabinetu – zdanie według powodu (powodKlucz) i wspólne zdanie o e-mailu z linkiem;
    start: ukryta, widoczny byłby powód „ankieta” (skrypt przełącza spany)."""
    spany = ''.join('<span id="calc-ankieta-%s"%s>%s</span>' % (k, '' if i == 0 else ' hidden', ty.esc(s)) for i, (k, s) in enumerate(ot.NOTY_ANKIETY.items()))
    link = ty.esc(ot.NOTA_ANKIETY_LINK).replace('e-mail', 'e-&#8288;mail')   # bez łamania po łączniku
    return wcinaj(['<p class="note" id="calc-ankieta" hidden>%s %s</p>' % (spany, link)], 10)


def faq_dokumenty_block():
    return '\n'.join(dokumenty_ul())


def liczby(page, J):
    """<span data-gen="liczba-lista-1|liczba-lista-2|liczba-ankieta">N</span> – liczby pozycji z JSON (jak na oc-beauty.html)."""
    n = zm.podsumowanie(J)['pozycje']
    for klucz in ('lista-1', 'lista-2', 'lista-3', 'ankieta'):
        page = re.sub(r'(<span data-gen="liczba-%s">)\d+(</span>)' % klucz, lambda m: m.group(1) + str(n[klucz]) + m.group(2), page)
    return page


def klauzula_block():
    d = json.load(open(KLA, encoding='utf-8'))
    pk = d['punkty']
    assert len(pk) == 12, len(pk)
    out = ['          <p class="klauzula-tytul">' + ty.esc(d['tytul']) + '</p>', '          <ol>']
    for p in pk:
        li = '            <li>' + ty.esc(p['tekst'])
        if p.get('wyliczenie'):
            li += '\n              <ul>\n' + '\n'.join('                <li>' + ty.esc(w) + '</li>' for w in p['wyliczenie']) + '\n              </ul>\n            '
        out.append(li + '</li>')
    out.append('          </ol>')
    return '\n'.join(out), d['skladka_dodatkowa_zl_rocznie']


# data-gen (oc_taryfa.DATA_GEN) → minimalna liczba elementów na stronie głównej: najniższa składka OC w przełączniku kalkulatora (oc-od)
# i na kaflu produktu (oc-od-kwota), OC gabinetu w leadzie i liczbach hero (oc-gabinet-od), sumy gabinetu w hero (oc-sumy-gabinet), cena
# i ochrona prawna wariantu w FAQ „Od czego zależy składka OC?” (bd-cena, bd-ochrona).
# Q14 – poprawki po weryfikacji: liczby w hero (dla salonu) – OC gabinetu; Q14 (8), decyzja zleceniodawcy z 21.12.2026 („zostaje 400”):
# hero strony głównej pokazuje wyłącznie OC gabinetu – lead bez najniższej składki OC (oc-od: 2 → 1; asercja hero w main())
# Q6 (21.12.2026): kiedy składka OC jest stała – pełne zdanie w nocie kalkulatora i w FAQ (oc-stala), krótkie w atucie „Taryfa programu OC”
# (oc-stala-krotko), zdanie o wariancie bez działalności w nocie przy odpowiedzi „Nie” (oc-stala-bez-dz)
# Q8 (22.12.2026): limit ochrony prawnej w stopce dialogu klauzuli i w FAQ „Co obejmuje ochrona prawna za 92 zł?” (op-limit)
DATA_GEN_MIN = {'oc-od': 1, 'oc-od-kwota': 1, 'oc-gabinet-od': 2, 'oc-sumy-gabinet': 1, 'bd-cena': 1, 'bd-ochrona': 1, 'oc-stala': 2, 'oc-stala-krotko': 1, 'oc-stala-bez-dz': 1,
                'op-limit': 2}


def put(page, name, block):
    pat = re.compile(r'(<!-- gen:%s -->\n).*?(<!-- /gen:%s -->)' % (name, name), re.S)
    assert len(pat.findall(page)) == 1, 'znacznik gen:%s musi wystąpić dokładnie raz' % name
    return pat.sub(lambda m: m.group(1) + block + '\n' + m.group(2), page)


def blok(page, name):
    m = re.search(r'<!-- gen:%s -->\n(.*?)<!-- /gen:%s -->' % (name, name), page, re.S)
    return m.group(1) if m else ''


def strefa_kalkulatora(page):
    """Strefa OC w makiecie: panel kalkulatora OC (z tabelą taryfy) i skrypt kalkulatora OC."""
    a = page.index('<div class="calc-panel" id="kalkulator-oc">')
    b = page.index('<!-- Tax Protect', a)
    s = page[a:b]
    m = re.search(r'<script>\n/\* Kalkulator OC.*?</script>', page, re.S)
    return s + (m.group(0) if m else '')


def main():
    check = '--check' in sys.argv
    page = open(PAGE, encoding='utf-8').read()
    J = zm.wczytaj()
    W = zm.wczytaj_wycofane()
    bledy = zm.waliduj(J, W) + ot.kontrola()
    assert not bledy, 'dane OC:\n' + '\n'.join(bledy)
    nowy = '<!-- gen:kalk-rodzaje -->' in page
    kb, doplata = klauzula_block()
    op = ot.T['ochrona_prawna']
    assert doplata == op['skladka'], 'dopłata za klauzulę: klauzula-ochrona-prawna.json ≠ taryfa-oc-beauty.json'
    new = page
    for name, block in (('zabiegi-data', zabiegi_block(J)), ('taryfa-data', taryfa_data_block()),
                        ('oc-skladka', oc_skladka_block()), ('taryfa', taryfa_block()), ('klauzula', kb)):
        new = put(new, name, block)
    if nowy:
        for name, block in (('kalk-rodzaje', rodzaje_block(new)), ('kalk-osoby', osoby_block()), ('kalk-sumy', sumy_block()),
                            ('kalk-ankieta', ankieta_block(J)), ('kalk-ankieta-info', ankieta_info_block()),
                            ('kalk-ankieta-wzor', ankieta_wzor_block()),
                            ('faq-ankieta-dokumenty', faq_dokumenty_block()), ('faq-zasada-listy', faq_zasada_block()),
                            ('kalk-dzialalnosc', dzialalnosc_block()), ('kalk-bez-dzialalnosci', bez_dzialalnosci_block()),
                            ('kalk-ankieta-nota', ankieta_nota_block())):
            new = put(new, name, block)
        new = liczby(new, J)
        # Q14 (3/3): najniższa składka OC („od 350 zł” – OC ogólnie, „od 400 zł” – OC gabinetu), sumy i cena wariantu bez działalności
        # w tekstach pisanych ręcznie (hero, kafel produktu, przełącznik kalkulatora, FAQ) – z taryfy (oc_taryfa.DATA_GEN)
        new = ot.wypelnij_data_gen(new, DATA_GEN_MIN)
        brak_ikon = [IKONY[r] for r in IKONY if ('<symbol id="%s"' % IKONY[r]) not in new]
        if brak_ikon:
            print('uwaga: brak ikon w makiecie (pola bez ikony): %s' % ', '.join(brak_ikon))
    else:
        obecne = [n for n in BLOKI_POL if '<!-- gen:%s -->' % n in page]
        assert not obecne, 'część znaczników pól kalkulatora jest, części brak: %s' % obecne
        print('uwaga: kalkulator OC w starym układzie (bez gen:kalk-rodzaje) – bloki pól pominięte do przebudowy (krok 4 planu)')

    # spójność tekstów pisanych ręcznie z danymi
    assert 'Dopłata za klauzulę: %d&nbsp;zł rocznie' % doplata in new, 'dopłata w stopce dialogu'
    if nowy:
        assert 'Listy zabiegów programu' in new, 'link pod rodzajami działalności'
        assert 'Klauzula ochrony prawnej (+%d&nbsp;zł/rok)' % doplata in new, 'dopłata przy checkboxie'
        # Q8 (decyzja zleceniodawcy z 22.12.2026): opis pola z CRM z limitem w polskiej typografii; limit także w stopce dialogu klauzuli (bez
        # adnotacji o źródle – była do czasu decyzji) i w FAQ o ochronie prawnej; dosłowna treść klauzuli limitu nie podaje (D30)
        assert 'Koszty obrony prawnej, np.&nbsp;w&nbsp;sporze z&nbsp;klientem, do %s.' % eh(ot.zl(op['limit'])) in new, 'opis pola ochrony prawnej (CRM)'
        limit = '<span data-gen="op-limit">%s</span>.' % eh(ot.zl(op['limit']))
        assert '<p>Dopłata za klauzulę: %d&nbsp;zł rocznie. Limit:&nbsp;%s' % (doplata, limit) in new, 'Q8: limit ochrony prawnej w stopce dialogu klauzuli'
        faq_op = re.search(r'<details id="faq-ochrona-prawna">.*?</details>', new, re.S)
        assert faq_op and 'górna granica zwrotu (suma ubezpieczenia) to ' + limit in re.sub(r'<a [^>]*>|</a>', '', faq_op.group(0)), 'Q8: FAQ „Co obejmuje ochrona prawna…” bez limitu'
        assert 'treść klauzuli go nie podaje' not in html.unescape(new).replace(NB, ' '), 'Q8: dawna adnotacja o źródle limitu w oknie klauzuli'
        assert ot.LIMIT_OP not in html.unescape(kb).replace(NB, ' '), 'Q8, D30: limit dopisany do dosłownej treści klauzuli'
        # K12: zdanie CRM o zabiegach z innej listy – dosłownie (pierwsze zdanie) przy wyszukiwarce i w FAQ
        k12 = sierotki(eh(ot.zdanie_z_innej_listy()))
        assert k12 in strefa_kalkulatora(new), 'K12: zdanie CRM przy wyszukiwarce zabiegów'
        assert new.count(k12) >= 2, 'K12: zdanie CRM w FAQ „Jak sprawdzić, czy mój zabieg jest na liście programu?”'
        # „Dla kogo”: kafelek → rodzaj działalności (mapa DLA_KOGO), odnośnik do pola rodzajów, podpis „Rodzaj: <nazwa z CRM>”
        pro = re.findall(r'<a class="pro[^"]*" href="#kalk-rodzaje" data-rodzaj="([^"]+)"><svg class="lux-icon" aria-hidden="true"><use href="#([^"]+)"/></svg>'
                         r'<span class="pro-text"><strong>[^<]+</strong><span>([^<]*)</span><small>Rodzaj: ([^<]+)</small></span></a>', new)
        assert sorted((ik, k) for k, ik, _, _ in pro) == sorted(DLA_KOGO.items()), 'Dla kogo: %s' % pro
        assert all(ot.NAZWA_RODZAJU[k] == html.unescape(n).replace(NB, ' ') for k, _, _, n in pro), 'Dla kogo: podpis ≠ nazwa rodzaju z taryfy'
        # przykłady zabiegów przy profilu: tylko dosłowne nazwy pozycji z listy, z której jest rodzaj działalności kafelka
        # (regula_kategorii.listy – Q2 wariant A; podolog – lista nr 3, Q1 z 18.11.2026), rozdzielone średnikiem (zasada list 1:1, K14)
        R = ot.T['regula_kategorii']
        for k, ik, przyk, _ in pro:
            listy_k = [l['lista'] for l in R['listy'] if k in R[l['grupa']]]
            nazwy_k = {zm.nazwa_pozycji(z, p) for z in J['zabiegi'] for p in z['pozycje'] if p['lista'] in listy_k}
            t = html.unescape(przyk).replace(NB, ' ')
            assert listy_k and rozbij_przyklady(t, nazwy_k), 'Dla kogo (%s): przykład spoza listy %s (nazwy 1:1): %s' % (ik, listy_k, t)
        assert 'data-grupa' not in new, 'Dla kogo: dawny atrybut data-grupa'
        # Q5 c (21.12.2026): zdanie o pustym wzorze ankiety pod pozycjami a–h (w #ankieta-pozycje, za #ankieta-info), odnośnik do logowania;
        # strona publiczna nie linkuje pliku ankiety ani żadnego PDF z „ankiet” w nazwie (plik tylko w Strefie Klienta – strefa/panel.html)
        poz = re.search(r'<div class="ankieta-pozycje" id="ankieta-pozycje">(.*?)\n              </div>\n', new, re.S)
        assert poz and '<!-- gen:kalk-ankieta-wzor -->' in poz.group(1) and poz.group(1).index('id="ankieta-info"') < poz.group(1).index('id="ankieta-wzor"'), \
            'Q5 c: zdanie o pustym wzorze ankiety (gen:kalk-ankieta-wzor) nie stoi pod pozycjami a–h, za #ankieta-info'
        assert re.findall(r'href="([^"]+)"', blok(new, 'kalk-ankieta-wzor')) == [LOGOWANIE], 'Q5 c: zdanie o wzorze ankiety – odnośnik tylko do logowania'
        pdf_ank = [u for u in re.findall(r'(?:href|src|action|data-[\w-]+)\s*=\s*["\']([^"\']*)["\']', new) if re.search(r'ankiet[^/]*\.pdf', u, re.I)]
        assert not pdf_ank and 'ankieta-oceny-ryzyka' not in new, 'Q5 c: strona publiczna linkuje plik ankiety: %s' % pdf_ank
        # Q10 (22.12.2026): dopisek, kogo nie liczyć, jest opisem pola liczby osób (czytnik ekranu odczytuje go z grupą) i stoi pod pytaniem
        assert '<fieldset id="kalk-osoby" aria-describedby="osoby-podpowiedz">' in new, 'Q10: fieldset liczby osób bez aria-describedby="osoby-podpowiedz"'
        assert re.search(r'</legend>\n\s*<p class="osoby-podpowiedz" id="osoby-podpowiedz">', blok(new, 'kalk-osoby')), 'Q10: dopisek nie stoi tuż pod pytaniem o osoby'
        # Q11 (22.12.2026): każda wycena indywidualna gabinetu – nota o ankiecie z powodem; skrypt nie obiecuje, że wycenę zrobi doradca
        assert new.index('id="calc-note"') < new.index('<!-- gen:kalk-ankieta-nota -->') < new.index('id="calc-status"') and new.count('id="calc-ankieta"') == 1, \
            'Q11: nota o ankiecie (gen:kalk-ankieta-nota) nie stoi w polu wyniku'
        # D47 (zasada jednej listy, 18.11.2026): opis pola rodzajów, podpowiedź list pod chipami „Wybrane zabiegi”, FAQ, lead „Dla kogo”
        assert '<fieldset id="kalk-rodzaje" aria-describedby="rodzaje-zasada">' in new, 'D47: fieldset rodzajów bez aria-describedby="rodzaje-zasada"'
        assert re.search(r'<p class="zab-podpowiedz" id="zab-podpowiedz" aria-live="polite" aria-atomic="true"></p>', strefa_kalkulatora(new)), \
            'D47: brak pustego p#zab-podpowiedz (aria-live="polite", aria-atomic="true") w wyszukiwarce zabiegów'
        assert new.index('id="zab-wybrane"') < new.index('id="zab-podpowiedz"') < new.index('id="kalk-osoby"'), 'D47: podpowiedź pod chipami'
        faq_zab = re.search(r'<summary>Jak sprawdzić, czy mój zabieg jest na liście programu\?</summary>(.*?)</details>', new, re.S)
        assert faq_zab and '<!-- gen:faq-zasada-listy -->' in faq_zab.group(1), 'D47: zasada jednej listy w FAQ „Jak sprawdzić…”'
        dla = re.search(r'<section[^>]* id="dla-kogo".*?<p class="lead[^"]*">(.*?)</p>', new, re.S).group(1)
        assert 'kolejne rodzaje możesz dodać samodzielnie' not in dla and 'Jeśli choć jednego Twojego zabiegu nie ma na liście tego rodzaju, obowiązuje taryfa pełna.' in \
            html.unescape(dla).replace(NB, ' '), 'D47/D50: lead „Dla kogo” bez zdania zgodnego z zasadą jednej listy'
        # Q14 (decyzje zleceniodawcy z 21.12.2026): pierwsze pytanie – fieldset#kalk-dzialalnosc to pierwsze pole formularza OC, przed
        # rodzajami; Tak / Nie bez zaznaczenia domyślnego; opis wariantu w fieldsecie za polami, bez JS widoczny (bez hidden); jedyny odnośnik
        # w opisie – do formularza kontaktu z tematem OC; region #zab-wariant (aria-live) pod podpowiedzią list; pole leada dzialalnosc
        form_oc = re.search(r'<form class="calc[^"]*" id="calc".*?</form>', new, re.S).group(0)
        pola = re.findall(r'<fieldset(?: class="[^"]*")? id="(kalk-[\w-]+)"', form_oc)
        assert pola[:2] == ['kalk-dzialalnosc', 'kalk-rodzaje'], 'Q14: pytanie o działalność nie jest pierwszym polem kalkulatora OC: %s' % pola
        fs_dz = re.search(r'<fieldset id="kalk-dzialalnosc">(.*?)</fieldset>', form_oc, re.S)
        assert fs_dz, 'Q14: fieldset#kalk-dzialalnosc bez atrybutów (aria-describedby nadaje przewodnik)'
        fs_dz = fs_dz.group(1)
        assert re.findall(r'<input type="radio" id="d-(\w+)" name="dzialalnosc" value="(\w+)">', fs_dz) == [(k, k) for k, _ in ot.ODPOWIEDZI_DZIALALNOSC], \
            'Q14: pola Tak / Nie (name="dzialalnosc", value tak / nie, bez checked)'
        assert 'checked' not in fs_dz, 'Q14: odpowiedź na pytanie o działalność zaznaczona domyślnie'
        assert fs_dz.index('name="dzialalnosc"') < fs_dz.index('<div class="bez-dz" id="bez-dzialalnosci">') \
            and '<!-- gen:kalk-bez-dzialalnosci -->' in fs_dz, 'Q14: opis wariantu (div#bez-dzialalnosci) nie stoi w fieldsecie pytania za polami'
        bd = blok(new, 'kalk-bez-dzialalnosci')
        assert html.unescape(re.search(r'id="bez-dz-nazwa">(.*?)</p>', bd).group(1).replace('<wbr>', '')).replace(NB, ' ') == ot.BEZ_DZIALALNOSCI['nazwa'], \
            'Q14: nazwa wariantu ≠ taryfa-oc-beauty.json → bez_dzialalnosci.nazwa (słowa Aneksu nr 5 pkt 3)'
        assert re.findall(r'<a ([^>]*)>', bd) == ['href="#kontakt" data-produkt="oc-beauty"'], 'Q14: opis wariantu – odnośnik tylko do formularza (temat OC)'
        assert 'hidden' not in re.search(r'<div class="bez-dz" id="bez-dzialalnosci"[^>]*>', new).group(0), 'Q14: opis wariantu ukryty bez JS'
        assert new.index('id="zab-podpowiedz"') < new.index('id="zab-wariant"') < new.index('id="kalk-osoby"') and \
            '<p class="zab-podpowiedz" id="zab-wariant" aria-live="polite" aria-atomic="true"></p>' in new, 'Q14: brak pustego p#zab-wariant (aria-live) pod podpowiedzią list'
        assert '<input type="hidden" name="dzialalnosc" value="">' in new, 'Q14: pole leada dzialalnosc (→ OcCalcInput.variant)'
        # Q14 – poprawki po weryfikacji: teksty skryptu przy pierwszym pytaniu = oc_taryfa; stan startowy pola wyniku i paska ceny (bez JS
        # i przed pierwszym przeliczeniem) – brak odpowiedzi na pierwsze pytanie, nie rodzaju działalności (krok 2)
        td = json.loads(re.search(r'<script type="application/json" id="dzialalnosc-teksty">(.*?)</script>', fs_dz, re.S).group(1))
        assert td == {k: ot.tekst_bez_dzialalnosci(z, False) for k, z in TEKSTY_PYTANIA}, 'Q14: script#dzialalnosc-teksty ≠ oc_taryfa'
        start = ot.tekst_bez_dzialalnosci('brak')
        for el_id in ('cena', 'calc-peek-cena'):
            m = re.search(r'<strong id="%s">(.*?)</strong>' % el_id, new)
            assert m and m.group(1) == start, 'Q14: stan startowy #%s ≠ oc_taryfa BRAK_DZIALALNOSC (%r)' % (el_id, m and m.group(1))
        # Q14 (8) – decyzja zleceniodawcy z 21.12.2026 („zostaje 400”): hero strony głównej mówi do salonów i pokazuje wyłącznie OC gabinetu –
        # lead „OC gabinetu … od 400 zł rocznie.” i liczby z data-gen oc-gabinet-od / oc-sumy-gabinet; bez najniższej składki OC (oc-od,
        # oc-od-kwota, kwota wariantu bez działalności gospodarczej) – ta zostaje w menu, na kaflu produktu i w przełączniku kalkulatora
        hero = re.search(r'<section class="scene scene--hero hero".*?</section>', new, re.S)
        assert hero, 'Q14 (8): brak hero strony głównej (section.scene--hero)'
        hero = hero.group(0)
        lead_h = re.search(r'<p class="lead">(.*?)</p>', hero, re.S)
        assert lead_h and lead_h.group(1).startswith('OC gabinetu ') and re.findall(r'data-gen="([\w-]+)"', lead_h.group(1)) == ['oc-gabinet-od'], \
            'Q14 (8): lead hero strony głównej nie mówi wyłącznie o OC gabinetu („OC gabinetu …”, data-gen="oc-gabinet-od")'
        assert set(re.findall(r'data-gen="([\w-]+)"', hero)) == {'oc-gabinet-od', 'oc-sumy-gabinet'} \
            and not re.search(r'\b%d(?:&nbsp;|\s)*zł' % ot.SKLADKA_OD_OC, hero), \
            'Q14 (8): hero strony głównej z najniższą składką OC (%d zł) – decyzja „zostaje 400”: wyłącznie OC gabinetu' % ot.SKLADKA_OD_OC
    else:
        assert 'Dodaj ochronę prawną: +%d&nbsp;zł rocznie' % doplata in new, 'dopłata przy checkboxie'

    # zakazane frazy (plan 6.8, K7): w blokach generatora zawsze, w całej strefie kalkulatora OC – po przebudowie (krok 4)
    wyjatki = zm.wyjatki_fraz(J, W)
    nazwy = ['zabiegi-data', 'taryfa-data', 'oc-skladka', 'taryfa', 'klauzula'] + (list(BLOKI_POL) if nowy else [])
    traf = [(n, t) for n in nazwy for t in sprawdz(tekst_html(blok(new, n)), wyjatki)]
    if nowy:
        traf += [('strefa kalkulatora OC', t) for t in sprawdz(tekst_html(strefa_kalkulatora(new)), wyjatki)]
    assert not traf, '\n'.join(raport('makieta-v3.html ' + n, [t]) for n, t in traf)

    if check:
        print('OK' if new == page else 'RÓŻNICA – uruchom bez --check')
        sys.exit(0 if new == page else 1)
    if new != page:
        # zapis tylko, gdy plik nie zmienił się w trakcie (równoległe edycje)
        if open(PAGE, encoding='utf-8').read() != page:
            sys.exit('makieta zmieniła się w trakcie – uruchom ponownie')
        open(PAGE, 'w', encoding='utf-8').write(new)
    pod = zm.podsumowanie(J)['pozycje']
    print('zabiegi: lista nr 1 – %d, lista nr 2 – %d, lista nr 3 – %d, ankieta – %d; taryfa: %d kategorie × %d sumy; klauzula: 12 punktów, '
          'dopłata %d zł; pola kalkulatora: %s – %s' % (pod['lista-1'], pod['lista-2'], pod['lista-3'], pod['ankieta'], len(ot.T['kategorie']), len(ot.T['sumy']),
                                          doplata, 'tak' if nowy else 'krok 4', 'zapisano' if new != page else 'bez zmian'))


main()
