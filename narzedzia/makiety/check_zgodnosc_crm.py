#!/usr/bin/env python3
"""Zgodność taryfy i wyceny OC portalu z CRM (crmaura) – kontrola uruchamiana tam, gdzie są oba repozytoria.
Kod CRM czyta jako TEKST (bez uruchamiania). Sprawdza:
  1. stałe: snippets/taryfa-oc-beauty.json = program.ts (SUMY, KATEGORIE, DOPLATA_6_8_OSOB, OCHRONA_PRAWNA_SKLADKA,
     OCHRONA_PRAWNA_LIMIT, RODZAJE_GABINETU, LICZBA_OSOB, APK_PYTANIA, PROGRAM_NR);
  2. regułę: treść kategoriaZRodzajow, skladkaProgramu, wycenaNowej, formatSuma i formatZl w CRM = wzorzec zapisany
     niżej (zmiana w CRM → czerwony wynik i przegląd oc-skladka.js); powody wyceny indywidualnej i komunikaty braków
     z JSON występują w CRM; zdania z teksty_crm występują dosłownie w komponentach CRM;
  3. fixture narzedzia/makiety/kontrola/kalkulator-przypadki.json – przeliczony NIEZALEŻNĄ implementacją (Decimal,
     stałe wczytane z CRM): 56 przypadków porównywalnych z CRM (kategoria, kwota, tekst i opis jak w CRM, powód),
     przypadki tylko_portal muszą być niekompletne dla CRM, 64 kombinacje rodzajów, 36 kwot; nazwy zabiegów
     z ankiety w fixture = ZABIEGI_ANKIETA (CRM bez komunikatu odrzuca inne);
  4. ODSTĘPSTWO D45 (decyzja zleceniodawcy 16.11.2026, 00): portal liczy kategorię regułą D45 (kategoria_d45 niżej –
     druga niezależna implementacja), CRM – kategoriaZRodzajow. Różnicę z CRM przyjmujemy WYŁĄCZNIE w połączeniach rodzajów
     z ODSTEPSTWO_D45 (9 połączeń: gabinet kosmetyczny lub salon masażu, bez salonu fryzjerskiego i gabinetu podologicznego,
     razem z gabinetem kosmetologicznym lub salonem tatuażu) i tylko w przypadkach / kombinacjach fixture z polem
     odstepstwo_D45, którego treść = wynik CRM; oczekiwane = wynik reguły D45. Każdą różnicę wypisujemy (ODSTĘPSTWO D45: …).
     Inna różnica, brak oznaczenia przy różnicy albo oznaczenie bez różnicy = błąd. Gdy CRM wdroży D45
     (docs/koncepcja/do-crm/2026-11-16-D45-kategoria-taryfy-oc.md), wzorzec kategoriaZRodzajow przestanie pasować – wtedy
     usuń oznaczenia odstepstwo_D45 z fixture, ODSTEPSTWO_D45 i kategoria_d45 stąd i zaktualizuj WZORZEC.
  5. BRAK W CRM – wariant bez działalności gospodarczej (taryfa-oc-beauty.json → bez_dzialalnosci; Aneks nr 5 pkt 3, decyzje
     zleceniodawcy z 21.12.2026 – 00, Q14): CRM go jeszcze nie zna, więc jego stałe (350 zł, suma 50 000 zł) nie są porównywane z CRM –
     wypisujemy je jako BRAK W CRM. Sprawdzamy tylko, że sekcja ma w_crm: false, ochrona prawna wariantu wskazuje stałe ochrony prawnej
     programu (= CRM: OCHRONA_PRAWNA_SKLADKA, OCHRONA_PRAWNA_LIMIT), suma wariantu nie jest sumą taryfy gabinetu, a w program.ts nie ma
     śladu wariantu (BEZ_DZIALALNOSCI, „nieprowadząc…”, „bez działalności”) – gdy CRM wariant wdroży, kontrola stanie się czerwona
     i trzeba porównać stałe (brief docs/koncepcja/do-crm/2026-12-21-Q14-wariant-bez-dzialalnosci.md).
  6. ODSTĘPSTWO D50 (decyzja zleceniodawcy z 22.12.2026, 00): jeśli co najmniej jeden wybrany zabieg jest z innej listy niż lista
     zaznaczonego rodzaju działalności, portal liczy składkę z pełnej taryfy. kategoriaZRodzajow w CRM zna tylko rodzaje, więc przypadki
     fixture z zabiegami (grupa G i E1) mogą się różnić od CRM – WYŁĄCZNIE wtedy, gdy zabieg naprawdę jest z innej listy (listy
     z zabiegi-oc-beauty.json; zabiegi_z_innej_listy niżej – niezależna implementacja), a same rodzaje dają tańszą taryfę, i tylko z polem
     odstepstwo_D50 o treści = wynik CRM. Każdą różnicę wypisujemy (ODSTĘPSTWO D50: …). Po wdrożeniu D50 w CRM (brief w docs/koncepcja/
     do-crm/) usuń oznaczenia odstepstwo_D50 z fixture i ten wyjątek, a WZORZEC uzupełnij o regułę z zabiegami.
  7. ODSTĘPSTWO Q10 (decyzja zleceniodawcy z 22.12.2026, 00): liczą się tylko osoby wykonujące zabiegi, więc powód wyceny indywidualnej
     przy więcej niż 8 osobach brzmi na portalu POWOD_OSOBY_PORTAL, a w CRM (skladkaProgramu) – do czasu zmiany – POWOD_OSOBY_CRM.
     Różnicę przyjmujemy WYŁĄCZNIE w tym jednym tekście i tylko w przypadkach fixture z polem odstepstwo_Q10 (powod_crm = CRM dosłownie);
     stan, brak kwoty i kategoria muszą być te same. Każdą różnicę wypisujemy (ODSTĘPSTWO Q10: …). Inne brzmienie na portalu albo w CRM,
     brak oznaczenia przy różnicy albo oznaczenie bez różnicy = błąd. Gdy CRM wdroży brzmienie portalu (docs/koncepcja/do-crm/
     2026-12-22-Q10-Q11-osoby-i-ankieta.md), kontrola stanie się czerwona: usuń oznaczenia odstepstwo_Q10 z fixture, POWOD_OSOBY_CRM
     i ten wyjątek stąd oraz zaktualizuj WZORZEC. Dopisek pod pytaniem o osoby (pytania.osoby_podpowiedz) – BRAK W CRM: wypisujemy go,
     a gdy pojawi się w KrokApk.svelte, kontrola wymaga porównania. Q11 (ankieta przy każdej wycenie indywidualnej) nie zmienia taryfy
     ani powodów, więc tu jej nie sprawdzamy – ekrany CRM opisuje ten sam brief.
Listy zabiegów (PDF ↔ JSON ↔ CRM) sprawdza osobno check_zabiegi_pdf.py.

Uruchom: python3 -I narzedzia/makiety/check_zgodnosc_crm.py [--crm KATALOG]
Kod wyjścia: 0 – zgodne, 1 – różnice, 2 – brak repozytorium CRM.
"""
import json, pathlib, re, sys
from decimal import Decimal, ROUND_HALF_UP
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))  # python3 -I nie dodaje katalogu skryptu
import crm_tekst

