#!/usr/bin/env python3
"""Taryfa OC beauty (snippets/taryfa-oc-beauty.json) dla generatorów stron: formaty kwot, opis reguły kategorii słowami,
tabela „Pełna taryfa OC” i nota pod nią – jedna implementacja dla oc-beauty.html (GEN:taryfa) i makieta-v3.html (gen:taryfa).

Reguła kategorii portalu – decyzja zleceniodawcy D45 z 16.11.2026 (00): rodzaj z listy nr 1 (kosmetyczny, fryzjerski, masaż)
razem z rodzajem z listy nr 2 (kosmetologiczny, tatuaż) – pełna taryfa; podologia zawsze pełna; same rodzaje z listy nr 2 –
kosmetologiczna; same z listy nr 1 – kosmetyczna i fryzjerska. Grupy rodzajów są danymi (taryfa-oc-beauty.json → regula_kategorii),
sama reguła – kodem (snippets/oc-skladka.js: kategoria; tu – kategoria()). To ODSTĘPSTWO od CRM (kategoriaZRodzajow: z listą nr 2
pełną taryfę daje tylko salon fryzjerski) w 9 połączeniach rodzajów – check_zgodnosc_crm.py przyjmuje je tylko z oznaczeniem
odstepstwo_D45 w fixture. Tu jest też opis reguły słowami (OPIS_KATEGORII) i warunek (WARUNEK), który go wyraża; kontrola()
sprawdza na wszystkich 63 niepustych połączeniach rodzajów, że warunek = kategoria() = fixture kontrola/kalkulator-przypadki.json
(64 kombinacje) i że każdy rodzaj działalności jest w dokładnie jednej grupie regula_kategorii.
D50 (22.12.2026): kalkulator liczy taryfę także z wybranych zabiegów – zabieg z innej listy niż lista zaznaczonego rodzaju daje pełną
taryfę (OcSkladka.kategoria z trzecim argumentem). kategoria() tutaj jest tą samą regułą bez zabiegów (samych rodzajów). Słowami: warunek
o zabiegu (PELNA_Z_ZABIEGU) jest częścią opisu taryfy pełnej (OPIS_KATEGORII – tabela taryfy, llms.txt), a tam, gdzie obok stoi zasada
jednej listy (zasady pod listami i FAQ strony OC), mówi go sama zasada – reguly_kategorii(zabiegi=False), żeby reguła była w widoku raz.

Formaty (Q9): sumy gwarancyjne zawsze pełną kwotą – „200 000 zł”, zakres „100 000–300 000 zł” (decyzja zleceniodawcy z 22.12.2026: „pełna”;
do tego dnia w tabelach i kafelkach „200 tys. zł”; kontrola/check_oc_spojnosc.py, część N); tabele taryfy bez groszy („1 250 zł”), kwota
z wyliczenia z groszami („987,50 zł”) – bez zmian; separator tysięcy i spacja przed „zł” – twarde (U+00A0).

Uruchom: python3 -I oc_taryfa.py – kontrola opisu reguły i podgląd tabeli.
"""
import html
import itertools
import json
import pathlib
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import typografia as ty  # noqa: E402

REPO = pathlib.Path(__file__).resolve().parents[2]
SN = REPO / 'docs/koncepcja/snippets'
TARYFA = SN / 'taryfa-oc-beauty.json'
FIXTURE = pathlib.Path(__file__).resolve().parent / 'kontrola/kalkulator-przypadki.json'
NB = ' '

T = json.loads(TARYFA.read_text(encoding='utf-8'))
KAT = {k['klucz']: k for k in T['kategorie']}
RODZAJE = [r['klucz'] for r in T['rodzaje_gabinetu']]
NAZWA_RODZAJU = {r['klucz']: r['nazwa'] for r in T['rodzaje_gabinetu']}
REGULA = T['regula_kategorii']
LISTA1, LISTA2, ZAWSZE_PELNA = set(REGULA['lista_1']), set(REGULA['lista_2']), set(REGULA['zawsze_pelna'])

# Opis słowami, które rodzaje działalności prowadzą do której taryfy (plan 2.3 i 3; reguła D45 – odstępstwo od CRM).
OPIS_RODZAJOW = {
    'kosmetyczny_fryzjerski': 'tylko gabinet kosmetyczny, salon fryzjerski lub salon masażu (także razem)',
    'kosmetologiczny': 'tylko gabinet kosmetologiczny lub salon tatuażu (także razem)',
    'pelny': ('gabinet podologiczny (z innymi rodzajami lub bez) albo gabinet kosmetyczny, salon fryzjerski lub salon masażu '
              'razem z gabinetem kosmetologicznym lub salonem tatuażu'),
}
# D50 (decyzja zleceniodawcy z 22.12.2026: „jeśli conajmniej jeden zabieg jest z innej listy, składka idzie z kolumny 3!”) – drugi
# warunek taryfy pełnej; pełny opis (rodzaje i zabieg) = OPIS_KATEGORII. Brzmienie po weryfikacji: „nie ma na liście dla rodzaju”, nie „z innej
# listy niż rodzaj działalności” – rodzaj nie jest listą, a zabieg z list nr 1 i 2 (np. „Manicure”) składki gabinetu kosmetycznego nie podnosi.
PELNA_Z_ZABIEGU = 'albo co najmniej jeden zabieg, którego nie ma na liście dla zaznaczonego rodzaju działalności'
OPIS_KATEGORII = dict(OPIS_RODZAJOW, pelny='%s, %s' % (OPIS_RODZAJOW['pelny'], PELNA_Z_ZABIEGU))
# Warunek, który opis rodzajów (OPIS_RODZAJOW) wyraża (sprawdzany z kategoria() i z fixture) – zapisany nazwami rodzajów, bez grup z JSON.
_L1_SLOWAMI, _L2_SLOWAMI = {'kosmetyczny', 'fryzjerski', 'masaz'}, {'kosmetologiczny', 'tatuaz'}
WARUNEK = {
    'kosmetyczny_fryzjerski': lambda r: r <= _L1_SLOWAMI,
    'kosmetologiczny': lambda r: r <= _L2_SLOWAMI,
    'pelny': lambda r: 'podologiczny' in r or (bool(r & _L1_SLOWAMI) and bool(r & _L2_SLOWAMI)),
}


# Zasada jednej listy – decyzja zleceniodawcy D47 z 18.11.2026, druga część według D50 z 22.12.2026 (00): jedno brzmienie dla kalkulatora (opis pola rodzajów działalności),
# zasad pod listami i FAQ strony OC, FAQ strony głównej, hasła słownika „Rodzaj działalności” i llms.txt; brzmienie pilnuje
# kontrola/check_oc_spojnosc.py. Listy → rodzaje działalności: regula_kategorii.listy (Q2, wariant A); podpowiedź w kalkulatorze –
# OcSkladka.podpowiedzList (snippets/oc-skladka.js).
ZASADA_JEDNEJ_LISTY = ('Jeśli wszystkie Twoje zabiegi są na jednej liście, zaznacz tylko rodzaj działalności z tej listy – składka jest '
                       'wtedy z tej listy. Jeśli choć jeden zabieg jest tylko na innej liście, obowiązuje taryfa pełna.')
# Lista nr 3 (Q1, D50): zabieg z niej daje taryfę pełną przy każdym rodzaju działalności; „Gabinet podologiczny” to rodzaj z tej listy, a nie
# warunek ceny – kalkulator liczy 980 zł także bez niego (poprawka po weryfikacji D50; dawne „wymaga rodzaju działalności” jest błędem kontroli).
ZDANIE_LISTA_3_PELNA = 'Zabieg z listy nr 3 (rodzaj działalności z tej listy: „Gabinet podologiczny”) oznacza taryfę pełną.'
# Q5 c (decyzja zleceniodawcy 21.12.2026): pusty wzór ankiety ERGO Hestii (PDF) – tylko po zalogowaniu w Strefie Klienta, z każdego konta
# Strefy (poprawka po weryfikacji 21.12.2026: także konto założone samodzielnie – pracodawca, „Szukam pracy”; strefa-klienta.sql, polityka
# client_forms_account_read). Na stronach publicznych przy pozycjach a–h (kalkulator – gen_kalkulator_dane.py, strona OC – gen_oc_beauty.py)
# jedno zdanie z odnośnikiem do logowania (ścieżka względem design/v3/; tam „Załóż konto”), nigdy do pliku; plik linkują tylko karty
# „Wzory dokumentów” w widokach Strefy (kontrola/check_oc_spojnosc.py, część H – KARTY_WZORU).
LOGOWANIE_STREFY = 'strefa/logowanie.html'
ZDANIE_WZOR_ANKIETY = ('Pusty wzór ankiety pobierzesz <a href="%s">po zalogowaniu w Strefie Klienta</a> – z każdego konta, także '
                       'założonego samodzielnie.' % LOGOWANIE_STREFY)
