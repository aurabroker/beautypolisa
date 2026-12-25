#!/usr/bin/env python3
"""Spójność treści OC beauty po Aneksie nr 5 w snippets/ i w dokumentach koncepcji (plan „OC beauty po Aneksie nr 5”,
6.7–6.8, z poprawkami z krytyki K7, K10, K12, K14, K16, K17; decyzje D43 i D45 w 00).

Nic nie zapisuje. Kod wyjścia: 0 – brak trafień i niezgodności, 1 – są, 2 – błąd wejścia (brak pliku, zły JSON).

A. Teksty OC publikowane albo przekazywane dalej (snippets/): faq-oc-beauty.json, schema-faq-oc-beauty.json,
   schema-produkt-oc-beauty.json, taryfa-oc-beauty.json, zabiegi-oc-beauty.json, klauzula-ochrona-prawna.json, oc-skladka.js,
   lead-schema.ts, llms.txt, hasła OC w slownik.json (kategoria „oc” albo treść o OC) – wszystkie frazy z oc_frazy.FRAZY
   (plan 6.8 + K7). Pomijane: pola $comment i do_potwierdzenia (nie trafiają na stronę), dawne_nazwy i dawne_slugi,
   archiwum wycofanych (zabiegi-oc-beauty-wycofane.json) i archiwum propozycji wersji 1 (zabiegi-oc-beauty-propozycje.json).
B. Pozostałe pliki snippets/ (SQL, schema-home.json, dokumenty-produktowe.json, slownik.json – wszystkie hasła) i dokumenty
   koncepcji 00, 02, 04, 05, 06, 10, 11, 12, 13/README, 13/00-braki-i-decyzje, 13/dokumenty-produktowe, 14 (bez historycznych
   01, 03, 07, 09 i bez makiety v2): frazy OC (grupy ryzyka, grupy 1–4, 117 zabiegów, dawne brzmienia ankiety, „zespół od 9”…).
   Słowa ogólne („do potwierdzenia”, „rekomendacji”, „polecania”, „przykładowa”) bywają tu poprawne poza OC (K7) – sprawdzane są
   tylko połączenia ze składką/kwotą/wariantem („składka orientacyjna”, „szacunkowa kwota”, „najczęściej wybierany”,
   „polecany wariant”…; „przykładowe kwoty” w dokumentach to opis makiety – to słowo tylko w punkcie A), tylko we fragmentach
   o OC (KONTEKST_OC) i poza cudzysłowem („…”, "…", `…` – wzmianka o zakazanym słowie to nie jego użycie).
   Wyjątki – stan sprzed Aneksu nr 5 opisany jawnie jako dawny:
     (1) fragment (wiersz tekstu albo ciąg linii komentarza SQL/TS) z odwołaniem do D43 i słowem o dawnym stanie
         (zastąp…, sprzed, dawn…, wycofan…, historyczn…);
     (2) sekcja z linią <!-- oc-spojnosc: historyczne --> pod nagłówkiem – do następnego nagłówka tego samego albo wyższego
         poziomu (przed pierwszym nagłówkiem – cały plik).
   Trafienia w wyjątkach nie są błędami; -v wypisuje je wszystkie.
C. Dane i liczby (źródło: zabiegi-oc-beauty.json, taryfa-oc-beauty.json):
   llms.txt – nazwy list i liczby pozycji (49 / 63 / 41 / 8; lista nr 3 – podologia, Q1 z 18.11.2026), liczba zabiegów na obu
   listach nr 1 i 2, stawki każdej taryfy, opis reguły kategorii (oc_taryfa.OPIS_KATEGORII), +92 zł, 25%, zabieg z listy nr 3
   → „Gabinet podologiczny”, „Dla kogo” według decyzji zleceniodawcy z 14.11.2026
   i uwag z 16.11.2026 – trycholog, masażysta (DLA_KOGO; to samo w tabeli person w 05); schema-faq-oc-beauty.json = FAQ z faq-oc-beauty.json
   (gen_oc_beauty.schema_faq_text) i liczby pozycji;
   schema-produkt-oc-beauty.json – lowPrice / highPrice / offerCount z taryfy; slownik.json – hasła rodzaj-dzialalnosci
   (dawne_id grupa-ryzyka) i lista-zabiegow-programu (liczby), brak hasła grupa-ryzyka i kotwic #grupa-N; lead-schema.ts –
   enumy = klucze CRM z taryfy, sumy, powody wyceny indywidualnej, pola opcjonalne przy wycenie indywidualnej (K10);
   schema.sql i strefa-klienta.sql – klucze w CHECK i wartości domyślne = taryfa, opis migracji (K17); wariant bez działalności
   gospodarczej (00, Q14, taryfa → bez_dzialalnosci): lead-schema.ts – WariantOc, SUMA_BEZ_DZIALALNOSCI, sumy OcCalcInput = sumy taryfy
   + suma wariantu, reguły wariantu i lead do CRM bez rodzajów i osób (notatka_dla_doradcy), schema.sql – cena i suma wariantu
   w pricing_oc_params = taryfa, strefa-klienta.sql – oc_wariant, suma 50000 w CHECK, client_policies_oc_wariant; dokument 02 – bloki
   kodu z lead-schema.ts i schema.sql identyczne z plikami; 00 – decyzja D43 (z oznaczeniem zmiany przez D45), decyzja D45
   (reguła kategorii, odstępstwo od kategoriaZRodzajow w CRM) i pytania Q1–Q15 (Q3 rozstrzygnięte; Q1 i Q4 – 18.11.2026; Q5 – 21.12.2026:
   Aneks nr 5 – wyciąg, nazwa_crm, WYJATKI_ANEKS; Q14 – wariant bez działalności gospodarczej, rozstrzygnięte 21.12.2026 – część I; Q15 – potoczne nazwy
   zabiegów w wyszukiwarce, bez synonimów do odpowiedzi); teksty publikowane
   (llms.txt, schema-faq-oc-beauty.json, slownik.json, makieta-v3, oc-beauty, slownik.html, design-preview) – bez opisów
   reguły kategorii sprzed D45 (STARE_OPISY_D45), a każda para „rodzaj z listy nr 1 + rodzaj z listy nr 2” (kosmetyczny, fryzjerski,
   masaż × kosmetologiczny, tatuaż; „z”, „razem z”, „i”, „oraz”, „+”, w dowolnej kolejności) zawsze z taryfą z oc_taryfa.kategoria() –
   w tekstach publikowanych i w dokumentach 00–14, 13/*, do-crm/* (bez zdań o CRM, odstępstwie i stanie sprzed D45; sprawdz_d45()).
D. Cytaty z CRM: zdanie o zabiegach z innej listy (K12) – tylko pierwsze zdanie CRM (oc_taryfa.zdanie_z_innej_listy()), bez
   końcówki o ekranie CRM. D50 (22.12.2026): na stronach makiet, w tekstach publikowanych i w dokumentach żadnego zdania, że wybór zabiegu
   nie wpływa na składkę, bez warunku w tym samym zdaniu (zabieg z listy zaznaczonego rodzaju, zabiegi na jednej liście); w dokumentach
   także opis stanu sprzed D50 albo CRM; na stronach składka i taryfa „od rodzaju działalności” zawsze z listą zabiegów
   (twierdzenia_bez_wplywu, test mutacyjny MUTACJE_WPLYWU). Wymagania dokumentów przy zabiegach z ankiety (K16) – bez skrótu „dyplom kosmetologa oraz
   certyfikaty szkoleń” i bez pola {termin}; opis ochrony prawnej (Q8) – „Koszty obrony prawnej, np. w sporze z klientem,
   do 100 000 zł.”.
F. Zasada jednej listy (D47, decyzja zleceniodawcy 18.11.2026): zdanie oc_taryfa.ZASADA_JEDNEJ_LISTY dosłownie (bez twardych spacji
   i encji) w opisie pola rodzajów kalkulatora (p#rodzaje-zasada, fieldset aria-describedby) i w FAQ „Jak sprawdzić, czy mój zabieg
   jest na liście programu?” (makieta-v3), w zasadach pod listami i w FAQ strony OC (oc-beauty), w schema-faq-oc-beauty.json,
   w haśle słownika „Rodzaj działalności” (slownik.json i slownik.html, z przykładem trychologa) i w llms.txt; każdy fragment zasady
   w tekstach publikowanych i w dokumentach jest częścią pełnego zdania (bez parafraz – test mutacyjny MUTACJE_ZASADY), bez dawnych
   brzmień (DAWNE_ZASADY – dla dwóch list, sprzed Q1, i „Rodzaje z kilku list…”, sprzed D50); lead „Dla kogo”
   bez „kolejne rodzaje możesz dodać samodzielnie”; 00 – D47 i Q2 rozstrzygnięte.
H. Pusty wzór ankiety ERGO Hestii tylko po zalogowaniu (00, Q5 c – decyzja zleceniodawcy 21.12.2026: każde konto Strefy Klienta –
   poprawka po weryfikacji 21.12.2026): plik ankiety linkują wyłącznie karty „Wzory dokumentów” w widokach Strefy (KARTY_WZORU):
   strefa/panel.html #wzory (pulpit właściciela) i #wzory-prac (pulpit pracownika), strefa/dam-prace.html #wzory-pracodawcy (pulpit
   pracodawcy, data-ctx="employer") i #wzory-szukam („Twoje ogłoszenie”, data-ctx="seeker"), strefa/szkolenia.html #wzory-org (widok
   organizatora, data-role-view="organizer") – każda w widoku strefy (nie w widoku publicznym), z download, plik istnieje i = ścieżka
   wpisu ankiety w dokumenty-produktowe.json (dostep „strefa-klienta”); żadna inna strona makiet design/v3/**/*.html (także
   strefa/logowanie.html i publiczne widoki dam-prace.html i szkolenia.html) ani tekst publikowany ze snippets/ (llms.txt, robots.txt,
   schema-*.json, slownik.json, faq-oc-beauty.json, legal-*.json) nie linkuje pliku ankiety: atrybut z adresem *ankiet*.pdf (href,
   src, action, data-*), nazwa pliku ankiety-oceny-ryzyka albo publiczny adres ankiety w CRM; przy pozycjach a–h zdanie
   oc_taryfa.ZDANIE_WZOR_ANKIETY z odnośnikiem do logowania – makieta-v3 (#ankieta-wzor w #ankieta-pozycje) i oc-beauty (#ankieta-wzor
   w sekcji #ankieta); test mutacyjny MUTACJE_WZORU. W dokumentach (01, 03, 00–14, 13/*, do-crm/*) propozycja publicznego miejsca
   dla pliku ankiety („/dokumenty”, gating, „swobodnie”) tylko z odnośnikiem do rozstrzygnięcia Q5 c (03, pyt. 11).
I. Wariant bez działalności gospodarczej (00, Q14 rozstrzygnięte 21.12.2026, D48; stałe – taryfa-oc-beauty.json → bez_dzialalnosci,
   teksty – oc_taryfa.py): oc_taryfa.kontrola_bez_dzialalnosci(); twierdzenia „od N zł” o OC (ceny_oc) na wszystkich stronach makiet
   design/v3/**/*.html (widoczny tekst w segmentach – elementy blokowe i „;”), w llms.txt, słowniku, schema-faq i schema-produkt:
   „od 400 zł” (najniższa stawka gabinetu) tylko w segmencie o gabinecie, w segmencie o OC tylko „od 350 zł” (OC ogólnie – wariant)
   albo „od 400 zł” przy gabinecie; elementy data-gen (oc_taryfa.DATA_GEN) na stronie głównej i OC = taryfa (z minimalną liczbą);
   tabela wariantu (div.tariff-bd: nazwa, suma, składka, składka z ochroną prawną) na makieta-v3, oc-beauty i design-preview; hero strony OC
   z „dla kosmetyczek/kosmetologów nieprowadzących działalności gospodarczej” (oc_taryfa.DLA_KOGO_BEZ_DZIALALNOSCI); pytanie FAQ
   o wariant i zdanie w zasadach pod listami na stronie OC, JSON-LD Service lowPrice = 350; llms.txt (cena, razem 442 zł, pierwsze
   pytanie, nazwa, najniższa składka OC), FAQPage, opis schema-produkt, hasła słownika „Suma gwarancyjna” i „Składka”; Strefa –
   opis polisy wariantu w strefa/panel.html (zakres = nazwa wariantu, suma, składka); 00 – Q14 „Rozstrzygnięte 21.12.2026” z cytatami
   decyzji (CYTATY_Q14), wariantem roboczym, D48 i otwartymi (1), (6), (7) i „inny zawód”, D48 w tabeli decyzji (kwoty z taryfy, nazwa,
   pytanie, lista dokumentów), Q5, D43, nagłówek i wstęp do Q1–Q15 bez „czeka na taryfę”; test mutacyjny MUTACJE_BEZ_DZIALALNOSCI
   (17 mutacji: „od 400 zł” o OC ogólnie w menu i w hero, „od 360 zł” przy OC, data-gen, tabela wariantu, hero bez „dla kogo”, JSON-LD, FAQ, llms.txt,
   schema-faq, słownik, Strefa, 00 – Q14, cytat, D48, nagłówek). W dokumentach (00–14, 13/*, 10, DESIGN.md, README makiet) „od 400 zł”
   tylko przy OC gabinetu albo w opisie stanu sprzed 21.12.2026 („wcześniej”, „dawn…”, „do 21.12.2026”, „sprzed”).
   Q14 (8) – decyzja zleceniodawcy z 21.12.2026 „zostaje 400”: hero strony głównej mówi do salonów i pokazuje wyłącznie OC gabinetu –
   lead „OC gabinetu … od 400 zł rocznie.” i liczby (data-gen oc-gabinet-od, oc-sumy-gabinet, etykiety „… gabinetu”) z taryfy, bez
   najniższej składki OC (350 zł, data-gen oc-od, oc-od-kwota, bd-*); menu, kafel, przełącznik kalkulatora i strona OC – bez zmian.
   Poprawki po weryfikacji Q14 (21.12.2026): para dt/dd to jeden segment („etykieta wartość”); FAQ „Od czego zależy składka
   OC?” – ochrona prawna wariantu zdaniem oc_taryfa (bez „tyle samo”); ścieżka zakupu – obietnica e-maila z osobistym linkiem do APK
   i wniosku tylko w segmencie o gabinecie (wyjątek: zdania o ankiecie a–h) na stronach publicznych, w llms.txt i słowniku, zdanie
   o wariancie (doradca „poprowadzi wniosek”) w „Jak kupić” (oc-beauty), „Jak to działa” (makieta-v3, design-preview), FAQ o danych
   do wniosku i #lead-next, krok 1 – pierwsze pytanie, wiersz OC w „Jak kupić” llms.txt; 00 – w Q14 i D48 wnioski robocze (ROBOCZE_00)
   tylko w części „Wariant roboczy portalu (wnioski, nie decyzje zleceniodawcy)”; test mutacyjny – 13 kolejnych mutacji (30 razem;
   2 o leadzie hero – Q14 (8)). Punkt (8) z Q14 w 00 (rozstrzygnięty 21.12.2026) – część K.
J. Stałość składki OC (00, Q6 – decyzja zleceniodawcy z 21.12.2026: „składki są sztywne dla programu tylko jeśli salon nie musi
   wypełniać ankiety indywidualnej oceny ryzyka.”): każde twierdzenie o stałości („stała taryfa”, „składki są stałe”, „sztywne”,
   „z góry znana”, „tyle samo dla każdego”, „gwarantowana” przy taryfie, składce, stawce, cenie albo kwocie w tym samym zdaniu) na
   wszystkich stronach makiet design/v3/**/*.html (widoczny tekst w akapitach – para dt/dd i th/td razem; opisy w atrybutach
   content, alt, title, aria-label, placeholder; napisy JSON i JSON-LD; napisy w skryptach), w llms.txt, faq-oc-beauty.json,
   schema-*.json, taryfa-oc-beauty.json (bez $comment) i slownik.json ma warunek z WARUNKI_STALOSCI (oc_taryfa.WARUNEK_STALOSCI: „gdy
   zabiegi wykonuje do 8 osób i żaden nie wymaga ankiety indywidualnej oceny ryzyka”; zdanie o wariancie bez działalności; przykład
   słownika do 5 osób) w tym samym albo sąsiednim zdaniu tego samego akapitu. Wyjątki wypisane jawnie: inne produkty (INNE_PRODUKTY,
   STRONY_INNYCH_PRODUKTOW – zdanie bez RE_OC) i ogólne definicje słownika – dosłowne zdania z DEFINICJE_OGOLNE, nie całe hasła.
   Pełne zdanie oc_taryfa.SKLADKA_STALA stoi w miejscach z listy w sprawdz_stalosc: nota kalkulatora (w #calc-note-taryfa – skrypt
   ukrywa ją, gdy wynik nie ma kwoty z taryfy; przy odpowiedzi „Nie” zamienia ją na zdanie o wariancie), FAQ „Od czego zależy składka
   OC?”, lead taryfy i FAQ „Ile kosztuje OC…” strony OC, FAQPage, schema produktu, 4 wiersze llms.txt, hasło „Składka”; krótkie –
   w atucie „Taryfa programu OC”. Poprawki po weryfikacji (22.12.2026): warunek nie powtarza się obok tego zdania (liczniki: nota pod
   tabelą i FAQ 2 strony OC, wiersz OC w llms.txt, przykład „Stała taryfa”); dymek „Stała taryfa” – na stronach innych produktów sama
   definicja ogólna, na stronie OC ze zdaniem o wycenie indywidualnej; skrypt kalkulatora nie pokazuje kwoty przy „Wykonuję…” bez
   pozycji a–h. Kwoty przy pozycjach a–h, przy więcej niż 8 osobach i przy ankiecie bez pozycji sprawdzają kontrole przeglądarkowe
   (oc/t_kalkulator.js, oc/t_bez_dzialalnosci.js). Test mutacyjny MUTACJE_STALOSCI (także zdania poprawne: inne produkty bez trafień).
E. Przykłady zabiegów (K14): w tekstach OC z punktu A (llms.txt – wiersze OC, opisy schema, odpowiedzi FAQPage, hasła OC
   słownika) każdy cytat „…” to dosłowna nazwa pozycji z listy, nazwa listy, taryfy albo rodzaju działalności, pytanie APK,
   zdanie CRM albo wpis z DOZWOLONE_CYTATY (nazwa pozycji – także brzmienie z PDF przy wyjątku Q4, pozycje[].nazwa_pdf); od Q14 także
   pierwsze pytanie kalkulatora „Prowadzisz działalność gospodarczą?” i odpowiedzi „Tak” / „Nie”.
K. Decyzje zleceniodawcy z 21 i 22.12.2026 w dokumentach (tryb --dokumenty): 00 – Q14 (8) rozstrzygnięte z cytatem „zostaje 400”, z interpretacją
   wykonawcy oznaczoną jako nie cytat, i nieobecne w częściach otwartych Q14 i D48; Q6 rozstrzygnięte 21.12.2026 z dosłownym cytatem (CYTAT_Q6),
   z regułą, z zasadą „więcej niż 8 osób” jako istniejącą (nie treść odpowiedzi), ze zmianą w CRM jako wnioskiem wykonawcy i briefem;
   D49 w tabeli decyzji (cytat, doprecyzowanie zapisu z 11.11.2026 i D43, lista dokumentów); D43 i wstęp do Q1–Q15 z odesłaniem; brief
   do-crm/2026-12-21-Q6-slowa-przy-skladce.md (cytat, commit CRM, D45 najpierw, przykład 980 / 790 zł z fixture) i 14 P1-15 z zależnością
   od P1-11. Zapisy o „sztywnych” albo „stałych” składkach i taryfie OC w dokumentach (DOKUMENTY_STALOSCI) tylko z odesłaniem do D49 albo
   z warunkiem o ankiecie w tym samym wierszu (wyjątki: inne produkty). Poprawki po weryfikacji (22.12.2026): Q6 i D49 z całą regułą
   „z ankietą” (nie jest stała, ustala ERGO Hestia, portal nie pokazuje kwoty – REGULA_Z_ANKIETA_*); brzmienie sprzed poprawki, bez progu
   8 osób (DAWNY_WARUNEK), tylko w wierszu, który podaje próg; 02 i 10 – „Wykonuję…” bez pozycji a–h bez kwoty; brief – więcej niż 8 osób
   przy odnowieniu z obecną składką (p. 3, 7 d). Od 22.12.2026 (sprawdz_decyzje_q7_d50): Q7 rozstrzygnięte z całą odpowiedzią (CYTAT_Q7,
   oryginalna pisownia), wnioskiem „plakietka znika z CRM” i pierwotnym brzmieniem pytania; D50 – cytaty, definicja zabiegu „z innej listy”, kwoty przykładów i stawki
   kolumny 3 z taryfa-oc-beauty.json, interpretacja wykonawcy oznaczona jako nie cytat; dopiski w D45 i D47; briefy D45 (część 2, wzór
   kodu = regula_kategorii; kwoty tabeli p. 7.1 i leada p. 7.4 z taryfy; treści CRM nieprawdziwe po części 2 – oświadczenie, luki ochrony,
   zdanie o liście ankietowej; pytanie o rodzaj przy nowej sumie; notatka dla doradcy) i Q7 (miejsca plakietki, niezależny od D45);
   14 P1-11 i P1-16; plakietka i warianty sum „w PDF APK”, nie „w e-mailu” (PLAKIETKA_W_EMAILU). Test mutacyjny MUTACJE_DECYZJI.
L. Zabieg z innej listy (D50, decyzja zleceniodawcy 22.12.2026: „jeśli conajmniej jeden zabieg jest z innej listy, składka idzie z kolumny 3!”):
   reguła w każdym miejscu, które mówi, kiedy obowiązuje taryfa pełna (miejsca_reguly_d50: tabele taryfy na 3 stronach, FAQ, FAQPage, zasady
   pod listami, lead „Dla kogo”, llms.txt, słownik) – dopisek oc_taryfa.PELNA_Z_ZABIEGU, to samo w drugiej osobie albo zdanie
   ZASADA_JEDNEJ_LISTY; zdanie o liście nr 3 = oc_taryfa.ZDANIE_LISTA_3_PELNA; na żadnej stronie ani w tekście publikowanym dawnych skrótów
   (DAWNE_SKROTY_D50); makieta-v3 – #zab-opis ze zdaniem
   CRM, #taryfa-powod przy wyniku, bez „wybór nie zmienia składki”,
   każde wywołanie skladkaOc w skrypcie kalkulatora z polem zabiegi; lead-schema.ts – otherListProcedureIds (tylko przy
   taryfie pełnej gabinetu – superRefine), listy w pozycje[].lista (także 02 §2.3) i tekst dla doradcy bez „ustaw taryfę pełną”;
   strefa-klienta.sql – oc_zabiegi_inna_lista (CHECK z taryfą pełną, 3 granty kolumnowe). Test mutacyjny MUTACJE_D50.
M. Limit ochrony prawnej (Q8, decyzja zleceniodawcy 22.12.2026: „q8: 100.000 zł”): kwota z taryfa-oc-beauty.json → ochrona_prawna.limit
   (oc_taryfa.LIMIT_OP, ZDANIE_LIMITU_OP) w 14 miejscach (sprawdz_limit_op: strona OC – akapit, fakt „Suma ubezpieczenia”, FAQ, FAQPage w JSON-LD
   i w schema-faq; strona główna – stopka okna klauzuli, FAQ o ochronie prawnej, opis pola; podgląd – opis pola; Strefa – stopka okna klauzuli;
   słownik JSON i HTML, llms.txt, oferta w schema produktu); źródło kwoty przy haśle słownika; na wszystkich stronach i w tekstach publikowanych
   (limit_publikowany) w akapicie od pierwszego zdania o klauzuli każda kwota od 1 000 zł poza sumą gwarancyjną = limit z taryfy, a zdanie
   z limitem bez „rocznie / na zdarzenie / na sprawę” (źródła tego nie mówią; roczna może być cena); dosłowna treść klauzuli bez limitu (D30);
   bez dawnej adnotacji o źródle i bez „suma ubezpieczenia wskazana w umowie”. Test mutacyjny MUTACJE_LIMITU (w każdym miejscu: bez limitu,
   inna kwota, „rocznie”) i ZDANIA_BLEDNE_LIMITU.
   Dokumenty (--dokumenty): Q8 w 00 z całą odpowiedzią, listą miejsc, częścią „Otwarte” (na co jest limit; opis przy polu – zleceniodawca nie był
   pytany), dopiski w D30 i D43, wstęp do Q1–Q15, nagłówek, 02, 04, 05, 10, 11; inna kwota limitu także w cytatach; pytania otwarte w D43, 02, 04
   i 05 = wiersze Q w 00 bez „Rozstrzygnięte” (pytania_otwarte); test mutacyjny MUTACJE_Q8.
N. Sumy pełną kwotą (Q9, decyzja zleceniodawcy 22.12.2026: „pełna”): sumy gwarancyjne i sumy ubezpieczenia jako „200 000 zł”, zakres
   „100 000–300 000 zł”, wyliczenie „100 000, 200 000 albo 300 000 zł”. Na wszystkich stronach makiet (tekst, atrybuty, JSON i JSON-LD, napisy
   skryptów, komentarze) i we wszystkich plikach snippets/ (poza archiwum list i wyciągiem z Aneksu) skrót kwoty – „tys.”, „tysięcy złotych”,
   „mln” – tylko przy progach przychodu firmy w Tax Protect (RE_PROG_TAX: „do 250 tys. zł”, „do 500 tys. zł”, „do 1 mln zł”, „do 3 mln zł”,
   „powyżej 3 mln zł”; tylko w plikach STRONY_PROGOW, nie po słowie „suma”); bez wyliczeń skróconych inaczej („100–300 000 zł”,
   „100, 200 albo 300 000 zł” – RE_NIEPELNE) i bez innych zapisów tej samej sumy („200000 zł”, „200.000 zł”, „200tys. zł”, „200 TYS. ZŁ” –
   RE_INNY_ZAPIS; wyjątek: cytat odpowiedzi na Q14 w komentarzach); llms.txt sprawdzany jak tekst stron; nagłówki tabel taryfy i kafelki sum = oc_taryfa.suma_pelna, suma w hero Tax Protect. Test
   mutacyjny MUTACJE_SUM (skrót w każdym rodzaju miejsca) i ZDANIA_DOBRE_SUM. Dokumenty (--dokumenty): Q9 w 00 z cytatem, wnioskiem, listą
   miejsc, interpretacją wykonawcy oznaczoną jako nie cytat, częścią „o to zleceniodawca nie był pytany” (format składek) i dawnym wariantem;
   D43, wstęp do Q1–Q15, nagłówek, 04, 10, DESIGN.md; skrót sumy tylko w opisie dawnego stanu (sumy_w_dokumencie); test mutacyjny MUTACJE_Q9.

O. Kogo liczymy i ankieta przy każdej wycenie indywidualnej (22.12.2026, Q10, Q11 i D51 – decyzje zleceniodawcy: „liczymy tylko osoby zabiegowe
   a nie recepcję czy sprzątające” i „tak, wycena indywidualna w naszym programie to zawsze ankieta”): dopisek „Nie licz recepcji ani osób
   sprzątających.” raz pod pytaniem o osoby (strona główna, podgląd), widoczny i w opisie grupy (aria-describedby), zdanie o recepcji poza
   kalkulatorem tylko w FAQ i llms.txt; powód „zabiegi wykonuje więcej niż 8 osób”, nigdzie „zatrudnia więcej niż 8 osób” (RE_ZATRUDNIA);
   żadne zdanie o wycenie przy więcej niż 8 osobach bez ankiety w tym samym albo sąsiednim zdaniu i żadne „doradca wyceni / przygotuje wycenę” o
   OC (RE_DORADCA_WYCENIA, także w szyku „ustala indywidualnie doradca”; bez wyjątków – opis wyniku jest jeden dla gabinetu i wariantu bez
   działalności gospodarczej, OPIS_WYNIKU_JS); nota #calc-ankieta:
   dwa zdania według powodu i warunki w skrypcie (SKRYPT_NOTY); stałe miejsca (MIEJSCA_O: FAQ, strona OC, JSON-LD, llms.txt, słownik, karty
   Strefy, lead, SQL) z liczbą wystąpień; test mutacyjny MUTACJE_OSOB i zdania bez trafień (ZDANIA_DOBRE_OSOB). W --dokumenty: Q10 i Q11 w 00
   (dosłowne cytaty, wniosek, interpretacja oznaczona jako nie cytat, treść ubezpieczyciela bez zmian, warunek uruchomienia portalu, dawny
   wariant), D43, D49, D51, §13, wstęp i nagłówek; 14 P1-17, C21, C22; zapisy w 02, 04, 05, 06, 09–14 i DESIGN.md (ZAPISY_O), briefy; test
   mutacyjny MUTACJE_Q10_Q11.

Uruchomienie: python3 -I narzedzia/makiety/kontrola/check_oc_spojnosc.py [--snippets | --dokumenty] [-v]
"""
import html
import json
import pathlib
from html import unescape as html_unescape
import re
import sys

MAKIETY = pathlib.Path(__file__).resolve().parents[1]
REPO = pathlib.Path(__file__).resolve().parents[3]
K = REPO / 'docs/koncepcja'
SN = K / 'snippets'
sys.path.insert(0, str(MAKIETY))

from oc_frazy import FRAZY  # noqa: E402
import oc_taryfa as ot  # noqa: E402

NB = ' '
OGOLNE = {'orientacyjn', 'szacunkow', 'poglądow', 'do potwierdzenia', 'rekomendacj', 'rekomend', 'polecamy', 'polecan',
          'przykładow', 'najlepszy wybór', 'najczęściej wybier'}
FRAZY_OC = [(o, w) for o, w in FRAZY if o not in OGOLNE]
# słowa ogólne w dokumentach – tylko w połączeniu z kwotą, składką, sumą albo wariantem (poza cudzysłowem)
RZECZ = r'(?:składk|kwot|cen[aęy]\b|sum[aęy]\b|wariant|taryf)\w*'
FRAZY_OGOLNE_DOK = [
    ('składka/kwota orientacyjna, szacunkowa, poglądowa', re.compile(
        r'\b%s\s+(?:\w+\s+)?(?:orientacyjn|szacunkow|poglądow)\w*|\b(?:orientacyjn|szacunkow|poglądow)\w*\s+(?:\w+\s+)?%s' % (RZECZ, RZECZ), re.I)),
    ('najczęściej wybierany', re.compile(r'najczęściej wybier', re.I)),
    ('rekomendowany / polecany wariant', re.compile(
        r'(?<!bez )(?<!nie )(?<!żadnych )\b(?:rekomend|polec|najlepsz)\w*\s+(?:\w+\s+)?%s|\b%s\s+(?:\w+\s+)?(?:rekomend|polecan|najlepsz)\w*' % (RZECZ, RZECZ), re.I)),
]
# fragment dotyczy OC (słowa ogólne poza OC – np. NNW, Tax Protect, utrata dochodu – sprawdzają ich własne kontrole)
KONTEKST_OC = re.compile(r'\bOC\b|oc-beauty|ERGO Hesti|zabieg|kalkulator|taryf|składk', re.I)
WYJATEK_D43 = re.compile(r'zast[ąę]p|sprzed|dawn|wycofan|historyczn', re.I)
ZNACZNIK_SEKCJI = '<!-- oc-spojnosc: historyczne -->'
CYTAT = re.compile(r'„[^”\n]*”|"[^"\n]*"|`[^`\n]*`|“[^”\n]*”')

# Decyzja zleceniodawcy z 14.11.2026 (orkiestrator, kroki 5–6): profil „Dla kogo” → rodzaj działalności w kalkulatorze OC;
# trycholog i masażysta – uwagi zleceniodawcy z 16.11.2026 (00 D46 e).
DLA_KOGO = {
    'kosmetolog': 'Gabinet kosmetologiczny',
    'linergistka': 'Gabinet kosmetologiczny',
    'stylistka-paznokci': 'Gabinet kosmetyczny',
    'fryzjer': 'Salon fryzjerski',
    'podolog': 'Gabinet podologiczny',
    'tatuazysta': 'Salon tatuażu',
    'trycholog': 'Gabinet kosmetyczny',
    'masazysta': 'Salon masażu',
}
DOKUMENTY = ['00-koncepcja-portalu-beautypolisa.md', '02-architektura-i-bezpieczenstwo.md', '04-seo-geo-i-schema.md',
             '05-strategia-tresci.md', '06-lead-magnety-lejki-i-kampania.md', '10-design-v3-old-money.md',
             '11-strefa-klienta.md', '12-integracja-apk-wniosek-polisa.md', '13-przeniesienie-formularzy/README.md',
             '13-przeniesienie-formularzy/00-braki-i-decyzje.md', '13-przeniesienie-formularzy/dokumenty-produktowe.md',
             '14-integracja-wnioskow-z-crm.md']
SNIPPETY_OC = ['faq-oc-beauty.json', 'schema-faq-oc-beauty.json', 'schema-produkt-oc-beauty.json', 'taryfa-oc-beauty.json',
               'zabiegi-oc-beauty.json', 'klauzula-ochrona-prawna.json', 'oc-skladka.js', 'lead-schema.ts', 'llms.txt']
SNIPPETY_INNE = ['schema.sql', 'strefa-klienta.sql', 'rls-policies.sql', 'schema-home.json', 'dokumenty-produktowe.json']
ARCHIWA = ['zabiegi-oc-beauty-wycofane.json', 'zabiegi-oc-beauty-propozycje.json']
POMIN_KLUCZE = {'$comment', 'do_potwierdzenia', 'dawne_nazwy', 'dawne_slugi'}
DOZWOLONE_CYTATY = {
    'Wykonuję zabiegi wymagające ankiety ERGO Hestii',
    'Poproś o polisę', 'Poproś o wycenę indywidualną', 'Treść klauzuli',
}

BLEDY = []
WYJATKI = []      # (plik, linia, opis, kontekst)
SZCZEGOLY = '-v' in sys.argv


def blad(msg):
    BLEDY.append(msg)


def czytaj(p):
    try:
        return p.read_text(encoding='utf-8')
    except OSError as e:
        print('BŁĄD WEJŚCIA:', e)
        sys.exit(2)


def json_plik(p):
    try:
        return json.loads(czytaj(p))
    except ValueError as e:
        print('BŁĄD WEJŚCIA: %s: %s' % (p, e))
        sys.exit(2)


Z = json_plik(SN / 'zabiegi-oc-beauty.json')
T = json_plik(SN / 'taryfa-oc-beauty.json')
LISTY = {l['klucz']: l for l in Z['listy']}
LICZBA = {k: sum(1 for z in Z['zabiegi'] for p in z['pozycje'] if p['lista'] == k) for k in LISTY}
WSPOLNE = sum(1 for z in Z['zabiegi'] if {p['lista'] for p in z['pozycje']} >= {'lista-1', 'lista-2'})
DAWNE = [n for z in Z['zabiegi'] for n in z.get('dawne_nazwy', [])]
NAZWY_POZYCJI = ({z['nazwa'] for z in Z['zabiegi']} | {p['nazwa'] for z in Z['zabiegi'] for p in z['pozycje'] if 'nazwa' in p}
                 | {p['nazwa_pdf'] for z in Z['zabiegi'] for p in z['pozycje'] if 'nazwa_pdf' in p})   # Q4: brzmienie z PDF
DOZWOLONE = (NAZWY_POZYCJI | {l['nazwa'] for l in Z['listy']} | {k['nazwa'] for k in T['kategorie']}
             | {r['nazwa'] for r in T['rodzaje_gabinetu']} | {v for k, v in T['pytania'].items()} | DOZWOLONE_CYTATY
             | {ot.zdanie_z_innej_listy()} | set(ot.teksty_crm('dokumenty_przy_zabiegach_z_ankiety'))
             | {ot.PYTANIE_DZIALALNOSC} | {e for _, e in ot.ODPOWIEDZI_DZIALALNOSC})   # Q14: pierwsze pytanie kalkulatora, Tak / Nie


KAT_NAZWA = {k['klucz']: k['nazwa'] for k in T['kategorie']}


def TEKSTY_PUBLIKOWANE():
    """[(nazwa, tekst)] – teksty publikowane z opisem taryfy OC (D45): snippets i strony v3 (bez strefa/*)."""
    out = [(n, czytaj(SN / n)) for n in ('llms.txt', 'schema-faq-oc-beauty.json', 'slownik.json')]
    v3 = K / 'design/v3'
    out += [('design/v3/' + n, czytaj(v3 / n)) for n in ('makieta-v3.html', 'oc-beauty.html', 'slownik.html', 'design-preview.html')]
    return out


# --- reguła D45: opisy sprzed D45 i pary rodzajów z obu list (weryfikacja 17.11.2026: dawna kontrola szukała tylko dwóch zwrotów
# i pary kosmetyczny + kosmetologiczny z „razem z|i|oraz”, tylko w 7 plikach – mutacje w 05, 14, llms.txt i makiecie przechodziły)
STARE_OPISY_D45 = ('także razem z gabinetem kosmetycznym lub salonem masażu',
                   'także z gabinetem kosmetycznym lub salonem masażu',
                   'albo salon fryzjerski razem z gabinetem kosmetologicznym',
                   'salon fryzjerski z gabinetem kosmetologicznym')
# runda 2 weryfikacji (17.11.2026): także formy eliptyczne – same przymiotniki w narzędniku („gabinet kosmetyczny z kosmetologicznym”)
# i dopełniacz („salon masażu i tatuażu”). Runda 3: pełna odmiana (dopełniacz „gabinetu kosmetycznego”, narzędnik „z tatuażem”,
# liczba mnoga „gabinety kosmetyczne”), rzeczownik „kosmetologia”, bez zawodów („masażysta”, „tatuażysta”)
_L1 = r'(gabinet\w* kosmetyczn\w*|salon\w* fryzjersk\w*|salon\w* masaż\w*|salon\w* masaz\w*|kosmetyczn\w*|fryzjersk\w*|masaż(?!yst)\w*|masaz(?!yst)\w*)'
_L2 = r'(gabinet\w* kosmetologiczn\w*|salon\w* tatuaż\w*|salon\w* tatuaz\w*|kosmetologi\w*|tatuaż(?!yst)\w*|tatuaz(?!yst)\w*)'
# łączniki pary (runda 3: także „wraz z”, „łącznie z”, „ze”, przecinek i ukośnik)
_LACZ = r'(?:,? (?:razem z|wraz z|łącznie z|ze|z|i|oraz|\+) |, ?| ?/ ?)'
# wskazanie taryfy po parze w tym samym zdaniu (pierwsze z kolei): nazwa w cudzysłowie, „taryfa kosmetologiczna / pełna” bez
# cudzysłowu (runda 3) albo stawka programu w zł (runda 3: np. 650 / 790 / 950 zł – stawki taryfy kosmetologicznej)
def _kwota_txt(x):
    c, g = divmod(round(x * 100), 100)
    t = '{:,}'.format(c).replace(',', ' ')
    return t + (',%02d' % g if g else '')


KWOTY_KAT = {}   # „1 250” → klucz kategorii (stawki 1–5 osób i z dopłatą 6–8 osób)
for _k in T['kategorie']:
    for _v in _k['skladka'].values():
        for _x in (_v, _v * 1.25):
            KWOTY_KAT.setdefault(_kwota_txt(_x), set()).add(_k['klucz'])
_KWOTY = '|'.join(sorted((re.escape(k) for k in KWOTY_KAT), key=len, reverse=True))
_WSKAZANIE = r'(?:„(?P<q>[^”]+)”|taryf\w* (?P<adj>kosmetologiczn\w*|pełn\w*)|(?<![\d,])(?<!\d )(?P<kw>%s) ?zł)' % _KWOTY
# para w dowolnej kolejności, potem pierwsze wskazanie taryfy w tym samym zdaniu (bez kropki i bez innego „ po drodze)
PARA_D45 = re.compile(r'(?<![\w-])(?:%s%s%s|%s%s%s)(?![\w-])[^.„\n]*?%s' % (_L1, _LACZ, _L2, _L2, _LACZ, _L1, _WSKAZANIE), re.I)
_PARA_GRUPY = [(1, 2), (4, 3)]  # (rodzaj z listy nr 1, rodzaj z listy nr 2) w obu wariantach kolejności
DOKUMENTY_D45 = sorted({*DOKUMENTY, '13-przeniesienie-formularzy/README.md'} | {p.relative_to(K).as_posix() for p in K.glob('1[0-4]-*.md')}
                       | {p.relative_to(K).as_posix() for p in K.glob('0[0-9]-*.md')}
                       | {p.relative_to(K).as_posix() for p in (K / '13-przeniesienie-formularzy').glob('*.md')}
                       | {p.relative_to(K).as_posix() for p in (K / 'do-crm').glob('*.md')})
# zdanie dokumentu opisuje stan CRM, odstępstwo albo stan sprzed D45 (runda 3: samo słowo „CRM” nie zwalnia zdania – „jak w CRM”,
# „tak samo jak w CRM” to zgodność z CRM, nie opis jego stanu)
ZNACZNIKI_CRM = re.compile(r'(?<!jak )\bw CRM\b|\bCRM (?:daje|liczy|pokazuje|wylicza|przypisuje|ma)\b|\bdziś\b|do czasu zmiany|odstęp|sprzed'
                           r'|D45|kategoriaZRodzajow')
# zdanie z rozstrzygnięciem (np. 03, pkt 3: „(a) nie – gabinet kosmetyczny z kosmetologicznym to taryfa …”) nie jest opisem CRM,
# nawet gdy wymienia CRM albo kategoriaZRodzajow – chyba że w tym samym zdaniu jest też D45 albo „dziś” (runda 2 weryfikacji)
ZNACZNIKI_ROZSTRZYGNIECIA = ('rozstrzygnięt', 'rozstrzyga', '(a) nie', 'kanoniczn')
# kropki skrótów nie kończą zdania (runda 3: „np.” przerywało dopasowanie) – zamiana na znak tej samej długości
SKROTY = re.compile(r'\b(?:np|m\.in|poz|nr|tj|tzw|ok|zob|ust|art|pkt|wg|ww|jw|godz|ds|im|ul|sp|ang|por|dot|r)\.', re.I)
KROPKA_SKROTU = '․'


def norm_d45(t):
    """Tekst do kontroli D45: encje HTML (&bdquo; &rdquo; &nbsp;…) na znaki, cudzysłowy ASCII "…" na „…”, kropki skrótów bez końca
    zdania. Długość i położenia znaków poza encjami bez zmian."""
    t = html.unescape(t).replace(NB, ' ').replace('⁠', '')
    t = re.sub(r'"([^"\n]{1,200})"', '„\\1”', t)
    return SKROTY.sub(lambda m: m.group(0)[:-1].replace('.', KROPKA_SKROTU) + KROPKA_SKROTU, t)


def rodzaj_d45(s):
    s = s.lower()
    for klucz, wz in (('kosmetologiczny', 'kosmetolog'), ('kosmetyczny', 'kosmetyczn'), ('fryzjerski', 'fryzjer'), ('masaz', 'masa'), ('tatuaz', 'tatua')):
        if wz in s:
            return klucz
    raise ValueError(s)


class _Para:
    """Wynik PARA_D45 z grupami (rodzaj z listy nr 1, rodzaj z listy nr 2, klucz kategorii ze wskazania albo None) niezależnie od
    kolejności w tekście; .opis – wskazanie słowami."""
    def __init__(self, m):
        self.m = m
        a, b = next(g for g in _PARA_GRUPY if m.group(g[0]))
        q, adj, kw = m.group('q'), m.group('adj'), m.group('kw')
        if q is not None:
            kat = next((k for k, v in KAT_NAZWA.items() if v == q), None)
            self.opis = '„%s”' % q
        elif adj is not None:
            kat = 'kosmetologiczny' if adj.lower().startswith('kosmetolog') else 'pelny'
            self.opis = 'taryfa %s' % adj
        else:
            kats = KWOTY_KAT[kw]
            kat = 'pelny' if 'pelny' in kats else sorted(kats)[0]
            self.opis = '%s zł' % kw
        self.g = (m.group(a), m.group(b), kat)

    def group(self, i):
        return self.g[i - 1]

    def start(self):
        return self.m.start()

    def end(self):
        return self.m.end()


class _ParaRe:
    def finditer(self, t):
        return (_Para(m) for m in PARA_D45.finditer(t))


def w_cudzyslowie(t, i):
    """Pozycja i leży w otwartym cudzysłowie „…” w tym samym wierszu (np. nazwa taryfy „Gabinety kosmetyczne, kosmetologiczne, …”)."""
    a = t.rfind('\n', 0, i) + 1
    return t.count('„', a, i) > t.count('”', a, i)


def zdanie_o_crm(t, m):
    """Zdanie (od kropki / nowego wiersza do kropki / nowego wiersza) z dopasowaniem opisuje CRM, odstępstwo albo stan sprzed D45."""
    a = max(t.rfind('. ', 0, m.start()), t.rfind('\n', 0, m.start()), t.rfind('|', 0, m.start()))
    b = min([x for x in (t.find('. ', m.end()), t.find('\n', m.end()), t.find('|', m.end())) if x >= 0] or [len(t)])
    zd = t[a + 1:b]
    if any(z in zd.lower() for z in ZNACZNIKI_ROZSTRZYGNIECIA) and not ('D45' in zd or 'dziś' in zd):
        return False
    return bool(ZNACZNIKI_CRM.search(zd))


# test mutacyjny reguły D45 (rundy 2 i 3 weryfikacji): zdania, które kontrola musi wykryć, i takie, których nie może zgłosić
MUTACJE_D45 = (
    # (tekst, czy dokument, czy błąd)
    ('**Punkty (a) i (b) – rozstrzygnięte 15.11.2026 przez CRM (00, D43):** (a) nie – gabinet kosmetyczny z kosmetologicznym to taryfa '
     '„Gabinety kosmetologiczne” (reguła `kategoriaZRodzajow`); (b) nie.', True, True),
    ('Gabinet kosmetyczny z kosmetologicznym to taryfa „Gabinety kosmetologiczne”.', False, True),
    ('Gabinet kosmetyczny z kosmetologicznym to taryfa „Gabinety kosmetologiczne”.', True, True),
    ('Salon masażu i tatuażu: taryfa „Gabinety kosmetologiczne”.', False, True),
    ('Salon fryzjerski z kosmetologicznym – „Gabinety kosmetologiczne”.', False, True),
    ('(a) nie – gabinet kosmetyczny z kosmetologicznym to taryfa „Gabinety kosmetologiczne” (reguła `kategoriaZRodzajow`) – '
     '**zmienione 16.11.2026 (00, D45):** tak.', True, False),
    ('W CRM dziś gabinet kosmetyczny z kosmetologicznym to „Gabinety kosmetologiczne” (odstępstwo).', True, False),
    ('Gabinet kosmetyczny z kosmetologicznym: „Gabinety kosmetyczne, kosmetologiczne, fryzjerskie i podologiczne”.', False, False),
    ('Salon masażu i tatuażu: taryfa „Gabinety kosmetyczne, kosmetologiczne, fryzjerskie i podologiczne”.', False, False),
    # runda 3: odmiana, łączniki, rzeczownik, wskazanie bez cudzysłowu, cudzysłowy ASCII i encje, skróty, wyjątek CRM
    ('Dla gabinetu kosmetycznego i kosmetologicznego obowiązuje taryfa „Gabinety kosmetologiczne”.', False, True),
    ('Salon fryzjerski z tatuażem to taryfa „Gabinety kosmetologiczne”.', False, True),
    ('Gabinet kosmetyczny z masażem i kosmetologią: taryfa „Gabinety kosmetologiczne”.', True, True),
    ('Gabinety kosmetyczne i kosmetologiczne płacą według taryfy „Gabinety kosmetologiczne”.', True, True),
    ('Gabinet kosmetyczny wraz z kosmetologicznym – „Gabinety kosmetologiczne”.', False, True),
    ('Gabinet kosmetyczny łącznie z kosmetologicznym – „Gabinety kosmetologiczne”.', False, True),
    ('Salon masażu, salon tatuażu – „Gabinety kosmetologiczne”.', False, True),
    ('Gabinet kosmetyczny/kosmetologiczny – „Gabinety kosmetologiczne”.', False, True),
    ('Kosmetologia razem z masażem – taryfa „Gabinety kosmetologiczne”.', False, True),
    ('Gabinet kosmetyczny z kosmetologicznym to taryfa kosmetologiczna.', True, True),
    ('Gabinet kosmetyczny z kosmetologicznym zapłaci 650 zł, 790 zł albo 950 zł.', True, True),
    ('Gabinet kosmetyczny z kosmetologicznym to taryfa "Gabinety kosmetologiczne".', False, True),
    ('Gabinet kosmetyczny z kosmetologicznym to taryfa &bdquo;Gabinety kosmetologiczne&rdquo;.', False, True),
    ('Gabinet kosmetyczny z kosmetologicznym (np. linergistka) to taryfa „Gabinety kosmetologiczne”.', True, True),
    ('Gabinet kosmetyczny z kosmetologicznym to taryfa „Gabinety kosmetologiczne” – tak samo jak w CRM.', True, True),
    ('Gabinet kosmetyczny z kosmetologicznym to taryfa „Gabinety kosmetologiczne”, jak w CRM.', True, True),
    ('Gabinet kosmetyczny z kosmetologicznym to taryfa pełna: 850 zł, 980 zł albo 1 250 zł.', False, False),
    ('Gabinet kosmetyczny z kosmetologicznym – w CRM do czasu zmiany kategoriaZRodzajow taryfa „Gabinety kosmetologiczne”.', True, False),
    ('Masażysta i tatuażysta – taryfa „Gabinety kosmetologiczne”.', False, False),
    ('Taryfa „Gabinety kosmetyczne, kosmetologiczne, fryzjerskie i podologiczne” obejmuje też salon masażu.', False, False),
)


def test_mutacje_d45():
    for i, (t, dok, ma_byc) in enumerate(MUTACJE_D45, 1):
        jest = bool(sprawdz_d45([('mutacja %d' % i, t, dok)]))
        if jest != ma_byc:
            blad('test mutacyjny D45 nr %d: %s (%s…)' % (i, 'nie wykryto opisu sprzed D45' if ma_byc else 'fałszywe zgłoszenie', t[:70]))


def sprawdz_d45(teksty):
    """[(nazwa, tekst, czy dokument)] → lista błędów reguły D45 (osobno, żeby dało się ją sprawdzić na tekstach z mutacjami)."""
    bledy = []
    for nazwa, t, dok in teksty:
        t = norm_d45(t)
        for s_ in STARE_OPISY_D45:
            for m in re.finditer(re.escape(s_), t, re.I):
                if not (dok and zdanie_o_crm(t, m)):
                    bledy.append('%s: opis reguły kategorii sprzed D45 („%s”) – reguła: oc_taryfa.OPIS_KATEGORII' % (nazwa, s_))
        for m in _ParaRe().finditer(t):
            r1, r2, kat = rodzaj_d45(m.group(1)), rodzaj_d45(m.group(2)), m.group(3)
            if kat is None or w_cudzyslowie(t, m.start()) or (dok and zdanie_o_crm(t, m)):
                continue
            ocz = ot.kategoria([r1, r2])
            if kat != ocz:
                bledy.append('%s: %s + %s – %s, według reguły D45 „%s” (…%s…)' % (nazwa, r1, r2, m.opis, KAT_NAZWA[ocz], t[max(0, m.start() - 30):m.end() + 10]))
    return bledy


def teksty_reguly_d45():
    """[(nazwa, tekst bez znaczników, czy dokument)] – teksty publikowane (TEKSTY_PUBLIKOWANE) i dokumenty koncepcji."""
    # komentarze w źródle strony (HTML, /* */ i wiersze // w skryptach – np. opis odstępstwa CRM w bloku gen:oc-skladka) nie są
    # tekstem publikowanym (runda 3: wskazanie „taryfę kosmetologiczną” bez cudzysłowu trafiało w komentarz o CRM)
    def bez_komentarzy(t):
        t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
        t = re.sub(r'/\*.*?\*/', ' ', t, flags=re.S)
        return re.sub(r'(?m)^[ \t]*//.*$', ' ', t)
    out = [(n, re.sub(r'\s+', ' ', norm(re.sub(r'<[^>]+>', '', bez_komentarzy(t)))), False) for n, t in TEKSTY_PUBLIKOWANE()]
    for n in DOKUMENTY_D45:
        p = K / n
        if p.is_file():
            out.append((n, re.sub(r'[ \t]+', ' ', norm(czytaj(p))), True))
    return out


# ------------------------------------------------------------------ F. zasada jednej listy (D47)
ZASADA = ot.ZASADA_JEDNEJ_LISTY
# fragmenty, po których rozpoznajemy (także zmienione) brzmienie zasady – każdy musi stać w pełnym zdaniu ZASADA
FRAGMENTY_ZASADY = ('Jeśli wszystkie Twoje zabiegi są na jednej liście', 'zaznacz tylko rodzaj działalności z tej listy',
                    'Jeśli choć jeden zabieg jest tylko na innej liście')
# dawne brzmienia: dwie listy (sprzed Q1 – lista nr 3 z 18.11.2026) i „zaznacz rodzaje z kilku list” (sprzed D50, 22.12.2026):
# niedopuszczalne w żadnym tekście, także w dokumentach (tam parafraza dawnej zasady, nie jej cytat)
DAWNE_ZASADY = ('Rodzaje z obu list zaznacz', 'gdy część zabiegów jest wyłącznie na liście nr 1, a część wyłącznie na liście nr 2',
                'Rodzaje z kilku list zaznacz tylko wtedy')


def tekst_zasady(t):
    """Tekst do porównania z zasadą: bez komentarzy i znaczników, encje rozwinięte, twarda spacja = spacja, białe znaki złączone."""
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    # tylko znaczniki (<p …>, </p>): dawne „<[^>]+>” wycinało w dokumentach wszystko od „< 480 px” do najbliższego „>” – w 00 także wiersz D47
    t = html.unescape(re.sub(r'</?[A-Za-z][^<>]*>', '', t)).replace(NB, ' ').replace('\u2060', '')
    return re.sub(r'\s+', ' ', t)


# 00, D47 lit. a (uwaga po weryfikacji D50): rejestr decyzji cytuje brzmienie z dnia wdrożenia (19.12.2026) i dopisuje obecne. Tylko ten cytat,
# w całości i z obydwoma dopiskami w tym samym wierszu, jest wyjątkiem od DAWNE_ZASADY i FRAGMENTY_ZASADY – raz, tylko w dokumencie 00.
PLIK_00 = '00-koncepcja-portalu-beautypolisa.md'
CYTAT_D47_19_12 = ('„' + ZASADA[:ZASADA.index(' Jeśli choć')] + ' Rodzaje z kilku list zaznacz tylko wtedy, gdy część zabiegów jest wyłącznie na jednej '
                   'liście, a część wyłącznie na innej (np. nr 1 i nr 2) – wtedy obowiązuje taryfa pełna.” **[brzmienie z 19.12.2026 dla trzech list (Q1);')
DOPISEK_D47_D50 = '**[od 22.12.2026, D50: drugie zdanie brzmi „%s”]**' % ZASADA[ZASADA.index('Jeśli choć'):]


def bez_cytatu_d47(nazwa, t):
    """Tekst dokumentu 00 bez cytatu historycznego D47 (tylko gdy wiersz D47 ma cytat i dopisek w całości); inne dokumenty – bez zmian."""
    m = re.search(r'^\| D47 \|.*$', t, re.M) if nazwa == PLIK_00 else None
    if not m or CYTAT_D47_19_12 not in m.group(0) or DOPISEK_D47_D50 not in m.group(0):
        return t
    return t[:m.start()] + m.group(0).replace(CYTAT_D47_19_12, '', 1).replace(DOPISEK_D47_D50, '', 1) + t[m.end():]


def historia_d47(d00):
    """00, D47 a: cytat z 19.12.2026 i dopisek z obecnym drugim zdaniem (zmieniona historia rejestru to błąd)."""
    m = re.search(r'^\| D47 \|.*$', d00, re.M)
    w = m.group(0) if m else ''
    return ['00: D47 lit. a bez „%s…”' % x[:90] for x in (CYTAT_D47_19_12, DOPISEK_D47_D50) if x not in w]


def sprawdz_zasade(teksty, wymagane=True):
    """[(nazwa, tekst)] → błędy: brak pełnego zdania (gdy wymagane) albo fragment zasady poza pełnym zdaniem (parafraza)."""
    out = []
    for nazwa, t in teksty:
        t = tekst_zasady(t)
        if wymagane and ZASADA not in t:
            out.append('%s: brak zasady jednej listy w brzmieniu oc_taryfa.ZASADA_JEDNEJ_LISTY (D47)' % nazwa)
        for fr in DAWNE_ZASADY:
            if fr in t:
                out.append('%s: dawne brzmienie zasady jednej listy („%s”) – od D50 tylko oc_taryfa.ZASADA_JEDNEJ_LISTY'
                           % (nazwa, fr))
        for fr in FRAGMENTY_ZASADY:
            off = ZASADA.index(fr)
            for m in re.finditer(re.escape(fr), t):
                if t[m.start() - off:m.start() - off + len(ZASADA)] != ZASADA:
                    out.append('%s: zasada jednej listy w innym brzmieniu (…%s…) – D47: tylko oc_taryfa.ZASADA_JEDNEJ_LISTY'
                               % (nazwa, t[max(0, m.start() - 20):m.start() + 160]))
    return out


MUTACJE_ZASADY = (
    # (tekst, czy błąd)
    (ZASADA, False),
    ('Wstęp. ' + ZASADA + ' Dalej.', False),
    (ZASADA.replace('taryfa pełna', 'taryfa wyższa'), True),
    (ZASADA.replace('zaznacz tylko rodzaj', 'zaznacz rodzaj'), True),
    (ZASADA.replace('choć jeden zabieg', 'kilka zabiegów'), True),
    (ZASADA.replace('jest tylko na innej liście', 'jest na innej liście'), True),   # zabieg na obu listach składki nie podnosi
    ('Rodzaje z obu list zaznacz tylko wtedy, gdy masz zabiegi z obu list.', True),
    ('Rodzaje z kilku list zaznacz tylko wtedy, gdy masz zabiegi z kilku list.', True),
    (ZASADA + ' Rodzaje z obu list zaznacz tylko wtedy, gdy część zabiegów jest wyłącznie na liście nr 1, a część wyłącznie na liście '
     'nr 2 – wtedy obowiązuje taryfa pełna.', True),   # dawne brzmienie (dwie listy) obok nowego
    (ZASADA + ' Rodzaje z kilku list zaznacz tylko wtedy, gdy część zabiegów jest wyłącznie na jednej liście, a część wyłącznie na innej '
     '(np. nr 1 i nr 2) – wtedy obowiązuje taryfa pełna.', True),   # brzmienie sprzed D50 obok nowego
    ('Gabinet kosmetyczny i gabinet kosmetologiczny: taryfa pełna.', True),   # brak zasady (wymagane)
    (ZASADA + ' Od 2 (< 1024 px) kolumn. Rodzaje z kilku list zaznacz tylko wtedy, gdy trzeba. Link `?zabieg=<id>`.', True),   # „<” w dokumencie
)


def test_mutacje_zasady():
    for i, (t, ma_byc) in enumerate(MUTACJE_ZASADY, 1):
        jest = bool(sprawdz_zasade([('mutacja %d' % i, t)]))
        if jest != ma_byc:
            blad('test mutacyjny zasady jednej listy nr %d: %s (%s…)' % (i, 'nie wykryto zmienionego brzmienia' if ma_byc else 'fałszywe zgłoszenie', t[:60]))
    # cytat historyczny w 00 D47: dozwolony tylko w całości, z dopiskiem, raz i tylko w tym dokumencie
    w = '| D47 | (a) %s wcześniej inaczej]** %s; dalej |' % (CYTAT_D47_19_12, DOPISEK_D47_D50)
    for opis, n, t, ma_byc in (('cytat z dopiskiem', PLIK_00, w, False), ('cytat bez dopisku D50', PLIK_00, w.replace(DOPISEK_D47_D50, ''), True),
                               ('cytat w innym wierszu', PLIK_00, w.replace('| D47 |', '| D46 |'), True), ('cytat w innym dokumencie', '10-design-v3-old-money.md', w, True),
                               ('zmieniony cytat', PLIK_00, w.replace('wyłącznie na innej', 'na innej'), True), ('cytat drugi raz', PLIK_00, w + '\n' + w.replace('| D47 |', ''), True)):
        if bool(sprawdz_zasade([(n, bez_cytatu_d47(n, t))], wymagane=False)) != ma_byc:
            blad('test mutacyjny zasady jednej listy (00, D47 – cytat historyczny): %s – %s' % (opis, 'nie wykryto' if ma_byc else 'fałszywe zgłoszenie'))
    for opis, t in (('brzmienie z 22.12.2026 pod datą 19.12.2026', w.replace(CYTAT_D47_19_12, '„%s” **[' % ZASADA)), ('bez dopisku', w.replace(DOPISEK_D47_D50, ''))):
        if not historia_d47(t):
            blad('test mutacyjny historii D47: %s – nie wykryto' % opis)


def zasada_jednej_listy():
    """F (D47): miejsca zasady, brzmienie we wszystkich tekstach publikowanych i dokumentach, lead „Dla kogo”."""
    test_mutacje_zasady()
    v3 = K / 'design/v3'
    mak, ocb, slh = czytaj(v3 / 'makieta-v3.html'), czytaj(v3 / 'oc-beauty.html'), czytaj(v3 / 'slownik.html')

    def wycinek(t, wz, nazwa):
        m = re.search(wz, t, re.S)
        if not m:
            blad('D47: nie znaleziono %s' % nazwa)
            return ''
        return m.group(1)
    fs_ = wycinek(mak, r'(<fieldset id="kalk-rodzaje"[^>]*>.*?</fieldset>)', 'pola rodzajów w makieta-v3.html')
    if fs_ and not re.match(r'<fieldset id="kalk-rodzaje" aria-describedby="rodzaje-zasada">', fs_):
        blad('makieta-v3.html: fieldset#kalk-rodzaje bez aria-describedby="rodzaje-zasada" (D47 – opis pola)')
    sl = {h['id']: h for h in json_plik(SN / 'slownik.json')['hasla']}
    rd = sl.get('rodzaj-dzialalnosci', {})
    miejsca = [
        ('makieta-v3.html: opis pola rodzajów (p#rodzaje-zasada)', wycinek(fs_, r'(<p class="rodzaje-zasada" id="rodzaje-zasada">.*?</p>)', 'p#rodzaje-zasada')),
        ('makieta-v3.html: FAQ „Jak sprawdzić, czy mój zabieg jest na liście programu?”',
         wycinek(mak, r'<summary>Jak sprawdzić, czy mój zabieg jest na liście programu\?</summary>(.*?)</details>', 'FAQ „Jak sprawdzić…” na stronie głównej')),
        ('oc-beauty.html: GEN:zabiegi-reguly', wycinek(ocb, r'<!-- GEN:zabiegi-reguly[^>]*-->(.*?)<!-- /GEN:zabiegi-reguly -->', 'GEN:zabiegi-reguly')),
        ('oc-beauty.html: GEN:faq', wycinek(ocb, r'<!-- GEN:faq[^>]*-->(.*?)<!-- /GEN:faq -->', 'GEN:faq na stronie OC')),
        ('schema-faq-oc-beauty.json', ' '.join(q['acceptedAnswer']['text'] for q in json_plik(SN / 'schema-faq-oc-beauty.json')['mainEntity'])),
        ('slownik.json[rodzaj-dzialalnosci].definicja', rd.get('definicja', '')),
        ('slownik.html: hasło „Rodzaj działalności”', wycinek(slh, r'(<article class="haslo" id="haslo-rodzaj-dzialalnosci".*?</article>)', 'hasła w slownik.html')),
        ('llms.txt', czytaj(SN / 'llms.txt')),
    ]
    for b in sprawdz_zasade(miejsca):
        blad(b)
    # słownik: przykład trychologa (D47) – pozycje dosłownie z list (K14 sprawdza cytaty); obie sytuacje: lista nr 2 i obie listy
    prz = rd.get('przyklad', '')
    for o in ('Trycholog', '„Kosmetyczny zabieg trychologiczny”', '„Mezoterapia igłowa”', '„Diagnoza skóry głowy i USG włosa”'):
        if o not in prz:
            blad('slownik.json[rodzaj-dzialalnosci].przyklad: brak „%s” (przykład trychologa, D47)' % o.strip('„”'))
    # brzmienie: każdy fragment zasady w pełnym zdaniu – teksty publikowane i dokumenty (bez wymogu obecności)
    reszta = [(n, t) for n, t in TEKSTY_PUBLIKOWANE()] + [(n, czytaj(SN / n)) for n in ('faq-oc-beauty.json',)]
    reszta += [(n, bez_cytatu_d47(n, czytaj(K / n))) for n in DOKUMENTY_D45 if (K / n).is_file()]
    for b in sprawdz_zasade([(n, t.replace('{zasada_jednej_listy}', ZASADA)) for n, t in reszta], wymagane=False):
        blad(b)
    # lead „Dla kogo” (strona główna): zdanie zgodne z zasadą zamiast dawnego „kolejne rodzaje możesz dodać samodzielnie”
    for n, t in TEKSTY_PUBLIKOWANE():
        if 'kolejne rodzaje możesz dodać samodzielnie' in tekst_zasady(t):
            blad('%s: „kolejne rodzaje możesz dodać samodzielnie” – sprzeczne z zasadą jednej listy (D47)' % n)


def pozycji(n):
    return '%d %s' % (n, 'pozycja' if n == 1 else 'pozycje' if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else 'pozycji')


def norm(s):
    return s.replace(NB, ' ').replace('&nbsp;', ' ')


# ------------------------------------------------------------------ fragmenty tekstu z wyjątkami (B)
def fragmenty(tekst, sciezka):
    """[(nr linii, tekst fragmentu, historyczny?)] – wiersz albo ciąg linii komentarza (--, //) jako jeden fragment;
    sekcje ze znacznikiem historycznym oznaczone całe."""
    linie = tekst.split('\n')
    hist = [False] * len(linie)
    md = sciezka.suffix == '.md'
    if md:
        poziom_pom = None
        ostatni = 0
        for i, l in enumerate(linie):
            m = re.match(r'(#{1,6}) ', l)
            if m:
                lv = len(m.group(1))
                if poziom_pom is not None and lv <= poziom_pom:
                    poziom_pom = None
                ostatni = lv
            if l.strip() == ZNACZNIK_SEKCJI:
                poziom_pom = ostatni
            if poziom_pom is not None:
                hist[i] = True
    out = []
    i = 0
    while i < len(linie):
        l = linie[i]
        if re.match(r'\s*(--|//)', l):
            j = i
            while j + 1 < len(linie) and re.match(r'\s*(--|//)', linie[j + 1]):
                j += 1
            blok = '\n'.join(linie[i:j + 1])
            out.append((i + 1, blok, any(hist[i:j + 1])))
            i = j + 1
            continue
        out.append((i + 1, l, hist[i]))
        i += 1
    return [(n, b, h or ('D43' in b and bool(WYJATEK_D43.search(b)))) for n, b, h in out]


def bez_cytatow(s):
    return CYTAT.sub(' ', s)


def sprawdz_dokument(sciezka, nazwa, frazy=FRAZY_OC, ogolne=True):
    tekst = norm(czytaj(sciezka))
    for nr, frag, hist in fragmenty(tekst, sciezka):
        traf = [(o, m) for o, w in frazy for m in w.finditer(frag)]
        if ogolne and KONTEKST_OC.search(frag):
            bc = bez_cytatow(frag)
            traf += [(o, m) for o, w in FRAZY_OGOLNE_DOK for m in w.finditer(bc)]
        for o, m in traf:
            src = m.string
            kont = re.sub(r'\s+', ' ', src[max(0, m.start() - 50):m.end() + 40]).strip()
            if hist:
                WYJATKI.append((nazwa, nr, o, kont))
            else:
                blad('%s:%d: zakazana fraza „%s” – …%s…' % (nazwa, nr, o, kont))
        sprawdz_cytaty_crm(frag, '%s:%d' % (nazwa, nr), hist)


# ------------------------------------------------------------------ teksty JSON (A)
def napisy(obj, pomin=POMIN_KLUCZE, sciezka=''):
    """[(ścieżka klucza, napis)] bez pól z `pomin`."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in pomin:
                continue
            yield from napisy(v, pomin, '%s.%s' % (sciezka, k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from napisy(v, pomin, '%s[%d]' % (sciezka, i))
    elif isinstance(obj, str):
        yield sciezka, obj


def sprawdz_napis(nazwa, gdzie, s, frazy=FRAZY, wyjatki=(), cytaty_crm=True):
    t = norm(s)
    for w in sorted({w for w in wyjatki if w}, key=len, reverse=True):
        t = t.replace(w, ' ⟨wyjątek⟩ ')
    for o, wz in frazy:
        for m in wz.finditer(t):
            blad('%s%s: zakazana fraza „%s” – …%s…' % (nazwa, gdzie, o, re.sub(r'\s+', ' ', t[max(0, m.start() - 50):m.end() + 40])))
    if cytaty_crm:
        sprawdz_cytaty_crm(t, nazwa + gdzie, False)


SLOWA_ZABIEGOW = re.compile(r'toksyn|botulin|hialuron|wypełniacz|nici\b|PDO\b|HIFU|PLASMA|mezoterapi|peeling|strzyżeni|koloryzac'
                            r'|manicure|pedicure|microblading|makijaż\w* permanent|laser|lipoliz|osocz|fibryn|IPL\b|rzęs', re.I)


def podobny_do_pozycji(c):
    import difflib
    cl = c.lower()
    for n in NAZWY_POZYCJI:
        nl = n.lower()
        if cl in nl or nl in cl or difflib.SequenceMatcher(None, cl, nl).ratio() >= 0.6:
            return n
    return None


def sprawdz_cytaty_przyklady(nazwa, s):
    """E (K14): przykłady zabiegów tylko dosłownie z list. Błąd: (a) cytat „…” podobny do nazwy pozycji, ale nie identyczny
    z nazwą pozycji, listy, taryfy, rodzaju działalności ani zdaniem z DOZWOLONE; (b) po „m.in.”/„np.” zabieg bez cudzysłowu
    (własny skrót zamiast brzmienia z listy)."""
    t = norm(s)
    dozw = {norm(x) for x in DOZWOLONE}
    for m in re.finditer(r'„([^”]+)”', t):
        c = m.group(1)
        if c not in dozw:
            n = podobny_do_pozycji(c)
            if n:
                blad('%s: cytat „%s” nie jest dosłowną nazwą pozycji (najbliższa: „%s”) – K14' % (nazwa, c, n))
    for m in re.finditer(r'(?:m\.in\.|np\.)\s+([^„.;:()]{0,80})', t):
        if SLOWA_ZABIEGOW.search(m.group(1)):
            blad('%s: przykład zabiegu bez dosłownej nazwy z listy – „%s…” (K14: cytować pozycję albo bez przykładu)'
                 % (nazwa, t[m.start():m.end()].strip()))


# ------------------------------------------------------------------ D. cytaty CRM
Z_INNEJ = ot.zdanie_z_innej_listy()


def sprawdz_cytaty_crm(t, gdzie, hist):
    t = norm(t)
    if hist:
        return
    for m in re.finditer(r'Dopisanie zabiegów z innej listy', t):
        dalej = t[m.start():]
        if not dalej.startswith(Z_INNEJ) or re.match(re.escape(Z_INNEJ[:-1]) + r'\s*[—–-]', dalej):
            blad('%s: zdanie CRM o zabiegach z innej listy nie jest dosłownym pierwszym zdaniem („%s”) – K12' % (gdzie, Z_INNEJ))
    if re.search(r'dyplom\w* kosmetologa (?:oraz|i) certyfikat\w* szkoleń', t, re.I):
        blad('%s: skrót wymagań dokumentów („dyplom kosmetologa oraz certyfikaty szkoleń”) – przytoczyć CRM albo odesłać do doradcy (K16)' % gdzie)
    if '{termin}' in t:
        blad('%s: pole {termin} z CRM – na stronach „co najmniej 12 miesięcy przed początkiem ochrony” (K16)' % gdzie)
    for m in re.finditer(r'Koszty obrony prawnej', t):
        if not re.match(r'Koszty obrony prawnej, np\. w sporze z klientem, do 100 000 zł\.', t[m.start():]):
            blad('%s: opis ochrony prawnej inny niż w CRM z limitem („Koszty obrony prawnej, np. w sporze z klientem, do 100 000 zł.”) – Q8' % gdzie)


# D50 (22.12.2026): wybór zabiegu może zmienić składkę, więc zdania „zabieg nie zmienia składki”, „taryfę wyznacza rodzaj działalności”,
# „zabiegi tylko informacyjnie” są prawdziwe wyłącznie z warunkiem w tym samym zdaniu (zabieg z listy zaznaczonego rodzaju działalności,
# wszystkie zabiegi na jednej liście, zabieg na obu listach). Do 22.12.2026 (K12) wystarczyło zdanie CRM obok.
_RZECZ_D50 = r'(?:\bskładk|\btaryf|\bkwot|\bcen(?:a|y|ę|ie)\b)\w*'
RE_BEZ_WPLYWU = re.compile('|'.join((
    r'\bnie (?:zmieni|podn(?:os|ies)|podwyższ|wpływ)\w*[^.;|–]{0,30}?' + _RZECZ_D50,
    _RZECZ_D50 + r'[^.;|–]{0,25}?\bnie (?:zmieni|podn(?:os|ies)|podwyższ)\w*',
    r'\bnie zależ\w* od (?:\w+ ){0,2}zabieg',
    r'\bnie wyznacza\w* (?:\w+ ){0,2}zabieg',
    _RZECZ_D50 + r'(?: \w+){0,2} wyznacza(?:ją)? (?:(?:tylko|wyłącznie|sam) )?rodzaj\w* działalności(?! i list)',
    r'\brodzaj\w* działalności wyznacza(?:ją)? ' + _RZECZ_D50,
    r'\bzabieg[^.;|]{0,80}?\b(?:tylko|wyłącznie) (?:informacyjn|informacj|jako informacj)\w*',
)), re.I)
# zdanie mówi o zabiegach albo o tym, co wyznacza taryfę – „ochrona prawna nie zmienia…” i „odliczenie nie zmienia…” to inne sprawy
RE_O_ZABIEGU = re.compile(r'\bzabieg|\bwybór\b|\bwyszukiwar|rodzaj\w* działalności', re.I)
RE_WARUNEK_D50 = re.compile(r'\bz(?:abieg\w*)? (?:tylko |wyłącznie )?z? ?list(?:y|) (?:zaznaczon|wybran|tego|twoj|swoj|jego|jej|tych)\w*|\b(?:na|z) (?:obu|jednej|tej samej|tej) list'
                            r'|\bwszystkie\b[^.;|]{0,40}?\blist', re.I)
# strony: składka albo taryfa „zależy od / według / wynika z rodzaju działalności” – zawsze z listą zabiegów w tym samym zdaniu
RE_OD_RODZAJU = re.compile(r'\b(?:zależ\w* (?:\w+ )?od|według|wynika\w* z|wyznacza\w*) rodzaj\w* działalności', re.I)
RE_LISTA_W_ZDANIU = re.compile(r'\blist\w* (?:Twoich )?zabieg|\blist, na których są Twoje zabiegi', re.I)
# dokumenty: zdanie z odesłaniem do D50, o stanie sprzed 22.12.2026 albo o CRM
RE_HISTORIA_D50 = re.compile(r'D50|\bdawn|\bwcześniej|\bdo 2[12]\.12\.2026|\bsprzed\b|\bw CRM\b|\bCRM\b|\bzakaz|„(?:zabieg|wybór)[^”]*nie zmieni', re.I)


def twierdzenia_bez_wplywu(nazwa, t, dokument=False):
    """D (D50): zdania, że wybór zabiegu nie zmienia składki, bez warunku w tym samym zdaniu. dokument – także wyjątek na opis historii i CRM."""
    out = []
    for _, ak in (akapity_j(nazwa, t) if not dokument else [('tekst', _norm_j(x)) for x in t.split('\n') if x.strip()]):
        if not RE_BEZ_WPLYWU.search(ak) and (dokument or not RE_OD_RODZAJU.search(ak)):
            continue
        for zd in zdania_j(ak):
            for z in re.split(r'(?<=;) ', zd) if dokument else [zd]:
                if not dokument and RE_OD_RODZAJU.search(z) and re.search(_RZECZ_D50, z, re.I) and not RE_LISTA_W_ZDANIU.search(z):
                    out.append('%s: składka albo taryfa OC z samego rodzaju działalności, bez listy zabiegów (D50): „%s”' % (nazwa, z[:200]))
                m = RE_BEZ_WPLYWU.search(z)
                if not m or not RE_O_ZABIEGU.search(z) or RE_WARUNEK_D50.search(z) or dokument and RE_HISTORIA_D50.search(zd):
                    continue
                out.append('%s: „%s” – bez warunku sprzeczne z D50 (co najmniej jeden zabieg z innej listy: taryfa pełna): „%s”'
                           % (nazwa, m.group(0), z[:200]))
    return out


MUTACJE_WPLYWU = (
    # (tekst, czy błąd na stronie, czy błąd w dokumencie)
    ('Sam wybór w wyszukiwarce nie zmienia składki.', True, True),
    ('Zabiegi z list nr 1 i nr 2 składki nie zmieniają.', True, True),
    ('Składki nie wyznacza zabieg, tylko rodzaj działalności.', True, True),
    ('Składkę wyznacza rodzaj działalności.', True, True),
    ('Taryfę OC wyznacza tylko rodzaj działalności.', True, True),
    ('Składka nie zależy od pojedynczego zabiegu.', True, True),
    ('Wybrane zabiegi trafią do doradcy tylko informacyjnie.', True, True),
    ('Zabieg z innej listy nie podnosi składki.', True, True),
    ('Zabieg z listy zaznaczonego rodzaju działalności nie zmienia składki.', False, False),
    ('Zabieg, który jest na obu listach, nie podnosi składki.', False, False),
    ('Taryfę wyznaczają rodzaj działalności i lista zabiegów.', False, False),
    ('Dopisanie zabiegów z innej listy zmienia rodzaj działalności i składkę według taryfy programu.', False, False),
    ('Płatność w ratach nie zmienia składki.', False, False),
    ('Składka zależy od rodzaju działalności, liczby osób i sumy.', True, False),
    ('Składka według rodzaju działalności, listy zabiegów, liczby osób i sumy.', False, False),
    ('Do 21.12.2026 wybór zabiegu nie zmieniał składki.', True, False),
    ('Wybór zabiegu nie zmienia składki w CRM (odstępstwo).', True, False),
)


def bez_wplywu_dokumenty():
    """D (D50) w dokumentach 00–14, 13/*, do-crm/*, DESIGN.md i README makiet."""
    pliki = [(n, K / n) for n in DOKUMENTY_D45] + [('DESIGN.md', REPO / 'DESIGN.md'), ('narzedzia/makiety/README.md', MAKIETY / 'README.md')]
    for n, p in pliki:
        if p.is_file():
            for b in twierdzenia_bez_wplywu(n, czytaj(p), dokument=True):
                blad(b)


def bez_wplywu_publikowane():
    """D (D50) na wszystkich stronach design/v3 i w tekstach publikowanych ze snippets; test mutacyjny MUTACJE_WPLYWU."""
    for i, (t, strona, dok) in enumerate(MUTACJE_WPLYWU, 1):
        for co, ma_byc in ((False, strona), (True, dok)):
            if bool(twierdzenia_bez_wplywu('mutacja.txt', t, dokument=co)) != ma_byc:
                blad('test mutacyjny części D (D50) nr %d (%s): %s – „%s”' % (i, 'dokument' if co else 'strona', 'nie wykryto' if ma_byc else 'fałszywe trafienie', t))
    v3 = K / 'design/v3'
    teksty = [('design/v3/' + p.relative_to(v3).as_posix(), czytaj(p)) for p in sorted(v3.rglob('*.html'))]
    teksty += [(n, czytaj(SN / n)) for n in ('llms.txt', 'slownik.json', 'faq-oc-beauty.json', 'schema-faq-oc-beauty.json', 'schema-produkt-oc-beauty.json',
                                             'taryfa-oc-beauty.json')]
    for n, t in teksty:
        for b in twierdzenia_bez_wplywu(n, t):
            blad(b)


# ------------------------------------------------------------------ A + E: snippety OC
def snippety_oc():
    # brzmienie pozycji list (1:1 z PDF – tekst dokumentu programu, np. lista nr 3 poz. 31 „…u osób z grup ryzyka”) i dawne brzmienia
    wyj_zab = DAWNE + sorted(NAZWY_POZYCJI)
    for f in SNIPPETY_OC:
        p = SN / f
        if f.endswith('.json'):
            d = json_plik(p)
            for gdzie, s in napisy(d):
                # taryfa → teksty_crm: zdania CRM w całości (dane źródłowe; zgodność z CRM – check_zgodnosc_crm.py)
                sprawdz_napis(f, gdzie, s, wyjatki=wyj_zab if f == 'zabiegi-oc-beauty.json' else (),
                              cytaty_crm=not gdzie.startswith('.teksty_crm'))
        else:
            tekst = czytaj(p)
            for i, l in enumerate(tekst.split('\n'), 1):
                sprawdz_napis(f, ':%d' % i, l)
    # E: przykłady w tekstach publikowanych
    sp = json_plik(SN / 'schema-produkt-oc-beauty.json')
    for k in ('description', 'alternateName'):
        sprawdz_cytaty_przyklady('schema-produkt-oc-beauty.json:%s' % k, sp[k])
    sprawdz_cytaty_przyklady('schema-produkt-oc-beauty.json:offers.description', sp['offers']['description'])
    for q in json_plik(SN / 'faq-oc-beauty.json')['pytania']:
        sprawdz_cytaty_przyklady('faq-oc-beauty.json: „%s”' % q['pytanie'], ' '.join(b for b in q['odpowiedz'] if isinstance(b, str)))
    for q in json_plik(SN / 'schema-faq-oc-beauty.json')['mainEntity']:
        sprawdz_cytaty_przyklady('schema-faq-oc-beauty.json: „%s”' % q['name'], q['acceptedAnswer']['text'])
    for i, l in enumerate(czytaj(SN / 'llms.txt').split('\n'), 1):
        if re.search(r'oc-beauty|/kalkulator/oc|/dla-kogo/', l):
            sprawdz_cytaty_przyklady('llms.txt:%d' % i, l)
    # słownik: hasła OC – wszystkie frazy; pozostałe hasła – frazy OC
    sl = json_plik(SN / 'slownik.json')
    for h in sl['hasla']:
        tresc = ' '.join(s for _, s in napisy({k: v for k, v in h.items() if k in ('termin', 'alias', 'definicja', 'przyklad', 'gdzie')}))
        oc = h['kategoria'] == 'oc' or re.search(r'\bOC\b', tresc)
        for gdzie, s in napisy(h):
            sprawdz_napis('slownik.json', '[%s]%s' % (h['id'], gdzie), s, frazy=FRAZY if oc and not gdzie.startswith('.zrodlo') else FRAZY_OC)
        if oc:
            for k in ('definicja', 'przyklad'):
                if h.get(k):
                    sprawdz_cytaty_przyklady('slownik.json[%s].%s' % (h['id'], k), h[k])


# ------------------------------------------------------------------ C: dane i liczby
def profession_bez_dla_kogo(ts):
    """Slugi /dla-kogo/* (DLA_KOGO), których nie ma w enum Profession pliku lead-schema.ts (runda 3 weryfikacji)."""
    m = re.search(r'export const Profession = z\.enum\(\[([^\]]*)\]\)', ts)
    prof = set(re.findall(r'"([^"]+)"', m.group(1))) if m else set()
    return sorted(set(DLA_KOGO) - prof)


# ------------------------------------------------------------------ G. pozycje a–h w brzmieniu Aneksu nr 5 (Q5 a, 21.12.2026)
NAZWY_CRM_ANKIETY = [z['nazwa_crm'] for z in Z['zabiegi'] if 'nazwa_crm' in z]


def tekst_widoczny(t):
    """Tekst widoczny strony / pliku: bez komentarzy, skryptów (dane #zabiegi-data, JS), stylów i znaczników z atrybutami
    (data-aliasy); twarda spacja = spacja."""
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style)\b.*?</\1>', ' ', t, flags=re.S | re.I)
    return re.sub(r'\s+', ' ', norm(html_unescape(re.sub(r'<[^>]+>', ' ', t))))


def sprawdz_brzmienia_crm(teksty):
    """[(nazwa, tekst)] → błędy: dawne brzmienie pozycji a–h z CRM (nazwa_crm) w tekście publikowanym – na stronach tylko brzmienie
    Aneksu nr 5 (pole nazwa); nazwa_crm wolno tylko w danych (aliasy wyszukiwania, data-aliasy) i w leadzie do CRM."""
    out = []
    for nazwa, t in teksty:
        w = tekst_widoczny(t) if nazwa.endswith('.html') else re.sub(r'\s+', ' ', norm(t))
        for n in NAZWY_CRM_ANKIETY:
            if n.lower() in w.lower():
                out.append('%s: dawne brzmienie pozycji a–h z CRM „%s” w tekście publikowanym – na stronach brzmienie Aneksu nr 5 (Q5 a)'
                           % (nazwa, n))
    return out


def brzmienia_aneksu():
    """Q5 a: teksty publikowane bez brzmień CRM pozycji a–h; test mutacyjny (brzmienie CRM w tekście strony i w llms.txt – błąd)."""
    if len(NAZWY_CRM_ANKIETY) not in (0, 8):
        blad('zabiegi-oc-beauty.json: nazwa_crm przy %d pozycjach a–h (wszystkie albo żadna – Q5 a)' % len(NAZWY_CRM_ANKIETY))
    teksty = [(n, t) for n, t in TEKSTY_PUBLIKOWANE() if n != 'slownik.json'] + [('slownik.json', czytaj(SN / 'slownik.json'))]
    for b in sprawdz_brzmienia_crm(teksty):
        blad(b)
    if NAZWY_CRM_ANKIETY:
        mut = [('mutacja.html', '<p>Wykonujesz „%s”?</p><script type="application/json">{"aliasy":["%s"]}</script>'
                % (NAZWY_CRM_ANKIETY[3].replace(' ', '&nbsp;', 1), NAZWY_CRM_ANKIETY[3])),
               ('mutacja.txt', 'm.in. %s' % NAZWY_CRM_ANKIETY[7])]
        if len(sprawdz_brzmienia_crm(mut)) != 2:
            blad('test mutacyjny Q5 a: brzmienie CRM w tekście publikowanym nie dało błędu')
        bez = [('mutacja.html', '<li data-aliasy="%s">HIFU</li><!-- %s -->' % (NAZWY_CRM_ANKIETY[3], NAZWY_CRM_ANKIETY[3]))]
        if sprawdz_brzmienia_crm(bez):
            blad('test mutacyjny Q5 a: brzmienie CRM w atrybucie data-aliasy albo komentarzu potraktowane jak tekst publikowany')


# ------------------------------------------------------------------ H. pusty wzór ankiety tylko po zalogowaniu (Q5 c, 21.12.2026)
STRONA_Z_WZOREM = 'design/v3/strefa/panel.html'
# karty „Wzory dokumentów” w widokach Strefy: strona → {id karty: wymagany atrybut widoku strefy (section.view), w którym leży karta}
KARTY_WZORU = {
    'design/v3/strefa/panel.html': {'wzory': 'data-role-view="owner"', 'wzory-prac': 'data-role-view="employee"'},
    'design/v3/strefa/dam-prace.html': {'wzory-pracodawcy': 'data-ctx="employer"', 'wzory-szukam': 'data-ctx="seeker"'},
    'design/v3/strefa/szkolenia.html': {'wzory-org': 'data-role-view="organizer"'},
}
RE_ADRES_ATR = re.compile(r"""(?:href|src|action|srcset|poster|data-[\w-]+)\s*=\s*["']([^"']*)["']""", re.I)
RE_PDF_ANKIETY = re.compile(r"""ankiet[^/"'\s]*\.pdf""", re.I)
SNIPPETY_PUBLIKOWANE = ['llms.txt', 'robots.txt', 'slownik.json', 'faq-oc-beauty.json', 'legal-consents.json', 'legal-distributor.json']


def odnosniki_ankiety(t):
    """Odnośniki do pliku ankiety w tekście strony albo pliku: atrybut z adresem *ankiet*.pdf, nazwa pliku ankiety
    („ankieta-oceny-ryzyka” – także w skrypcie, JSON-LD albo komentarzu) i publiczny adres ankiety w CRM."""
    out = [u for u in RE_ADRES_ATR.findall(t) if RE_PDF_ANKIETY.search(u)]
    out += ['nazwa pliku ankiety-oceny-ryzyka'] * t.count('ankieta-oceny-ryzyka')
    return out


def zdanie_wzoru(t, kontener):
    """Q5 c: zdanie o pustym wzorze ankiety (id="ankieta-wzor") w elemencie `kontener` (regex początku elementu) – tekst widoczny
    = oc_taryfa.ZDANIE_WZOR_ANKIETY, jedyny odnośnik – do logowania. Zwraca listę błędów."""
    m = re.search(kontener, t)
    if not m:
        return ['brak kontenera %s' % kontener]
    tag = re.match(r'<(\w+)', m.group(0)).group(1)
    # treść kontenera do zamknięcia na tym samym poziomie zagnieżdżenia
    poz, glebokosc, i = m.end(), 1, m.end()
    for z in re.finditer(r'<(/?)%s\b[^>]*>' % tag, t[m.end():]):
        glebokosc += -1 if z.group(1) else 1
        if not glebokosc:
            i = m.end() + z.start()
            break
    wnetrze = t[poz:i]
    w = re.search(r'<p\b[^>]*\bid="ankieta-wzor"[^>]*>(.*?)</p>', wnetrze, re.S)
    if not w:
        return ['brak zdania o pustym wzorze ankiety (#ankieta-wzor)']
    out = []
    ocz = tekst_widoczny(ot.ZDANIE_WZOR_ANKIETY).strip()
    if tekst_widoczny(w.group(1)).strip() != ocz:
        out.append('zdanie o pustym wzorze ankiety ≠ oc_taryfa.ZDANIE_WZOR_ANKIETY: „%s”' % tekst_widoczny(w.group(1)).strip())
    if re.findall(r'href="([^"]+)"', w.group(1)) != [ot.LOGOWANIE_STREFY]:
        out.append('zdanie o pustym wzorze ankiety – odnośnik inny niż do logowania (%s)' % ot.LOGOWANIE_STREFY)
    return out


def sprawdz_wzor_ankiety(strony, snippety, manifest):
    """strony: [(ścieżka względem docs/koncepcja, tekst)], snippety: [(nazwa, tekst)], manifest: wpis ankiety z dokumenty-produktowe.json
    → błędy Q5 c."""
    out = []
    for rel, t in strony:
        o = odnosniki_ankiety(t)
        if rel in KARTY_WZORU:
            karty = KARTY_WZORU[rel]
            linki = re.findall(r'<a\b[^>]*\bhref="([^"]*ankiet[^"]*\.pdf)"[^>]*>', t)
            if len(linki) != len(karty) or len(o) != len(karty) * 2:   # atrybut + nazwa pliku w każdej karcie
                out.append('%s: plik ankiety ma być w %d kartach „Wzory dokumentów” – odnośniki: %s' % (rel, len(karty), linki))
            for k, widok in karty.items():
                sek = re.search(r'<section\b[^>]*\bid="%s"[^>]*>(.*?)</section>' % k, t, re.S)
                # widok strefy, w którym leży karta: ostatni <section class="view" …> przed kartą (nie widok publiczny)
                w = sek and [m.group(0) for m in re.finditer(r'<section class="view"[^>]*>', t[:sek.start()])]
                if sek and (not w or widok not in w[-1]):
                    out.append('%s: karta #%s poza widokiem strefy z %s (Q5 c: tylko po zalogowaniu): %s' % (rel, k, widok, w[-1] if w else 'brak'))
                a = re.search(r'<a\b[^>]*\bhref="([^"]*ankiet[^"]*\.pdf)"([^>]*)>', sek.group(1)) if sek else None
                if not a:
                    out.append('%s: karta #%s bez odnośnika do pustego wzoru ankiety' % (rel, k))
                    continue
                if not re.search(r'\sdownload\b', ' ' + a.group(2)) and 'download' not in a.group(0):
                    out.append('%s: #%s – odnośnik do wzoru ankiety bez atrybutu download' % (rel, k))
                plik = (K / rel).parent / a.group(1)
                if not plik.resolve().is_file():
                    out.append('%s: #%s – plik %s nie istnieje' % (rel, k, a.group(1)))
                elif manifest and str(plik.resolve().relative_to(REPO)) != manifest.get('sciezka'):
                    out.append('%s: #%s – plik %s ≠ ścieżka wpisu ankiety w dokumenty-produktowe.json' % (rel, k, a.group(1)))
                if 'data-zakladka' in sek.group(0).split('>', 1)[0]:
                    out.append('%s: #%s z data-zakladka – zniknęłaby przy ukrytych zakładkach (D44)' % (rel, k))
        elif o:
            out.append('%s: odnośnik do pliku ankiety poza kartami „Wzory dokumentów” w Strefie (Q5 c: tylko po zalogowaniu – %s): %s'
                       % (rel, ', '.join(sorted(KARTY_WZORU)), o))
    for n, t in snippety:
        o = odnosniki_ankiety(t) + (['adres ankiety w CRM'] if re.search(r'ankiet[^/"\s]*\.pdf', t, re.I) else [])
        if o:
            out.append('snippets/%s: odnośnik do pliku ankiety w tekście publikowanym (Q5 c): %s' % (n, o))
    if not manifest or manifest.get('dostep') != 'strefa-klienta':
        out.append('dokumenty-produktowe.json: wpis ankiety bez dostep = „strefa-klienta” (Q5 c)')
    zd = {'design/v3/makieta-v3.html': r'<div class="ankieta-pozycje" id="ankieta-pozycje"[^>]*>',
          'design/v3/oc-beauty.html': r'<section class="zlista[^"]*" id="ankieta"[^>]*>'}
    for rel, kont in zd.items():
        t = dict(strony).get(rel)
        if t is None:
            out.append('%s: brak strony' % rel)
            continue
        out += ['%s: %s' % (rel, b) for b in zdanie_wzoru(t, kont)]
    return out


def MUTACJE_WZORU(strony, snippety, manifest):
    """[(opis, strony, snippety, manifest)] – każda mutacja musi dać błąd części H."""
    d = dict(strony)
    def zm(rel, f):
        return [(r, f(t) if r == rel else t) for r, t in strony]
    pdf = 'dokumenty/oc-beauty/ankieta-oceny-ryzyka-wa50-003353-24-a.pdf'
    mk, oc, pn = 'design/v3/makieta-v3.html', 'design/v3/oc-beauty.html', STRONA_Z_WZOREM
    dp, sz = 'design/v3/strefa/dam-prace.html', 'design/v3/strefa/szkolenia.html'
    return [
        ('odnośnik do PDF w zdaniu kalkulatora', zm(mk, lambda t: t.replace('href="%s">po zalogowaniu' % ot.LOGOWANIE_STREFY,
                                                                          'href="%s" download>po zalogowaniu' % pdf, 1)), snippety, manifest),
        ('odnośnik do PDF na stronie OC (inna nazwa pliku)', zm(oc, lambda t: t.replace('</section>', '<a href="/dokumenty/Ankieta-ERGO.pdf">x</a></section>', 1)),
         snippety, manifest),
        ('nazwa pliku w skrypcie strony Tax', zm('design/v3/tax-protect.html', lambda t: t.replace('</body>', '<script>var u="%s";</script></body>' % pdf, 1)),
         snippety, manifest),
        ('odnośnik w logowaniu (strona publiczna Strefy)', zm('design/v3/strefa/logowanie.html', lambda t: t.replace('</main>', '<a href="../%s">x</a></main>' % pdf, 1)),
         snippety, manifest),
        ('publiczny adres ankiety w CRM w llms.txt', strony, [(n, t + '\nhttps://pliki.auraexpert.pl/media/beautypolisa/ankieta-oceny-ryzyka.pdf' if n == 'llms.txt' else t)
                                                          for n, t in snippety], manifest),
        ('karta wzoru u pracownika z data-zakladka', zm(pn, lambda t: t.replace('id="wzory-prac"', 'id="wzory-prac" data-zakladka="praca"', 1)), snippety, manifest),
        ('wzór bez download', zm(pn, lambda t: re.sub(r'(<section\b[^>]*id="wzory"[^>]*>.*?<a\b[^>]*?) download\b', r'\1', t, count=1, flags=re.S)),
         snippety, manifest),
        ('wzór do nieistniejącego pliku', zm(pn, lambda t: t.replace('24-a.pdf" download', '24-b.pdf" download', 1)), snippety, manifest),
        ('trzeci odnośnik w panelu poza kartą', zm(pn, lambda t: t.replace('<aside class="mock-annot"', '<a href="../%s">x</a><aside class="mock-annot"' % pdf, 1)),
         snippety, manifest),
        # poprawka po weryfikacji (każde konto Strefy): karty w dam-prace.html i szkolenia.html – tylko w widokach strefy
        ('karta pracodawcy przeniesiona do widoku publicznego (#oferty)', zm(dp, lambda t: t.replace(
            'id="pulpit-pracodawcy" data-ctx="employer"', 'id="pulpit-pracodawcy" data-ctx="public"', 1)), snippety, manifest),
        ('odnośnik do pliku w publicznym widoku ofert', zm(dp, lambda t: t.replace(
            '<section class="view" id="oferta" data-ctx="public"', '<a href="../%s">x</a><section class="view" id="oferta" data-ctx="public"' % pdf, 1)),
         snippety, manifest),
        ('brak karty organizatora', zm(sz, lambda t: t.replace('id="wzory-org"', 'id="wzory-orgx"', 1)), snippety, manifest),
        ('brak zdania przy a–h na stronie OC', zm(oc, lambda t: t.replace('id="ankieta-wzor"', 'id="ankieta-wzor-x"', 1)), snippety, manifest),
        ('zdanie kalkulatora poza #ankieta-pozycje', zm(mk, lambda t: t.replace('<div class="ankieta-pozycje" id="ankieta-pozycje">', '<div class="ankieta-pozycje" id="ankieta-poz">', 1)),
         snippety, manifest),
        ('zdanie kalkulatora z innym brzmieniem', zm(mk, lambda t: t.replace('Pusty wzór ankiety pobierzesz', 'Pusty wzór ankiety pobierzesz bezpłatnie', 1)),
         snippety, manifest),
        ('manifest bez dostep', strony, snippety, {k: v for k, v in (manifest or {}).items() if k != 'dostep'}),
    ]


def wzor_ankiety():
    v3 = K / 'design/v3'
    strony = [(str(p.relative_to(K)), czytaj(p)) for p in sorted(v3.rglob('*.html'))]
    snippety = [(n, czytaj(SN / n)) for n in SNIPPETY_PUBLIKOWANE + sorted(p.name for p in SN.glob('schema-*.json'))]
    manifest = next((d for d in json_plik(SN / 'dokumenty-produktowe.json')['dokumenty'] if d['typ'] == 'ankieta'), None)
    for b in sprawdz_wzor_ankiety(strony, snippety, manifest):
        blad(b)
    for opis, st, sn, mf in MUTACJE_WZORU(strony, snippety, manifest):
        if st == strony and sn == snippety and mf == manifest:
            blad('test mutacyjny Q5 c: mutacja „%s” nic nie zmieniła' % opis)
        elif not sprawdz_wzor_ankiety(st, sn, mf):
            blad('test mutacyjny Q5 c: mutacja „%s” nie dała błędu' % opis)


# Dokumenty (00–16, 13/*, do-crm/*): propozycja publicznego miejsca dla pliku ankiety („/dokumenty”, gating formularzem,
# „swobodnie”) tylko z odnośnikiem do rozstrzygnięcia Q5 c (pusty wzór tylko po zalogowaniu w Strefie Klienta) – 03, pyt. 11
RE_ANKIETA_PUBLICZNIE = re.compile(r'(AnkietaBPEH|ankiet\w* PDF|wzór ankiety|wzoru ankiety).*(`/dokumenty`|gating|swobodnie)'
                                   r'|(`/dokumenty`|gating|swobodnie).*(AnkietaBPEH|ankiet\w* PDF|wzór ankiety|wzoru ankiety)', re.I)


def ankieta_publicznie(nazwa, t):
    """Wiersze dokumentu, które proponują publiczne miejsce dla pliku ankiety bez rozstrzygnięcia Q5 c."""
    return ['%s:%d: plik ankiety „/dokumenty” albo gating bez rozstrzygnięcia Q5 c (pusty wzór tylko po zalogowaniu): %s'
            % (nazwa, i, w.strip()[:120]) for i, w in enumerate(t.split('\n'), 1) if RE_ANKIETA_PUBLICZNIE.search(w) and 'Q5 c' not in w]


def wzor_ankiety_dokumenty():
    # także 01 i 03 (audyt i przegląd starego kodu – spoza DOKUMENTY, bo opisują stan sprzed D43) i briefy do CRM
    for f in DOKUMENTY + ['01-audyt-stanu-obecnego.md', '03-code-review-obecnego-kodu.md'] + sorted(
            str(x.relative_to(K)) for x in (K / 'do-crm').glob('*.md')):
        for b in ankieta_publicznie(f, czytaj(K / f)):
            blad(b)
    # test mutacyjny: dawne brzmienie 03 (propozycja „/dokumenty + gating”, pytanie 11 otwarte) musi dać błąd
    for opis, t in (('03: „/dokumenty + opcjonalnie gating”', '| Ankieta `AnkietaBPEH.pdf` | x | `/dokumenty` + opcjonalnie gating przez formularz | y |'),
                    ('03: pytanie 11 otwarte', '11. **Ankieta PDF:** czy pobranie `AnkietaBPEH.pdf` ma wymagać danych, czy ma być dostępne swobodnie w `/dokumenty`?')):
        if not ankieta_publicznie('mutacja', t):
            blad('test mutacyjny Q5 c (dokumenty): mutacja „%s” nie dała błędu' % opis)


def dane():
    l1, l2, l3, an = LISTY['lista-1'], LISTY['lista-2'], LISTY['lista-3'], LISTY['ankieta']
    for k in ('lista-1', 'lista-2', 'lista-3', 'ankieta'):
        if LICZBA[k] != LISTY[k]['liczba_pozycji']:
            blad('zabiegi-oc-beauty.json: lista %s ma %d pozycji, liczba_pozycji = %s' % (k, LICZBA[k], LISTY[k]['liczba_pozycji']))
    # llms.txt
    llms = norm(czytaj(SN / 'llms.txt'))
    oczek = ['lista nr 1 „%s”: %s' % (l1['nazwa'], pozycji(LICZBA['lista-1'])),
             'lista nr 2 „%s”: %s' % (l2['nazwa'], pozycji(LICZBA['lista-2'])),
             '%d zabiegów jest na obu listach' % WSPOLNE,
             '%s: %s' % (an['nazwa'], pozycji(LICZBA['ankieta'])),
             'lista nr 3 „%s”: %s' % (l3['nazwa'], pozycji(LICZBA['lista-3'])),
             'z' + ot.ZDANIE_LISTA_3_PELNA[1:-1],
             '+%d zł' % T['ochrona_prawna']['skladka'], '%d%%' % round(T['doplata_6_8_osob'] * 100),
             norm(ot.SKLADKA_OC_STALA)]   # więcej niż 8 osób i zabiegi z ankiety – składkę ustala indywidualnie ERGO Hestia (Q6)
    for k in T['kategorie']:
        st = ' / '.join(norm(ot.grupuj(k['skladka'][str(s)])) for s in T['sumy'])
        oczek.append('%s – „%s”: %s zł' % (ot.OPIS_KATEGORII[k['klucz']], k['nazwa'], st))
    oczek.append(' / '.join(norm(ot.grupuj(s)) for s in T['sumy']) + ' zł')
    for o in oczek:
        if o not in llms:
            blad('llms.txt: brak „%s” (dane z zabiegi-oc-beauty.json / taryfa-oc-beauty.json)' % o)
    for n in re.findall(r'(\d+) (?:pozycj|zabieg)', ' '.join(l for l in llms.split('\n') if 'oc-beauty' in l)):
        if int(n) not in set(LICZBA.values()) | {WSPOLNE}:
            blad('llms.txt: liczba %s przy pozycjach/zabiegach OC nie wynika z zabiegi-oc-beauty.json' % n)
    rodzaje = {r['nazwa'] for r in T['rodzaje_gabinetu']}
    for slug, rodzaj in DLA_KOGO.items():
        wiersz = [l for l in llms.split('\n') if '/dla-kogo/%s)' % slug in l]
        if len(wiersz) != 1:
            blad('llms.txt: „Dla kogo” – brak wiersza /dla-kogo/%s' % slug)
            continue
        cyt = set(re.findall(r'„([^”]+)”', wiersz[0])) & rodzaje
        if cyt != {rodzaj}:
            blad('llms.txt: /dla-kogo/%s – rodzaj działalności %s, decyzja z 14.11.2026 / 16.11.2026: „%s”' % (slug, sorted(cyt) or 'brak', rodzaj))
    # 05 – tabela person: kolumna OC z rodzajem działalności według tej samej decyzji
    d05 = norm(czytaj(K / '05-strategia-tresci.md')).split('\n')
    for prefiks, slug in (('| Kosmetolog JDG |', 'kosmetolog'), ('| Fryzjer / barber |', 'fryzjer'), ('| Podolog |', 'podolog'),
                          ('| Linergistka', 'linergistka'), ('| Stylistka paznokci |', 'stylistka-paznokci'), ('| Tatuażysta |', 'tatuazysta'),
                          ('| Trycholog |', 'trycholog'), ('| Masażysta |', 'masazysta')):
        w = [l for l in d05 if l.startswith(prefiks)]
        if len(w) != 1 or '„%s”' % DLA_KOGO[slug] not in w[0]:
            blad('05: persona %s – w kolumnie OC brak rodzaju działalności „%s” (decyzja z 14.11.2026 / 16.11.2026)' % (prefiks.strip('| '), DLA_KOGO[slug]))
    # FAQ
    try:
        import gen_oc_beauty as g
        if czytaj(SN / 'schema-faq-oc-beauty.json') != g.schema_faq_text():
            blad('schema-faq-oc-beauty.json ≠ FAQ z faq-oc-beauty.json (uruchom gen_oc_beauty.py)')
    except Exception as e:  # generator w trakcie zmian – sam plik i tak sprawdzamy niżej
        blad('gen_oc_beauty.py: nie da się zbudować FAQ do porównania (%s: %s)' % (type(e).__name__, e))
    faq = norm(' '.join(q['acceptedAnswer']['text'] for q in json_plik(SN / 'schema-faq-oc-beauty.json')['mainEntity']))
    for o in ('„%s” (%s)' % (l1['nazwa'], pozycji(LICZBA['lista-1'])), '„%s” (%s)' % (l2['nazwa'], pozycji(LICZBA['lista-2'])),
              '„%s” (%s)' % (l3['nazwa'], pozycji(LICZBA['lista-3'])), '(%s)' % pozycji(LICZBA['ankieta']), '(%d)' % WSPOLNE):
        if o not in faq:
            blad('schema-faq-oc-beauty.json: brak „%s”' % o)
    # schema-produkt
    sp = json_plik(SN / 'schema-produkt-oc-beauty.json')['offers']
    st = [v for k in T['kategorie'] for v in k['skladka'].values()]
    # Q14 (D48): oferta wariantu bez działalności gospodarczej (jedna składka, jedna suma) też jest w AggregateOffer – lowPrice = 350
    for pole, oczekiwane in (('lowPrice', min(st + [T['bez_dzialalnosci']['skladka']])), ('highPrice', max(st)),
                             ('offerCount', len(T['kategorie']) * len(T['sumy']) + 1)):
        if sp.get(pole) != oczekiwane:
            blad('schema-produkt-oc-beauty.json: offers.%s = %s, z taryfy %s' % (pole, sp.get(pole), oczekiwane))
    for o in ('25%', '92 zł'):
        if o not in norm(sp['description']):
            blad('schema-produkt-oc-beauty.json: offers.description bez „%s”' % o)
    # opis usługi wymienia wszystkie listy programu – także listę nr 3 (Q1, 18.11.2026; brzmienie jak w faq-oc-beauty.json)
    LISTY_OPIS = 'listy zabiegów nr 1 i nr 2 w brzmieniu Aneksu nr 5 oraz lista nr 3 – podologia (Aneks nr 5 jej nie zmienił)'
    if LISTY_OPIS not in norm(json_plik(SN / 'schema-produkt-oc-beauty.json')['description']):
        blad('schema-produkt-oc-beauty.json: description bez listy nr 3 („%s”) – Q1' % LISTY_OPIS)
    if LISTY_OPIS not in norm(czytaj(SN / 'faq-oc-beauty.json')):
        blad('faq-oc-beauty.json: brak zdania o listach nr 1–3 („%s”) – Q1' % LISTY_OPIS)
    # słownik
    sl = {h['id']: h for h in json_plik(SN / 'slownik.json')['hasla']}
    if 'grupa-ryzyka' in sl:
        blad('slownik.json: hasło grupa-ryzyka nadal istnieje (D43)')
    if sl.get('rodzaj-dzialalnosci', {}).get('dawne_id') != ['grupa-ryzyka']:
        blad('slownik.json: hasło rodzaj-dzialalnosci bez dawne_id ["grupa-ryzyka"] (stare odnośniki #haslo-grupa-ryzyka)')
    d = norm(sl.get('lista-zabiegow-programu', {}).get('definicja', ''))
    for o in ('„%s” (%s)' % (l1['nazwa'], pozycji(LICZBA['lista-1'])), '„%s” (%s)' % (l2['nazwa'], pozycji(LICZBA['lista-2'])),
              '„%s” (%s)' % (l3['nazwa'], pozycji(LICZBA['lista-3'])), '(%s)' % pozycji(LICZBA['ankieta'])):
        if o not in d:
            blad('slownik.json: hasło lista-zabiegow-programu – brak „%s”' % o)
    for h in sl.values():
        for z in h.get('zobacz_tez', []):
            if z not in sl:
                blad('slownik.json[%s]: zobacz_tez → nieistniejące hasło %s' % (h['id'], z))
        for g_ in h.get('gdzie', []):
            if re.search(r'#grupa-\d', g_['strona']):
                blad('slownik.json[%s]: odnośnik do dawnej kotwicy %s' % (h['id'], g_['strona']))
    # lead-schema.ts (rozdz. 5, K10)
    ts = czytaj(SN / 'lead-schema.ts')

    def enum(nazwa):
        m = re.search(r'export const %s = z\.enum\(\[([^\]]*)\]\)' % nazwa, ts)
        return re.findall(r'"([^"]+)"', m.group(1)) if m else None
    # runda 3 weryfikacji: enum Profession obejmuje wszystkie publikowane profile /dla-kogo/* (lead z /dla-kogo/masazysta odrzucony przez
    # z.enum – błąd z rundy 2), lista zawodów w quizie (06, pytanie 4) i odnośniki /dla-kogo/* w stopkach stron v3 – 8 profili
    brak_prof = profession_bez_dla_kogo(ts)
    if brak_prof:
        blad('lead-schema.ts: Profession bez slugów /dla-kogo/: %s' % ', '.join(brak_prof))
    # test mutacyjny: enum bez „masazysta” musi dać błąd
    if profession_bez_dla_kogo(re.sub(r'"masazysta",\s*', '', ts)) != ['masazysta']:
        blad('test mutacyjny Profession: enum bez „masazysta” nie dał błędu')
    zawody_quiz = {'kosmetolog': 'kosmetolog', 'linergistka': 'linergistka', 'stylistka-paznokci': 'stylistka paznokci', 'fryzjer': 'fryzjer',
                   'podolog': 'podolog', 'tatuazysta': 'tatuażysta', 'trycholog': 'trycholog', 'masazysta': 'masażysta'}
    assert set(zawody_quiz) == set(DLA_KOGO)
    w4 = [l for l in czytaj(K / '06-lead-magnety-lejki-i-kampania.md').split('\n') if l.startswith('| 4 | Twój zawód')]
    if len(w4) != 1 or any(not re.search(r'(?<!\w)%s(?!\w)' % re.escape(z), w4[0]) for z in zawody_quiz.values()):
        blad('06: pytanie 4 quizu („Twój zawód”) bez wszystkich profili /dla-kogo/*: %s'
             % ', '.join(z for z in zawody_quiz.values() if not w4 or not re.search(r'(?<!\w)%s(?!\w)' % re.escape(z), w4[0])))
    for n in ('makieta-v3.html', 'oc-beauty.html', 'tax-protect.html', 'utrata-dochodu.html', 'nnw-dzieci.html', 'grupowe-ergo.html',
              'opieka-medyczna.html', 'slownik.html'):
        stopka = czytaj(K / 'design/v3' / n)
        stopka = stopka[stopka.rfind('<footer'):]
        brak = [slug for slug in DLA_KOGO if 'href="/dla-kogo/%s"' % slug not in stopka]
        if brak:
            blad('design/v3/%s: stopka bez odnośników /dla-kogo/: %s' % (n, ', '.join(brak)))
    for nazwa, oczek in (('RodzajGabinetu', [r['klucz'] for r in T['rodzaje_gabinetu']]),
                         ('LiczbaOsob', [x['klucz'] for x in T['liczba_osob']]),
                         ('KategoriaOc', [k['klucz'] for k in T['kategorie']])):
        if enum(nazwa) != oczek:
            blad('lead-schema.ts: %s = %s, taryfa (= CRM): %s' % (nazwa, enum(nazwa), oczek))
    oc = ts[ts.index('export const OcCalcInput'):ts.index('export const TaxCalcInput')] if 'export const OcCalcInput' in ts else ''
    sumy = [int(x.replace('_', '')) for x in re.findall(r'z\.literal\((\d[\d_]*)\)', oc)]
    # sumy taryfy gabinetu + jedna suma wariantu bez działalności gospodarczej (00, Q14 – taryfa-oc-beauty.json → bez_dzialalnosci)
    BD = T['bez_dzialalnosci']
    if sumy != T['sumy'] + [BD['suma']]:
        blad('lead-schema.ts: sumy w OcCalcInput %s ≠ taryfa %s + suma wariantu bez działalności %s' % (sumy, T['sumy'], BD['suma']))
    m = re.search(r'const SUMA_BEZ_DZIALALNOSCI = ([\d_]+);', ts)
    if enum('WariantOc') != ['gabinet', BD['klucz']] or not m or int(m.group(1).replace('_', '')) != BD['suma']:
        blad('lead-schema.ts: WariantOc %s albo SUMA_BEZ_DZIALALNOSCI ≠ taryfa (gabinet, %s, suma %s – 00, Q14)' % (enum('WariantOc'), BD['klucz'], BD['suma']))
    for o in ('variant: WariantOc.default("gabinet")', 'if (v.variant === "bez_dzialalnosci")', '"outside_variant"', 'notatka_dla_doradcy',
              'BEZ kluczy rodzaje, osoby'):
        if o not in ts:
            blad('lead-schema.ts: bez „%s” (wariant bez działalności gospodarczej – 00, Q14; lead do CRM bez rodzajów, osób i kategorii)' % o)
    for o in ('teamSize: LiczbaOsob.optional()', 'sumInsured: z.union', 'surveyProcedureIds', 'z.enum(ANKIETA_IDS)',
              'z.enum(LISTY_IDS)', 'if (v.surveyProcedureIds.length > 0) return;', 'v.teamSize !== "9+"'):
        if o not in oc:
            blad('lead-schema.ts: OcCalcInput bez „%s” (rozdz. 5, K10: pola opcjonalne przy wycenie indywidualnej)' % o)
    for k, v in T['komunikaty_brakow'].items():
        if k in ('rodzaje', 'osoby', 'suma') and '"%s"' % v not in oc:
            blad('lead-schema.ts: komunikat braku „%s” inny niż w taryfa-oc-beauty.json' % v)
    for o in ('"survey_procedures"', '"team_over_8"'):
        if o not in ts:
            blad('lead-schema.ts: QuoteResult bez powodu %s' % o)
    for o in ('riskGroup', 'risk_group_4', '.max(117)'):
        if o in ts:
            blad('lead-schema.ts: dawny element „%s”' % o)
    # schema.sql
    sql = czytaj(SN / 'schema.sql')
    kod = '\n'.join(l for l in sql.split('\n') if not l.lstrip().startswith('--'))
    m = re.search(r"category\s+text not null check \(category in \(([^)]*)\)\)", kod)
    if not m or re.findall(r"'([^']+)'", m.group(1)) != [k['klucz'] for k in T['kategorie']]:
        blad('schema.sql: pricing_oc_tiers.category – CHECK inny niż klucze kategorii z taryfy')
    for kol, oczek in (('legal_protection_addon', '%.2f' % T['ochrona_prawna']['skladka']),
                       ('legal_protection_limit', str(T['ochrona_prawna']['limit'])),
                       ('team_6_8_surcharge', '%.2f' % T['doplata_6_8_osob'])):
        m = re.search(r'%s\s+\w+(?:\(\d+,\d+\))?\s+not null default ([\d.]+)' % kol, kod)
        if not m or m.group(1) != oczek:
            blad('schema.sql: pricing_oc_params.%s – domyślnie %s, taryfa %s' % (kol, m.group(1) if m else 'brak', oczek))
    if re.search(r'\brisk_group\b', kod) or 'riskGroup' in kod:
        blad('schema.sql: dawna kolumna risk_group / riskGroup poza opisem migracji')
    # wariant bez działalności gospodarczej (00, Q14): cena i suma w cenniku (publiczne kolumny pricing_oc_params) = taryfa
    for kol, oczek in (('no_business_annual_premium', '%.2f' % BD['skladka']), ('no_business_sum_insured', str(BD['suma']))):
        m = re.search(r'%s\s+\w+(?:\(\d+,\d+\))?\s+default ([\d.]+)' % kol, kod)
        if not m or m.group(1) != oczek:
            blad('schema.sql: pricing_oc_params.%s – domyślnie %s, taryfa (bez_dzialalnosci) %s' % (kol, m.group(1) if m else 'brak', oczek))
    if 'Migracja z wcześniejszej wersji' not in sql:
        blad('schema.sql: brak opisu migracji tabel cennika OC (D43)')
    # strefa-klienta.sql
    sk = czytaj(SN / 'strefa-klienta.sql')
    kod = '\n'.join(l for l in sk.split('\n') if not l.lstrip().startswith('--'))
    m = re.search(r"oc_rodzaje\s+text\[\] check \(oc_rodzaje <@ array\[([^\]]*)\]", kod)
    if not m or re.findall(r"'([^']+)'", m.group(1)) != [r['klucz'] for r in T['rodzaje_gabinetu']]:
        blad('strefa-klienta.sql: oc_rodzaje – CHECK inny niż rodzaje działalności z taryfy')
    m = re.search(r"oc_kategoria\s+text check \(oc_kategoria in \(([^)]*)\)\)", kod)
    if not m or re.findall(r"'([^']+)'", m.group(1)) != [k['klucz'] for k in T['kategorie']]:
        blad('strefa-klienta.sql: oc_kategoria – CHECK inny niż klucze kategorii z taryfy')
    m = re.search(r"oc_team_size_band\s+text check \(oc_team_size_band in \(([^)]*)\)\)", kod)
    if not m or re.findall(r"'([^']+)'", m.group(1)) != [x['klucz'] for x in T['liczba_osob']]:
        blad('strefa-klienta.sql: oc_team_size_band – wartości inne niż liczba_osob z taryfy')
    # wariant bez działalności gospodarczej (00, Q14): oc_wariant, suma 50 000 zł tylko w tym wariancie, bez rodzajów i kategorii
    m = re.search(r"oc_wariant\s+text check \(oc_wariant in \(([^)]*)\)\)", kod)
    if not m or re.findall(r"'([^']+)'", m.group(1)) != ['gabinet', BD['klucz']]:
        blad('strefa-klienta.sql: oc_wariant – CHECK inny niż gabinet / %s (00, Q14)' % BD['klucz'])
    m = re.search(r"oc_sum_insured\s+integer check \(oc_sum_insured in \(([^)]*)\)\)", kod)
    if not m or sorted(int(x) for x in re.findall(r'\d+', m.group(1))) != sorted(T['sumy'] + [BD['suma']]):
        blad('strefa-klienta.sql: oc_sum_insured – CHECK ≠ sumy taryfy + suma wariantu bez działalności')
    if 'constraint client_policies_oc_wariant' not in kod or "oc_sum_insured is not distinct from %d" % BD['suma'] not in kod:
        blad('strefa-klienta.sql: brak CHECK client_policies_oc_wariant albo sumy wariantu w client_policies_oc_taryfa (00, Q14)')
    # CHECK taryfy: cardinality(NULL) to NULL, a CHECK z wynikiem NULL przepuszcza wiersz – stąd coalesce (sprawdzone na PostgreSQL 16)
    if 'coalesce(cardinality(oc_rodzaje), 0) > 0' not in kod:
        blad('strefa-klienta.sql: CHECK client_policies_oc_taryfa bez coalesce(cardinality(oc_rodzaje), 0) – polisa bez rodzajów przeszłaby')
    for o in ('oc_risk_groups', 'oc_tariff_group', "'do-5'"):
        if o in kod:
            blad('strefa-klienta.sql: dawny element %s poza opisem migracji' % o)
    if kod.count('oc_rodzaje, oc_kategoria') != 3 or kod.count('oc_wariant, oc_rodzaje, oc_kategoria') != 3 or kod.count('oc_zabiegi_ankieta') < 4:
        blad('strefa-klienta.sql: granty kolumnowe client_policies bez nowych kolumn OC (sekcja 8.3)')
    if not re.search(r'Migracja kolumn OC.*?NIE są przenoszone automatycznie', sk, re.S):
        blad('strefa-klienta.sql: brak opisu migracji kolumn OC bez automatycznego mapowania grup (K17)')
    # dokument 02 – kopie snippetów
    d02 = czytaj(K / '02-architektura-i-bezpieczenstwo.md')
    for plik, poczatek, jezyk in (('lead-schema.ts', '// packages/schemas/lead.ts', 'ts'), ('schema.sql', '-- Higiena uprawnień', 'sql')):
        m = re.search(r'```%s\n(%s.*?)\n```' % (jezyk, re.escape(poczatek)), d02, re.S)
        if not m:
            blad('02: brak bloku ```%s z kopią snippets/%s' % (jezyk, plik))
        elif m.group(1).rstrip('\n') != czytaj(SN / plik).rstrip('\n'):
            blad('02: blok ```%s ≠ snippets/%s (kopia w dokumencie nieaktualna)' % (jezyk, plik))
    # reguła kategorii D45 (decyzja zleceniodawcy 16.11.2026): bez opisów reguły sprzed D45 i przykładów „rodzaj z listy nr 1 razem
    # z rodzajem z listy nr 2 → taryfa inna niż pełna” – w tekstach publikowanych i w dokumentach 00–14, 13/*, do-crm/* (w dokumentach
    # z pominięciem zdań o odstępstwie od CRM i stanie sprzed D45: „CRM”, „D45”, „odstęp”, „dziś”, „sprzed”, „kategoriaZRodzajow”)
    test_mutacje_d45()
    for b in sprawdz_d45(teksty_reguly_d45()):
        blad(b)
    # 00 – D43, D45 i rejestr Q1–Q15
    d00 = czytaj(K / '00-koncepcja-portalu-beautypolisa.md')
    if not re.search(r'^\| D43 \|', d00, re.M):
        blad('00: brak decyzji D43 w tabeli decyzji')
    m45 = re.search(r'^\| D45 \|.*$', d00, re.M)
    if not m45 or 'kategoriaZRodzajow' not in m45.group(0) or 'odstępstw' not in m45.group(0).lower():
        blad('00: brak decyzji D45 (reguła kategorii, odstępstwo od kategoriaZRodzajow w CRM) w tabeli decyzji')
    m43 = re.search(r'^\| D43 \|.*$', d00, re.M)
    if m43 and 'D45' not in m43.group(0):
        blad('00: D43 lit. d (reguła kategorii) bez oznaczenia, że zmieniła ją D45')
    for q in range(1, 14):
        if not re.search(r'^\| Q%d \|' % q, d00, re.M):
            blad('00: brak pytania Q%d (OC po Aneksie nr 5) w rejestrze otwartych spraw (wiersz „| Q%d |”)' % (q, q))
    m = re.search(r'^\| Q3 \|.*$', d00, re.M)
    if m and 'rozstrzygnięte' not in m.group(0).lower():
        blad('00: Q3 nie jest oznaczone jako rozstrzygnięte (decyzja zleceniodawcy z 14.11.2026)')
    # D47 (zasada jednej listy) i Q2 (rodzaj działalności a listy – wariant A) – decyzje zleceniodawcy z 18.11.2026
    m47 = re.search(r'^\| D47 \|.*$', d00, re.M)
    if not m47 or 'z JEDNEJ listy' not in m47.group(0) or 'podpowiedzList' not in m47.group(0):
        blad('00: brak decyzji D47 (zasada jednej listy, cytat zleceniodawcy, podpowiedź OcSkladka.podpowiedzList) w tabeli decyzji')
    for b in historia_d47(d00):
        blad(b)
    m = re.search(r'^\| Q2 \|.*$', d00, re.M)
    if m and 'rozstrzygnięte 18.11.2026' not in m.group(0).lower():
        blad('00: Q2 nie jest oznaczone jako rozstrzygnięte 18.11.2026 (wariant A: lista nr 1 – gabinet kosmetyczny, salon fryzjerski, salon masażu)')
    # Q1 (lista podologiczna obowiązuje – lista nr 3 z Załącznika nr 3) i Q4 („Metaterapia” → „Mezoterapia” z przypisem) – 18.11.2026
    for q, slowa in (('Q1', ('Załącznik nr 3', '41')), ('Q4', ('Mezoterapia', 'Metaterapia'))):
        m = re.search(r'^\| %s \|.*$' % q, d00, re.M)
        if not m or 'rozstrzygnięte 18.11.2026' not in m.group(0).lower() or not all(x in m.group(0) for x in slowa):
            blad('00: %s nie jest oznaczone jako rozstrzygnięte 18.11.2026 (z %s)' % (q, ', '.join(slowa)))
    # Q5 (Aneks nr 5 od zleceniodawcy, decyzje a–c z 21.12.2026) i Q14 (Aneks nr 5 pkt 3 – wariant bez działalności; rozstrzygnięte 21.12.2026 – część I)
    m = re.search(r'^\| Q5 \|.*$', d00, re.M)
    if not m or 'rozstrzygnięte 21.12.2026' not in m.group(0).lower() or not all(
            x in m.group(0) for x in ('aneks-5-wa50-003353-24-a.json', 'nazwa_crm', 'WYJATKI_ANEKS', 'Q14', 'Strefie Klienta')):
        blad('00: Q5 nie jest oznaczone jako rozstrzygnięte 21.12.2026 (wyciąg Aneksu, nazwa_crm, WYJATKI_ANEKS, Q14, ankieta w Strefie Klienta)')
    if not m or '(c) wdrożone 21.12.2026' not in m.group(0) or 'w kolejnym etapie**' in m.group(0) or 'client-forms' not in m.group(0):
        blad('00: Q5 c nie jest oznaczone jako wdrożone 21.12.2026 (pusty wzór ankiety w Strefie, kubełek client-forms)')
    m = re.search(r'^\| Q14 \|.*$', d00, re.M)
    if not m or 'pkt 3' not in m.group(0):
        blad('00: brak pytania Q14 (Aneks nr 5 pkt 3 – wariant bez działalności gospodarczej; rozstrzygnięcie 21.12.2026 – część I)')
    # Q15 (poprawki po weryfikacji Q5, 21.12.2026): potoczne nazwy zabiegów (np. „botoks” → poz. h) – pytanie do zleceniodawcy,
    # do odpowiedzi bez synonimów (D29, D41) i z niekategorycznym komunikatem braku wyniku
    m = re.search(r'^\| Q15 \|.*$', d00, re.M)
    if not m or not all(x in m.group(0) for x in ('botoks', 'D29', 'Zabieg może być na liście pod inną nazwą')):
        blad('00: brak pytania Q15 (potoczne nazwy zabiegów w wyszukiwarce: „botoks”, bez synonimów – D29, komunikat braku wyniku)')
    m43 = re.search(r'^\| D43 \|.*$', d00, re.M)
    if m43 and ('Q5 a' not in m43.group(0) or 'nazwa_crm' not in m43.group(0)):
        blad('00: D43 lit. b bez zmiany z 21.12.2026 (Q5 a – brzmienie a–h z Aneksu nr 5, nazwa_crm do CRM)')
    m43 = re.search(r'^\| D43 \|.*$', d00, re.M)
    if m43 and ('Załącznik nr 3' not in m43.group(0) or 'błędn' not in m43.group(0)):
        blad('00: D43 lit. c bez poprawki z 18.11.2026 (lista nr 3 obowiązuje; błędne założenie z 15.11.2026 zaznaczone)')


# ------------------------------------------------------------------ I. wariant bez działalności gospodarczej (Q14 rozstrzygnięte 21.12.2026, D48)
BDZ = T['bez_dzialalnosci']
OD_OC, OD_GABINETU = ot.SKLADKA_OD_OC, ot.SKLADKA_OD_GABINETU          # 350 / 400 (taryfa-oc-beauty.json)
RE_OD = re.compile(r'\bod\s+(\d{1,3}(?: \d{3})*)\s*zł')
BLOKI_TEKSTU = (r'p|li|div|td|th|tr|section|article|h[1-6]|summary|details|header|footer|nav|ul|ol|table|caption|dl|button|figure|aside|'
                r'main|form|fieldset|legend|label|option|select|dialog|br')
# cytaty decyzji zleceniodawcy z 21.12.2026 – w 00, Q14 (dosłownie)
CYTATY_Q14 = ('Pełny wariant – podam taryfę', '350 zł rocznie, suma gwarancyjna 50.000 zł', 'mogą dokupić do tych 350 zł',
              'Jak w OC gabinetu: 92 zł', 'Listy nr 1 i 2', 'Pierwsze pytanie')


def segmenty_tekstu(t, html_=True, srednik=True):
    """Tekst → segmenty: HTML – widoczny tekst (bez komentarzy, script, style) podzielony na granicach elementów blokowych, potem ';'
    (srednik=False – bez podziału na ';'); tekst zwykły – wiersze i ';'. Para dt/dd (np. liczby w hero) – jeden segment „etykieta wartość”
    (poprawki po weryfikacji Q14: wcześniej „…rocznieod 400 zł” bez odstępu – „od N zł” w dd nie było sprawdzane). Twarde spacje, encje
    i łączniki słów (U+2060) znormalizowane."""
    if html_:
        t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
        t = re.sub(r'<(script|style|template)\b.*?</\1>', ' ', t, flags=re.S | re.I)
        t = re.sub(r'</dt>', ' ', t, flags=re.I)
        t = re.sub(r'</?(?:%s)\b[^>]*>' % BLOKI_TEKSTU, '\n', t, flags=re.I)
        t = re.sub(r'<[^>]+>', '', t)
        t = html_unescape(t)
    t = t.replace(NB, ' ').replace('\u2060', '').replace('\u202f', ' ')
    return [re.sub(r'\s+', ' ', x).strip() for x in re.split(r'[\n;]' if srednik else r'\n', t) if x.strip()]


# Q14 – poprawki po weryfikacji (uwaga 4): ścieżka zakupu OC. Obietnica e-maila z osobistym linkiem do APK i wniosku (segment z „link”,
# APK / analizą potrzeb i czasownikiem obietnicy albo „e-mail”) tylko przy OC gabinetu – segment mówi o gabinecie; wyjątek: zdania
# o ankiecie a–h (sposób wypełnienia ankiety w wariancie – 00 Q14 (7), otwarte). Strony publiczne (bez Strefy Klienta), llms.txt, słownik.
RE_LINK_APK = re.compile(r'\blink', re.I)
RE_APK = re.compile(r'APK|analiz\w* potrzeb')
RE_OBIETNICA = re.compile(r'prześle|wyśle|wysyła|wypełniasz|wypełnisz|podasz|e-?mail', re.I)


def obietnice_apk(nazwa, segmenty):
    out = []
    for sg in segmenty:
        if RE_LINK_APK.search(sg) and RE_APK.search(sg) and RE_OBIETNICA.search(sg) and not re.search(r'[Gg]abinet|ankiet', sg):
            out.append('%s: e-mail / osobisty link do APK i wniosku bez wskazania OC gabinetu – w wariancie bez działalności gospodarczej '
                       'doradca kontaktuje się i prowadzi wniosek (CRM wariantu nie zna – 00 Q14 (7)): „%s”' % (nazwa, sg[:180]))
    return out


# 00 – Q14 i D48: pod „decyzjami zleceniodawcy” tylko cytaty decyzji z 21.12.2026 i ich bezpośrednia treść; wnioski robocze portalu
# (uwaga 6 weryfikacji) – w części „Wariant roboczy portalu (wnioski, nie decyzje zleceniodawcy)”
ZNACZNIK_ROBOCZY = '**Wariant roboczy portalu (wnioski, nie decyzje zleceniodawcy):**'
ROBOCZE_00 = ('zaznaczona domyślnie', 'ścieżka gabinetu bez zmian', 'bez dodatkowych warunków kwalifikacji', 'neutralne odesłanie',
              'bez dopłaty za 6–8 osób')


def ceny_oc(nazwa, segmenty, oc_kontekst=True, historia=False):
    """Q14 (3/3): twierdzenia „od N zł” o OC. „od 400 zł” (najniższa stawka gabinetu) tylko w segmencie, który mówi o gabinecie;
    w segmencie o OC (\bOC\b) – tylko „od 350 zł” (najniższa składka OC: wariant bez działalności) albo „od 400 zł” przy gabinecie."""
    out = []
    for sg in segmenty:
        for m in RE_OD.finditer(sg):
            n = int(m.group(1).replace(' ', ''))
            gab = re.search(r'[Gg]abinet', sg)
            if historia and (re.search(r'wcześniej|dawn|do 21\.12\.2026|sprzed', sg)        # dokumenty: opis stanu sprzed D48
                             or re.search(r'„[^”]*$', sg[:m.start()])):                       # albo wzmianka w cudzysłowie
                continue
            if n == OD_GABINETU and not gab:
                out.append('%s: „od %d zł” bez wskazania OC gabinetu – najniższa składka OC to %d zł (Q14, D48): „%s”' % (nazwa, n, OD_OC, sg[:160]))
            elif oc_kontekst and re.search(r'\bOC\b', sg) and n not in (OD_OC, OD_GABINETU):
                out.append('%s: „od %d zł” przy OC – najniższa składka OC %d zł, OC gabinetu %d zł (taryfa): „%s”' % (nazwa, n, OD_OC, OD_GABINETU, sg[:160]))
    return out


def data_gen_oc(nazwa, t, minimum):
    """Elementy data-gen z oc_taryfa.DATA_GEN = taryfa (tekst po rozwinięciu encji); minimum = {klucz: liczba}."""
    out = []
    for k in ot.DATA_GEN:
        tr = re.findall(r'<([a-z]+) data-gen="%s"[^>]*>(.*?)</\1>' % re.escape(k), t, re.S)
        for _, w in tr:
            if html_unescape(w) != ot.tekst_data_gen(k):
                out.append('%s: data-gen="%s" = „%s”, z taryfy „%s” (oc_taryfa.DATA_GEN)' % (nazwa, k, html_unescape(w).replace(NB, ' '),
                                                                                             ot.tekst_data_gen(k).replace(NB, ' ')))
        if len(tr) < minimum.get(k, 0):
            out.append('%s: za mało elementów data-gen="%s" (%d, minimum %d)' % (nazwa, k, len(tr), minimum[k]))
    return out


def tekst_tabeli_wariantu(t):
    """Tekst tabeli wariantu (div.tariff-bd) albo None."""
    m = re.search(r'<div class="table-scroll tariff-bd"[^>]*>(.*?)</div>', t, re.S)
    return ' '.join(segmenty_tekstu(m.group(1))) if m else None


def sprawdz_bez_dzialalnosci(strony, snip, d00):
    """Część I (Q14, D48). strony – {ścieżka względem design/v3: HTML}, snip – {plik snippets: tekst}, d00 – tekst 00. Zwraca błędy."""
    out = []
    cena = ot.ZDANIE_CENY_BEZ_DZIALALNOSCI          # „350 zł rocznie, suma gwarancyjna 50 000 zł”
    razem = '%d zł' % ot.KWOTA_BEZ_DZIALALNOSCI_OP   # „442 zł”
    nazwa_w = BDZ['nazwa']
    # (1) twierdzenia „od N zł” o OC – wszystkie strony makiet i teksty publikowane
    for n, t in strony.items():
        out += ceny_oc('design/v3/' + n, segmenty_tekstu(t))
    for n in ('llms.txt',):
        out += ceny_oc(n, segmenty_tekstu(snip[n], html_=False))
    for n in ('slownik.json', 'schema-faq-oc-beauty.json', 'schema-produkt-oc-beauty.json'):
        out += ceny_oc(n, [x for v in napisy(json.loads(snip[n]), pomin=('$comment',)) for x in segmenty_tekstu(v[1], html_=False)])
    # (2) strony = taryfa: data-gen, tabela wariantu, FAQ, zasady pod listami, JSON-LD
    oc, mk, dp = strony.get('oc-beauty.html', ''), strony.get('makieta-v3.html', ''), strony.get('design-preview.html', '')
    out += data_gen_oc('oc-beauty.html', oc, {'oc-od': 2, 'oc-gabinet-od': 1, 'oc-sumy': 1, 'bd-cena': 1})
    out += data_gen_oc('makieta-v3.html', mk, {'oc-od': 1, 'oc-od-kwota': 1, 'oc-gabinet-od': 2, 'oc-sumy-gabinet': 1, 'bd-cena': 1, 'bd-ochrona': 1})
    for n, t in (('oc-beauty.html', oc), ('makieta-v3.html', mk), ('design-preview.html', dp)):
        tb = tekst_tabeli_wariantu(t)
        ocz = [nazwa_w, ot.suma_pelna(BDZ['suma']).replace(NB, ' '), '%d zł' % BDZ['skladka'], razem]
        if tb is None or not all(o in tb.replace('/ ', '/') for o in ocz):
            out.append('%s: tabela wariantu bez działalności (div.tariff-bd) bez nazwy, sumy, składki albo kwoty z ochroną prawną z taryfy (%s)'
                       % (n, ', '.join(ocz)))
    oc_txt = ' '.join(segmenty_tekstu(oc))
    hero = re.search(r'<section class="[^"]*page-hero[^"]*".*?</section>', oc, re.S)
    if not hero or ot.DLA_KOGO_BEZ_DZIALALNOSCI.lower() not in ' '.join(segmenty_tekstu(hero.group(0))).lower():
        out.append('oc-beauty.html: hero bez „%s” (dla kogo jest wariant – słowa Aneksu nr 5 pkt 3)' % ot.DLA_KOGO_BEZ_DZIALALNOSCI)
    if ot.PYTANIE_FAQ_BEZ_DZIALALNOSCI not in oc_txt or ot.regula_bez_dzialalnosci() not in oc_txt:
        out.append('oc-beauty.html: brak pytania FAQ o wariant bez działalności albo zdania o wariancie w zasadach pod listami (oc_taryfa)')
    ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', oc, re.S)
    try:
        sv = [x for b in ld for x in json.loads(b.replace('<\\/', '</')).get('@graph', []) if x.get('@type') == 'Service']
    except ValueError:
        sv = []
    if not sv or sv[0].get('offers', {}).get('lowPrice') != OD_OC:
        out.append('oc-beauty.html: JSON-LD Service offers.lowPrice ≠ %d (najniższa składka OC – wariant bez działalności, D48)' % OD_OC)
    # (2a) Q14 (8) – decyzja zleceniodawcy z 21.12.2026 „zostaje 400”: hero strony głównej mówi do salonów – lead i liczby (dl.figures) to
    # wyłącznie OC gabinetu, bez najniższej składki OC (wariant bez działalności). Poprawki po weryfikacji: FAQ „Od czego zależy
    # składka OC?” – ochrona prawna wariantu jednoznacznie („+92 zł rocznie, razem 442 zł”, nie „tyle samo” – uwaga 5)
    hm = re.search(r'<section class="scene scene--hero hero".*?</section>', mk, re.S)
    fig = re.search(r'<dl class="figures">(.*?)</dl>', hm.group(0), re.S) if hm else None
    if not fig or set(re.findall(r'data-gen="([\w-]+)"', fig.group(1))) != {'oc-gabinet-od', 'oc-sumy-gabinet'} \
            or any('gabinet' not in dt for dt in re.findall(r'<dt>([^<]*OC[^<]*|Sumy[^<]*)</dt>', fig.group(1))):
        out.append('makieta-v3.html: liczby w hero (mówi do salonów) nie są liczbami OC gabinetu (data-gen oc-gabinet-od, oc-sumy-gabinet, '
                   'etykiety „… gabinetu”) – decyzja „zostaje 400”, 00 Q14 (8)')
    lead_h = re.search(r'<p class="lead">(.*?)</p>', hm.group(0), re.S) if hm else None
    lead_t = ' '.join(segmenty_tekstu(lead_h.group(1))) if lead_h else ''
    if not re.match(r'OC gabinetu\b', lead_t) or 'od %d zł' % OD_GABINETU not in lead_t \
            or re.findall(r'data-gen="([\w-]+)"', lead_h.group(1)) != ['oc-gabinet-od']:
        out.append('makieta-v3.html: lead hero nie mówi wyłącznie o OC gabinetu („OC gabinetu … od %d zł rocznie.”, data-gen oc-gabinet-od) – '
                   'decyzja „zostaje 400”, 00 Q14 (8): „%s”' % (OD_GABINETU, lead_t[:160]))
    hero_t = ' '.join(segmenty_tekstu(hm.group(0))) if hm else ''
    if re.search(r'\b%d\b' % OD_OC, hero_t) or (hm and re.search(r'data-gen="(?:oc-od|oc-od-kwota|oc-sumy|bd-[\w-]+)"', hm.group(0))):
        out.append('makieta-v3.html: hero z najniższą składką OC (%d zł – wariant bez działalności gospodarczej) – decyzja „zostaje 400”, 00 Q14 (8)'
                   % OD_OC)
    fq_oc = re.search(r'<summary>Od czego zależy składka OC\?</summary>(.*?)</details>', mk, re.S)
    fq_oc = ' '.join(segmenty_tekstu(fq_oc.group(1))) if fq_oc else ''
    if 'tyle samo' in fq_oc or ot.ZDANIE_OCHRONY_BEZ_DZIALALNOSCI not in fq_oc:
        out.append('makieta-v3.html: FAQ „Od czego zależy składka OC?” – ochrona prawna wariantu nie zdaniem z oc_taryfa (+%d zł rocznie, razem %s)'
                   % (T['ochrona_prawna']['skladka'], razem))
    # (2b) ścieżka zakupu (uwaga 4): obietnica linku do APK tylko przy OC gabinetu; wariant – kontakt doradcy; krok 1 – pierwsze pytanie
    for n, t in strony.items():
        if not n.startswith('strefa/'):
            out += obietnice_apk('design/v3/' + n, segmenty_tekstu(t, srednik=False))
    out += obietnice_apk('llms.txt', segmenty_tekstu(snip['llms.txt'], html_=False, srednik=False))
    out += obietnice_apk('slownik.json', [v[1] for v in napisy(json.loads(snip['slownik.json']), pomin=('$comment',))])
    pyt_zal = 'czy prowadzisz działalność gospodarczą'
    sciezki = (('oc-beauty.html #jak-kupic', re.search(r'<section[^>]* id="jak-kupic".*?</section>', oc, re.S), True),
               ('makieta-v3.html #jak-to-dziala', re.search(r'<section[^>]* id="jak-to-dziala".*?</section>', mk, re.S), True),
               ('makieta-v3.html FAQ „Jakie dane i dokumenty przygotować do wniosku?”',
                re.search(r'<summary>Jakie dane i&nbsp;dokumenty przygotować do wniosku\?</summary>.*?</details>', mk, re.S), False),
               ('makieta-v3.html #lead-next', re.search(r'<p class="lead-next" id="lead-next">.*?</p>', mk, re.S), False),
               ('design-preview.html (kroki „Jak to działa”)', re.search(r'<ol class="steps">.*?</ol>', dp, re.S), True))
    for n, m, krok1 in sciezki:
        sg = segmenty_tekstu(m.group(0), srednik=False) if m else []
        if not any('bez działalności gospodarczej' in x and 'poprowadzi wniosek' in x for x in sg):
            out.append('%s: brak zdania o wariancie bez działalności gospodarczej (doradca skontaktuje się i poprowadzi wniosek – oc_taryfa '
                       'ZAKUP_BEZ_DZIALALNOSCI)' % n)
        k1 = re.search(r'<li class="step[^"]*">.*?</li>', m.group(0), re.S) if m else None   # krok 1 ścieżki zakupu
        if krok1 and not (k1 and pyt_zal in ' '.join(segmenty_tekstu(k1.group(0))).lower()):
            out.append('%s: krok 1 ścieżki zakupu bez pierwszego pytania „%s” (D48)' % (n, ot.PYTANIE_DZIALALNOSC))
    ll_oc = [x for x in snip['llms.txt'].split('\n') if x.startswith('- OC dla branży beauty: kalkulator')]
    if len(ll_oc) != 1 or ot.PYTANIE_DZIALALNOSC not in ll_oc[0] or 'w wariancie bez działalności gospodarczej doradca' not in ll_oc[0]:
        out.append('llms.txt: ścieżka zakupu OC bez pierwszego pytania albo bez zdania o wariancie bez działalności gospodarczej (doradca)')
    # (3) snippets: llms.txt, FAQPage, schema produktu, słownik
    ll = ' '.join(segmenty_tekstu(snip['llms.txt'], html_=False))
    for o in (cena, 'razem ' + razem, ot.PYTANIE_DZIALALNOSC, nazwa_w, 'Najniższa składka OC w programie: %d zł rocznie' % OD_OC):
        if o not in ll:
            out.append('llms.txt: brak „%s” (wariant bez działalności – taryfa, oc_taryfa)' % o)
    fq = json.loads(snip['schema-faq-oc-beauty.json'])
    pyt = {q['name']: q['acceptedAnswer']['text'] for q in fq.get('mainEntity', [])}
    if ot.PYTANIE_FAQ_BEZ_DZIALALNOSCI not in pyt or cena not in pyt.get(ot.PYTANIE_FAQ_BEZ_DZIALALNOSCI, ''):
        out.append('schema-faq-oc-beauty.json: brak pytania „%s” z ceną wariantu' % ot.PYTANIE_FAQ_BEZ_DZIALALNOSCI)
    sp = json.loads(snip['schema-produkt-oc-beauty.json'])
    if cena not in sp.get('description', '').replace(NB, ' ') or '%d zł' % BDZ['skladka'] not in sp['offers']['description']:
        out.append('schema-produkt-oc-beauty.json: opis usługi albo oferty bez wariantu bez działalności (%s)' % cena)
    sl = {h['id']: h for h in json.loads(snip['slownik.json'])['hasla']}
    if ot.suma_pelna(BDZ['suma']).replace(NB, ' ') not in sl.get('suma-gwarancyjna', {}).get('definicja', '') \
            or '%d zł' % BDZ['skladka'] not in sl.get('skladka', {}).get('przyklad', ''):
        out.append('slownik.json: hasła „Suma gwarancyjna” / „Składka” bez sumy albo składki wariantu bez działalności (taryfa)')
    # (4) Strefa Klienta: etykieta polisy wariantu (zakres = nazwa wariantu, suma, składka z ochroną prawną) – panel.html
    pn = ' '.join(segmenty_tekstu(strony.get('strefa/panel.html', '')))
    if not all(o in pn for o in (nazwa_w, ot.suma_pelna(BDZ['suma']).replace(NB, ' '), "oc_wariant = 'bez_dzialalnosci'",
                                 '%s,00 zł' % ot.KWOTA_BEZ_DZIALALNOSCI_OP)):
        out.append('strefa/panel.html: brak opisu polisy wariantu bez działalności (zakres = nazwa wariantu, suma, składka – Q14, D48)')
    # (5) 00 – Q14 rozstrzygnięte, D48, Q5 b, D43, nagłówek i wstęp do Q1–Q15 bez „czeka na taryfę”
    q14 = re.search(r'^\| Q14 \|.*$', d00, re.M)
    q = q14.group(0) if q14 else ''
    odp = q.split(' | ')[-1] if q else ''
    if not odp.startswith('**Rozstrzygnięte 21.12.2026'):
        out.append('00: Q14 nie zaczyna odpowiedzi od „**Rozstrzygnięte 21.12.2026” (decyzje zleceniodawcy z 21.12.2026)')
    for c in CYTATY_Q14:
        if '„%s”' % c not in q:
            out.append('00: Q14 bez cytatu decyzji „%s”' % c)
    for o in ('(1)', '(6)', '(7)', 'wariant roboczy', 'D48', 'inny zawód'):
        if o not in q.lower() and o not in q:
            out.append('00: Q14 bez „%s” (otwarte punkty i wariant roboczy)' % o)
    if 'czeka na taryfę' in q.split('Dawny wariant roboczy')[0]:
        out.append('00: Q14 nadal „czeka na taryfę” (poza opisem dawnego wariantu roboczego)')
    d48 = re.search(r'^\| D48 \|.*$', d00, re.M)
    for nz, wiersz in (('Q14', odp), ('D48', d48.group(0) if d48 else '')):
        if ZNACZNIK_ROBOCZY not in wiersz:
            out.append('00: %s bez części „%s”' % (nz, ZNACZNIK_ROBOCZY))
            continue
        dec, rob = wiersz.split(ZNACZNIK_ROBOCZY, 1)
        for x in ROBOCZE_00:
            if x in dec:
                out.append('00: %s – wniosek roboczy „%s” pod decyzjami zleceniodawcy (ma być w części „Wariant roboczy portalu”)' % (nz, x))
            if x not in rob:
                out.append('00: %s – w części „Wariant roboczy portalu” brak „%s”' % (nz, x))
    if not d48:
        out.append('00: brak decyzji D48 (wariant bez działalności gospodarczej) w tabeli decyzji')
    else:
        w = d48.group(0)
        for o in ('%d zł' % BDZ['skladka'], ot.suma_pelna(BDZ['suma']).replace(NB, ' '), '%d zł' % T['ochrona_prawna']['skladka'], razem,
                  ot.PYTANIE_DZIALALNOSC, nazwa_w):
            if o not in w:
                out.append('00: D48 bez „%s” (taryfa-oc-beauty.json → bez_dzialalnosci, oc_taryfa)' % o)
        if not re.search(r'\| (?:\d\d|DESIGN\.md)(?:, (?:\d\d|DESIGN\.md|do-crm))+ \|$', w):
            out.append('00: D48 bez listy dokumentów, których dotyczy (ostatnia kolumna, jak D43–D47)')
    for wz, opis in ((r'^\| Q5 \|.*$', 'Q5'), (r'^\| D43 \|.*$', 'D43'), (r'^\| Data \|.*$', 'nagłówek'),
                     (r'^\*\*OC po Aneksie nr 5 \(D43\) – pytania Q1–Q15\*\*.*$', 'wstęp do Q1–Q15')):
        m = re.search(wz, d00, re.M)
        if m and 'czeka na taryfę' in m.group(0):
            out.append('00: %s nadal z „czeka na taryfę” – Q14 rozstrzygnięte 21.12.2026' % opis)
        if not m:
            out.append('00: brak wiersza %s' % opis)
    return out


def MUTACJE_BEZ_DZIALALNOSCI(strony, snip, d00):
    """Test mutacyjny części I: każda mutacja musi dać co najmniej jeden błąd."""
    def zm(d, k, a, b, ile=1):
        if a not in d.get(k, ''):
            return None                          # brak punktu zaczepienia – zgłaszane jako błąd testu mutacyjnego
        d2 = dict(d)
        d2[k] = d2[k].replace(a, b, ile)
        return d2
    nb = '&nbsp;'
    oc, mk = 'oc-beauty.html', 'makieta-v3.html'
    return [
        ('„od 400 zł” o OC ogólnie w menu (gen_wspolne)', zm(strony, 'tax-protect.html', 'od %d%szł rocznie' % (OD_OC, nb), 'od %d%szł rocznie' % (OD_GABINETU, nb)), snip, d00),
        ('„od 400 zł” w hero strony OC (bez gabinetu)', zm(strony, oc, '<dd data-gen="oc-od">od %d%szł</dd>' % (OD_OC, nb), '<dd>od %d%szł</dd>' % (OD_GABINETU, nb)), snip, d00),
        ('„od 360 zł” przy OC na stronie głównej', zm(strony, mk, '<small aria-hidden="true"><span data-gen="oc-od">od %d%szł</span>' % (OD_OC, nb),
                                                  '<small aria-hidden="true"><span>od 360%szł</span>' % nb), snip, d00),
        ('data-gen sum z dawnym zakresem', zm(strony, oc, '<dd data-gen="oc-sumy">', '<dd data-gen="oc-sumy">1'), snip, d00),
        ('data-gen sum gabinetu w hero strony głównej', zm(strony, mk, '<dd data-gen="oc-sumy-gabinet">', '<dd data-gen="oc-sumy-gabinet">1'), snip, d00),
        ('tabela wariantu z 360 zł', zm(strony, oc, '<td>%d%szł</td>' % (BDZ['skladka'], nb), '<td>360%szł</td>' % nb), snip, d00),
        ('hero strony OC bez „dla kosmetyczek/kosmetologów…”', zm(strony, oc, 'Dla kosmetyczek/kosmetologów nieprowadzących działalności gospodarczej:',
                                                                   'Bez działalności gospodarczej:'), snip, d00),
        ('JSON-LD lowPrice 400', zm(strony, oc, '"lowPrice": %d' % OD_OC, '"lowPrice": %d' % OD_GABINETU), snip, d00),
        ('bez pytania FAQ o wariant', zm(strony, oc, ot.PYTANIE_FAQ_BEZ_DZIALALNOSCI.replace(' –', '&nbsp;–'), 'Inne pytanie', 1), snip, d00),
        ('llms.txt bez ceny wariantu', strony, zm(snip, 'llms.txt', ot.ZDANIE_CENY_BEZ_DZIALALNOSCI, '360 zł rocznie, suma gwarancyjna 50 000 zł', 9), d00),
        ('llms.txt: „OC od 400 zł rocznie”', strony, zm(snip, 'llms.txt', 'Najniższa składka OC w programie: %d zł rocznie' % OD_OC,
                                                       'Najniższa składka OC w programie: %d zł rocznie, OC od %d zł' % (OD_OC, OD_GABINETU)), d00),
        ('schema-faq bez pytania o wariant', strony, zm(snip, 'schema-faq-oc-beauty.json', ot.PYTANIE_FAQ_BEZ_DZIALALNOSCI, 'Inne pytanie'), d00),
        ('słownik: suma gwarancyjna bez 50 000 zł', strony, zm(snip, 'slownik.json', 'suma gwarancyjna wynosi 50 000 zł', 'suma gwarancyjna wynosi 60 000 zł'), d00),
        ('Strefa: polisa wariantu bez nazwy', zm(strony, 'strefa/panel.html', BDZ['nazwa'], 'Wariant'), snip, d00),
        ('00: Q14 „czeka na taryfę”', strony, snip, re.sub(r'^(\| Q14 \|.*?\| )\*\*Rozstrzygnięte 21\.12\.2026', r'\1**Czeka na taryfę – 21.12.2026', d00,
                                                            count=1, flags=re.M)),
        ('00: Q14 bez cytatu „Pierwsze pytanie”', strony, snip, d00.replace('„Pierwsze pytanie”', '„Pierwsze”')),
        ('00: D48 z 360 zł', strony, snip, re.sub(r'^\| D48 \|.*$', lambda m: m.group(0).replace('%d zł' % BDZ['skladka'], '360 zł'), d00,
                                                   count=1, flags=re.M)),
        ('00: nagłówek „czeka na taryfę”', strony, snip, re.sub(r'^(\| Data \|[^\n]*?)Q14', r'\1Q14 – czeka na taryfę', d00, count=1, flags=re.M)),
        # poprawki po weryfikacji (uwagi 4, 5, 6, 8)
        ('„Jak to działa”: link do APK bez OC gabinetu', zm(strony, mk, 'Przy OC gabinetu (działalność gospodarcza) doradca', 'Przy OC doradca'), snip, d00),
        ('„Jak kupić”: bez zdania o wariancie', zm(strony, oc, 'Tobą i%spoprowadzi wniosek.</p>' % nb, 'Tobą.</p>'), snip, d00),
        ('„Jak kupić”: krok 1 bez pierwszego pytania', zm(strony, oc, 'Odpowiedz, czy prowadzisz działalność gospodarczą. Przy działalności zaznacz',
                                                         'Zaznacz'), snip, d00),
        ('„co dalej” w wyniku: link do APK bez OC gabinetu', zm(strony, mk, '<p id="co-dalej">Przy OC gabinetu doradca', '<p id="co-dalej">Doradca'), snip, d00),
        ('llms.txt: ścieżka zakupu OC jak przed Q14', strony, zm(snip, 'llms.txt', '→ przy OC gabinetu (działalność gospodarcza): e-mail', '→ e-mail'), d00),
        ('słownik: APK pod linkiem przy OC ogólnie', strony, zm(snip, 'slownik.json', 'Przy OC gabinetu (działalność gospodarcza) wypełniasz APK',
                                                                'Przy OC dla branży beauty wypełniasz APK'), d00),
        ('FAQ: ochrona prawna wariantu „tyle samo”', zm(strony, mk, '. <span data-gen="bd-ochrona">', ', a klauzula ochrony prawnej kosztuje tyle samo. <span hidden>'), snip, d00),
        ('hero strony głównej: „od 350 zł” w liczbach', zm(strony, mk, '<dd data-gen="oc-gabinet-od">od 400%szł</dd>' % nb, '<dd data-gen="oc-od">od %d%szł</dd>' % (OD_OC, nb)), snip, d00),
        # Q14 (8): „zostaje 400” – lead hero wyłącznie o OC gabinetu
        ('hero strony głównej: lead z wariantem (stan sprzed „zostaje 400”)', zm(strony, mk, '<p class="lead">OC gabinetu w%sprogramie z%sERGO%sHestią <span data-gen="oc-gabinet-od">od %d%szł</span> rocznie.</p>' % (nb, nb, nb, OD_GABINETU, nb),
                                                                                 '<p class="lead">OC w programie z ERGO Hestią <span data-gen="oc-od">od %d%szł</span> rocznie (gabinet <span data-gen="oc-gabinet-od">od %d%szł</span>).</p>' % (OD_OC, nb, OD_GABINETU, nb)), snip, d00),
        ('hero strony głównej: %d zł w nocie (bez data-gen)' % OD_OC, zm(strony, mk, '<p class="hero-note">', '<p class="hero-note">Bez działalności gospodarczej: %d%szł. ' % (OD_OC, nb)), snip, d00),
        ('00: Q14 – „zaznaczona domyślnie” pod decyzjami', strony, snip, d00.replace('(Tak / Nie); „Nie” ukrywa', '(Tak / Nie, żadna odpowiedź nie jest zaznaczona domyślnie); „Nie” ukrywa', 1)),
        ('00: D48 – „ścieżka gabinetu bez zmian” pod decyzjami', strony, snip, d00.replace('„Prowadzisz działalność gospodarczą?” (Tak / Nie); „Nie” – bez',
                                                                                           '„Prowadzisz działalność gospodarczą?” (Tak / Nie); brak odpowiedzi – ścieżka gabinetu bez zmian; „Nie” – bez', 1)),
    ]


def wczytaj_bez_dzialalnosci():
    v3 = K / 'design/v3'
    strony = {str(p.relative_to(v3)): czytaj(p) for p in sorted(v3.rglob('*.html'))}
    snip = {n: czytaj(SN / n) for n in ('llms.txt', 'slownik.json', 'schema-faq-oc-beauty.json', 'schema-produkt-oc-beauty.json')}
    return strony, snip, czytaj(K / '00-koncepcja-portalu-beautypolisa.md')


def bez_dzialalnosci():
    """Część I – strony, snippety i 00 (Q14, D48); test mutacyjny MUTACJE_BEZ_DZIALALNOSCI."""
    strony, snip, d00 = wczytaj_bez_dzialalnosci()
    for b in ot.kontrola_bez_dzialalnosci():
        blad('oc_taryfa.py: ' + b)
    for b in sprawdz_bez_dzialalnosci(strony, snip, d00):
        blad(b)
    for opis, st, sn, d in MUTACJE_BEZ_DZIALALNOSCI(strony, snip, d00):
        if st is None or sn is None or d == d00 and st is strony and sn is snip:
            blad('test mutacyjny części I (Q14) – mutacja bez punktu zaczepienia (tekst się zmienił?): %s' % opis)
        elif not sprawdz_bez_dzialalnosci(st, sn, d):
            blad('test mutacyjny części I (Q14) – mutacja niewykryta: %s' % opis)


def bez_dzialalnosci_dokumenty():
    """Część I w dokumentach: „od 400 zł” tylko przy OC gabinetu (00–14, 13/*, do-crm/*, DESIGN.md, README makiet), 00 – Q14 i D48."""
    pliki = DOKUMENTY + ['10-design-v3-old-money.md']
    for f in sorted(set(pliki)):
        for b in ceny_oc(f, segmenty_tekstu(czytaj(K / f), html_=False), oc_kontekst=False, historia=True):
            blad(b)
    for f in (REPO / 'DESIGN.md', MAKIETY / 'README.md'):
        if f.is_file():
            for b in ceny_oc(f.name, segmenty_tekstu(czytaj(f), html_=False), oc_kontekst=False, historia=True):
                blad(b)
    strony, snip, d00 = wczytaj_bez_dzialalnosci()
    for b in sprawdz_bez_dzialalnosci(strony, snip, d00):
        if b.startswith('00:'):
            blad(b)


# ------------------------------------------------------------------ J. składka OC stała tylko bez ankiety indywidualnej oceny ryzyka (Q6, 21.12.2026)
# twierdzenie o stałości = słowo o stałości i rzecz (taryfa, składka, stawka, cena, kwota) w jednym zdaniu, najwyżej STALOSC_ODSTEP znaków
# od siebie; „na stałe”, „stała się” i „stałe zamieszkanie” (bez rzeczy w pobliżu) to nie twierdzenia
_STALOSC = (r'(?:(?<!na )\bstał(?:a|e|ej|ą|ych|ymi|ym|y|ego)\b(?! si[ęe]\b)|\bsztywn\w+|\bniezmienn\w+|\bz góry (?:znan|ustalon\w+ (?:kwot|składk|cen))\w*'
            r'|\btyle samo dla\b|\btak\w+ sam\w+ dla\b|\bgwarantowan\w+)')
_RZECZ_STALA = r'(?:\btaryf\w*|\bskład(?:ka|ki|ce|kę|ką|ek|kom|kami|kach)\b|\bstaw(?:ka|ki|ce|kę|ką|ek|kami|kach)\b|\bcennik\w*|\bcen(?:a|y|ę|ie|ą)\b|\bkwot\w*|\d zł\b)'
STALOSC_ODSTEP = 70
RE_STALOSC = re.compile(r'%s(?=.{0,%d}?%s)|%s(?=.{0,%d}?%s)' % (_STALOSC, STALOSC_ODSTEP, _RZECZ_STALA, _RZECZ_STALA, STALOSC_ODSTEP, _STALOSC), re.I)
# zdanie albo akapit o OC beauty (NNW ma „OC w życiu prywatnym” – to nie program OC)
RE_OC = re.compile(r'\bOC\b(?! w życiu prywatnym)|[Oo]dpowiedzialnoś\w+ cywiln|\b[Zz]abieg|\b[Gg]abine|[Rr]odzaj\w* działalności|kosmety(?:cz|k)|kosmetolo')
# WYJĄTKI – inne produkty (reguła Q6 dotyczy wyłącznie programu OC ERGO Hestii): (nazwa, wzorzec w zdaniu, dlaczego)
INNE_PRODUKTY = (
    ('Tax Protect', re.compile(r'Tax Protect|Colonnade ze stałą taryfą'), 'stała taryfa Colonnade – 00, D26'),
    ('NNW dla dzieci', re.compile(r'\bNNW\b'), 'stałe stawki programu Colonnade – warianty I–III'),
    ('ERGO Życie w Biznesie', re.compile(r'ERGO Życie w Biznesie|stał\w+ składk\w+ (?:miesięczn\w+ )?za osobę|^Składka Stała za osobę'), 'stała składka za osobę z cennika branżowego'),
    ('utrata dochodu', re.compile(r'(?:nie ma|[Bb]ez) stałej taryfy'), 'zdanie mówi, że produkt stałej taryfy NIE ma'),
)
# strony i pliki jednego innego produktu: zdanie bez nazwy produktu dotyczy tego produktu – chyba że zdanie albo akapit mówi o OC (RE_OC)
STRONY_INNYCH_PRODUKTOW = {
    'tax-protect.html': 'Tax Protect', 'nnw-dzieci.html': 'NNW dla dzieci', 'grupowe-ergo.html': 'ERGO Życie w Biznesie / ERGO Razem',
    'schema-produkt-tax-protect.json': 'Tax Protect', 'schema-produkt-nnw-dzieci.json': 'NNW dla dzieci',
    'schema-produkt-grupowe-ergo.json': 'ERGO Życie w Biznesie',
}
# WYJĄTKI – zdania ogólnych definicji słownika (pojęcie, nie twierdzenie o programie OC; przykłady OC warunek mają), zapisane tu dosłownie:
# zwolnione jest tylko identyczne zdanie, więc twierdzenie o OC dopisane do definicji daje błąd (poprawka po weryfikacji 22.12.2026 –
# wcześniej lista zwolnień powstawała z bieżącej treści słownika). (id hasła, pole, zdanie)
DEFINICJE_OGOLNE = (
    ('stala-taryfa', 'termin', 'Stała taryfa'),
    ('stala-taryfa', 'definicja', 'Wybierasz parametry (np. rodzaj działalności i sumę), a kwota jest z góry znana i taka sama dla każdego, kto wybierze te same parametry.'),
    ('skladka', 'definicja', 'Jej wysokość zależy od ryzyka i wybranego zakresu; wynika ze stałej taryfy albo z wyliczenia ubezpieczyciela po ocenie ryzyka.'),
    ('wycena-indywidualna', 'definicja', 'Składka ustalana osobno dla Twojej sytuacji, bo stała taryfa jej nie przewiduje.'),
    ('doradca', 'definicja', 'O ochronie i składce – także w stałej taryfie – decyduje ubezpieczyciel.'),
)
ZDANIA_DEFINICJI = frozenset(zd for _, _, zd in DEFINICJE_OGOLNE)
# definicja „Stała taryfa”: zdania 1–2 ogólne (dymek na stronach innych produktów – Tax Protect: „Składki są stałe – … nie z indywidualnej
# wyceny”), zdanie 3 tylko o OC (dymek na stronie OC: zdanie 1 i 3 – slownik/gen_terminy.definicja_krotka)
TARYFA_OGOLNIE = 'Tabela, z której wprost wynika składka – bez indywidualnego wyliczania. ' + DEFINICJE_OGOLNE[1][2]
TARYFA_OC = ('W OC dla branży beauty indywidualnie, na podstawie ankiety indywidualnej oceny ryzyka, wyceniane są zabiegi, które jej wymagają, '
             'i gabinety, w których zabiegi wykonuje więcej niż 8 osób.')      # od 22.12.2026 z ankietą przy obu powodach (Q11)
# warunek stałości składki OC: gabinet (do 8 osób i bez ankiety), wariant bez działalności (zdanie o wariancie) i przykład dla jednego progu
# taryfy (do 5 osób); samo „gdy nie ma ankiety” przy OC gabinetu to za mało – więcej niż 8 osób też wycenia indywidualnie ERGO Hestia
WARUNKI_STALOSCI = (ot.WARUNEK_STALOSCI, ot.STALA_BEZ_DZIALALNOSCI, 'zabiegi wykonuje do 5 osób i żaden nie wymaga ankiety indywidualnej oceny ryzyka')
ATRYBUTY_TEKSTU = re.compile(r'\b(?:content|alt|title|aria-label|placeholder)="([^"]*)"')


def _norm_j(t):
    return re.sub(r'\s+', ' ', html_unescape(t).replace(NB, ' ').replace('\u202f', ' ').replace('\u2060', '')).strip()


def zdania_j(t):
    """Zdania akapitu (kropki skrótów – SKROTY – nie kończą zdania)."""
    t = SKROTY.sub(lambda m: m.group(0)[:-1] + KROPKA_SKROTU, t)
    return [x.replace(KROPKA_SKROTU, '.') for x in re.split(r'(?<=[.!?…])\s+', t) if x.strip()]


def akapity_j(nazwa, t):
    """[(rodzaj, akapit)] tekstów pliku: HTML – widoczne akapity (dt/dd i th/td razem), atrybuty z tekstem, napisy JSON / JSON-LD, napisy
    w skryptach (bez komentarzy); JSON – napisy bez pól technicznych; pozostałe (llms.txt) – wiersze."""
    if nazwa.endswith('.html'):
        wiersze = re.sub(r'</th>\s*<td\b[^>]*>', ' ', t)      # „Składka | stała” w wierszu tabeli – jeden akapit
        out = [('tekst', x) for x in segmenty_tekstu(wiersze, srednik=False)]
        bez_kom = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
        out += [('atrybut', _norm_j(a)) for a in ATRYBUTY_TEKSTU.findall(re.sub(r'<(script|style)\b.*?</\1>', ' ', bez_kom, flags=re.S | re.I))]
        for atr, tresc in re.findall(r'<script\b([^>]*)>(.*?)</script>', bez_kom, re.S | re.I):
            if 'json' in atr:
                try:
                    out += [('json', _norm_j(v[1])) for v in napisy(json.loads(tresc.replace('<\\/', '</')), pomin=('$comment',))]
                except ValueError:
                    out.append(('json', _norm_j(tresc)))
            else:
                js = re.sub(r'/\*.*?\*/|(?<![:\w"\'])//[^\n]*', ' ', tresc, flags=re.S)
                out += [('js', _norm_j(a or b)) for a, b in re.findall(r"'((?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*)\"", js)]
        return out
    if nazwa.endswith('.json'):
        pomin = ('$comment', 'zrodlo', 'gdzie', 'alias', 'do_potwierdzenia', 'zobacz_tez')
        return [('json', _norm_j(v[1].replace('{oc.stala}', ot.SKLADKA_STALA))) for v in napisy(json.loads(t), pomin=pomin)]
    return [('tekst', _norm_j(x)) for x in t.split('\n') if x.strip()]


_PAMIEC_J = {}   # (plik, treść) → błędy; test mutacyjny zmienia jeden plik, pozostałe bez ponownego czytania


def twierdzenia_stalosci(nazwa, t):
    """Błędy: zdania o stałości składki OC bez warunku (WARUNKI_STALOSCI) w tym samym albo sąsiednim zdaniu akapitu (wyjątki – wyżej)."""
    klucz = (nazwa, t)
    if klucz not in _PAMIEC_J:
        _PAMIEC_J[klucz] = _twierdzenia_stalosci(nazwa, t)
    return _PAMIEC_J[klucz]


def _twierdzenia_stalosci(nazwa, t):
    out, plik = [], nazwa.rsplit('/', 1)[-1]
    slownikowe = plik in ('slownik.html', 'slownik.json')
    for rodzaj, ak in akapity_j(nazwa, t):
        if not RE_STALOSC.search(ak):
            continue
        zd = zdania_j(ak)
        for i, z in enumerate(zd):
            if not RE_STALOSC.search(z):
                continue
            if _norm_j(z) in ZDANIA_DEFINICJI and (slownikowe or rodzaj == 'json'):       # definicja ogólna: słownik albo dymek pojęcia
                continue
            if any(w in ' '.join(zd[max(0, i - 1):i + 2]) for w in WARUNKI_STALOSCI):
                continue
            if not RE_OC.search(z):
                if any(wz.search(z) for _, wz, _ in INNE_PRODUKTY):
                    continue
                if not RE_OC.search(ak) and (plik in STRONY_INNYCH_PRODUKTOW or any(wz.search(ak) for _, wz, _ in INNE_PRODUKTY)):
                    continue
            out.append('%s: słowa o stałej składce albo taryfie OC bez warunku „%s” w tym samym akapicie (00, Q6 – oc_taryfa.SKLADKA_STALA): „%s”'
                       % (nazwa, ot.WARUNEK_STALOSCI, z[:200]))
    return out


def dymek(t, haslo):
    """Tekst dymku pojęcia na stronie (script#slownik-dymki, pole d) albo ''."""
    m = re.search(r'<script type="application/json" id="slownik-dymki">(.*?)</script>', t, re.S)
    return _norm_j(json.loads(m.group(1).replace('<\\/', '</')).get(haslo, {}).get('d', '')) if m else ''


def _wytnij(wz, t):
    m = re.search(wz, t, re.S)
    return ' '.join(segmenty_tekstu(m.group(0), srednik=False)) if m else ''


def sprawdz_stalosc(strony, snip):
    """Część J (Q6). strony – {ścieżka względem design/v3: HTML}, snip – {plik snippets: tekst}. Zwraca błędy."""
    out = []
    pelne, krotkie, wariant = ot.SKLADKA_STALA, ot.SKLADKA_STALA_KROTKO, ot.SKLADKA_STALA_BEZ_DZIALALNOSCI
    for n, t in strony.items():
        out += twierdzenia_stalosci('design/v3/' + n, t)
    for n, t in snip.items():
        out += twierdzenia_stalosci(n, t)
    mk, oc, dp = strony.get('makieta-v3.html', ''), strony.get('oc-beauty.html', ''), strony.get('design-preview.html', '')
    pyt = {q['name']: q['acceptedAnswer']['text'] for q in json.loads(snip['schema-faq-oc-beauty.json']).get('mainEntity', [])}
    sl = {h['id']: h for h in json.loads(snip['slownik.json'])['hasla']}
    kalk = r'<summary>%s</summary>.*?</details>'
    nota_kalk = _wytnij(r'<span id="calc-note-taryfa">.*?</p>', mk)
    miejsca = [   # MIEJSCA_WARUNKU: (gdzie, tekst, brzmienie)
        ('makieta-v3.html #calc-note-gabinet (nota kalkulatora)', _wytnij(r'<span id="calc-note-gabinet">.*?</span>[^<]*</span>', mk), pelne),
        ('makieta-v3.html #calc-note-bez (nota kalkulatora przy odpowiedzi „Nie”)', _wytnij(r'<span data-gen="oc-stala-bez-dz" id="calc-note-bez" hidden>.*?</span>', mk), wariant),
        ('makieta-v3.html FAQ „Od czego zależy składka OC?”', _wytnij(kalk % r'Od czego zależy składka OC\?', mk), pelne),
        ('makieta-v3.html atut „Taryfa programu OC”', _wytnij(r'<strong>Taryfa programu OC</strong><p\b.*?</p>', mk), krotkie),
        ('design-preview.html nota kalkulatora', _wytnij(r'<p class="note">Taryfa programu OC.*?</p>', dp), pelne),
        ('design-preview.html atut „Taryfa programu OC”', _wytnij(r'<strong>Taryfa programu OC</strong><p\b.*?</p>', dp), krotkie),
        ('oc-beauty.html lead sekcji #taryfa', _wytnij(r'<h2 id="tar-title".*?</p>', oc), pelne),
        ('oc-beauty.html FAQ „Ile kosztuje OC…”', _wytnij(r'<details id="pytanie-3">.*?</details>', oc), pelne),
        ('schema-faq-oc-beauty.json „Ile kosztuje OC…”', next((v for k, v in pyt.items() if k.startswith('Ile kosztuje')), ''), pelne),
        ('schema-produkt-oc-beauty.json description', json.loads(snip['schema-produkt-oc-beauty.json']).get('description', ''), pelne),
        ('slownik.json „Składka” (przykład)', sl.get('skladka', {}).get('przyklad', ''), pelne),
        ('slownik.json „Stała taryfa” (przykład OC)', sl.get('stala-taryfa', {}).get('przyklad', ''), WARUNKI_STALOSCI[2]),
        ('slownik.json „Stała taryfa” (definicja – zdanie o OC)', sl.get('stala-taryfa', {}).get('definicja', ''), TARYFA_OC),
        ('oc-beauty.html dymek „Stała taryfa”', dymek(oc, 'stala-taryfa'), TARYFA_OC),
    ]
    for i, pole, zd in DEFINICJE_OGOLNE:      # zwolnione zdanie, którego nie ma w słowniku – lista zwolnień do poprawy
        miejsca.append(('slownik.json hasło „%s”, pole %s (zdanie z DEFINICJE_OGOLNE)' % (i, pole), sl.get(i, {}).get(pole, ''), zd))
    for pocz, brzm in (('Serwis jest po polsku', ot.SKLADKA_OC_STALA), ('- [OC dla branży beauty (ERGO Hestia)]', ot.SKLADKA_OC_STALA),
                       ('- [Kalkulator składki OC]', pelne), ('- Składki Tax Protect, NNW', ot.SKLADKA_OC_STALA)):
        miejsca.append(('llms.txt „%s…”' % pocz, next((w for w in snip['llms.txt'].split('\n') if w.startswith(pocz)), ''), brzm))
    for gdzie, tekst, brzm in miejsca:
        if brzm not in _norm_j(tekst):
            out.append('%s: brak zdania „%s” (00, Q6 – oc_taryfa)' % (gdzie, brzm))
    # dymek „Stała taryfa” na stronach innych produktów: definicja ogólna bez warunku programu OC (na tax-protect.html stoi obok „Składki są
    # stałe – wynikają z taryfy, a nie z indywidualnej wyceny”)
    for n in ('tax-protect.html', 'utrata-dochodu.html', 'makieta-v3.html'):
        d = dymek(strony.get(n, ''), 'stala-taryfa')
        if d != TARYFA_OGOLNIE:
            out.append('%s: dymek „Stała taryfa” ≠ definicja ogólna (warunek o ankiecie dotyczy tylko OC – 00, D49 lit. c): „%s”' % (n, d[:260]))
    # warunek raz w jednym miejscu – bez powtórzeń obok zdania z oc_taryfa: (gdzie, tekst, wzorzec, ile razy)
    llms_oc = next((w for w in snip['llms.txt'].split('\n') if w.startswith('- [OC dla branży beauty (ERGO Hestia)]')), '')
    for gdzie, tekst, wz, ile in (
            ('makieta-v3.html nota kalkulatora – więcej niż 8 osób', nota_kalk, r'więcej niż 8 osób', 0),
            ('oc-beauty.html sekcja #taryfa – ankieta (lead)', _wytnij(r'<h2 id="tar-title".*?</p>', oc), r'ankiet', pelne.count('ankiet')),
            # nota pod tabelą: ankieta tylko w zdaniu o więcej niż 8 osobach (Q11, 22.12.2026) – bez powtórzenia zdania o zabiegach z ankiety
            ('oc-beauty.html sekcja #taryfa – ankieta (noty)', _wytnij(r'<p class="tariff-note">.*?</p>', oc), r'ankiet', 1),
            ('oc-beauty.html FAQ 2 i 3 – zdanie o stałej składce', _wytnij(r'<details id="pytanie-2">.*?</details>', oc) + ' ' + _wytnij(r'<details id="pytanie-3">.*?</details>', oc), re.escape(pelne), 1),
            ('oc-beauty.html FAQ 3 – więcej niż 8 osób', _wytnij(r'<details id="pytanie-3">.*?</details>', oc), r'więcej niż 8 osób', 0),
            ('schema-produkt-oc-beauty.json description – więcej niż 8 osób', json.loads(snip['schema-produkt-oc-beauty.json']).get('description', ''), r'więcej niż 8 osób', 0),
            ('llms.txt „OC dla branży beauty” – ankieta', llms_oc, r'ankiet|wycena indywidualna', ot.SKLADKA_OC_STALA.count('ankiet')),
            ('slownik.json „Stała taryfa” – ankieta w przykładzie', sl.get('stala-taryfa', {}).get('przyklad', ''), r'ankiet', 1)):
        n = len(re.findall(wz, _norm_j(tekst), re.I))
        if n != ile:
            out.append('%s: %d razy, ma być %d – warunek powtórzony albo go nie ma (00, Q6)' % (gdzie, n, ile))
    # skrypt kalkulatora (zachowanie – kontrola/oc/t_kalkulator.js, t_bez_dzialalnosci.js)
    for wz, opis in ((r"nt\.hidden=bezPozycji\|\|r\.stan!=='kwota'&&r\.stan!=='brak'", 'nie ukrywa #calc-note-taryfa przy wyniku bez kwoty z taryfy (nota przeczy #calc-ankieta)'),
                     (r"if\(r\.stan==='kwota'&&bezPozycji\)\{", 'pokazuje kwotę przy „Wykonuję zabiegi wymagające ankiety…” bez pozycji a–h'),
                     (r"x\.textContent=zAnkieta\|\|", 'pokazuje kwoty przy sumach, gdy zaznaczone jest „Wykonuję zabiegi wymagające ankiety…”'),
                     (r"ng\.hidden=nie;nb\.hidden=!nie", 'nie zamienia noty o stałej składce na zdanie o wariancie przy odpowiedzi „Nie”')):
        if not re.search(wz, mk):
            out.append('makieta-v3.html: skrypt kalkulatora %s (00, Q6)' % opis)
    return out


def MUTACJE_STALOSCI(strony, snip):
    """Test mutacyjny części J: (opis, strony, snip, czy ma dać błąd). False – zdanie poprawne (inny produkt), nie może dać trafienia."""
    def zm(d, k, a, b, ile=1):
        if a not in d.get(k, ''):
            return None
        return {**d, k: d[k].replace(a, b, ile)}
    nb = '&nbsp;'
    mk, oc, dp = 'makieta-v3.html', 'oc-beauty.html', 'design-preview.html'
    war_html = ', ' + ot.ty.esc(ot.WARUNEK_STALOSCI)
    st_html = ot.ty.esc(ot.SKLADKA_STALA)
    bez_osob = 'gdy zabiegi nie wymagają ankiety indywidualnej oceny ryzyka'        # brzmienie sprzed poprawki – bez progu 8 osób

    def sl_dop(i, zd, pole='definicja', usun=None):
        """slownik.json ze zdaniem dopisanym do hasła i (albo bez fragmentu usun)."""
        d = json.loads(snip['slownik.json'])
        h = next(x for x in d['hasla'] if x['id'] == i)
        if usun is not None and usun not in h[pole]:
            return None
        h[pole] = (h[pole].replace(usun, '') if usun else h[pole]).strip() + (' ' + zd if zd else '')
        return {**snip, 'slownik.json': json.dumps(d, ensure_ascii=False)}
    lead_oc = '<p class="lead"><span data-gen="oc-stala">%s</span>' % st_html
    faq_g = '<a href="#taryfa-tabela">tabeli pod kalkulatorem</a>. <span data-gen="oc-stala">'
    meta = 'sumy 100 000–300 000 zł. Oblicz składkę.'
    m = [
        ('strona OC: „Składki są stałe” bez warunku', zm(strony, oc, lead_oc, '<p class="lead">Składki są stałe%s– wynikają z%staryfy programu.' % (nb, nb)), snip),
        ('strona OC: „Składki są stałe” obok, warunek dwa zdania dalej', zm(strony, oc, lead_oc, lead_oc.replace(
            '<span', 'Składki są stałe. Wynikają z taryfy programu. Zależą od rodzaju działalności. <span')), snip),
        ('menu: „składka ze stałej taryfy”', zm(strony, 'nnw-dzieci.html', 'składka z%staryfy programu' % nb, 'składka ze stałej taryfy'), snip),
        ('menu strony głównej: „stała składka”', zm(strony, mk, 'składka z%staryfy programu' % nb, 'stała składka w%sprogramie' % nb), snip),
        ('hero strony głównej: „Taryfa programu – stała”', zm(strony, mk, '<dt>Składka w%skalkulatorze</dt><dd>z%staryfy</dd>' % (nb, nb), '<dt>Taryfa programu</dt><dd>stała</dd>'), snip),
        ('kafel produktu: „Stała taryfa dla gabinetów”', zm(strony, mk, 'Taryfa programu dla gabinetów', 'Stała taryfa dla gabinetów'), snip),
        ('nota kalkulatora bez warunku', zm(strony, mk, st_html, st_html.replace(war_html, '')), snip),
        ('nota kalkulatora: warunek usunięty razem ze zdaniem', zm(strony, mk, '<span data-gen="oc-stala">%s</span> Przy działalności' % st_html, 'Przy działalności'), snip),
        ('nota kalkulatora: skrypt nie ukrywa zdań o taryfie przy a–h', zm(strony, mk, "nt.hidden=bezPozycji||r.stan!=='kwota'&&r.stan!=='brak'", 'nt.hidden=false'), snip),
        ('nota kalkulatora: warunek bez progu 8 osób', zm(strony, mk, st_html, st_html.replace(ot.ty.esc(ot.WARUNEK_STALOSCI), bez_osob)), snip),
        ('strona OC: warunek bez progu 8 osób', zm(strony, oc, lead_oc, lead_oc.replace(ot.ty.esc(ot.WARUNEK_STALOSCI), bez_osob)), snip),
        ('llms.txt: warunek bez progu 8 osób', strony, zm(snip, 'llms.txt', ot.WARUNEK_STALOSCI, bez_osob)),
        ('nota kalkulatora: „więcej niż 8 osób – wycena indywidualna” obok zdania z progiem', zm(strony, mk, 'i%ssumy gwarancyjnej.</span>' % nb, 'i%ssumy gwarancyjnej; więcej niż 8%sosób%s– wycena indywidualna.</span>' % (nb, nb, nb)), snip),
        ('nota kalkulatora przy „Nie”: zdanie o wariancie usunięte', zm(strony, mk, ot.ty.esc(ot.SKLADKA_STALA_BEZ_DZIALALNOSCI), ''), snip),
        ('nota kalkulatora przy „Nie”: „stała” bez warunku', zm(strony, mk, ot.ty.esc(ot.SKLADKA_STALA_BEZ_DZIALALNOSCI), ot.ty.esc('Składka w wariancie bez działalności gospodarczej jest stała.')), snip),
        ('kalkulator: skrypt nie zamienia noty przy „Nie”', zm(strony, mk, 'ng.hidden=nie;nb.hidden=!nie', 'ng.hidden=false;nb.hidden=true'), snip),
        ('kalkulator: kwota przy „Wykonuję…” bez pozycji a–h', zm(strony, mk, "if(r.stan==='kwota'&&bezPozycji){", 'if(false){'), snip),
        ('kalkulator: kwoty w kafelkach sum przy „Wykonuję…”', zm(strony, mk, "x.textContent=zAnkieta||", 'x.textContent='), snip),
        ('strona OC: nota pod tabelą powtarza zdanie o ankiecie', zm(strony, oc, '(podologia) nie są objęte.</p>', '(podologia) nie są objęte, a%szabiegi wymagające ankiety wycenia ubezpieczyciel.</p>' % nb), snip),
        ('strona OC: zdanie o stałej składce także w FAQ 2', zm(strony, oc, '<details id="pytanie-2">', '<details id="pytanie-2"><p>%s</p>' % st_html), snip),
        ('dymek na stronie Tax Protect z warunkiem programu OC', zm(strony, 'tax-protect.html', 'kto wybierze te same parametry.', 'kto wybierze te same parametry – chyba że potrzebna jest indywidualna ocena ryzyka.', 9), snip),
        ('dymek na stronie OC bez zdania o wycenie indywidualnej', zm(strony, oc, TARYFA_OC.replace(' i ', ' i' + NB).replace('8 osób', '8' + NB + 'osób').replace('W OC', 'W' + NB + 'OC').replace('w których', 'w' + NB + 'których'), '', 9), snip),
        ('słownik: definicja „Stała taryfa” + twierdzenie o OC', strony, sl_dop('stala-taryfa', 'W programie OC gabinetu składka jest zawsze stała.')),
        ('słownik: definicja „Składka” + twierdzenie o OC', strony, sl_dop('skladka', 'W OC dla branży beauty składka jest stała.')),
        ('słownik: definicja „Doradca” + twierdzenie o OC', strony, sl_dop('doradca', 'Składka OC gabinetu jest stała.')),
        ('słownik: definicja „Wycena indywidualna” + twierdzenie o OC', strony, sl_dop('wycena-indywidualna', 'W OC gabinetu obowiązuje stała taryfa.')),
        ('słownik: definicja „Stała taryfa” bez zdania o OC', strony, sl_dop('stala-taryfa', '', usun=TARYFA_OC)),
        ('słownik: przykład „Stała taryfa” z drugim zdaniem o ankiecie', strony, sl_dop('stala-taryfa', 'Przy zabiegach z ankiety składkę ustala indywidualnie ERGO Hestia.', pole='przyklad')),
        ('llms.txt: wiersz OC powtarza wycenę indywidualną', strony, zm(snip, 'llms.txt', '(podologia) nie są objęte. ', '(podologia) nie są objęte, a przy zabiegach wymagających ankiety ERGO Hestii – wycena indywidualna. ')),
        ('FAQ strony głównej bez warunku', zm(strony, mk, faq_g + st_html, faq_g + st_html.replace(war_html, '')), snip),
        ('FAQ strony głównej: „ze stałej taryfy”, zdanie z warunkiem usunięte', zm(strony, mk, faq_g + st_html, 'Kwoty wynikają ze stałej taryfy programu. <span>'), snip),
        ('atut: „Stała taryfa programu” bez warunku w nagłówku', zm(strony, mk, '<strong>Taryfa programu OC</strong>', '<strong>Stała taryfa programu</strong>'), snip),
        ('meta description strony OC: „stała taryfa”', zm(strony, oc, meta, 'sumy 100 000–300 000 zł, stała taryfa. Oblicz składkę.'), snip),
        ('JSON-LD strony OC (offers): „stałej taryfy”', zm(strony, oc, '"description": "Składka roczna według taryfy programu:', '"description": "Składka roczna według stałej taryfy programu:'), snip),
        ('karta OC na stronie Tax Protect: „Stała taryfa”', zm(strony, 'tax-protect.html', 'W%sgabinecie składka z%staryfy programu zależy' % (nb, nb), 'Stała taryfa: w%sgabinecie składka zależy' % nb), snip),
        ('napis skryptu kalkulatora: „Stałe składki według taryfy”', zm(strony, mk, "'Składki według taryfy programu'", "'Stałe składki według taryfy programu'"), snip),
        ('llms.txt bez warunku', strony, zm(snip, 'llms.txt', ', ' + ot.WARUNEK_STALOSCI, '', 9)),
        ('llms.txt: składki OC „ze stałych stawek”', strony, zm(snip, 'llms.txt', 'stawek programów, a składki OC – z taryfy programu (nie są szacunkiem). ' + ot.SKLADKA_OC_STALA, 'stawek programów, tak jak składki OC (nie są szacunkiem).')),
        ('schema-faq: „stałą składkę” bez warunku', strony, zm(snip, 'schema-faq-oc-beauty.json', 'ma jedną składkę: 350 zł rocznie', 'ma stałą składkę: 350 zł rocznie')),
        ('słownik: przykład „Stała taryfa” bez warunku', strony, zm(snip, 'slownik.json', WARUNKI_STALOSCI[2] + ': taryfa', 'zabiegi wykonuje do 5 osób: taryfa')),
        ('podgląd systemu: „Kwoty wynikają ze stałych taryf”', zm(strony, dp, 'Kwoty wynikają z%staryf programów.' % nb, 'Kwoty wynikają ze stałych taryf programów.'), snip),
    ]
    dobre = [   # zdania poprawne: reguła Q6 dotyczy tylko OC – inne produkty i „stałe” w innym znaczeniu bez trafień
        ('Tax Protect ze stałą taryfą', {'x.html': '<p>Stała taryfa Tax Protect (Colonnade) – składka roczna za jeden spór w roku.</p>'}, snip),
        ('strona Tax Protect: „Składki są stałe”', {'tax-protect.html': '<p>Składki są stałe – wynikają z taryfy, a nie z indywidualnej wyceny.</p>'}, snip),
        ('„na stałe”, „stała się”', {'x.html': '<p>Prostowanie włosów na stałe – cena w salonie.</p><p>Klientce stała się krzywda, a składka za OC jest opłacona.</p>'}, snip),
        ('OC z warunkiem w następnym zdaniu', {'x.html': '<p>OC: stała taryfa programu. %s</p>' % ot.SKLADKA_STALA}, snip),
        ('wariant bez działalności – warunek bez liczby osób', {'x.html': '<p>%s</p>' % ot.SKLADKA_STALA_BEZ_DZIALALNOSCI}, snip),
    ]
    return m, dobre


def stalosc_skladki():
    """Część J – strony i snippety (Q6), test mutacyjny MUTACJE_STALOSCI."""
    strony, snip, _ = wczytaj_bez_dzialalnosci()
    snip = {**snip, **{p.name: czytaj(p) for p in sorted(SN.glob('schema-*.json'))},
            **{n: czytaj(SN / n) for n in ('faq-oc-beauty.json', 'taryfa-oc-beauty.json')}}
    for b in ot.kontrola_stalej_skladki():
        blad('oc_taryfa.py: ' + b)
    bazowe = sprawdz_stalosc(strony, snip)
    for b in bazowe:
        blad(b)
    zle, dobre = MUTACJE_STALOSCI(strony, snip)
    for opis, st, sn in zle:
        if st is None or sn is None:
            blad('test mutacyjny części J (Q6) – mutacja bez punktu zaczepienia (tekst się zmienił?): %s' % opis)
        elif not set(sprawdz_stalosc(st, sn)) - set(bazowe):
            blad('test mutacyjny części J (Q6) – mutacja niewykryta: %s' % opis)
    for opis, st, _ in dobre:
        for n, t in st.items():
            for b in twierdzenia_stalosci(n, t):
                blad('test mutacyjny części J (Q6) – fałszywe trafienie (%s): %s' % (opis, b))


# ------------------------------------------------------------------ K. decyzje zleceniodawcy z 21 i 22.12.2026 w dokumentach: Q14 (8), Q6, D49, Q7, D50
CYTAT_Q6 = 'składki są sztywne dla programu tylko jeśli salon nie musi wypełniać ankiety indywidualnej oceny ryzyka.'
CYTAT_HERO = 'zostaje 400'
BRIEF_Q6 = 'do-crm/2026-12-21-Q6-slowa-przy-skladce.md'
# odpowiedź na Q7 (22.12.2026) w całości, z oryginalną pisownią: pierwsze słowo – plakietka (Q7), drugie zdanie – reguła taryfy (D50)
CYTAT_Q7 = 'tak. jeśli conajmniej jeden zabieg jest z innej listy, składka idzie z kolumny 3!'
CYTAT_TRYCHOLOG = ('jeśli trycholog robi oba zabiegi czyli zabieg/diagnostykę trychologiczną + mezo to robi to z JEDNEJ listy! czyli składka '
                   'z tej listy')
BRIEF_D45 = 'do-crm/2026-11-16-D45-kategoria-taryfy-oc.md'
BRIEF_Q7 = 'do-crm/2026-12-22-Q7-plakietka-najczesciej-wybierany.md'
# reguła „z ankietą” w 00 – całe zdanie: zamiana „nie pokazuje” na „pokazuje” albo „nie jest stała” na „jest stała” odwraca decyzję
REGULA_Z_ANKIETA_Q6 = ('(2) z ankietą (pozycje a–h z Aneksu nr 5) składka nie jest stała – ustala ją indywidualnie ERGO Hestia na podstawie ankiety, '
                       'a portal nie pokazuje kwoty;')
REGULA_Z_ANKIETA_D49 = ('(b) **z ankietą** składka nie jest stała – ustala ją indywidualnie ERGO Hestia na podstawie ankiety; portal nie pokazuje '
                        'kwoty;')
REGULA_BEZ_ANKIETY_Q6 = '(1) bez ankiety indywidualnej oceny ryzyka (żadnej pozycji a–h) składka OC z taryfy programu jest stała – bez zastrzeżeń;'
REGULA_BEZ_ANKIETY_D49 = '(a) **bez ankiety** (żadnej pozycji a–h z Aneksu nr 5) składka OC z taryfy programu jest stała – bez zastrzeżeń;'
# brzmienie warunku sprzed poprawki po weryfikacji – obiecywało stałą składkę także przy więcej niż 8 osobach
DAWNY_WARUNEK = 'gdy zabiegi nie wymagają ankiety indywidualnej oceny ryzyka'
# dokumenty z zapisami o taryfie OC, także historyczne: przy słowach o stałości – odesłanie do D49 albo warunek o ankiecie w tym samym wierszu
DOKUMENTY_STALOSCI = ['00-koncepcja-portalu-beautypolisa.md', '01-audyt-stanu-obecnego.md', '02-architektura-i-bezpieczenstwo.md',
                      '03-code-review-obecnego-kodu.md', '04-seo-geo-i-schema.md', '05-strategia-tresci.md', '06-lead-magnety-lejki-i-kampania.md',
                      '07-design-ux-i-glass-widget.md', '09-design-v2-bloom.md', '10-design-v3-old-money.md', '11-strefa-klienta.md',
                      '14-integracja-wnioskow-z-crm.md', '../../DESIGN.md']
RE_STALOSC_DOK = re.compile(r'(?:składk|staw|kwot|cen)\w*[^.;|]{0,40}?\b(?:sztywn\w+|(?:są|jest|jako) stał\w+)|\bstał(?:a|ej|ą)(?:, jawn\w+)? taryf\w*|\btaryf\w*[^.;|]{0,20}?sztywn\w+'
                            r'|\bsztywn\w+ taryf\w*', re.I)
RE_INNY_PRODUKT_DOK = re.compile(r'Tax Protect|Colonnade|tax-protect|\bNNW\b|ERGO Życie|[Pp]akiet|abonament|[Uu]trat\w+ dochodu|\bUD\b|spór|przychod')


def czesc_otwarta(wiersz, poczatek, koniec):
    """Fragment wiersza tabeli od znacznika otwartych spraw do znacznika końca (albo do końca wiersza)."""
    i = wiersz.find(poczatek)
    if i < 0:
        return None
    j = wiersz.find(koniec, i + len(poczatek))
    return wiersz[i:j if j >= 0 else len(wiersz)]


def stalosc_w_dokumencie(nazwa, t):
    """Wiersze dokumentu, które mówią o stałej składce albo taryfie OC bez D49 i bez warunku o ankiecie."""
    out = []
    for nr, w in enumerate(t.split('\n'), 1):
        w = _norm_j(w)
        if DAWNY_WARUNEK in w and 'do 8 osób' not in w:
            out.append('%s:%d: „%s” bez progu „do 8 osób” (przy więcej niż 8 osobach składka OC też nie jest stała)' % (nazwa, nr, DAWNY_WARUNEK))
        if 'D49' in w or 'ankiety indywidualnej oceny ryzyka' in w:
            continue
        for s in zdania_j(w):
            m = RE_STALOSC_DOK.search(s)
            if m and RE_OC.search(w) and not RE_INNY_PRODUKT_DOK.search(s):
                out.append('%s:%d: „%s” o OC bez odesłania do D49 i bez warunku o ankiecie w tym wierszu (decyzja z 21.12.2026)' % (nazwa, nr, m.group(0)))
    return out


def sprawdz_decyzje(dok):
    """Część K. dok – {ścieżka względem docs/koncepcja: tekst}. Zwraca błędy."""
    out = []
    d00 = dok['00-koncepcja-portalu-beautypolisa.md']

    def wiersz(id_):
        m = re.search(r'^\| %s \|.*$' % id_, d00, re.M)
        return m.group(0) if m else ''

    def wymagaj(nazwa, tekst, slowa):
        for x in slowa:
            if x not in tekst:
                out.append('00: %s bez „%s”' % (nazwa, x))
    q14, q6, d43, d48, d49 = (wiersz(x) for x in ('Q14', 'Q6', 'D43', 'D48', 'D49'))
    # Q14 (8) – hero strony głównej: „zostaje 400”
    m = re.search(r'\*\*Rozstrzygnięty 21\.12\.2026 – punkt \(8\), hero strony głównej:\*\*(.*?)(?: Punkty \(2\)|$)', q14)
    if not m:
        out.append('00: Q14 – punkt (8) (hero strony głównej) nie jest oznaczony jako rozstrzygnięty 21.12.2026')
    else:
        wymagaj('Q14 (8)', m.group(1), ('„%s”' % CYTAT_HERO, 'Interpretacja wykonawcy (nie cytat)', 'OC gabinetu'))
    for nz, w, a, b in (('Q14', q14, '**Otwarte – do zleceniodawcy:**', '**Rozstrzygnięty'), ('D48', d48, '(h) **otwarte**', 'Kontrole:')):
        o = czesc_otwarta(w, a, b)
        if o is None:
            out.append('00: %s bez części „%s”' % (nz, a))
        elif '(8)' in o or not all(x in o for x in ('(1)', '(6)', '(7)')):
            out.append('00: %s – w otwartych mają być (1), (6) i (7), bez (8) (hero rozstrzygnięte „%s”)' % (nz, CYTAT_HERO))
    # Q6 i D49 – kiedy składka OC jest stała
    odp = q6.split(' | ')[-1] if q6 else ''
    if not odp.startswith('**Rozstrzygnięte 21.12.2026 (D49)'):
        out.append('00: Q6 nie zaczyna odpowiedzi od „**Rozstrzygnięte 21.12.2026 (D49)”')
    wymagaj('Q6', odp, ('„%s”' % CYTAT_Q6, '**Reguła z tej odpowiedzi:**', REGULA_BEZ_ANKIETY_Q6, REGULA_Z_ANKIETA_Q6, '**Istniejąca reguła, nie treść tej odpowiedzi:** więcej niż 8 osób',
                        '**Wniosek wykonawcy, nie cytat:** CRM', BRIEF_Q6, 'P1-15', 'D45'))
    if not d49:
        out.append('00: brak decyzji D49 (składka OC stała tylko bez ankiety indywidualnej oceny ryzyka) w tabeli decyzji')
    else:
        wymagaj('D49', d49, ('„%s”' % CYTAT_Q6, 'Q6', 'z 11.11.2026', 'D43', REGULA_BEZ_ANKIETY_D49, REGULA_Z_ANKIETA_D49, ot.SKLADKA_STALA,
                             ot.SKLADKA_STALA_BEZ_DZIALALNOSCI, BRIEF_Q6, 'P1-15', 'P1-11',
                             '**Bez zmian (istniejąca reguła, nie treść tej odpowiedzi):** więcej niż 8 osób', '**Wniosek wykonawcy dla CRM (nie cytat):**'))
        if not re.search(r'\| (?:\d\d|DESIGN\.md)(?:, (?:\d\d|DESIGN\.md|do-crm))+ \|$', d49):
            out.append('00: D49 bez listy dokumentów, których dotyczy (ostatnia kolumna, jak D43–D48)')
    if 'D49' not in d43:
        out.append('00: D43 lit. f bez oznaczenia, że doprecyzowała ją D49')
    m = re.search(r'^\*\*OC po Aneksie nr 5 \(D43\) – pytania Q1–Q15\*\*.*$', d00, re.M)
    if not m or not re.search(r'Q5, Q6 i Q14 – 21\.12\.2026', m.group(0)):
        out.append('00: wstęp do Q1–Q15 nie wymienia Q6 wśród rozstrzygniętych 21.12.2026')
    # brief do CRM i 14 P1-15
    br = dok.get(BRIEF_Q6, '')
    a7 = next(p for p in FIXTURE['przypadki'] if p['id'] == 'A7')
    przyklad = (a7['oczekiwane']['tekst_crm'], a7['odstepstwo_D45']['tekst_crm']) if a7.get('odstepstwo_D45') else ()   # znika po D45 w CRM
    for x in ('„%s”' % CYTAT_Q6, 'e11c8d2', '2026-11-16-D45-kategoria-taryfy-oc.md', 'ADNOTACJA_OCENY_RYZYKA', 'nie cytat zleceniodawcy') + przyklad:
        if x not in br:
            out.append('%s: brak „%s”' % (BRIEF_Q6, x))
    # więcej niż 8 osób przy odnowieniu z obecną składką: CRM kwotę pokazuje (program.ts – wycenaWniosku, gałąź ochrony prawnej)
    for x in ('**Więcej niż 8 osób nie zawsze oznacza brak kwoty.**', '| d | Odnowienie certyfikatu, w którym APK podaje więcej niż 8 osób (`9+`)',
              'src/routes/api/odnowienie/[klucz]/+server.ts:370-374', 'odpowiedzi na p. 7 a–d'):
        if x not in br:
            out.append('%s: brak „%s”' % (BRIEF_Q6, x))
    # „Wykonuję zabiegi wymagające ankiety…” bez pozycji a–h: portal bez kwoty (z ankietą składka nie jest stała)
    for n, x in (('02-architektura-i-bezpieczenstwo.md', 'bez pozycji a–h: front nie pokazuje kwoty'), ('10-design-v3-old-money.md', 'kalkulator nie pokazuje wtedy kwoty')):
        if x not in dok[n]:
            out.append('%s: brak „%s” (ankieta zaznaczona bez pozycji – 00, D49 lit. f)' % (n, x))
    m = re.search(r'^\| P1-15 \|.*$', dok['14-integracja-wnioskow-z-crm.md'], re.M)
    if not m or not all(x in m.group(0) for x in ('„%s”' % CYTAT_Q6, 'P1-11', 'D45', BRIEF_Q6)):
        out.append('14: brak wymagania P1-15 (słowa przy składce: cytat, zależność od P1-11 / D45, brief)')
    for n in DOKUMENTY_STALOSCI:
        out += stalosc_w_dokumencie(n, dok[n])
    return out + sprawdz_decyzje_q7_d50(dok)


# stały tekst dla doradcy (notatka_dla_doradcy, D50) – taki sam w lead-schema.ts, 02, 14 i briefie D45. CRM nie ma pola taryfy, a rodzaje
# zaznacza klient pod linkiem, więc polecenie „we wniosku ustaw taryfę pełną” było niewykonalne (uwaga po weryfikacji)
NOTATKA_D50 = 'Taryfa pełna, bo co najmniej jednego zabiegu nie ma na liście dla zaznaczonego rodzaju działalności: '
NOTATKA_D50_CRM = ('CRM liczy taryfę tylko z rodzajów działalności i pod linkiem pokaże niższą kwotę – zanim wyślesz link, potwierdź klientowi '
                   'składkę z taryfy pełnej (kwota ze zgłoszenia).')
NIEWYKONALNE_D50 = 'ustaw taryfę pełną'
# wariantySum() w CRM trafia tylko do PDF APK (renewalDocs.ts:295, :882); treść e-maila (mailApk) nie ma wariantów sum ani plakietki
PLAKIETKA_W_EMAILU = re.compile(r'e-mail(?:u|a|em)?(?:/| i (?:w )?)PDF|e-mailu po APK', re.I)


def przyklady_d50():
    """[(rodzaj, kwota z rodzaju, kwota z taryfy pełnej)] do 5 osób, 200 000 zł, bez ochrony prawnej – z taryfy, nie z tekstu."""
    kw = {k['klucz']: k['skladka']['200000'] for k in T['kategorie']}
    return [('kosmetyczny', kw[ot.kategoria(['kosmetyczny'])], kw['pelny']), ('kosmetologiczny', kw[ot.kategoria(['kosmetologiczny'])], kw['pelny'])]


def sprawdz_decyzje_q7_d50(dok):
    """Część K – odpowiedź zleceniodawcy z 22.12.2026: Q7 (plakietka znika z CRM), D50 (zabieg z innej listy – taryfa pełna), dopiski w D45 i D47,
    briefy do CRM i wymagania 14 (P1-11, P1-16). Kwoty przykładów – z taryfa-oc-beauty.json."""
    out = []
    d00, d14 = dok['00-koncepcja-portalu-beautypolisa.md'], dok['14-integracja-wnioskow-z-crm.md']

    def wiersz(t, id_):
        m = re.findall(r'^\| %s \|.*$' % re.escape(id_), t, re.M)
        return m[0] if len(m) == 1 else ''

    def wymagaj(nazwa, tekst, slowa):
        for x in slowa:
            if x not in tekst:
                out.append('%s: brak „%s” (decyzja z 22.12.2026)' % (nazwa, x))
    (_, k1, pelna), (_, k2, _) = przyklady_d50()
    stawki = ' / '.join(ot.grupuj(next(k for k in T['kategorie'] if k['klucz'] == 'pelny')['skladka'][str(x)]).replace(NB, ' ') for x in T['sumy'])
    q7 = wiersz(d00, 'Q7')
    odp = q7.split(' | ')[-1]
    if not odp.startswith('**Rozstrzygnięte 22.12.2026:**'):
        out.append('00: Q7 nie zaczyna odpowiedzi od „**Rozstrzygnięte 22.12.2026:**”')
    wymagaj('00: Q7', odp, ('„%s”' % CYTAT_Q7, 'cała odpowiedź', '**Wniosek:** plakietka znika z CRM', 'portal bez zmian', 'D50', BRIEF_Q7, 'P1-16', 'nie zależy od D45',
                            'z PDF APK (załącznika do e-maila'))
    wymagaj('00: Q7 (pytanie)', q7, ('**[pytanie doprecyzowane 22.12.2026; pierwotnie: „CRM ją pokazuje. Czy portal też?”]**',))
    d50 = norm(wiersz(d00, 'D50'))
    wymagaj('00: D50', d50, (
        '„%s”' % CYTAT_Q7, '„%s”' % CYTAT_TRYCHOLOG, 'Doprecyzowuje D45', 'D47',
        'zabieg „z innej listy” to zabieg z list nr 1–3, którego żadna lista nie należy do list zaznaczonych rodzajów działalności',
        'co najmniej jeden taki zabieg przy co najmniej jednym zaznaczonym rodzaju daje taryfę pełną', '%s zł przy sumie 100 000 / 200 000 / 300 000 zł' % stawki,
        'gabinet kosmetyczny i zabieg tylko z listy nr 2 – %d → %d zł' % (k1, pelna), 'gabinet kosmetologiczny i zabieg tylko z listy nr 1 – %d → %d zł' % (k2, pelna),
        'zabieg na obu listach', '(a–h) i więcej niż 8 osób – wycena indywidualna', 'wariant bez działalności gospodarczej (D48)',
        '**Interpretacja wykonawcy (nie cytat; zapowiedziana zleceniodawcy 22.12.2026):**', 'deklarację listy', '%d zł' % k2,
        'z zabiegiem wyłącznie z listy nr 2 płaci %d zł' % pelna, '(np. %d zł zamiast %d zł)' % (k1, pelna), 'odznaczyć',
        '**Odstępstwo od CRM:**', BRIEF_D45, 'P1-11'))
    if not re.search(r'\| (?:\d\d|DESIGN\.md)(?:, (?:\d\d|DESIGN\.md|do-crm))+ \|$', d50):
        out.append('00: D50 bez listy dokumentów, których dotyczy (ostatnia kolumna, jak D43–D49)')
    for x in ('D45', 'D47'):
        if 'doprecyzowane w D50' not in wiersz(d00, x):
            out.append('00: %s bez dopisku „doprecyzowane w D50”' % x)
    if not re.search(r'^\*\*OC po Aneksie nr 5 \(D43\) – pytania Q1–Q15\*\*.*Q7 – 22\.12\.2026', d00, re.M):
        out.append('00: wstęp do Q1–Q15 nie wymienia Q7 wśród rozstrzygniętych (22.12.2026)')
    if not re.search(r'(?:ostatnia aktualizacja: |wcześniej )22 grudnia 2026[^|]*D50', d00):
        out.append('00: nagłówek bez aktualizacji z 22 grudnia 2026 (D50)')
    # brief D45 + D50: reguła, dane, miejsca w kodzie, przykład leada
    br = norm(dok.get(BRIEF_D45, ''))
    wymagaj(BRIEF_D45, br, (
        '„%s”' % CYTAT_Q7, 'Sprawdzenie 22.12.2026', 'e11c8d2', 'src/lib/renewals/program.ts:53-65', 'klient nie podał zabiegów → kategoria z samych rodzajów',
        '%d zł zamiast %d zł' % (k1, pelna), '"kategoria": "pelny"', 'skladkiSum', 'wariantySum', 'policyImport/wniosek.ts', 'wycenaNowej', 'wycenaWniosku',
        '**Certyfikat.**', 'ZABIEGI_LISTA_3', 'podpowiedź nie jest już tylko informacją obok ceny', 'odstepstwo_D50', '## 7. Część 2',
        # kwoty przykładów z taryfy: tabela p. 7.1 i lead p. 7.4
        '| gabinet kosmetyczny, „Mezoterapia igłowa” (tylko lista nr 2) | %d zł | %d zł |' % (k1, pelna),
        '| gabinet kosmetologiczny, „Diagnoza skóry głowy i USG włosa” (tylko lista nr 1) | %d zł | %d zł |' % (k2, pelna),
        '| gabinet kosmetyczny, „Manicure” (listy nr 1 i 2) | %d zł | %d zł |' % (k1, k1),
        'i „Mezoterapia igłowa” (lista nr 2) | %d zł | %d zł |' % (k2, k2), '"skladka_taryfowa": %d.00' % pelna,
        # treści CRM, które po części 2 byłyby nieprawdziwe, i miejsca pytania o zabiegi
        '| `program.ts:378` (`OSWIADCZENIA_NOWEJ[0]`', 'zabiegi z innych list programu wskazane w tym wniosku', '| `program.ts:217-219` (`LUKI_OCHRONY`',
        'zabiegów spoza list zabiegów programu (nr 1–3)', '| `KrokWniosek.svelte:294` |', 'potwierdza je zleceniodawca albo ERGO Hestia',
        '10. Klient z zabiegiem z innej listy nie dostaje oświadczenia ani luki ochrony sprzecznych z taryfą pełną',
        'gdy klient odmówił APK (`KrokWniosek.svelte:155-168`', '9. Odnowienie, odmowa APK, nowa suma 200 000 zł, gabinet kosmetyczny i „Mezoterapia igłowa”',
        '`KrokApk.svelte:171`', NOTATKA_D50 + 'Mezoterapia igłowa (lista nr 2). ' + NOTATKA_D50_CRM, '**przed częścią 1**', '**po części 1**',
        'a razem z gabinetem kosmetologicznym – %d zł' % k2, 'renewals.ts:390-440'))
    # wzorzec kodu w briefie: funkcja kategorii z zabiegami; lista rodzajów w briefie = taryfa
    m = re.search(r'const LISTA_RODZAJU[^=]*= \{ (.*?) \};', br)
    rk = T['regula_kategorii']
    lista = {r: l['numer'] for l in rk['listy'] for r in rk[l['grupa']]}
    if not m or {a: int(b) for a, b in re.findall(r'(\w+): (\d)', m.group(1))} != lista:
        out.append('%s: LISTA_RODZAJU w kodzie ≠ regula_kategorii.listy z taryfy' % BRIEF_D45)
    # brief Q7: wszystkie miejsca plakietki, niezależnie od D45
    wymagaj(BRIEF_Q7, dok.get(BRIEF_Q7, ''), (
        '„%s”' % CYTAT_Q7, 'e11c8d2', 'SUMA_NAJCZESCIEJ_WYBIERANA', 'KrokWniosekNowy.svelte:176-178', 'KrokWniosek.svelte:138-140', 'renewalDocs.ts:264',
        'program.ts:18-19', '**PDF APK (załącznik do e-maila).**', '3. Propozycja w PDF APK dołączonym do e-maila', 'celowych różnic portalu', '**Style.**', '## 3. Testy', '## 4. Kryteria odbioru', 'P1-16', '| Zależność | żadna;'))
    if '(otwarte)' in dok.get(BRIEF_Q6, '').split('## 11.')[-1] or BRIEF_Q7.split('/')[-1] not in dok.get(BRIEF_Q6, ''):
        out.append('%s: p. 11 – plakietka ma być rozstrzygnięta 22.12.2026, z odesłaniem do osobnego briefu' % BRIEF_Q6)
    p11, p16 = wiersz(d14, 'P1-11'), wiersz(d14, 'P1-16')
    wymagaj('14: P1-11', p11, ('D45', 'D50', '„%s”' % CYTAT_Q7, '%d,00 zł zamiast %d,00 zł' % (k1, pelna), BRIEF_D45))
    wymagaj('14: P1-16', p16, ('Q7', '22.12.2026', BRIEF_Q7, 'SUMA_NAJCZESCIEJ_WYBIERANA', '**Status:', 'nie zależy od P1-11', 'w PDF APK, czyli załączniku do e-maila',
                               'celowych różnic'))
    wymagaj('14: P1-11 (treści CRM)', p11, ('program.ts:378', 'program.ts:217-219', 'KrokWniosek.svelte:294'))
    wymagaj(BRIEF_Q6, dok.get(BRIEF_Q6, ''), ('przy pierwszej polisie; przy odnowieniu takiego oświadczenia nie ma, więc tam to zdanie jest nową informacją',))
    for nazwa, t in (('00: Q7', q7), (BRIEF_D45, br), (BRIEF_Q7, dok.get(BRIEF_Q7, '')), ('14: P1-11', p11), ('14: P1-16', p16)):
        for m in PLAKIETKA_W_EMAILU.finditer(t):
            out.append('%s: „%s” – warianty sum i plakietka są tylko w PDF APK (załączniku do e-maila), nie w treści e-maila' % (nazwa, m.group(0)))
    # notatka dla doradcy: ten sam wykonalny tekst w 14 §4.7 (lead-schema.ts i kopia w 02 – część L)
    wymagaj('14: §4.7 oc-beauty (notatka_dla_doradcy)', wiersz(d14, '`oc-beauty`'), (NOTATKA_D50 + '{nazwy z numerami list}. ' + NOTATKA_D50_CRM,))
    for nazwa, t in (('14', d14), ('02', dok['02-architektura-i-bezpieczenstwo.md']), (BRIEF_D45, br)):
        if NIEWYKONALNE_D50 in t:
            out.append('%s: „%s” – CRM nie ma pola taryfy, polecenie dla doradcy jest niewykonalne' % (nazwa, NIEWYKONALNE_D50))
    if 'pozycje[].lista' not in re.sub(r'```.*?```', '', dok['02-architektura-i-bezpieczenstwo.md'], flags=re.S) or '(pole `listy`)' in dok['02-architektura-i-bezpieczenstwo.md']:
        out.append('02 §2.3: rekordy zabiegów do wyceny na serwerze bez „listy w pozycje[].lista” (w zabiegi-oc-beauty.json nie ma pola listy)')
    return out


def MUTACJE_DECYZJI(dok):
    """[(opis, dok)] – każda mutacja musi dać nowy błąd części K."""
    n00, n14 = '00-koncepcja-portalu-beautypolisa.md', '14-integracja-wnioskow-z-crm.md'

    def zm(n, a, b, ile=-1):
        return {**dok, n: dok[n].replace(a, b, ile)} if a in dok[n] else None

    def zw(n, id_, f):
        """Zmiana w jednym wierszu tabeli."""
        m = re.search(r'^\| %s \|.*$' % id_, dok[n], re.M)
        return {**dok, n: dok[n][:m.start()] + f(m.group(0)) + dok[n][m.end():]} if m and f(m.group(0)) != m.group(0) else None
    return [
        ('Q14 (8) bez cytatu „zostaje 400”', zw(n00, 'Q14', lambda w: w.replace('„zostaje 400”', '„od 400 zł”'))),
        ('Q14 (8) znowu otwarte', zw(n00, 'Q14', lambda w: w.replace('**Rozstrzygnięty 21.12.2026 – punkt (8), hero strony głównej:**', '(8) przekaz hero strony głównej –'))),
        ('Q14: (8) także w otwartych', zw(n00, 'Q14', lambda w: w.replace('**Otwarte – do zleceniodawcy:** (1)', '**Otwarte – do zleceniodawcy:** (8) hero; (1)'))),
        ('Q14: interpretacja wykonawcy jako decyzja', zw(n00, 'Q14', lambda w: w.replace('Interpretacja wykonawcy (nie cytat)', 'Decyzja zleceniodawcy'))),
        ('D48: (8) w otwartych', zw(n00, 'D48', lambda w: w.replace('(7) obsługa w CRM. Kontrole', '(7) obsługa w CRM; (8) przekaz hero strony głównej. Kontrole'))),
        ('Q6 nierozstrzygnięte', zw(n00, 'Q6', lambda w: w.replace('**Rozstrzygnięte 21.12.2026 (D49):**', '**Do odpowiedzi:**'))),
        ('Q6: cytat bez „tylko”', zw(n00, 'Q6', lambda w: w.replace('dla programu tylko jeśli', 'dla programu, jeśli'))),
        ('Q6: więcej niż 8 osób jako treść decyzji', zw(n00, 'Q6', lambda w: w.replace('**Istniejąca reguła, nie treść tej odpowiedzi:** więcej', '(4) więcej'))),
        ('Q6: zmiana słów w CRM jako decyzja zleceniodawcy', zw(n00, 'Q6', lambda w: w.replace('**Wniosek wykonawcy, nie cytat:** CRM', 'Decyzja zleceniodawcy: CRM'))),
        ('bez D49', zw(n00, 'D49', lambda w: w.replace('| D49 |', '| D99 |'))),
        ('D49: cytat zmieniony', zw(n00, 'D49', lambda w: w.replace('składki są sztywne dla programu', 'składki są sztywne'))),
        ('D49: brzmienie na stronach inne niż oc_taryfa', zw(n00, 'D49', lambda w: w.replace(ot.SKLADKA_STALA, 'Składka jest stała.'))),
        ('D43 bez odesłania do D49', zw(n00, 'D43', lambda w: w.replace('D49', 'Q6'))),
        ('wstęp do Q1–Q15 bez Q6', zm(n00, 'Q5, Q6 i Q14 – 21.12.2026', 'Q5 i Q14 – 21.12.2026')),
        ('brief bez kolejności D45', zm(BRIEF_Q6, '2026-11-16-D45-kategoria-taryfy-oc.md', 'inny brief')),
        ('brief bez cytatu', zm(BRIEF_Q6, CYTAT_Q6, 'składki są stałe')),
        ('14: P1-15 bez zależności od P1-11', zw(n14, 'P1-15', lambda w: w.replace('P1-11', 'P1-12'))),
        ('10: „Składki są stałe (taryfa programu)” bez warunku', zm('10-design-v3-old-money.md', '## 9. Kalkulator OC\n', '## 9. Kalkulator OC\n\nSkładki są stałe (taryfa programu), więc kalkulator OC podaje kwotę.\n')),
        ('DESIGN.md: „składki OC ze stałej taryfy programu”', {**dok, '../../DESIGN.md': dok['../../DESIGN.md'] + '\n- Podawaj składki OC ze stałej taryfy programu.\n'}),
        ('06: odesłanie do D49 usunięte', zm('06-lead-magnety-lejki-i-kampania.md', '; składka OC jest stała, %s; w pozostałych przypadkach ustala ją indywidualnie ERGO Hestia na podstawie ankiety i kwoty nie podajemy – 00, D49 i D51)' % ot.WARUNEK_STALOSCI, '; dotyczy OC)')),
        ('Q6: portal pokazuje kwotę z ankietą', zw(n00, 'Q6', lambda w: w.replace('a portal nie pokazuje kwoty', 'a portal pokazuje kwotę'))),
        ('Q6: z ankietą składka „jest stała”', zw(n00, 'Q6', lambda w: w.replace('składka nie jest stała – ustala ją', 'składka jest stała – ustala ją'))),
        ('Q6: bez ankiety składka z zastrzeżeniem', zw(n00, 'Q6', lambda w: w.replace('jest stała – bez zastrzeżeń', 'jest orientacyjna'))),
        ('D49: portal pokazuje kwotę z ankietą', zw(n00, 'D49', lambda w: w.replace('na podstawie ankiety; portal nie pokazuje kwoty', 'na podstawie ankiety; portal pokazuje kwotę'))),
        ('D49: bez reguły „bez ankiety”', zw(n00, 'D49', lambda w: w.replace(REGULA_BEZ_ANKIETY_D49, ''))),
        ('D49: zdanie o wariancie inne niż oc_taryfa', zw(n00, 'D49', lambda w: w.replace(ot.SKLADKA_STALA_BEZ_DZIALALNOSCI, 'Składka w wariancie jest stała.'))),
        ('10: warunek bez progu 8 osób', zm('10-design-v3-old-money.md', ot.WARUNEK_STALOSCI, DAWNY_WARUNEK)),
        ('02: kwota przy ankiecie bez pozycji', zm('02-architektura-i-bezpieczenstwo.md', 'front nie pokazuje kwoty', 'kwota bez zmian')),
        ('10: kwota przy ankiecie bez pozycji', zm('10-design-v3-old-money.md', 'kalkulator nie pokazuje wtedy kwoty', 'składka liczy się wtedy normalnie')),
        ('brief: więcej niż 8 osób zawsze bez kwoty', zm(BRIEF_Q6, '**Więcej niż 8 osób nie zawsze oznacza brak kwoty.**', 'Więcej niż 8 osób – brak kwoty.')),
        ('brief bez przypadku 7 d', zm(BRIEF_Q6, '| d | Odnowienie certyfikatu, w którym APK podaje więcej niż 8 osób (`9+`)', '| d | Inny przypadek')),
        # Q7 i D50 (22.12.2026)
        ('Q7 znowu otwarte', zw(n00, 'Q7', lambda w: w.replace('**Rozstrzygnięte 22.12.2026:**', '**Do odpowiedzi:**'))),
        ('Q7: cytat z poprawioną pisownią', zw(n00, 'Q7', lambda w: w.replace('conajmniej', 'co najmniej'))),
        ('Q7: cytat bez drugiego zdania', zw(n00, 'Q7', lambda w: w.replace(' jeśli conajmniej jeden zabieg jest z innej listy, składka idzie z kolumny 3!', ''))),
        ('Q7: plakietka zostaje', zw(n00, 'Q7', lambda w: w.replace('plakietka znika z CRM', 'plakietka zostaje w CRM'))),
        ('bez D50', zw(n00, 'D50', lambda w: w.replace('| D50 |', '| D99 |'))),
        ('D50: cytat zmieniony', zw(n00, 'D50', lambda w: w.replace('conajmniej jeden zabieg', 'wszystkie zabiegi'))),
        ('D50: reguła – co najmniej dwa zabiegi', zw(n00, 'D50', lambda w: w.replace('co najmniej jeden taki zabieg przy', 'co najmniej dwa takie zabiegi przy'))),
        ('D50: przykład z inną kwotą', zw(n00, 'D50', lambda w: w.replace('500 → 980 zł', '500 → 790 zł'))),
        ('D50: drugi przykład z inną kwotą', zw(n00, 'D50', lambda w: w.replace('790 → 980 zł', '790 → 850 zł'))),
        ('D50: interpretacja jako decyzja', zw(n00, 'D50', lambda w: w.replace('**Interpretacja wykonawcy (nie cytat; zapowiedziana zleceniodawcy 22.12.2026):**', '**Decyzja zleceniodawcy:**'))),
        ('D50: bez briefu', zw(n00, 'D50', lambda w: w.replace(BRIEF_D45, 'inny plik'))),
        ('D45 bez dopisku o D50', zw(n00, 'D45', lambda w: w.replace('doprecyzowane w D50', 'bez zmian'))),
        ('D47 bez dopisku o D50', zw(n00, 'D47', lambda w: w.replace('doprecyzowane w D50', 'bez zmian'))),
        ('wstęp do Q1–Q15 bez Q7', zm(n00, 'Q7 – 22.12.2026', 'Q7 otwarte')),
        ('brief D45 bez przykładu leada', zm(BRIEF_D45, '500 zł zamiast 980 zł', 'niższą kwotę')),
        ('brief D45: „bez zabiegów – taryfa pełna”', zm(BRIEF_D45, 'klient nie podał zabiegów → kategoria z samych rodzajów', 'klient nie podał zabiegów → `pelny`')),
        ('brief D45: salon tatuażu na liście nr 1', zm(BRIEF_D45, 'tatuaz: 2', 'tatuaz: 1')),
        ('brief D45: podpowiedź tylko informacyjna', zm(BRIEF_D45, 'podpowiedź nie jest już tylko informacją obok ceny', 'podpowiedź jest informacją obok ceny')),
        ('brief Q7 bez stałej', zm(BRIEF_Q7, 'SUMA_NAJCZESCIEJ_WYBIERANA', 'STALA')),
        ('brief Q7 zależny od D45', zm(BRIEF_Q7, '| Zależność | żadna;', '| Zależność | D45;')),
        ('brief Q6: plakietka otwarta', zm(BRIEF_Q6, BRIEF_Q7.split('/')[-1], 'innym briefie')),
        ('14: P1-11 bez D50', zw(n14, 'P1-11', lambda w: w.replace('D50', 'D47'))),
        ('14 bez P1-16', zw(n14, 'P1-16', lambda w: w.replace('| P1-16 |', '| P1-99 |'))),
        ('14: P1-16 zależne od D45', zw(n14, 'P1-16', lambda w: w.replace('nie zależy od P1-11', 'zależy od P1-11'))),
        # poprawki po weryfikacji D50 i Q7 (22.12.2026)
        ('D50 lit. d z inną kwotą', zw(n00, 'D50', lambda w: w.replace('wyłącznie z listy nr 2 płaci 980 zł', 'wyłącznie z listy nr 2 płaci 950 zł'))),
        ('D50 lit. f z inną kwotą', zw(n00, 'D50', lambda w: w.replace('500 zł zamiast 980 zł', '500 zł zamiast 950 zł'))),
        ('brief D45: tabela p. 7.1 z inną kwotą', zm(BRIEF_D45, '(tylko lista nr 2) | 500 zł | 980 zł |', '(tylko lista nr 2) | 500 zł | 950 zł |')),
        ('brief D45: tabela p. 7.1, drugi wiersz z inną kwotą', zm(BRIEF_D45, '(tylko lista nr 1) | 790 zł | 980 zł |', '(tylko lista nr 1) | 790 zł | 850 zł |')),
        ('brief D45: lead z inną kwotą', zm(BRIEF_D45, '"skladka_taryfowa": 980.00', '"skladka_taryfowa": 790.00')),
        ('brief D45: oświadczenie bez zmiany', zm(BRIEF_D45, 'zabiegi z innych list programu wskazane w tym wniosku', 'zabiegi')),
        ('brief D45: bez luk ochrony', zm(BRIEF_D45, '`program.ts:217-219` (`LUKI_OCHRONY`', '`program.ts` (inne')),
        ('brief D45: bez zdania o liście ankietowej', zm(BRIEF_D45, '| `KrokWniosek.svelte:294` |', '| inny plik |')),
        ('brief D45: bez kryterium o oświadczeniu', zm(BRIEF_D45, '10. Klient z zabiegiem z innej listy nie dostaje oświadczenia', '10. Klient dostaje oświadczenia')),
        ('brief D45: bez pytania przy nowej sumie', zm(BRIEF_D45, 'gdy klient odmówił APK (`KrokWniosek.svelte:155-168`', 'gdy klient odmówił APK (`inny plik`')),
        ('brief D45: bez kryterium odmowy APK', zm(BRIEF_D45, '9. Odnowienie, odmowa APK,', '9. Odnowienie,')),
        ('brief D45: bez podsumowania APK', zm(BRIEF_D45, '`KrokApk.svelte:171`', '`inny plik`')),
        ('brief D45: niewykonalne polecenie dla doradcy', zm(BRIEF_D45, NOTATKA_D50_CRM, 'CRM liczy taryfę tylko z rodzajów działalności – we wniosku ustaw taryfę pełną.')),
        ('14: niewykonalne polecenie dla doradcy', zm(n14, NOTATKA_D50_CRM, 'CRM liczy taryfę tylko z rodzajów działalności – we wniosku ustaw taryfę pełną.')),
        ('brief D45: warianty „w e-mailu/PDF”', zm(BRIEF_D45, 'warianty w PDF APK dołączonym do e-maila', 'warianty w e-mailu/PDF')),
        ('brief Q7: warianty „w e-mailu i w PDF”', zm(BRIEF_Q7, 'Propozycja w PDF APK dołączonym do e-maila', 'Propozycja po APK w e-mailu i w PDF')),
        ('Q7: plakietka „z e-maila i PDF”', zw(n00, 'Q7', lambda w: w.replace('oraz z PDF APK (załącznika do e-maila', 'oraz z e-maila i PDF (propozycja APK'))),
        ('14: P1-16 „e-mail i PDF”', zw(n14, 'P1-16', lambda w: w.replace('w PDF APK, czyli załączniku do e-maila', 'w propozycji APK – e-mail i PDF'))),
        ('Q7: pytanie zmienione bez oznaczenia', zw(n00, 'Q7', lambda w: re.sub(r' \*\*\[pytanie doprecyzowane.*?\]\*\*', '', w))),
        ('brief Q6: oświadczenie także przy odnowieniu', zm(BRIEF_Q6, ' przy pierwszej polisie; przy odnowieniu takiego oświadczenia nie ma, więc tam to zdanie jest nową informacją', '')),
        ('02 §2.3: rekordy z polem listy', zm('02-architektura-i-bezpieczenstwo.md', '(listy zabiegu są w `pozycje[].lista`)', '(pole `listy`)')),
    ]


FIXTURE = json_plik(MAKIETY / 'kontrola/kalkulator-przypadki.json')


def decyzje_dokumenty():
    """Część K – dokumenty (Q14 (8), Q6, D49, Q7, D50) i test mutacyjny MUTACJE_DECYZJI."""
    dok = {n: czytaj(K / n) for n in DOKUMENTY_STALOSCI + [BRIEF_Q6, BRIEF_D45, BRIEF_Q7]}
    bazowe = sprawdz_decyzje(dok)
    for b in bazowe:
        blad(b)
    for opis, d in MUTACJE_DECYZJI(dok):
        if d is None:
            blad('test mutacyjny części K – mutacja bez punktu zaczepienia (tekst się zmienił?): %s' % opis)
        elif not set(sprawdz_decyzje(d)) - set(bazowe):
            blad('test mutacyjny części K – mutacja niewykryta: %s' % opis)
    # zdania poprawne: inne produkty mają stałe stawki bez warunku
    for s in ('Tax Protect ma stałą taryfę, a OC gabinetu – taryfę programu.', 'Składki NNW są stałe; OC liczy kalkulator.',
              'Składka OC jest stała, %s.' % ot.WARUNEK_STALOSCI):
        for b in stalosc_w_dokumencie('przykład', s):
            blad('test mutacyjny części K – fałszywe trafienie: %s' % b)


# ------------------------------------------------------------------ L. zabieg z innej listy – taryfa pełna (D50)
DRUGIE_ZDANIE_ZASADY = ZASADA[ZASADA.index('Jeśli choć'):]
# ta sama reguła w drugiej osobie: FAQ strony głównej (z nazwą taryfy – uwaga 10), słownik i lead „Dla kogo”
FAQ_D50 = 'jeśli choć jednego zabiegu nie ma na liście Twojego rodzaju działalności – taryfa pełna „%s”' % KAT_NAZWA['pelny']
SLOWNIK_LISTA_D50 = ('Jeśli choć jednego zabiegu nie ma na liście Twojego rodzaju działalności, obowiązuje taryfa pełna; zabieg, który jest na obu '
                     'listach nr 1 i 2, nie podnosi składki.')
SLOWNIK_PELNA_D50 = 'choć jednego zabiegu nie ma na liście dla zaznaczonego rodzaju działalności'
LEAD_D50 = 'Jeśli choć jednego Twojego zabiegu nie ma na liście tego rodzaju, obowiązuje taryfa pełna.'
# skróty sprzed poprawek po weryfikacji: lista porównana z rodzajem (nieprawda dla zabiegów z obu list), „wymaga” gabinetu podologicznego
# (kalkulator liczy taryfę pełną bez niego) i „pełna taryfa” jako tabela obok „taryfy pełnej” (kolumna 3)
DAWNE_SKROTY_D50 = ('z innej listy niż rodzaj działalności', 'listy nr 3 wymaga', 'pełną taryfę znajdziesz')


def teksty_publikowane_d50(p):
    """[(nazwa, tekst)] – wszystkie strony makiet i teksty publikowane ze snippets; pliki z p (także zmienione w mutacji) mają pierwszeństwo."""
    v3 = K / 'design/v3'
    out = {q.relative_to(v3).as_posix(): q for q in sorted(v3.rglob('*.html'))}
    out.update({n: SN / n for n in ('llms.txt', 'slownik.json', 'faq-oc-beauty.json', 'schema-faq-oc-beauty.json', 'schema-produkt-oc-beauty.json', 'taryfa-oc-beauty.json')})
    return [(n, p[n] if n in p else TEKSTY_L.setdefault(n, czytaj(q))) for n, q in out.items()]


TEKSTY_L = {}   # treść plików spoza p – raz na przebieg (mutacje ich nie zmieniają)


def html_ty(t):
    """Tekst jak na stronie z generatora (twarde spacje jako &nbsp;)."""
    import typografia as ty
    return ty.html(t)


def miejsca_reguly_d50(p):
    """[(nazwa, tekst, dopuszczalne zdania)] – miejsca, które mówią, kiedy obowiązuje taryfa pełna: dopisek oc_taryfa.PELNA_Z_ZABIEGU albo – gdy obok
    stoi zasada jednej listy – samo jej zdanie (ta sama reguła raz w widoku)."""
    def wyc(plik, wz):
        m = re.search(wz, p[plik], re.S)
        return tekst_zasady(m.group(0)) if m else ''
    slownik = {h['id']: h for h in json.loads(p['slownik.json'])['hasla']}
    faq = {q['name']: q['acceptedAnswer']['text'] for q in json.loads(p['schema-faq-oc-beauty.json'])['mainEntity']}
    dop, l3 = (ot.PELNA_Z_ZABIEGU,), (ot.ZDANIE_LISTA_3_PELNA,)
    tab = r'<th scope="row">(?:(?!</tr>).)*?Gabinety kosmetyczne, kosmetologiczne, fryzjerskie(?:(?!</tr>).)*</tr>'
    return [
        ('makieta-v3.html: tabela „Pełna taryfa OC”', wyc('makieta-v3.html', tab), dop),
        ('oc-beauty.html: tabela taryfy', wyc('oc-beauty.html', tab), dop),
        ('design-preview.html: tabela taryfy', wyc('design-preview.html', tab), dop),
        ('makieta-v3.html: pod pytaniem o rodzaj działalności (p#rodzaje-zasada)', wyc('makieta-v3.html', r'<p class="rodzaje-zasada" id="rodzaje-zasada">.*?</p>'), (ZASADA,)),
        ('makieta-v3.html: FAQ „Od czego zależy składka OC?”', wyc('makieta-v3.html', r'<summary>Od czego zależy składka OC\?</summary>.*?</details>'), (FAQ_D50,)),
        ('makieta-v3.html: lead „Dla kogo”', wyc('makieta-v3.html', r'id="pro-title".*?</p>'), (LEAD_D50,)),
        ('makieta-v3.html: FAQ „Jak sprawdzić…” – lista nr 3', wyc('makieta-v3.html', r'<summary>Jak sprawdzić, czy mój zabieg jest na liście programu\?</summary>.*?</details>'), l3),
        ('oc-beauty.html: opis listy nr 3 (#podologia)', wyc('oc-beauty.html', r'<section[^>]* id="podologia".*?<ol'), l3),
        ('oc-beauty.html: FAQ – lista nr 3', wyc('oc-beauty.html', r'<!-- GEN:faq.*?<!-- /GEN:faq -->'), l3),
        ('schema-faq-oc-beauty.json – lista nr 3', ' '.join(faq.values()), l3),
        ('oc-beauty.html: reguły pod listami', wyc('oc-beauty.html', r'<!-- GEN:zabiegi-reguly.*?<!-- /GEN:zabiegi-reguly -->'), (ZASADA,)),
        ('oc-beauty.html: FAQ „Od czego zależy składka…”', wyc('oc-beauty.html', r'<!-- GEN:faq.*?<!-- /GEN:faq -->'), (ZASADA,)),
        ('schema-faq-oc-beauty.json: „Od czego zależy składka…”', next((v for k, v in faq.items() if k.startswith('Od czego zależy składka')), ''), (ZASADA,)),
        ('llms.txt', tekst_zasady(p['llms.txt']), dop),
        ('slownik.json[rodzaj-dzialalnosci]', slownik['rodzaj-dzialalnosci']['definicja'], (ZASADA,)),
        ('slownik.json[lista-zabiegow-programu]', slownik['lista-zabiegow-programu']['definicja'], (SLOWNIK_LISTA_D50,)),
        ('slownik.json[taryfa-pelna]', slownik.get('taryfa-pelna', {}).get('definicja', '') if '„%s”' % KAT_NAZWA['pelny'] in slownik.get('taryfa-pelna', {}).get('definicja', '') else '',
         (SLOWNIK_PELNA_D50,)),
        ('slownik.json[skladka]', slownik['skladka']['przyklad'], ('zależy od rodzaju działalności, listy zabiegów',)),
    ]


def sprawdz_d50(p):
    """L (D50, 22.12.2026: „jeśli conajmniej jeden zabieg jest z innej listy, składka idzie z kolumny 3!”) – p: teksty plików
    (makieta-v3.html, oc-skladka.js, lead-schema.ts, strefa-klienta.sql) → lista błędów. Kwoty sprawdzają oc-skladka.test.js i t_kalkulator.js."""
    out = []
    mak, ts, js = p['makieta-v3.html'], p['lead-schema.ts'], p['oc-skladka.js']
    sql = '\n'.join(l for l in p['strefa-klienta.sql'].split('\n') if not l.lstrip().startswith('--'))
    m = re.search(r'<p class="zab-opis" id="zab-opis">(.*?)</p>', mak, re.S)
    opis = norm(m.group(1)) if m else ''
    if Z_INNEJ not in opis:
        out.append('makieta-v3.html: opis wyszukiwarki zabiegów (#zab-opis) bez zdania „%s” (K12, D50)' % Z_INNEJ)
    for nazwa, t, zdania in miejsca_reguly_d50(p):
        if not any(z in t.replace(NB, ' ') for z in zdania):
            out.append('%s: brak reguły „%s” (D50)' % (nazwa, zdania[0]))
    for nazwa, t in teksty_publikowane_d50(p):
        t = tekst_zasady(t)
        for fr in DAWNE_SKROTY_D50:
            if fr in t:
                i = t.index(fr)
                out.append('%s: „%s” – dawny skrót reguły D50 (…%s…)' % (nazwa, fr, t[max(0, i - 60):i + 80]))
    if not re.search(r'<p[^>]* id="taryfa-powod"[^>]*>', mak):
        out.append('makieta-v3.html: brak przyczyny taryfy pełnej przy wyniku (#taryfa-powod, D50)')
    for nazwa, t in (('makieta-v3.html', mak), ('oc-skladka.js', js)):
        for m in re.finditer(r'wybór(?: zabiegu)? nie zmienia składki', norm(t), re.I):
            out.append('%s: „%s” – sprzeczne z D50 (zabieg z innej listy: taryfa pełna)' % (nazwa, m.group(0)))
    # każde liczenie składki OC w kalkulatorze dostaje wybrane zabiegi – inaczej kafelek sumy albo wynik pokaże niższą składkę
    skrypt = re.sub(r'<!-- gen:oc-skladka.*?<!-- /gen:oc-skladka -->|/\* gen:oc-skladka.*?/gen:oc-skladka \*/', '', mak, flags=re.S)
    for m in re.finditer(r'O\.skladkaOc\(\{(.*?)\},T\)', skrypt, re.S):
        if not re.search(r'\bzabiegi:', m.group(1)):
            out.append('makieta-v3.html: skladkaOc bez pola zabiegi (%s…) – D50' % m.group(1)[:50])
    quote = ts[ts.find('export const QuoteResult'):ts.find('export const ClaimInput')]
    if quote.count('otherListProcedureIds: z.array(z.enum(LISTY_IDS)).min(1)') != 2:
        out.append('lead-schema.ts: QuoteResult bez otherListProcedureIds w obu wariantach wyniku (D50)')
    # te same warunki co CHECK client_policies_oc_inna_lista: zabiegi z innej listy tylko z taryfą pełną OC gabinetu
    if not re.search(r'\]\)\.superRefine\(\(v, ctx\) => \{\s*if \(v\.otherListProcedureIds && \(v\.category !== "pelny" \|\| v\.variant === "bez_dzialalnosci"\)\) \{\s*ctx\.addIssue\(', quote):
        out.append('lead-schema.ts: QuoteResult przyjmuje otherListProcedureIds bez taryfy pełnej albo w wariancie bez działalności (superRefine, D50)')
    ts1 = re.sub(r'\n\s*// ?', ' ', ts)
    if NOTATKA_D50 + '{nazwy z numerami list}. ' + NOTATKA_D50_CRM not in ts1 or NIEWYKONALNE_D50 in ts1:
        out.append('lead-schema.ts: notatka_dla_doradcy bez stałego tekstu o taryfie pełnej albo z „%s” (D50)' % NIEWYKONALNE_D50)
    if 'rekordy z zabiegi-oc-beauty.json, listy w pozycje[].lista' not in ts1 or 'z polem listy' in ts1:
        out.append('lead-schema.ts: opis zamiany procedureIds bez „listy w pozycje[].lista” (w zabiegi-oc-beauty.json nie ma pola listy, D50)')
    if not re.search(r"oc_zabiegi_inna_lista text\[\] not null default '\{\}'", sql):
        out.append('strefa-klienta.sql: brak kolumny client_policies.oc_zabiegi_inna_lista (D50)')
    if not re.search(r"constraint client_policies_oc_inna_lista check \(cardinality\(oc_zabiegi_inna_lista\) = 0\s+or \(oc_wariant is not distinct "
                     r"from 'gabinet' and oc_kategoria is not distinct from 'pelny'\)\)", sql):
        out.append('strefa-klienta.sql: brak CHECK client_policies_oc_inna_lista (zabieg z innej listy tylko z taryfą pełną, D50)')
    if sql.count('oc_zabiegi_ankieta, oc_zabiegi_inna_lista') != 3:
        out.append('strefa-klienta.sql: granty kolumnowe client_policies bez oc_zabiegi_inna_lista (sekcja 8.3, D50)')
    return out


def MUTACJE_D50(p):
    """Test mutacyjny części L: każda zmiana musi dać błąd (None – brak punktu zaczepienia, też błąd)."""
    def zm(k, a, b, ile=1):
        return dict(p, **{k: p[k].replace(a, b, ile)}) if a in p[k] else None
    mk, sk = 'makieta-v3.html', 'strefa-klienta.sql'
    pz_html, zas_html = (html_ty(x) for x in (', ' + ot.PELNA_Z_ZABIEGU, DRUGIE_ZDANIE_ZASADY))
    return [
        ('opis wyszukiwarki z dawną regułą', zm(mk, 'jest zabieg. Dopisanie zabiegów z&nbsp;innej listy zmienia', 'jest zabieg. Sam wybór w&nbsp;wyszukiwarce nie zmienia składki. Zabieg zmienia')),
        ('strona główna: tabela taryfy bez zabiegu', zm(mk, pz_html, '')),
        ('strona OC: tabela taryfy bez zabiegu', zm('oc-beauty.html', pz_html, '')),
        ('podgląd: tabela taryfy bez zabiegu', zm('design-preview.html', pz_html, '')),
        ('strona główna: FAQ bez zabiegu', zm(mk, ' (' + html_ty(FAQ_D50) + ')', '')),
        ('strona główna: FAQ bez nazwy taryfy pełnej', zm(mk, html_ty(FAQ_D50), html_ty(FAQ_D50[:FAQ_D50.index(' „')]))),
        ('strona główna: lead „Dla kogo” z dawnym „tylko na innej liście”', zm(mk, html_ty(LEAD_D50), html_ty(DRUGIE_ZDANIE_ZASADY))),
        ('strona główna: „pełną taryfę znajdziesz” w FAQ', zm(mk, 'wszystkie stawki znajdziesz', 'pełną taryfę znajdziesz')),
        ('strona główna: lista nr 3 „wymaga” gabinetu podologicznego', zm(mk, html_ty(ot.ZDANIE_LISTA_3_PELNA), html_ty(WYMAGA_L3))),
        ('strona OC: lista nr 3 „wymaga” gabinetu podologicznego', zm('oc-beauty.html', html_ty(ot.ZDANIE_LISTA_3_PELNA), html_ty(WYMAGA_L3), -1)),
        ('FAQPage: lista nr 3 „wymaga” gabinetu podologicznego', zm('schema-faq-oc-beauty.json', json.dumps(ot.ZDANIE_LISTA_3_PELNA, ensure_ascii=False)[1:-1], WYMAGA_L3, -1)),
        ('podgląd: dawny skrót „z innej listy niż rodzaj działalności”', zm('design-preview.html', html_ty(ot.PELNA_Z_ZABIEGU), html_ty(ot.PELNA_Z_ZABIEGU) + ' (z&nbsp;innej listy niż rodzaj działalności)')),
        ('llms.txt: dawny skrót „z innej listy niż rodzaj działalności”', zm('llms.txt', ot.PELNA_Z_ZABIEGU, 'albo co najmniej jeden zabieg z innej listy niż rodzaj działalności')),
        ('strona główna: zasada pod rodzajami bez drugiego zdania', zm(mk, zas_html, '')),
        ('strona OC: reguły i FAQ bez drugiego zdania zasady', zm('oc-beauty.html', zas_html, '', -1)),
        ('FAQPage bez drugiego zdania zasady', zm('schema-faq-oc-beauty.json', DRUGIE_ZDANIE_ZASADY, '', -1)),
        ('llms.txt bez zabiegu w taryfie pełnej', zm('llms.txt', ', ' + ot.PELNA_Z_ZABIEGU, '', -1)),
        ('słownik „Rodzaj działalności” bez drugiego zdania', zm('slownik.json', DRUGIE_ZDANIE_ZASADY, '', -1)),
        ('słownik „Lista zabiegów” bez reguły', zm('slownik.json', SLOWNIK_LISTA_D50, 'Zabieg.')),
        ('słownik „Lista zabiegów” bez zabiegu z obu list', zm('slownik.json', '; zabieg, który jest na obu listach nr 1 i 2, nie podnosi składki', '')),
        ('słownik bez hasła „Taryfa pełna”', zm('slownik.json', '"id": "taryfa-pelna"', '"id": "taryfa-inna"')),
        ('słownik „Składka” bez listy zabiegów', zm('slownik.json', 'składka gabinetu zależy od rodzaju działalności, listy zabiegów', 'składka gabinetu zależy od rodzaju działalności')),
        ('wynik bez przyczyny', zm(mk, 'id="taryfa-powod"', 'id="inne"')),
        ('komunikat „Wybór nie zmienia składki.”', zm(mk, "' Składka bez zmian.'", "' Wybór nie zmienia składki.'")),
        ('kafelki sum bez zabiegów', zm(mk, 'suma:s,ochronaPrawna:odp.ochronaPrawna,zabiegiAnkieta:odp.zabiegiAnkieta,zabiegi:odp.zabiegi}',
                                       'suma:s,ochronaPrawna:odp.ochronaPrawna,zabiegiAnkieta:odp.zabiegiAnkieta}')),
        ('lead bez zabiegów z innej listy', zm('lead-schema.ts', 'otherListProcedureIds: z.array', 'innePole: z.array')),
        ('lead bez zdania dla doradcy', zm('lead-schema.ts', 'Taryfa pełna, bo co najmniej jednego zabiegu nie ma', 'Taryfa pełna')),
        ('lead: niewykonalne „ustaw taryfę pełną”', zm('lead-schema.ts', 'zanim wyślesz link,', 'we wniosku ustaw taryfę pełną,')),
        ('wynik: zabiegi z innej listy przy taryfie niepełnej', zm('lead-schema.ts', 'v.category !== "pelny" || ', '')),
        ('wynik: zabiegi z innej listy w wariancie bez działalności', zm('lead-schema.ts', ' || v.variant === "bez_dzialalnosci")) {\n    ctx.addIssue({ code: "custom", path: ["otherList', ')) {\n    ctx.addIssue({ code: "custom", path: ["otherList')),
        ('lead: rekordy „z polem listy”', zm('lead-schema.ts', 'listy w pozycje[].lista', 'z polem listy')),
        ('polisa: CHECK bez taryfy pełnej', zm(sk, "or (oc_wariant is not distinct from 'gabinet' and oc_kategoria is not distinct from 'pelny')", 'or true')),
        ('polisa: grant bez kolumny', zm(sk, 'oc_zabiegi_ankieta, oc_zabiegi_inna_lista', 'oc_zabiegi_ankieta')),
    ]


WYMAGA_L3 = 'Zabieg z listy nr 3 wymaga rodzaju działalności „Gabinet podologiczny” (taryfa pełna).'   # sprzed poprawki po weryfikacji (mutacja)


def zabieg_z_innej_listy():
    """Część L – kalkulator, lead i polisa (D50); test mutacyjny MUTACJE_D50."""
    p = {n: czytaj(SN / n) for n in ('oc-skladka.js', 'lead-schema.ts', 'strefa-klienta.sql')}
    p.update({n: czytaj(K / 'design/v3' / n) for n in ('makieta-v3.html', 'oc-beauty.html', 'design-preview.html')})
    p.update({n: czytaj(SN / n) for n in ('llms.txt', 'slownik.json', 'schema-faq-oc-beauty.json')})
    for b in sprawdz_d50(p):
        blad(b)
    for opis, m in MUTACJE_D50(p):
        if m is None:
            blad('test mutacyjny części L: „%s” – brak punktu zaczepienia (zmieniony tekst?)' % opis)
        elif not sprawdz_d50(m):
            blad('test mutacyjny części L: „%s” – nie wykryto' % opis)


# ------------------------------------------------------------------ M. limit ochrony prawnej (Q8)
CYTAT_Q8 = 'q8: 100.000 zł'
PYTANIE_KLAUZULA = 'Czym jest klauzula ochrony prawnej i ile kosztuje?'
ZWROT_OP = 'Górna granica zwrotu (suma ubezpieczenia) to %s.' % ot.LIMIT_OP          # słownik; FAQ strony głównej – to samo małą literą
# na co jest limit (rok, okres, zdarzenie, sprawa, polisa) – źródła tego nie podają, więc takie słowo przy limicie to błąd
_NA_CO = (r'(?:roczn\w*|na rok|co rok\w*|w (?:skali |ciągu |każdym )?rok\w*|na okres|w (?:całym )?okresie (?:ubezpieczenia|polisy|umowy)|'
          r'(?:(?:na|za) (?:każd\w+ |jed\w+ |wszystkie )?|w każd\w+ )(?:zdarzeni\w*|spraw\w*|sp[oó]r\w*|postępowani\w*|szkod\w*|roszczeni\w*|polis\w*))')
RE_NA_CO = re.compile(r'\b' + _NA_CO, re.I)
_KWOTA = r'(?<![\d,])(\d{1,3}(?:[ .]\d{3})+|\d{4,}|\d+ (?:tys|mln)%s) zł' % KROPKA_SKROTU
RE_KWOTA = re.compile(_KWOTA)
RE_KLAUZULA = re.compile(r'ochron\w* prawn|klauzul|obrony prawnej', re.I)
# dokumenty – tylko słowa tuż przy limicie, bo dokumenty także opisują, czego nie wiemy
RE_LIMIT_NA_CO = re.compile(r'%s[^.,;()–]{0,25}?\b%s|\broczn\w+ limit|\blimit\w*[^.;()–]{0,40}?\b%s' % (re.escape(ot.LIMIT_OP), _NA_CO, _NA_CO), re.I)
# kwota przy limicie klauzuli: „limit … N zł”, „suma ubezpieczenia … N zł”, „w granicach klauzuli – do N zł”, „granica zwrotu … N zł”, „Koszty obrony prawnej, … do N zł”
RE_KWOTA_LIMITU = re.compile(r'(?:\blimit\w*|\bsum\w+ ubezpieczenia|w granicach klauzuli – do|\bgranic\w+ zwrotu|koszty obrony prawnej, )[^.;]{0,45}?' + _KWOTA, re.I)
# teksty publikowane – słowa o limicie; kwoty, które limitem nie są: suma gwarancyjna OC (także sama „suma 200 000 zł” i zakres; nie „suma
# ubezpieczenia” – tak strona OC nazywa limit klauzuli) i cena roczna
RE_LIMIT_SLOWA = re.compile(r'\blimit\w*|\bsum\w+ ubezpieczenia|\bgranic\w+ zwrotu|w granicach klauzuli|' + re.escape(ot.LIMIT_OP), re.I)
RE_SUMA_GWARANCYJNA = re.compile(r'\bsum\w*(?: gwarancyjn\w*)?(?=[\s:–(]*(?:od |do )?\d)(?:[\s:–/(,]|do\b|od\b|lub\b|albo\b|i\b|zł\b|tys%s|\d)*' % KROPKA_SKROTU, re.I)
RE_CENA_ROCZNA = re.compile(r'(?<!\d)(?<!\d )\d{1,3} zł(?: rocznie| na rok|/rok)|\bskładk\w+ roczn\w+', re.I)


def bez_klauzuli(t):
    """Strona bez dosłownej treści klauzuli (bloki gen:klauzula / GEN:klauzula)."""
    return re.sub(r'<!-- (gen|GEN):klauzula\b.*?<!-- /\1:klauzula -->', ' ', t, flags=re.S)


def zdania_m(akapity):
    """Akapity → zdania ze skrótami bez końca zdania (norm_d45, także „tys. zł”, „mln zł”); nawias i średnik zostają w zdaniu."""
    return [z for a in akapity for z in re.split(r'(?<=[.?!])\s+', re.sub(r'\b(tys|mln)\.? (?=zł)', r'\1%s ' % KROPKA_SKROTU, norm_d45(a))) if z]


def _blad_kwoty(nazwa, kwota, z):
    return '%s: limit ochrony prawnej %s zł, taryfa: %s (Q8): „%s”' % (nazwa, kwota, ot.LIMIT_OP, z[:160])


def _blad_na_co(nazwa, slowa, z):
    return '%s: „%s” – źródła nie mówią, na co jest limit ochrony prawnej (Q8): „%s”' % (nazwa, slowa, z[:160])


def limit_publikowany(nazwa, akapity):
    """Strony i teksty publikowane: w akapicie od pierwszego zdania o klauzuli każda kwota od 1 000 zł poza sumą gwarancyjną to limit z taryfy,
    a zdanie z limitem nie mówi, na co on jest (roczna może być cena). Lista wyjątków zamiast listy zakazanych brzmień – nowe zdanie
    z inną kwotą albo „w skali roku” nie wymaga nowego wzorca."""
    out = []
    for a in akapity:
        o_klauzuli = False
        for z in zdania_m([a]):
            o_klauzuli = o_klauzuli or bool(RE_KLAUZULA.search(z))
            if not o_klauzuli:
                continue
            t = RE_CENA_ROCZNA.sub(' ', RE_SUMA_GWARANCYJNA.sub(' ', z))
            out += [_blad_kwoty(nazwa, m.group(1), z) for m in RE_KWOTA.finditer(t) if m.group(1) + ' zł' != ot.LIMIT_OP]
            m = RE_LIMIT_SLOWA.search(t) and RE_NA_CO.search(t)
            if m:
                out.append(_blad_na_co(nazwa, m.group(0), z))
    return out


def limit_w_dokumencie(nazwa, wiersze):
    """Dokumenty, zdania o klauzuli: kwota limitu = taryfa także w cytatach (kwoty z CRM z kropką: „100.000 zł”), poza cytatami bez słowa,
    na co jest limit."""
    out = []
    for w in wiersze:
        for z in zdania_m([w]):
            if RE_KLAUZULA.search(z):
                out += [_blad_kwoty(nazwa, m.group(1), z) for m in RE_KWOTA_LIMITU.finditer(z) if m.group(1).replace('.', ' ') + ' zł' != ot.LIMIT_OP]
        for z in zdania_m([bez_cytatow(w)]):
            m = RE_KLAUZULA.search(z) and RE_LIMIT_NA_CO.search(z)
            if m:
                out.append(_blad_na_co(nazwa, m.group(0), z))
    return out


def sprawdz_limit_op(strony, snip):
    """Część M – strony {ścieżka względem design/v3: HTML} i snippety {plik: tekst}. Zwraca błędy."""
    out = []
    L, ZD, dopl = ot.LIMIT_OP, ot.ZDANIE_LIMITU_OP, '%d zł' % T['ochrona_prawna']['skladka']

    def tekst(html_):
        return ' '.join(segmenty_tekstu(html_, srednik=False))

    def wyc(plik, wz):
        m = re.search(wz, strony.get(plik, ''), re.S)
        return tekst(m.group(0)) if m else ''
    oc, mk, dp, pn = 'oc-beauty.html', 'makieta-v3.html', 'design-preview.html', 'strefa/panel.html'
    stopka = r'<dialog class="klauzula".*?</dialog>'
    ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', strony.get(oc, ''), re.S)
    faq_ld = [q for b in ld for x in json.loads(b.replace('<\\/', '</')).get('@graph', []) if x.get('@type') == 'FAQPage' for q in x['mainEntity']]
    faq_ld = {q['name']: q['acceptedAnswer']['text'] for q in faq_ld}
    faq_sn = {q['name']: q['acceptedAnswer']['text'] for q in json.loads(snip['schema-faq-oc-beauty.json'])['mainEntity']}
    sl = {h['id']: h for h in json.loads(snip['slownik.json'])['hasla']}
    wiersze = [w for w in snip['llms.txt'].split('\n') if w.startswith('- [Klauzula ochrony prawnej]')]
    miejsca = (
        ('oc-beauty.html #ochrona-prawna (akapit)', wyc(oc, r'<div class="clause-intro">.*?</div>'), 'za %s rocznie. %s' % (dopl, ZD)),
        ('oc-beauty.html #ochrona-prawna (fakt)', wyc(oc, r'<dt>Suma ubezpieczenia</dt>.*?</dd>') + '|', 'Suma ubezpieczenia do %s|' % L),
        ('oc-beauty.html FAQ', wyc(oc, r'<details id="pytanie-\d+"><summary>Czym jest klauzula ochrony prawnej.*?</details>'), ZD),
        ('oc-beauty.html JSON-LD FAQPage', faq_ld.get(PYTANIE_KLAUZULA, ''), ZD),
        ('schema-faq-oc-beauty.json', faq_sn.get(PYTANIE_KLAUZULA, ''), ZD),
        ('makieta-v3.html, stopka okna klauzuli', wyc(mk, stopka), 'Dopłata za klauzulę: %s rocznie. Limit: %s. ' % (dopl, L)),
        ('makieta-v3.html FAQ „Co obejmuje ochrona prawna…”', wyc(mk, r'<details id="faq-ochrona-prawna">.*?</details>'), ZWROT_OP[0].lower() + ZWROT_OP[1:]),
        ('makieta-v3.html, opis pola', wyc(mk, r'<input type="checkbox" id="prawna".*?</label>'), 'Koszty obrony prawnej, np. w sporze z klientem, do %s.' % L),
        ('design-preview.html, opis pola', wyc(dp, r'<input type="checkbox" id="k-prawna".*?</label>'), 'Koszty obrony prawnej, np. w sporze z klientem, do %s.' % L),
        ('strefa/panel.html, stopka okna klauzuli', wyc(pn, stopka), 'Dopłata: %s rocznie. Limit: %s. ' % (dopl, L)),
        ('slownik.json, „Klauzula ochrony prawnej”', sl.get('ochrona-prawna', {}).get('definicja', ''), '%s rocznie. %s' % (dopl, ZWROT_OP)),
        ('slownik.html, „Klauzula ochrony prawnej”', wyc('slownik.html', r'<article[^>]* id="haslo-ochrona-prawna".*?</article>'), ZWROT_OP),
        ('llms.txt, „Klauzula ochrony prawnej”', ' '.join(wiersze), 'dodatkowo %s rocznie. %s' % (dopl, ZD)),
        ('schema-produkt-oc-beauty.json (oferta)', json.loads(snip['schema-produkt-oc-beauty.json'])['offers']['description'],
         'klauzula ochrony prawnej (limit %s) dodatkowo %s rocznie.' % (L, dopl)),
    )
    for n, t, z in miejsca:
        if z not in t.replace(NB, ' '):
            out.append('%s: bez „%s” (limit z taryfy – Q8, decyzja zleceniodawcy z 22.12.2026)' % (n, z.rstrip('| ')))
    if not any(z['typ'] == 'koncepcja' and 'taryfa-oc-beauty.json' in z['opis'] and 'limit %s' % L in z['opis'] and 'Q8' in z['opis']
               for z in sl.get('ochrona-prawna', {}).get('zrodlo', [])):
        out.append('slownik.json, „Klauzula ochrony prawnej”: „zrodlo” bez taryfy z limitem %s i decyzją z 22.12.2026 (Q8)' % L)
    for n, ile in ((oc, 2), (mk, 2), (pn, 1)):
        out += data_gen_oc(n, strony.get(n, ''), {'op-limit': ile})
    if 'w granicach klauzuli – do {op.limit}.' not in snip['faq-oc-beauty.json'].replace(NB, ' '):
        out.append('faq-oc-beauty.json: limit ochrony prawnej bez pola {op.limit} – kwota ma być z taryfy (Q8)')
    # wszystkie strony i teksty publikowane: inna kwota limitu, „rocznie / na zdarzenie / na sprawę” przy limicie, stan sprzed decyzji
    for n, t in strony.items():
        blok = ' '.join(re.findall(r'<!-- (?:gen|GEN):klauzula\b.*?<!-- /(?:gen|GEN):klauzula -->', t, re.S))
        if L in tekst(blok):
            out.append('design/v3/%s: limit dopisany do dosłownej treści klauzuli (D30, Q8)' % n)
        t = bez_klauzuli(t)
        out += limit_publikowany('design/v3/' + n, segmenty_tekstu(t, srednik=False))
        for fr in ('treść klauzuli go nie podaje', 'suma ubezpieczenia wskazana w umowie', 'Suma ubezpieczenia wskazana w umowie'):
            if fr in tekst(t):
                out.append('design/v3/%s: „%s” – stan sprzed decyzji Q8' % (n, fr))
    for n in snip:
        s = snip[n].split('\n') if n.endswith('.txt') else [v for _, v in napisy(json.loads(snip[n]), pomin=('$comment', 'limit_zrodlo'))]
        out += limit_publikowany(n, [x.replace(NB, ' ') for x in s])
        if any('suma ubezpieczenia wskazana w umowie' in x for x in s):
            out.append('%s: „suma ubezpieczenia wskazana w umowie” zamiast limitu – stan sprzed decyzji Q8' % n)
    return out


def MUTACJE_LIMITU(strony, snip):
    """Test mutacyjny części M: brak limitu, inna kwota i „rocznie” przy limicie w każdym miejscu."""
    def zm(d, k, a, b, ile=1):
        return dict(d, **{k: d[k].replace(a, b, ile)}) if a in d.get(k, '') else None
    nb = '&nbsp;'
    oc, mk, dp, pn, sh = 'oc-beauty.html', 'makieta-v3.html', 'design-preview.html', 'strefa/panel.html', 'slownik.html'
    L, Lh = ot.LIMIT_OP, ot.LIMIT_OP.replace(' ', nb)
    inna, inna_h = '50 000 zł', '50%s000%szł' % (nb, nb)
    dg = '<span data-gen="op-limit">%s</span>' % Lh
    zd_h = html_ty(ot.ZDANIE_LIMITU_OP)
    out = []
    # (plik, opis miejsca, fragment z limitem, to samo bez limitu, inna kwota, „rocznie”)
    for k, n, a, bez in (
            (oc, 'akapit', 'do%s%s. Pełna' % (nb, dg), 'poniżej. Pełna'),
            (oc, 'fakt', '<dd>do%s%s</dd>' % (nb, dg), '<dd>wskazana w%sumowie</dd>' % nb),
            (oc, 'FAQ', zd_h, ''),
            (oc, 'FAQPage w JSON-LD', ot.ZDANIE_LIMITU_OP, ''),
            (mk, 'stopka okna klauzuli', 'Limit:&nbsp;%s.' % dg, ''),
            (mk, 'FAQ o ochronie prawnej', 'to %s.' % dg, 'jest wskazana w%sumowie.' % nb),
            (mk, 'opis pola', 'klientem, do %s.' % Lh, 'klientem.'),
            (dp, 'opis pola', 'klientem, do %s.' % Lh, 'klientem.'),
            (pn, 'stopka okna klauzuli', 'Limit:&nbsp;%s.' % dg, ''),
            (sh, 'hasło', 'to %s.' % Lh, 'jest wskazana w%sumowie.' % nb)):
        kw, b50 = (Lh, inna_h) if Lh in a else (L, inna)
        out += [('%s, %s: bez limitu' % (k, n), zm(strony, k, a, bez), snip),
                ('%s, %s: 50 000 zł' % (k, n), zm(strony, k, a, a.replace(kw, b50)), snip),
                ('%s, %s: limit „rocznie”' % (k, n), zm(strony, k, a, a.replace(kw, kw + ' rocznie')), snip)]
    for k, a, bez in (('llms.txt', ot.ZDANIE_LIMITU_OP, ''), ('slownik.json', ZWROT_OP, 'Suma ubezpieczenia jest wskazana w umowie.'),
                      ('schema-faq-oc-beauty.json', ot.ZDANIE_LIMITU_OP, ''), ('schema-produkt-oc-beauty.json', ' (limit %s)' % L, '')):
        out += [('%s: bez limitu' % k, strony, zm(snip, k, a, bez)), ('%s: 50 000 zł' % k, strony, zm(snip, k, a, a.replace(L, inna))),
                ('%s: limit „rocznie”' % k, strony, zm(snip, k, a, a.replace(L, L + ' rocznie')))]
    dop = '. Pełna treść, z'
    out += [
        ('dodatkowe zdanie: limit na zdarzenie', zm(strony, oc, dop, '. Limit klauzuli to %s na każde zdarzenie. Pełna treść, z' % Lh), snip),
        ('dodatkowe zdanie: limit na sprawę', zm(strony, oc, dop, '. Klauzula ma limit na sprawę. Pełna treść, z'), snip),
        ('dodatkowe zdanie: roczny limit', zm(strony, 'tax-protect.html', '</main>', '<p>Klauzula ochrony prawnej ma roczny limit %s.</p></main>' % Lh), snip),
        ('dodatkowe zdanie: inna kwota na innej stronie', zm(strony, 'tax-protect.html', '</main>', '<p>Klauzula ochrony prawnej w OC ma limit 200%s000%szł.</p></main>' % (nb, nb)), snip),
        ('dodatkowe zdanie: „Limit klauzuli…” z inną kwotą', zm(strony, 'tax-protect.html', '</main>', '<p>%s</p></main>' % ZDANIA_BLEDNE_LIMITU[0]), snip),
        ('llms.txt: „Limit klauzuli…” z inną kwotą', strony, zm(snip, 'llms.txt', '- [Klauzula ochrony prawnej]', ZDANIA_BLEDNE_LIMITU[0] + '\n- [Klauzula ochrony prawnej]')),
        ('slownik.json: „Limit … jest roczny” za limitem', strony, zm(snip, 'slownik.json', ZWROT_OP, ZWROT_OP + ' Limit klauzuli jest roczny.')),
        ('slownik.json: źródła hasła bez taryfy', strony, zm(snip, 'slownik.json', 'limit %s; limit – decyzja' % L, 'limit – decyzja')),
        ('adnotacja o źródle limitu wraca do okna klauzuli', zm(strony, mk, 'Limit:&nbsp;%s.' % dg, 'Limit:&nbsp;%s. Limit według programu OC – treść klauzuli go nie podaje.' % dg), snip),
        ('limit dopisany do treści klauzuli', zm(strony, pn, 'stanowi górną granicę odpowiedzialności Ubezpieczyciela', 'stanowi górną granicę odpowiedzialności Ubezpieczyciela (%s)' % Lh), snip),
        ('faq-oc-beauty.json: inna kwota wpisana na stałe', strony, zm(snip, 'faq-oc-beauty.json', 'do {op.limit}.', 'do 50 000 zł.')),
        ('faq-oc-beauty.json: ta sama kwota wpisana na stałe', strony, zm(snip, 'faq-oc-beauty.json', 'do {op.limit}.', 'do %s.' % L)),
    ]
    return out


# akapity, które kontrola tekstów publikowanych musi zgłosić (inna kwota; na co jest limit) – brzmienia spoza listy miejsc
ZDANIA_BLEDNE_LIMITU = (
    'Limit klauzuli ochrony prawnej to 50 000 zł.',
    'Suma ubezpieczenia klauzuli ochrony prawnej to 50 000 zł.',
    'Klauzula ochrony prawnej pokrywa koszty do 50 000 zł.',
    'Klauzula ochrony prawnej ma limit 50 tys. zł.',
    'Klauzula ochrony prawnej kosztuje 92 zł rocznie. Zwraca do 50 000 zł.',
    'Limit klauzuli jest roczny.',
    'Klauzula ochrony prawnej kosztuje 92 zł rocznie. Limit jest roczny.',
    'Klauzula ma limit %s w skali roku.' % ot.LIMIT_OP,
    'Klauzula ochrony prawnej: do %s w ciągu roku.' % ot.LIMIT_OP,
    'Klauzula: limit na wszystkie zdarzenia %s.' % ot.LIMIT_OP,
    'Koszty ochrony prawnej – do %s na jeden spór.' % ot.LIMIT_OP,
    'Klauzula ochrony prawnej: %s to limit, który odnawia się co roku.' % ot.LIMIT_OP,
    'Klauzula ochrony prawnej – limit %s rocznie, dopłata 92 zł rocznie.' % ot.LIMIT_OP)
# zdania poprawne: sumy gwarancyjne i limity innych produktów obok klauzuli, cena roczna klauzuli w tym samym zdaniu
ZDANIA_BEZ_LIMITU_OP = (
    'Klauzula ochrony prawnej (limit %s) dodatkowo 92 zł rocznie.' % ot.LIMIT_OP,
    'Wariant: 350 zł rocznie, suma gwarancyjna 50 000 zł, klauzula ochrony prawnej – taka sama jak w OC gabinetu: +92 zł rocznie.',
    'Limit assistance to 10 000 zł na rok polisowy.',
    'Klauzula ochrony prawnej +92 zł rocznie przy sumach gwarancyjnych 100 000 / 200 000 / 300 000 zł.',
    'Suma 200 000 zł: 790 zł, z klauzulą ochrony prawnej 882 zł rocznie.',
    'Składka zależy od klauzuli ochrony prawnej i sumy gwarancyjnej (100 000, 200 000 albo 300 000 zł), a składka roczna wariantu to 350 zł.')


def limit_op():
    """Część M – strony i teksty publikowane; test mutacyjny MUTACJE_LIMITU."""
    v3 = K / 'design/v3'
    strony = {p.relative_to(v3).as_posix(): czytaj(p) for p in sorted(v3.rglob('*.html'))}
    snip = {n: czytaj(SN / n) for n in ('llms.txt', 'slownik.json', 'faq-oc-beauty.json', 'schema-faq-oc-beauty.json', 'schema-produkt-oc-beauty.json',
                                        'taryfa-oc-beauty.json')}
    for b in ot.kontrola_limitu_op():
        blad('oc_taryfa.py: ' + b)
    bazowe = sprawdz_limit_op(strony, snip)
    for b in bazowe:
        blad(b)
    for opis, st, sn in MUTACJE_LIMITU(strony, snip):
        if st is None or sn is None:
            blad('test mutacyjny części M (Q8) – mutacja bez punktu zaczepienia (tekst się zmienił?): %s' % opis)
        elif not set(sprawdz_limit_op(st, sn)) - set(bazowe):
            blad('test mutacyjny części M (Q8) – mutacja niewykryta: %s' % opis)
    for z in ZDANIA_BLEDNE_LIMITU:
        if not limit_publikowany('przykład', [z]):
            blad('test mutacyjny części M (Q8) – zdanie niewykryte: „%s”' % z)
    for z in ZDANIA_BEZ_LIMITU_OP:
        for b in limit_publikowany('przykład', [z]) + limit_w_dokumencie('przykład', [z]):
            blad('test mutacyjny części M (Q8) – fałszywe trafienie: %s' % b)


def pytania_otwarte(d00):
    """Pytania Q z 00 (OC po Aneksie nr 5) bez odpowiedzi „**Rozstrzygnięte…” – zapis jak w D43: „Q9–Q13 i Q15”."""
    nr = sorted(int(m.group(1)) for m in re.finditer(r'^\| Q(\d+) \|.*$', d00, re.M) if not m.group(0).split(' | ')[-1].startswith('**Rozstrzygnięte'))
    zakresy = []
    for n in nr:
        if zakresy and zakresy[-1][1] == n - 1:
            zakresy[-1][1] = n
        else:
            zakresy.append([n, n])
    z = ['Q%d' % a if a == b else 'Q%d–Q%d' % (a, b) for a, b in zakresy]
    return ' i '.join([', '.join(z[:-1]), z[-1]] if len(z) > 1 else z)


def sprawdz_q8(dok):
    """Część M w dokumentach. dok – {ścieżka względem docs/koncepcja: tekst}. Zwraca błędy."""
    out = []
    d00 = dok['00-koncepcja-portalu-beautypolisa.md']

    def wiersz(id_):
        m = re.findall(r'^\| %s \|.*$' % id_, d00, re.M)
        return m[0] if len(m) == 1 else ''
    q8 = wiersz('Q8')
    odp = q8.split(' | ')[-1]
    if not odp.startswith('**Rozstrzygnięte 22.12.2026 (limit):** zleceniodawca (dosłownie, cała odpowiedź): „%s”' % CYTAT_Q8):
        out.append('00: Q8 nie zaczyna odpowiedzi od „**Rozstrzygnięte 22.12.2026 (limit):**” z dosłownym cytatem „%s”' % CYTAT_Q8)
    glowna, _, dawny = odp.partition('Dawny wariant roboczy (do 22.12.2026):')
    decyzja, _, reszta = glowna.partition('**Interpretacja wykonawcy (nie cytat):**')
    _, _, otwarte = reszta.partition('**Otwarte (nie blokuje):**')
    for czesc, tekst, slowa in (
            ('wniosek', decyzja, ('portal podaje limit %s' % ot.LIMIT_OP, ot.ZDANIE_LIMITU_OP, 'Suma ubezpieczenia: do %s' % ot.LIMIT_OP, 'FAQPage', 'FAQ strony głównej',
                                  'słownika', '`llms.txt`', 'Strefie Klienta', '`ochrona_prawna.limit`', 'D30')),
            ('interpretacja wykonawcy', reszta, ('w granicach klauzuli', 'stawek minimalnych')),
            ('otwarte', otwarte, ('na zdarzenie, czy na okres ubezpieczenia', 'zleceniodawca nie był pytany', 'opis jak w CRM')),
            ('dawny wariant roboczy', dawny, ('z adnotacją źródła', 'bez limitu')),
            ('pytanie', q8, ('zadane zleceniodawcy tylko w części o limicie: „Czy na portalu podajemy limit %s dla ochrony prawnej?”' % ot.LIMIT_OP,))):
        for x in slowa:
            if x not in tekst:
                out.append('00: Q8 (%s) bez „%s”' % (czesc, x))
    if 'Q8: limit %s' % ot.LIMIT_OP not in wiersz('D30') or 'treść klauzuli, która limitu nie podaje, bez zmian' not in wiersz('D30'):
        out.append('00: D30 bez dopisku o limicie (Q8) i o treści klauzuli bez zmian')
    d43 = wiersz('D43')
    otw = pytania_otwarte(d00)
    if 'Pytania otwarte %s –' % otw not in d43 or 'Q8 – 22.12.2026' not in d43:
        out.append('00: D43 – pytania otwarte inne niż w rejestrze (%s) albo Q8 bez daty rozstrzygnięcia' % otw)
    # Q8 rozstrzygnięte tylko w części o limicie – skróty (D43, nagłówek, 02, 04, 05) nie mogą przypisywać zleceniodawcy decyzji o opisie pola
    if 'opis przy polu nadal otwarty, zleceniodawca nie był o niego pytany' not in d43:
        out.append('00: D43 – Q8 bez zastrzeżenia, że opis przy polu jest nadal otwarty (zleceniodawca nie był pytany)')
    for n, ile in (('02-architektura-i-bezpieczenstwo.md', 1), ('04-seo-geo-i-schema.md', 1), ('05-strategia-tresci.md', 2)):
        zapisy = re.findall(r'ytania o OC po Aneksie nr 5[^.;|]*? 00, (Q[^.;|]*)', dok[n])
        if len(zapisy) != ile or not all('otwarte %s, a z Q8 – opis przy polu ochrony prawnej' % otw in z for z in zapisy):
            out.append('%s: pytania o OC po Aneksie nr 5 inne niż w 00 (otwarte %s, a z Q8 – opis przy polu): %s' % (n, otw, zapisy))
    if not re.search(r'^\*\*OC po Aneksie nr 5 \(D43\) – pytania Q1–Q15\*\*.*Q8 – 22\.12\.2026 \(limit', d00, re.M):
        out.append('00: wstęp do Q1–Q15 nie wymienia Q8 wśród rozstrzygniętych (22.12.2026)')
    if not re.search(r'(?:ostatnia aktualizacja: |wcześniej )22 grudnia 2026 – (?:(?!\b21 grudnia)[^|])*?limit ochrony prawnej %s(?:(?!\b21 grudnia)[^|])*Q8 rozstrzygnięte decyzją zleceniodawcy w części o limicie' % re.escape(ot.LIMIT_OP), d00):
        out.append('00: nagłówek bez aktualizacji z 22 grudnia 2026 albo bez zakresu decyzji – „w części o limicie” (Q8)')
    for n, slowa in (('10-design-v3-old-money.md', (ot.ZDANIE_LIMITU_OP, 'suma ubezpieczenia do %s' % ot.LIMIT_OP, '„Limit: %s.”' % ot.LIMIT_OP, 'data-gen="op-limit"')),
                     ('05-strategia-tresci.md', ('limit – „do %s” w granicach klauzuli' % ot.LIMIT_OP,)),
                     ('02-architektura-i-bezpieczenstwo.md', ('`ochrona_prawna.limit`',)), ('04-seo-geo-i-schema.md', ('`{op.limit}`',)),
                     ('11-strefa-klienta.md', ('dopłata i limit %s z taryfy programu' % ot.LIMIT_OP, 'przy samej polisie limitu nie dopisujemy'))):
        for x in slowa:
            if x not in dok[n]:
                out.append('%s: bez „%s” (Q8)' % (n, x))
    # w dokumentach także: inna kwota limitu, „rocznie / na zdarzenie” przy limicie, zapisy sprzed decyzji (poza historią w Q8)
    for n, t in dok.items():
        t = norm(t).replace(q8, '') if n.startswith('00-') else norm(t)
        out += limit_w_dokumencie(n, t.split('\n'))
        for fr in ('FAQ bez limitu', 'limit wg programu w CRM', 'z adnotacją, że pochodzi z programu w CRM'):
            if fr in t:
                out.append('%s: „%s” – zapis sprzed decyzji Q8' % (n, fr))
    return out


def MUTACJE_Q8(dok):
    """[(opis, dok)] – każda mutacja musi dać nowy błąd części M w dokumentach."""
    n00, n10, n11 = '00-koncepcja-portalu-beautypolisa.md', '10-design-v3-old-money.md', '11-strefa-klienta.md'
    n02, n04, n05 = '02-architektura-i-bezpieczenstwo.md', '04-seo-geo-i-schema.md', '05-strategia-tresci.md'
    inna, otw = '50 000 zł', pytania_otwarte(dok[n00])
    pierwsze = otw.split('–')[0].split(' ')[0].rstrip(',')

    def zm(n, a, b, ile=-1):
        return {**dok, n: dok[n].replace(a, b, ile)} if a in dok[n] else None

    def zw(id_, a, b):
        m = re.search(r'^\| %s \|.*$' % id_, dok[n00], re.M)
        return {**dok, n00: dok[n00][:m.start()] + m.group(0).replace(a, b) + dok[n00][m.end():]} if m and a in m.group(0) else None

    def ostatnia(id_):
        m = re.search(r'^\| %s \|.*$' % id_, dok[n00], re.M)
        return ' | ' + m.group(0).split(' | ')[-1] if m else ''
    return [
        ('Q8 znowu otwarte', zw('Q8', '**Rozstrzygnięte 22.12.2026 (limit):**', '**Do odpowiedzi:**')),
        ('Q8: cytat w innym zapisie', zw('Q8', '„%s”' % CYTAT_Q8, '„100 000 zł”')),
        ('Q8: wniosek z inną kwotą', zw('Q8', 'portal podaje limit %s' % ot.LIMIT_OP, 'portal podaje limit 50 000 zł')),
        ('Q8: opis przy polu jako rozstrzygnięty', zw('Q8', 'o tę część zleceniodawca nie był pytany', 'tę część zleceniodawca potwierdził')),
        ('Q8: bez otwartego pytania o zdarzenie albo okres', zw('Q8', 'czy limit jest na zdarzenie, czy na okres ubezpieczenia', 'zakres limitu')),
        ('Q8: interpretacja jako decyzja', zw('Q8', '**Interpretacja wykonawcy (nie cytat):**', '**Decyzja zleceniodawcy:**')),
        ('Q8: bez dawnego wariantu roboczego', zw('Q8', 'Dawny wariant roboczy (do 22.12.2026):', 'Uwaga:')),
        ('Q8: pytanie bez zakresu', zw('Q8', 'tylko w części o limicie', 'w całości')),
        ('D30 bez dopisku', zw('D30', 'Q8: limit', 'limit')),
        ('D43: Q8 otwarte', zw('D43', 'Pytania otwarte ', 'Pytania otwarte Q8, ')),
        ('D43: Q8 bez zastrzeżenia o opisie przy polu', zw('D43', ' – opis przy polu nadal otwarty, zleceniodawca nie był o niego pytany', '')),
        ('nagłówek: Q8 rozstrzygnięte w całości', zm(n00, 'decyzją zleceniodawcy w części o limicie', 'decyzją zleceniodawcy')),
        ('rejestr: %s rozstrzygnięte, streszczenia bez zmian' % pierwsze, zw(pierwsze, ostatnia(pierwsze), ' | **Rozstrzygnięte:** ' + ostatnia(pierwsze)[3:])),
        ('02: dawny zakres pytań otwartych', zm(n02, '00, Q1–Q15: otwarte ' + otw, '00, Q5–Q13')),
        ('04: dawny zakres pytań otwartych', zm(n04, '00, Q1–Q15: otwarte ' + otw, '00, Q1–Q13 (Q1–Q4 rozstrzygnięte)')),
        ('05: dawny zakres pytań otwartych (A2.1)', zm(n05, '00, Q1–Q15: otwarte ' + otw, '00, Q1–Q13 (Q1–Q4 rozstrzygnięte)')),
        ('05: dawny zakres pytań otwartych (decyzje)', zm(n05, '00, Q1–Q15 (otwarte ' + otw, '00, Q1–Q13 (')),
        ('04: Q8 bez zastrzeżenia o opisie przy polu', zm(n04, ', a z Q8 – opis przy polu ochrony prawnej', '')),
        ('04: limit z inną kwotą', zm(n04, 'z limitem %s' % ot.LIMIT_OP, 'z limitem ' + inna)),
        ('05: limit z inną kwotą', zm(n05, '„do %s” w granicach' % ot.LIMIT_OP, '„do %s” w granicach' % inna)),
        ('05: limit bez kwoty', zm(n05, 'limit – „do %s” w granicach klauzuli' % ot.LIMIT_OP, 'limit w granicach klauzuli')),
        ('10: stopka okna z inną kwotą', zm(n10, '„Limit: %s.”' % ot.LIMIT_OP, '„Limit: %s.”' % inna)),
        ('10: inna kwota w nowym cytacie', zm(n10, 'Treść klauzuli limitu nie podaje', 'Na stronie: „Limit klauzuli to %s”. Treść klauzuli limitu nie podaje' % inna)),
        ('11: limit w skali roku', zm(n11, 'dopłata i limit %s z taryfy' % ot.LIMIT_OP, 'dopłata i limit klauzuli w skali roku z taryfy')),
        ('wstęp do Q1–Q15 bez Q8', zm(n00, 'Q8 – 22.12.2026 (limit', 'Q8 otwarte (limit')),
        ('nagłówek bez Q8', zm(n00, 'wcześniej tego dnia – limit ochrony prawnej', 'wcześniej tego dnia – suma')),
        ('10: adnotacja o źródle', zm(n10, 'bez adnotacji o źródle, która była tam do czasu decyzji', 'z adnotacją, że pochodzi z programu w CRM')),
        ('10: zdanie o limicie z inną kwotą', zm(n10, ot.ZDANIE_LIMITU_OP, ot.ZDANIE_LIMITU_OP.replace(ot.LIMIT_OP, '50 000 zł'))),
        ('11: limit z inną kwotą', zm(n11, 'dopłata i limit %s' % ot.LIMIT_OP, 'dopłata i limit 50 000 zł')),
        ('11: limit roczny', zm(n11, 'dopłata i limit %s z taryfy' % ot.LIMIT_OP, 'dopłata i limit %s rocznie z taryfy' % ot.LIMIT_OP)),
    ]


def limit_op_dokumenty():
    """Część M w dokumentach (Q8) i test mutacyjny MUTACJE_Q8."""
    dok = {n: czytaj(K / n) for n in dict.fromkeys(DOKUMENTY + ['../../DESIGN.md', BRIEF_Q6, BRIEF_D45, BRIEF_Q7, 'do-crm/2026-12-21-Q14-wariant-bez-dzialalnosci.md'])}
    bazowe = sprawdz_q8(dok)
    for b in bazowe:
        blad(b)
    for opis, d in MUTACJE_Q8(dok):
        if d is None:
            blad('test mutacyjny części M (dokumenty) – mutacja bez punktu zaczepienia (tekst się zmienił?): %s' % opis)
        elif not set(sprawdz_q8(d)) - set(bazowe):
            blad('test mutacyjny części M (dokumenty) – mutacja niewykryta: %s' % opis)


# ------------------------------------------------------------------ N. sumy pełną kwotą (Q9)
CYTAT_Q9 = 'pełna'
# skrót kwoty: „tys.”, „tysięcy”, „mln” – sprawdzany, gdy obok stoi liczba albo „zł” (nie „tysiące razy dziennie”)
# (także zapisany łącznie z liczbą – „200tys. zł” – i wielkimi literami – „200 TYS. ZŁ”)
RE_SKROT = re.compile(r'(?<![a-ząćęłńóśźż])(?:tys\b\.?|tysi[ąę]c\w*|mln\b\.?|milion\w*)', re.I)
RE_ZA_SKROTEM = re.compile(r'\s*(?:zł|PLN|złot)', re.I)
RE_PRZED_SKROTEM = re.compile(r'\d[\d\s,./–-]*$')
# jedyny dozwolony skrót: progi przychodu firmy w Tax Protect (przychód, nie suma) – decyzja Q9 ich nie dotyczy
RE_PROG_TAX = re.compile(r'\b(?:do|powyżej) (?:(?:250|500) tys\.|[13] mln)(?: zł)?')
STRONY_PROGOW = {'makieta-v3.html', 'tax-protect.html', 'slownik.html', 'llms.txt', 'slownik.json', 'schema-produkt-tax-protect.json', 'lead-schema.ts', 'schema.sql'}
RE_PRZYCHOD = re.compile(r'przych[oó]d|revenue', re.I)
RE_SUMA_PRZED = re.compile(r'\bsum\w*(?: gwarancyjn\w*| ubezpieczenia)?:? $', re.I)
# wyliczenie albo zakres skrócone bez „tys.”: „100–300 000 zł”, „100, 200 albo 300 000 zł”, „50 lub 100 000 zł” – pierwsza liczba czytana dosłownie
_SUMY = '|'.join(sorted({str(s // 1000) for s in list(T['sumy']) + [T['bez_dzialalnosci']['suma']]}))
RE_NIEPELNE = re.compile(r'(?<![\d.,])(?<!\d )(?:%s)(?: ?[–/-] ?|, ?| (?:i|lub|albo|do|oraz) )(?:%s) 000\b' % (_SUMY, _SUMY))
# pełna kwota w innym zapisie niż „200 000 zł”: bez odstępu („200000 zł”) albo z kropką („200.000 zł”, „100.000–300.000 zł” – tak pisze CRM,
# dlatego tylko w plikach publikowanych, nie w dokumentach); wyjątek: dosłowny cytat odpowiedzi na Q14 („350 zł rocznie, suma gwarancyjna
# 50.000 zł”) w komentarzach trzech plików
RE_INNY_ZAPIS = re.compile(r'(?<![\d.,])(?<!\d )(?:%s)\.?000(?=(?:(?: ?[–/-] ?|, ?| (?:i|lub|albo|do|oraz) )(?:%s)[. ]?000)* ?(?:zł|PLN))' % (_SUMY, _SUMY), re.I)
CYTAT_Q14_ZAPIS = ('50.000 zł”', ('taryfa-oc-beauty.json', 'oc-skladka.js', 'makieta-v3.html'))


def _norm_n(t):
    """Tekst bez encji, twardych spacji i zapisów \\u00a0 ze skryptów."""
    return _norm_j(re.sub(r'\\u00a0|\\u202f', ' ', t.replace('\\u2013', '–')))


def skroty_sum(nazwa, rodzaj, t):
    """Błędy w jednym fragmencie. rodzaj: 'js' – napis ze skryptu (także sam skrót, bo kwotę skleja kod), 'zrodlo' – wiersz pliku razem
    z komentarzami (tylko skrót przed „zł”), pozostałe – tekst czytany przez ludzi."""
    out, plik = [], nazwa.rsplit('/', 1)[-1]
    t = _norm_n(t)
    if RE_SKROT.search(t):
        progi = []
        for m in RE_PROG_TAX.finditer(t) if plik in STRONY_PROGOW else ():
            sam = re.sub(r'^.*[\'">]$', '', t[:m.start()]) == '' and re.sub(r'^[\'"<].*$', '', t[m.end():]) == ''   # cała etykieta albo cały napis
            if (sam or RE_PRZYCHOD.search(t)) and not RE_SUMA_PRZED.search(t[:m.start()]):
                progi.append(m.span())
        for m in RE_SKROT.finditer(t):
            zl = RE_ZA_SKROTEM.match(t, m.end())
            if not (zl or rodzaj == 'js' or (rodzaj != 'zrodlo' and RE_PRZED_SKROTEM.search(t[:m.start()]))):
                continue
            if not any(a <= m.start() < b for a, b in progi):
                out.append('%s: „…%s…” – suma skrótem; sumy pełną kwotą („200 000 zł”), „tys. zł” tylko przy progach przychodu Tax Protect (00, Q9)'
                           % (nazwa, t[max(0, m.start() - 60):m.end() + 20]))
    out += ['%s: „…%s…” – wyliczenie sum skrócone; każda suma pełną kwotą („100 000, 200 000 albo 300 000 zł”; 00, Q9)'
            % (nazwa, t[max(0, m.start() - 40):m.end() + 20]) for m in RE_NIEPELNE.finditer(t)]
    cytat, pliki = CYTAT_Q14_ZAPIS
    out += ['%s: „…%s…” – suma w innym zapisie; na portalu „200 000 zł” (00, Q9)' % (nazwa, t[max(0, m.start() - 40):m.end() + 20])
            for m in RE_INNY_ZAPIS.finditer(t) if not (rodzaj == 'zrodlo' and plik in pliki and t.startswith(cytat, m.start()))]
    return out


_PAMIEC_N = {}


def sumy_pelna_kwota(nazwa, t):
    """Wszystkie skrócone sumy w pliku publikowanym: tekst widoczny, atrybuty, JSON i JSON-LD, wiersze llms.txt (tekst, nie samo źródło – skrót
    bez „zł” też jest błędem), napisy skryptów oraz wiersze źródła (komentarze)."""
    if (nazwa, t) not in _PAMIEC_N:
        out = []
        if nazwa.endswith(('.html', '.json', '.txt')):
            for rodzaj, ak in akapity_j(nazwa, t):
                out += skroty_sum(nazwa, rodzaj, ak)
        if nazwa.endswith('.js'):
            for a, b in re.findall(r"'((?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*)\"", re.sub(r'/\*.*?\*/|(?<![:\w"\'])//[^\n]*', ' ', t, flags=re.S)):
                out += skroty_sum(nazwa, 'js', a or b)
        for w in t.split('\n'):
            if re.search(r'tys|mln|milion|000', w, re.I):
                out += skroty_sum(nazwa, 'zrodlo', w)
        _PAMIEC_N[(nazwa, t)] = list(dict.fromkeys(out))
    return _PAMIEC_N[(nazwa, t)]


def sprawdz_sumy(strony, snip):
    """Część N – {ścieżka względem design/v3: HTML} i {plik snippets: tekst}. Zwraca błędy."""
    out = [b for n, t in strony.items() for b in sumy_pelna_kwota('design/v3/' + n, t)]
    out += [b for n, t in snip.items() for b in sumy_pelna_kwota(n, t)]
    # zapis z jednego źródła: funkcje oc_taryfa i elementy data-gen, nagłówki tabel taryfy i kafelki sum
    oc, mk, dp = strony.get('oc-beauty.html', ''), strony.get('makieta-v3.html', ''), strony.get('design-preview.html', '')
    pelne = [ot.suma_pelna(s) for s in T['sumy']]
    for n, t in (('oc-beauty.html', oc), ('makieta-v3.html', mk), ('design-preview.html', dp)):
        nagl = re.search(r'<thead><tr><th scope="col">Taryfa \(zakres na certyfikacie\)</th>(.*?)</tr></thead>', t, re.S)
        if not nagl or [html_unescape(x) for x in re.findall(r'<th scope="col">([^<]*)</th>', nagl.group(1))] != pelne:
            out.append('design/v3/%s: nagłówki tabeli taryfy inne niż %s (Q9)' % (n, ' | '.join(pelne)))
        if n != 'oc-beauty.html' and [html_unescape(x) for x in re.findall(r'<span class="opt-suma">([^<]*)</span>', t)] != pelne:
            out.append('design/v3/%s: kafelki sum inne niż %s (Q9)' % (n, ' | '.join(pelne)))
    if html_unescape(''.join(re.findall(r'<dt>Suma ubezpieczenia</dt><dd>([^<]*)</dd>', strony.get('tax-protect.html', '')))) != '50%s000 lub 100%s000%szł' % (NB, NB, NB):
        out.append('design/v3/tax-protect.html: suma ubezpieczenia w hero inna niż „50 000 lub 100 000 zł” (Q9)')
    return out


def MUTACJE_SUM(strony, snip):
    """Test mutacyjny części N: skrót „tys. zł” w każdym rodzaju miejsca."""
    def zm(d, k, a, b, ile=1):
        return dict(d, **{k: d[k].replace(a, b, ile)}) if a in d.get(k, '') else None
    nb = '&nbsp;'
    oc, mk, dp, pn, sh, tx = 'oc-beauty.html', 'makieta-v3.html', 'design-preview.html', 'strefa/panel.html', 'slownik.html', 'tax-protect.html'
    h = lambda n: '%d%s000%szł' % (n, nb, nb)
    s = lambda n: '%d%stys.%szł' % (n, nb, nb)
    opis = 'Program ERGO Hestia, sumy 100 000–300 000 zł. Oblicz składkę.'
    opis_s = 'Program ERGO Hestia, sumy 100–300 tys. zł. Oblicz składkę.'
    m = [
        ('hero strony głównej', mk, 'data-gen="oc-sumy-gabinet">100%s000–300%s000%szł' % (nb, nb, nb), 'data-gen="oc-sumy-gabinet">100–300%stys.%szł' % (nb, nb)),
        ('hero strony OC', oc, 'data-gen="oc-sumy">50%s000–300%s000%szł' % (nb, nb, nb), 'data-gen="oc-sumy">50–300%stys.%szł' % (nb, nb)),
        ('hero strony OC: „50–300 000 zł”', oc, 'data-gen="oc-sumy">50%s000–300' % nb, 'data-gen="oc-sumy">50–300'),
        ('hero strony OC, nota', oc, 'suma gwarancyjna 100%s000, 200%s000 albo 300%s000%szł' % (nb, nb, nb, nb), 'suma gwarancyjna 100, 200 albo 300%stys.%szł' % (nb, nb)),
        ('kafelek sumy', mk, '<span class="opt-suma">%s' % h(200), '<span class="opt-suma">%s' % s(200)),
        ('kafelek sumy w podglądzie', dp, '<span class="opt-suma">%s' % h(200), '<span class="opt-suma">%s' % s(200)),
        ('tabela taryfy na stronie głównej', mk, '<th scope="col">%s</th>' % h(200), '<th scope="col">%s</th>' % s(200)),
        ('tabela taryfy na stronie OC', oc, '<th scope="col">%s</th>' % h(200), '<th scope="col">%s</th>' % s(200)),
        ('tabela taryfy w podglądzie', dp, '<th scope="col">%s</th>' % h(200), '<th scope="col">%s</th>' % s(200)),
        ('tabela wariantu 50 000 zł', oc, '<th scope="row">Suma gwarancyjna</th><td>%s' % h(50), '<th scope="row">Suma gwarancyjna</th><td>%s' % s(50)),
        ('opis wariantu pod pytaniem', mk, 'rocznie, suma gwarancyjna %s' % h(50), 'rocznie, suma gwarancyjna %s' % s(50)),
        ('przykładowa polisa Strefy na stronie głównej', mk, '<dt>Suma gwarancyjna</dt><dd>%s' % h(200), '<dt>Suma gwarancyjna</dt><dd>%s' % s(200)),
        ('polisa w Strefie Klienta', pn, '<dd class="money">%s' % h(200), '<dd class="money">%s' % s(200)),
        ('nota w Strefie Klienta', pn, 'suma %s: 790' % h(200), 'suma %s: 790' % s(200)),
        ('FAQ strony głównej', mk, '(100%s000, 200%s000 albo 300%s000%szł)' % (nb, nb, nb, nb), '(100, 200 albo 300%stys.%szł)' % (nb, nb)),
        ('FAQ strony głównej: „100, 200 albo 300 000 zł”', mk, '(100%s000, 200%s000 albo 300' % (nb, nb), '(100, 200 albo 300'),
        ('FAQ strony OC', oc, '<p>Listy zabiegów programu:', '<p>Suma gwarancyjna to %s.</p> <p>Listy zabiegów programu:' % s(200)),
        ('meta description strony OC', oc, '<meta name="description" content="', '<meta name="description" content="Suma 200 tys. zł. '),
        ('meta description: zakres', oc, opis, opis_s),
        ('og:description strony OC', oc, '<meta property="og:description" content="', '<meta property="og:description" content="Suma 200 tys. zł. '),
        ('JSON-LD strony OC', oc, 'sumy gwarancyjne 100 000–300 000 zł, do 5', 'sumy gwarancyjne 100–300 tys. zł, do 5'),
        ('JSON-LD strony OC, FAQPage', oc, 'suma gwarancyjna 100 000 zł) do', 'suma gwarancyjna 100 tys. zł) do'),
        ('słownik HTML', sh, 'wybierasz 100%s000, 200%s000 albo 300%s000%szł' % (nb, nb, nb, nb), 'wybierasz 100, 200 albo 300%stys.%szł' % (nb, nb)),
        ('słownik HTML, przykład', sh, 'sumie gwarancyjnej %s' % h(200), 'sumie gwarancyjnej %s' % s(200)),
        ('dymek pojęcia na stronie OC', oc, 'wybierasz 100\u00a0000, 200\u00a0000 albo 300\u00a0000\u00a0zł', 'wybierasz 100, 200 albo 300\u00a0tys.\u00a0zł'),
        ('opis wyniku w podglądzie', dp, 'suma %s: 790' % h(200), 'suma %s: 790' % s(200)),
        ('suma w hero Tax Protect', tx, '50%s000 lub 100%s000%szł</dd>' % (nb, nb, nb), '50 lub 100%stys.%szł</dd>' % (nb, nb)),
        ('kafelek sumy Tax Protect', mk, '<label for="t-s2">%s' % h(100), '<label for="t-s2">%s' % s(100)),
        ('nagłówek taryfy Tax Protect', tx, 'Suma %s</th>' % h(100), 'Suma %s</th>' % s(100)),
        ('próg przychodu jako suma: „suma do 250 tys. zł”', mk, '<label for="t-s2">%s' % h(100), '<label for="t-s2">suma do %s' % s(250)),
        ('skrypt: tekst sumy Tax Protect', mk, "t100:'100\\u00a0000\\u00a0zł'", "t100:'100\\u00a0tys.\\u00a0zł'"),
        ('skrypt: formatSuma ze skrótem', mk, "return grupuj(suma) + NB + 'zł';", "return String(suma / 1000) + NB + 'tys.' + NB + 'zł';"),
        ('komunikat skryptu', mk, "var SUMA_TXT={", "var KOMUNIKAT='Wybrana suma: 200 tys. zł'; var SUMA_TXT={"),
        ('aria-label', mk, '<span class="opt-suma">%s' % h(300), '<span class="opt-suma" aria-label="300 tys. zł">%s' % h(300)),
        ('komentarz w źródle strony', mk, '<span class="opt-suma">%s' % h(300), '<!-- 300 tys. zł --><span class="opt-suma">%s' % h(300)),
        ('słownie: „200 tysięcy złotych”', oc, '<p>Listy zabiegów programu:', '<p>Suma gwarancyjna to 200%stysięcy złotych.</p> <p>Listy zabiegów programu:' % nb),
        ('inna strona produktu', 'nnw-dzieci.html', '</main>', '<p>Suma %s.</p></main>' % s(100)),
        ('strona bez progów przychodu: „do 250 tys. zł”', oc, '</main>', '<p>Suma gwarancyjna do %s, przychód firmy bez znaczenia.</p></main>' % s(250)),
    ]
    # inne zapisy tej samej sumy na stronie OC i stronie głównej (poprawka po weryfikacji)
    m += [('%s: „%s”' % (n, x), n, '</main>', '<p>Suma gwarancyjna: %s.</p></main>' % x) for n in (oc, mk)
          for x in ('200 TYS. ZŁ', '200tys. zł', '200000 zł', '200.000 zł', '100.000–300.000 zł', '100000, 200000 albo 300000 zł')]
    m.append(('cytat z Q14 poza komentarzem', mk, '</main>', '<p>„350 zł rocznie, suma gwarancyjna 50.000 zł”</p></main>'))
    out = [(o, zm(strony, k, a, b), snip) for o, k, a, b in m]
    m = [
        ('llms.txt', 'llms.txt', 'przy sumach gwarancyjnych 100 000 / 200 000 / 300 000 zł', 'przy sumach gwarancyjnych 100 / 200 / 300 tys. zł'),
        ('llms.txt: „100 tys. / 200 000 / 300 000 zł”', 'llms.txt', '100 000 / 200 000 / 300 000 zł', '100 tys. / 200 000 / 300 000 zł'),
        ('llms.txt: „100 000 / 200 tys. / 300 000 zł”', 'llms.txt', '100 000 / 200 000 / 300 000 zł', '100 000 / 200 tys. / 300 000 zł'),
        ('llms.txt: „200000 zł”', 'llms.txt', '100 000 / 200 000 / 300 000 zł', '100 000 / 200000 / 300000 zł'),
        ('llms.txt: „200 TYS. ZŁ”', 'llms.txt', 'suma gwarancyjna 50 000 zł', 'suma gwarancyjna 50 TYS. ZŁ'),
        ('lead-schema.ts: „50000 zł”', 'lead-schema.ts', 'suma gwarancyjna 50 000 zł."', 'suma gwarancyjna 50000 zł."'),
        ('oc-skladka.js: „50.000 zł” poza cytatem', 'oc-skladka.js', '50.000 zł”', '50.000 zł,'),
        ('llms.txt, wariant', 'llms.txt', 'suma gwarancyjna 50 000 zł', 'suma gwarancyjna 50 tys. zł'),
        ('llms.txt, Tax Protect', 'llms.txt', 'suma 50 000 zł: 1 532', 'suma 50 tys. zł: 1 532'),
        ('slownik.json', 'slownik.json', 'wybierasz 100 000, 200 000 albo 300 000 zł', 'wybierasz 100, 200 albo 300 tys. zł'),
        ('slownik.json, etykieta Tax Protect', 'slownik.json', 'suma 50 000 lub 100 000 zł', 'suma 50 lub 100 tys. zł'),
        ('slownik.json, źródło hasła', 'slownik.json', 'sumy gwarancyjne 100 000, 200 000 i 300 000 zł', 'sumy gwarancyjne 100, 200 i 300 tys. zł'),
        ('faq-oc-beauty.json', 'faq-oc-beauty.json', 'suma gwarancyjna {suma.100000}', 'suma gwarancyjna 100 tys. zł'),
        ('schema-faq-oc-beauty.json', 'schema-faq-oc-beauty.json', 'suma gwarancyjna 50 000 zł', 'suma gwarancyjna 50 tys. zł'),
        ('schema-produkt-oc-beauty.json', 'schema-produkt-oc-beauty.json', 'sumy gwarancyjne 100 000–300 000 zł', 'sumy gwarancyjne 100–300 tys. zł'),
        ('schema-produkt-tax-protect.json', 'schema-produkt-tax-protect.json', '50 000 lub 100 000 zł', '50 lub 100 tys. zł'),
        ('taryfa-oc-beauty.json', 'taryfa-oc-beauty.json', 'suma gwarancyjna 50 000 zł', 'suma gwarancyjna 50 tys. zł'),
        ('oc-skladka.js: formatSuma ze skrótem', 'oc-skladka.js', "return grupuj(suma) + NB + 'zł';", "return String(suma / 1000) + NB + 'tys.' + NB + 'zł';"),
        ('oc-skladka.js: skrót w jednym napisie', 'oc-skladka.js', "return grupuj(suma) + NB + 'zł';", "return suma / 1000 + ' tys. zł';"),
        ('lead-schema.ts: komunikat', 'lead-schema.ts', 'suma gwarancyjna 50 000 zł."', 'suma gwarancyjna 50 tys. zł."'),
        ('lead-schema.ts: komentarz', 'lead-schema.ts', '100 000 / 200 000 / 300 000 zł (taryfa', '100 / 200 / 300 tys. zł (taryfa'),
        ('strefa-klienta.sql: komentarz', 'strefa-klienta.sql', '100 000–300 000 zł', '100–300 tys. zł'),
    ]
    return out + [(o, strony, zm(snip, k, a, b)) for o, k, a, b in m]


# fragmenty poprawne: progi przychodu Tax Protect, pełne sumy, liczby, które kwotą nie są
ZDANIA_DOBRE_SUM = (
    ('makieta-v3.html', 'tekst', 'do 250%stys.%szł' % (NB, NB)), ('makieta-v3.html', 'js', 'do 500\\u00a0tys.\\u00a0zł'), ('makieta-v3.html', 'js', 'powyżej 3 mln zł'),
    ('tax-protect.html', 'tekst', 'Suma 100 000 zł, przychód firmy do 250 tys. zł, jeden spór w roku.'),
    ('llms.txt', 'tekst', 'Przychód powyżej 3 mln zł lub 2–4 spory – wycena indywidualna.'),
    ('utrata-dochodu.html', 'tekst', 'Ucisk kciukiem powtarzany tysiące razy dziennie.'),
    ('oc-beauty.html', 'tekst', 'Sumy 100 000, 200 000 albo 300 000 zł, w wariancie 50 000 zł; składki 400 / 500 / 650 zł.'),
    ('oc-beauty.html', 'tekst', 'Zakres 50 000–300 000 zł, do 5 osób.'),
    ('makieta-v3.html', 'zrodlo', '// 50.000 zł”, ochrona prawna'), ('oc-beauty.html', 'tekst', 'Składka 1 200 zł, numer 100000, klauzula 1.200.000 PLN w innej umowie.'))


def pliki_sum():
    """({strona względem design/v3: HTML}, {plik snippets: tekst}) – wszystkie strony makiet i teksty snippets poza archiwum list i cudzym dokumentem."""
    v3 = K / 'design/v3'
    pomin = set(ARCHIWA) | {'aneks-5-wa50-003353-24-a.json'}
    return ({p.relative_to(v3).as_posix(): czytaj(p) for p in sorted(v3.rglob('*.html'))},
            {p.name: czytaj(p) for p in sorted(SN.iterdir()) if p.suffix in ('.json', '.txt', '.js', '.ts', '.sql') and p.name not in pomin})


def sumy_publikowane():
    """Część N – strony i teksty publikowane; test mutacyjny MUTACJE_SUM."""
    strony, snip = pliki_sum()
    bazowe = sprawdz_sumy(strony, snip)
    for b in bazowe:
        blad(b)
    for opis, st, sn in MUTACJE_SUM(strony, snip):
        if st is None or sn is None:
            blad('test mutacyjny części N (Q9) – mutacja bez punktu zaczepienia (tekst się zmienił?): %s' % opis)
        elif not set(sprawdz_sumy(st, sn)) - set(bazowe):
            blad('test mutacyjny części N (Q9) – mutacja niewykryta: %s' % opis)
    for n, rodzaj, zd in ZDANIA_DOBRE_SUM:
        for b in skroty_sum(n, rodzaj, zd):
            blad('test mutacyjny części N (Q9) – fałszywe trafienie: %s' % b)


# dokumenty z aktualnym opisem portalu; skrót sumy tylko w opisie stanu sprzed decyzji (słowo o dawnym stanie albo Q9 obok)
DOKUMENTY_SUM = DOKUMENTY + ['15-przeglad-tasteskill.md', '13-przeniesienie-formularzy/tax-protect-wniosek.md', '13-przeniesienie-formularzy/tax-protect-wniosek.json', '../../DESIGN.md',
                             BRIEF_Q6, BRIEF_D45, BRIEF_Q7, 'do-crm/2026-12-21-Q14-wariant-bez-dzialalnosci.md']
RE_HISTORIA_Q9 = re.compile(r'Q9|\bdawn|\bwcześniej|\bzamiast\b|\bsprzed\b|\bskrótem\b|\bskrócon|\bdo 22\.12\.2026|zadane zleceniodawcy', re.I)
RE_PROG_DOK = re.compile(r'\b(?:do|powyżej|/) (?:(?:250|500) tys\.|[13] mln)')


def sumy_w_dokumencie(nazwa, t):
    """Skrócone sumy w dokumencie („200 tys. zł”) poza progami przychodu i poza opisem dawnego stanu (160 znaków wokół skrótu). „mln zł”
    w dokumentach nie sprawdzamy: to przychody, progi ankiety i sumy innych produktów, a nie sumy OC."""
    out = []
    for w in t.split('\n'):
        w = _norm_n(w)
        progi = [m.span() for m in RE_PROG_DOK.finditer(w)]
        for m in RE_SKROT.finditer(w):
            if m.group(0).lower().startswith('m') or not RE_ZA_SKROTEM.match(w, m.end()) or not RE_PRZED_SKROTEM.search(w[:m.start()]):
                continue
            if not any(a <= m.start() < b for a, b in progi) and not RE_HISTORIA_Q9.search(w[max(0, m.start() - 160):m.end() + 160]):
                out.append('%s: „…%s…” – suma skrótem poza opisem stanu sprzed decyzji Q9 (22.12.2026: sumy pełną kwotą)' % (nazwa, w[max(0, m.start() - 60):m.end() + 20]))
        out += ['%s: „…%s…” – wyliczenie sum skrócone (Q9)' % (nazwa, w[max(0, m.start() - 40):m.end() + 20]) for m in RE_NIEPELNE.finditer(w)]
    return out


def sprawdz_q9(dok):
    """Część N w dokumentach. dok – {ścieżka względem docs/koncepcja: tekst}. Zwraca błędy."""
    out = []
    d00 = dok['00-koncepcja-portalu-beautypolisa.md']
    m = re.findall(r'^\| Q9 \|.*$', d00, re.M)
    q9 = m[0] if len(m) == 1 else ''
    odp = q9.split(' | ')[-1]
    if not odp.startswith('**Rozstrzygnięte 22.12.2026:** zleceniodawca (dosłownie, cała odpowiedź): „%s” **Wniosek:**' % CYTAT_Q9):
        out.append('00: Q9 nie zaczyna odpowiedzi od „**Rozstrzygnięte 22.12.2026:**” z dosłownym cytatem „%s” i wnioskiem' % CYTAT_Q9)
    wniosek, _, reszta = odp.partition('**Interpretacja wykonawcy (nie cytat):**')
    interpretacja, _, bez_zmian = reszta.partition('**Bez zmian (o to zleceniodawca nie był pytany):**')
    bez_zmian, _, dawny = bez_zmian.partition('Dawny wariant roboczy (do 22.12.2026):')
    for czesc, tekst, slowa in (
            ('pytanie', q9, ('zadane zleceniodawcy tylko w części o sumach gwarancyjnych: „200 000 zł” czy „200 tys. zł”',)),
            ('wniosek', wniosek, ('sumy na portalu pełną kwotą', '„100 000–300 000 zł”', '„100 000, 200 000 albo 300 000 zł”', 'hero', 'kafelki sum', '50 000 zł', 'FAQ', 'JSON-LD',
                                  'Strefy Klienta', 'słownik', '„50 000 lub 100 000 zł”', '`formatSuma`', '`sumy_od_do`', 'część N')),
            ('interpretacja wykonawcy', interpretacja, ('nie tylko OC', 'progach przychodu w Tax Protect', 'nie suma')),
            ('bez zmian', bez_zmian, ('z groszami', 'tabele taryfy bez groszy', '`formatSumaCrm`', 'cytaty z cudzych dokumentów')),
            ('dawny wariant roboczy', dawny, ('„200 tys. zł”',))):
        for x in slowa:
            if x not in tekst:
                out.append('00: Q9 (%s) bez „%s”' % (czesc, x))
    d43 = ''.join(re.findall(r'^\| D43 \|.*$', d00, re.M))
    for gdzie, tekst, x in (
            ('D43', d43, 'Q9 – 22.12.2026, sumy pełną kwotą'),
            ('wstęp do Q1–Q15', ''.join(re.findall(r'^\*\*OC po Aneksie nr 5 \(D43\) – pytania Q1–Q15\*\*.*$', d00, re.M)), 'Q9 – 22.12.2026 (sumy pełną kwotą)'),
            ('nagłówek', ''.join(re.findall(r'^\| Data \|.*$', d00, re.M)).partition('wcześniej 21 grudnia')[0], '– Q9 rozstrzygnięte')):
        if x not in tekst:
            out.append('00: %s bez „%s”' % (gdzie, x))
    for n, x in (('10-design-v3-old-money.md', 'sumy pełną kwotą („200 000 zł” – decyzja zleceniodawcy z 22.12.2026, 00, Q9'), ('../../DESIGN.md', 'Sumy pełną kwotą: „200&nbsp;000&nbsp;zł”'),
                 ('04-seo-geo-i-schema.md', 'sumy 100 000–300 000 zł. Oblicz składkę.')):
        if x not in dok[n]:
            out.append('%s: bez „%s” (Q9)' % (n.rsplit('/', 1)[-1], x))
    # sumy pełną kwotą są dłuższe niż skrót – opisy stron w 04 muszą się nadal mieścić w limicie z nagłówka tabeli
    tab = dok['04-seo-geo-i-schema.md'].partition('| Strona | Title (≤60) | Meta description (≤155) |\n')[2].partition('\n\n')[0].split('\n')[1:]
    opisy = [re.split(r'(?<!\\)\s*\|\s*', w)[1:4] for w in tab if w.startswith('|')]
    if len(opisy) < 10 or not any(o[0] == '`/kalkulator/oc`' for o in opisy):
        out.append('04: tabela „Title / Meta description (≤155)” – brak albo bez wiersza `/kalkulator/oc`')
    out += ['04: meta description %s ma %d znaków, limit 155' % (o[0], len(o[2])) for o in opisy if len(o) == 3 and len(o[2]) > 155]
    for n, t in dok.items():
        out += sumy_w_dokumencie(n, t)
    return out


def MUTACJE_Q9(dok):
    """[(opis, dok)] – każda mutacja musi dać nowy błąd części N w dokumentach."""
    n00, n02, n04, n10, nd = '00-koncepcja-portalu-beautypolisa.md', '02-architektura-i-bezpieczenstwo.md', '04-seo-geo-i-schema.md', '10-design-v3-old-money.md', '../../DESIGN.md'

    def zm(n, a, b, ile=1):
        return {**dok, n: dok[n].replace(a, b, ile)} if a in dok[n] else None

    def q9(a, b):
        m = re.search(r'^\| Q9 \|.*$', dok[n00], re.M)
        return {**dok, n00: dok[n00][:m.start()] + m.group(0).replace(a, b) + dok[n00][m.end():]} if m and a in m.group(0) else None
    return [
        ('Q9 znowu otwarte', q9('**Rozstrzygnięte 22.12.2026:**', '**Do odpowiedzi:**')),
        ('Q9: cytat w innym zapisie', q9('„%s” **Wniosek' % CYTAT_Q9, '„pełną kwotą” **Wniosek')),
        ('Q9: interpretacja jako decyzja', q9('**Interpretacja wykonawcy (nie cytat):**', '**Decyzja zleceniodawcy:**')),
        ('Q9: format składek jako decyzja zleceniodawcy', q9('**Bez zmian (o to zleceniodawca nie był pytany):**', '**Bez zmian:**')),
        ('Q9: bez dawnego wariantu roboczego', q9('Dawny wariant roboczy (do 22.12.2026):', 'Uwaga:')),
        ('Q9: pytanie bez zakresu', q9('tylko w części o sumach gwarancyjnych', 'w całości')),
        ('D43 bez Q9', zm(n00, 'Q9 – 22.12.2026, sumy pełną kwotą', 'Q9 – otwarte')),
        ('wstęp do Q1–Q15 bez Q9', zm(n00, 'Q9 – 22.12.2026 (sumy pełną kwotą)', 'Q9 – otwarte')),
        ('nagłówek bez Q9', zm(n00, '– Q9 rozstrzygnięte', '')),
        ('D43: sumy skrótem', zm(n00, 'przy sumach 100 000 / 200 000 / 300 000 zł; zabiegi', 'przy sumach 100 / 200 / 300 tys. zł; zabiegi')),
        ('D48: sumy skrótem', zm(n00, '„50 000–300 000 zł”; hero', '„50–300 tys. zł”; hero')),
        ('02: sumy skrótem', zm(n02, 'przy sumach 100 000/200 000/300 000 zł', 'przy sumach 100/200/300 tys. zł')),
        ('02: „100–300 000 zł”', zm(n02, 'suma 100 000–300 000 zł', 'suma 100–300 000 zł')),
        ('04: meta description kalkulatora ponad limit', zm(n04, 'kalkulator pokaże składkę OC z taryfy programu.', 'kalkulator pokaże składkę roczną OC z taryfy programu. Bez zobowiązań.')),
        ('04: meta description skrótem', zm(n04, 'sumy 100 000–300 000 zł. Oblicz', 'sumy 100–300 tys. zł. Oblicz')),
        ('10: tabela taryfy skrótem', zm(n10, '| 200 000 zł |', '| 200 tys. zł |')),
        ('10: format sum bez decyzji', zm(n10, 'sumy pełną kwotą („200 000 zł” – decyzja', 'sumy jak na stronach („200 000 zł” – decyzja')),
        ('DESIGN.md: sumy skrótem', zm(nd, 'Sumy pełną kwotą: „200&nbsp;000&nbsp;zł”', 'Sumy skrótem: „200&nbsp;tys.&nbsp;zł”')),
        ('brief D45: sumy skrótem', zm(BRIEF_D45, 'przy sumie 100 000 / 200 000 / 300 000 zł', 'przy sumie 100 / 200 / 300 tys. zł')),
        ('13: suma Tax Protect skrótem', zm('13-przeniesienie-formularzy/tax-protect-wniosek.md', '50 000 / 100 000 zł; do 250', '50 / 100 tys. zł; do 250')),
    ]


def sumy_dokumenty():
    """Część N w dokumentach (Q9) i test mutacyjny MUTACJE_Q9."""
    dok = {n: czytaj(K / n) for n in dict.fromkeys(DOKUMENTY_SUM)}
    bazowe = sprawdz_q9(dok)
    for b in bazowe:
        blad(b)
    for opis, d in MUTACJE_Q9(dok):
        if d is None:
            blad('test mutacyjny części N (dokumenty) – mutacja bez punktu zaczepienia (tekst się zmienił?): %s' % opis)
        elif not set(sprawdz_q9(d)) - set(bazowe):
            blad('test mutacyjny części N (dokumenty) – mutacja niewykryta: %s' % opis)


# ------------------------------------------------------------------ O. liczymy osoby wykonujące zabiegi, wycena indywidualna = ankieta (Q10, Q11, D51)
CYTAT_Q10 = 'liczymy tylko osoby zabiegowe a nie recepcję czy sprzątające'
CYTAT_Q11 = 'tak, wycena indywidualna w naszym programie to zawsze ankieta'
BRIEF_Q10 = 'do-crm/2026-12-22-Q10-Q11-osoby-i-ankieta.md'
DOPISEK_OSOB = 'Nie licz recepcji ani osób sprzątających.'               # decyzja zapisana tu wprost (nie z danych)
POWOD_OSOB = 'zabiegi wykonuje więcej niż 8 osób'
NOTA_OSOB = 'Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia na podstawie ankiety.'
NOTA_AH = 'Zabiegi wymagające ankiety wycenia ERGO Hestia na podstawie ankiety.'
KONIEC_STALEJ = 'w pozostałych przypadkach ustala ją indywidualnie ERGO Hestia na podstawie ankiety.'
KARTA_WZORU = ('Ankieta jest potrzebna, gdy salon wykonuje któryś z tych zabiegów albo gdy zabiegi wykonuje więcej niż 8 osób – wtedy całą składkę OC '
               'wycenia indywidualnie ERGO Hestia.')
RE_9 = re.compile(r'(?:więcej niż|powyżej|ponad|przekracza) 8\b|\b9 (?:osób )?(?:i|lub|albo) więcej\b|\b9\+ ?os(?:ób|oby|\b)|\bod 9 osób|co najmniej 9 osób', re.I)
RE_WYCENA_O = re.compile(r'wycen|ustala|indywidualn', re.I)
RE_ZATRUDNIA = re.compile(r'zatrudni\w*[^.;]{0,40}?(?:więcej niż|powyżej|ponad) 8\b|(?:więcej niż|powyżej|ponad) 8 (?:zatrudnion|pracowni)\w*', re.I)
RE_RECEPCJA = re.compile(r'recepcj\w+ (?:ani|i|czy|oraz|lub) (?:osób )?sprzątając', re.I)
RE_DORADCA_WYCENIA = re.compile(r'doradc\w+(?: Aura Expert)?[^.;–]{0,70}?(?:przygotuj\w+ (?:\w+ ){0,2}?wycen|\bwyceni\w*|\bustal\w+ (?:\w+ ){0,2}?składk)|'
                                r'wycen\w+ (?:\w+ ){0,2}?(?:przez|przygotuje|przygotowuje|robi) doradc|(?:składkę|kwotę) (?:\w+ ){0,2}?ustal\w+ doradca|'
                                r'\b(?:wyceni\w*|ustal\w+) (?:\w+ ){0,2}?doradc\w+', re.I)
# opis wyniku „wycena indywidualna” – jeden dla gabinetu i wariantu bez działalności: wariant mówi pod opisem „składkę ustala indywidualnie
# ubezpieczyciel na podstawie ankiety”, więc „Doradca przygotuje wycenę” było z nim sprzeczne (poprawka po weryfikacji 22.12.2026)
OPIS_WYNIKU_JS = "opis=tw(zdanie(r.powod)+' Doradca skontaktuje się z Tobą.');"
# ile razy zdanie o recepcji (tekst widoczny / wiersze llms.txt): w innych miejscach go nie powtarzamy
RECEPCJA_ILE = {'design/v3/makieta-v3.html': 2, 'design/v3/design-preview.html': 1, 'llms.txt': 1}
SKRYPT_NOTY = ("el('calc-ankieta').hidden=r.stan!=='indywidualna'||!!r.wariantOc;",
               "['ankieta','osoby'].forEach(function(k){el('calc-ankieta-'+k).hidden=k!==(r.powodKlucz||'ankieta')});",
               "rs.stan==='indywidualna'?txt('calc-ankieta-'+rs.powodKlucz)")
_FAQ_9 = ('Liczą się tylko osoby wykonujące zabiegi, łącznie z Tobą – bez recepcji i osób sprzątających. Gdy jest ich więcej niż 8, składkę ustala '
          'indywidualnie ERGO Hestia na podstawie ankiety, także bez zabiegów z pozycji a–h.')
FAQ_AH_HTML = 'Przy nich całą składkę wycenia indywidualnie ERGO&nbsp;Hestia na podstawie ankiety.'
_HASLA_9 = ('które wykonują zabiegi wymagające ankiety (Aneks nr 5, 8 pozycji) albo w których zabiegi wykonuje więcej niż 8 osób.',
            'indywidualnie, na podstawie ankiety indywidualnej oceny ryzyka, wyceniane są zabiegi, które jej wymagają, i gabinety, w których zabiegi wykonuje więcej niż 8 osób.',
            'mają w OC dla branży beauty wycenę indywidualną – w obu przypadkach na podstawie ankiety.')
_LEAD_9 = ('powod_wyceny_indywidualnej = „%s”' % POWOD_OSOB, '„Zabiegi wykonuje więcej niż 8 osób – składkę ustala ERGO Hestia na podstawie ankiety. CRM przy tej odpowiedzi nie otwiera ankiety, gdy',
           'zanim wyślesz link, ustal, jak klient wypełni ankietę.”')
# {plik: ((fragment, ile razy), …)} – tekst bez znaczników, encji i twardych spacji, razem ze skryptami i JSON-LD
MIEJSCA_O = {
    'design/v3/makieta-v3.html': ((_FAQ_9, 1), ('Przy nich całą składkę wycenia indywidualnie ERGO Hestia na podstawie ankiety.', 1), ('"osoby":"%s"' % POWOD_OSOB, 1), ('"osoby_podpowiedz":"%s"' % DOPISEK_OSOB, 1), (KONIEC_STALEJ, 2),
                                  ("(r.powodKlucz==='osoby'?' Składkę ustala ERGO'+NB+'Hestia na podstawie ankiety.':'')", 1)),
    'design/v3/oc-beauty.html': (('Więcej niż 8 osób – wycena indywidualna na podstawie ankiety ERGO Hestii.', 1),
                                 ('Więcej niż 8 osób wykonujących zabiegi – wycena indywidualna na podstawie ankiety ERGO Hestii.', 1),
                                 ('Przy zabiegach wymagających ankiety albo więcej niż 8 osobach wykonujących zabiegi składkę ustala indywidualnie ERGO Hestia na podstawie ankiety.', 1),
                                 ('więcej niż 8 osób wykonujących zabiegi – wycena indywidualna na podstawie ankiety.', 1), (KONIEC_STALEJ, 4)) + tuple((h, 1) for h in _HASLA_9[:2]),
    'design/v3/slownik.html': ((_HASLA_9[0], 2), (_HASLA_9[1], 2), (_HASLA_9[2], 1), (KONIEC_STALEJ, 1)),
    'design/v3/design-preview.html': ((KONIEC_STALEJ, 1), ('Więcej niż 8 osób albo zabiegi wymagające ankiety ERGO Hestii – wycena indywidualna na podstawie ankiety.', 1)),
    'design/v3/strefa/panel.html': ((KARTA_WZORU, 2),),
    'design/v3/strefa/dam-prace.html': ((KARTA_WZORU, 2),),
    'design/v3/strefa/szkolenia.html': ((KARTA_WZORU, 1),),
    'design/v3/strefa/logowanie.html': (('ankiety ERGO Hestii do indywidualnej wyceny OC', 1),),
    'slownik.json': tuple((h, 1) for h in _HASLA_9) + ((KONIEC_STALEJ, 1),),
    'schema-produkt-oc-beauty.json': (('więcej niż 8 osób wykonujących zabiegi – wycena indywidualna na podstawie ankiety.', 1), (KONIEC_STALEJ, 1)),
    'schema-faq-oc-beauty.json': ((KONIEC_STALEJ, 1),),
    'llms.txt': (('Liczą się tylko osoby wykonujące zabiegi, bez recepcji i osób sprzątających.', 1), (KONIEC_STALEJ, 4)),
    'taryfa-oc-beauty.json': (('"osoby": "%s"' % POWOD_OSOB, 1), ('"osoby_podpowiedz": "%s"' % DOPISEK_OSOB, 1)),
    'lead-schema.ts': tuple((x, 1) for x in _LEAD_9) + (('bez recepcji i osób sprzątających', 1),),
    'schema.sql': (('więcej niż 8 osób wykonujących zabiegi – wycena indywidualna na podstawie ankiety ERGO Hestii', 1),),
    'strefa-klienta.sql': (('potrzebnej też przy więcej niż 8 osobach wykonujących zabiegi', 1),),
}


_PAMIEC_O = {}


def tekst_o(nazwa, t):
    """Cały plik jednym ciągiem: bez znaczników, encji i twardych spacji (także zapisów \\u00a0), w .ts i .sql bez znaków komentarza na początku wiersza."""
    if (nazwa, t) not in _PAMIEC_O:
        x = re.sub(r'(?m)^\s*(?://|--)\s?', ' ', t) if nazwa.endswith(('.ts', '.sql')) else t
        _PAMIEC_O[(nazwa, t)] = _norm_n(re.sub(r'</?[a-zA-Z][^<>]*>', '', x) if nazwa.endswith('.html') else x)
    return _PAMIEC_O[(nazwa, t)]


_PAMIEC_OZ = {}


def zdania_o(nazwa, t):
    """Błędy w zdaniach pliku publikowanego: więcej niż 8 osób + wycena bez ankiety, „zatrudnia” przy progu, wycena „przez doradcę”."""
    if (nazwa, t) in _PAMIEC_OZ:
        return _PAMIEC_OZ[(nazwa, t)]
    out, plik = [], nazwa.rsplit('/', 1)[-1]
    akapity = akapity_j(nazwa, t) if nazwa.endswith(('.html', '.json', '.txt')) else []
    if nazwa.endswith('.js'):
        kod = re.sub(r'/\*.*?\*/|(?<![:\w"\'])//[^\n]*', ' ', t, flags=re.S)
        akapity = [('js', _norm_n(a)) for a in re.findall(r"'((?:[^'\\\n]|\\.)*)'", kod)]
    for rodzaj, ak in akapity:
        ak = _norm_n(ak)
        if RE_ZATRUDNIA.search(ak):
            out.append('%s: „%s” – liczą się osoby wykonujące zabiegi, nie zatrudnione (00, Q10)' % (nazwa, ak[:160]))
        zd = zdania_j(ak)
        for i, z in enumerate(zd):
            if RE_9.search(z) and RE_WYCENA_O.search(z) and 'ankie' not in ' '.join(zd[max(0, i - 1):i + 2]).lower():
                out.append('%s: „%s” – wycena indywidualna przy więcej niż 8 osobach bez słowa o ankiecie (00, Q11)' % (nazwa, z[:200]))
            if RE_DORADCA_WYCENIA.search(z) and (RE_OC.search(z) or plik not in STRONY_INNYCH_PRODUKTOW) \
                    and not any(wz.search(z) for _, wz, _ in INNE_PRODUKTY):
                out.append('%s: „%s” – wycenę OC ustala ERGO Hestia na podstawie ankiety, nie doradca (00, Q11, D51)' % (nazwa, z[:200]))
    out = list(dict.fromkeys(out))
    _PAMIEC_OZ[(nazwa, t)] = out
    return out


def sprawdz_osoby(strony, snip):
    """Część O – {ścieżka względem design/v3: HTML} i {plik snippets: tekst}. Zwraca błędy."""
    pliki = {**{'design/v3/' + n: t for n, t in strony.items()}, **snip}
    out = [b for n, t in pliki.items() if n.endswith(('.html', '.json', '.txt', '.js')) for b in zdania_o(n, t)]
    for n, t in pliki.items():
        c = tekst_o(n, t)
        if re.search(r'w pozostałych przypadkach ustala ją indywidualnie ERGO Hestia(?! na podstawie ankiety)', c):
            out.append('%s: zdanie o stałej składce z dawnym końcem – bez „na podstawie ankiety” (00, Q11)' % n)
        if n.endswith(('.ts', '.sql', '.js')) and RE_ZATRUDNIA.search(c):
            out.append('%s: „zatrudnia więcej niż 8 osób” – liczą się osoby wykonujące zabiegi (00, Q10)' % n)
        if n.endswith(('.html', '.txt')):
            ile = sum(len(RE_RECEPCJA.findall(ak)) for rodzaj, ak in akapity_j(n, t) if rodzaj == 'tekst')
            if ile != RECEPCJA_ILE.get(n, 0):
                out.append('%s: zdanie o recepcji i osobach sprzątających %d raz(y), ma być %d (00, Q10 – kalkulator, FAQ, llms.txt)' % (n, ile, RECEPCJA_ILE.get(n, 0)))
    for n, miejsca in MIEJSCA_O.items():
        c = tekst_o(n, pliki.get(n, ''))
        for x, ile in miejsca:
            if c.count(x) != ile:
                out.append('%s: „%s” %d raz(y), ma być %d (00, Q10, Q11, D51)' % (n, x[:130], c.count(x), ile))
    # dopisek: pod legendą, w opisie grupy, widoczny (także bez JS)
    mk, dp = strony.get('makieta-v3.html', ''), strony.get('design-preview.html', '')
    for n, t, id_ in (('makieta-v3.html', mk, 'osoby-podpowiedz'), ('design-preview.html', dp, 'k-osoby-podpowiedz')):
        m = re.search(r'<fieldset\b([^>]*\bid="kalk-osoby"[^>]*)>\s*(?:<!-- gen:kalk-osoby -->\s*)?<legend[^>]*>(.*?)</legend>\s*<p class="osoby-podpowiedz" id="([^"]+)">(.*?)</p>', t, re.S)
        if not m or m.group(3) != id_ or _norm_n(m.group(4)) != DOPISEK_OSOB or _norm_n(m.group(2)) != 'Ile osób wykonuje zabiegi w gabinecie (łącznie z Tobą)?':
            out.append('design/v3/%s: pod pytaniem o osoby (1:1 z CRM) nie stoi widoczny dopisek p#%s „%s” (Q10)' % (n, id_, DOPISEK_OSOB))
        elif id_ not in ''.join(re.findall(r'aria-describedby="([^"]*)"', m.group(1))).split() or t.count('id="%s"' % id_) != 1:
            out.append('design/v3/%s: dopisek o osobach niepowiązany z grupą (aria-describedby) albo id powtórzone (Q10)' % n)
        css = ' '.join(re.findall(r'\.osoby-podpowiedz\b[^{},]*\{([^}]*)\}', t))
        if not css or re.search(r'display\s*:\s*none|visibility\s*:\s*hidden|opacity\s*:\s*0(?!\.)|position\s*:\s*absolute', css):
            out.append('design/v3/%s: style .osoby-podpowiedz – brak albo ukrywają dopisek (Q10)' % n)
    # nota wyniku: dwa zdania według powodu, wspólny dalszy ciąg, warunki w skrypcie
    nota = re.search(r'<p class="note" id="calc-ankieta" hidden><span id="calc-ankieta-ankieta">(.*?)</span><span id="calc-ankieta-osoby" hidden>(.*?)</span>(.*?)</p>', mk, re.S)
    if not nota or [_norm_n(re.sub(r'<[^>]+>', '', x)) for x in nota.groups()] != [NOTA_AH, NOTA_OSOB, ot.NOTA_ANKIETY_LINK]:
        out.append('design/v3/makieta-v3.html: nota #calc-ankieta inna niż dwa zdania według powodu i wspólny dalszy ciąg (Q11, D51)')
    for x in SKRYPT_NOTY:
        if mk.count(x) != 1:
            out.append('design/v3/makieta-v3.html: skrypt – „%s” %d raz(y), ma być 1 (Q11: nota przy każdej wycenie indywidualnej gabinetu)' % (x, mk.count(x)))
    if mk.count(OPIS_WYNIKU_JS) != 1:
        out.append('design/v3/makieta-v3.html: opis wyceny indywidualnej inny niż „{powód}. Doradca skontaktuje się z Tobą.” w obu ścieżkach (Q11, D49)')
    ind = re.search(r"var INDYWIDUALNIE = indywidualna === 'osoby' \? (.*?)\n", snip.get('oc-skladka.js', ''))
    zlozone = _norm_n(re.sub(r"' \+ NB \+ '", ' ', ind.group(1)).strip().strip("'")) if ind else ''
    if zlozone != NOTA_OSOB:
        out.append('oc-skladka.js: podpowiedź list przy więcej niż 8 osobach „%s” ≠ nota wyniku „%s” (Q11)' % (zlozone, NOTA_OSOB))
    return out


def MUTACJE_OSOB(strony, snip):
    """[(opis, strony, snip)] – każda mutacja musi dać nowy błąd części O."""
    mk, oc, dp, sl = 'makieta-v3.html', 'oc-beauty.html', 'design-preview.html', 'slownik.html'
    esc = ot.ty.esc

    def zs(n, a, b, ile=1):
        return ({**strony, n: strony[n].replace(a, b, ile)}, snip) if a in strony.get(n, '') else (None, None)

    def zn(n, a, b, ile=1):
        return (strony, {**snip, n: snip[n].replace(a, b, ile)}) if a in snip.get(n, '') else (None, None)

    def dop(n, zd):
        return zs(n, '</main>', '<p>%s</p></main>' % zd)
    p_mk = '<p class="osoby-podpowiedz" id="osoby-podpowiedz">%s</p>' % esc(DOPISEK_OSOB)
    l_mk = '<fieldset id="kalk-osoby" aria-describedby="osoby-podpowiedz">'
    konc = 'ERGO&nbsp;Hestia na podstawie ankiety.</span>'
    m = [
        ('dopisek usunięty', *zs(mk, p_mk, '')),
        ('dopisek ukryty (hidden)', *zs(mk, p_mk, p_mk.replace('<p class', '<p hidden class'))),
        ('dopisek ukryty stylem', *zs(mk, '.osoby-podpowiedz{', '.osoby-podpowiedz{display:none;')),
        ('dopisek w innym brzmieniu', *zs(mk, p_mk, p_mk.replace('recepcji ani osób sprzątających', 'personelu pomocniczego'))),
        ('dopisek bez powiązania z grupą', *zs(mk, l_mk, '<fieldset id="kalk-osoby">')),
        ('dopisek opisuje inną grupę', *zs(mk, l_mk, l_mk.replace('osoby-podpowiedz', 'rodzaje-zasada'))),
        ('dopisek drugi raz na stronie głównej', *dop(mk, DOPISEK_OSOB)),
        ('zdanie o recepcji na stronie OC', *dop(oc, 'Liczą się osoby wykonujące zabiegi, bez recepcji i osób sprzątających.')),
        ('podgląd: dopisek usunięty', *zs(dp, '<p class="osoby-podpowiedz" id="k-osoby-podpowiedz">%s</p>' % esc(DOPISEK_OSOB), '')),
        ('podgląd: dopisek bez powiązania', *zs(dp, ' aria-describedby="k-osoby-podpowiedz"', '')),
        ('pytanie o osoby w innym brzmieniu', *zs(mk, 'Ile osób wykonuje zabiegi w&nbsp;gabinecie (łącznie z&nbsp;Tobą)?</legend>', 'Ile osób zatrudniasz?</legend>')),
        ('powód z „zatrudnia” w danych strony', *zs(mk, '"osoby":"%s"' % POWOD_OSOB, '"osoby":"gabinet zatrudnia więcej niż 8 osób"')),
        ('powód z „zatrudnia” w taryfie', *zn('taryfa-oc-beauty.json', '"osoby": "%s"' % POWOD_OSOB, '"osoby": "gabinet zatrudnia więcej niż 8 osób"')),
        ('strona OC: „zatrudniasz więcej niż 8 osób”', *dop(oc, 'Jeśli zatrudniasz więcej niż 8 osób, wypełnisz ankietę.')),
        ('lead: powód jak w CRM', *zn('lead-schema.ts', POWOD_OSOB, 'gabinet zatrudnia więcej niż 8 osób')),
        ('lead: bez ostrzeżenia dla doradcy', *zn('lead-schema.ts', 'zanim wyślesz link, ustal, jak klient wypełni ankietę', 'wyślij link')),
        ('lead: osoby bez zastrzeżenia o recepcji', *zn('lead-schema.ts', 'bez recepcji i osób', 'razem z recepcją i osób')),
        ('nota tylko przy zabiegach a–h', *zs(mk, SKRYPT_NOTY[0], "el('calc-ankieta').hidden=r.powodKlucz!=='ankieta'||!!r.wariantOc;")),
        ('nota także w wariancie bez działalności', *zs(mk, SKRYPT_NOTY[0], "el('calc-ankieta').hidden=r.stan!=='indywidualna';")),
        ('nota zawsze ze zdaniem o a–h', *zs(mk, SKRYPT_NOTY[1], "['ankieta','osoby'].forEach(function(k){el('calc-ankieta-'+k).hidden=k!=='ankieta'});")),
        ('zdanie pod sumami bez powodu', *zs(mk, SKRYPT_NOTY[2], "rs.stan==='indywidualna'?'Składkę ustala doradca.'")),
        ('nota: zdania zamienione', *zs(mk, '>%s</span><span id="calc-ankieta-osoby" hidden>%s<' % (esc(NOTA_AH), esc(NOTA_OSOB)),
                                        '>%s</span><span id="calc-ankieta-osoby" hidden>%s<' % (esc(NOTA_OSOB), esc(NOTA_AH)))),
        ('nota: oba zdania widoczne bez skryptu', *zs(mk, '<span id="calc-ankieta-osoby" hidden>', '<span id="calc-ankieta-osoby">')),
        ('nota: przy osobach bez ankiety', *zs(mk, esc(NOTA_OSOB) + '</span>', esc('Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia.') + '</span>')),
        ('nota widoczna od początku', *zs(mk, '<p class="note" id="calc-ankieta" hidden>', '<p class="note" id="calc-ankieta">')),
        ('opis wyniku: wycenę robi doradca', *zs(mk, OPIS_WYNIKU_JS, OPIS_WYNIKU_JS.replace('Doradca skontaktuje', 'Doradca przygotuje wycenę i skontaktuje'))),
        ('opis wyniku w wariancie bez działalności: wycenę robi doradca', *zs(mk, OPIS_WYNIKU_JS, OPIS_WYNIKU_JS.replace(
            "' Doradca skontaktuje się z Tobą.'", "(r.wariantOc?' Doradca przygotuje wycenę i skontaktuje się z Tobą.':' Doradca skontaktuje się z Tobą.')"))),
        ('zdanie przy formularzu bez ankiety', *zs(mk, 'Składkę ustala ERGO', 'Kwotę ustala ERGO')),
        ('podpowiedź list bez ankiety', *zn('oc-skladka.js', "osób, składkę ustala ERGO' + NB + 'Hestia na podstawie ankiety.'", "osób, składkę ustala indywidualnie ubezpieczyciel.'")),
        ('FAQ o zabiegach a–h: „wycenia indywidualnie doradca”', *zs(mk, FAQ_AH_HTML, FAQ_AH_HTML.replace('ERGO&nbsp;Hestia na podstawie ankiety', 'doradca'))),
        ('FAQ o zabiegach a–h: bez „na podstawie ankiety”', *zs(mk, FAQ_AH_HTML, FAQ_AH_HTML.replace(' na podstawie ankiety', ''))),
        ('strona główna: „ustala indywidualnie doradca”', *dop(mk, 'Przy więcej niż 8 osobach składkę ustala indywidualnie doradca Aura Expert na podstawie ankiety.')),
        ('strona OC: „ustala indywidualnie doradca”', *dop(oc, 'Przy więcej niż 8 osobach składkę ustala indywidualnie doradca Aura Expert na podstawie ankiety.')),
        ('llms.txt: „ustala indywidualnie doradca”', *zn('llms.txt', 'ustala ją indywidualnie ERGO Hestia na podstawie ankiety.', 'ustala ją indywidualnie doradca Aura Expert na podstawie ankiety.')),
        ('FAQ: bez informacji, kogo liczyć', *zs(mk, 'bez recepcji i&nbsp;osób sprzątających', 'razem z&nbsp;całym zespołem')),
        ('FAQ: wycena bez ankiety', *zs(mk, 'ERGO&nbsp;Hestia na podstawie ankiety, także bez zabiegów', 'ERGO&nbsp;Hestia, także bez zabiegów')),
        ('stała składka: dawny koniec w nocie kalkulatora', *zs(mk, konc, 'ERGO&nbsp;Hestia.</span>')),
        ('stała składka: dawny koniec na stronie OC', *zs(oc, konc, 'ERGO&nbsp;Hestia.</span>')),
        ('stała składka: dawny koniec w podglądzie', *zs(dp, 'ERGO&nbsp;Hestia na podstawie ankiety. Przy działalności', 'ERGO&nbsp;Hestia. Przy działalności')),
        ('podgląd: nota taryfy bez ankiety', *zs(dp, 'wycena indywidualna na podstawie ankiety.', 'wycena indywidualna.')),
        ('stała składka: dawny koniec w llms.txt', *zn('llms.txt', 'ustala ją indywidualnie ERGO Hestia na podstawie ankiety.', 'ustala ją indywidualnie ERGO Hestia.')),
        ('stała składka: dawny koniec w słowniku', *zn('slownik.json', KONIEC_STALEJ, KONIEC_STALEJ.replace(' na podstawie ankiety', ''))),
        ('strona OC: wycena przy więcej niż 8 osobach bez ankiety', *dop(oc, 'Więcej niż 8 osób wykonujących zabiegi – wycena indywidualna.')),
        *[('strona OC: „%s”' % x, *dop(oc, x)) for x in ('Dla 9+ osób wycena indywidualna.', 'Większy zespół (9 osób i więcej) – wycena indywidualna.', '9 osób lub więcej: wycena indywidualna.')],
        ('strona OC: wycena przez doradcę', *dop(oc, 'Przy większym zespole składkę OC wycenia ankieta, a potem doradca Aura Expert przygotuje indywidualną wycenę OC.')),
        ('strona główna: „doradca wyceni”', *dop(mk, 'Doradca wyceni OC Twojego gabinetu.')),
        ('strona OC: nota taryfy bez ankiety', *zs(oc, 'Więcej niż 8&nbsp;osób&nbsp;– wycena indywidualna na podstawie ankiety ERGO&nbsp;Hestii.', 'Więcej niż 8&nbsp;osób&nbsp;– wycena indywidualna.')),
        ('strona OC: „Co dalej” bez ankiety', *zs(oc, 'składkę ustala indywidualnie ERGO&nbsp;Hestia na podstawie ankiety.', 'składkę ustala doradca.')),
        ('JSON-LD strony OC bez ankiety', *zs(oc, 'wycena indywidualna na podstawie ankiety."', 'wycena indywidualna."')),
        ('schema produktu bez ankiety', *zn('schema-produkt-oc-beauty.json', 'wycena indywidualna na podstawie ankiety.', 'wycena indywidualna.')),
        ('słownik: ankieta tylko przy a–h', *zn('slownik.json', ' albo w których zabiegi wykonuje więcej niż 8 osób.', '.')),
        ('słownik HTML: wycena bez ankiety', *zs(sl, 'w&nbsp;obu przypadkach na podstawie ankiety', 'w&nbsp;obu przypadkach')),
        ('llms.txt: bez informacji, kogo liczyć', *zn('llms.txt', ' Liczą się tylko osoby wykonujące zabiegi, bez recepcji i osób sprzątających.', '')),
        ('SQL: wycena bez ankiety', *zn('schema.sql', 'wycena indywidualna na podstawie ankiety ERGO Hestii', 'wycena indywidualna')),
        ('SQL Strefy: ankieta tylko do a–h', *zn('strefa-klienta.sql', 'potrzebnej też przy więcej niż 8 osobach', 'niepotrzebnej przy więcej niż 8 osobach')),
        ('Strefa: konto – ankieta tylko do a–h', *zs('strefa/logowanie.html', 'indywidualnej wyceny OC', 'zabiegów a–h')),
    ]
    for n in ('strefa/panel.html', 'strefa/dam-prace.html', 'strefa/szkolenia.html'):
        x = next((a for a in (' albo gdy zabiegi wykonuje więcej niż 8&nbsp;osób', ' albo gdy zabiegi wykonuje więcej niż 8 osób') if a in strony[n]), 'brak')
        m.append(('%s: karta wzoru bez więcej niż 8 osób' % n, *zs(n, x, '')))
    return m


# zdania poprawne: inny produkt, próg jako etykieta, wycena z ankietą w zdaniu obok
ZDANIA_DOBRE_OSOB = (
    ('tax-protect.html', 'Przy przychodach powyżej 3 mln zł albo 2–4 sporach w roku doradca Aura Expert przygotuje wycenę indywidualną.'),
    ('oc-beauty.html', 'Wybierz: do 5 osób, 6–8 osób albo więcej niż 8 osób.'),
    ('oc-beauty.html', 'Przy więcej niż 8 osobach składkę ustala indywidualnie ERGO Hestia. Podstawą jest ankieta.'),
    ('oc-beauty.html', 'Doradca Aura Expert wyśle Ci e-mail z osobistym linkiem.'),
    ('oc-beauty.html', 'Składkę ustala ERGO Hestia na podstawie ankiety. Doradca skontaktuje się z Tobą.'),
    ('oc-beauty.html', 'Dla 9+ osób składkę wycenia indywidualnie ERGO Hestia na podstawie ankiety, a doradca wyśle Ci link.'),
    ('makieta-v3.html', 'Tax Protect: doradca przygotuje wycenę indywidualną.'))


def osoby_publikowane():
    """Część O – strony i teksty publikowane; test mutacyjny MUTACJE_OSOB."""
    strony, snip = pliki_sum()
    bazowe = sprawdz_osoby(strony, snip)
    for b in bazowe:
        blad(b)
    for opis, st, sn in MUTACJE_OSOB(strony, snip):
        if st is None or sn is None:
            blad('test mutacyjny części O (Q10, Q11) – mutacja bez punktu zaczepienia (tekst się zmienił?): %s' % opis)
        elif not set(sprawdz_osoby(st, sn)) - set(bazowe):
            blad('test mutacyjny części O (Q10, Q11) – mutacja niewykryta: %s' % opis)
    for n, zd in ZDANIA_DOBRE_OSOB:
        for b in zdania_o('design/v3/' + n, '<p>%s</p>' % zd):
            blad('test mutacyjny części O (Q10, Q11) – fałszywe trafienie: %s' % b)


DOKUMENTY_OSOB = DOKUMENTY + ['09-design-v2-bloom.md', '../../DESIGN.md', BRIEF_Q6, BRIEF_D45, BRIEF_Q7, BRIEF_Q10, 'do-crm/2026-12-21-Q14-wariant-bez-dzialalnosci.md']
RE_HISTORIA_Q10 = re.compile(r'\bCRM\b|program\.ts|WycenaInfo|renewalDocs|\bdawn|\bwcześniej|\bzamiast\b|\bdo 22\.12\.2026|Q10|Q11|D51|P1-17', re.I)
# o odnowienia zleceniodawca nie był pytany – „odpowiedź na Q11 wskazuje kierunek dla odnowień” to wniosek wykonawcy (poprawka po weryfikacji)
RE_KIERUNEK_Q11 = re.compile(r'[Kk]ierunek\b[^.|]{0,40}\bwskaza\w+[^.|]{0,40}\bodpowied\w+|[Oo]dpowied\w+[^.|]{0,40}\bwskazuj\w+[^.|]{0,20}\bkierunek')
# (dokument, fragmenty) – zapisy po decyzjach z 22.12.2026; {n14} – wiersze tabel sprawdza sprawdz_q10_q11 osobno
ZAPISY_O = {
    '02-architektura-i-bezpieczenstwo.md': ('więcej niż 8 osób wykonujących zabiegi → wycena indywidualna na podstawie ankiety (00, D51)', 'oba oznaczają wycenę na podstawie ankiety ERGO Hestii – 00, D51',
                                            '22.12.2026, D51: ankieta także przy więcej niż 8 osobach wykonujących zabiegi'),
    '04-seo-geo-i-schema.md': ('więcej niż 8 osób – wycena indywidualna na podstawie ankiety; 00, D43, D51', 'więcej niż 8 osób wykonujących zabiegi – wycena indywidualna na podstawie ankiety (00, D51)'),
    '05-strategia-tresci.md': ('więcej niż 8 osób wykonujących zabiegi → wycena indywidualna na podstawie ankiety ERGO Hestii; 00, D43, D50, D51', 'i przy więcej niż 8 osobach wykonujących zabiegi (00, D51'),
    '06-lead-magnety-lejki-i-kampania.md': ('z dopiskiem „%s” pod pytaniem (00, Q10); więcej niż 8 → wycena indywidualna na podstawie ankiety ERGO Hestii (00, D51)' % DOPISEK_OSOB,
                                            '„Składka do indywidualnej wyceny – %s”' % POWOD_OSOB, 'składkę ustala ERGO Hestia na podstawie ankiety, a doradca wysyła osobisty link (00, D51)'),
    '09-design-v2-bloom.md': ('zawsze na podstawie ankiety ERGO Hestii (00, D51)',),
    '10-design-v3-old-money.md': ('dopisek „%s” (`#osoby-podpowiedz`, w opisie grupy przez `aria-describedby`' % DOPISEK_OSOB, 'Powód przy osobach: „%s” (od 22.12.2026, 00 Q10' % POWOD_OSOB,
                                  '**Każda wycena indywidualna gabinetu to ankieta ERGO Hestii (00, Q11 i D51', '„%s”' % NOTA_AH, '„%s”; drugie zdanie wspólne' % NOTA_OSOB, 'tak samo w wariancie bez działalności gospodarczej, gdzie opis wariantu mówi',
                                  '„%s” – 00, D51)' % NOTA_OSOB, KONIEC_STALEJ + '”'),
    '11-strefa-klienta.md': ('(w obu przypadkach składkę ustala indywidualnie ERGO Hestia na podstawie ankiety – 00, D49 i D51)', 'więcej niż 8 osób wykonujących zabiegi) i że wypełnienie',
                             '## 37. Zmiany po decyzjach z 22.12.2026 (00, Q10, Q11 i D51'),
    '12-integracja-apk-wniosek-polisa.md': ('przy więcej niż 8 osobach wykonujących zabiegi (00, D51, 22.12.2026) ankieta jest częścią tego samego linku', 'więcej niż 8 osób wykonujących zabiegi (00, D51 – po zmianie w CRM, 14 P1-17)',
                                            'więcej niż 8 osób – 00, D51; CRM do zmiany, 14 P1-17'),
    '13-przeniesienie-formularzy/dokumenty-produktowe.md': ('potrzebna też przy więcej niż 8 osobach wykonujących zabiegi (00, D51',),
    '14-integracja-wnioskow-z-crm.md': ('**Ankieta ERGO Hestii przy zabiegach wymagających ankiety i przy więcej niż 8 osobach wykonujących zabiegi** (program',
                                        '**OC – ankieta ERGO Hestii przy zabiegach wymagających ankiety i przy więcej niż 8 osobach wykonujących zabiegi**',
                                        'Ankieta ERGO Hestii przy zabiegach wymagających ankiety i przy więcej niż 8 osobach wykonujących zabiegi (00, D51; CRM do zmiany – P1-17) zostaje w linku',
                                        'P1-17 (00, D51) – krok ankiety w CRM także przy więcej niż 8 osobach', 'tylko osoby wykonujące zabiegi, bez recepcji i osób sprzątających – 00, Q10',
                                        'bez zabiegów a–h `notatka_dla_doradcy`: „Zabiegi wykonuje więcej niż 8 osób – składkę ustala ERGO Hestia na podstawie ankiety. CRM przy tej odpowiedzi nie otwiera ankiety'),
    '../../DESIGN.md': ('**Dopisek pod pytaniem o osoby `.osoby-podpowiedz`**', '„%s”; `--text-xs`/1.55' % DOPISEK_OSOB, '**Nota wyceny indywidualnej `#calc-ankieta`**', 'Przy wyniku – gabinetu i wariantu bez działalności gospodarczej – nie pisz „Doradca przygotuje wycenę”', KONIEC_STALEJ + '” (koniec zdania od 22.12.2026 – 00 D51)'),
    BRIEF_Q6: ('2026-12-22-Q10-Q11-osoby-i-ankieta.md', 'wycena indywidualna na podstawie ankiety.”', '„do indywidualnej wyceny przez doradcę” z bloku niżej zmienia brief',
               'brzmienia `renewalDocs.ts:273` i `:380` oraz `+page.svelte:326` i `:353` zmienia brief', 'osobne dla więcej niż 8 osób – brief', 'wniosek wykonawcy z Q11, nie cytat: wycena indywidualna z ankietą'),
    BRIEF_Q10: ('> „%s”' % CYTAT_Q10, '> „%s”' % CYTAT_Q11, 'to wniosek wykonawcy z tych odpowiedzi, nie cytat zleceniodawcy', '**warunek uruchomienia portalu** (część Q11, p. 4)', '„%s”' % DOPISEK_OSOB,
                '„gabinet zatrudnia więcej niż 8 osób” → **„%s”**' % POWOD_OSOB, '## 6. Przypadki testowe', '## 7. Kryteria odbioru', '## 8. Otwarte pytania – odpowiada zleceniodawca albo ERGO Hestia', 'bez kroku ankiety',
                '`crmaura` @ `e11c8d2`', 'Wniosek wykonawcy z odpowiedzi na Q11 (nie cytat – o odnowienia zleceniodawca nie był pytany)', '`renewalDocs.ts:442-443` (`mailPotwierdzenie`: odnowienie bez zmian)',
                '„do indywidualnej wyceny przez ERGO Hestię na podstawie ankiety”', '`KrokWniosek.svelte:146-150`, `KrokWniosekNowy.svelte:184-188`', '`KrokWniosekNowy.svelte:245`',
                '`src/lib/policyImport/wniosek.ts:135`', '`renewalFlow.ts:463` (tytuł zadania)', '`KrokPodsumowanie.svelte:181`', '`+page.svelte:350-363` (po wysłaniu)', '**klient nie przejdzie dalej**',
                '| 14 | Pierwsza polisa, APK `9+`', '| 15 | Pierwsza polisa, APK `9+`', 'Przypadki 1–15 z p. 6'),
}


def sprawdz_q10_q11(dok):
    """Część O w dokumentach. dok – {ścieżka względem docs/koncepcja: tekst}. Zwraca błędy."""
    out = []
    d00, d14 = dok['00-koncepcja-portalu-beautypolisa.md'], dok['14-integracja-wnioskow-z-crm.md']

    def wiersz(d, id_):
        m = re.findall(r'^\| %s \|.*$' % id_, d, re.M)
        return m[0] if len(m) == 1 else ''

    def sloty(gdzie, tekst, slowa):
        out.extend('%s bez „%s”' % (gdzie, x) for x in slowa if x not in tekst)
    q10, q11, d51 = wiersz(d00, 'Q10'), wiersz(d00, 'Q11'), wiersz(d00, 'D51')
    for id_, w, cytat, znak in (('Q10', q10, CYTAT_Q10, '**Rozstrzygnięte 22.12.2026:**'), ('Q11', q11, CYTAT_Q11, '**Rozstrzygnięte 22.12.2026 (D51):**')):
        if not w.split(' | ')[-1].startswith('%s zleceniodawca (dosłownie, cała odpowiedź): „%s” **Wniosek:**' % (znak, cytat)):
            out.append('00: %s nie zaczyna odpowiedzi od „%s” z dosłownym cytatem „%s” i wnioskiem' % (id_, znak, cytat))
    w10, _, r10 = q10.partition('**Interpretacja wykonawcy (nie cytat):**')
    i10, _, z10 = r10.partition('**Bez zmian – treść ubezpieczyciela:**')
    u10, _, h10 = z10.partition('Dawny wariant roboczy (do 22.12.2026):')
    sloty('00: Q10 (wniosek)', w10, ('zadane zleceniodawcy: kogo liczymy w tym pytaniu', 'wyłącznie osoby wykonujące zabiegi, łącznie z klientką lub klientem – bez recepcji i osób sprzątających',
                                     '„Ile osób wykonuje zabiegi w gabinecie (łącznie z Tobą)?”', '„%s”' % DOPISEK_OSOB, '„%s”' % POWOD_OSOB, 'FAQ „Co, jeśli', 'FAQPage strony głównej jest jeszcze do dodania', '`llms.txt`', 'lead do CRM', 'opisy w SQL', '`pytania.osoby_podpowiedz`'))
    sloty('00: Q10 (interpretacja)', i10, ('dopłata 25% i kwoty bez zmian',))
    sloty('00: Q10 (treść ubezpieczyciela, CRM)', u10, ('„Liczba zatrudnionych osób”', '„Liczba zatrudnionych od 6 do 8”', '14, C21', BRIEF_Q10, '14 P1-17', '`check_zgodnosc_crm.py` (odstępstwo Q10)'))
    sloty('00: Q10 (dawny wariant roboczy)', h10, ('bez dopisku, kogo liczyć',))
    w11, _, r11 = q11.partition('**Interpretacja wykonawcy (nie cytat):**')
    i11, _, c11 = r11.partition('**Warunek uruchomienia portalu:**')
    c11, _, o11 = c11.partition('**Otwarte szczegóły – do ERGO Hestii i zleceniodawcy**')
    o11, _, h11 = o11.partition('Dawny wariant roboczy (do 22.12.2026):')
    sloty('00: Q11 (wniosek)', w11, ('zadane zleceniodawcy: czy przy więcej niż 8 osobach potrzebna jest ankieta', 'każda wycena indywidualna w programie OC odbywa się na podstawie ankiety ERGO Hestii – także przy więcej niż 8 osobach',
                                     '„…ustala ją indywidualnie ERGO Hestia na podstawie ankiety.”', '`#calc-ankieta`', 'podpowiedź list', 'FAQ', 'noty taryfy', 'JSON-LD produktu', '`llms.txt`', 'słownik', 'lead do CRM', 'Strefie Klienta'))
    sloty('00: Q11 (interpretacja)', i11, ('pod osobistym linkiem', 'tylko po zalogowaniu w Strefie (Q5 c)', 'wariant bez działalności gospodarczej nie pyta o liczbę osób'))
    sloty('00: Q11 (warunek uruchomienia)', c11, ('**nie otwiera ankiety**', 'Zanim portal ruszy, CRM musi otwierać ankietę także w tym przypadku', BRIEF_Q10, '14 P1-17', '`notatka_dla_doradcy`', 'brief Q6, p. 7 d',
                                                       '**Wniosek wykonawcy dla odnowień (nie cytat; zleceniodawca nie był o nie pytany):**'))
    sloty('00: Q11 (otwarte szczegóły)', o11, ('14 C21, C22', 'skan ankiety', 'odnowienie bez APK'))
    sloty('00: Q11 (dawny wariant roboczy)', h11, ('przez doradcę, bez wzmianki o ankiecie',))
    sloty('00: D51', d51, ('„%s”' % CYTAT_Q10, '„%s”' % CYTAT_Q11, '(rozstrzyga Q10 i Q11)', 'nie ma wyceny indywidualnej bez ankiety ERGO Hestii', '**Bez zmian (istniejące reguły, nie treść tych odpowiedzi):**',
                           '**Wdrożenie portalu (decyzje wykonawcy, nie zleceniodawcy):**', '„%s”' % ot.SKLADKA_STALA, '„%s”' % NOTA_AH, '„%s”' % NOTA_OSOB, '„%s”' % ot.NOTA_ANKIETY_LINK, '„%s”' % DOPISEK_OSOB, '„%s”' % POWOD_OSOB,
                           '**Warunek uruchomienia portalu:**', '14 P1-17', BRIEF_Q10, 'część O',
                           'bez dawnego „Doradca przygotuje wycenę”, bo ustala ją ERGO Hestia', 'tak samo w wariancie bez działalności gospodarczej (D48)'))
    sloty('00: Q6 (odnowienia, 9+)', wiersz(d00, 'Q6'), ('wniosek wykonawcy z odpowiedzi na Q11, nie cytat: ankieta i wycena indywidualna',))
    d49 = wiersz(d00, 'D49')
    sloty('00: D49', d49, ('„%s”' % ot.SKLADKA_STALA, 'D51'))
    sloty('00: D43', wiersz(d00, 'D43'), ('Q10 i Q11 – 22.12.2026, D51', 'Pytania otwarte %s' % pytania_otwarte(d00)))
    sloty('00: wstęp do Q1–Q15', ''.join(re.findall(r'^\*\*OC po Aneksie nr 5 \(D43\) – pytania Q1–Q15\*\*.*$', d00, re.M)), ('Q10 i Q11 – 22.12.2026 (liczą się tylko osoby wykonujące zabiegi; każda wycena indywidualna OC to ankieta, D51)',))
    sloty('00: nagłówek', ''.join(re.findall(r'^\| Data \|.*$', d00, re.M)).partition('wcześniej tego dnia')[0], ('(Q10)', '(Q11)', 'nowa decyzja D51', 'warunek uruchomienia portalu'))
    p13 = d00.partition('## 13. Decyzje zleceniodawcy blokujące start fazy 1')[2].partition('\n## ')[0]
    sloty('00: §13', p13, ('**Warunek uruchomienia portalu (D51, 22.12.2026):** krok ankiety w CRM także przy więcej niż 8 osobach bez zabiegów a–h (14 P1-17)', 'CRM jej wtedy nie otwiera'))
    if {'Q10', 'Q11'} & set(pytania_otwarte(d00)):
        out.append('00: Q10 albo Q11 nadal w rejestrze pytań otwartych')
    p17, c21, c22 = wiersz(d14, 'P1-17'), wiersz(d14, 'C21'), wiersz(d14, 'C22')
    sloty('14: P1-17', p17, ('„%s”' % CYTAT_Q10, '„%s”' % CYTAT_Q11, '**Warunek uruchomienia portalu.**', 'dziś krok i serwer zależą tylko od zabiegów a–h', '„%s”' % DOPISEK_OSOB, '(`program.ts:73`)', BRIEF_Q10, 'usuwa odstępstwo Q10',
                               'odnowienia z więcej niż 8 osobami (wniosek wykonawcy z Q11, nie cytat;'))
    sloty('14: P1-15', wiersz(d14, 'P1-15'), ('Wniosek wykonawcy z odpowiedzi na Q11 z 22.12.2026 (00, D51; nie cytat',))
    sloty('14: C19', wiersz(d14, 'C19'), ('[22.12.2026: przy `9+` – wniosek wykonawcy z Q11 (nie cytat): ankieta i wycena indywidualna, P1-17;',))
    sloty('14: C21', c21, ('pytanie do ERGO Hestii', '„Liczba zatrudnionych osób”', '„Liczba zatrudnionych od 6 do 8”', 'też tylko osoby wykonujące zabiegi, czy cały personel?', 'Treści ubezpieczyciela portal nie zmienia'))
    sloty('14: C22', c22, ('Co wpisać w p. 2 ankiety', 'skan podpisany odręcznie', 'przy odnowieniu bez APK', BRIEF_Q10))
    for n, slowa in ZAPISY_O.items():
        sloty(n.rsplit('/', 1)[-1] + ' (Q10, Q11)', _norm_n(dok[n]), slowa)
    for n, t in dok.items():
        for w in t.split('\n'):
            w = _norm_n(w)
            for wz, co in ((RE_ZATRUDNIA, '„zatrudnia” przy progu 8 osób poza opisem CRM (Q10)'),
                           (re.compile(r'w pozostałych przypadkach ustala ją indywidualnie ERGO Hestia(?! na podstawie ankiety)'), 'zdanie o stałej składce z dawnym końcem (Q11)')):
                for m in wz.finditer(w):
                    if not RE_HISTORIA_Q10.search(w[max(0, m.start() - 160):m.end() + 160]) or 'dawnym końcem' in co:
                        out.append('%s: „…%s…” – %s' % (n, w[max(0, m.start() - 60):m.end() + 40], co))
            for m in RE_KIERUNEK_Q11.finditer(w):
                out.append('%s: „…%s…” – wniosek o odnowieniach jako odpowiedź zleceniodawcy; oznacz go jako wniosek wykonawcy (Q11)' % (n, w[max(0, m.start() - 40):m.end() + 60]))
            for z in zdania_j(w):
                if RE_9.search(z) and RE_DORADCA_WYCENIA.search(z) and not RE_HISTORIA_Q10.search(z):
                    out.append('%s: „%s” – wycenę przy więcej niż 8 osobach ustala ERGO Hestia na podstawie ankiety (Q11)' % (n, z[:200]))
    return out


def MUTACJE_Q10_Q11(dok):
    """[(opis, dok)] – każda mutacja musi dać nowy błąd części O w dokumentach."""
    n00, n14 = '00-koncepcja-portalu-beautypolisa.md', '14-integracja-wnioskow-z-crm.md'

    def zm(n, a, b, ile=1):
        return {**dok, n: dok[n].replace(a, b, ile)} if a in dok[n] else None

    def zw(n, id_, a, b):
        m = re.search(r'^\| %s \|.*$' % id_, dok[n], re.M)
        return {**dok, n: dok[n][:m.start()] + m.group(0).replace(a, b) + dok[n][m.end():]} if m and a in m.group(0) else None

    def dop(n, zd):
        return {**dok, n: dok[n] + '\n\n%s\n' % zd}
    m = [
        ('Q10 znowu otwarte', zw(n00, 'Q10', '**Rozstrzygnięte 22.12.2026:**', '**Do odpowiedzi:**')),
        ('Q10: cytat poprawiony', zw(n00, 'Q10', CYTAT_Q10, 'liczymy tylko osoby zabiegowe, a nie recepcję')),
        ('Q10: interpretacja jako decyzja', zw(n00, 'Q10', '**Interpretacja wykonawcy (nie cytat):**', '**Decyzja zleceniodawcy:**')),
        ('Q10: treść ubezpieczyciela do zmiany', zw(n00, 'Q10', '**Bez zmian – treść ubezpieczyciela:**', '**Do zmiany:**')),
        ('Q10: bez dawnego wariantu', zw(n00, 'Q10', 'Dawny wariant roboczy (do 22.12.2026):', 'Uwaga:')),
        ('Q10: liczy się też recepcja', zw(n00, 'Q10', 'bez recepcji i osób sprzątających', 'razem z recepcją')),
        ('Q11 znowu otwarte', zw(n00, 'Q11', '**Rozstrzygnięte 22.12.2026 (D51):**', '**Do odpowiedzi:**')),
        ('Q11: cytat skrócony', zw(n00, 'Q11', CYTAT_Q11, 'tak, wycena indywidualna to zawsze ankieta')),
        ('Q11: ankieta tylko przy a–h', zw(n00, 'Q11', 'także przy więcej niż 8 osobach wykonujących zabiegi, gdy', 'tylko gdy')),
        ('Q11: bez warunku uruchomienia', zw(n00, 'Q11', '**Warunek uruchomienia portalu:**', 'CRM:')),
        ('Q11: CRM „otwiera” ankietę', zw(n00, 'Q11', '**nie otwiera ankiety**', '**otwiera ankietę**')),
        ('Q11: bez dawnego wariantu', zw(n00, 'Q11', 'Dawny wariant roboczy (do 22.12.2026):', 'Uwaga:')),
        ('Q11: bez otwartych szczegółów', zw(n00, 'Q11', '**Otwarte szczegóły – do ERGO Hestii i zleceniodawcy**', '**Szczegóły**')),
        ('D51 usunięta', zw(n00, 'D51', '| D51 |', '| D5x |')),
        ('D51: jeden cytat', zw(n00, 'D51', '„%s”' % CYTAT_Q11, '')),
        ('D51: wdrożenie jako decyzja zleceniodawcy', zw(n00, 'D51', '(decyzje wykonawcy, nie zleceniodawcy)', '(decyzje zleceniodawcy)')),
        ('D51: dawny koniec zdania', zw(n00, 'D51', ot.SKLADKA_STALA, ot.SKLADKA_STALA.replace(' na podstawie ankiety', ''))),
        ('D51: nota bez ankiety', zw(n00, 'D51', NOTA_OSOB, 'Doradca przygotuje wycenę.')),
        ('D49: dawny koniec zdania', zw(n00, 'D49', ot.SKLADKA_STALA, ot.SKLADKA_STALA.replace(' na podstawie ankiety', ''))),
        ('D43: Q10 i Q11 otwarte', zw(n00, 'D43', 'Q10 i Q11 – 22.12.2026, D51', 'Q10 i Q11 – otwarte')),
        ('wstęp bez Q10 i Q11', zm(n00, 'Q10 i Q11 – 22.12.2026 (liczą się tylko', 'Q10 i Q11 – otwarte (liczą się tylko')),
        ('nagłówek bez D51', zm(n00, '– nowa decyzja D51,', '–')),
        ('§13 bez warunku uruchomienia', zm(n00, '**Warunek uruchomienia portalu (D51, 22.12.2026):**', 'Uwaga (D51):')),
        ('14: P1-17 bez warunku', zw(n14, 'P1-17', '**Warunek uruchomienia portalu.**', '')),
        ('14: P1-17 bez cytatu', zw(n14, 'P1-17', CYTAT_Q10, 'bez recepcji')),
        ('14: C21 usunięte', zw(n14, 'C21', '| C21 |', '| C2x |')),
        ('14: C21 rozstrzygnięte przez portal', zw(n14, 'C21', 'też tylko osoby wykonujące zabiegi, czy cały personel?', 'tylko osoby wykonujące zabiegi.')),
        ('14: C22 bez skanu', zw(n14, 'C22', 'skan podpisany odręcznie', 'formularz')),
        ('10: powód jak w CRM jako aktualny', dop('10-design-v3-old-money.md', 'Powód wyceny indywidualnej w kalkulatorze: gabinet zatrudnia więcej niż 8 osób.')),
        ('06: dawny koniec zdania', dop('06-lead-magnety-lejki-i-kampania.md', ot.SKLADKA_STALA.replace(' na podstawie ankiety', ''))),
        ('05: wycena przez doradcę', dop('05-strategia-tresci.md', 'Przy więcej niż 8 osobach doradca przygotuje wycenę.')),
        ('Q11: wniosek o odnowieniach jako odpowiedź', zw(n00, 'Q11', '**Wniosek wykonawcy dla odnowień (nie cytat; zleceniodawca nie był o nie pytany):**', 'Odpowiedź wskazuje też kierunek dla odnowień:')),
        ('Q6: wniosek o odnowieniach jako odpowiedź', zw(n00, 'Q6', '22.12.2026 wniosek wykonawcy z odpowiedzi na Q11, nie cytat:', 'kierunek wskazała 22.12.2026 odpowiedź na Q11:')),
        ('Q10: FAQPage strony głównej jako gotowa', zw(n00, 'Q10', 'FAQPage strony głównej jest jeszcze do dodania', 'FAQPage strony głównej też')),
        ('D51: wariant z wyceną przez doradcę', zw(n00, 'D51', 'tak samo w wariancie bez działalności gospodarczej (D48)', 'poza wariantem bez działalności gospodarczej (D48)')),
        ('14: P1-15 wniosek jako odpowiedź', zw(n14, 'P1-15', 'Wniosek wykonawcy z odpowiedzi na Q11', 'Odpowiedź na Q11')),
        ('14: P1-17 odnowienia bez oznaczenia', zw(n14, 'P1-17', '(wniosek wykonawcy z Q11, nie cytat;', '(')),
        ('14: C19 bez dopisku o 9+', zw(n14, 'C19', '[22.12.2026: przy `9+`', '[przy `9+`')),
        ('brief: wniosek o odnowieniach jako odpowiedź', zm(BRIEF_Q10, 'Wniosek wykonawcy z odpowiedzi na Q11 (nie cytat – o odnowienia zleceniodawca nie był pytany)', 'Odpowiedź Q11 wskazuje kierunek')),
        ('brief: bez e-maila przy odnowieniu bez zmian', zm(BRIEF_Q10, '`renewalDocs.ts:442-443` (`mailPotwierdzenie`: odnowienie bez zmian)', '`renewalDocs.ts:439`')),
        ('brief: „przez doradcę” w opisSkladki zostaje', zm(BRIEF_Q10, '„do indywidualnej wyceny przez ERGO Hestię na podstawie ankiety”', 'bez zmian')),
        ('brief: bez zdania pod kafelkami sum', zm(BRIEF_Q10, '`KrokWniosek.svelte:146-150`, `KrokWniosekNowy.svelte:184-188`', '`KrokWniosek.svelte:149`')),
        ('brief: bez zdania „bez ankiety” w pierwszej polisie', zm(BRIEF_Q10, '`KrokWniosekNowy.svelte:245`', '`KrokWniosekNowy.svelte`')),
        ('brief: bez przypadku odznaczenia a–h', zm(BRIEF_Q10, '| 14 | Pierwsza polisa', '| 14 | Polisa')),
        ('brief Q6: opisSkladki bez odesłania', zm(BRIEF_Q6, '„do indywidualnej wyceny przez doradcę” z bloku niżej zmienia brief', 'brief')),
        ('brief: cytat Q11 zmieniony', zm(BRIEF_Q10, CYTAT_Q11, 'tak, zawsze ankieta')),
        ('brief: wnioski jako cytat', zm(BRIEF_Q10, 'to wniosek wykonawcy z tych odpowiedzi, nie cytat zleceniodawcy', 'to decyzja zleceniodawcy')),
        ('brief: bez warunku uruchomienia', zm(BRIEF_Q10, '**warunek uruchomienia portalu**', 'zmiana')),
        ('brief: bez przypadków testowych', zm(BRIEF_Q10, '## 6. Przypadki testowe', '## 6. Uwagi')),
        ('brief: bez otwartych pytań', zm(BRIEF_Q10, '## 8. Otwarte pytania – odpowiada zleceniodawca albo ERGO Hestia', '## 8. Uwagi')),
        ('brief Q6 bez odesłania', zm(BRIEF_Q6, '2026-12-22-Q10-Q11-osoby-i-ankieta.md', 'inny brief', -1)),
    ]
    # każdy zapis z ZAPISY_O: pierwsze słowa „ankiety” / dopisek usunięte z dokumentu
    for n, slowa in ZAPISY_O.items():
        if n in (BRIEF_Q6, BRIEF_Q10):
            continue
        for x in slowa:
            t = _norm_n(dok[n])
            m.append(('%s: bez „%s…”' % (n.rsplit('/', 1)[-1], x[:60]), {**dok, n: t.replace(x, '')} if x in t else None))
    return m


def osoby_dokumenty():
    """Część O w dokumentach (Q10, Q11, D51) i test mutacyjny MUTACJE_Q10_Q11."""
    dok = {n: czytaj(K / n) for n in dict.fromkeys(DOKUMENTY_OSOB)}
    bazowe = sprawdz_q10_q11(dok)
    for b in bazowe:
        blad(b)
    for opis, d in MUTACJE_Q10_Q11(dok):
        if d is None:
            blad('test mutacyjny części O (dokumenty) – mutacja bez punktu zaczepienia (tekst się zmienił?): %s' % opis)
        elif not set(sprawdz_q10_q11(d)) - set(bazowe):
            blad('test mutacyjny części O (dokumenty) – mutacja niewykryta: %s' % opis)


def main():
    tylko_snip = '--snippets' in sys.argv
    tylko_dok = '--dokumenty' in sys.argv
    if not tylko_dok:
        snippety_oc()
        for f in SNIPPETY_INNE:
            sprawdz_dokument(SN / f, f, ogolne=False)
        sl = SN / 'slownik.json'
        if not sl.is_file():
            blad('brak snippets/slownik.json')
        for f in ARCHIWA:
            if not (SN / f).is_file():
                blad('brak archiwum snippets/%s' % f)
        dane()
        bez_wplywu_publikowane()
        zasada_jednej_listy()
        brzmienia_aneksu()
        wzor_ankiety()
        bez_dzialalnosci()
        stalosc_skladki()
        zabieg_z_innej_listy()
        limit_op()
        sumy_publikowane()
        osoby_publikowane()
    if not tylko_snip:
        for f in DOKUMENTY:
            sprawdz_dokument(K / f, f)
        wzor_ankiety_dokumenty()
        bez_wplywu_dokumenty()
        bez_dzialalnosci_dokumenty()
        decyzje_dokumenty()
        limit_op_dokumenty()
        sumy_dokumenty()
        osoby_dokumenty()
    if SZCZEGOLY:
        for w in WYJATKI:
            print('wyjątek (stan sprzed D43, oznaczony): %s:%d „%s” – …%s…' % w)
    ile = {}
    for w in WYJATKI:
        ile[w[0]] = ile.get(w[0], 0) + 1
    if ile:
        print('Wyjątki (opisy stanu sprzed D43, oznaczone): ' + ', '.join('%s %d' % kv for kv in sorted(ile.items())))
    for b in BLEDY:
        print(b)
    print('OC spójność: %s (%d)' % ('OK' if not BLEDY else 'BŁĘDY', len(BLEDY)))
    sys.exit(1 if BLEDY else 0)


if __name__ == '__main__':
    main()