REPO = pathlib.Path(__file__).resolve().parents[2]
TARYFA = REPO / 'docs/koncepcja/snippets/taryfa-oc-beauty.json'
ZABIEGI = REPO / 'docs/koncepcja/snippets/zabiegi-oc-beauty.json'
FIXTURE = pathlib.Path(__file__).resolve().parent / 'kontrola/kalkulator-przypadki.json'
KOMPONENTY = 'src/lib/components/renewal/'

# Wzorzec kodu CRM (commit e01fbfb, 11.11.2026), porównywany po złączeniu białych znaków. kategoriaZRodzajow – reguła CRM
# SPRZED decyzji D45 (portal liczy już według D45 – punkt 4 opisu wyżej).
WZORZEC = {
    'kategoriaZRodzajow': """export function kategoriaZRodzajow(rodzaje: RodzajGabinetu[]): Kategoria | null {
	if (!rodzaje.length) return null;
	const r = new Set(rodzaje);
	const lista2 = r.has('kosmetologiczny') || r.has('tatuaz');
	if (r.has('podologiczny') || (lista2 && r.has('fryzjerski'))) return 'pelny';
	if (lista2) return 'kosmetologiczny';
	return 'kosmetyczny_fryzjerski';
}""",
    'skladkaProgramu': """export function skladkaProgramu(o: { kategoria: Kategoria; suma: Suma; osoby: LiczbaOsob; ochronaPrawna: boolean }): Wycena {
	if (o.osoby === '9+') return { rodzaj: 'indywidualna', powod: 'gabinet zatrudnia więcej niż 8 osób' };
	const baza = KATEGORIE[o.kategoria].skladka[o.suma];
	const zDoplata = o.osoby === '6-8' ? baza * (1 + DOPLATA_6_8_OSOB) : baza;
	const kwota = Math.round((zDoplata + (o.ochronaPrawna ? OCHRONA_PRAWNA_SKLADKA : 0)) * 100) / 100;
	const czesci = [`${KATEGORIE[o.kategoria].nazwa}, suma ${formatSuma(o.suma)}: ${baza} zł`];
	if (o.osoby === '6-8') czesci.push('+25% (6–8 osób)');
	if (o.ochronaPrawna) czesci.push(`+${OCHRONA_PRAWNA_SKLADKA} zł ochrona prawna`);
	return { rodzaj: 'kwota', kwota, opis: czesci.join(', ') };
}""",
    'wycenaNowej': """export function wycenaNowej(w: Wniosek, apk: Apk | null): Wycena | null {
	const z = w.zmiany;
	const suma = z?.wyzsza_suma;
	if (w.decyzja !== 'nowa' || !z || !suma) return null;
	if (z.zabiegi_ankieta.length) return { rodzaj: 'indywidualna', powod: 'zabiegi wymagające ankiety podlegają ocenie ubezpieczyciela' };
	const rodzaje = apk?.rodzaje.length ? apk.rodzaje : z.rodzaje;
	const osoby = apk?.osoby || z.osoby;
	const kategoria = kategoriaZRodzajow(rodzaje);
	if (!kategoria || !osoby) return { rodzaj: 'indywidualna', powod: 'brak danych do wyceny' };
	return skladkaProgramu({ kategoria, suma, osoby, ochronaPrawna: z.ochrona_prawna });
}""",
    'formaty': """export const formatSuma = (s: number) => `${Math.round(s).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g, '.')} zł`;
export const formatZl = (n: number) =>
	`${n.toLocaleString('pl-PL', { minimumFractionDigits: 2, maximumFractionDigits: 2 })} zł`;""",
}