ZAWSZE_PELNA_LISTA_3 = REGULA['zawsze_pelna'][0]   # jedyny rodzaj działalności z listy nr 3 (kontrola: grupy w kontrola())
LISTY_ZABIEGOW = REGULA['listy']   # [{lista, numer, grupa}] – lista zabiegów → grupa rodzajów działalności

# Wariant bez działalności gospodarczej (Q14): Aneks nr 5 pkt 3 – „Rozszerza się wariant ubezpieczenia dla kosmetyczek/kosmetologów
# nieprowadzących działalności gospodarczej o listę zabiegów dla kosmetyczek/kosmetologów nr 2.”; decyzje zleceniodawcy z 21.12.2026
# (00, Q14): pełny wariant w kalkulatorze OC, pierwsze pytanie „Prowadzisz działalność gospodarczą?” (Tak / Nie; żadna odpowiedź nie jest
# zaznaczona domyślnie; brak odpowiedzi i „Tak” – ścieżka gabinetu bez zmian), „350 zł rocznie, suma gwarancyjna 50.000 zł”, ochrona
# prawna „jak w OC gabinetu: 92 zł”, „listy nr 1 i 2” (lista nr 3 nieobjęta, a–h – ankieta i wycena indywidualna). Stałe liczbowe –
# taryfa-oc-beauty.json → bez_dzialalnosci (zdania niżej biorą kwoty z niej), wycena – OcSkladka.skladkaOc z dzialalnosc: 'nie'
# (snippets/oc-skladka.js), tu – kwota_bez_dzialalnosci(). Zdania jak ZASADA_JEDNEJ_LISTY: zwykłe spacje, typografię (twarde spacje
# po „z”, „i”, „nr”, przed „zł” i w grupach cyfr) dodaje typografia.py – tekst_bez_dzialalnosci() albo ty.html()/ty.tekst() w generatorze;
# formy neutralne („Ty”), bez form rodzajowych, bez słów o niepewności kwoty, bez rekomendacji (kontrola() niżej).
BEZ_DZIALALNOSCI = T['bez_dzialalnosci']
_PL_ZL = lambda n: '{:,} zł'.format(int(n)).replace(',', ' ')   # noqa: E731 – „50 000 zł” bez twardych spacji (dodaje je typografia.py)
PYTANIE_DZIALALNOSC = 'Prowadzisz działalność gospodarczą?'
ODPOWIEDZI_DZIALALNOSC = (('tak', 'Tak'), ('nie', 'Nie'))   # wartości = pole dzialalnosc w OcSkladka.skladkaOc
# nazwa wariantu słowami Aneksu nr 5 pkt 3 (bez dodatkowych warunków kwalifikacji – kto i jak to potwierdza: 00, Q14, otwarte)
DLA_KOGO_BEZ_DZIALALNOSCI = 'dla kosmetyczek/kosmetologów nieprowadzących działalności gospodarczej'
NAZWA_BEZ_DZIALALNOSCI = BEZ_DZIALALNOSCI['nazwa']   # „Wariant ubezpieczenia dla kosmetyczek/kosmetologów nieprowadzących …”
ZDANIE_CENY_BEZ_DZIALALNOSCI = '%s rocznie, suma gwarancyjna %s' % (
    _PL_ZL(BEZ_DZIALALNOSCI['skladka']), _PL_ZL(BEZ_DZIALALNOSCI['suma']))   # „350 zł rocznie, suma gwarancyjna 50 000 zł” (bez kropki)
ZDANIE_OCHRONY_BEZ_DZIALALNOSCI = ('Możesz dokupić klauzulę ochrony prawnej – taką samą jak w OC gabinetu: +%s rocznie, razem %s.' % (
    _PL_ZL(T[BEZ_DZIALALNOSCI['ochrona_prawna']]['skladka']),
    _PL_ZL(BEZ_DZIALALNOSCI['skladka'] + T[BEZ_DZIALALNOSCI['ochrona_prawna']]['skladka'])))
ZDANIE_LISTY_BEZ_DZIALALNOSCI = 'Wariant obejmuje zabiegi z list nr 1 i 2.'
ZDANIE_LISTA_3_BEZ_DZIALALNOSCI = 'Zabiegi z listy nr 3 (podologia) nie są objęte tym wariantem.'
ZDANIE_ANKIETA_BEZ_DZIALALNOSCI = ('Przy zabiegach wymagających ankiety ERGO Hestii (pozycje a–h) – tak jak w OC gabinetu – składkę ustala '
                                   'indywidualnie ubezpieczyciel na podstawie ankiety.')
ZDANIE_ZAKRESU_BEZ_DZIALALNOSCI = ' '.join((ZDANIE_LISTY_BEZ_DZIALALNOSCI, ZDANIE_LISTA_3_BEZ_DZIALALNOSCI, ZDANIE_ANKIETA_BEZ_DZIALALNOSCI))
# Q14 (2/3, kalkulator): neutralne odesłanie do doradcy pod opisem wariantu i przy zabiegu z listy nr 3 (bez wskazywania innego wariantu
# i bez warunków kwalifikacji – kto i jak potwierdza brak działalności, inny zawód bez działalności: 00, Q14, otwarte). „Zapytaj doradcę”
# generator (gen_kalkulator_dane.py) zamienia na odnośnik do formularza kontaktu (#kontakt, temat OC).
ZDANIE_DORADCA_BEZ_DZIALALNOSCI = 'Masz pytania o zakres wariantu? Zapytaj doradcę.'
# Q14 (3/3, strona OC i treści): nota pod tabelami taryfy, pytanie FAQ strony OC i zdanie, jak policzyć składkę wariantu w kalkulatorze
# (a–h bez powtórzenia w nocie: warunek o ankiecie stoi w leadzie sekcji i w nocie kalkulatora – SKLADKA_STALA; poprawka po weryfikacji Q6)
NOTA_BEZ_DZIALALNOSCI = 'W wariancie bez działalności gospodarczej zabiegi z listy nr 3 (podologia) nie są objęte.'
PYTANIE_FAQ_BEZ_DZIALALNOSCI = 'Nie prowadzę działalności gospodarczej – czy mogę się ubezpieczyć?'
ZDANIE_KALKULATOR_BEZ_DZIALALNOSCI = ('W kalkulatorze OC odpowiedz „Nie” na pierwsze pytanie „%s” – składkę wariantu zobaczysz od razu.'
                                      % PYTANIE_DZIALALNOSC)
# Q14 – poprawki po weryfikacji (21.12.2026). (1) Stan startowy kalkulatora bez odpowiedzi na pierwsze pytanie (bieżący krok przewodnika –
# krok 1): komunikat w polu wyniku, przycisk i komunikat przy polu dotyczą pytania o działalność gospodarczą, nie rodzaju działalności
# (krok 2) – wynik OcSkladka bez zmian, dawne odnośniki z polami gabinetu działają jak dotąd. (2) Kafelek „Dla kogo” przy odpowiedzi „Nie”:
# bez wskazywania odpowiedzi „Tak” (inny zawód bez działalności – nierozstrzygnięty, 00, Q14) – zdanie, że kalkulator nie pyta wtedy
# o rodzaj działalności, i neutralne odesłanie do doradcy (ZDANIE_DORADCA_BEZ_DZIALALNOSCI). (3) Ścieżka zakupu OC na stronach: e-mail
# z linkiem do APK i wniosku – tylko przy OC gabinetu (działalność gospodarcza); w wariancie bez działalności doradca kontaktuje się
# i prowadzi wniosek (CRM wariantu nie zna – brief do-crm/2026-12-21-Q14-…, 00 Q14 (7)); pierwszy krok zakupu – pierwsze pytanie.
_PYTANIE_ZALEZNE = PYTANIE_DZIALALNOSC[0].lower() + PYTANIE_DZIALALNOSC[1:].rstrip('?')   # „prowadzisz działalność gospodarczą”
BRAK_DZIALALNOSC = 'Odpowiedz, czy %s.' % _PYTANIE_ZALEZNE
CTA_BRAK_DZIALALNOSC = 'Najpierw odpowiedz, czy %s' % _PYTANIE_ZALEZNE          # przycisk – bez kropki, jak CTA_BRAK w kalkulatorze
POLE_BRAK_DZIALALNOSC = 'Odpowiedz „%s” albo „%s”.' % (ODPOWIEDZI_DZIALALNOSC[0][1], ODPOWIEDZI_DZIALALNOSC[1][1])
PROFIL_BEZ_DZIALALNOSCI = 'Przy odpowiedzi „%s” kalkulator nie pyta o rodzaj działalności.' % ODPOWIEDZI_DZIALALNOSC[1][1]
ZAKUP_GABINET = ('Przy OC gabinetu (działalność gospodarcza) doradca Aura Expert prześle Ci e-mail z osobistym linkiem do analizy potrzeb '
                 '(APK) i wniosku w serwisie portal.beautypolisa.eu.')