# Q10 (22.12.2026): powód przy więcej niż 8 osobach – portal i CRM (stan przed zmianą; punkt 7 opisu)
POWOD_OSOBY_PORTAL = 'zabiegi wykonuje więcej niż 8 osób'
POWOD_OSOBY_CRM = 'gabinet zatrudnia więcej niż 8 osób'
BRIEF_Q10 = 'docs/koncepcja/do-crm/2026-12-22-Q10-Q11-osoby-i-ankieta.md'

bledy, info = [], []


def rowne(opis, jest, ma):
    if jest != ma:
        bledy.append('%s: portal (JSON/fixture) %r ≠ CRM %r' % (opis, jest, ma))


def blok(src, poczatek, koniec):
    i = src.index(poczatek)
    return src[i:src.index(koniec, i)]


def stale_crm(src):
    kat = []
    for k, n, s in re.findall(r"(\w+): \{ nazwa: '([^']*)', skladka: \{ ([^}]*) \} \}", blok(src, 'export const KATEGORIE', '\n};')):
        kat.append({'klucz': k, 'nazwa': n, 'skladka': {a: int(b) for a, b in re.findall(r'(\d+): (\d+)', s)}})
    para = r"\{ key: '([^']+)', nazwa: '([^']*)' \}"
    pyt = blok(src, 'export const APK_PYTANIA', '} as const;')
    return {
        'program': crm_tekst.ts_stala(src, 'PROGRAM_NR'),
        'sumy': [int(x) for x in re.findall(r'\d+', re.search(r'export const SUMY: Suma\[\] = \[([^\]]*)\]', src).group(1))],
        'kategorie': kat,
        'doplata_6_8_osob': crm_tekst.ts_stala(src, 'DOPLATA_6_8_OSOB'),
        'op_skladka': crm_tekst.ts_stala(src, 'OCHRONA_PRAWNA_SKLADKA'),
        'op_limit': crm_tekst.ts_stala(src, 'OCHRONA_PRAWNA_LIMIT'),
        'rodzaje_gabinetu': [{'klucz': k, 'nazwa': n} for k, n in re.findall(para, blok(src, 'export const RODZAJE_GABINETU', '];'))],
        'liczba_osob': [{'klucz': k, 'nazwa': n} for k, n in re.findall(para, blok(src, 'export const LICZBA_OSOB', '];'))],
        'pytania': {k: re.search(k + r": '([^']*)'", pyt).group(1) for k in ('rodzaje', 'osoby')},
        'ankieta': crm_tekst.ts_lista(src, 'ZABIEGI_ANKIETA'),
        'ankieta_dawne': crm_tekst.ts_slownik_napisow(src, 'ZABIEGI_ANKIETA_DAWNE'),
        # Opcjonalna: CRM usuwa tę stałą razem z plakietką (00, Q7; docs/koncepcja/do-crm/2026-12-22-Q7-plakietka-najczesciej-wybierany.md).
        'najczesciej': crm_tekst.ts_stala(src, 'SUMA_NAJCZESCIEJ_WYBIERANA') if 'export const SUMA_NAJCZESCIEJ_WYBIERANA' in src else None,
    }


def tekst_komponentu(crm, plik):
    """Tekst komponentu Svelte bez znaczników HTML, z białymi znakami złączonymi."""
    s = crm_tekst.czytaj(crm, KOMPONENTY + plik)
    return crm_tekst.bez_bialych(re.sub(r'<[^>]+>', ' ', s)).replace(' .', '.').replace('( ', '(').replace(' )', ')')


# --- niezależna implementacja reguł CRM (Decimal) ---
def kategoria(rodzaje):
    """= kategoriaZRodzajow w CRM (stan sprzed D45)."""
    if not rodzaje:
        return None
    r = set(rodzaje)
    l2 = 'kosmetologiczny' in r or 'tatuaz' in r
    if 'podologiczny' in r or (l2 and 'fryzjerski' in r):
        return 'pelny'
    return 'kosmetologiczny' if l2 else 'kosmetyczny_fryzjerski'