ZAKUP_BEZ_DZIALALNOSCI = 'W wariancie bez działalności gospodarczej doradca Aura Expert skontaktuje się z Tobą i poprowadzi wniosek.'
TEKSTY_BEZ_DZIALALNOSCI = {
    'pytanie': PYTANIE_DZIALALNOSC, 'tak': ODPOWIEDZI_DZIALALNOSC[0][1], 'nie': ODPOWIEDZI_DZIALALNOSC[1][1],
    'nazwa': NAZWA_BEZ_DZIALALNOSCI, 'dla_kogo': DLA_KOGO_BEZ_DZIALALNOSCI, 'cena': ZDANIE_CENY_BEZ_DZIALALNOSCI,
    'ochrona': ZDANIE_OCHRONY_BEZ_DZIALALNOSCI, 'listy': ZDANIE_LISTY_BEZ_DZIALALNOSCI, 'lista_3': ZDANIE_LISTA_3_BEZ_DZIALALNOSCI,
    'ankieta': ZDANIE_ANKIETA_BEZ_DZIALALNOSCI, 'zakres': ZDANIE_ZAKRESU_BEZ_DZIALALNOSCI, 'doradca': ZDANIE_DORADCA_BEZ_DZIALALNOSCI,
    'nota': NOTA_BEZ_DZIALALNOSCI, 'faq_pytanie': PYTANIE_FAQ_BEZ_DZIALALNOSCI, 'kalkulator': ZDANIE_KALKULATOR_BEZ_DZIALALNOSCI,
    'brak': BRAK_DZIALALNOSC, 'brak_cta': CTA_BRAK_DZIALALNOSC, 'brak_pole': POLE_BRAK_DZIALALNOSC, 'profil': PROFIL_BEZ_DZIALALNOSCI,
    'zakup_gabinet': ZAKUP_GABINET, 'zakup_bez': ZAKUP_BEZ_DZIALALNOSCI,
}


# Q6 – decyzja zleceniodawcy z 21.12.2026 (dosłownie): „składki są sztywne dla programu tylko jeśli salon nie musi wypełniać ankiety
# indywidualnej oceny ryzyka.” – doprecyzowanie zapisu z 11.11.2026 („składki są sztywne”, bez warunku). Reguła: (1) bez ankiety (żadnej
# pozycji a–h) składka OC z taryfy programu jest stała – bez zastrzeżeń; (2) z ankietą składkę ustala indywidualnie ERGO Hestia, portal
# nie pokazuje kwoty; (3) więcej niż 8 osób wykonujących zabiegi – wycena indywidualna (reguła starsza niż ta odpowiedź;
# CRM: „Składkę ustala indywidualnie … (więcej niż 8 osób wykonujących zabiegi)”), od decyzji Q11 z 22.12.2026 także na podstawie ankiety
# ERGO Hestii; (4) dotyczy programu OC (gabinet
# i wariant bez działalności gospodarczej) – Tax Protect, NNW, ERGO Życie w Biznesie bez zmian. Zasada tekstowa: słowa o stałości składki
# albo taryfy OC tylko razem z WARUNEK_STALOSCI w tym samym albo sąsiednim zdaniu; gdzie na warunek nie ma miejsca (menu, opis strony,
# liczba w hero, kafel) – „taryfa programu” bez przymiotnika (kontrola/check_oc_spojnosc.py, część J). Jedno brzmienie: wersja pełna
# (data-gen oc-stala, pole {oc.stala} w faq-oc-beauty.json) i krótka (data-gen oc-stala-krotko). Zwykłe spacje – typografię dodaje
# typografia.py; nazwa ankiety = hasło słownika „Ankieta indywidualnej oceny ryzyka”.
# Poprawka po weryfikacji (22.12.2026): warunek wymienia oba powody wyceny indywidualnej (ankieta i więcej niż 8 osób) – samo „gdy nie ma
# ankiety” przeczyło wycenie indywidualnej przy więcej niż 8 osobach; bez dopisku „(pozycje a–h)” – litery stoją przy samej ankiecie
# (kalkulator, sekcja #ankieta), a w zdaniu łamały się po półpauzie („a–” / „h”). Przy odpowiedzi „Nie” w kalkulatorze osobne zdanie o wariancie
# (data-gen oc-stala-bez-dz): wariant dotyczy jednej osoby, więc bez liczby osób; pozostały powód wyceny indywidualnej to ankieta.
# Q11 – decyzja zleceniodawcy z 22.12.2026 (dosłownie): „tak, wycena indywidualna w naszym programie to zawsze ankieta” – koniec zdania
# mówi, na jakiej podstawie ERGO Hestia ustala składkę: „… na podstawie ankiety” w obu przypadkach (pozycje a–h i więcej niż 8 osób).
WARUNEK_STALOSCI = 'gdy zabiegi wykonuje do 8 osób i żaden nie wymaga ankiety indywidualnej oceny ryzyka'
_INDYWIDUALNIE = 'w pozostałych przypadkach ustala ją indywidualnie ERGO Hestia na podstawie ankiety'
SKLADKA_STALA_KROTKO = 'Składka jest stała, %s.' % WARUNEK_STALOSCI
SKLADKA_STALA = 'Składka jest stała, %s; %s.' % (WARUNEK_STALOSCI, _INDYWIDUALNIE)
SKLADKA_OC_STALA = SKLADKA_STALA.replace('Składka', 'Składka OC', 1)   # w tekstach o kilku produktach (llms.txt)
WARUNEK_STALOSCI_BEZ_DZIALALNOSCI = 'gdy żaden zabieg nie wymaga ankiety indywidualnej oceny ryzyka'
STALA_BEZ_DZIALALNOSCI = 'Składka w wariancie bez działalności gospodarczej jest stała, %s' % WARUNEK_STALOSCI_BEZ_DZIALALNOSCI
SKLADKA_STALA_BEZ_DZIALALNOSCI = '%s; przy zabiegach z ankiety ustala ją indywidualnie ERGO Hestia.' % STALA_BEZ_DZIALALNOSCI
TEKSTY_STALEJ_SKLADKI = {'oc-stala': SKLADKA_STALA, 'oc-stala-krotko': SKLADKA_STALA_KROTKO, 'oc-stala-bez-dz': SKLADKA_STALA_BEZ_DZIALALNOSCI}


# Q10 – decyzja zleceniodawcy z 22.12.2026 (dosłownie): „liczymy tylko osoby zabiegowe a nie recepcję czy sprzątające”. Pytanie kalkulatora
# zostaje 1:1 jak w APK CRM (pytania.osoby), a pod nim stoi dopisek portalu, kogo nie liczyć – jedno źródło: taryfa-oc-beauty.json →
# pytania.osoby_podpowiedz (gen_kalkulator_dane.py; na stronach pisanych ręcznie data-gen osoby-podpowiedz). Powód wyceny indywidualnej mówi
# o osobach wykonujących zabiegi, nie o zatrudnionych (powody_wyceny_indywidualnej.osoby – odstępstwo od brzmienia CRM do czasu zmiany w CRM).
OSOBY_PODPOWIEDZ = T['pytania']['osoby_podpowiedz']


# Q11 – decyzja zleceniodawcy z 22.12.2026 (dosłownie): „tak, wycena indywidualna w naszym programie to zawsze ankieta”: nota wyniku
# kalkulatora (#calc-ankieta, blok gen:kalk-ankieta-nota) stoi przy KAŻDEJ wycenie indywidualnej gabinetu – zdanie zależy od powodu
# (klucze jak powodKlucz w OcSkladka), a zdanie o e-mailu z linkiem jest wspólne. W wariancie bez działalności noty nie ma (00, Q14 (7)).
# Zdanie „osoby” jest też w podpowiedzi list (oc-skladka.js → podpowiedzList) i przy kafelkach sum – zgodność: kontrola/oc/oc-skladka.test.js,
# kontrola/check_oc_spojnosc.py (część O).
NOTY_ANKIETY = {
    'ankieta': 'Zabiegi wymagające ankiety wycenia ERGO Hestia na podstawie ankiety.',
    'osoby': 'Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia na podstawie ankiety.',
}
NOTA_ANKIETY_LINK = ('Doradca Aura Expert wyśle Ci e-mail z osobistym linkiem w serwisie portal.beautypolisa.eu – wypełnisz w nim ankietę '
                     'razem z analizą potrzeb (APK) i wnioskiem.')


# Q8 – decyzja zleceniodawcy z 22.12.2026 (cała odpowiedź, dosłownie): „q8: 100.000 zł” – portal podaje limit ochrony prawnej także na stronie OC
# i w FAQ (do 22.12.2026 tylko w opisie pola kalkulatora i w stopce dialogu klauzuli). Kwota wyłącznie z taryfa-oc-beauty.json →
# ochrona_prawna.limit: na stronach data-gen op-limit, w faq-oc-beauty.json {op.limit}, w llms.txt, słowniku i schema produktu – asercja
# kontroli (kontrola/check_oc_spojnosc.py, część M). Treść klauzuli limitu nie podaje i zostaje dosłowna (D30). Źródła nie mówią, czy limit
# jest na zdarzenie, czy na okres ubezpieczenia – nigdy „rocznie”, „na zdarzenie”, „na sprawę” przy limicie. „W granicach klauzuli”: koszty
# jednego adwokata lub radcy prawnego klauzula zwraca do wysokości stawek minimalnych, ma też wyłączenia – limit to górna granica.
LIMIT_OP = _PL_ZL(T['ochrona_prawna']['limit'])   # „100 000 zł”
ZDANIE_LIMITU_OP = 'Pokrywa koszty ochrony prawnej w granicach klauzuli – do %s.' % LIMIT_OP   # strona OC, FAQ (FAQPage), llms.txt


# Q14 (3/3): najniższa składka i zakres sum OC w treściach stron (decyzja z 21.12.2026: wariant za 350 zł). Gdzie mowa o OC dla branży
# beauty ogólnie – najniższa składka programu z wariantem („od 350 zł”), gdzie mowa wyraźnie o OC gabinetu – najniższa stawka taryfy
# gabinetu („od 400 zł”). Teksty pisane ręcznie na stronach biorą te wartości z elementów <… data-gen="KLUCZ">…</…> (wypelnij_data_gen –
# gen_oc_beauty.py, gen_kalkulator_dane.py), menu produktów – gen_wspolne.py (PRODUKTY), JSON-LD – schema-produkt-oc-beauty.json
# (lowPrice, offerCount; kontrola/check_oc_spojnosc.py, część I). Poprawki po weryfikacji (21.12.2026): hero strony głównej mówi
# o salonie („Twojego salonu”) – liczby w hero to OC gabinetu (oc-gabinet-od, oc-sumy-gabinet); FAQ „Od czego zależy składka OC?” –
# ochrona prawna wariantu zdaniem bd-ochrona. Q14 (8) – decyzja zleceniodawcy z 21.12.2026 („zostaje 400”): hero strony głównej pokazuje
# wyłącznie OC gabinetu – także lead (oc-gabinet-od), bez najniższej składki OC (wcześniej wariant stał w leadzie hero – oc-od).
SKLADKA_OD_GABINETU = min(v for k in T['kategorie'] for v in k['skladka'].values())          # 400 – najniższa stawka taryfy gabinetu
SKLADKA_OD_OC = min(SKLADKA_OD_GABINETU, BEZ_DZIALALNOSCI['skladka'])                       # 350 – najniższa składka OC (wariant)
SUMA_OD_OC = min(min(T['sumy']), BEZ_DZIALALNOSCI['suma'])                                   # 50 000 zł
SUMA_DO_OC = max(T['sumy'])                                                                   # 300 000 zł
KWOTA_BEZ_DZIALALNOSCI_OP = BEZ_DZIALALNOSCI['skladka'] + T[BEZ_DZIALALNOSCI['ochrona_prawna']]['skladka']   # 442


def sumy_od_do(od=None):
    """Zakres sum gwarancyjnych OC (gabinet i wariant): „50 000–300 000 zł”; od=min(T['sumy']) – sumy OC gabinetu „100 000–300 000 zł”."""
    return '%s–%s' % (grupuj(SUMA_OD_OC if od is None else od), suma_pelna(SUMA_DO_OC))


# klucz data-gen → tekst (U+00A0 w środku; w HTML – &nbsp; przez ty.esc)
DATA_GEN = {
    'oc-od': 'od ' + '%d%szł' % (SKLADKA_OD_OC, NB),                       # „od 350 zł” – OC dla branży beauty ogólnie
    'oc-od-kwota': str(SKLADKA_OD_OC),                                      # „350” (kafel produktu: „od <strong>350</strong> zł rocznie”)
    'oc-gabinet-od': 'od ' + '%d%szł' % (SKLADKA_OD_GABINETU, NB),          # „od 400 zł” – OC gabinetu (m.in. lead i liczby hero strony głównej)
    'oc-sumy': None,                                                        # „50 000–300 000 zł” (sumy_od_do)
    'oc-sumy-gabinet': None,                                                # „100 000–300 000 zł” – sumy OC gabinetu (hero strony głównej)
    'bd-cena': None,                                                        # „350 zł rocznie, suma gwarancyjna 50 000 zł”
    'bd-ochrona': None,                                                     # ZDANIE_OCHRONY_BEZ_DZIALALNOSCI (+92 zł, razem 442 zł)
    'oc-stala': None,                                                       # SKLADKA_STALA – kiedy składka jest stała, a kiedy ustala ją ERGO Hestia (Q6)
    'oc-stala-krotko': None,                                                # SKLADKA_STALA_KROTKO – sam warunek stałości (atut na stronie głównej)
    'oc-stala-bez-dz': None,                                                # SKLADKA_STALA_BEZ_DZIALALNOSCI – nota kalkulatora przy odpowiedzi „Nie”
    'op-limit': None,                                                       # LIMIT_OP – limit klauzuli ochrony prawnej (Q8): „100 000 zł”
    'osoby-podpowiedz': None,                                               # OSOBY_PODPOWIEDZ – kogo nie liczyć w pytaniu o osoby (Q10)
}


def tekst_data_gen(klucz):
    if klucz == 'oc-sumy':
        return sumy_od_do()
    if klucz == 'oc-sumy-gabinet':
        return sumy_od_do(min(T['sumy']))
    if klucz == 'bd-cena':
        return ty.tekst(ZDANIE_CENY_BEZ_DZIALALNOSCI)
    if klucz == 'bd-ochrona':
        return ty.tekst(ZDANIE_OCHRONY_BEZ_DZIALALNOSCI)
    if klucz in TEKSTY_STALEJ_SKLADKI:
        return ty.tekst(TEKSTY_STALEJ_SKLADKI[klucz])
    if klucz == 'op-limit':
        return ty.tekst(LIMIT_OP)
    if klucz == 'osoby-podpowiedz':
        return ty.tekst(OSOBY_PODPOWIEDZ)
    return DATA_GEN[klucz]