# --- reguła kategorii portalu (decyzja zleceniodawcy D45, 16.11.2026) – niezależnie od oc-skladka.js i oc_taryfa.py ---
def kategoria_d45(rodzaje):
    """Rodzaj z listy nr 1 (kosmetyczny, fryzjerski, masaż) razem z rodzajem z listy nr 2 (kosmetologiczny, tatuaż) – pełna;
    podologia zawsze pełna; same rodzaje z listy nr 2 – kosmetologiczna; same z listy nr 1 – kosmetyczna i fryzjerska."""
    if not rodzaje:
        return None
    r = set(rodzaje)
    l1 = bool(r & {'kosmetyczny', 'fryzjerski', 'masaz'})
    l2 = bool(r & {'kosmetologiczny', 'tatuaz'})
    if 'podologiczny' in r or (l1 and l2):
        return 'pelny'
    return 'kosmetologiczny' if l2 else 'kosmetyczny_fryzjerski'


def ODSTEPSTWO_D45(rodzaje):
    """Połączenia rodzajów, w których portal (D45) i CRM (kategoriaZRodzajow) celowo dają różne kategorie – zapisane słowami
    decyzji, nie jako różnica dwóch funkcji (main() sprawdza, że to dokładnie te same połączenia)."""
    r = set(rodzaje)
    return ('fryzjerski' not in r and 'podologiczny' not in r and bool(r & {'kosmetyczny', 'masaz'})
            and bool(r & {'kosmetologiczny', 'tatuaz'}))


# --- D50 (decyzja zleceniodawcy z 22.12.2026) – zabieg z innej listy; niezależnie od oc-skladka.js ---
LISTA_RODZAJU = {'kosmetyczny': 'lista-1', 'fryzjerski': 'lista-1', 'masaz': 'lista-1',
                 'kosmetologiczny': 'lista-2', 'tatuaz': 'lista-2', 'podologiczny': 'lista-3'}


def zabiegi_z_innej_listy(rodzaje, zabiegi, listy):
    """Zabiegi z list nr 1–3, których żadna lista nie jest listą zaznaczonego rodzaju; bez rodzaju – brak. listy: id → zbiór list."""
    moje = {LISTA_RODZAJU[r] for r in rodzaje}
    return [z for z in zabiegi if moje and listy[z] and not listy[z] & moje]


def format_suma(s):
    return '{:,}'.format(s).replace(',', '.') + ' zł'


def format_zl(k):
    zl, gr = divmod(int(k * 100), 100)
    calosc = str(zl) if zl < 10000 else '{:,}'.format(zl).replace(',', ' ')  # pl-PL: grupowanie od 5 cyfr
    return '%s,%02d zł' % (calosc, gr)


def wycena_crm(C, rodzaje, osoby, suma, op, ankieta, regula=kategoria):
    """= wycenaNowej + skladkaProgramu na stałych z CRM; None – CRM nie wycenia (brak sumy). regula=kategoria_d45 – ta sama
    wycena z kategorią portalu (D45)."""
    if not suma:
        return None
    if ankieta:
        return {'stan': 'indywidualna', 'powod': 'zabiegi wymagające ankiety podlegają ocenie ubezpieczyciela'}
    k = regula(rodzaje)
    if not k or not osoby:
        return {'stan': 'indywidualna', 'powod': 'brak danych do wyceny'}
    if osoby == '9+':
        return {'stan': 'indywidualna', 'powod': POWOD_OSOBY_CRM}
    kat = next(x for x in C['kategorie'] if x['klucz'] == k)
    baza = Decimal(kat['skladka'][str(suma)])
    z = baza * (1 + Decimal(str(C['doplata_6_8_osob']))) if osoby == '6-8' else baza
    kwota = (z + (Decimal(C['op_skladka']) if op else 0)).quantize(Decimal('0.01'), ROUND_HALF_UP)
    czesci = ['%s, suma %s: %s zł' % (kat['nazwa'], format_suma(suma), baza)]
    if osoby == '6-8':
        czesci.append('+25% (6–8 osób)')
    if op:
        czesci.append('+%d zł ochrona prawna' % C['op_skladka'])
    return {'stan': 'kwota', 'kategoria': k, 'nazwa': kat['nazwa'], 'kwota': kwota, 'tekst_crm': format_zl(kwota),
            'opis_crm': ', '.join(czesci)}