def wypelnij_data_gen(src, minimum=None):
    """Treść elementów <tag data-gen="KLUCZ" …>…</tag> (KLUCZ z DATA_GEN, treść bez znaczników) = tekst_data_gen(KLUCZ) w HTML (&nbsp;).
    minimum = {klucz: najmniejsza liczba elementów na stronie} – mniej to błąd (ValueError)."""
    licz = {}
    for k in DATA_GEN:
        wart = html.escape(tekst_data_gen(k), quote=False).replace(NB, '&nbsp;')
        src, n = re.subn(r'(<([a-z]+) data-gen="%s"[^>]*>)[^<]*(</\2>)' % re.escape(k), lambda m: m.group(1) + wart + m.group(3), src)
        licz[k] = n
    for k, n in (minimum or {}).items():
        if licz.get(k, 0) < n:
            raise ValueError('za mało elementów data-gen="%s" (%d, minimum %d)' % (k, licz.get(k, 0), n))
    return src


def regula_bez_dzialalnosci():
    """Zdanie o wariancie bez działalności gospodarczej do zasad pod listami zabiegów (strona OC, GEN:zabiegi-reguly)."""
    return '%s: %s. %s' % (NAZWA_BEZ_DZIALALNOSCI, ZDANIE_CENY_BEZ_DZIALALNOSCI, ZDANIE_ZAKRESU_BEZ_DZIALALNOSCI)


def tekst_bez_dzialalnosci(klucz, html_=True):
    """Tekst wariantu z polską typografią: html_=True – HTML (escape + &nbsp;, ty.esc), False – tekst z U+00A0 (textContent, ty.tekst)."""
    s = TEKSTY_BEZ_DZIALALNOSCI[klucz]
    return ty.esc(s) if html_ else ty.tekst(s)


def kwota_bez_dzialalnosci(ochrona_prawna=False):
    """= OcSkladka.skladkaOc z dzialalnosc: 'nie' (stan 'kwota'): round2(składka wariantu + ochrona prawna jak w OC gabinetu)."""
    b = Decimal(BEZ_DZIALALNOSCI['skladka'])
    if ochrona_prawna:
        b += Decimal(T[BEZ_DZIALALNOSCI['ochrona_prawna']]['skladka'])
    return b.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def kategoria(rodzaje):
    """Reguła D45 = OcSkladka.kategoria bez zabiegów (snippets/oc-skladka.js; zabieg z innej listy – D50 – liczy tylko JS); grupy z taryfa-oc-beauty.json (regula_kategorii)."""
    r = set(rodzaje)
    if not r:
        return None
    if r & ZAWSZE_PELNA or (r & LISTA1 and r & LISTA2):
        return 'pelny'
    return 'kosmetologiczny' if r & LISTA2 else 'kosmetyczny_fryzjerski'


def grupuj(n):
    s = str(n)
    out = ''
    while len(s) > 3:
        out = NB + s[-3:] + out
        s = s[:-3]
    return s + out


def zl(n):
    """Kwota całkowita: „400 zł”, „1 250 zł” (tabele taryfy, stawki)."""
    assert int(n) == n, n
    return grupuj(int(n)) + NB + 'zł'


def zl_gr(kwota):
    """Kwota z groszami: „987,50 zł”, „1 279,50 zł”, „1 250,00 zł”."""
    d = Decimal(str(kwota)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    calk, gr = divmod(int(d * 100), 100)
    return '%s,%02d%szł' % (grupuj(calk), gr, NB)


def suma_pelna(s):
    """Suma gwarancyjna wszędzie na portalu (kafelki, tabele, zdania): „200 000 zł” (Q9, decyzja zleceniodawcy z 22.12.2026: „pełna”)."""
    return zl(s)


def stawka(k, suma):
    return KAT[k]['skladka'][str(suma)]


def kwota(k, suma, osoby='1-5', ochrona_prawna=False):
    """= skladkaProgramu (CRM): stawka × (1 + dopłata) przy 6–8 osobach, + ochrona prawna, zaokrąglenie do grosza."""
    b = Decimal(stawka(k, suma))
    if osoby == '6-8':
        b = b * (1 + Decimal(str(T['doplata_6_8_osob'])))
    elif osoby != '1-5':
        raise ValueError(osoby)
    if ochrona_prawna:
        b += Decimal(T['ochrona_prawna']['skladka'])
    return b.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def doplata_proc():
    return '%d%%' % round(T['doplata_6_8_osob'] * 100)


def reguly_kategorii(zabiegi=True):
    """Zdanie z regułą kategorii; zabiegi=False – bez warunku o zabiegu z innej listy (strona OC: zasady pod listami i FAQ, gdzie ten
    warunek mówi stojąca obok ZASADA_JEDNEJ_LISTY)."""
    opis = OPIS_KATEGORII if zabiegi else OPIS_RODZAJOW
    czesci = ['%s – „%s”' % (opis[k['klucz']], k['nazwa']) for k in T['kategorie']]
    return 'Taryfę wyznaczają rodzaj działalności i lista zabiegów: ' + '; '.join(czesci) + '.'


def nota_taryfy():
    """Nota pod tabelą taryfy (tekst z encjami HTML) – legenda liczby osób; warunek stałości raz, w leadzie sekcji #taryfa i w nocie
    kalkulatora (SKLADKA_STALA; poprawka po weryfikacji Q6 – wcześniej trzy razy w jednej sekcji). Przy więcej niż 8 osobach – podstawa
    wyceny: ankieta ERGO Hestii (Q11, 22.12.2026)."""
    return ty.html('6–8&nbsp;osób wykonujących zabiegi – składka z&nbsp;taryfy wyższa o&nbsp;%s (klauzula ochrony prawnej +%d&nbsp;zł bez tej dopłaty). '
                   'Więcej niż 8&nbsp;osób – wycena indywidualna na podstawie ankiety ERGO&nbsp;Hestii.'
                   % (doplata_proc(), T['ochrona_prawna']['skladka']))


def teksty_crm(klucz):
    """Zdania CRM przytaczane dosłownie (teksty_crm → pozycje). W wymaganiu dokumentów CRM wstawia datę „najpóźniej {termin}”
    (dzień początku ochrony minus 12 miesięcy) – na stronach bez daty zostaje warunek z nawiasu CRM: „co najmniej 12 miesięcy
    przed początkiem ochrony” (rozstrzygnięcie K16)."""
    out = []
    for t in T['teksty_crm'][klucz]['pozycje']:
        t2 = re.sub(r'najpóźniej \{termin\} \((co najmniej 12 miesięcy przed początkiem ochrony)\)', r'\1', t)
        assert '{' not in t2, 'teksty_crm.%s: nieobsłużone pole w %r' % (klucz, t)
        out.append(t2)
    return out


def zdanie_z_innej_listy():
    """K12 (rozstrzygnięcie): z komunikatu CRM przy „Zabiegi z innej listy programu” tylko pierwsze zdanie, bez końcówki
    o ekranie CRM („— nową składkę widzisz niżej”): „Dopisanie zabiegów z innej listy zmienia rodzaj działalności i składkę
    według taryfy programu.”"""
    t = T['teksty_crm']['zabiegi_z_innej_listy']['tekst']
    z = t.split(' — ')[0].rstrip('.') + '.'
    assert z.startswith('Dopisanie zabiegów z innej listy') and '{' not in z, z
    return z


def nota_bez_dzialalnosci():
    """Q14: zdanie pod tabelami taryfy – lista nr 3 poza wariantem bez działalności (HTML)."""
    return tekst_bez_dzialalnosci('nota')


def tabela_bez_dzialalnosci(aria_label):
    """Q14: tabela wariantu bez działalności gospodarczej (jedna suma, jedna składka; bez groszy jak tabela gabinetu): suma, składka,
    składka z klauzulą ochrony prawnej (ta sama dopłata co w OC gabinetu), listy zabiegów. Nazwa wariantu (słowa Aneksu) w podpisie,
    łamana po ukośniku (<wbr>)."""
    e = lambda s: html.escape(s, quote=True)
    nb = lambda s: e(s).replace(NB, '&nbsp;')
    B, op = BEZ_DZIALALNOSCI, T[BEZ_DZIALALNOSCI['ochrona_prawna']]
    numery = ' i '.join(str(l['numer']) for l in LISTY_ZABIEGOW if l['lista'] in B['listy'])
    wiersze = [('Suma gwarancyjna', nb(suma_pelna(B['suma']))),
               ('Składka roczna', nb(zl(B['skladka']))),
               ('Z klauzulą ochrony prawnej (+%s)' % zl(op['skladka']), nb(zl(KWOTA_BEZ_DZIALALNOSCI_OP))),
               ('Zabiegi', ty.html(e('z list nr %s' % numery)))]
    return (['<div class="table-scroll tariff-bd" role="region" tabindex="0" aria-label="%s">' % e(aria_label),
             '<table>',
             '  <caption id="taryfa-bez-dzialalnosci">%s</caption>' % ty.esc(NAZWA_BEZ_DZIALALNOSCI).replace('/', '/<wbr>'),
             '  <tbody>']
            + ['    <tr><th scope="row">%s</th><td>%s</td></tr>' % (ty.html(nb(k)), v) for k, v in wiersze]
            + ['  </tbody>', '</table>', '</div>'])


def tabela_taryfy(aria_label):
    """Linie HTML: przewijana tabela taryfy gabinetu (bez groszy) i obok (od 75em; węższe okna – pod nią) tabela wariantu bez działalności
    gospodarczej (Q14, 3/3) w div.tariff-grid + nota (gabinet, potem lista nr 3 w wariancie). Sumy pełną kwotą („100 000 zł”, Q9).
    Jedna implementacja dla obu stron (makieta-v3.html gen:taryfa w „Pełna taryfa OC”, oc-beauty.html GEN:taryfa)."""
    e = lambda s: html.escape(s, quote=True)
    nb = lambda s: e(s).replace(NB, '&nbsp;')
    out = ['<div class="tariff-grid">',
           '<div class="table-scroll" role="region" tabindex="0" aria-label="%s">' % e(aria_label),
           '<table>',
           '  <caption>%s</caption>' % ty.html('Składka roczna według taryfy programu OC z ERGO Hestią – do 5 osób wykonujących zabiegi'),
           '  <thead><tr><th scope="col">Taryfa (zakres na certyfikacie)</th>'
           + ''.join('<th scope="col">%s</th>' % nb(suma_pelna(s)) for s in T['sumy']) + '</tr></thead>',
           '  <tbody>']
    for k in T['kategorie']:
        out.append('    <tr><th scope="row">%s<small>%s</small></th>%s</tr>'
                   % (ty.html(e(k['nazwa'])), ty.html(e(OPIS_KATEGORII[k['klucz']])),
                      ''.join('<td>%s</td>' % nb(zl(k['skladka'][str(s)])) for s in T['sumy'])))
    out += ['  </tbody>', '</table>', '</div>']
    out += tabela_bez_dzialalnosci('%s – bez działalności gospodarczej' % aria_label)
    out += ['</div>', '<p class="tariff-note">%s %s</p>' % (nota_taryfy(), nota_bez_dzialalnosci())]
    return out


def kontrola():
    """Błędy: opis reguły (WARUNEK) ≠ kategoria() albo ≠ fixture; stawki niecałkowite."""
    e = []
    for n in range(1, len(RODZAJE) + 1):
        for comb in itertools.combinations(RODZAJE, n):
            r = set(comb)
            k = kategoria(r)
            pasuje = [kk for kk, w in WARUNEK.items() if w(r)]
            if pasuje != [k]:
                e.append('rodzaje %s: kategoria %s, opis słowami pasuje do %s' % (sorted(r), k, pasuje))
    if FIXTURE.is_file():
        F = json.loads(FIXTURE.read_text(encoding='utf-8'))
        for x in F['kombinacje_rodzajow']:
            if kategoria(x['rodzaje']) != x['kategoria']:
                e.append('fixture %s: %s ≠ %s' % (x['rodzaje'], kategoria(x['rodzaje']), x['kategoria']))
        for x in F['kwoty_taryfy']:
            if kwota(x['kategoria'], x['suma'], x['osoby'], x['ochrona_prawna']) != Decimal(str(x['kwota'])).quantize(Decimal('0.01')):
                e.append('fixture kwota %s' % x)
    for k in T['kategorie']:
        if set(k['skladka']) != {str(s) for s in T['sumy']} or any(int(v) != v for v in k['skladka'].values()):
            e.append('kategoria %s: stawki ≠ sumy albo niecałkowite' % k['klucz'])
    if set(OPIS_KATEGORII) != set(KAT):
        e.append('OPIS_KATEGORII ≠ kategorie taryfy')
    # D50: warunek o zabiegu z innej listy tylko przy taryfie pełnej i dokładnie raz
    if [k for k, v in OPIS_KATEGORII.items() if 'co najmniej jeden zabieg, którego nie ma na liście' in v] != ['pelny'] \
            or reguly_kategorii().count(PELNA_Z_ZABIEGU) != 1 or PELNA_Z_ZABIEGU in reguly_kategorii(zabiegi=False):
        e.append('OPIS_KATEGORII: warunek „co najmniej jeden zabieg, którego nie ma na liście…” (D50) – tylko przy taryfie pełnej, raz')
    grupy = REGULA['lista_1'] + REGULA['lista_2'] + REGULA['zawsze_pelna']
    if sorted(grupy) != sorted(RODZAJE):
        e.append('regula_kategorii: rodzaj działalności poza grupami albo w kilku grupach (%s)' % sorted(grupy))
    # D47: listy zabiegów → grupy rodzajów; zasada jednej listy: zabieg tylko z innej listy – taryfa pełna (D50; D45: każde połączenie
    # co najmniej dwóch list)
    if [(l['lista'], l['numer']) for l in LISTY_ZABIEGOW][:2] != [('lista-1', 1), ('lista-2', 2)]:
        e.append('regula_kategorii.listy: pierwsze dwie listy ≠ lista nr 1 i lista nr 2 (%s)' % LISTY_ZABIEGOW)
    for l in LISTY_ZABIEGOW:
        if l['grupa'] not in ('lista_1', 'lista_2', 'zawsze_pelna'):
            e.append('regula_kategorii.listy: %s → nieznana grupa %s' % (l['lista'], l['grupa']))
    g1, g2 = (REGULA[l['grupa']] for l in LISTY_ZABIEGOW[:2])
    if kategoria(g1) == kategoria(g2) or kategoria(g1 + g2) != 'pelny':
        e.append('zasada jednej listy: listy nr 1 i 2 muszą mieć różne taryfy, a razem – pełną (D45)')
    for i, la in enumerate(LISTY_ZABIEGOW):
        for lb in LISTY_ZABIEGOW[i + 1:]:
            if kategoria(REGULA[la['grupa']] + REGULA[lb['grupa']]) != 'pelny':
                e.append('zasada jednej listy: rodzaje z list %s i %s razem – taryfa ≠ pełna (D45)' % (la['lista'], lb['lista']))
    if 'choć jeden zabieg jest tylko na innej liście' not in ZASADA_JEDNEJ_LISTY or re.search(r'\bobu\b|nr \d', ZASADA_JEDNEJ_LISTY):
        e.append('ZASADA_JEDNEJ_LISTY: bez „choć jeden zabieg jest tylko na innej liście” (D50) albo tylko o dwóch listach (trzy listy – Q1)')
    if '„%s”' % NAZWA_RODZAJU[ZAWSZE_PELNA_LISTA_3] not in ZDANIE_LISTA_3_PELNA or 'wymaga' in ZDANIE_LISTA_3_PELNA:
        e.append('ZDANIE_LISTA_3_PELNA: nazwa rodzaju z listy nr 3 ≠ taryfa albo rodzaj podany jako warunek („wymaga”)')
    if '  ' in ZASADA_JEDNEJ_LISTY or NB in ZASADA_JEDNEJ_LISTY:
        e.append('ZASADA_JEDNEJ_LISTY: podwójna albo twarda spacja (typografię dodaje typografia.py)')
    e += kontrola_bez_dzialalnosci()
    e += kontrola_stalej_skladki()
    e += kontrola_limitu_op()
    e += kontrola_osob_i_ankiety()
    return e


def kontrola_osob_i_ankiety():
    """Q10 i Q11 (22.12.2026) – pytanie o osoby 1:1 z CRM, dopisek i powód mówią o osobach wykonujących zabiegi; każda wycena indywidualna
    na podstawie ankiety: próg osób w powodzie = próg w nocie, noty z podstawą „na podstawie ankiety”; typografia – tylko odstępy."""
    from oc_frazy import sprawdz   # noqa: E402
    e = []
    if T['pytania']['osoby'] != 'Ile osób wykonuje zabiegi w gabinecie (łącznie z Tobą)?' or OSOBY_PODPOWIEDZ != 'Nie licz recepcji ani osób sprzątających.':
        e.append('pytania.osoby ≠ APK z CRM albo osoby_podpowiedz ≠ decyzja Q10 (bez recepcji i osób sprzątających)')
    powody = T['powody_wyceny_indywidualnej']
    if powody['osoby'] != 'zabiegi wykonuje więcej niż 8 osób' or 'zatrudnia' in json.dumps(powody, ensure_ascii=False):
        e.append('powody_wyceny_indywidualnej.osoby: liczą się osoby wykonujące zabiegi, nie zatrudnione (Q10)')
    if set(NOTY_ANKIETY) != set(powody) or powody['osoby'] not in NOTY_ANKIETY['osoby']:
        e.append('NOTY_ANKIETY: inne powody niż powody_wyceny_indywidualnej albo inny próg osób')
    for n, s in [('OSOBY_PODPOWIEDZ', OSOBY_PODPOWIEDZ), ('NOTA_ANKIETY_LINK', NOTA_ANKIETY_LINK)] + [('NOTY_ANKIETY.' + k, v) for k, v in NOTY_ANKIETY.items()]:
        t = ty.tekst(s)
        if NB in s or '  ' in s or ty.porownaj(t) != s or ty.tekst(t) != t or sprawdz(s):
            e.append('%s: podwójna albo twarda spacja, zakazana fraza albo typografia.py zmienia coś poza odstępami' % n)
        if n.startswith('NOTY_ANKIETY.') and 'ERGO Hestia na podstawie ankiety.' not in s:
            e.append('%s: bez podstawy wyceny – ankiety ERGO Hestii (Q11)' % n)
    if not SKLADKA_STALA.endswith('ustala ją indywidualnie ERGO Hestia na podstawie ankiety.') or 'na podstawie ankiety' in SKLADKA_STALA_BEZ_DZIALALNOSCI:
        e.append('SKLADKA_STALA: koniec zdania bez „na podstawie ankiety” (Q11) albo dopisek także w zdaniu wariantu, które mówi już o zabiegach z ankiety')
    if 'na podstawie ankiety ERGO&nbsp;Hestii' not in nota_taryfy():
        e.append('nota_taryfy: więcej niż 8 osób bez podstawy wyceny (Q11)')
    return e


def kontrola_limitu_op():
    """Q8 – limit ochrony prawnej: dane taryfy = decyzja zleceniodawcy z 22.12.2026 (zapisana tu wprost), zdanie „do …” bez słów, na co jest
    limit (zdarzenie, sprawa, rok – źródła tego nie podają), bez obietnicy poza granicami klauzuli; typografia – tylko odstępy."""
    e = []
    if T['ochrona_prawna']['limit'] != 100000 or '22.12.2026' not in T['ochrona_prawna']['limit_zrodlo'] or 'Q8' not in T['ochrona_prawna']['limit_zrodlo']:
        e.append('ochrona_prawna.limit = %r albo limit_zrodlo bez decyzji z 22.12.2026 (00, Q8: „q8: 100.000 zł”)' % T['ochrona_prawna']['limit'])
    for n, s in (('LIMIT_OP', LIMIT_OP), ('ZDANIE_LIMITU_OP', ZDANIE_LIMITU_OP)):
        t = ty.tekst(s)
        if NB in s or '  ' in s or ty.porownaj(t) != s or ty.tekst(t) != t:
            e.append('%s: podwójna albo twarda spacja, typografia.py zmienia coś poza odstępami' % n)
        if re.search(r'roczn|rok|zdarzeni|spraw[ęay]\b|okres', s, re.I):
            e.append('%s: słowo o tym, na co jest limit – źródła tego nie podają (Q8)' % n)
    if 'w granicach klauzuli – do ' + LIMIT_OP not in ZDANIE_LIMITU_OP or tekst_data_gen('op-limit') != zl(T['ochrona_prawna']['limit']):
        e.append('ZDANIE_LIMITU_OP / data-gen op-limit ≠ „w granicach klauzuli – do %s”' % LIMIT_OP)
    return e


def kontrola_stalej_skladki():
    """Q6 – brzmienie warunku stałości składki OC (decyzja zleceniodawcy z 21.12.2026 i istniejąca reguła o więcej niż 8 osobach): warunek
    o ankiecie w każdej wersji, próg osób = taryfa, nazwa ankiety jak hasło słownika, wycena indywidualna przy ankiecie także w wariancie
    bez działalności; bez kwot, słów o niepewności i zakazanych fraz; typografia – tylko odstępy."""
    from oc_frazy import sprawdz   # noqa: E402
    e = []
    slownik = {h['id']: h for h in json.loads((SN / 'slownik.json').read_text(encoding='utf-8'))['hasla']}
    ank = slownik.get('ankieta-indywidualnej-oceny-ryzyka', {})
    if ank.get('termin') != 'Ankieta indywidualnej oceny ryzyka' or 'ankiety indywidualnej oceny ryzyka' not in ank.get('alias', []) \
            or any('nie wymaga ankiety indywidualnej oceny ryzyka' not in w for w in (WARUNEK_STALOSCI, WARUNEK_STALOSCI_BEZ_DZIALALNOSCI)):
        e.append('WARUNEK_STALOSCI: nazwa ankiety ≠ hasło słownika „Ankieta indywidualnej oceny ryzyka”')
    prog = re.search(r'więcej niż (\d+) osób', T['powody_wyceny_indywidualnej']['osoby'])   # próg liczby osób z taryfy
    if not prog or 'do %s osób' % prog.group(1) not in WARUNEK_STALOSCI:
        e.append('WARUNEK_STALOSCI: bez progu osób z taryfy (powody_wyceny_indywidualnej.osoby) – przy większej liczbie osób składka nie jest stała')
    if BEZ_DZIALALNOSCI['osoby'] != 1 or 'osób' in SKLADKA_STALA_BEZ_DZIALALNOSCI or 'wariancie bez działalności' not in SKLADKA_STALA_BEZ_DZIALALNOSCI:
        e.append('SKLADKA_STALA_BEZ_DZIALALNOSCI: wariant dotyczy jednej osoby – zdanie o wariancie, bez liczby osób')
    for n, s in (('SKLADKA_STALA', SKLADKA_STALA), ('SKLADKA_STALA_BEZ_DZIALALNOSCI', SKLADKA_STALA_BEZ_DZIALALNOSCI)):
        if 'ustala ją indywidualnie ERGO Hestia' not in s:
            e.append('%s: bez informacji, kto ustala składkę przy ankiecie' % n)
    if BEZ_DZIALALNOSCI['ankieta'] != 'indywidualna':
        e.append('SKLADKA_STALA: wariant bez działalności z kwotą przy ankiecie (taryfa → bez_dzialalnosci.ankieta)')
    if not SKLADKA_STALA.startswith(SKLADKA_STALA_KROTKO[:-1]) or SKLADKA_OC_STALA != SKLADKA_STALA.replace('Składka', 'Składka OC', 1):
        e.append('SKLADKA_STALA / SKLADKA_OC_STALA: inne brzmienie niż wersja krótka')
    for k, s in list(TEKSTY_STALEJ_SKLADKI.items()) + [('SKLADKA_OC_STALA', SKLADKA_OC_STALA)]:
        t = ty.tekst(s)
        if (WARUNEK_STALOSCI_BEZ_DZIALALNOSCI if k == 'oc-stala-bez-dz' else WARUNEK_STALOSCI) not in s or NB in s or '  ' in s \
                or ty.porownaj(t) != s or ty.tekst(t) != t:
            e.append('%s: bez warunku o ankiecie albo typografia.py zmienia coś poza odstępami' % k)
        if re.search(r'\d[\d ,]*zł', s) or sprawdz(s) or re.search(r'około|zwykle|może się zmienić|ostateczn', s, re.I):
            e.append('%s: kwota, zakazana fraza OC albo słowo o niepewności kwoty' % k)
    return e


def kontrola_bez_dzialalnosci():
    """Q14 – wariant bez działalności gospodarczej: dane taryfy = decyzja zleceniodawcy z 21.12.2026 (zapisana tu wprost), nazwa słowami
    Aneksu nr 5 pkt 3, zdania z kwotami z taryfy, typografia (zwykłe spacje w stałych; typografia.py zmienia tylko odstępy), formy
    neutralne, bez zakazanych fraz OC i słów o niepewności kwoty."""
    e = []
    B = BEZ_DZIALALNOSCI
    oczek = {'klucz': 'bez_dzialalnosci', 'skladka': 350, 'suma': 50000, 'osoby': 1, 'doplata_6_8_osob': False,
             'listy': ['lista-1', 'lista-2'], 'listy_nieobjete': ['lista-3'], 'ankieta': 'indywidualna', 'ochrona_prawna': 'ochrona_prawna',
             'w_crm': False}
    for k, v in oczek.items():
        if B.get(k) != v:
            e.append('bez_dzialalnosci.%s = %r, decyzja z 21.12.2026 (00, Q14): %r' % (k, B.get(k), v))
    op = T.get(B.get('ochrona_prawna'), {})
    if (op.get('skladka'), op.get('limit')) != (92, 100000):
        e.append('bez_dzialalnosci: ochrona prawna ≠ ochrona prawna OC gabinetu (92 zł, limit 100 000 zł)')
    wszystkie = [l['lista'] for l in LISTY_ZABIEGOW]
    if sorted(B['listy'] + B['listy_nieobjete']) != sorted(wszystkie) or set(B['listy']) & set(B['listy_nieobjete']):
        e.append('bez_dzialalnosci: listy + listy_nieobjete ≠ regula_kategorii.listy (każda lista dokładnie raz)')
    if B['suma'] in T['sumy'] or any(k['klucz'] == B['klucz'] for k in T['kategorie']):
        e.append('bez_dzialalnosci: suma albo klucz w taryfie gabinetu (sumy, kategorie) – wariant ma być osobno')
    if (kwota_bez_dzialalnosci(), kwota_bez_dzialalnosci(True)) != (Decimal('350.00'), Decimal('442.00')):
        e.append('kwota_bez_dzialalnosci: %s / %s, decyzja: 350,00 / 442,00 zł' % (kwota_bez_dzialalnosci(), kwota_bez_dzialalnosci(True)))
    aneks = json.loads((SN / 'aneks-5-wa50-003353-24-a.json').read_text(encoding='utf-8'))
    pkt3 = next(p['tekst'] for p in aneks['punkty'] if p['nr'] == 3)
    if DLA_KOGO_BEZ_DZIALALNOSCI not in pkt3 or NAZWA_BEZ_DZIALALNOSCI != 'Wariant ubezpieczenia ' + DLA_KOGO_BEZ_DZIALALNOSCI \
            or NAZWA_BEZ_DZIALALNOSCI[0].lower() + NAZWA_BEZ_DZIALALNOSCI[1:] not in pkt3:
        e.append('NAZWA_BEZ_DZIALALNOSCI / DLA_KOGO_BEZ_DZIALALNOSCI: nie słowami Aneksu nr 5 pkt 3 (%r)' % pkt3)
    if ZDANIE_CENY_BEZ_DZIALALNOSCI != '350 zł rocznie, suma gwarancyjna 50 000 zł':
        e.append('ZDANIE_CENY_BEZ_DZIALALNOSCI: %r ≠ decyzja „350 zł rocznie, suma gwarancyjna 50 000 zł”' % ZDANIE_CENY_BEZ_DZIALALNOSCI)
    if '+92 zł' not in ZDANIE_OCHRONY_BEZ_DZIALALNOSCI or 'razem 442 zł' not in ZDANIE_OCHRONY_BEZ_DZIALALNOSCI:
        e.append('ZDANIE_OCHRONY_BEZ_DZIALALNOSCI: bez „+92 zł” albo „razem 442 zł”')
    if not all(x in ZDANIE_ZAKRESU_BEZ_DZIALALNOSCI for x in ('list nr 1 i 2', 'listy nr 3', 'nie są objęte', 'a–h', 'indywidualnie')):
        e.append('ZDANIE_ZAKRESU_BEZ_DZIALALNOSCI: bez list nr 1 i 2, listy nr 3 (nieobjętej) albo pozycji a–h (wycena indywidualna)')
    if [k for k, _ in ODPOWIEDZI_DZIALALNOSC] != ['tak', 'nie'] or PYTANIE_DZIALALNOSC != 'Prowadzisz działalność gospodarczą?':
        e.append('PYTANIE_DZIALALNOSC / ODPOWIEDZI_DZIALALNOSC ≠ decyzja (pierwsze pytanie, Tak / Nie – wartości tak / nie jak w OcSkladka)')
    # poprawki po weryfikacji: stan startowy dotyczy pierwszego pytania (nie rodzaju działalności), kafelek przy „Nie” nie wskazuje „Tak”,
    # obietnica APK tylko przy OC gabinetu
    if any('prowadzisz działalność gospodarczą' not in s or 'rodzaj' in s for s in (BRAK_DZIALALNOSC, CTA_BRAK_DZIALALNOSC)) \
            or '„Tak”' not in POLE_BRAK_DZIALALNOSC or '„Nie”' not in POLE_BRAK_DZIALALNOSC:
        e.append('BRAK_DZIALALNOSC / CTA_BRAK_DZIALALNOSC / POLE_BRAK_DZIALALNOSC: nie dotyczą pierwszego pytania (Tak / Nie)')
    if 'Tak' in PROFIL_BEZ_DZIALALNOSCI or '„Nie”' not in PROFIL_BEZ_DZIALALNOSCI:
        e.append('PROFIL_BEZ_DZIALALNOSCI: wskazuje odpowiedź „Tak” albo nie mówi o odpowiedzi „Nie” (inny zawód bez działalności – 00, Q14)')
    if 'APK' not in ZAKUP_GABINET or 'gabinetu' not in ZAKUP_GABINET or re.search(r'APK|link|e-mail', ZAKUP_BEZ_DZIALALNOSCI) \
            or 'bez działalności gospodarczej' not in ZAKUP_BEZ_DZIALALNOSCI:
        e.append('ZAKUP_GABINET / ZAKUP_BEZ_DZIALALNOSCI: link do APK nie tylko przy OC gabinetu (CRM wariantu nie zna – 00, Q14 (7))')
    from oc_frazy import sprawdz   # noqa: E402 – zakazane frazy OC (plan 6.8, K7)
    for k, s in TEKSTY_BEZ_DZIALALNOSCI.items():
        if '  ' in s or NB in s or s != s.strip():
            e.append('TEKSTY_BEZ_DZIALALNOSCI[%s]: podwójna albo twarda spacja (typografię dodaje typografia.py)' % k)
        t = ty.tekst(s)
        if ty.porownaj(t) != s or ty.tekst(t) != t:
            e.append('TEKSTY_BEZ_DZIALALNOSCI[%s]: typografia.py zmienia coś poza odstępami albo nie jest idempotentna' % k)
        if re.search(r'(?<!\w)[aiouwzAIOUWZ] ', t) or re.search(r'\d (zł|tys)|\bnr \d| –', t):
            e.append('TEKSTY_BEZ_DZIALALNOSCI[%s]: po typografii zostaje zwykła spacja po jednoliterowym wyrazie, „nr”, przed „zł” albo „–”' % k)
        # formy neutralne („Ty”) – bez form rodzajowych (zrobiłaś/zrobiłeś, prowadząca(-y), -a/-y w nawiasie)
        if re.search(r'\w(?:łaś|łeś|łabyś|łbyś)\b|\(-?[aeyi]\)|\w+a\(y\)', s):
            e.append('TEKSTY_BEZ_DZIALALNOSCI[%s]: forma rodzajowa zamiast neutralnej' % k)
        if sprawdz(s) or re.search(r'około|ok\. \d|najczęściej|rekomend|polec', s, re.I):
            e.append('TEKSTY_BEZ_DZIALALNOSCI[%s]: zakazana fraza OC / słowo o niepewności kwoty / rekomendacja' % k)
    return e


if __name__ == '__main__':
    b = kontrola()
    print('\n'.join('BŁĄD: ' + x for x in b) or 'OK – opis reguły = kategoria() (D45) = fixture (63 połączenia rodzajów); wariant bez działalności (Q14) i warunek stałości składki (Q6) = decyzje z 21.12.2026; limit ochrony prawnej (Q8) = decyzja z 22.12.2026')
    print(reguly_kategorii())
    print('\n'.join(tabela_taryfy('Taryfa OC')))
    sys.exit(1 if b else 0)