def main(argv):
    crm = crm_tekst.katalog_crm(argv)
    if not (crm / crm_tekst.PROGRAM).is_file():
        print('BRAK CRM: %s – podaj --crm KATALOG albo CRMAURA_DIR' % (crm / crm_tekst.PROGRAM))
        return 2
    src = crm_tekst.czytaj(crm)
    C = stale_crm(src)
    # po usunięciu plakietki w CRM (Q7) kontrola ma działać dalej: ten sam odczyt na tekście bez stałej (uwaga po weryfikacji 22.12.2026)
    bez_plakietki = re.sub(r'export const SUMA_NAJCZESCIEJ_WYBIERANA[^\n]*\n', '', src)
    rowne('CRM bez SUMA_NAJCZESCIEJ_WYBIERANA (Q7): stałe taryfy', {**stale_crm(bez_plakietki), 'najczesciej': None}, {**C, 'najczesciej': None})
    rowne('CRM bez SUMA_NAJCZESCIEJ_WYBIERANA (Q7): plakietka', stale_crm(bez_plakietki)['najczesciej'], None)
    T = json.loads(TARYFA.read_text(encoding='utf-8'))
    F = json.loads(FIXTURE.read_text(encoding='utf-8'))

    # 1. Stałe
    rowne('program', T['program'], C['program'])
    rowne('sumy', T['sumy'], C['sumy'])
    rowne('kategorie', T['kategorie'], C['kategorie'])
    rowne('doplata_6_8_osob', T['doplata_6_8_osob'], C['doplata_6_8_osob'])
    rowne('ochrona_prawna.skladka', T['ochrona_prawna']['skladka'], C['op_skladka'])
    rowne('ochrona_prawna.limit', T['ochrona_prawna']['limit'], C['op_limit'])
    rowne('rodzaje_gabinetu', T['rodzaje_gabinetu'], C['rodzaje_gabinetu'])
    rowne('liczba_osob', T['liczba_osob'], C['liczba_osob'])
    rowne('pytania.rodzaje', T['pytania']['rodzaje'], C['pytania']['rodzaje'])
    rowne('pytania.osoby', T['pytania']['osoby'], C['pytania']['osoby'])
    apk = tekst_komponentu(crm, 'KrokApk.svelte')
    if '(%s)' % T['pytania']['rodzaje_podpowiedz'] not in apk:
        bledy.append('pytania.rodzaje_podpowiedz: brak „(%s)” w KrokApk.svelte' % T['pytania']['rodzaje_podpowiedz'])

    # 7. Q10: dopisek pod pytaniem o osoby – tylko na portalu
    podp = T['pytania'].get('osoby_podpowiedz', '')
    if not podp:
        bledy.append('pytania.osoby_podpowiedz: brak dopisku o osobach (00, Q10)')
    elif any(podp in tekst_komponentu(crm, x) or podp in src for x in ('KrokApk.svelte', 'KrokWniosek.svelte', 'KrokWniosekNowy.svelte')):
        bledy.append('pytania.osoby_podpowiedz: CRM ma już dopisek „%s” – porównaj brzmienie na wszystkich ekranach z pytaniem o osoby '
                     'i usuń BRAK W CRM z punktu 7 tej kontroli' % podp)
    else:
        info.append('BRAK W CRM: dopisek „%s” pod pytaniem o osoby (00, Q10; brief %s)' % (podp, BRIEF_Q10))

    # 5. Wariant bez działalności gospodarczej (Q14) – BRAK W CRM (opis w nagłówku)
    bd = T.get('bez_dzialalnosci')
    if bd:
        if bd.get('w_crm') is not False:
            bledy.append('bez_dzialalnosci.w_crm: oczekiwane false (CRM nie zna wariantu) – po wdrożeniu w CRM porównaj stałe i zmień tę kontrolę')
        op = T.get(bd.get('ochrona_prawna'), {})
        rowne('bez_dzialalnosci → ochrona prawna (składka, limit)', (op.get('skladka'), op.get('limit')), (C['op_skladka'], C['op_limit']))
        if bd.get('suma') in C['sumy']:
            bledy.append('bez_dzialalnosci.suma %s jest sumą taryfy gabinetu w CRM – sprawdź decyzję (00, Q14)' % bd.get('suma'))
        slad = re.search(r'BEZ_DZIALALNOSCI|bez_dzialalnosci|nieprowadząc|bez działalności', src, re.I)
        if slad:
            bledy.append('program.ts ma ślad wariantu bez działalności („%s”) – CRM go wdraża: porównaj stałe z taryfa-oc-beauty.json '
                         '(bez_dzialalnosci) i zaktualizuj punkt 5 tej kontroli' % slad.group(0))
        info.append('BRAK W CRM: %s – %d zł rocznie, suma %s, ochrona prawna +%s zł (stałe od zleceniodawcy z 21.12.2026, 00 Q14; brief '
                    'docs/koncepcja/do-crm/2026-12-21-Q14-wariant-bez-dzialalnosci.md)'
                    % (bd['nazwa'], bd['skladka'], format_suma(bd['suma']), op.get('skladka')))

    # 2. Reguła i teksty
    for nazwa, wzor in WZORZEC.items():
        if nazwa == 'formaty':
            m = re.search(r'export const formatSuma = .*?;\nexport const formatZl = .*?;', src, re.S)
            kod = m.group(0) if m else ''
        else:
            kod = crm_tekst.ts_funkcja(src, nazwa)
        if crm_tekst.bez_bialych(kod) != crm_tekst.bez_bialych(wzor):
            bledy.append('%s: kod CRM ≠ wzorzec – przejrzyj oc-skladka.js i zaktualizuj WZORZEC%s' % (nazwa, (
                ' (jeśli CRM wdrożył regułę D45 – usuń oznaczenia odstepstwo_D45 z fixture i wyjątek D45 z tego skryptu)'
                if nazwa == 'kategoriaZRodzajow' else '')))
    if "powod: '%s'" % T['powody_wyceny_indywidualnej']['ankieta'] not in crm_tekst.ts_funkcja(src, 'wycenaNowej'):
        bledy.append('powody_wyceny_indywidualnej.ankieta: nie ma go w wycenaNowej')
    # 7. ODSTĘPSTWO Q10: portal – POWOD_OSOBY_PORTAL, CRM – jeszcze POWOD_OSOBY_CRM (oba dosłownie; inna treść po którejś stronie = błąd)
    rowne('powody_wyceny_indywidualnej.osoby (00, Q10)', T['powody_wyceny_indywidualnej']['osoby'], POWOD_OSOBY_PORTAL)
    if "powod: '%s'" % POWOD_OSOBY_CRM not in crm_tekst.ts_funkcja(src, 'skladkaProgramu'):
        bledy.append('ODSTĘPSTWO Q10 nieaktualne: skladkaProgramu w CRM nie ma już powodu „%s” – usuń POWOD_OSOBY_CRM i wyjątek z tego skryptu, '
                     'pola odstepstwo_Q10 z fixture, zaktualizuj WZORZEC i porównaj brzmienie z portalem („%s”)' % (POWOD_OSOBY_CRM, POWOD_OSOBY_PORTAL))
    kb = T['komunikaty_brakow']
    for klucz in ('rodzaje', 'osoby'):
        if "bledy.push('%s')" % kb[klucz] not in crm_tekst.ts_funkcja(src, 'waliduj_apk'):
            bledy.append('komunikaty_brakow.%s: nie ma go w waliduj_apk' % klucz)
    if "'%s'" % kb['ankieta_bez_pozycji'] not in crm_tekst.czytaj(crm, KOMPONENTY + 'stan.svelte.ts'):
        bledy.append('komunikaty_brakow.ankieta_bez_pozycji: nie ma go w stan.svelte.ts')
    nowy = tekst_komponentu(crm, 'KrokWniosekNowy.svelte')
    if kb['suma'].replace('zobaczyć składkę', 'zobaczyć orientacyjną składkę') not in nowy:
        bledy.append('komunikaty_brakow.suma: w KrokWniosekNowy.svelte nie ma odpowiednika (CRM ze słowem o niepewności kwoty)')
    tc = T['teksty_crm']
    if tc['zabiegi_z_innej_listy']['tekst'] not in tekst_komponentu(crm, 'KrokWniosek.svelte'):
        bledy.append('teksty_crm.zabiegi_z_innej_listy: zdania nie ma dosłownie w KrokWniosek.svelte')
    kw = tekst_komponentu(crm, 'KrokKwalifikacje.svelte')
    for i, t in enumerate(tc['dokumenty_przy_zabiegach_z_ankiety']['pozycje'], 1):
        if t not in kw:
            bledy.append('teksty_crm.dokumenty_przy_zabiegach_z_ankiety[%d]: nie ma dosłownie w KrokKwalifikacje.svelte' % i)

    # 3. Fixture – niezależne przeliczenie; 4. odstępstwo D45 (różnica z CRM tylko w połączeniach D45 i z oznaczeniem)
    klucze = [r['klucz'] for r in C['rodzaje_gabinetu']]
    wszystkie = [[r for i, r in enumerate(klucze) if m >> i & 1] for m in range(1, 1 << len(klucze))]
    rozne = [r for r in wszystkie if kategoria(r) != kategoria_d45(r)]
    if sorted(map(sorted, rozne)) != sorted(sorted(r) for r in wszystkie if ODSTEPSTWO_D45(r)) or len(rozne) != 9:
        bledy.append('D45: połączenia z różną kategorią CRM/portal (%d) ≠ ODSTEPSTWO_D45 (9)' % len(rozne))
    odstepstwa, odst_d50, odst_q10 = [], [], []
    porownane = portal = 0
    LISTY = {z['id']: {x['lista'] for x in z['pozycje']} & set(LISTA_RODZAJU.values())
             for z in json.loads(ZABIEGI.read_text(encoding='utf-8'))['zabiegi']}
    for p in F['przypadki']:
        for n in p['zabiegi_ankieta']:
            if n not in C['ankieta']:
                bledy.append('%s: „%s” spoza ZABIEGI_ANKIETA (CRM odrzuci bez komunikatu)' % (p['id'], n))
        w = wycena_crm(C, p['rodzaje'], p['osoby'], p['suma'], p['ochrona_prawna'], p['zabiegi_ankieta'])
        o, od, od50 = p['oczekiwane'], p.get('odstepstwo_D45'), p.get('odstepstwo_D50')
        # wybrane zabiegi: pole zabiegi (grupa G) albo wybór w wyszukiwarce (grupa E)
        zabiegi = p.get('zabiegi') or [x for x in [(p['wyszukiwarka'] or {}).get('wybrano')] if x]
        obce = [z for z in zabiegi if z not in LISTY]
        if obce:
            bledy.append('%s: zabiegi spoza zabiegi-oc-beauty.json: %s' % (p['id'], obce))
            continue
        inne = zabiegi_z_innej_listy(p['rodzaje'], zabiegi, LISTY)
        if p['tylko_portal']:
            portal += 1
            if w is not None and w.get('powod') != 'brak danych do wyceny':
                bledy.append('%s: oznaczony tylko_portal, a CRM go wycenia (%s) – porównaj z CRM' % (p['id'], w))
            if od or od50 or p.get('odstepstwo_Q10'):
                bledy.append('%s: odstepstwo_D45 / odstepstwo_D50 / odstepstwo_Q10 przy przypadku tylko_portal' % p['id'])
            continue
        porownane += 1
        # wynik portalu: ta sama wycena z kategorią portalu – D45 (same rodzaje), a przy zabiegu z innej listy pełna taryfa (D50)
        wp45 = wycena_crm(C, p['rodzaje'], p['osoby'], p['suma'], p['ochrona_prawna'], p['zabiegi_ankieta'], kategoria_d45)
        wp = wp45 if not inne else wycena_crm(C, p['rodzaje'], p['osoby'], p['suma'], p['ochrona_prawna'], p['zabiegi_ankieta'],
                                              lambda _: 'pelny')
        rozni45 = w is not None and wp45 is not None and w != wp45
        rozni50 = wp45 is not None and wp is not None and wp45 != wp
        if rozni45 and not ODSTEPSTWO_D45(p['rodzaje']):
            bledy.append('%s: portal ≠ CRM poza połączeniami D45 (%s)' % (p['id'], '+'.join(p['rodzaje'])))
        for jest, rozni, nr in ((od, rozni45, 'D45'), (od50, rozni50, 'D50')):
            if bool(jest) != rozni:
                bledy.append('%s: %s' % (p['id'], 'odstepstwo_%s bez różnicy z CRM' % nr if jest else
                                         'różnica z CRM (%s) bez oznaczenia odstepstwo_%s' % (nr, nr)))
        if wp is None or wp['stan'] != o['stan']:
            bledy.append('%s: stan %s ≠ CRM %s' % (p['id'], o['stan'], wp and wp['stan']))
            continue
        q10 = p.get('odstepstwo_Q10')
        rozniq = wp.get('powod') == POWOD_OSOBY_CRM
        if bool(q10) != rozniq:
            bledy.append('%s: %s' % (p['id'], 'odstepstwo_Q10 bez różnicy z CRM' if q10 else 'inny powód niż w CRM (więcej niż 8 osób) bez oznaczenia odstepstwo_Q10'))
        if o['stan'] == 'kwota':
            for pole in ('kategoria', 'nazwa', 'tekst_crm', 'opis_crm'):
                rowne('%s %s' % (p['id'], pole), o[pole], wp[pole])
            rowne('%s kwota' % p['id'], Decimal(str(o['kwota'])), wp['kwota'])
        elif rozniq:
            rowne('%s powód (portal, Q10)' % p['id'], o['powod'], POWOD_OSOBY_PORTAL)
            rowne('%s odstepstwo_Q10' % p['id'], q10, {'powod_crm': wp['powod']})
            odst_q10.append('%s %s, %s: portal „%s”, CRM „%s”' % (p['id'], ' + '.join(p['rodzaje']), p['osoby'], o['powod'], wp['powod']))
        else:
            rowne('%s powód' % p['id'], o['powod'], wp['powod'])
        for x, rozni, nr, lista in ((od, rozni45, 'D45', odstepstwa), (od50, rozni50, 'D50', odst_d50)):
            if not (x and rozni):
                continue
            # treść oznaczenia = wynik CRM dosłownie; kwota portalu = oczekiwane
            for pole, crm_pole in (('kategoria_crm', 'kategoria'), ('nazwa_crm', 'nazwa'), ('tekst_crm', 'tekst_crm'),
                                   ('opis_crm', 'opis_crm')):
                rowne('%s odstepstwo_%s.%s' % (p['id'], nr, pole), x.get(pole), w[crm_pole])
            rowne('%s odstepstwo_%s.kwota_crm' % (p['id'], nr), Decimal(str(x.get('kwota_crm'))), w['kwota'])
            rowne('%s odstepstwo_%s.kwota_portalu' % (p['id'], nr), Decimal(str(x.get('kwota_portalu'))), wp['kwota'])
            if nr == 'D50':
                rowne('%s odstepstwo_D50.zabiegi_z_innej_listy' % p['id'], x.get('zabiegi_z_innej_listy'), inne)
            lista.append('%s %s%s, %s, suma %s%s: portal %s („%s”), CRM %s („%s”)' % (
                p['id'], ' + '.join(p['rodzaje']), ' + zabieg z innej listy: ' + ', '.join(inne) if nr == 'D50' else '',
                p['osoby'], format_suma(p['suma']), ', ochrona prawna' if p['ochrona_prawna'] else '',
                wp['tekst_crm'], wp['nazwa'], w['tekst_crm'], w['nazwa']))
    if not odst_d50:
        bledy.append('D50: fixture bez przypadku z zabiegiem z innej listy (odstepstwo_D50)')
    if not odst_q10:
        bledy.append('Q10: fixture bez przypadku z więcej niż 8 osobami (odstepstwo_Q10)')
    maski = set()
    komb_d45 = []
    for k in F['kombinacje_rodzajow']:
        opis = '+'.join(k['rodzaje']) or '—'
        kc, kp, od = kategoria(k['rodzaje']), kategoria_d45(k['rodzaje']), k.get('odstepstwo_D45')
        rowne('kombinacja %s (D45)' % opis, k['kategoria'], kp)
        if kc != kp:
            if not (od and ODSTEPSTWO_D45(k['rodzaje'])):
                bledy.append('kombinacja %s: portal %s ≠ CRM %s bez oznaczenia odstepstwo_D45' % (opis, kp, kc))
            else:
                rowne('kombinacja %s odstepstwo_D45.kategoria_crm' % opis, od.get('kategoria_crm'), kc)
                komb_d45.append('%s (CRM %s → portal %s)' % (' + '.join(k['rodzaje']), kc, kp))
        elif od:
            bledy.append('kombinacja %s: odstepstwo_D45 bez różnicy z CRM' % opis)
        maski.add(tuple(r in k['rodzaje'] for r in klucze))
    rowne('kombinacje: różne podzbiory 6 rodzajów', len(maski), 64)
    rowne('kombinacje z odstepstwo_D45', len(komb_d45), 9)
    warianty = set()
    for k in F['kwoty_taryfy']:
        rod = {'kosmetyczny_fryzjerski': ['kosmetyczny'], 'kosmetologiczny': ['kosmetologiczny'], 'pelny': ['podologiczny']}[k['kategoria']]
        w = wycena_crm(C, rod, k['osoby'], k['suma'], k['ochrona_prawna'], [])
        rowne('kwota %s/%s/%s/%s' % (k['kategoria'], k['suma'], k['osoby'], k['ochrona_prawna']), Decimal(str(k['kwota'])), w['kwota'])
        warianty.add((k['kategoria'], k['suma'], k['osoby'], k['ochrona_prawna']))
    rowne('kwoty: różne warianty', len(warianty), 36)

    if C['najczesciej'] is None:
        info.append('plakietka usunięta w CRM (Q7) – usuń z tego skryptu odczyt SUMA_NAJCZESCIEJ_WYBIERANA i pozycję o wyróżnionej sumie, '
                    'odnotuj wdrożenie w 14 (P1-16) i 00 (Q7)')
    else:
        info.append('celowa różnica portalu: brak wyróżnionej sumy (CRM: SUMA_NAJCZESCIEJ_WYBIERANA = %d; do usunięcia w CRM – 14, P1-16)'
                    % C['najczesciej'])
    info.append('celowe różnice portalu: kwota z groszami '
                'w typografii portalu (CRM: formatZl); sumy „200 000 zł” (CRM: formatSuma „200.000 zł”); stany braków '
                'danych tylko w portalu (przypadków tylko_portal: %d); kategoria taryfy według decyzji D45 – %d połączeń '
                'rodzajów, CRM do zmiany (docs/koncepcja/do-crm/2026-11-16-D45-kategoria-taryfy-oc.md); zabieg z innej listy '
                '– pełna taryfa (D50), CRM liczy tylko z rodzajów działalności; powód przy więcej niż 8 osobach – brzmienie Q10 (%s)'
                % (portal, len(komb_d45), BRIEF_Q10))
    print('\n'.join('BŁĄD: ' + b for b in bledy) or 'OK')
    print('przypadki porównane z CRM: %d (w tym z odstępstwem D45: %d, D50: %d, Q10: %d; tylko portal: %d); kombinacje: %d (odstępstwo D45: %d); '
          'kwoty: %d; ankieta w CRM: %d pozycji' % (porownane, len(odstepstwa), len(odst_d50), len(odst_q10), portal, len(F['kombinacje_rodzajow']),
                                                     len(komb_d45), len(F['kwoty_taryfy']), len(C['ankieta'])))
    print('\n'.join('ODSTĘPSTWO D45 (przypadek): ' + x for x in odstepstwa))
    print('\n'.join('ODSTĘPSTWO D45 (kombinacja): ' + x for x in komb_d45))
    print('\n'.join('ODSTĘPSTWO D50 (przypadek): ' + x for x in odst_d50))
    print('\n'.join('ODSTĘPSTWO Q10 (przypadek): ' + x for x in odst_q10))
    print('\n'.join('INFO: ' + i for i in info))
    return 1 if bledy else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
