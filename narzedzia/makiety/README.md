# Generatory i kontrole makiet BeautyPolisa

Skrypty, które tworzą i sprawdzają bloki generowane w makietach (`docs/koncepcja/design/v3/`), stronę główną v4
(`docs/koncepcja/design/v4/index.html`) i pliki pomocnicze (`docs/koncepcja/snippets/`). Do 14.11.2026 leżały tylko w katalogu roboczym sesji; przeniesione
do repozytorium w kroku 0 planu „OC beauty po Aneksie nr 5” **bez zmiany logiki**. Zmieniło się tylko to:

- ścieżki bezwzględne do repozytorium i do katalogu sesji są liczone względem położenia skryptu
  (`Path(__file__).resolve().parents[n]`, w Node `path.resolve(__dirname, …)`), więc skrypty można uruchamiać z dowolnego katalogu;
- `gen_oc_beauty.py`, `opieka-medyczna/build.py` i `gen_klauzula.py` dostały tryb `--check` (wcześniej go nie miały;
  dla `gen_oc_beauty.py` zastępuje dawny suchy przebieg `kontrola/oc/gen_dry.py`);
- komentarze, które generatory wstawiają do stron (np. `<!-- GEN:faq (wygenerowane – … ) -->`), wskazują nowe ścieżki;
- zrzuty ekranu z kontroli trafiają do `kontrola/wyniki/` (poza gitem), a `axe-core` jest zależnością z `package.json`.

## Wymagania

- Python 3 (generatory: tylko biblioteka standardowa; `kontrola/slownik/e_static.py`: także `bs4` i `lxml`).
  Zawsze `python3 -I …` – skrypty same dodają swój katalog do `sys.path` tam, gdzie trzeba.
- Do kontroli w przeglądarce: Node.js ≥ 20 i `npm install` w tym katalogu (`axe-core` 4.10.2, `playwright` 1.63.0;
  `node_modules/` jest w `.gitignore`). Przeglądarka: `npx playwright install chromium`, jeśli jeszcze jej nie ma.
  Skrypty używają `chromium.launch()` bez opcji.

## Generatory

Ścieżki względem katalogu głównego repozytorium. Każdy generator podmienia wyłącznie treść między swoimi znacznikami
(idempotentnie); `slownik/gen_strona.py`, `opieka-medyczna/build.py` i `gen_v4.py` budują całą stronę.

| Skrypt | Źródło → wynik |
|---|---|
| `gen_kalkulator_dane.py` | `snippets/zabiegi-oc-beauty.json` (v2), `taryfa-oc-beauty.json`, `oc-skladka.js`, `klauzula-ochrona-prawna.json` → `design/v3/makieta-v3.html`: `gen:zabiegi-data` (dane wyszukiwarki: pozycje list nr 1, 2 i 3 `{id, slug, nazwa, listy}` – przy wyjątku Q4 także `nazwa_pdf` – i ankiety `{id, slug, nazwa, ankieta: litera, aliasy}` – od 21.12.2026 nazwa = brzmienie Aneksu nr 5 pkt 2, aliasy = dawne brzmienia z CRM i sprzed Aneksu, Q5 a), `gen:taryfa-data` (taryfa bez `$comment`, `teksty_crm` i opisów źródeł `zrodlo`/`limit_zrodlo` – ścieżki kodu CRM nie trafiają do publicznego źródła strony; weryfikacja, runda 2), `gen:oc-skladka` (treść `oc-skladka.js`, globalny `OcSkladka`), `gen:taryfa` (tabela „Pełna taryfa OC” + nota, `oc_taryfa.py`), `gen:klauzula` (dialog klauzuli); pola kalkulatora `gen:kalk-rodzaje` (od 19.12.2026 z `p#rodzaje-zasada` – zasada jednej listy, D47), `gen:kalk-osoby` (od 22.12.2026 z `p#osoby-podpowiedz` „Nie licz recepcji ani osób sprzątających.” – `pytania.osoby_podpowiedz` z danych taryfy, opis grupy przez `aria-describedby`; 00, Q10), `gen:kalk-ankieta-nota` (od 22.12.2026: nota `#calc-ankieta` pod wynikiem z `oc_taryfa.NOTY_ANKIETY` – osobne zdanie dla a–h i dla więcej niż 8 osób – i `NOTA_ANKIETY_LINK`; 00, D51), `gen:kalk-sumy`, `gen:kalk-ankieta`, `gen:kalk-ankieta-info`, `gen:kalk-ankieta-wzor` (od 21.12.2026, Q5 c: pod pozycjami a–h, w `#ankieta-pozycje` za `#ankieta-info` – zdanie `oc_taryfa.ZDANIE_WZOR_ANKIETY` „Pusty wzór ankiety pobierzesz po zalogowaniu w Strefie Klienta.” z odnośnikiem do `strefa/logowanie.html`; asercje: położenie, jedyny odnośnik – do logowania, strona bez odnośnika do pliku ankiety) i w FAQ strony głównej dokumenty `gen:faq-ankieta-dokumenty` oraz zasada jednej listy `gen:faq-zasada-listy` (asercje D47: `fieldset#kalk-rodzaje aria-describedby="rodzaje-zasada"`, pusty `p#zab-podpowiedz` z `aria-live` pod chipami, lead „Dla kogo” bez „kolejne rodzaje możesz dodać samodzielnie”, od 22.12.2026 ze zdaniem „Jeśli choć jeden Twój zabieg jest tylko na innej liście, obowiązuje taryfa pełna.” – D50); od 21.12.2026 (Q14 – 2/3) `gen:kalk-dzialalnosc` (pierwsze pytanie „Prowadzisz działalność gospodarczą?” – legenda i radio `name="dzialalnosc"` tak / nie, `d-tak` / `d-nie`, bez zaznaczenia; teksty `oc_taryfa.tekst_bez_dzialalnosci`) i `gen:kalk-bez-dzialalnosci` (opis wariantu w `div#bez-dzialalnosci` w fieldsecie pytania: nazwa – słowa Aneksu, `<wbr>` po ukośniku, cena z kwotą w `<strong>`, ochrona prawna, zakres list w spanach z id – źródło zdań dla skryptu, odesłanie do doradcy z odnośnikiem `#kontakt`, temat OC); asercje Q14: pytanie to pierwsze pole formularza OC, przed rodzajami; Tak / Nie bez `checked`; opis w fieldsecie za polami, bez `hidden` (widoczny bez JS), nazwa = taryfa, jedyny odnośnik – do formularza; pusty `p#zab-wariant` z `aria-live` pod podpowiedzią list; pole leada `dzialalnosc`; od 21.12.2026 (Q14 – 3/3) treść elementów `data-gen` z `oc_taryfa.DATA_GEN` (`oc-od` – „od 350 zł”, `oc-od-kwota`, `oc-gabinet-od` – „od 400 zł”, `oc-sumy` – „50 000–300 000 zł”, `bd-cena`; od poprawek po weryfikacji także `oc-sumy-gabinet` – „100 000–300 000 zł” i `bd-ochrona` – zdanie o ochronie prawnej wariantu; od Q6 – 21.12.2026 – `oc-stala` i `oc-stala-krotko`: kiedy składka OC jest stała, `oc_taryfa.SKLADKA_STALA`; minimum w `DATA_GEN_MIN`: lead i liczby hero – wyłącznie OC gabinetu (Q14 (8) „zostaje 400”, asercja hero: tylko `oc-gabinet-od` i `oc-sumy-gabinet`, bez 350 zł), przełącznik kalkulatora, kafel produktu, FAQ „Od czego zależy składka OC?”, nota i atut z warunkiem o ankiecie; od 22.12.2026 (Q8) `op-limit` – „100 000 zł”, limit ochrony prawnej z `ochrona_prawna.limit`: stopka dialogu klauzuli i FAQ `#faq-ochrona-prawna`; asercje: stopka bez dawnej adnotacji o źródle, blok klauzuli bez limitu) i dane `script#dzialalnosc-teksty` w `gen:kalk-dzialalnosc` (teksty skryptu przy pierwszym pytaniu – poprawki po weryfikacji Q14), a w `gen:taryfa` także tabela wariantu bez działalności (znaczniki w makiecie od kroku 4; bez znacznika `gen:kalk-rodzaje` – „tryb przejściowy” z komunikatem `uwaga: kalkulator OC w starym układzie`) |
| `gen_oc_beauty.py` (+ `gen_oc_beauty.szablon.html` tylko dla `--init` – szablon sprzed Aneksu nr 5, dziś kończy się błędem „brak znacznika GEN:taryfa”) | `zabiegi-oc-beauty.json` (v2) i `zabiegi-oc-beauty-wycofane.json`, `taryfa-oc-beauty.json`, `faq-oc-beauty.json`, `klauzula-ochrona-prawna.json`, `schema-produkt-oc-beauty.json`, `schema-home.json` → `design/v3/oc-beauty.html`: bloki `GEN:jsonld`, `GEN:zabiegi-skok`, `GEN:zabiegi` (sekcje `#lista-1`, `#lista-2`, `#podologia` – lista nr 3 od 19.12.2026, `#ankieta`; `<li id="<slug>">` / `<slug>-lista-2`, numery z PDF, aliasy dawnych kotwic `span.z-alias` bez `hidden` – slugi z archiwum wycofanych w sekcji `#podologia`; przy wyjątku Q4 przypis `span.z-pdf[data-nazwa-pdf]` „(w PDF programu: »…«)”; sekcja `#ankieta` – od 21.12.2026 litera + brzmienie Aneksu nr 5 pkt 2, eyebrow „Aneks nr 5, pkt 2”, opis źródła z wyciągu Aneksu, dawne brzmienia w `li[data-aliasy]` dla filtra – Q5 a; w nagłówku sekcji, w miejscu „Pobierz listę” – zdanie `oc_taryfa.ZDANIE_WZOR_ANKIETY` `p#ankieta-wzor` z odnośnikiem do logowania, strona bez odnośnika do pliku ankiety – Q5 c, asercje), `GEN:zabiegi-reguly` (od 19.12.2026 z zasadą jednej listy – D47), `GEN:taryfa`, `GEN:klauzula`, `GEN:faq` (pole `{zasada_jednej_listy}`), liczby w `data-gen="liczba-lista-1"`, `"liczba-lista-2"`, `"liczba-lista-3"`, `"liczba-ankieta"`; zapisuje też `snippets/schema-faq-oc-beauty.json` (FAQPage = widoczne pytania); sprawdza meta description = opis WebPage; od 21.12.2026 (Q14 – 3/3): w `GEN:taryfa` tabela wariantu bez działalności (`oc_taryfa.tabela_bez_dzialalnosci`) obok taryfy gabinetu, w `GEN:zabiegi-reguly` zdanie `oc_taryfa.regula_bez_dzialalnosci()`, FAQ – pola `{bd.*}` (teksty `oc_taryfa.TEKSTY_BEZ_DZIALALNOSCI`, kwoty z taryfy, `{bd.doradca_link}` z odnośnikiem do formularza), pole `{oc.stala}` (Q6 – `oc_taryfa.SKLADKA_STALA`) i pytanie `{bd.faq_pytanie}` (ostatnie – `#pytanie-6`), elementy `data-gen` w hero i w leadzie sekcji taryfy (`oc-stala`; `DATA_GEN_MIN`); asercje: tabela wariantu = taryfa, zdanie w zasadach, pytanie FAQ ostatnie ze zdaniami wariantu, cena wariantu w „Ile kosztuje…”, „od 400 zł” na stronie tylko w zdaniu o gabinecie; od 22.12.2026 (D50 – 2/2): `OPIS_STRONY` ≤ 155 znaków (asercja), opis reguły bez warunku o zabiegu (`oc_taryfa.reguly_kategorii(zabiegi=False)`) tam, gdzie obok stoi zasada jednej listy – ta sama reguła raz w widoku, `lamanie()` – `<wbr>` po ukośniku w najdłuższych słowach nazw zabiegów (tekst bez zmian); od 22.12.2026 (Q8) limit ochrony prawnej: `data-gen="op-limit"` w akapicie i w fakcie „Suma ubezpieczenia” sekcji `#ochrona-prawna`, pole `{op.limit}` w FAQ (asercje: akapit, fakt, FAQ ze zdaniem `oc_taryfa.ZDANIE_LIMITU_OP`, blok klauzuli bez limitu) |
| `gen_strefa_zabiegi.py` | `zabiegi-oc-beauty.json` (v2), `zabiegi-oc-beauty-wycofane.json` → `design/v3/strefa/dam-prace.html`: `gen:zabiegi-data` (`{listy, zabiegi, wycofane}`; zabieg z `nazwa_pdf` przy wyjątku Q4 i pozycja a–h z `aliasy` (dawne brzmienia, Q5 a) – wyszukiwarka okna szuka też po nich), 4 bloki `gen:zabiegi-checkboxy:*` (sekcje lista nr 1, lista nr 2, lista nr 3, ankieta; pozycja z list nr 1 i 2 w obu sekcjach z tym samym `value`; `data-lista`), treść `div.zab-tags` (wycofane id – nazwa z dopiskiem „pozycja wycofana z listy”, na końcu; id przywrócone na listę nr 3 – bieżąca nazwa) |
| `gen_zabiegi_sql.py` | `zabiegi-oc-beauty.json` (v2), `zabiegi-oc-beauty-wycofane.json` → `snippets/strefa-klienta.sql`: blok `gen:zabiegi-ids` (funkcja `zabiegi_ids()`: 141 aktywnych, 11 wycofanych; każde wycofane id musi mieć wpis w archiwum, a id z poprzedniej listy wycofanych wraca do aktywnych tylko z wpisem `przywrocone` – inaczej błąd) |
| `gen_klauzula.py JSON PLIK [WCIĘCIE]` | `klauzula-ochrona-prawna.json` → blok `gen:klauzula` w podanym pliku; dziś `design/v3/strefa/panel.html` (wcięcie domyślne); od 22.12.2026 (Q8) także `data-gen="op-limit"` w stopce okna klauzuli z taryfy, asercje: dopłata i limit w stopce = taryfa, treść klauzuli bez limitu (D30) |
| `gen_wspolne.py` | lista `PRODUKTY` w skrypcie (od 21.12.2026 cena OC z taryfy: „od 350 zł rocznie” = `oc_taryfa.SKLADKA_OD_OC` – najniższa składka OC z wariantem bez działalności gospodarczej, 00 D48; opis OC „składka z taryfy programu ERGO Hestia” – bez „stałej”, Q6) → menu „Ubezpieczenia”, szuflada, pasek akcji na telefonie, wspólne CSS/JS (`gen:menu-produkty`, `gen:menu-mobilne`, `gen:pasek-akcji`, `gen:wspolne-css`, `gen:wspolne-js`) na 6 stronach publicznych, `opieka-medyczna.html` i `slownik.html` (od 15.11.2026 opieka medyczna ma w `PRODUKTY` plik `opieka-medyczna.html` i opis ceny „Cenę przygotuje doradca” – bez kwot; akcja paska na tej stronie → `#zapytanie`) |
| `opieka-medyczna/build.py` (+ `data.py`, `template.html`, `common.css`, `common.js`) | → cała `design/v3/opieka-medyczna.html` i `snippets/schema-produkt-opieka-medyczna.json`; bloki wspólne bierze z `gen_wspolne.py` (wstawia je po `nbsp()`, więc są identyczne jak u `gen_wspolne.py`), stopkę – z `nnw-dzieci.html` (bieżąca pozycja „Opieka medyczna”; dawny `footer.html` usunięty 15.11.2026 – rozjechał się z oryginałem), na końcu oznacza pojęcia funkcją `przetworz()` z `slownik/gen_terminy.py` – wynik jest od razu stroną końcową |
| `utrata-dochodu/gen_faq.py` | lista pytań w skrypcie (przeniesiona 17.11.2026 z dawnego skryptu budującego stronę z katalogu roboczego sesji) → `design/v3/utrata-dochodu.html`: blok `GEN:faq` (widoczne `<details>`, tekst przez `typografia.html()`) i węzeł `FAQPage` w bloku `GEN:jsonld` (bez twardych spacji i znaczników; pozostałe węzły JSON-LD bez zmian – asercja, że `json.dumps(indent=1)` odtwarza blok znak w znak); brzmienie bez pierwszej osoby i strony biernej (raport 16, 3.3); zakazane zwroty („podajemy”, „nie zostały zgłoszone”) – asercja |
| `slownik/gen_strona.py` | `snippets/slownik.json` (+ szkielet z `tax-protect.html`, bloki z `gen_wspolne.py`) → cała `design/v3/slownik.html`; pole `dawne_id` hasła → pusta kotwica `span.haslo-alias#haslo-<dawne_id>` bez `hidden` (np. `#haslo-grupa-ryzyka` → hasło „Rodzaj działalności (OC dla branży beauty)”, 00 D43) |
| `slownik/gen_terminy.py` | `snippets/slownik.json` → oznaczenia pojęć (`a.bp-termin`), bloki `gen:slownik-css` i `gen:slownik-js` na 11 stronach (lista `STRONY`; od 15.11.2026 także `opieka-medyczna.html` i `strefa/szkolenia.html`) i link „Słownik pojęć” w stopce / szufladzie; pomija bloki `gen:*`/`GEN:*`, nazwy zabiegów, klauzulę i przykłady `data-przyklad="tak"` (stawki opieki medycznej); klasy wykluczone z oznaczania obejmują listy zabiegów po Aneksie nr 5 (`zlista`, `z-nr`, `z-inna`, `z-alias`, `ankieta-lista`, `zab-groups`, `zab-tags` – uwaga K3) i od 21.12.2026 kartę „Wzory dokumentów” w Strefie (`wzory`, Q5 c – nazwa wzoru dosłownie, ten sam opis na dwóch pulpitach; limit 12 oznaczeń strony zostaje dla „Ustawień”); od 21.12.2026 pomija też elementy `data-gen` (treść z danych – liczby pozycji list, składki i sumy OC; Q14 (3/3)); `INNE_ZNACZENIE` – hasła, których słowo stoi na danej stronie w innym znaczeniu (opieka: „świadczenia medyczne”; szkolenia: prowizja portalu, reklamacja u organizatora) |
| `gen_v4.py [--check \| --wyjscie PLIK]` | `v4/strona.html`, `v4/sekcje/*.html`, `v4/styl/*.css` i `design/v3/makieta-v3.html` (treść, kalkulatory, formularz, skrypty) oraz `taryfa-oc-beauty.json` (składki przy zawodach, suma wariantu bez działalności) → cała `design/v4/index.html`. Uruchamiany jako ostatni, bo czyta wynik pozostałych. Opis niżej: „Strona główna v4” |
| `gen_nazwy_potoczne.py [--check]` | `snippets/zabiegi-oc-beauty-nazwy-potoczne.json` → `do-akceptacji/2026-12-26-Q15-nazwy-potoczne.html`: potoczne nazwy zabiegów do przejrzenia przez zleceniodawcę (00, Q15); strony z nich jeszcze nie korzystają |
| `check_zabiegi_1do1.py [--bez-pdf]` | kontrola (nic nie zapisuje): JSON v2 i archiwum (`zabiegi_model.py`), `#zabiegi-data` w `makieta-v3.html`, listy na `oc-beauty.html` (kolejność, numery/`value`, brzmienie, kotwice, odnośniki „także na liście nr …”, aliasy bez `hidden`, brak `a.bp-termin` w sekcjach list), dane i checkboxy w `dam-prace.html`, `zabiegi_ids()` w SQL; na końcu uruchamia `check_zabiegi_pdf.py` (JSON = PDF i CRM) |

`dane/ankieta.txt` = `pdftotext -layout AnkietaBPEH.pdf` (pusty formularz ankiety z katalogu głównego repozytorium). Kopia PDF w portalu: `design/v3/dokumenty/oc-beauty/ankieta-oceny-ryzyka-wa50-003353-24-a.pdf` (nazwa od 21.12.2026; 15.11–21.12.2026 z dopiskiem `-sprzed-aneksu-5`, wcześniej z dawną numeracją grup; treść i sha256 bez zmian). Od 21.12.2026 wzór jest **aktualny** (zleceniodawca: „w ankiecie nie zmieniło się nic, poza uszczegółowieniem opisów procedur”; 00 Q5) i jest do pobrania **tylko po zalogowaniu w Strefie Klienta** (Q5 c): link wyłącznie w `strefa/panel.html` (karta „Wzory dokumentów” na pulpicie właściciela i pracownika), w `dokumenty-produktowe.json` pole `dostep: strefa-klienta`; strony publiczne nie linkują pliku (kontrola `check_oc_spojnosc.py`, część H).

Moduł wspólny wszystkich generatorów treści (od 17.11.2026, raport 16, rozdz. 3.1 i 5): `typografia.py` – polska typografia
(twarde spacje po jednoliterowych wyrazach – także kilku z rzędu, w grupach cyfr, przed „zł”, „r.”, „osób”, „pozycji”, „miesięcy”, po „nr”,
„poz.”, „art.”, „NIP”, „REGON”, w „sp. z o.o.”, w nazwach marek, przed półpauzą-myślnikiem; „ — ” → „ – ”, „...” → „…”, "…" → „…”);
`html()` dla HTML (`&nbsp;`, znaczniki i atrybuty bez zmian), `esc()`, `tekst()` (U+00A0 – dane wstawiane przez `textContent`),
`JS` (funkcja `bpTypografia` dla skryptów stron), `marki()` (`<span translate="no">` na nazwach marek), `porownaj()` (kontrole: twarda
spacja = spacja, pauza = półpauza). Używają go: `gen_wspolne.py` (`PRODUKTY`), `slownik/gen_terminy.py` (dymki), `slownik/gen_strona.py`
(`t()`), `gen_klauzula.py`, `gen_kalkulator_dane.py` (klauzula, ankieta a–h, legendy, dokumenty), `gen_oc_beauty.py` (skok, listy, reguły,
klauzula, FAQ – w JSON-LD bez twardych spacji), `oc_taryfa.py` (tabela taryfy, nota), `gen_strefa_zabiegi.py` (pola, sekcje, chipy; JS
w bloku `gen:zabiegi-data`) i `opieka-medyczna/build.py` (cała treść strony, także FAQ). Brzmienie list zabiegów, klauzuli i zdań CRM
się nie zmienia. `python3 -I typografia.py` – przykłady i idempotencja.

Moduły wspólne generatorów OC (krok 3 planu): `zabiegi_model.py` (odczyt i walidacja listy v2), `oc_taryfa.py` (formaty kwot – tabele bez groszy,
kwota z wyliczenia z groszami, sumy pełną kwotą „200 000 zł” – `suma_pelna`, `sumy_od_do`, 00 Q9; reguła kategorii D45 i jej opis słowami z kontrolą na 63 połączeniach rodzajów, fixture i grupach `regula_kategorii`; tabela
„Pełna taryfa OC” i nota – jedna dla obu stron; `python3 -I oc_taryfa.py` – kontrola i podgląd), `oc_frazy.py` (zakazane frazy z planu 6.8
z poprawkami K7: sprawdzane tylko w blokach generatorów OC, wyjątki – dawne brzmienia ankiety, nazwy z archiwum wycofanych, „podgrupa N”,
zwroty przeczące; `python3 -I oc_frazy.py PLIK…` – raport dla całych plików). FAQ strony OC: `snippets/faq-oc-beauty.json` (pola `{…}`
wypełnia `gen_oc_beauty.py` z danych; zdania CRM z `taryfa-oc-beauty.json` → `teksty_crm`).

### Dane OC po Aneksie nr 5 (kroki 1–2 planu, 14.11.2026)

Nowe źródła w `docs/koncepcja/snippets/`. Od kroku 3 (15.11.2026) wszystkie generatory OC, `check_zabiegi_1do1.py` i kontrole
`kontrola/dam-prace/*` czytają wersję 2; `dane/ankieta.txt` i `bp-app.js` nie są już źródłem żadnej kontroli.

| Plik | Co to jest |
|---|---|
| `snippets/taryfa-oc-beauty.json` | stałe programu 1:1 z CRM: sumy, 3 kategorie ze stawkami, dopłata 6–8 osób, ochrona prawna (92 zł, limit 100 000 zł ze źródłem – decyzja z 22.12.2026, Q8, i CRM; źródło kwoty limitu: strona OC, FAQ strony głównej, FAQPage i stopki okien klauzuli biorą ją przez `oc_taryfa.LIMIT_OP`, `ZDANIE_LIMITU_OP` i `data-gen="op-limit"`; `slownik.json` (z niego `slownik.html`), `llms.txt`, `schema-produkt-oc-beauty.json` (z niego JSON-LD strony OC), opis pola kalkulatora na stronie głównej i w podglądzie oraz `DEFAULT` w `schema.sql` i jego kopii w 02 mają kwotę wpisaną – przy zmianie limitu do poprawienia ręcznie, zgodność z taryfą sprawdza `check_oc_spojnosc.py`; samą kwotę z decyzji zapisuje `oc_taryfa.kontrola_limitu_op()`, a wzorzec bazy – `sql-testy/testy/oc-wariant.sql`), 6 rodzajów działalności, 3 przedziały osób, pytania APK, powody wyceny indywidualnej, komunikaty braków, zdania CRM przytaczane dosłownie (`teksty_crm`); od 16.11.2026 `regula_kategorii` – grupy rodzajów działalności do reguły kategorii D45 (lista nr 1, lista nr 2, zawsze pełna; odstępstwo od CRM opisane w `$comment`); od 19.12.2026 `regula_kategorii.listy` – lista zabiegów (`pozycje[].lista`) → grupa rodzajów (D47, Q2 wariant A; lista nr 3 = nowy wpis z grupą `zawsze_pelna`); od 22.12.2026 (Q10) `pytania.osoby_podpowiedz` (dopisek portalu, CRM go nie ma) i powód `osoby` „zabiegi wykonuje więcej niż 8 osób” (CRM: „gabinet zatrudnia więcej niż 8 osób” – odstępstwo w `check_zgodnosc_crm.py`) |
| `snippets/oc-skladka.js` | czysta funkcja wyceny (`kategoria(rodzaje, T, zabiegi)` – reguła D45 na grupach `T.regula_kategorii`, od 22.12.2026 (D50) z zabiegami: co najmniej jeden zabieg, którego żadna lista nie należy do zaznaczonych rodzajów (`zabiegiZInnejListy(rodzaje, zabiegi, T)`) – `pelny`; rekord zabiegu bez list – `TypeError`; `skladkaOc` z polem wyniku `zabiegiZInnejListy`) i formaty portalu (`formatKwota` – zawsze z groszami, spacje twarde; `formatKwotaCalkowita`; `formatSuma` – pełna kwota „200 000 zł”, od 22.12.2026, 00 Q9); w przeglądarce globalny `OcSkladka`, w Node moduł CommonJS; wynik `opisCrm` = opis wyceny w formacie CRM (w połączeniach D45 i przy zabiegach D50 – taki, jaki CRM pokaże po zmianie reguły); od 19.12.2026 (D47) `listyWymagane(zabiegi, T)` i `podpowiedzList({zabiegi, rodzaje, osoby, zabiegiAnkieta, ankietaBezPozycji}, T)` → `{stan, wariant, lista, opcje, wymagane, zaznaczone, brakujace, ankieta, indywidualna, kategoria, kategoriaZasady, tekst}` – podpowiedź list w kalkulatorze (nie zmienia zaznaczeń, tekst z twardymi spacjami; mówi z nazwy, co zaznaczyć i co odznaczyć; przy wycenie indywidualnej – ankieta albo więcej niż 8 osób – bez taryfy) |
| `snippets/zabiegi-oc-beauty.json` (wersja 2) | listy nr 1 (49) i nr 2 (63) z PDF Aneksu nr 5, lista nr 3 – podologia (41, PDF Załącznika nr 3, od 19.12.2026 – 00 Q1), ankieta a–h (8) – od 21.12.2026 1:1 z Aneksu nr 5 pkt 2 (00 Q5 a; wyjątek przecinka `zabiegi_model.WYJATKI_ANEKS`), `nazwa_crm` – brzmienie `ZABIEGI_ANKIETA` w CRM (lead do CRM, alias wyszukiwania; wcześniej pole `nazwa`); rekord = zabieg z `pozycje[]` (`nazwa_pdf` – brzmienie PDF przy wyjątku z `zabiegi_model.WYJATKI_PDF`, Q4: g2-42 „Mezoterapia”, w PDF „Metaterapia”); 141 aktywnych id, 38 aliasów `dawne_slugi` (17 sprzed wersji 2 – `lipoliza-iniekcyjna` jest od 21.12.2026 znowu slugiem g4-07, 12 przywróconych pozycji, `metaterapia`, 8 slugów a–h w brzmieniu CRM) |
| `snippets/aneks-5-wa50-003353-24-a.json` | wierny wyciąg treści Aneksu nr 5 (od zleceniodawcy 21.12.2026): nagłówek, ubezpieczyciel, wstęp z datą 06.11.2026, pkt 1–3 (pkt 2 lit. a–h dosłownie – „Toksyna botulinowa,” z adnotacją o przecinku), zakończenie, miejsce i data, stopka; pole `pdf` – sha256, rozmiar, 1 strona, data utworzenia. **PDF nie jest w repozytorium** – podpis i pieczęć imienna pracownika ubezpieczyciela (dane osobowe), nazwisko w metadanych; wyciąg bez bloku podpisu. Kontrola: `check_zabiegi_pdf.py` (`--aneks ŚCIEŻKA` – z PDF) |
| `snippets/zabiegi-oc-beauty-wycofane.json` | archiwum: `wycofane` – 11 pozycji dawnej listy podologicznej, których brzmienie różni się od listy nr 3 (id, slug, nazwa, powód z odpowiednikiem) – do starych ogłoszeń i aliasów kotwic `#podologia`; `przywrocone` – mapa 20 dawnych id g3-* → pozycja listy nr 3 o tej samej treści (dawny slug i nazwa, rodzaj zmiany) |
| `snippets/zabiegi-oc-beauty-propozycje.json` | bez zmiany treści propozycji; oznaczenia względem wersji 2: `nazwa_v2`, `wycofane`, `odwolania_wycofane` i dopisek w `$comment` |

| Skrypt | Co robi |
|---|---|
| `zabiegi_model.py` | wspólny odczyt i walidacja wersji 2 (pola, id, slugi, numeracja list, kolejność, kotwice bez kolizji, archiwum `wycofane` i `przywrocone`, `nazwa_pdf` tylko z `WYJATKI_PDF`; od 21.12.2026 `nazwa_crm` – tylko w ankiecie, różna od nazwy, przy wszystkich pozycjach a–h albo żadnej, bez powtórzeń; `waliduj_aneks()` – pozycje a–h = Aneks nr 5 pkt 2 z wyciągu, wyjątek `WYJATKI_ANEKS` tylko na końcowy przecinek; `nazwa_crm()`, `aliasy_wyszukiwania()`, `brzmienie_aneksu()`, `wczytaj_aneks()`); `pdf_lista()` skleja wiersz zakończony kreską po literze bez spacji („odciążająco–” + „korygujących”); `brzmienie_pdf()`, `wyjatki_fraz()` (brzmienie pozycji list wyłączone z kontroli zakazanych fraz – np. „…u osób z grup ryzyka”, lista nr 3 poz. 31); `python3 -I zabiegi_model.py` – walidacja i podsumowanie |
| `crm_tekst.py` | odczyt stałych z `crmaura/src/lib/renewals/program.ts` jako tekstu (bez uruchamiania kodu CRM); katalog CRM: `--crm`, `CRMAURA_DIR` albo `<katalog nadrzędny repozytorium>/aurabroker/crmaura` |
| `migruj_zabiegi_v2.py [--check]` | jednorazowa migracja v1 (z gita, commit `687654f`) + PDF + CRM → plik v2 i archiwum; `--check` odtwarza wynik i porównuje z plikami (wymaga CRM); odtwarza stan z 15.11.2026 – po zmianach Q1 i Q4 (19.12.2026) i Q5 a (21.12.2026: a–h z Aneksu nr 5, `nazwa_crm`) pliki się od niego różnią celowo |
| `check_zabiegi_pdf.py [--crm K] [--wymagaj-crm] [--aneks P] [--wymagaj-aneksu]` | JSON ↔ PDF list nr 1, 2 i 3 (nagłówki – przy liście nr 3 łącznik z PDF = półpauza w JSON, brzmienie co do znaku przez `zabiegi_model.brzmienie_pdf` – przy wyjątku Q4 pole `nazwa_pdf`, numery, tylko półpauza U+2013, sha256 = `dokumenty-produktowe.json`), PDF ankiety (wzór aktualny – jawna mapa pozycja pkt 2 wzoru ↔ litera Aneksu `ANKIETA_WZOR`, brzmienie wzoru = `nazwa_crm` albo dawne brzmienie tej litery; inne brzmienie niż Aneks to nie błąd; od 21.12.2026 – Q5 c – plik `ankieta-oceny-ryzyka-wa50-003353-24-a.pdf`, sha256 = wpis typu „ankieta” z `dostep: strefa-klienta`, plików pod dawnymi nazwami `DAWNE_PDF_ANKIETY` w repozytorium nie ma), Aneks nr 5 (Q5, 21.12.2026: struktura wyciągu, pozycje a–h = pkt 2 1:1 z wyjątkiem `WYJATKI_ANEKS`, PDF o sha256 Aneksu nie leży w repozytorium; kompletność wyciągu także bez PDF – fragmenty w kolejności dokumentu z pominiętym tekstem bloku podpisu (`pominiete_w_tekscie`) = cała warstwa tekstowa PDF, sha256 tego tekstu = `pdf.tekst_sha256`; z `--aneks` – sha256 pliku i tekstu, strony, tekst PDF = wyciąg co do znaku, fragmenty w kolejności, reszta po ich wycięciu = `pominiete_w_tekscie`, pkt 2 z PDF; bez `--aneks` porównanie z plikiem pominięte z komunikatem; test mutacyjny `MUTACJE_ANEKS` – 17 mutacji danych, wyciągu i mapy wzoru, m.in. obcięty pkt 3 i pusta stopka – z `--aneks` każda mutacja tekstu daje też błąd porównania z tekstem PDF; plik ankiety – kopia do publikacji bez pola autora i XMP, tekst = `tekst_sha256`, rozmiar = manifest, pliku źródłowego `zrodlo_sha256` w makietach nie ma), CRM (`ZABIEGI_LISTA_1/2` = brzmienie PDF, `ZABIEGI_ANKIETA` = `nazwa_crm`, `_DAWNE` → `nazwa_crm`, `_PODSTAWA`, `ZABIEGI_LISTY`), liczby z planu (49 / 63 / 41 / 8, 141 aktywnych, 11 wycofanych, 20 przywróconych – mapa `PRZYWROCONE`, nowe id g3-32…g3-52, 38 aliasów, Q4 i Q5 jako jedyne wyjątki, `nazwa_crm` przy 8 pozycjach a–h); bez CRM część CRM pominięta |
| `pdf_bez_autora.py ŹRÓDŁO CEL` / `--sprawdz PLIK` | kopia PDF do publikacji bez danych osobowych w metadanych (Q5 c, poprawki po weryfikacji 21.12.2026): bez pola Info /Author i bez XMP, obiekty nieużywane usunięte, nagłówek wersji jak w źródle; tekst (`pdftotext -raw`, `-layout`) i obraz stron = źródło, inaczej kopii nie zapisuje; wypisuje rozmiar i sha256 kopii, tekstu i źródła (nazwiska nie wypisuje); zapis wymaga pypdf (tu 6.17.0 – sha256 kopii zależy od wersji, dlatego manifest zapisuje sha256 pliku z repozytorium); `--sprawdz` – tylko `pdfinfo` i bajty pliku (`bledy_metadanych()`: kontrole `check_zabiegi_pdf.py`, `build.py` podglądu) |
| `check_zgodnosc_crm.py [--crm K]` | taryfa i reguła = CRM: stałe, treść `kategoriaZRodzajow`/`skladkaProgramu`/`wycenaNowej`/formatów = wzorzec w skrypcie, powody i komunikaty, `teksty_crm` dosłownie w komponentach CRM; fixture przeliczony niezależnie (Decimal) – 56 przypadków jak CRM + 5 `tylko_portal`, 64 kombinacje, 36 kwot; odstępstwo D45 (00): różnicę kategorii z CRM przyjmuje tylko w 9 połączeniach rodzajów D45 i tylko w przypadkach / kombinacjach z polem `odstepstwo_D45` (= wynik CRM), każdą wypisuje (`ODSTĘPSTWO D45: …`); odstępstwo D50 (00) – CRM liczy taryfę tylko z rodzajów działalności: różnicę przyjmuje tylko w przypadkach z polem `odstepstwo_D50` (zabiegi z innej listy według reguły zapisanej w skrypcie, kwota portalu z kolumny 3, kwota CRM), każdą wypisuje (`ODSTĘPSTWO D50: …`, 6 przypadków); stała `SUMA_NAJCZESCIEJ_WYBIERANA` nieobowiązkowa – po jej usunięciu w CRM (00, Q7) kod 0 i INFO „plakietka usunięta w CRM (Q7) – …” (sprawdzane przy każdym przebiegu także na tekście CRM bez tej stałej); odstępstwo Q10 (00) – powód przy więcej niż 8 osobach: różnicę brzmienia przyjmuje tylko dla tego jednego powodu i tylko w przypadkach z polem `odstepstwo_Q10` (3), każdą wypisuje (`ODSTĘPSTWO Q10: …`); gdy CRM zmieni powód, kod 1 z poleceniem usunięcia odstępstwa; kod 2 bez CRM |
| `kontrola/check_oc_spojnosc.py [--snippets \| --dokumenty] [-v]` | spójność treści OC po Aneksie nr 5 (plan 6.7–6.8, uwagi K7, K10, K12, K14, K16, K17; nic nie zapisuje): zakazane frazy w tekstach OC w `snippets/` (wszystkie z `oc_frazy.py`) oraz frazy OC w SQL i w dokumentach 00, 02, 04, 05, 06, 10, 11, 12, 13 (README, 00-braki, dokumenty-produktowe), 14 – słowa ogólne tylko w połączeniu ze składką/wariantem, poza cudzysłowem; wyjątki tylko dla opisów stanu sprzed D43 (fragment z „D43” i słowem o dawnym stanie albo sekcja z `<!-- oc-spojnosc: historyczne -->`); liczby 49 / 63 / 8 / 20, stawki i reguła kategorii w `llms.txt`, „Dla kogo” (decyzja 14.11.2026), FAQ = `faq-oc-beauty.json`, `AggregateOffer`, hasła słownika, enumy `lead-schema.ts` i CHECK-i SQL = taryfa, kopie `lead-schema.ts`/`schema.sql` w 02, D43 i Q1–Q15 w 00; cytaty CRM (K12 – pierwsze zdanie; K16, opis ochrony prawnej); część D od 22.12.2026 (D50): na stronach makiet, w tekstach publikowanych i w dokumentach żadnego zdania, że wybór zabiegu nie wpływa na składkę, bez warunku w tym samym zdaniu (np. zabieg z listy zaznaczonego rodzaju; w dokumentach także opis stanu sprzed D50 i CRM), a na stronach żadnej składki ani taryfy „od rodzaju działalności” bez listy zabiegów – test mutacyjny `MUTACJE_WPLYWU` (17 zdań, także poprawne) i przykłady zabiegów tylko dosłownie (K14); reguła D45 (`sprawdz_d45`, test mutacyjny `MUTACJE_D45` – runda 3: odmiana, łączniki, wskazanie taryfy bez cudzysłowu i stawką, encje i cudzysłowy ASCII, skróty, wyjątek CRM tylko dla zdań o stanie CRM); enum `Profession` ⊇ 8 slugów `/dla-kogo/*`, pytanie 4 quizu w 06 i stopki 8 stron (runda 3); część F (19.12.2026, D47) – zasada jednej listy `oc_taryfa.ZASADA_JEDNEJ_LISTY` w 8 miejscach (kalkulator, FAQ strony głównej, zasady i FAQ strony OC, FAQPage, słownik JSON i HTML, `llms.txt`), każdy jej fragment tylko w pełnym zdaniu (teksty publikowane, dokumenty), także dawne brzmienia (`DAWNE_ZASADY` – dwie listy i brzmienie sprzed D50; jedyny wyjątek – cytat z 19.12.2026 w 00, D47 a, w całości i z dopiskiem D50), test mutacyjny `MUTACJE_ZASADY`, lead „Dla kogo”, D47 i Q2 w 00; część G (21.12.2026, Q5 a) – teksty publikowane (tekst widoczny: bez komentarzy, skryptów i atrybutów) bez brzmień CRM pozycji a–h (`nazwa_crm`), z testem mutacyjnym, `nazwa_crm` przy 8 pozycjach albo żadnej; Q5 (rozstrzygnięte 21.12.2026), Q14 (od 21.12.2026 rozstrzygnięte – część I) i D43 lit. b w 00; część H (21.12.2026, Q5 c; po weryfikacji – każde konto Strefy) – pusty wzór ankiety tylko po zalogowaniu: plik linkują wyłącznie karty „Wzory dokumentów” w widokach strefy (`KARTY_WZORU`: `strefa/panel.html` `#wzory` i `#wzory-prac`, `strefa/dam-prace.html` `#wzory-pracodawcy` i `#wzory-szukam`, `strefa/szkolenia.html` `#wzory-org` – każda w widoku strefy, nie publicznym; z `download`, plik istnieje = manifest, bez `data-zakladka`), żadna inna strona `design/v3/**/*.html` ani tekst publikowany w `snippets/` (llms.txt, robots.txt, schema-*.json, słownik, FAQ, legal-*) nie linkuje pliku ankiety (adres `*ankiet*.pdf`, nazwa pliku, adres ankiety w CRM), zdanie `oc_taryfa.ZDANIE_WZOR_ANKIETY` z odnośnikiem do logowania przy a–h w kalkulatorze i na stronie OC, wpis ankiety w `dokumenty-produktowe.json` z `dostep: strefa-klienta`; test mutacyjny `MUTACJE_WZORU` (16 mutacji); w dokumentach (01, 03, 00–14, 13/*, do-crm/*) propozycja „/dokumenty” albo gating dla pliku ankiety tylko z Q5 c (z mutacjami); 00 – Q15; część I (21.12.2026, Q14 rozstrzygnięte – D48) – wariant bez działalności gospodarczej: twierdzenia „od N zł” o OC na wszystkich stronach makiet i w tekstach publikowanych („od 400 zł” tylko przy OC gabinetu, przy OC – „od 350 zł”), `data-gen` = taryfa, tabela wariantu, hero i FAQ strony OC, JSON-LD `lowPrice`, `llms.txt`, FAQPage, słownik, Strefa (zakres polisy wariantu), 00 (Q14 z cytatami decyzji, D48, bez „czeka na taryfę”), test mutacyjny `MUTACJE_BEZ_DZIALALNOSCI` (30 mutacji); od Q14 (8) – „zostaje 400” – hero strony głównej (lead i liczby) wyłącznie z OC gabinetu, bez 350 zł i bez `oc-od` / `oc-od-kwota` / `bd-*`; część J (21.12.2026, Q6) – składka OC stała tylko bez ankiety indywidualnej oceny ryzyka: każde zdanie o stałości taryfy, składki, stawki, ceny albo kwoty („stała”, „sztywna”, „z góry znana”, „tyle samo dla każdego”…) na wszystkich stronach makiet (widoczny tekst, atrybuty, JSON i JSON-LD, napisy skryptów), w `llms.txt`, FAQ, `schema-*.json`, taryfie i słowniku ma warunek `oc_taryfa.WARUNEK_STALOSCI` w tym samym albo sąsiednim zdaniu akapitu; wyjątki wypisane jawnie (`INNE_PRODUKTY`, `STRONY_INNYCH_PRODUKTOW`, `DEFINICJE_OGOLNE`); pełne zdanie w 17 miejscach (nota kalkulatora, FAQ, atut, lead taryfy, FAQPage, schema produktu, `llms.txt`, słownik), skrypt kalkulatora ukrywa zdania o taryfie przy wyniku bez kwoty; test mutacyjny `MUTACJE_STALOSCI` (21 mutacji i 4 zdania bez trafień); część K (21.12.2026; tryb `--dokumenty`) – decyzje z 21.12.2026 w dokumentach: 00 – punkt (8) z Q14 rozstrzygnięty z cytatem „zostaje 400” i nieobecny w otwartych (Q14, D48), Q6 rozstrzygnięte z dosłownym cytatem, więcej niż 8 osób jako istniejąca reguła, zmiana słów w CRM jako wniosek wykonawcy, D49 w tabeli decyzji; brief `do-crm/2026-12-21-Q6-slowa-przy-skladce.md` i 14 P1-15 z zależnością od D45 (P1-11); zapisy o „sztywnych” albo „stałych” składkach i taryfie OC w dokumentach 00–07, 09–11, 14 i DESIGN.md tylko z odesłaniem do D49 albo z warunkiem o ankiecie w tym samym wierszu; od 22.12.2026 także Q7 (rozstrzygnięte, cały cytat, plakietka znika z CRM), D50 (cytat, reguła, kwoty przykładów liczone z taryfy, interpretacja wykonawcy oznaczona jako nie cytat), dopiski w D45 i D47, briefy D45 i Q7, 14 P1-11 i P1-16; po weryfikacji także kwoty tabeli p. 7.1 i leada w briefie D45, treści CRM nieprawdziwe po części 2 (oświadczenie, luki ochrony, zdanie o liście ankietowej), notatka dla doradcy w 14 i briefie D45, plakietka i warianty sum „w PDF APK”, nie „w e-mailu”, pierwotne brzmienie pytania Q7; test mutacyjny `MUTACJE_DECYZJI` (76 mutacji i 3 zdania bez trafień); część L (22.12.2026, D50) – zabieg z innej listy: reguła w 18 miejscach (`miejsca_reguly_d50`: tabele taryfy na 3 stronach, zasada pod pytaniem o rodzaj, FAQ obu stron i FAQPage, zdanie o liście nr 3, zasady pod listami, lead „Dla kogo”, `llms.txt`, 4 hasła słownika), dawne skróty zakazane na wszystkich stronach i w tekstach publikowanych (`DAWNE_SKROTY_D50`), `#zab-opis` ze zdaniem CRM, `#taryfa-powod`, bez „wybór nie zmienia składki” w kalkulatorze i `oc-skladka.js`, pole `zabiegi` w każdym liczeniu składki, `otherListProcedureIds` (tylko przy taryfie pełnej gabinetu – `superRefine`) i tekst dla doradcy w `lead-schema.ts`, `oc_zabiegi_inna_lista` (CHECK, granty) w `strefa-klienta.sql`; test mutacyjny `MUTACJE_D50` (33 mutacje); część M (22.12.2026, Q8) – limit ochrony prawnej z taryfy w 14 miejscach (strona OC: akapit, fakt, FAQ, FAQPage w JSON-LD i w `schema-faq-oc-beauty.json`; strona główna: stopka okna klauzuli, FAQ, opis pola; podgląd: opis pola; Strefa: stopka okna klauzuli; słownik JSON i HTML; `llms.txt`; oferta w schema produktu), źródło kwoty w haśle słownika; na wszystkich stronach i w tekstach publikowanych (`limit_publikowany`), w akapicie od pierwszego zdania o klauzuli, każda kwota od 1 000 zł poza sumą gwarancyjną = limit z taryfy, a zdanie z limitem bez „rocznie / w skali roku / na zdarzenie / na sprawę” (roczna może być cena); treść klauzuli bez limitu (D30), bez dawnej adnotacji o źródle; test mutacyjny `MUTACJE_LIMITU` (54 mutacje: w każdym miejscu bez limitu, 50 000 zł i „rocznie”), `ZDANIA_BLEDNE_LIMITU` (13 zdań do wykrycia) i 6 zdań bez trafień; w `--dokumenty` Q8, D30 i D43 w 00, zapisy w 02, 04, 05, 10 i 11, inna kwota limitu także w cytatach, pytania otwarte w D43, 02, 04 i 05 = rejestr Q w 00 (`pytania_otwarte`) z zastrzeżeniem, że w Q8 otwarty jest opis przy polu – `MUTACJE_Q8` (30 mutacji); część N (22.12.2026, Q9) – sumy pełną kwotą: na wszystkich stronach makiet (tekst, atrybuty, JSON i JSON-LD, napisy skryptów, komentarze) i w plikach `snippets/` „tys. zł”, „tysięcy złotych” i „mln zł” tylko przy progach przychodu w Tax Protect (`RE_PROG_TAX`, `STRONY_PROGOW`), bez względu na wielkość liter, bez wyliczeń skróconych inaczej („100–300 000 zł”) i bez innych zapisów sumy („200000 zł”, „200.000 zł”, „100.000–300.000 zł” – wyjątek: cytat „50.000 zł” z Q14 w komentarzach), nagłówki tabel taryfy i kafelki sum = `oc_taryfa.suma_pelna`; test mutacyjny `MUTACJE_SUM` (73 mutacje: skrót w każdym rodzaju miejsca, także w `llms.txt`) i zdania bez trafień; w `--dokumenty` Q9, D43, wstęp i nagłówek 00, 04 (także limit 155 znaków opisów stron), 10, DESIGN.md, a skrót sumy w 00–14, 15, 13/tax-protect-wniosek, briefach i DESIGN.md tylko w opisie dawnego stanu – `MUTACJE_Q9` (20 mutacji); część O (22.12.2026, Q10, Q11, D51) – dopisek „Nie licz recepcji ani osób sprzątających.” raz pod pytaniem o osoby (strona główna, podgląd), widoczny i w opisie grupy; powód „zabiegi wykonuje więcej niż 8 osób”, nigdzie „zatrudnia więcej niż 8 osób”; żadne zdanie o wycenie przy więcej niż 8 osobach bez ankiety i żadna wycena OC „przez doradcę”, także w szyku „ustala indywidualnie doradca” (bez wyjątków – opis wyniku jest jeden dla gabinetu i wariantu bez działalności gospodarczej); FAQ o zabiegach wymagających ankiety; nota `#calc-ankieta` z dwoma zdaniami według powodu i warunkami w skrypcie; stałe miejsca z liczbą wystąpień (`MIEJSCA_O`) – `MUTACJE_OSOB` (61 mutacji) i zdania bez trafień; w `--dokumenty` Q6, Q10, Q11, D43, D49, D51 i §13 w 00, 14 P1-15, P1-17, C19, C21, C22, wniosek o odnowieniach oznaczony jako wniosek wykonawcy, zapisy w 02–14 i DESIGN.md (`ZAPISY_O`), briefy – `MUTACJE_Q10_Q11` (88 mutacji) |

### Kolejność uruchamiania

Po zmianie danych w `snippets/`:

```bash
python3 -I narzedzia/makiety/gen_kalkulator_dane.py
python3 -I narzedzia/makiety/gen_oc_beauty.py
python3 -I narzedzia/makiety/gen_strefa_zabiegi.py
python3 -I narzedzia/makiety/gen_zabiegi_sql.py
python3 -I narzedzia/makiety/gen_klauzula.py docs/koncepcja/snippets/klauzula-ochrona-prawna.json docs/koncepcja/design/v3/strefa/panel.html
python3 -I narzedzia/makiety/gen_wspolne.py
python3 -I narzedzia/makiety/opieka-medyczna/build.py      # po każdej zmianie gen_wspolne.py
python3 -I narzedzia/makiety/slownik/gen_strona.py          # po każdej zmianie gen_wspolne.py albo slownik.json
python3 -I narzedzia/makiety/utrata-dochodu/gen_faq.py      # FAQ utraty dochodu (przed gen_terminy.py)
python3 -I narzedzia/makiety/slownik/gen_terminy.py         # po każdej zmianie treści stron albo slownik.json
python3 -I narzedzia/makiety/gen_v4.py                      # ostatni: po każdej zmianie makieta-v3.html, taryfy albo plików v4/
python3 -I narzedzia/makiety/check_zabiegi_1do1.py
python3 -I narzedzia/makiety/kontrola/check_v4.py           # v4 zgodna z v3
```

Na końcu przebudowa paczki podglądu: `narzedzia/podglad-cloudflare/README.md`.

### Strona główna v4

`docs/koncepcja/design/v4/index.html` to propozycja nowego wyglądu strony głównej. Składa ją `gen_v4.py`, nie edytuj jej ręcznie.

| Plik | Co zawiera |
|---|---|
| `v4/strona.html` | szkielet dokumentu: `<head>`, kolejność sekcji, miejsce na skrypty |
| `v4/sekcje/*.html` | po jednym pliku na sekcję strony |
| `v4/styl/*.css` | style, łączone w kolejności nazw plików; kolory i kroje tylko w `00-tokeny.css` |
| `docs/koncepcja/design/v4/fonty/` | kroje pisma (`.woff2`) i ich licencje |

Dyrektywy w szablonach (wartości pochodzą z `makieta-v3.html`, chyba że napisano inaczej):

| Dyrektywa | Co wstawia |
|---|---|
| `{{sekcja:X}}`, `{{styl}}` | plik `v4/sekcje/X.html`; wszystkie pliki `v4/styl/*.css` |
| `{{meta}}` | tytuł, znaczniki meta, canonical i ikony z `<head>` (bez `theme-color`, które v4 ma własne) |
| `{{jsonld}}`, `{{skrypty}}` | dane strukturalne; wszystkie skrypty strony |
| `{{id:X}}` | element o `id="X"` z zawartością |
| `{{klasa:X}}` | pierwszy element z klasą X w `main` albo `footer`; „e-mail” i kod pocztowy nie dzielą się w nim na łączniku |
| `{{blok:X}}` | zawartość bloku `gen:X` |
| `{{gen:X}}`, `{{cena:X}}` | element `data-gen="X"`; to samo z kwotą w `<b>` |
| `{{kwota:X}}` | składka roczna dla rodzaju działalności X, z taryfy (do 5 osób, najniższa suma) |
| `{{suma:bez-dzialalnosci}}` | suma gwarancyjna wariantu bez działalności, z taryfy |

Adresy względne pisz tak jak w v3 (`img/…`, `oc-beauty.html`): generator zamienia je na `../v3/…`. Dyrektywa z literówką albo z nieznaną
nazwą zatrzymuje generator. Kilka kwot, które także w v3 są wpisane ręcznie, jest w sekcjach przepisanych (lista na początku `gen_v4.py`).
Przy zmianie popraw v3 i sekcję, a różnicę wykryje `kontrola/check_v4.py`.

Szkic bez zmiany `index.html`: `gen_v4.py --wyjscie KATALOG/v4/index.html`. Obok `v4/` ma leżeć `v3`, a w `v4/` katalog `fonty`
(mogą być dowiązania), bo strona korzysta z `../v3/…` i `fonty/…`. Taki plik sprawdzisz przez `check_v4.py --plik PLIK`.

Poprawki z raportów 15 i 16 we wspólnych wzorcach i generatorach (17.11.2026): `gen_wspolne.py` – progi belka/szuflada w em
(`75em`, JS `matchMedia('(min-width:75em)')`), hover „Wszystkie ubezpieczenia” i przycisku z `data-biezacy`, `PRODUKTY` przez
`typografia.py` z `translate="no"`, NNW „za osobę” (Z40), pasek akcji chowany też nad `form#calc`, `.zsearch`, `#spec-form` (Z22),
szuflada < 768 px na cały ekran z etykietą „Zamknij” (Z41), a w bloku `gen:wspolne-css` wzorce bazowego CSS stron (rozdz. 3.2: safe-area,
`touch-action`, podświetlenie tapnięcia, `overscroll-behavior`, hover linków, `.btn-ghost-dark`, kreski na `transform`, rama hero bez
`clip-path`, długie listy bez animacji `block-size`, `.brand`, hero przy 200%; Z5, Z15, Z16, Z18, Z27) – blok stoi na końcu `<head>`, więc
nadpisuje ręczne kopie bazowego CSS. `slownik/gen_terminy.py` – pojęcie zostaje linkiem (`aria-haspopup="dialog"`, bez `role="button"`),
`overscroll-behavior:contain` w bazie dymku, położenie liczone po odczytach. `slownik/gen_strona.py` – karta końcowa `end-card dark` (Z28),
fraza i kategoria w adresie (`?q=&kategoria=`), `overflow-wrap:anywhere` w liczniku i stanie pustym, `content-visibility` liter, cele
dotyku 44 px (Z4), placeholder z „…”, teksty bez pierwszej osoby; `slownik.json` – „w 4 krokach”, „3 warianty”, „którym Aura Expert
przekazuje dane”. `gen_strefa_zabiegi.py` – `.zab-grp{content-visibility:auto}` w `dam-prace.html`. `opieka-medyczna/` – stan wysyłania
i błąd sieci (`?symulacja=blad-wysylki`), `beforeunload`, `#form-pick` stale w DOM, kwoty przez `Intl.NumberFormat`, stan w adresie
(`?zespol=&zakres=&porownaj=&q=`), `content:"✓" / ""`, łamanie długich zapytań, `spellcheck="false"`, fokus po podpowiedzi tylko przy
myszy, specjalności małą literą, „NNW dla dzieci” (Z32), jedna akcja pod cennikiem i bez linku w otwarciu (Z34), adnotacje makiety
w regionach live z `aria-hidden`. Strony pisane ręcznie (poza generatorami): `<head>` z `theme-color` #F7F3EC (Strefa #EDE5D8),
`og:image` (`img/og-beautypolisa.jpg`, 1200×630), `twitter:card`, ikoną (`img/ikona-32.png`, `img/apple-touch-icon.png`),
`data-type="service"`, `meta page-type` / `site-kind` (Z24); logo `img/logo-beautypolisa-320.png` (Z25); preload i `bg-on` tła hero;
`--bp-container: 77.5rem`; skrypt wejść – odczyty przed zapisami; bez dryfu cyfr i paralaksy hero (Z19); stopka z twardymi spacjami
i `translate="no"`; FAQ z twardymi spacjami (tax, NNW, ERGO; JSON-LD bez nich). `strefa/strefa.css` – wzorce 3.2 i uwagi 3.3 do arkusza
(fokus w menu konta, hover, `.switch` z gałką na `transform`, szuflada menu bez przewijania strony, długie dane, `.with-prefix`).
Uruchomione wszystkie generatory w kolejności z tej sekcji; wszystkie `--check` → `OK`; kontrole porównujące brzmienie
(`check_zabiegi_1do1.py`, `oc/cmp_klauzula.py`, `oc/t_func.js`, `oc/test_zab.js`, `dam-prace/cmp_data.py`) traktują twardą spację jak spację.

Strony publiczne po raportach 15 i 16 (17.11.2026, krok „strony publiczne”): `gen_wspolne.py` (blok `gen:wspolne-css`) – pierwszy ekran
podstron `.page-hero` (Z1, Z2, Z3, Z7, Z29: od 48em hero = 1 ekran, panel pośrodku ≥ 24 px nad dolną krawędzią okna; od 64em panel w dwóch
kolumnach `.hero-copy` / `.hero-aside` z liczbami; na telefonie ciaśniejszy panel i okruszki „‹ rodzic”), skala nagłówków (Z37: H2 =
`--text-h2`, H3 = `--text-h3` poza kafelkiem produktu, H4 = `--text-serif-md`; tokeny H1 36–80 px i H2 34–54 px w `tokens-v3.css` i kopiach
`:root`), tafle do obu linii kontenera (Z12), blok sekcji zamykającej `.zamkniecie-blok` (Z8). `opieka-medyczna/template.html` i
`slownik/gen_strona.py` – ta sama struktura hero; opieka: sekcja zamykająca, „Ważne warunki” (Z36). `gen_oc_beauty.py` – opis strony
„Oblicz składkę.” (Z33). `gen_kalkulator_dane.py` – asercja opisu ochrony prawnej z `np.&nbsp;w`. Strony pisane ręcznie: treść `<main>`
przez `typografia.html()` (bez bloków `gen:`/`GEN:`); strona główna – przeliczenie kalkulatorów i formularza na `pageshow`, odpowiedzi
kalkulatorów i zakładka w adresie, komunikat braku przy polu, stan wysyłania i błąd sieci formularza (`?symulacja=blad-wysylki`),
`beforeunload`, jeden formater kwot, pasek szkody i pytania w jednej sekcji, „Na otwarcie” jako osobna sekcja, Z11, Z14, Z16, Z20, Z21;
OC i Tax – droga do polisy w 3 krokach jak na stronie głównej (Z30); OC – fraza wyszukiwania w adresie (`?q=`); ERGO – nazwa jak w menu (Z32),
dwie akcje w hero (Z6), podział sekcji „Dla salonu” (Z9); karta opieki medycznej w „Inne ubezpieczenia” (Z35). Nowe kontrole:
`kontrola/strony/t_glowna_stan.js` (pageshow, adres, braki przy polu, wysyłka) i `kontrola/strony/t_axe_strony.js` (9 stron: axe 320/1280,
przewijanie w poziomie 320–1440, Z1, Z2, Z3, Z29, Z37). Poprawione kontrole: `oc/t_kalkulator.js` (nazwa taryfy z twardymi spacjami),
`oc/test_zab.js` i `oc/calc_search_check.js` (nowe brzmienia: „Zabiegu „…” nie ma…”, „Pokaż treść klauzuli”).

Strefa Klienta po raporcie 16 (17.11.2026, rozdz. 3.3 – `strefa/logowanie.html`, `panel.html`, `dam-prace.html`, `szkolenia.html`;
zmiany ręczne poza blokami `gen:`): nowy wspólny skrypt `strefa/strefa.js` (`window.bpStrefa`, ładowany przed skryptem strony na
czterech stronach) – błąd przy polu (`setErr`: `.field-error`, `aria-invalid`, `aria-describedby`; Enter w polu z fokusem – ogłoszenie
w `role="alert"`), jedno ogłoszenie w regionie sr-only, blokada po akcji przez `aria-disabled` zamiast `disabled` (fokus zostaje),
potwierdzenie akcji nieodwracalnych w `details.mini` (opis skutku, przycisk wykonania, „Anuluj”, Esc oddaje fokus; działa bez JS),
„Cofnij” przez 10 s dla akcji odwracalnych (czas stoi przy fokusie i kursorze), ostrzeżenie przed utratą danych
(`form[data-niezapisane]`, `beforeunload`, potwierdzenie przy „Anuluj” i zmianie ekranu), formaty `Intl` (kwoty, daty, godziny)
i stała `NB`. Na stronach: licznik ponownej wysyłki kodu `role="timer"` z `aria-live="off"` (ogłoszenie startu i końca), komunikaty
z następnym krokiem, „6 cyfr”, „Zaloguj się” / „Potwierdź kod”, strona czynna i druga osoba („Masz konto?”, „Twoje ogłoszenie”,
„Przejrzyj listę”), placeholdery z „…”, `spellcheck="false"` i `autocomplete="off"`; panel – kotwice `#p-szkody` / `#p-archiwum`
otwierają właściwą zakładkę, adres po kliknięciu zakładki, „Pobieranie…” bez kasowania kontekstu sr-only, „Zarządzaj zespołem”;
„Dam pracę” i szkolenia – filtry w adresie (zapis i odczyt, inne parametry zostają), błędy widełek płacy i liczby miejsc przy polach
(3 komunikaty), „Zgłoś nadużycie” z tekstem błędu, kod pocztowy z klawiatury numerycznej (5 cyfr bez myślnika → 00-000), `fieldset` „Adresaci”, h2 po h1,
„Zapisz wybór zabiegów”, łamanie długich tytułów od użytkownika. Kontrola: `kontrola/strefa/potwierdzenia.js`; `zakladki.js` bez zmian
(560 asercji `OK`). Podgląd: `narzedzia/podglad-cloudflare/build.py` kopiuje `strefa/strefa.js` (od integracji 17.11.2026).

Integracja 17.11.2026 („dokończ” – po równoległych zmianach generatorów, stron publicznych i Strefy): wszystkie generatory uruchomione
w kolejności z tej sekcji – żaden plik się nie zmienił; wszystkie `--check` → `OK`. Poprawione rozjazdy między krokami:
`gen_strefa_zabiegi.py` – „i&nbsp;N innych” na kartach ogłoszeń przez `typografia.esc()` (tak samo `moreLabel()` w skrypcie
`dam-prace.html` – stała `NBSP`); twarde spacje w szufladzie `grupowe-ergo.html` („Dla Ciebie i&nbsp;rodziny”) i w opisie linku
zewnętrznego `nnw-dzieci.html`; paczka podglądu – `strefa/strefa.js` w `build.py`, typ `image/jpeg` w `gen_assets.py` i reguła
`Data` dla `*.jpg` w `wrangler.jsonc` (obraz udostępniania z Z24; bez nich `gen_assets.py` kończył się błędem `KeyError: '.jpg'`).
Po zmianach: `gen_strefa_zabiegi.py` (zapis), wszystkie `--check` → `OK`, pełny zestaw kontroli z rozdz. „Kontrole” – bez błędów.

Weryfikacja, runda 1 (17.11.2026, „dokończ”): `typografia.py` – „nr” także przed symbolem z wielkiej litery („nr&nbsp;WA50/003353/24/A”;
też w wersji JS `bpTypografia`), „dniach” i „miesiącach” po liczbie; `oc_taryfa.py` – podpis tabeli taryfy przez `ty.html()`
(„ERGO&nbsp;Hestią&nbsp;–”); `gen_kalkulator_dane.py` – zdanie „Te zabiegi wymagają ankiety ERGO&nbsp;Hestii” przez `ty.html()`, przykłady
na kaflach „Dla kogo” rozdzielane średnikiem; `slownik/gen_strona.py` – cała treść `<main>` przez `typografia.html()`, litery indeksu A–Z
bez haseł w kolorze taupe (kontrast ≥ 4,5:1, dawniej 2,21:1) z przerywanym obrysem; nowy `utrata-dochodu/gen_faq.py` (FAQ utraty
dochodu z typografią i brzmieniem z raportu 16); `kontrola/check_oc_spojnosc.py` – kontrola reguły D45 uogólniona (`sprawdz_d45()`:
każda para rodzaju z listy nr 1 i z listy nr 2 w dowolnej kolejności, spójniki „z”, „razem z”, „i”, „oraz”, „+”; 4 zwroty sprzed D45;
także dokumenty 00–14, `13-przeniesienie-formularzy/*`, `do-crm/*` z pominięciem zdań o CRM i odstępstwie) – wykrywa mutacje M1–M10
z weryfikacji i dawny podpis z 06; `kontrola/oc/t_przewodnik.js` – ogłoszenie kroku przy szybkiej zmianie wyniku zaraz po zmianie
kroku, kafle przełącznika ≥ 104 px poniżej 480 px; `kontrola/strefa/potwierdzenia.js` – `.table-wrap` bez przewijania w poziomie
i axe we wszystkich zakładkach ekranów przy 320 i 1280 px, położenie „Cofnij” w oknie (szkolenia `#zapisano`, 4 rozmiary okna),
`aria-describedby` przycisku ponownej wysyłki kodu, „Zapisz szkic” po edycji. Strefa (ręcznie, poza blokami `gen:`): `strefa.css` – znaczki
statusu łamią się w tabelach `.stack`, poniżej 420 px etykieta nad wartością, obrys fokusu pól daty przy `:focus-within`; `.table-wrap`
wszystkich tabel jako region z fokusem (`tabindex="0"`, `role="region"`, `aria-label`), a `strefa.js` zdejmuje `tabindex`, gdy tabela się
mieści (ResizeObserver); „Cofnij” – fokus bez przewijania, położenie po wpisaniu statusu; `details.mini` – akapit skutku w `aria-describedby`
przycisku wykonania, „Anuluj” we wszystkich potwierdzeniach; `#sa-nip` bez `inputmode="numeric"` (NIP-y po wierszu, przecinku albo średniku);
licznik kodu bez `aria-describedby` po odliczaniu; twarde spacje w tekstach składanych w JS. Uruchomione wszystkie generatory w kolejności
z tej sekcji; wszystkie `--check` → `OK`; pełny zestaw kontroli z rozdz. „Kontrole” i testy SQL (`narzedzia/sql-testy/uruchom.sh`) – bez błędów.

Weryfikacja, runda 2 (17.11.2026, „dokończ”): `typografia.py` – twarda spacja po wyrazie jednoliterowym także wtedy, gdy zaraz po nim zaczyna
się znacznik elementu liniowego („w&nbsp;<a href=…>”, „razem z&nbsp;<a class="bp-termin">”; przykłady w autoteście), treść `<main>` stron
Tax i NNW przepuszczona ponownie; `gen_wspolne.py` (blok `gen:wspolne-css` / `gen:wspolne-js`) – **Z10** rytm sekcji 1 albo 2 ekrany od
64em × 37.5em (skrypt mierzy treść przy przyciętym `padding-block`, ustawia `data-ekrany`; poza hero i sekcjami K6), **Z8** sekcja zamykająca
`#zamkniecie` osobno od pytań (podstrony; opieka przez `template.html`), **Z37** H1 podstron tokenem `--text-h1-podstrona` (bez lokalnych
rozmiarów w CSS stron i w `opieka-medyczna/common.css`), **Z38** jedna karta pełna i jedna notka (tokeny `--bp-karta-*`, `--bp-notka-*`),
**Z39** jeden chip (`.zjump a`, `.sl-az a`, `.spec-quick button`), jeden link-akcja (`.link-lux` bez wersalików i kreski) i tokeny
podkreślenia linków `--bp-link-podkreslenie` / `-ciemne` (także w `tokens-v3.css` i DESIGN.md); `opieka-medyczna/template.html` – akcje
kontaktu „Zapytaj doradcę” z tematem w sr-only (Z33), twarde spacje w tekstach składanych w JS (wyszukiwarka specjalizacji, błędy pól,
komunikaty wysyłki), bez `--drift` (`common.css`); `slownik.json` – „6-⁠cyfrowy kod”, nazwy haseł „(OC dla branży beauty)”, forma neutralna
(„samodzielnie”, „z własnych środków”); `kontrola/check_oc_spojnosc.py` – formy eliptyczne reguły D45 („gabinet kosmetyczny
z kosmetologicznym”, „salon masażu i tatuażu”), zdanie z rozstrzygnięciem („rozstrzygnięte”, „(a) nie”) nie jest opisem CRM bez „D45” albo
„dziś”, test mutacyjny `MUTACJE_D45` (m.in. dawne zdanie z 03, pkt 3). Strony ręczne: ERGO w 7 sekcjach produktowych (Z9), kalkulator OC od
1200 px ciaśniej (Z9), komunikat profilu „Dla kogo” z numerem kroku, kwota w przełączniku OC / Tax < 480 px `1.05rem`, „Wyślij zapytanie”,
twarde spacje w wyszukiwarce zabiegów (strona główna) i filtrze list (OC), bez `--drift`. Strefa (ręcznie): `strefa.js` – po akcji
odwracalnej w oknie jest komunikat statusu i cały pasek „Cofnij” (`dolPaska()`), potwierdzenie w komórce akcji tabeli jako panel pod
wierszem (`tr.mini-pod`, tabela nie rośnie w poziomie); `strefa.css` – „Osoby i zaproszenia” w układzie `.stack` według szerokości
obszaru (`.table-wrap.cq`, `@container tabela`); `panel.html` – przy wejściu z `#p-szkody` / `#p-archiwum` rząd zakładek pod paskiem;
`logowanie.html` – fokus zostaje na „Wyślij kod ponownie” (SMS), jedno ogłoszenie; `szkolenia.html` – „Anuluj” i `aria-describedby`
w potwierdzeniach zwrotu, nazwa „Cofnij: rezygnacja z zapisu na „…””; `dam-prace.html` – stany puste filtrów przez `bpTypografia`.
Kontrole: `strony/t_axe_strony.js` (Z8–Z10 przy 1440×900 i 1280×900, H1 podstron), `strefa/potwierdzenia.js` (status i „Cofnij” w oknie –
dam-prace i szkolenia przy 320/390/768/1280 px, świeże wejście `#p-szkody` / `#p-archiwum` przy 5 szerokościach, SMS – jedno
ogłoszenie, „Anuluj” i opis skutku we wszystkich potwierdzeniach akcji nieodwracalnych). Odłożone: Z13 i Z17 (zdjęcia, tekstury – po K2,
rozdz. 7 pkt 7 raportu 15), Z26 (notki makiety – przed publikacją, rozdz. 7 pkt 9) oraz Z23 poza „Na otwarciem” – to **odstępstwo od
kolejności z rozdz. 7** (pkt 5 wymienia Z23 razem z Z8–Z10, wdrożonymi) z powodu technicznego, opisanego niżej (runda 3).

Weryfikacja, runda 3 (17.11.2026, „dokończ”): **Z9** – kalkulator od 1200 px: rodzaje działalności w trzech kolumnach
`minmax(min-content,1fr)` z mniejszym paddingiem, odstępem i ikoną kafla (dawniej „Gabinet kosmetologiczny” przelewał się o 26–31 px,
znacznik pola wychodził na złotą ramę kroku), legendy z dopiskiem w jednym wierszu, mniejsze odstępy kroków i formularza – sekcja
≤ 2 ekrany także przy 1366×768 (było 2,68) i 1536×864 (2,42); „Inne ubezpieczenia” od 64em w trzech kolumnach (`gen:wspolne-css`);
mniejsze odstępy kart – UD `#zawody` i `#jak-kupic`, ERGO warianty i MediOpieka (Global Doctors w szerszej kolumnie, moduły w dwóch
kolumnach), opieka `#dla-kogo` (`opieka-medyczna/template.html`); treść i kolejność bez zmian. **Z10** (`gen:wspolne-css` / `-js`): sekcja
wyższa niż 2,02 ekranu dostaje `data-ekrany="n"` – przycięty `padding-block` i naturalna wysokość (dawniej wracała do pełnego
`clamp(72px,11vw,168px)`, 150 px przy 1366 px); `data-ciasno` 16 px (dawniej 24 px; OC `#jak-kupic` i strona główna `#jak-to-dziala`
mieszczą się teraz w 1 ekranie); treść sekcji 2-ekranowej od góry (`justify-content:flex-start` – kotwica z menu trafia na H2, dawniej
H2 lądował 440–568 px od góry okna 1440×900), 1-ekranowej – pośrodku; odstęp pod nagłówkiem sekcji liczony od wysokości okna
(`clamp(32px,6svh,64px)`); pierwszy blok sekcji zamykającej bez górnego marginesu; cyfra rozdziału `.chapter-no` nie wychodzi ponad
górną krawędź sekcji (`top:max(-.5em,-padding)` – dawniej 34–74 px na sąsiednią, także ciemną scenę). **Z8–Z10 są spełnione przy
oknach 1280×900, 1366×768, 1440×900 i 1536×864** (każda sekcja poza hero i K6: 1 albo 2 ekrany). **Wdrożenie częściowe:** przy 1280×720
i 1024×768 część sekcji ma więcej niż 2 ekrany (`"n"`: strona główna – kalkulator; UD `#zawody`, `#jak-kupic`, `#zamkniecie`; NNW
`#dlaczego`; ERGO warianty, pakiety, MediOpieka, `#zamkniecie`; opieka `#dla-kogo`, `#ceny`) – zostają w rytmie odstępów, ale bez
dzielenia treści; na tabletach (820 i 768 px, poniżej 64em) Z10 nie działa wcale (naturalna wysokość), bo w jednej kolumnie większość
sekcji (pomiar weryfikacji, runda 3: 88 ze 100 przy 820 i 768 px) ma między 1 a 2 albo ponad 2 ekrany, a dopasowanie wymagałoby dzielenia sekcji tylko dla tabletów.
**Z23** – reszta odłożona (odstępstwo od rozdz. 7, pkt 5): sceny marmuru i jedwabiu mają jedną przyklejoną warstwę tekstury
(`.scene.bg-on::before`, `position:sticky`, 100lvh) na całą scenę; po rozbiciu na `main > section` każda sekcja potrzebuje własnej
warstwy, a na granicy dwóch sekcji spotkałyby się dwie warstwy zaczepione w innych miejscach – widoczny szew. Bez szwu tylko
`background-attachment:fixed` (ignorowane w iOS Safari, odmalowuje cały ekran przy przewijaniu) albo przesunięcie `background-position`
o położenie sekcji liczone skryptem przy każdej zmianie wysokości (Z10) – do zrobienia razem z teksturami Z17 po K2. **Z39** – odnośniki
„także na liście nr …” (`a.z-inna`, 40 na OC) granatowe z podkreśleniem `--bp-link-podkreslenie` (dawniej taupe); **Z38** – notka
`.sl-stopka-uwaga` słownika jak notka Z38 (`--bp-notka-tlo`, dawniej ivory). `typografia.py` – reguła 4 na granicy elementu liniowego
(„</strong>&nbsp;– …”, „tekst&nbsp;<em>– …</em>”; przykłady w autoteście); treść `<body>` stron pisanych ręcznie (strona główna, Tax,
UD, NNW, ERGO, OC poza blokami, `design-preview.html`, Strefa: panel, „Dam pracę”, szkolenia) przepuszczona przez `typografia.html()`
(np. „created by Aura&nbsp;Expert”, „nr&nbsp;FV/2026/10/042”); nowa kontrola `kontrola/strony/typografia_stron.py` – 13 stron są punktem
stałym `typografia.html()`. `slownik/gen_terminy.py` – „Objaśnienie ogólne&nbsp;– wiążą OWU”. Teksty składane w JS: nazwy zabiegów
w wynikach i chipach wyszukiwarki strony głównej przez `tw()` (dane `#zabiegi-data` bez zmian, 1:1), „Znaleziono 3&nbsp;pozycje” (OC),
„zespół: 3–10&nbsp;osób”, „Wstępnie wybrano&nbsp;–” (opieka). `kontrola/check_oc_spojnosc.py` – kontrola D45: pełna odmiana rodzajów
(dopełniacz, narzędnik, liczba mnoga, „kosmetologia”), łączniki „wraz z”, „łącznie z”, „ze”, przecinek, ukośnik, wskazanie taryfy bez
cudzysłowu („taryfa kosmetologiczna”) i stawką (650 / 790 / 950 zł), encje HTML i cudzysłowy ASCII, kropki skrótów („np.”) nie kończą
zdania, wyjątek CRM tylko dla zdań opisujących stan CRM („w CRM”, „do czasu zmiany”, „odstęp…”, „dziś”, „sprzed”, D45) – „jak w CRM”
nie zwalnia; komentarze w źródle stron nie są tekstem publikowanym; 30 przypadków `MUTACJE_D45`; enum `Profession` obejmuje 8 slugów
`/dla-kogo/*` (z testem mutacyjnym), pytanie 4 quizu w 06 i stopki 8 stron – 8 profili. Strefa: `strefa.js` – `pokazZakladki()`
(wspólne dla `panel.html` i `szkolenia.html`: świeże wejście `#p-nad`, `#p-rez`, `#p-zak`, `#p-zam`, `#p-zespol` – rząd zakładek pod
paskiem, a przy ukrytym module informacja D44 nad kartą), potwierdzenie w komórce przewijanej tabeli przy prawej krawędzi widocznej
części obszaru (`--mini-r`, `--mini-w`, także przy przewijaniu obszaru); `strefa.css` – znaczek statusu w wierszu listy łamie się;
`szkolenia.html` – „Cofnij: rezygnacja z listy rezerwowej szkolenia „…”” (`data-cofnij`). Treść: utrata dochodu „Stylista” – „zwykle
bez pomocy” (forma neutralna; zasada w DESIGN.md, „Teksty: forma „Ty””); 8 profili w 05 (fraza „oc masażysty”, lista 53 fraz), 06
(persony, zdjęcia 8 zawodów), 11 („Dam pracę” – jawna lista 6 zawodów, recepcja i „inny”), 15 (przykład K10); D45 przy „jak w CRM”
w 00, 02 i 03. Kontrole: `oc/t_przewodnik.js` (kafle kalkulatora bez przelewania przy 1200–1920 px), `oc/test_zab.js` (nazwy zabiegów w podpowiedziach mają teraz twarde spacje – porównanie po zamianie twardej spacji na zwykłą), `strony/t_axe_strony.js`
(Z8–Z10 przy 6 oknach, padding „n”, H2 sekcji 2-ekranowych u góry, cyfra rozdziału w sekcji), `strefa/potwierdzenia.js` (runda 3:
świeże wejście `szkolenia.html#p-*`, znaczek w `#p-zam`, „Cofnij” listy rezerwowej, potwierdzenie w widocznej części tabeli, R2-18,
R2-20), `strony/typografia_stron.py` (nowa). Uruchomione wszystkie generatory w kolejności z tej sekcji; wszystkie `--check` → `OK`;
pełny zestaw kontroli i testy SQL – bez błędów.

### `--check`

Każdy generator przyjmuje `--check`: buduje wynik w pamięci, porównuje z plikiem i **niczego nie zapisuje**. Kod wyjścia 0 –
pliki aktualne (komunikat `OK`, „Bez zmian”, „slownik.html aktualny”), 1 – różnica („RÓŻNICA – uruchom bez --check”;
`gen_oc_beauty.py` wypisuje też do 40 linii różnicy). Asercje generatora (np. liczba pozycji listy, klauzula słowo w słowo,
zakazane frazy) działają także w trybie `--check`. Wszystkie naraz:

```bash
for g in gen_kalkulator_dane gen_oc_beauty gen_strefa_zabiegi gen_zabiegi_sql gen_wspolne opieka-medyczna/build slownik/gen_strona utrata-dochodu/gen_faq slownik/gen_terminy gen_v4; do
  python3 -I narzedzia/makiety/$g.py --check || echo "!! $g"
done
python3 -I narzedzia/makiety/gen_klauzula.py docs/koncepcja/snippets/klauzula-ochrona-prawna.json docs/koncepcja/design/v3/strefa/panel.html --check
python3 -I narzedzia/makiety/check_zabiegi_1do1.py
python3 -I narzedzia/makiety/kontrola/check_v4.py
```

`gen_v4.py --check` porównuje z bieżącą `makieta-v3.html`, więc po zmianie v3 zgłosi różnicę, dopóki nie uruchomisz `gen_v4.py`.

Stan po kroku 3 (15.11.2026): wszystkie `OK`. `gen_kalkulator_dane.py` wypisuje dodatkowo „uwaga: kalkulator OC w starym układzie” –
bloki pól kalkulatora powstaną po wstawieniu znaczników w kroku 4. Uruchomienie `gen_oc_beauty.py` przeniosło do `oc-beauty.html` opis
`Organization` z `snippets/schema-home.json` („NNW dzieci”; pozostałe strony mają w swoim JSON-LD „NNW dla dzieci”) – zmiana spoza OC,
przewidziana w planie (6.2).

Stan po krokach 4–6 (15.11.2026, po zmianach makiet, `snippets/` i dokumentów): wszystkie generatory uruchomione w kolejności z tej
sekcji – żaden plik się nie zmienił; wszystkie `--check` → `OK`; `gen_kalkulator_dane.py` buduje bloki pól kalkulatora (komunikatu
o starym układzie już nie ma); `check_zabiegi_1do1.py`, `check_zabiegi_pdf.py --wymagaj-crm`, `check_zgodnosc_crm.py`,
`kontrola/check_oc_spojnosc.py` i `kontrola/oc/oc-skladka.test.js` – `OK`.

Stan po weryfikacji, runda 1 (15.11.2026): zmiany w generatorach – `gen_kalkulator_dane.py` sprawdza też przykłady zabiegów na kaflach
„Dla kogo” (tylko dosłowne nazwy pozycji z list nr 1 i 2, przy podologu zdanie Q1 – od 19.12.2026: nazwy z listy rodzaju kafelka, podolog – lista nr 3) i odnośnik kafla do `#kalk-rodzaje`;
`gen_oc_beauty.py` uzgadnia słowo „pozycja” z liczbą w `data-gen="pozycje-<lista>"` (hero: „49 + 63 pozycje” dla czytnika ekranu);
`oc_frazy.py` – fraza „grupa {N}” (pole szablonu z numerem dawnej grupy). Po zmianach `faq-oc-beauty.json` i `schema-home.json`
uruchomiony `gen_oc_beauty.py`; pozostałe generatory bez zmian w plikach; wszystkie `--check` → `OK`.

Stan po weryfikacji, runda 2 (15.11.2026): `gen_kalkulator_dane.py` – blok `gen:taryfa-data` bez `teksty_crm` i pól `*zrodlo`
(asercja: w bloku nie ma `crmaura`, `.svelte`, `program.ts`, `{termin}`, końcówki zdania CRM); `gen_oc_beauty.py` – spacje twarde
w „Pobierz listę nr 1 (PDF, Aneks nr 5)” i „Brzmienie Aneksu nr 5”; `snippets/oc-skladka.js` – opis portalu „+25% (6–⁠8 osób)”
z łącznikiem słowa U+2060 po półpauzie (fixture: pole `opis` przy 6–8 osobach) i komentarz o kolejności sprawdzeń (CRM `wycenaNowej`
najpierw sprawdza sumę – uwaga K9); fixture D4: `oczekiwane.przycisk_portalu` („Wykonuję…” bez pozycji a–h – przycisk nieaktywny,
fokus na pozycji a); `check_oc_spojnosc.py` – tekst publikowany ze zdaniem „zabieg nie zmienia składki” musi mieć zdanie CRM (K12; od D50, 22.12.2026, takie zdanie bez warunku jest błędem).
Zdanie o marce w JSON-LD: „wskazuje go: NNW dla dzieci” w `schema-home.json`, `llms.txt`, na 5 stronach pisanych ręcznie
(`makieta-v3`, `tax-protect`, `utrata-dochodu`, `nnw-dzieci`, `grupowe-ergo`) i w 00 (D40), 02, 04; `oc-beauty.html`, `opieka-medyczna.html`
i `slownik.html` – przez generatory. Po zmianach uruchomione wszystkie generatory w kolejności z tej sekcji; wszystkie `--check` → `OK`.

Integracja 15.11.2026 (opieka medyczna i słownik na nowych stronach): opieka medyczna w `PRODUKTY` z plikiem `opieka-medyczna.html`
i na liście `STRONY` `gen_wspolne.py`; `opieka-medyczna.html` i `strefa/szkolenia.html` na liście `STRONY` `slownik/gen_terminy.py`
(oznaczenia; na opiece bez elementów `data-przyklad="tak"`); `opieka-medyczna/build.py` – bloki wspólne po `nbsp()`, stopka z
`nnw-dzieci.html`, oznaczenia z `gen_terminy.py`; kafelek opieki w `makieta-v3.html` → `opieka-medyczna.html` („Cenę przygotuje doradca”);
odnośnik „Opieka medyczna” w stopkach wszystkich stron → `opieka-medyczna.html` (w `strefa/` – `../opieka-medyczna.html`). Po zmianach
uruchomione wszystkie generatory w kolejności z tej sekcji; wszystkie `--check` → `OK`; `check_zabiegi_1do1.py`, `kontrola/check_oc_spojnosc.py`,
`kontrola/slownik/e_static.py`, `slownik/test_slownik.js` (oba tryby), `slownik/test_poprawki.js wszystko`, `oc/t_kalkulator.js` – bez błędów.

Reguła kategorii D45 (16.11.2026, decyzja zleceniodawcy; 00, D45): rodzaj z listy nr 1 (kosmetyczny, fryzjerski, masaż) razem
z rodzajem z listy nr 2 (kosmetologiczny, tatuaż) – pełna taryfa; podologia zawsze pełna. Grupy rodzajów – `taryfa-oc-beauty.json`
(`regula_kategorii`), reguła – `oc-skladka.js` (`kategoria(rodzaje, T)`) i `oc_taryfa.py` (opis słowami w tabeli „Pełna taryfa OC”,
regułach pod listami i FAQ). Od 22.12.2026 taryfa zależy też od wybranych zabiegów: `kategoria(rodzaje, T, zabiegi)` (00, D50 – niżej). Odstępstwo od CRM (`kategoriaZRodzajow`) w 9 połączeniach: fixture – przypadki A7, A11, B17 i 9 kombinacji
z polem `odstepstwo_D45` (kwota portalu, kwota i opis CRM); `check_zgodnosc_crm.py` przyjmuje różnicę tylko tam; `oc-skladka.test.js`
– 64 kombinacje według reguły zapisanej w teście; `t_kalkulator.js` – kwota portalu zamiast CRM w A7, A11, B17 i profile „Kosmetolog”
+ „Stylistka paznokci” → pełna taryfa; `check_oc_spojnosc.py` – D45 w 00, brak opisów reguły sprzed D45 w tekstach publikowanych.
Zmiana dla CRM: `docs/koncepcja/do-crm/2026-11-16-D45-kategoria-taryfy-oc.md` (14 §4.7, P1-11) – po wdrożeniu w CRM usuń
`odstepstwo_D45` z fixture i wyjątek D45 z `check_zgodnosc_crm.py`. Uruchomione: `gen_kalkulator_dane.py`, `gen_oc_beauty.py`,
`slownik/gen_strona.py` (zmienione pliki: `makieta-v3.html`, `oc-beauty.html`, `schema-faq-oc-beauty.json`, `slownik.html`); pozostałe
generatory bez zmian w plikach; wszystkie `--check` → `OK`.

Uwagi zleceniodawcy do strony głównej (16.11.2026; 00, D46): sekcje II i III i przewodnik po kalkulatorze OC – zmiany ręczne w
`makieta-v3.html` poza blokami generatorów (kontrola `kontrola/oc/t_przewodnik.js`); sekcja IV „Dla kogo” (D46 e) – profile „Trycholog”
(rodzaj „Gabinet kosmetyczny”) i „Masażysta” („Salon masażu”), ikony `lux-trycholog` i `lux-masazysta` (sprite strony, `ikony-v3-sprite.svg`,
`ikony/`, manifest, arkusz, katalog w `design-preview.html`). `gen_kalkulator_dane.py` – mapa `DLA_KOGO` z nowymi profilami; przykłady
zabiegów na kaflu dzielone według nazw pozycji z list (funkcja `rozbij_przyklady`), nie według przecinka – nazwa „Masaż manualny ciała,
w tym masaż głowy i twarzy” sama ma przecinek (od weryfikacji 17.11.2026 przykłady na kaflach rozdziela średnik, a `rozbij_przyklady` dzieli po „; ”). Stopka „Dla kogo” z dwoma nowymi odnośnikami na 6 stronach pisanych ręcznie; `opieka-medyczna/build.py`
i `slownik/gen_strona.py` przeniosły ją do `opieka-medyczna.html` i `slownik.html`; pozostałe generatory bez zmian w plikach; wszystkie
`--check` → `OK`. `check_oc_spojnosc.py` – `DLA_KOGO` z trychologiem i masażystą (`llms.txt`, tabela person w 05).

Zasada jednej listy D47 (decyzje zleceniodawcy z 18.11.2026, wdrożenie 19.12.2026; 00 D47, Q2 rozstrzygnięte, D46 e potwierdzone): jedno
brzmienie zasady – `oc_taryfa.ZASADA_JEDNEJ_LISTY` (kontrola w `oc_taryfa.kontrola()`: listy nr 1 i 2 z różnymi taryfami, razem pełna);
dane list – `taryfa-oc-beauty.json` → `regula_kategorii.listy`; czysta funkcja – `OcSkladka.listyWymagane` i `OcSkladka.podpowiedzList`
(`snippets/oc-skladka.js`, w makiecie przez `gen:oc-skladka`). Treści: `gen_kalkulator_dane.py` – `p#rodzaje-zasada` w bloku
`gen:kalk-rodzaje` (opis grupy; ręcznie `aria-describedby="rodzaje-zasada"` na `fieldset#kalk-rodzaje` – asercja) i blok
`gen:faq-zasada-listy` w FAQ „Jak sprawdzić, czy mój zabieg jest na liście programu?”; `gen_oc_beauty.py` – zasady pod listami
(`GEN:zabiegi-reguly`) i FAQ (`{zasada_jednej_listy}` w `faq-oc-beauty.json` → FAQPage i `schema-faq-oc-beauty.json`); `slownik.json` –
hasło „Rodzaj działalności” (definicja z zasadą, przykład trychologa); `llms.txt` – listy zabiegów i kalkulator; lead „Dla kogo” (ręcznie; brzmienie do 21.12.2026, od D50 „Jeśli choć jeden Twój zabieg jest
tylko na innej liście, obowiązuje taryfa pełna.”):
„Rodzaj z drugiej listy zabiegów zaznacz tylko wtedy, gdy część Twoich zabiegów jest wyłącznie na tej liście – wtedy obowiązuje taryfa
pełna.” Kalkulator (ręcznie w `makieta-v3.html`, poza blokami): `p#zab-podpowiedz` pod chipami „Wybrane zabiegi” (`aria-live="polite"`,
`aria-atomic="true"`; funkcja `podpowiedz()` wołana z `licz()`, po wyborze i usunięciu chipa; wpis tylko przy zmianie treści; pusty –
`:empty` ukryty wizualnie i wyjęty z siatki), CSS `.rodzaje-zasada` i `.zab-podpowiedz` (notka Z38); od 1200 px ciaśniejsze pola kalkulatora
(odstęp w polu 8 px, kafle rodzajów i liczby osób 48 px, kafle sum i opcje zakresu z paddingiem 8 / 10 px, pole kroku 6 / 8 px, odstęp
w wyszukiwarce 6 px) – formularz kalkulatora przy 1366×768 ma 1124 px (przed D47 1131 px), sekcja `#kalkulator` nadal 2 ekrany (Z10;
bez tej zmiany zasada wypychała ją do 2,13 ekranu). **Zmiana celowa w kontroli:** `oc/t_przewodnik.js` oczekuje opisu grupy rodzajów
`aria-describedby="krok-stan-1 rodzaje-zasada"` (dawniej `krok-stan-1`) – przewodnik dopisuje wiersz stanu przed opisem z HTML. Nowa kontrola
`oc/t_podpowiedz_list.js`; `oc/oc-skladka.test.js` – część D47 (przegląd 16 384 kombinacji); `check_oc_spojnosc.py` – część F (zasada
jednej listy: obecność w 8 miejscach, dosłowne brzmienie każdego fragmentu w tekstach publikowanych i dokumentach, test mutacyjny
`MUTACJE_ZASADY`, lead „Dla kogo”, D47 i Q2 w 00). Brief dla CRM: `docs/koncepcja/do-crm/2026-11-16-D45-kategoria-taryfy-oc.md`, p. 6.
Lista zabiegów podologicznych (Q1) i przewodnik Tax Protect (D46 d) – kolejne etapy (Q1 – zob. niżej, 19.12.2026). Uruchomione wszystkie generatory w kolejności z tej
sekcji; wszystkie `--check` → `OK`; pełny zestaw kontroli – bez błędów (`check_zgodnosc_crm.py` – kod 2 bez katalogu CRM, jak dotąd).

Lista nr 3 – podologia i „Mezoterapia” (19.12.2026; decyzje zleceniodawcy z 18.11.2026: Q1 – „Aneks 5 zmieniał tylko ilość zabiegów
na listach 1 i 2, zatem lista 3 nadal jest aktualna”, założenie z 15.11.2026 o wycofaniu listy było błędne; Q4 – wariant B): PDF
Załącznika nr 3 (41 pozycji, 2 strony, 15.10.2025) w `design/v3/dokumenty/oc-beauty/lista-zabiegow-nr-3-podologia.pdf` i w
`snippets/dokumenty-produktowe.json` (sha256; podgląd pakuje go sam – `podglad-cloudflare/build.py` kopiuje PDF-y, do których linkują
strony). Dane: lista `lista-3` (kotwica `#podologia`, `dawne_kotwice` `grupa-3`, nagłówek w PDF z łącznikiem „-” – w JSON półpauza,
jedyna różnica, `check_zabiegi_pdf.NAGLOWEK_PDF`) 1:1 z PDF – kolejność `listy`: 1, 2, 3, ankieta; dawne g3-* wracają przy pozycjach
o tej samej treści (dopuszczalne doprecyzowanie w nawiasie, zapis „/” i kreski; 20 – mapa w archiwum `przywrocone`, dawne slugi jako
`dawne_slugi`), nowe pozycje g3-32…g3-52, 11 dawnych pozycji o innym brzmieniu zostaje w archiwum wycofanych (`powod` z numerem
odpowiednika); `taryfa-oc-beauty.json` → `regula_kategorii.listy` – `{lista-3, numer 3, grupa zawsze_pelna}`. Q4: g2-42 `nazwa`
„Mezoterapia”, slug `mezoterapia`, `dawne_slugi` `metaterapia`, `pozycje[].nazwa_pdf` „Metaterapia” (wyjątek `WYJATKI_PDF`). Funkcja
`OcSkladka.podpowiedzList` rozszerzona: zabiegi tylko z listy nr 3 + gabinet podologiczny – wariant zgodny / obie_listy (rodzaj „z tej
listy”), zabieg z listy nr 3 i zabieg z list nr 1 i 2 – „z listy nr 3 i z jednej z list nr 1 i 2”, przy trzech listach numery zamiast
„obu list” („na listach nr 1 i 2”, „z list nr 1 i 3”). Strony: `oc-beauty.html` – sekcja listy nr 3 z pozycjami i kotwicami, liczby
„49 + 63 + 41”, filtr bez zdania o liście w dokumentach programu, szuka też po `data-nazwa-pdf`; kalkulator – lista nr 3 w wyszukiwarce
(plakietka „Lista nr 3”), bez linku „Zabiegi podologiczne – lista w dokumentach programu” i bez zdania o tym przy braku wyników,
„metaterapia” znajduje „Mezoterapia (w PDF programu: »Metaterapia«)”, kafel „Podolog” z przykładami z listy nr 3, lead „Dla kogo” –
„Rodzaj z innej listy…” (dawniej „z drugiej listy” – przy trzech listach dwuznaczne), FAQ „Jak sprawdzić…” z liczbą pozycji listy nr 3;
„Dam pracę” – sekcja listy nr 3 w oknie „Zabiegi”, ogłoszenie z g3-12 bez dopisku (id przywrócone), z g3-18 – z dopiskiem (zostaje
w archiwum); SQL `zabiegi_ids()` – 141 / 11. Kontrole: `check_zabiegi_pdf.py` (OCZEKIWANE, `PRZYWROCONE`, Q4), `check_zabiegi_1do1.py`
(lista nr 3, przypis Q4, `nazwa_pdf` w danych stron), `check_oc_spojnosc.py` (llms.txt, FAQ, słownik z listą nr 3; D43 c, Q1 i Q4 w 00),
`oc/oc-skladka.test.js` (scenariusze listy nr 3; przegląd 32 768 kombinacji – także zabieg z listy nr 3), `oc/t_podpowiedz_list.js`
(scenariusz „Pedicure podologiczny…”), `oc/t_func.js`, `oc/test_zab.js`, `oc/calc_search_check.js`, `dam-prace/*` (`expect.py` liczy też
`nazwa_pdf`; zapytania „metaterapia”, „podolog”). SQL (`narzedzia/sql-testy`): wzorzec `zabiegi` – nowe liczby w dawnych asercjach Z0/Z4;
`testy/kontrola-funkcji.sql` – `string_agg … order by proname` (kolejność bez `ORDER BY` zależała od położenia wierszy `pg_proc`
i zmieniła się przy dłuższej treści `zabiegi_ids()`), wzorzec `platnosci-redteam` – ta sama lista funkcji, posortowana.

Przewodnik w kalkulatorze Tax Protect (19.12.2026; decyzja zleceniodawcy z 18.11.2026 – D46 d, wariant A: ten sam przewodnik co w OC).
`makieta-v3.html` (ręcznie, poza blokami generowanymi): wspólna funkcja `przewodnikKrokow(cfg)` na początku skryptu kalkulatorów – kroki
(numer, wiersz stanu jako opis grupy, `aria-current="step"`), wskazówka pod polem wyniku i na pasku ceny, puls, komunikat braku przy polu,
ogłoszenia `role="status"`; kalkulator OC przepięty na nią bez zmiany zachowania (kontrole OC bez zmian wyników), Tax Protect woła ją
z krokami `#tax-przychody` → `#tax-suma` → `#tax-spory` (identyfikatory `tax-krok-stan-N`, `#tax-wynik-krok`, `#tax-status`). Formularz Tax
bez `checked`, pole wyniku startuje w stanie `empty` („Zaznacz przychody firmy.”), wariant taryfy w `#tax-taryfa-blok` (ukryty do kompletu),
kwota i pasek ceny dopiero po trzech odpowiedziach, przycisk z `aria-disabled` i etykietą braku (klik – `.pole-brak` przy polu i fokus),
wycena indywidualna (powyżej 3 mln zł, 2–4 spory) jak dotąd – po komplecie; lead idzie za kalkulatorem po kliknięciu
(`data-powiazany="tax-protect"`, przycisk OC przejmuje formularz). CSS: reguły paska ceny `#calc .calc-peek[…]` → `.calc .calc-peek[…]`
(oba kalkulatory). Bez JS: nic nie jest zaznaczone, bez kwoty, bez przewodnika; przycisk – odnośnik do formularza, składki w tabeli
„Pełna taryfa Tax Protect”. Teksty kroku „Oblicz składkę” (strona główna, `design-preview.html`, `tax-protect.html`) – z liczbą sporów
w roku. **Zmiany celowe w kontrolach:** `oc/t_przewodnik.js` – wiersz stanu w jednej linii liczony tylko w `#calc` (Tax ma własne wiersze
w ukrytym panelu, przy liczeniu wszystkich `.krok-stan` miały wysokość 0); `oc/t_kalkulator.js` – przed kliknięciem „Poproś o polisę Tax
Protect” trzy odpowiedzi (dawniej wartości domyślne); `strony/t_glowna_stan.js` – w teście powrotu „wstecz” także liczba sporów. Nowa
kontrola `oc/t_przewodnik_tax.js`. Dokumenty: 00 (D46 d), 02 (kalkulator Tax Protect), 10 §19.3 i §19.6, DESIGN.md (4.7, 4.8).

Poprawki po weryfikacji (19.12.2026; D47, lista nr 3, przewodnik Tax). **Podpowiedź list:** gabinet podologiczny (lista nr 3) jak
rodzaj każdej innej listy – usunięty wyjątek `zawsze_pelna` („taryfa pełna niezależnie od list zabiegów”) z `OcSkladka.podpowiedzList`,
sprzeczny z decyzją zleceniodawcy nr 4 (o składce decyduje lista zabiegów, nie nazwa gabinetu) i ze zdaniem zasady: gabinet podologiczny
i zabiegi z listy nr 1 – „Zaznacz rodzaj z listy nr 1”, razem z gabinetem kosmetycznym – „wystarczy” lista nr 1, zabiegi z list nr 1 i 3 –
„Brakuje rodzaju z listy nr 1”; w stanie „dowolna” rodzaj spoza opcji (np. gabinet podologiczny przy zabiegu z list nr 1 i 2) – `inna_lista`
(„Zaznacz rodzaj z jednej z list nr 1 i 2”) albo `obie_listy` („wystarczy rodzaj działalności z listy nr 1”); remis opcji w stanie „kilka”
(sam gabinet podologiczny, zabieg z listy nr 3 i zabieg z list nr 1 i 2) – „Brakuje rodzaju z jednej z list nr 1 i 2”. Cena bez zmian
(`skladkaOc`, `regula_kategorii`). **Zasada jednej listy** dla trzech list (`oc_taryfa.ZASADA_JEDNEJ_LISTY`; drugie zdanie zmienione
22.12.2026 – D50) – kalkulator, strona OC,
FAQ, słownik, `llms.txt`, 00, 10; `check_oc_spojnosc.py` – `DAWNE_ZASADY` (dawne brzmienie dla dwóch list to błąd), mutacje. **JSON-LD
produktu OC** (`schema-produkt-oc-beauty.json` → `oc-beauty.html`) – z listą nr 3 (kontrola w części C). **Ogłoszenia:** pozycja a–h
wybrana w wyszukiwarce przy wybranych zabiegach – `#calc-status` mówi tylko „Zaznaczono: …”, zdanie o ankiecie ogłasza podpowiedź.
**Tax Protect:** pasek ceny w wycenie indywidualnej – „do wyceny” jak OC (pełne „Wycena indywidualna” było obcięte przy 320–414 px;
CSS: przy wycenie indywidualnej „do wyceny” nie ustępuje miejsca, etykieta łamie się na dwie linie); „2–⁠4 spory” z łącznikiem słowa
(U+2060) w wariancie, leadzie, etykiecie i nocie. **CSS:** `.calc fieldset{border:0 solid transparent}` – włączenie przewodnika bez błysku
ramki w kolorze tekstu (dawniej przejście z koloru tekstu do przezroczystego przez ok. 300 ms, OC i Tax). **Kontrole:** `oc/oc-skladka.test.js`
(gabinet podologiczny jak rodzaj każdej listy; przegląd – wariant z reguły zapisanej wprost, „wystarczy” albo „Zaznacz rodzaj” przy cenie
z taryfy pełnej i tańszej taryfie z zasady), `oc/t_podpowiedz_list.js` (gabinet podologiczny + „Pedicure kosmetyczny”; pozycja h) z
wyszukiwarki przy chipach i bez nich), `oc/t_przewodnik_tax.js` (pasek „do wyceny” bez obcięcia przy 320 / 390 px, „2–⁠4” w jednym
wierszu, obwódka pól bez JS przezroczysta; style i axe po zakończeniu animacji w czasie i przewijania – bez wyścigu, kanał alfa zamiast
napisu koloru), `oc_taryfa.kontrola()` (każda para list razem – taryfa pełna). Dokumenty: 00 (data, zasada 5, `snippets/`, strona OC,
D41, D43 a i d, D47 a, c i f, beautyrazem.pl c), 02, 05, 06, komentarz taryfy.

Q5 – pozycje a–h z Aneksu nr 5 i wariant bez działalności (21.12.2026; decyzje zleceniodawcy z 21.12.2026, 00 Q5 i Q14). Zleceniodawca
przekazał PDF Aneksu nr 5 (1 strona, z dniem 06.11.2026) i ponownie listy nr 1 i 2 (bajt w bajt te same pliki). **PDF Aneksu nie trafia
do repozytorium ani do podglądu** – podpis i pieczęć imienna pracownika ubezpieczyciela, nazwisko w metadanych; w repozytorium wierny
wyciąg treści bez bloku podpisu `snippets/aneks-5-wa50-003353-24-a.json` z sha256 źródła (`dokumenty-produktowe.json` → `poza_repozytorium`).
**(a) Brzmienie a–h 1:1 z Aneksem pkt 2:** `zabiegi-oc-beauty.json` – `nazwa` = brzmienie Aneksu (litera z `pozycje[].nr`), przecinek po
„Toksyna botulinowa,” (znak końca wyliczenia) – na stronach bez niego (`zabiegi_model.WYJATKI_ANEKS`, wzór Q4); dotychczasowe brzmienie
z CRM – `nazwa_crm` (lead do CRM: dosłowne `ZABIEGI_ANKIETA`, dopóki CRM ich nie zmieni – brief `docs/koncepcja/do-crm/2026-12-21-Q5-zabiegi-ankiety-aneks-5.md`,
14 P1-12; serwer zamienia id `g4-xx` z formularza na `nazwa_crm`), nowe slugi z brzmienia Aneksu, dawne – aliasy kotwic (g4-07: dawny
alias `lipoliza-iniekcyjna` znowu slugiem, `zabiegi-lipolizy-iniekcyjnej` – aliasem). Strony: kalkulator – pola a–h z literą i brzmieniem
Aneksu (`gen:kalk-ankieta`), dane wyszukiwarki z `aliasy` (`nazwa_crm` + `dawne_nazwy`) – wyszukiwarka znajduje pozycję po dawnym
brzmieniu i pokazuje „(dawne brzmienie: »…«)”, wybór ogłasza „Zaznaczono: d) HIFU.”, zdanie `#kontakt-wynik` z literą i brzmieniem
Aneksu; strona OC – sekcja `#ankieta`: eyebrow „Aneks nr 5, pkt 2 · 8 pozycji”, opis źródła „Lista zabiegów podlegających indywidualnej
ocenie – Aneks nr 5 z 06.11.2026, pkt 2 lit. a–h.” (data z wyciągu), `li[data-aliasy]` dla filtra listy (skrypt strony – ręcznie), FAQ
i FAQPage z nowymi brzmieniami (`{ankieta.h}` itd.); „Dam pracę” – nazwy i `aliasy` w danych (wyszukiwarka okna); `design-preview.html`,
słownik (przykład „Toksyna botulinowa”), `llms.txt`, komentarz `lead-schema.ts` (i kopia w 02). `strefa-klienta.sql` – zmienił się tylko
sha256 pliku listy w komentarzu bloku `gen:zabiegi-ids` (identyfikatory bez zmian); wzorce testów SQL bez zmian. **(b) Aneks pkt 3** –
wariant dla kosmetyczek/kosmetologów bez działalności gospodarczej: decyzja „pełny wariant – podam taryfę” zapisana w 00 jako Q14 (lista
danych od zleceniodawcy) i w briefie do CRM (p. 3; 14 C17); **bez zmian w interfejsie i bez cen** do czasu taryfy (taryfę zleceniodawca podał tego samego dnia – wdrożenie: Q14 (1/3)–(3/3) niżej, 00 Q14 rozstrzygnięte, D48). **(c)** pusty wzór
ankiety – tylko po zalogowaniu w Strefie Klienta: zapisany w 00 (Q5 c) i wdrożony w kolejnym etapie (opis niżej); wzór ankiety uznany
za aktualny (dokumenty-produktowe). Kontrole: `zabiegi_model.py` (`nazwa_crm`, `waliduj_aneks`), `check_zabiegi_pdf.py` (Aneks, `--aneks`,
`ANKIETA_WZOR`, `MUTACJE_ANEKS`, CRM przez `nazwa_crm`, 38 aliasów, 9 przyciętych slugów – g4-01 „HIFU” już nie jest przycięty),
`check_zabiegi_1do1.py` (`aliasy`, `data-aliasy`, opis źródła), `kontrola/check_oc_spojnosc.py` (część G: teksty publikowane bez brzmień
CRM pozycji a–h z testem mutacyjnym; Q5 i Q14 w 00, D43 lit. b), `oc/oc-skladka.test.js` (fixture = `nazwa_crm`), `oc/t_kalkulator.js`
(zdanie `#kontakt-wynik` z „h) Toksyna botulinowa”, bez brzmienia CRM), `oc/test_zab.js` (dawne brzmienia, „toksyna”, „hifu”),
`oc/calc_search_check.js`, `oc/t_podpowiedz_list.js` („Zaznaczono: h) Toksyna botulinowa.”), `oc/t_func.js` (a–h = wyciąg Aneksu, opis
źródła, filtr po dawnych brzmieniach, 53 dawne kotwice), `oc/t_deeplink.js` (werdykt dla aliasu w brzmieniu CRM), `dam-prace/expect.py`
(nowe zapytania: „hifu”, „toksyna”, „laserami”…), `dam-prace/cmp_data.py` (`aliasy`). Fixture `kalkulator-przypadki.json` bez nowych
przypadków – `zabiegi_ankieta` = brzmienie CRM (`nazwa_crm`), zmieniony tylko opis. `check_zgodnosc_crm.py` bez zmian (kod 2 bez katalogu CRM).
Uruchomione wszystkie generatory w kolejności z tej sekcji; wszystkie `--check` → `OK`; pełny zestaw kontroli i testy SQL – bez błędów.

Q5 c – pusty wzór ankiety ERGO Hestii tylko po zalogowaniu (21.12.2026; decyzja zleceniodawcy z 21.12.2026, 00 Q5 c). **Plik:**
`dokumenty/oc-beauty/ankieta-oceny-ryzyka-wa50-003353-24-a.pdf` (`git mv` z nazwy z dopiskiem `-sprzed-aneksu-5`; treść i sha256 bez zmian),
w `dokumenty-produktowe.json` wzór aktualny i nowe pole `dostep: "strefa-klienta"` (opis w `$comment`; 13/dokumenty-produktowe.md).
**Strefa (`strefa/panel.html`, ręcznie):** karta „Wzory dokumentów” na pulpicie właściciela (`#wzory`, po aktualnych polisach) i pracownika
(`#wzory-prac`, pod informacją „Polisy salonu widzi właściciel konta”) – pozycja „Ankieta ERGO Hestii – zabiegi wymagające ankiety (Aneks
nr 5, pkt 2 lit. a–h)”, „Pusty wzór · PDF · 2 strony”, przycisk „Pobierz pusty wzór (PDF, 240 KB)” z atrybutem `download` (w makiecie plik
z repozytorium; produkcja – trasa `/strefa-klienta/wzory/ankieta-oc` i podpisany URL z prywatnego kubełka `client-forms`, 11 §10.1a)
i zdanie: kiedy ankieta jest potrzebna, wypełnienie i podpis pod osobistym linkiem od doradcy, nie w Strefie. Karta bez `data-zakladka` –
zostaje przy ukrytych zakładkach Praca i Szkolenia (D44); bez oznaczeń pojęć (`gen_terminy.py`, klasa `wzory`). **Strony publiczne
(generatory):** zdanie `oc_taryfa.ZDANIE_WZOR_ANKIETY` z odnośnikiem do `strefa/logowanie.html` (nie do pliku) – kalkulator
(`gen:kalk-ankieta-wzor` pod pozycjami a–h; poza regionami `aria-live`, `#calc-status` i podpowiedź list go nie powtarzają; bez JS
widoczne) i strona OC (`p#ankieta-wzor` w nagłówku sekcji `#ankieta`). **Kontrole:** nowa `kontrola/strefa/ankieta.js` (Playwright, axe);
`kontrola/check_oc_spojnosc.py` – część H (żadna strona `design/v3/**/*.html` poza `strefa/panel.html` ani tekst publikowany w `snippets/`
nie linkuje pliku ankiety; w panelu – dokładnie 2 karty, `download`, istniejący plik = manifest, bez `data-zakladka`; zdanie przy a–h na
dwóch stronach; manifest z `dostep`; test mutacyjny `MUTACJE_WZORU` – 13 mutacji); `check_zabiegi_pdf.py` – nowa nazwa pliku, sha256 =
wpis typu „ankieta” z `dostep: strefa-klienta`, brak plików pod dawnymi nazwami (`DAWNE_PDF_ANKIETY`); asercje w `gen_kalkulator_dane.py`
i `gen_oc_beauty.py`. Pozostałe kontrole bez zmian – nowe teksty i karty ich nie łamią (pełny zestaw 21.12.2026). Podgląd Cloudflare: `build.py` kopiuje plik ankiety
tylko jako cel odnośnika z `strefa/panel.html` (podgląd jest za hasłem; „złe ścieżki: []”; gdy plik linkuje inna strona – błąd). `strefa-klienta.sql`, sekcja 9 – nowy
prywatny kubełek `client-forms` z dwiema politykami odczytu (członek aktywnego salonu według `client_account_ids()`, `kind = 'client'`;
personel); nowy zestaw testów SQL `wzory` (22 asercje, pierwszy wzorzec – `narzedzia/sql-testy/README.md`), wzorce pozostałych zestawów
bez zmian.

Q5 – poprawki po weryfikacji (21.12.2026). **Dostęp do wzoru (Q5 c):** „tylko po zalogowaniu” = każde aktywne konto Strefy (dawne zawężenie
do salonu z polisą nie wynikało z decyzji, a zdanie przy a–h odsyła do „Załóż konto”, gdzie da się założyć tylko konto pracodawcy albo
„Szukam pracy”): `strefa-klienta.sql`, sekcja 9 – polityka `client_forms_account_read` (członek konta salonu albo pracodawcy –
`client_account_ids()`, organizator – `organizer_ids()`, aktywna osoba szukająca pracy; bez nowej funkcji `SECURITY DEFINER`); zestaw SQL
`wzory` – 28 asercji, zmieniony wzorzec (uzasadnienie w `narzedzia/sql-testy/README.md`); karta „Wzory dokumentów” także w
`strefa/dam-prace.html` (`#wzory-pracodawcy` na pulpicie pracodawcy, `#wzory-szukam` w „Twoim ogłoszeniu”) i `strefa/szkolenia.html`
(`#wzory-org`, widok organizatora) – tylko w widokach strefy; w `strefa/logowanie.html` („Załóż konto”) zdanie `#rejestracja-wzory`;
`oc_taryfa.ZDANIE_WZOR_ANKIETY` – „Pusty wzór ankiety pobierzesz po zalogowaniu w Strefie Klienta – z każdego konta, także założonego
samodzielnie.” (`gen_kalkulator_dane.py`, `gen_oc_beauty.py`). **Plik (Q5 c):** kopia do publikacji bez pola autora i XMP (w źródle imię
i nazwisko osoby) – `pdf_bez_autora.py`, 260 444 B (przycisk „254 KB”), manifest: `sha256`, `rozmiar_bajty`, `zrodlo_sha256`,
`zrodlo_rozmiar_bajty`, `tekst_sha256`, `metadane`. **Kontrole:** `check_oc_spojnosc.py` część H – `KARTY_WZORU` (strona → karty i widok
strefy, w którym leży karta), nowe mutacje (karta pracodawcy w widoku publicznym, odnośnik w widoku ofert, brak karty organizatora);
w dokumentach (01, 03, 00–14, 13/*, do-crm/*) propozycja „/dokumenty” albo gating dla pliku ankiety tylko z Q5 c (03, pyt. 11 –
rozstrzygnięte; mutacje); Q15 w 00; `kontrola/strefa/ankieta.js` – karty pozostałych kont (320 i 1280 px, axe, pobranie), widoki
publiczne `dam-prace.html` i `szkolenia.html` bez odnośnika poza kartami strefy, zdanie w „Załóż konto”, plik bez pola autora i XMP
(`pdfinfo`, bajty), nowe brzmienie zdania; `check_zabiegi_pdf.py` – kopia do publikacji (wyżej), kompletność wyciągu Aneksu
(`pominiete_w_tekscie`, `pdf.tekst_sha256`, 17 mutacji); `build.py` podglądu – lista stron z odnośnikiem do pliku ankiety =
`STRONY_Z_WZOREM` (także przy `--bez-pdf`; pusta lista to błąd – zniknęła karta), plik w paczce bez pola autora i XMP, sha256 = manifest.
**Kalkulator – wyszukiwarka:** dopasowanie także jak filtr listy na stronie OC (początek wyrazu, słowa od 5 znaków bez ostatniej litery:
„kwas hialuronowy” → a), „toksyny” → h)), komunikat braku wyniku bez „zabiegu nie ma” („Na listach programu nie ma pozycji w brzmieniu
„…”. Zabieg może być na liście pod inną nazwą – …”; na stronie OC to samo zdanie), plakietka schodzi pod nazwę przy 320–360 px
(`.zab-opt` z `flex-wrap`); `oc/test_zab.js` – frazy z odmianą, spójność z filtrem strony OC (`FRAZY_OC`), plakietka w opcji przy
320 i 360 px. **Dokumenty:** 00 (Q5 c1–c3, Q15), 02, 03, 10, 11 (§35), 13, 14, brief do CRM (p. 4 – publiczny adres wzoru w CRM).

Q14 (1/3) – wariant OC bez działalności gospodarczej: dane, logika składki, lead, SQL, brief do CRM (21.12.2026; Aneks nr 5 pkt 3, decyzje
zleceniodawcy z 21.12.2026 – „Pełny wariant – podam taryfę”, „350 zł rocznie, suma gwarancyjna 50.000 zł”, ochrona prawna „jak w OC gabinetu:
92 zł”, „listy nr 1 i 2”, „pierwsze pytanie”). Kalkulator (pierwsze pytanie „Prowadzisz działalność gospodarczą?”) i treści stron – kolejne
etapy; ten etap zmienił w makiecie tylko bloki generowane `gen:taryfa-data` i `gen:oc-skladka`. **Dane:** `taryfa-oc-beauty.json` → sekcja
`bez_dzialalnosci` (`skladka` 350, `suma` 50000 – jedna, `osoby` 1 i `doplata_6_8_osob` false – wariant roboczy, `listy` lista-1 i lista-2,
`listy_nieobjete` lista-3, `ankieta` „indywidualna”, `ochrona_prawna` – klucz sekcji ze stałymi ochrony prawnej, `w_crm` false, `zrodlo` –
nie trafia do strony); `$comment` – wyjątek od zasady „stałe 1:1 z CRM”. **Wycena:** `oc-skladka.js` – pole `dzialalnosc` ('tak' | 'nie' |
brak) w `skladkaOc`: brak i 'tak' – ścieżka gabinetu z wynikiem identycznym jak dotąd; 'nie' – `{stan: 'kwota' | 'indywidualna' |
'poza_wariantem', wariantOc: 'bez_dzialalnosci', kategoria: null, nazwa, suma, listy, …}` (kwota 350 / 442, opis portalu i `opisCrm`;
a–h – wycena indywidualna; zabieg z listy nr 3 – `poza`, `listyNieobjete`, przed a–h; rodzaje, liczba osób i suma pomijane); nowe
`wariantOc(odp)` i `zakresBezDzialalnosci(zabiegi, T)`; `podpowiedzList` w wariancie – pusta. **Teksty:** `oc_taryfa.py` –
`PYTANIE_DZIALALNOSC`, `ODPOWIEDZI_DZIALALNOSC`, `DLA_KOGO_BEZ_DZIALALNOSCI`, `NAZWA_BEZ_DZIALALNOSCI` (słowa Aneksu), `ZDANIE_CENY_…`,
`ZDANIE_OCHRONY_…`, `ZDANIE_LISTY_…`, `ZDANIE_LISTA_3_…`, `ZDANIE_ANKIETA_…`, `ZDANIE_ZAKRESU_BEZ_DZIALALNOSCI`, słownik
`TEKSTY_BEZ_DZIALALNOSCI`, `tekst_bez_dzialalnosci(klucz, html_)` (typografia), `kwota_bez_dzialalnosci()`; `kontrola_bez_dzialalnosci()`
w `kontrola()`. **Lead:** `lead-schema.ts` (i kopia w 02) – `WariantOc`, `OcCalcInput.variant` (domyślnie „gabinet”), suma 50 000 zł tylko
w wariancie, reguły wariantu w `superRefine`, `QuoteResult` – `variant`, `sumInsured`, powód `outside_variant`; lead do CRM bez `rodzaje`,
`osoby`, `kategoria`, z `notatka_dla_doradcy` (14 §4.4, P1-13). **SQL:** `schema.sql` – `pricing_oc_params.no_business_annual_premium` /
`no_business_sum_insured`; `strefa-klienta.sql` – `client_policies.oc_wariant`, suma 50000, CHECK `client_policies_oc_wariant`, granty;
nowy zestaw `narzedzia/sql-testy` `oc-wariant` (pozostałe wzorce bez zmian). **Kontrole:** `oc/oc-skladka.test.js` (55 nowych asercji,
dotychczasowe bez zmian), `check_zgodnosc_crm.py` punkt 5 (BRAK W CRM), `check_oc_spojnosc.py` (lead, cennik i polisy wariantu = taryfa;
Q14 „czeka na taryfę” w 00 – do etapu 3; w etapie 3 zastąpione częścią I). **Brief do CRM:** `docs/koncepcja/do-crm/2026-12-21-Q14-wariant-bez-dzialalnosci.md` (p. 3 briefu
Q5 – odesłanie), 14 §4.4, P1-13, C17.

Q14 (2/3) – kalkulator OC: pierwsze pytanie „Prowadzisz działalność gospodarczą?” i ścieżka bez działalności (21.12.2026; decyzje
zleceniodawcy z 21.12.2026 – „pełny wariant”, „350 zł rocznie, suma gwarancyjna 50.000 zł”, ochrona prawna „jak w OC gabinetu: 92 zł”,
„listy nr 1 i 2”, „pierwsze pytanie”). **Makieta (`makieta-v3.html`):** `fieldset#kalk-dzialalnosc` przed rodzajami działalności
(Tak / Nie, żadna odpowiedź domyślnie; bloki `gen:kalk-dzialalnosc`, `gen:kalk-bez-dzialalnosci`). Brak odpowiedzi i „Tak” – ścieżka gabinetu
bez zmian (wynik, pola, dawne odnośniki i stany). „Nie” – skrypt ukrywa rodzaje działalności, liczbę osób, sumy, podpowiedź list
(`#zab-podpowiedz`) i opis wyszukiwarki (`#zab-opis` – zdanie CRM o zabiegach z innej listy zostaje w HTML w tym samym miejscu i wraca po
„Tak”; opisem pola wyszukiwarki jest wtedy zakres list wariantu); stan ukrytych pól zostaje na powrót do „Tak”, ale `odpowiedzi()` ich nie
zwraca – nie liczą się do wyniku, adresu ani leadu. Wynik od razu (`OcSkladka.skladkaOc` z `dzialalnosc: 'nie'`): 350,00 zł rocznie, z ochroną
prawną 442,00 zł; „Taryfa” – nazwa wariantu (słowa Aneksu), opis wyliczenia bez nazwy („Suma 50 tys. zł: 350 zł, +92 zł ochrona prawna”);
a–h – wycena indywidualna jak w OC gabinetu (zdanie o pustym wzorze ankiety w Strefie zostaje); zabieg z listy nr 3 – stan „poza wariantem”
(`data-state="outside"`, bez kwoty, „Zabieg spoza wariantu”, zdanie o liście nr 3 i neutralne odesłanie do doradcy, przycisk „Zapytaj doradcę”,
pasek ceny „poza wariantem”); w wynikach wyszukiwarki pozycja z listy nr 3 ma drugą plakietkę „poza wariantem”; `p#zab-wariant`
(`aria-live`) – zakres list przy wybranych zabiegach. „Co dalej?” i „co dalej” formularza kontaktu w wariancie – kontakt doradcy, bez linku
do APK (CRM wariantu nie zna – brief Q14). Kafelek „Dla kogo” przy „Nie” nie zaznacza ukrytego rodzaju – fokus na odpowiedzi i komunikat.
**Przewodnik:** `przewodnikKrokow` – kroki z `aktywny(odp)` (numeracja po krokach aktywnych, pole spoza ścieżki `data-krok-stan="poza"`);
OC – krok 1 pytanie o działalność, ścieżka gabinetu 4 kroki (pytanie bez odpowiedzi wykonane po rozpoczęciu ścieżki gabinetu – dawne
odnośniki z kompletem pól nie zatrzymują się na pytaniu), „Nie” – 1 krok; brak jako treść kroku tylko, gdy brakujące pole jest bieżącym krokiem
(„Zaznacz rodzaj działalności. Krok 1 z 4: odpowiedz „Tak” albo „Nie”.”); pasek pod wynikiem – tyle odcinków, ile kroków (`grid-auto-flow`).
**Adres:** `?dzialalnosc=tak|nie` (bez parametru – ścieżka gabinetu; przy „nie” adres bez `rodzaj`, `osoby`, `suma`; nieznana wartość
pominięta). **Lead:** ukryte pole `dzialalnosc` (→ `OcCalcInput.variant`), przy „nie” `rodzaje`, `osoby`, `suma` puste; `#kontakt-wynik`
z `data-wariant`, zdanie wyniku wariantu; formularz kontaktu śledzi `data-wariant` („co dalej”). **Bez JS:** pytanie i opis wariantu (stałe kwoty
wariantu) widoczne, w polu wyniku bez kwoty, notka `noscript` – gdzie jest składka wariantu. **Układ:** Tak / Nie obok siebie także < 480 px;
od 1200 px pytanie w jednym wierszu z kaflami, pionowy padding kalkulatora 24 px, odstęp pól 10 px, przełącznik / tabela taryfy 12 / 10 px
(#kalkulator w 2 ekranach przy 1366×768 – Z10: 2,002); nazwa wariantu łamie się po ukośniku (`<wbr>`, w wyniku – `tekstWbr`).
**Teksty:** `oc_taryfa.ZDANIE_DORADCA_BEZ_DZIALALNOSCI` (klucz `doradca`). **Kontrole:** nowa `oc/t_bez_dzialalnosci.js`; zmiany celowe
(numeracja kroków OC z 4) – `oc/t_przewodnik.js`, `oc/t_przewodnik_tax.js`; `oc/t_kalkulator.js` – drugi przebieg 49 przypadków z „Tak”;
`strony/t_glowna_stan.js` – „Nie” po `pageshow` (i `MAKIETA=`). Każda nowa kontrola sprawdzona mutacjami (10 mutacji makiety dla
`t_bez_dzialalnosci.js`: kwota 360 zł, nieukryta liczba osób, rodzaj w leadzie i adresie, brak plakietki listy nr 3, „Nie” zaznaczone
domyślnie, przewodnik z 4 krokami przy „Nie”, opis ukryty bez JS, adres bez `dzialalnosc`, `#calc-status` powtarza `#zab-wariant`, lista nr 3
z kwotą; „Tak” jak „Nie” – `t_kalkulator.js`; „Nie” bez przeliczenia po `pageshow` – `t_glowna_stan.js`) – każda wykryta. Strony
produktowe, słownik, `llms.txt`, 00 (Q14) i schema – etap 3.

Q14 (3/3) – wariant bez działalności gospodarczej na stronie OC, w treściach i dokumentach; Q14 rozstrzygnięte (21.12.2026; decyzje zleceniodawcy z 21.12.2026, 00 Q14 i nowa decyzja D48). **Najniższa składka OC na stronach:** gdzie mowa o OC dla branży beauty ogólnie – „od 350 zł” (wariant), gdzie mowa wyraźnie o OC gabinetu – „od 400 zł”; jedno źródło – `oc_taryfa.SKLADKA_OD_OC` / `SKLADKA_OD_GABINETU`, `sumy_od_do()` („50–300 tys. zł”), `DATA_GEN` i `wypelnij_data_gen()` (treść elementów `data-gen` w tekstach pisanych ręcznie podmieniają `gen_kalkulator_dane.py` i `gen_oc_beauty.py`), menu produktów – `gen_wspolne.py` (`PRODUKTY`), JSON-LD – `schema-produkt-oc-beauty.json` (`lowPrice` 350, `offerCount` 10, opis z wariantem). **Taryfa:** `oc_taryfa.tabela_taryfy()` – dwie tabele w `div.tariff-grid` (gabinet i wariant `div.tariff-bd`: nazwa słowami Aneksu w podpisie, suma, składka, składka z klauzulą ochrony prawnej, listy) i nota (`NOTA_BEZ_DZIALALNOSCI` – lista nr 3 poza wariantem, a–h jak w OC gabinetu) – ta sama w „Pełnej taryfie OC” pod kalkulatorem i na stronie OC; od 75em tabele obok siebie (CSS `.tariff-grid` w `makieta-v3.html`, `oc-beauty.html`, `design-preview.html`; na stronie OC `#taryfa .tariff-table{max-width:none}` – sekcja `#taryfa` zostaje 1 ekranem przy 1440×900). **Strona OC:** hero (lead „… od 350 zł rocznie (gabinet od 400 zł) …”, liczby, nota „Dla kosmetyczek/kosmetologów nieprowadzących działalności gospodarczej: 350 zł rocznie, suma gwarancyjna 50 000 zł.” – dla kogo jest wariant, słowami Aneksu), lead taryfy, zasady pod listami, FAQ: „Od czego zależy…” i „Ile kosztuje…” – OC gabinetu i wariant, nowe „Nie prowadzę działalności gospodarczej – czy mogę się ubezpieczyć?” (`#pytanie-6`, FAQPage; bez rozstrzygania o innych zawodach – neutralne odesłanie do doradcy). **Strona główna:** hero, kafel produktu, przełącznik kalkulatora, FAQ „Od czego zależy składka OC?”. **Inne strony v3:** karty „OC dla branży beauty” na `tax-protect.html`, `grupowe-ergo.html` (z dopiskiem o wariancie) i `utrata-dochodu.html` (bez dopisku – sekcja zamykająca przy 1366×768 przekroczyłaby 2 ekrany) – „w gabinecie składka zależy od…”; `design-preview.html` – kafel produktu, pytanie i opis wariantu w kalkulatorze, tabela taryfy. **Teksty publikowane:** `llms.txt` (OC – wariant, najniższa składka; kalkulator – pierwsze pytanie), słownik (`suma-gwarancyjna`, `skladka`, `rodzaj-dzialalnosci`). **Strefa Klienta:** `strefa/panel.html` – uwaga makiety i komentarze przy polu „Zakres”: polisa `oc_wariant = 'bez_dzialalnosci'` ma w polu „Zakres” nazwę wariantu, sumę 50 000 zł, bez wiersza „Osoby wykonujące zabiegi”; 11 §4.1. **Generatory:** `slownik/gen_terminy.py` nie oznacza pojęć w elementach `data-gen`. **Teksty (`oc_taryfa.py`):** `NOTA_BEZ_DZIALALNOSCI`, `PYTANIE_FAQ_BEZ_DZIALALNOSCI`, `ZDANIE_KALKULATOR_BEZ_DZIALALNOSCI` (klucze `nota`, `faq_pytanie`, `kalkulator` – samokontrola obejmuje je automatycznie), `regula_bez_dzialalnosci()`, `KWOTA_BEZ_DZIALALNOSCI_OP`. **Kontrole:** `kontrola/check_oc_spojnosc.py` – część I (twierdzenia „od N zł” o OC na wszystkich stronach i w tekstach publikowanych, `data-gen`, tabela wariantu, FAQ, JSON-LD, `llms.txt`, słownik, Strefa, 00 – Q14 rozstrzygnięte z cytatami, D48, bez „czeka na taryfę”; w dokumentach „od 400 zł” tylko przy gabinecie albo w opisie stanu sprzed 21.12.2026; test mutacyjny `MUTACJE_BEZ_DZIALALNOSCI` – 17 mutacji; hero strony OC – „dla kosmetyczek/kosmetologów nieprowadzących działalności gospodarczej”), pytanie i odpowiedzi „Tak” / „Nie” w `DOZWOLONE` (K14), `schema-produkt-oc-beauty.json` – `lowPrice` z wariantem, `offerCount` 10. **Dokumenty:** 00 (Q14 rozstrzygnięte, D48, Q5 b, D43, nagłówek, wstęp Q1–Q15), 02 §2.3 (`dzialalnosc` → `variant`), 04 (`AggregateOffer`), 10 (§8, §9, §16, §17, §19.7), 11 §4.1, 14 (P1-14, C18), brief do CRM (etapy, Strefa), 13/dokumenty-produktowe, `dokumenty-produktowe.json`, wyciąg Aneksu (`$comment`), DESIGN.md.

Q14 – poprawki po weryfikacji (21.12.2026; 11 uwag weryfikatorów, 00 Q14 i D48). **Kalkulator** (`makieta-v3.html`, `gen_kalkulator_dane.py`): stan startowy bez odpowiedzi, dopóki ścieżka gabinetu się nie zaczęła – pole wyniku (także bez JS i na pasku ceny przed skryptem), przycisk i fokus po kliknięciu nieaktywnego przycisku dotyczą pierwszego pytania („Odpowiedz, czy prowadzisz działalność gospodarczą.”, „Najpierw odpowiedz, czy prowadzisz działalność gospodarczą”, fokus na „Tak”, `.pole-brak` „Odpowiedz „Tak” albo „Nie”.” w `#kalk-dzialalnosc`); wynik `OcSkladka`, dawne odnośniki z polami gabinetu i „Tak” bez zmian. Teksty skryptu – `script#dzialalnosc-teksty` w bloku `gen:kalk-dzialalnosc` z `oc_taryfa.TEKSTY_BEZ_DZIALALNOSCI` (klucze `brak`, `brak_cta`, `brak_pole`, `profil`; samokontrola `kontrola_bez_dzialalnosci` – bez „rodzaj”, kafelek bez „Tak”); asercje generatora: dane = `oc_taryfa`, `#cena` i `#calc-peek-cena` w HTML = `brak`. Kafelek „Dla kogo” przy „Nie” – „Wybrano profil: … Przy odpowiedzi „Nie” kalkulator nie pyta o rodzaj działalności. Masz pytania o zakres wariantu? Zapytaj doradcę.”. Zabieg z listy nr 3 – `#zab-wariant` z odnośnikiem „Zapytaj doradcę” (kopia `#bez-dz-doradca`), opis wyniku – samo zdanie o liście nr 3. W wariancie bez noty `#calc-ankieta` i bez zdania o osobistym linku w nocie a–h (`span#ankieta-info-link` – `gen:kalk-ankieta-info`). **Treści:** ścieżka zakupu – e-mail z osobistym linkiem do APK i wniosku tylko „przy OC gabinetu (działalność gospodarcza)”, w wariancie doradca kontaktuje się i prowadzi wniosek (`oc_taryfa.ZAKUP_GABINET`, `ZAKUP_BEZ_DZIALALNOSCI`): „Jak kupić” (`oc-beauty.html`, krok 1 – pierwsze pytanie), „Jak to działa”, FAQ „Jakie dane i dokumenty przygotować do wniosku?”, `#lead-next`, `#co-dalej` i „co dalej” przy temacie OC bez wyniku (`makieta-v3.html`), `design-preview.html`, `llms.txt`, słownik (`apk`, `osobisty-link`) i zdanie o marce (00 D40 – `schema-home.json`, JSON-LD 8 stron, `llms.txt`, 02, 04). FAQ „Od czego zależy składka OC?” – ochrona prawna wariantu zdaniem `data-gen="bd-ochrona"` („+92 zł rocznie, razem 442 zł”). Hero strony głównej mówi o salonie – liczby to OC gabinetu (`data-gen` `oc-gabinet-od`, nowy `oc-sumy-gabinet` – „100–300 tys. zł”; `DATA_GEN_MIN` strony głównej: `oc-od` 2, `oc-gabinet-od` 2, `oc-sumy-gabinet` 1, `bd-ochrona` 1); przekaz hero – otwarte, 00 Q14 (8) (rozstrzygnięte później tego dnia: „zostaje 400” – niżej). **Dokumenty:** 00 – Q14 i D48 podzielone na decyzje zleceniodawcy (cytaty i ich treść), wariant roboczy portalu i wdrożenie; 10 §8, §19.3 i §19.7, DESIGN.md 4.8 – przewodnik OC 4 kroki / 1 krok, stan startowy; 11 §4.1 – kwotę wariantu sprawdza serwer, CHECK `client_policies_oc_wariant` tylko pola; brief do CRM – wiersz „Stan portalu”. **Kontrole:** `check_oc_spojnosc.py` część I (+12 mutacji – razem 29), `t_bez_dzialalnosci.js` (151 asercji), `t_kalkulator.js` (F1 bez odpowiedzi – brak dotyczy pytania, fokus na „Tak”; stan startowy), `t_przewodnik_tax.js` (stan startowy OC), `t_glowna_stan.js` (pkt 3: na starcie brak przy pierwszym pytaniu i fokus na „Tak”, po „Tak” – rodzaj działalności).

Q14 (8) i Q6 – hero z OC gabinetu od 400 zł, składka OC stała tylko bez ankiety (21.12.2026; decyzje zleceniodawcy z 21.12.2026: „zostaje 400” oraz „składki są sztywne dla programu tylko jeśli salon nie musi wypełniać ankiety indywidualnej oceny ryzyka.”; strony i kontrole, dokumenty – osobno). **Hero strony głównej** mówi do salonów i pokazuje wyłącznie OC gabinetu: lead „OC gabinetu w programie z ERGO Hestią od 400 zł rocznie.” i liczby z `data-gen` `oc-gabinet-od` / `oc-sumy-gabinet` (`DATA_GEN_MIN`: `oc-od` 1); „od 350 zł” zostaje w menu, na kaflu, w przełączniku kalkulatora i na stronie OC. **Stałość składki OC:** jedno brzmienie w `oc_taryfa.py` – `WARUNEK_STALOSCI`, `SKLADKA_STALA` („Składka jest stała, gdy zabiegi nie wymagają ankiety indywidualnej oceny ryzyka; przy zabiegach z ankiety (pozycje a–h) ustala ją indywidualnie ERGO Hestia.”), `SKLADKA_STALA_KROTKO`, `SKLADKA_OC_STALA` (teksty o kilku produktach), samokontrola `kontrola_stalej_skladki()`; na stronach – `data-gen` `oc-stala` i `oc-stala-krotko`, w `faq-oc-beauty.json` – `{oc.stala}`. Gdzie na warunek nie ma miejsca (menu, meta description, liczba w hero, kafel, karty OC na innych stronach) – „taryfa programu” bez przymiotnika. Nota kalkulatora: zdania o taryfie w `#calc-note-taryfa` skrypt ukrywa, gdy wynik nie ma kwoty z taryfy (a–h, więcej niż 8 osób, zabieg poza wariantem); składka i `OcSkladka` bez zmian. Tax Protect, NNW, ERGO Życie w Biznesie – bez zmian. **Kontrole:** `check_oc_spojnosc.py` – część I (hero) i nowa część J; `strony/t_glowna_stan.js` pkt 0 (hero); `oc/t_kalkulator.js` i `oc/t_bez_dzialalnosci.js` – przy wycenie indywidualnej i poza wariantem widoczny panel wyniku bez kwoty i bez „stałej”, przy kwocie nota z warunkiem.

Q14 (8) i Q6 – dokumenty i brief do CRM (21.12.2026, część 2/2). **00:** punkt (8) z Q14 rozstrzygnięty („zostaje 400” i osobno interpretacja wykonawcy), Q6 rozstrzygnięte, nowa decyzja D49 „składka OC stała tylko bez ankiety indywidualnej oceny ryzyka” (doprecyzowuje zapis z 11.11.2026 i D43 lit. f). **Brief do CRM:** `docs/koncepcja/do-crm/2026-12-21-Q6-slowa-przy-skladce.md` – wszystkie miejsca z zastrzeżeniem przy składce na commicie `e11c8d2` (2.12.2026), nowe brzmienia, polisa zawarta indywidualnie (436…), przypadki do decyzji; wdrożenie dopiero po D45 albo razem z nim (14 P1-15, P1-11). **Pozostałe dokumenty:** 01–07, 09–11 i DESIGN.md – odesłanie do D49 przy zapisach o stałej taryfie OC, 04 – opis strony OC jak na stronie, 10 §8, §9, §15, §19.7 – hero i warunek o ankiecie, `schema.sql` i jego kopia w 02 – przykład `source_note`. **Kontrole:** `check_oc_spojnosc.py` – nowa część K; punkt (8) z Q14 przeszedł z części I do K. **Po wdrożeniu P1-15 w CRM** `check_zgodnosc_crm.py` zgłosi `komunikaty_brakow.suma` (CRM przestanie mówić „zobaczyć orientacyjną składkę”) – wtedy usunąć z warunku zamianę słów (brief, p. 9).

Q14 (8) i Q6 – poprawki po weryfikacji (22.12.2026; 14 uwag weryfikatorów, 00 Q6 i D49). **Warunek z progiem 8 osób** (`oc_taryfa.py`): `SKLADKA_STALA` – „Składka jest stała, gdy zabiegi wykonuje do 8 osób i żaden nie wymaga ankiety indywidualnej oceny ryzyka; w pozostałych przypadkach ustala ją indywidualnie ERGO Hestia.” (od wpisu o Q10 i Q11 niżej zdanie kończy się „…ERGO Hestia na podstawie ankiety.”; wcześniej bez liczby osób, choć przy więcej niż 8 osobach obowiązuje wycena indywidualna); nowe `SKLADKA_STALA_BEZ_DZIALALNOSCI` (`data-gen` `oc-stala-bez-dz`) – „Składka w wariancie bez działalności gospodarczej jest stała, gdy żaden zabieg nie wymaga ankiety indywidualnej oceny ryzyka; przy zabiegach z ankiety ustala ją indywidualnie ERGO Hestia.”; samokontrola bierze próg z taryfy. **Kalkulator** (`makieta-v3.html`): przy „Nie” nota ze zdaniem o wariancie zamiast zdań o gabinecie; „Wykonuję zabiegi wymagające ankiety…” bez pozycji a–h – bez kwoty w polu wyniku, na pasku ceny i przy sumach (fixture D4: `oczekiwane.portal_bez_kwoty`; `OcSkladka` i CRM kwotę liczą – brief Q6, p. 7 b). **Treści:** definicja „Stała taryfa” w słowniku ogólna (dymek na stronach Tax Protect i utraty dochodu bez warunku programu OC), zdanie o OC osobno (dymek na stronie OC); bez powtórzeń warunku w nocie pod tabelą i FAQ 2 strony OC, w `llms.txt` i w przykładzie słownika. **Kontrole:** `check_oc_spojnosc.py` część J – zwolnione tylko dosłowne zdania definicji (`DEFINICJE_OGOLNE`), dymki, liczniki powtórzeń, skrypt kalkulatora; część K – cała reguła „z ankietą” w Q6 i D49, dawne brzmienie bez progu, 02 i 10, brief p. 3 i 7 d; nowe mutacje w obu częściach. **Brief Q6:** więcej niż 8 osób przy odnowieniu z obecną składką (CRM kwotę pokazuje) – p. 3, 7 d, kryterium 9; brzmienia zaproszenia (p. 4.2); pełna ścieżka `+server.ts`; bez kwoty z testu CRM.

Zabieg z innej listy – składka z kolumny 3 (22.12.2026, 1/2; decyzja zleceniodawcy: „tak. jeśli conajmniej jeden zabieg jest z innej listy, składka idzie z kolumny 3!”;
00, D50 – doprecyzowuje D45 i D47). **Reguła** (`snippets/oc-skladka.js`): zabieg „z innej listy” = zabieg z list nr 1–3, którego żadna lista nie
należy do list zaznaczonych rodzajów działalności; co najmniej jeden taki zabieg przy co najmniej jednym rodzaju → kategoria `pelny`
(850 / 980 / 1 250 zł), inaczej taryfa z rodzajów jak dotąd (D45). Zabieg z listy zaznaczonego rodzaju (także z kilku list) składki nie
zmienia; pozycje a–h i więcej niż 8 osób – nadal wycena indywidualna; 6–8 osób i ochrona prawna liczone od stawki z kolumny 3; wariant bez
działalności gospodarczej i wynik bez rodzaju działalności bez zmian. Przykłady (do 5 osób, 200 000 zł, bez ochrony prawnej): gabinet
kosmetyczny + zabieg tylko z listy nr 2 – 980 zł (było 500), gabinet kosmetologiczny + zabieg tylko z listy nr 1 – 980 zł (było 790).
`skladkaOc` dostaje rekordy zabiegów z polem `listy` albo `pozycje[].lista` (goły identyfikator i rekord bez list – `TypeError`, żeby nie dać po cichu niższej składki) i zwraca
`zabiegiZInnejListy`; `podpowiedzList` liczy kategorię tą samą funkcją i podaje przyczynę oraz to, który rodzaj zaznaczyć zamiast
obecnego, żeby składka była z tańszej taryfy (nigdy sama nie zmienia zaznaczeń). **Kalkulator** (ręcznie w `makieta-v3.html`): wybór i
usunięcie zabiegu przeliczają pole wyniku, kafelki sum i pasek ceny; `#taryfa-powod` pod nazwą taryfy – przyczyna z nazwą i listą zabiegu
(od trzech zabiegów liczba i pierwszy z nich); jedno ogłoszenie `#calc-status` z nową kwotą albo „Składka bez zmian.” (podpowiedź ogłasza
taryfę i przyczynę); `#zab-opis` i `#calc-note` bez zdania „wybór nie zmienia składki” (sama reguła – w `#rodzaje-zasada`) – opis wyszukiwarki w 3 wierszach, żeby sekcja w stanie startowym dalej
miała 2 ekrany przy 1366×768 (Z10; z wybranym zabiegiem – chipy, podpowiedź i przyczyna – 2,4 ekranu, przed zmianą 2,2). **Adres:** powtarzalny
`?zabieg=<id>` (tylko zabiegi z list nr 1–3, kolejność wyboru, nieznane i powtórzone pomijane, bez limitu), więc skopiowany link pokazuje tę
samą kwotę; dawne linki bez parametru – wynik jak dotąd. **Lead:** `QuoteResult.otherListProcedureIds`, zdanie dla doradcy w
`notatka_dla_doradcy` (CRM liczy taryfę tylko z rodzajów) i przyczyna w `#kontakt-wynik`; **SQL:** `client_policies.oc_zabiegi_inna_lista`
z CHECK „tylko przy taryfie pełnej w OC gabinetu” (zestaw `oc-wariant`, sekcja 2a – świadoma zmiana wzorca). **Kontrole:** fixture – 12
nowych przypadków G1–G12 (61 razem; `odstepstwo_D50` w E1, G1, G2, G3, G5 i G7), `check_zgodnosc_crm.py` wypisuje odstępstwo D50 – po
wdrożeniu reguły w CRM usuń `odstepstwo_D50` i ten wyjątek; asercje „zabieg nie zmienia składki” zamienione na nową regułę
(`oc/calc_search_check.js`, `oc/test_zab.js`, `oc/t_podpowiedz_list.js`), nowe scenariusze w `oc/t_kalkulator.js`, `oc/t_przewodnik.js`,
`oc/t_deeplink.js`, `oc/t_bez_dzialalnosci.js`; `check_oc_spojnosc.py` – część L. Mutacje (każda wykryta): reguła cofnięta w `skladkaOc`
(snippet i strona), kafelki sum bez zabiegów, adres bez zapisu i bez odczytu zabiegów, wybór i usunięcie bez przeliczenia.

Zabieg z innej listy, treści i dokumenty (22.12.2026, 2/2; 00 Q7 i D50). **Teksty** (`oc_taryfa.py`): `ZASADA_JEDNEJ_LISTY` z drugim zdaniem „Jeśli
choć jeden zabieg jest tylko na innej liście, obowiązuje taryfa pełna.”, `PELNA_Z_ZABIEGU` („albo co najmniej jeden zabieg, którego nie ma na liście dla zaznaczonego rodzaju działalności” – brzmienie po weryfikacji,
niżej) w opisie taryfy pełnej: tabele na 3 stronach, `llms.txt`, FAQ strony głównej, słownik. Tam, gdzie obok stoi zasada jednej listy
(zasady pod listami, FAQ strony OC), opis reguły jest bez tego warunku. Zdania, które wcześniej mówiły tylko o rodzaju działalności („składkę wyznacza rodzaj działalności”),
wymieniają też listę zabiegów (karty produktu na wszystkich stronach, noty, FAQ, JSON-LD). Zdanie CRM „Dopisanie zabiegów z innej listy…” – bez zmian.
**Strona OC przy 320 px:** otwarta lista nr 3 przewijała stronę o 6 px w poziomie („klamrze/rekonstrukcji/opatrunku”) – `<wbr>` po ukośniku
z generatora i `overflow-wrap:anywhere` na nazwie; `strony/t_axe_strony.js` nie widział tego, bo przy animacjach `<details>` przycina treść – nowy pomiar
z ograniczonym ruchem i otwartymi listami, z próbą kontrolną. Meta description strony OC – 149 znaków (limit 155). **Dokumenty:** 00 (Q7
rozstrzygnięte, D50, dopiski w D45 i D47), 02–06, 10, 11, 13, 14 (P1-11 część 2, P1-16, C16, C20), DESIGN.md. **CRM:** brief D45 z częścią 2 (reguła
D50: funkcja, dane, miejsca w kodzie, lead z portalu, kryteria), nowy brief
`docs/koncepcja/do-crm/2026-12-22-Q7-plakietka-najczesciej-wybierany.md`, dopiski w briefie Q6. **Kontrole:** `check_oc_spojnosc.py` – części D, F, K i L.

Zabieg z innej listy i Q7 – poprawki po weryfikacji (22.12.2026; 17 uwag weryfikatorów, 00 Q7, D47 i D50). **Podpowiedź** (`oc-skladka.js`): pole
rodzajów działalności to wielokrotny wybór, więc tekst mówi z nazwy, co zaznaczyć i co odznaczyć (dawne „zaznacz zamiast tego” – po samym dopisaniu
rodzaju cena zostawała z kolumny 3); przy więcej niż 8 osobach i przy „Wykonuję zabiegi wymagające ankiety…” bez pozycji a–h – bez taryfy, jak pole
wyniku; rekord zabiegu bez list – `TypeError`; przyczyna taryfy pełnej przy kwocie także wtedy, gdy wynika z zaznaczonych rodzajów. **Teksty**
(`oc_taryfa.py`): `PELNA_Z_ZABIEGU` – „albo co najmniej jeden zabieg, którego nie ma na liście dla zaznaczonego rodzaju działalności” (dawny skrót
„z innej listy niż rodzaj działalności” był nieprawdziwy dla 20 zabiegów z obu list), nowe `ZDANIE_LISTA_3_PELNA` zamiast „Zabieg z listy nr 3
wymaga rodzaju działalności…”, taryfa pełna z nazwą w FAQ strony głównej i nowe hasło słownika „Taryfa pełna (OC dla branży beauty)”, „wszystkie stawki
znajdziesz…” zamiast „pełną taryfę znajdziesz…”. **Lead** (`lead-schema.ts` i kopia w 02): `otherListProcedureIds` tylko przy taryfie pełnej gabinetu;
notatka dla doradcy wykonalna w CRM (bez polecenia „ustaw taryfę pełną” – CRM nie ma takiego pola). **CRM:** brief D45 – treści, które po części 2
byłyby nieprawdziwe (oświadczenie, luki ochrony, zdanie o liście ankietowej), pytanie o zabiegi przy nowej sumie po odmowie APK; plakietka i warianty sum
– w PDF APK, nie w treści e-maila. **00:** D47 a – brzmienie z 19.12.2026 przywrócone, D50 jako dopisek; Q7 z pierwotnym brzmieniem pytania.
**Kontrole:** `check_oc_spojnosc.py` – części F, K i L (niżej w tabeli), w tym kwoty przykładów w 00 i briefach liczone z taryfy; dawne usuwanie „znaczników”
`<[^>]+>` wycinało w dokumentach tekst od „< 480 px” do najbliższego „>”, więc kontrola zasady nie widziała m.in. wiersza D47 – teraz tylko prawdziwe
znaczniki. `check_zgodnosc_crm.py` działa także po usunięciu `SUMA_NAJCZESCIEJ_WYBIERANA` w CRM.

Limit ochrony prawnej (22.12.2026, 00 Q8; decyzja zleceniodawcy: „q8: 100.000 zł”). **Źródło:** `taryfa-oc-beauty.json` → `ochrona_prawna.limit` (miejsca z kwotą wpisaną ręcznie – wyżej w tabeli plików, przy taryfie);
w `oc_taryfa.py` stałe `LIMIT_OP` („100 000 zł”) i `ZDANIE_LIMITU_OP` („Pokrywa koszty ochrony prawnej w granicach klauzuli – do 100 000 zł.”),
klucz `op-limit` w `DATA_GEN` i `kontrola_limitu_op()`. **Strony:** akapit i fakt „Suma ubezpieczenia” w `oc-beauty.html#ochrona-prawna`, FAQ strony OC
(`{op.limit}`) z FAQPage, FAQ strony głównej `#faq-ochrona-prawna` (wcześniej „suma ubezpieczenia wskazana w umowie”), stopki okien klauzuli na stronie
głównej i w `strefa/panel.html` (bez adnotacji, że limitu nie ma w treści klauzuli), słownik, `llms.txt`, oferta w `schema-produkt-oc-beauty.json`.
**Czego nie piszemy:** „rocznie”, „na zdarzenie”, „na sprawę” przy limicie – źródła nie mówią, na co jest limit; w wierszu polisy w Strefie limitu nie
ma, bo parametry polisy pochodzą z CRM. Treść klauzuli bez zmian (D30), opis pola kalkulatora jak w CRM. **Kontrole:** `check_oc_spojnosc.py`, część M.
**Poprawki po weryfikacji (22.12.2026; 7 uwag):** w 02, 04 i 05 oraz w D43 i nagłówku 00 aktualna lista pytań otwartych i zakres decyzji (tylko limit; opis
przy polu „np. w sporze z klientem” – bez decyzji), źródło limitu przy haśle słownika; część M – zamiast listy zakazanych brzmień lista wyjątków
(suma gwarancyjna, cena roczna), więc „Limit … 50 000 zł” i „w skali roku” są wykrywane w każdym brzmieniu, w dokumentach także w cytatach.

Sumy pełną kwotą (22.12.2026, 00 Q9; decyzja zleceniodawcy: „pełna”). **Zapis:** „200 000 zł”, zakres „100 000–300 000 zł”, wyliczenie „100 000,
200 000 albo 300 000 zł” – sumy gwarancyjne i sumy ubezpieczenia na wszystkich stronach, w snippetach i dokumentach; „tys. zł” tylko przy progach
przychodu w Tax Protect. **Źródła:** `oc-skladka.js` (`formatSuma`), `oc_taryfa.py` (`suma_pelna`, `sumy_od_do`; dawna `suma_tys` usunięta), generatory
kalkulatora i strony OC; ręcznie – meta, og i JSON-LD strony OC, FAQ, karta polisy na stronie głównej, `design-preview.html`, `tax-protect.html`, słownik.
Format składek bez zmian (wynik z groszami, tabele bez groszy), `formatSumaCrm` i `opisCrm` jak w CRM. **CSS (`gen_wspolne.py`):** dłuższy zakres
rozpychał liczby hero, więc układ w wierszach sięga do 719 px (było 539 px), a cyfry mają niższą górną granicę: 1,75rem od 720 px i 2rem w kolumnie
`.hero-aside` podstron (było 2,4rem); nazwy taryf w tabeli OC do 479 px – `.8rem`, dzięki czemu od 390 px trzy kolumny sum widać bez przewijania.
**Kontrole:** `oc/t_kalkulator.js` – scenariusz `sumyPelnaKwota` (320, 360, 390, 768 i 1280 px: kafelki, nagłówki tabeli, hero, karta polisy, opis
wyniku, formularz – kwota w jednym wierszu, bez przewijania strony), `oc/oc-skladka.test.js` (`formatSuma`), `check_oc_spojnosc.py`, część N.
Zapisy „tys. zł” o sumach we wpisach sprzed 22.12.2026 opisują stan z dnia wpisu.

Q10 i Q11 – osoby wykonujące zabiegi, wycena indywidualna zawsze z ankietą (22.12.2026, 00 Q10, Q11 i D51; decyzje zleceniodawcy: „liczymy tylko
osoby zabiegowe a nie recepcję czy sprzątające” oraz „tak, wycena indywidualna w naszym programie to zawsze ankieta”). **Źródła:**
`taryfa-oc-beauty.json` (`pytania.osoby_podpowiedz`, powód `osoby`), `oc-skladka.js` (`powodKlucz`, podpowiedź list), `oc_taryfa.py` (`SKLADKA_STALA`
z końcem „…na podstawie ankiety.”, `OSOBY_PODPOWIEDZ`, `NOTY_ANKIETY`, `NOTA_ANKIETY_LINK`, nota taryfy, samokontrola `kontrola_osob_i_ankiety()`),
`gen_kalkulator_dane.py` (dopisek w `gen:kalk-osoby`, `gen:kalk-ankieta-nota`), `gen_oc_beauty.py`. **Strony:** dopisek „Nie licz recepcji ani osób
sprzątających.” pod pytaniem o osoby (`aria-describedby` grupy), powód „zabiegi wykonuje więcej niż 8 osób”, nota `#calc-ankieta` przy każdej wycenie
indywidualnej gabinetu z tekstem według powodu, zdanie pod sumami i przy formularzu, FAQ, strona OC, JSON-LD, `llms.txt`, słownik, karty Strefy; w
wariancie bez działalności gospodarczej bez zmian (później tego dnia – sam opis wyniku, niżej). Kwoty i reguła taryfy bez zmian. **CRM:** przy więcej niż 8 osobach bez a–h nie otwiera ankiety –
warunek uruchomienia portalu (00 §13; 14 P1-17; brief `do-crm/2026-12-22-Q10-Q11-osoby-i-ankieta.md`). **Kontrole:** `check_oc_spojnosc.py`, część O
(strony, snippety i dokumenty, z mutacjami), `check_zgodnosc_crm.py` (odstępstwo Q10), `oc/oc-skladka.test.js`, `oc/t_kalkulator.js`
(`osobyIAnkieta`), `oc/t_podpowiedz_list.js`, `strefa/ankieta.js`.

Q9–Q11 – poprawki po weryfikacji (22.12.2026; 19 uwag). **Strona główna:** opis wyniku przy wycenie indywidualnej jest jeden dla gabinetu i wariantu
bez działalności gospodarczej – „{Powód}. Doradca skontaktuje się z Tobą.” (w wariancie było „Doradca przygotuje wycenę i skontaktuje się z Tobą.”,
sprzeczne ze zdaniem wariantu „składkę ustala indywidualnie ubezpieczyciel na podstawie ankiety”); kwoty, kroki i brak noty `#calc-ankieta` w wariancie
bez zmian. **`check_oc_spojnosc.py`, część N:** sumy także w `llms.txt`, wielkie litery skrótu, „200000 zł”, „200.000 zł” i zakresy z kropką w tekstach
publikowanych (wyjątek: cytat „50.000 zł” z Q14 w komentarzach), limit 155 znaków opisów stron w 04. **Część O:** „wycenia” i „ustala” także z podmiotem
po czasowniku („wyceni doradca”), „9 osób i więcej”, FAQ o zabiegach wymagających ankiety i opis wyniku wariantu bez wyjątku; w dokumentach wniosek
o odnowieniach oznaczony jako wniosek wykonawcy, nie odpowiedź zleceniodawcy. Każda zasada z mutacjami. **Testy:** `oc/t_kalkulator.js` – nota przed
wyborem sumy, opis i zdanie wariantu; `oc/t_przewodnik.js` – odczyt stylów po przejściach. **Dokumenty:** 00 (Q6, Q10, Q11, D51), 04, 10, 14,
DESIGN.md; brief `do-crm/2026-12-22-Q10-Q11-osoby-i-ankieta.md` – e-mail przy odnowieniu bez zmian, `opisSkladki`, zdania pod sumami i przy ankiecie,
panel doradcy, zadanie, porównanie polisy, osoby w ankiecie bez a–h, przypadki 14 i 15; brief Q6 – odesłania przy brzmieniach, które się zmieniły.

## Kontrole (`kontrola/`)

Uruchamiane z dowolnego katalogu: `node narzedzia/makiety/kontrola/<grupa>/<plik>.js`, `python3 -I narzedzia/makiety/kontrola/<grupa>/<plik>.py`.
Czytają makiety z repozytorium (`file://`), niczego w nich nie zapisują. Zrzuty – `kontrola/wyniki/<grupa>/`.
W kolumnie „Stan” – wynik na `687654f` (14.11.2026), przy kontrolach list zabiegów – po kroku 3 (15.11.2026), a przy kontrolach OC
przepisanych albo dodanych w kroku 4 – po krokach 4–6 (15.11.2026); „raport” = skrypt wypisuje pomiary bez werdyktu, ocenia człowiek.

| Plik | Dawniej (katalog sesji) | Co sprawdza | Stan |
|---|---|---|---|
| `oc/oc-skladka.test.js` (+ `kalkulator-przypadki.json`) | `oc-aneks5/kalkulator-przypadki.json` (fixture; nowy test 14.11) | `snippets/oc-skladka.js` na fixture: 61 przypadków (stan, kategoria, kwota, tekst i opis portalu, `opisCrm`, powód, komunikat, kafelki sum), 64 kombinacje rodzajów, 36 kwot, formaty, spójność fixture z `zabiegi-oc-beauty.json` (a–h, listy E1–E4), `przycisk_portalu` tylko przy „Wykonuję…” bez pozycji a–h (D4), od 22.12.2026 także `portal_bez_kwoty` (tylko przy kwocie z `OcSkladka` i ankiecie bez pozycji); od 19.12.2026 (D47) `listyWymagane` i `podpowiedzList`: trycholog (zabieg trychologiczny + mezoterapia igłowa → lista nr 2; + diagnoza skóry głowy → obie listy, taryfa pełna), warianty, gabinet podologiczny, ankieta, `regula_kategorii.listy` = listy z JSON, przegląd 64 × 128 × 2 kombinacji (stan z reguły w teście, kategoria = `skladkaOc`, w tekście tylko taryfy z zaznaczeń albo z zasady, twarde spacje); od 19.12.2026 lista nr 3 (Q1: scenariusze „Pedicure podologiczny…” / „Ozonoterapia” – bez rodzaju, z gabinetem podologicznym, z innym rodzajem, z zabiegiem z listy nr 1 i z list nr 1 i 2, ankieta; przy trzech listach bez „obu list”) i przegląd 64 × 256 × 2 = 32 768 kombinacji; od 21.12.2026 (Q5 a) `zabiegi_ankieta` w fixture = `nazwa_crm` (brzmienie CRM), na stronach brzmienie Aneksu nr 5 („d) HIFU”); od 22.12.2026 (D50) reguła zabiegu z innej listy zapisana niezależnie w teście: `odstepstwo_D50` i pola `zabiegi` / `zabiegi_usuniete` fixture, kategoria `skladkaOc` = kategoria podpowiedzi = reguła w pełnym przeglądzie, a tańsza taryfa z podpowiedzi zawsze z rodzajem do zaznaczenia i do odznaczenia – po wykonaniu wskazówki `skladkaOc` daje tę taryfę; po weryfikacji (22.12.2026) przegląd 65 536 kombinacji (także więcej niż 8 osób: ani podpowiedź, ani `kategoria` nie podają taryfy), rekord zabiegu bez list – `TypeError`; mutacje snippetu wykonywane w teście (każda musi zostać wykryta); od 22.12.2026 (Q10, Q11) powód i podpowiedź przy więcej niż 8 osobach, `powodKlucz` przy każdej wycenie indywidualnej, pole `odstepstwo_Q10` | `OK` (1368 asercji; D50, Q9–Q11) |
| `slownik/test_slownik.js [szer]` | `slownik/test_slownik.js` | słownik i dymki pojęć na 11 stronach (link z `aria-haspopup="dialog"` – od 17.11.2026 bez `role="button"`, Enter/Esc, położenie, bez JS, axe); `szer` – 12 stron × 7 szerokości: przewijanie w poziomie, błędy JS, tekst < 12 px, tafle | `BŁĘDY (0)` (po integracji 15.11.2026: obie wersje) |
| `slownik/test_poprawki.js [kontrast\|dymek\|slownik\|wszystko]` | `slownik/test_poprawki.js` | poprawki po kontroli 13.11: kontrast podkreślenia i fokusu, położenie dymka, kategorie, indeks A–Z, WCAG 1.4.12 (strony = `STRONY` z `gen_terminy.py`) | `BŁĘDY (0)` (po integracji 15.11.2026) |
| `slownik/anchors.py` | `slownik-review/anchors.py` | odnośniki `gdzie`/`zrodlo` w `slownik.json` → istniejące pliki i kotwice; `zobacz_tez`, kategorie | `BRAKI:` puste |
| `oc/t_kalkulator.js` | – (nowy, krok 4) | kalkulator OC na `makieta-v3.html` przez interfejs: 61 przypadków `kalkulator-przypadki.json` (56 jak CRM + 5 `tylko_portal`; przypadki z zabiegami – wybór w wyszukiwarce i usuwanie chipów) – `#taryfa`, `#cena`, `#cena-dop`, `#cena-opis`, kafelki sum, przycisk (`aria-disabled`), pola `#lead` i `#kontakt-wynik`; zdanie pod sumami (przy więcej niż 8 osobach – „Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia na podstawie ankiety.”, 00 Q11); „Dla kogo” (8 profili – od 16.11.2026 z trychologiem i masażystą, 00 D46 e; 2 razem; trycholog i masażysta osobno i razem → podstawowa taryfa); zmiany po kliknięciu przycisku (pola `#lead` i `#kontakt-wynik` idą za kalkulatorem: ankieta, suma, ochrona prawna, chip; stan „brak” je czyści, a powrót do kwoty – np. zmiana jedynego rodzaju działalności – wypełnia je znowu (`data-powiazany`); „Wykonuję…” bez pozycji a–h – przycisk nieaktywny, fokus na pozycji a), lead bez wyniku; przycisk Tax Protect przejmuje formularz (od 19.12.2026 po trzech odpowiedziach w kalkulatorze Tax – D46 d, zmiana celowa); inny temat formularza; bez przycisku – pola OC wyłączone, także przy `?produkt=oc-beauty`); stan startowy bez zaznaczeń, z JS i bez; od 21.12.2026 (Q14) drugi przebieg wszystkich przypadków z odpowiedzią „Tak” na pytanie o działalność gospodarczą – pola gabinetu widoczne, ten sam wynik co bez odpowiedzi; od Q6 (21.12.2026) przy wycenie indywidualnej widoczny panel wyniku bez kwoty i bez „stałej”, przy kwocie i braku odpowiedzi nota z `oc_taryfa.SKLADKA_STALA`; od 22.12.2026 „Wykonuję…” bez pozycji a–h (D4 i zmiana po kliknięciu przycisku) – bez kwoty w polu wyniku, na pasku ceny i przy sumach; sprawdzona mutacją strony; od 22.12.2026 (D50) scenariusz zabiegu z innej listy (1280 i 390 px): 500 → 980 zł po wyborze (pole wyniku, kafelki, pasek ceny, `#taryfa-powod`, `#calc-status`, adres, lead), kolejne zabiegi, usunięcie → 500 zł, link z `?zabieg=` i dawny link bez zabiegów; sprawdzona mutacjami strony; po weryfikacji także więcej niż 8 osób (podpowiedź bez taryfy) i przyczyna taryfy pełnej z zaznaczonych rodzajów; od 22.12.2026 (Q9) `sumyPelnaKwota` przy 320, 360, 390, 768 i 1280 px – sumy pełną kwotą w kafelkach, nagłówkach tabeli, tabeli wariantu, hero trzech stron, karcie polisy, opisie wyniku i formularzu, każda kwota w jednym wierszu, bez przewijania strony w poziomie; sprawdzona mutacjami strony; od 22.12.2026 (Q10, Q11) `osobyIAnkieta` przy 320, 360, 390, 768 i 1280 px i bez JS – dopisek pod pytaniem o osoby widoczny raz i w opisie grupy; więcej niż 8 osób bez a–h: nota z powodem „osoby” – także przed wyborem sumy – bez kwoty w wyniku, na pasku ceny, w kafelkach i formularzu; a–h i a–h razem z więcej niż 8 osobami: nota o zabiegach wymagających ankiety; do 5 i 6–8 osób: kwota, bez noty; „Nie” (bez działalności) bez noty, a przy pozycji a–h opis wyniku bez wyceny przez doradcę i widoczne zdanie wariantu o ankiecie; sprawdzona mutacjami strony; `SCENARIUSZ=osobyIAnkieta` – tylko ten scenariusz | `OK` (2818 asercji; D50, Q9–Q11) |
| `oc/t_przewodnik.js` | – (nowy, 16.11.2026) | strona główna po uwagach zleceniodawcy z 16.11.2026 (00, D46): przewodnik po krokach kalkulatora OC (bieżący = pierwszy brakujący, kolejność dowolna, `aria-current="step"`, „✓ Gotowe”, opis grupy, jedno ogłoszenie na zmianę kroku, bez przewijania i przenoszenia fokusu, puls tylko bez ograniczonego ruchu, bez JS bez podświetlenia), wskazówka pod wynikiem i na pasku ceny, przełącznik „OC / Tax Protect” (role, wysokość, szerokość), kafle sekcji II (odstęp, promień, bez rozmycia), sekcja IV (8 kart z trychologiem i masażystą, pełne wiersze 4 / 2 / 1, nowe ikony), przewijanie w poziomie i axe (WCAG 2.2 AA) przy 320, 390, 768, 1280 i 1440 px; runda 3 weryfikacji: od 1200 px rodzaje działalności w trzech kolumnach – kafle kalkulatora (rodzaje, osoby, sumy, zakres) bez przelewania treści, znacznik pola w ramce kafla przy 1200, 1280, 1366, 1440 i 1920 px; od 19.12.2026 opis grupy rodzajów `krok-stan-1 rodzaje-zasada` (D47 – zmiana celowa); od 19.12.2026 (D46 d) wiersz stanu w jednej linii liczony w `#calc` (Tax Protect ma własny przewodnik w ukrytym panelu – zmiana celowa); od 21.12.2026 (Q14 – zmiana celowa) 4 kroki: krok 1 – pytanie o działalność gospodarczą (bieżący na starcie, wykonany po rozpoczęciu ścieżki gabinetu bez odpowiedzi), dawne kroki 1–3 = 2–4, pasek ceny z wskazówką kroku 1 („Odpowiedz „Tak” albo „Nie””, `#kalk-dzialalnosc`) i kroku 4, kafle pytania bez przelewania od 1200 px; od 22.12.2026 (D50) wybór i usunięcie zabiegu z innej listy – kroki bez zmian, jedno ogłoszenie z nową kwotą, przed kompletem odpowiedzi bez kwoty; od 22.12.2026 style stanu kroków odczytywane po zakończeniu przejść CSS (jak w `t_przewodnik_tax.js`) – wynik nie zależy od obciążenia maszyny | `OK` (157 asercji; D50) |
| `oc/t_przewodnik_tax.js` | – (nowy, 19.12.2026, D46 d) | kalkulator Tax Protect na `makieta-v3.html` – przewodnik jak w OC: start bez zaznaczeń, bez kwoty (`#tax-cena`, `#tax-peek-cena`) i bez wariantu, przycisk nieaktywny z etykietą braku; kroki przychody → suma → liczba sporów (bieżący = pierwszy brakujący, kolejność dowolna, `aria-current`, „✓ Gotowe”, opis grupy `tax-krok-stan-N`, wskazówka pod wynikiem, obwódka i kolor jak w OC), jedno ogłoszenie `#tax-status` na zmianę kroku, żadne bez zmiany, bez przewijania i przenoszenia fokusu, puls (bez niego przy ograniczonym ruchu); cena po trzech odpowiedziach = tabela taryfy `tax-protect.html#taryfa` (8 wariantów; = `#taryfa-tax`), powyżej 3 mln zł i 2–4 spory – wycena indywidualna; nieaktywny przycisk – komunikat przy polu i fokus, temat formularza bez zmian; lead po przycisku (pola, zdanie), lead idzie za kalkulatorem, przycisk OC przejmuje formularz; OC ↔ Tax – stany, ogłoszenia i id rozdzielone; klawiatura (Tab, Spacja, strzałki, Enter na nieaktywnym przycisku); adres (komplet, część, nieznane wartości), `#kalkulator-tax`, `data-calc="tax"`; bez JS; 320 / 390 / 1440 px – bez przewijania w poziomie, wiersz stanu w jednej linii, pasek ceny (wskazówka bez kwoty, po komplecie kwota, ≤ 72 px), kafle bez przelewania, axe (WCAG 2.2 AA; start i krok 2 – po zakończeniu animacji w czasie i przewijania), bez błędów JS; od poprawek po weryfikacji: pasek ceny w wycenie indywidualnej – „do wyceny” bez obcięcia (320 / 390 px), „2–⁠4 spory” w jednym wierszu (U+2060), bez JS obwódka pól przezroczysta; od 21.12.2026 (Q14 – zmiana celowa) stan OC po przełączeniu – 4 kroki OC (liczba osób = krok 3 z 4) | `OK` (107 asercji) |
| `oc/t_podpowiedz_list.js` | – (nowy, 19.12.2026, D47) | podpowiedź list pod chipami „Wybrane zabiegi”: karta „Trycholog” → zabieg trychologiczny → mezoterapia igłowa (rodzaj z listy nr 2); kosmetyczny + kosmetologiczny z zabiegami tylko z listy nr 2 – „odznacz gabinet kosmetyczny – wystarczy gabinet kosmetologiczny…”, po odznaczeniu kosmetycznego cena = taryfa „Gabinety kosmetologiczne” (= `skladkaOc`); + diagnoza skóry głowy – obie listy; ankieta (bez taryfy); usuwanie chipów; gabinet podologiczny jak rodzaj każdej listy (przy zabiegach z listy nr 2 – „wystarczy” lista nr 2; z „Pedicure kosmetyczny” – „zaznacz rodzaj z tej listy (…) i odznacz gabinet podologiczny”, + gabinet kosmetyczny – „wystarczy” lista nr 1); od 19.12.2026 lista nr 3 („Pedicure podologiczny…” – przy innym rodzaju „zaznacz rodzaj z tej listy (…) i odznacz…”, „wystarczy” lista nr 3, sam gabinet podologiczny – zgodny, + zabieg z list nr 1 i 2 – różne listy, taryfa pełna); pozycja h) z wyszukiwarki przy chipach – żadne zdanie `#calc-status` nie powtarza wpisu podpowiedzi, bez chipów – zdanie o ankiecie w `#calc-status` i teksty przy trzech listach („na listach nr 1 i 2” zamiast „na obu listach”); treść = `podpowiedzList` w Node, zaznaczenia bez zmian, jedno ogłoszenie na zmianę (żadne bez zmiany treści), `#calc-status` jej nie powtarza, pusta – ukryta wizualnie i bez odstępu; zasada w opisie pola rodzajów (`aria-describedby`); 320 / 390 / 1440 px bez przewijania w poziomie, axe (WCAG 2.2 AA) w kalkulatorze, bez błędów JS; bez JS – brak podpowiedzi, zasada widoczna; od 22.12.2026 (D50 – zmiana celowa) treść z przyczyną i taryfą pełną, cena strony = `skladkaOc` z tych samych zabiegów, `#taryfa-powod` przy zabiegu z innej listy, a po weryfikacji także przy rodzajach z kilku list (nigdy przy wycenie indywidualnej); „Wykonuję…” bez pozycji a–h i więcej niż 8 osób – bez taryfy, od 22.12.2026 (Q11) ze zdaniem „…składkę ustala ERGO Hestia na podstawie ankiety.” przy więcej niż 8 osobach; samo dopisanie rodzaju nie obniża składki, wykonanie całej wskazówki – tak; `MAKIETA=` – inna kopia strony | `OK` (535 asercji; D50) |
| `oc/t_bez_dzialalnosci.js` | – (nowy, 21.12.2026, 00 Q14) | kalkulator OC na `makieta-v3.html` – pierwsze pytanie „Prowadzisz działalność gospodarczą?” i ścieżka „Nie” (oczekiwania z `taryfa-oc-beauty.json`, `oc_taryfa.py` i `zabiegi-oc-beauty.json`, nie z kodu strony): start – Tak / Nie (radio w fieldsecie z legendą) przed rodzajami, nic nie zaznaczone, opis wariantu ukryty, wynik jak dotąd; „Nie” – ukryte rodzaje, liczba osób, sumy, `#zab-podpowiedz` i `#zab-opis`, kwota od razu 350,00 zł (z ochroną prawną 442,00 zł), „Taryfa” = nazwa wariantu, opis wyliczenia, przycisk, „Co dalej?” bez APK, opis wariantu = `oc_taryfa.py` (nazwa, cena 350 zł / 50 000 zł, +92 zł → 442 zł, listy, lista nr 3, a–h, odesłanie z odnośnikiem `#kontakt`); pola gabinetu zaznaczone wcześniej – bez wpływu na wynik, adres i lead; wyszukiwarka – lista nr 3 z plakietką „poza wariantem”, po wyborze bez kwoty („Zabieg spoza wariantu”, `data-state="outside"`, „Zapytaj doradcę”, `#zab-wariant`, pasek ceny), lista nr 2 – kwota bez zmian, a–h – wycena indywidualna (zdanie o pustym wzorze ankiety zostaje), lista nr 3 + a–h – poza wariantem, usunięcie – nowy wynik w tym samym komunikacie; „Tak” ↔ „Nie” – stan pól gabinetu, kafelki, kwota; przewodnik (4 kroki / 1 krok, `poza`, jedno ogłoszenie na zmianę, żadne przy tej samej odpowiedzi, `#calc-status` nie powtarza `#zab-wariant`, cofnięcie ścieżki gabinetu bez odpowiedzi); klawiatura (strzałka w grupie); „Dla kogo” przy „Nie”; adres (`dzialalnosc=nie`, z `prawna=1`, `tak`, dawne odnośniki bez parametru – pasek ceny z kwotą, nieznana wartość, pola gabinetu przy „nie”); lead (pola, `OcCalcInput` – reguła wariantu z `lead-schema.ts`, zdanie, „co dalej”, lead idzie za kalkulatorem); bez JS; 320 / 360 / 390 / 1280 px – przewijanie w poziomie, Tak / Nie obok siebie, tekst bez przelewania, axe (WCAG 2.2 AA) przy 320 i 1280 px; zrzuty 390 i 1280 px (`ZRZUTY=`); sprawdzona 10 mutacjami makiety (README, Q14 (2/3)); od Q6 (21.12.2026) przy a–h i liście nr 3 panel wyniku bez kwoty i bez „stałej”, przy kwocie nota z warunkiem o ankiecie (od 22.12.2026 `SKLADKA_STALA_BEZ_DZIALALNOSCI`, po „Tak” – zdanie gabinetu; „Wykonuję…” bez pozycji a–h – bez kwoty wariantu; sprawdzone 2 mutacjami strony); od 22.12.2026 (D50) zabieg w adresie: „Nie” – 350 zł, „Tak” – taryfa pełna, przełączanie „Tak” ↔ „Nie” z wybranym zabiegiem | `OK` (173 asercje; D50) |
| `oc/calc_search_check.js [ścieżka makieta-v3.html]` | `tools/calc_search_check.js` | kalkulator OC: „mezo” → plakietka „Lista nr 2”, po wyborze żaden rodzaj nie jest zaznaczony, bez kwoty, chip; od 22.12.2026 (D50) z gabinetem kosmetycznym 980 zł, po usunięciu 500 zł; „ozono” → „Ozonoterapia, Lista nr 3” i chip „lista nr 3” (od 19.12.2026); „nici” → pozycja g) ankiety „Nici PDO, PLLA i PLA/CL” (od 21.12.2026 brzmienie Aneksu nr 5, Q5 a) i „Składka do indywidualnej wyceny”; dialog klauzuli (12 punktów), fokus po Esc | `OK` (przepisany w kroku 4) |
| `oc/test_zab.js` | `zab/test_zab.js` | kalkulator OC: wyszukiwarka (combobox: klawiatura, mysz, Esc, brak wyników – od 19.12.2026 bez zdania o liście podologicznej i bez linku `#zab-podologia`; „pedicure podolog” → „Lista nr 3”; „metaterapia” → „Mezoterapia (w PDF programu: »Metaterapia«)”, Q4; od 21.12.2026 – Q5 a: „zabiegi z uzyciem nici”, „zabiegi laserami”, „laserem ablacyjnym”, „technologie plasma” → pozycja a–h z dopiskiem „(dawne brzmienie: »…«)”, „toksyna” → „Toksyna botulinowa”, „hifu” → „HIFU”), chipy „Wybrane zabiegi” (bez wpływu na rodzaj; od 22.12.2026 – D50 – zabieg z listy nr 2 przy gabinecie kosmetycznym: 400 → 850 zł), pozycja a–h z wyszukiwarki, przekazanie do formularza, dialog klauzuli słowo w słowo, odnośnik z FAQ, bez JS; runda 2: odnośniki poza listą podpowiedzi, Tab zamyka listę bez aktywnej opcji, „zapytaj doradcę” ustawia temat OC, „laminowanie wlosow” → „Laminowanie włosów”; 1440 i 390 px | `OK` (weryfikacja, runda 2) |
| `oc/t_fix.js` | `zab/t_fix.js` | `oc-beauty.html`: filtr listy („klamra”, „manicure”, „kobido”…), skok do `#lista-2`, tabela taryfy, < 12 px, przewijanie w poziomie | raport (krok 3: „klamra” 0 – podologia bez pozycji; od 19.12.2026 „klamra” 2 – lista nr 3 poz. 16 i 27; „manicure” i „kobido” po 2 pozycje, `overflow 0`, `errors []`) |
| `oc/t_func.js` | `kontrola/oc/t_func.js` | `oc-beauty.html`: sekcje `.zlista` vs JSON (kolejność, numery, brzmienie, kotwice, „także na liście nr …”, bez `a.bp-termin`), od 21.12.2026 pozycje a–h = wyciąg Aneksu nr 5 pkt 2 (litera + brzmienie), opis źródła sekcji i filtr po dawnych brzmieniach („laserami”, „zabiegi z uzyciem toksyny”, „technologii hifu”, „osocza”, „toksyna” – Q5 a), bez JS cała lista i 53 dawne kotwice (`#grupa-1…4`, 38 slugów – także przywróconych pozycji, `metaterapia` i a–h w brzmieniu CRM, 11 slugów wycofanych), filtr („klamra” – lista nr 3 poz. 16 i 27, „metaterapia” – „Mezoterapia”, „manicure” 2, „kobido” 2, brak wyników bez zdania o liście podologicznej), przypis Q4, aliasy z JS, nagłówki, cele dotyku | `OK – listy = JSON (161 pozycji), 53 dawnych kotwic bez JS…` (przepisany w kroku 4, lista nr 3 – 19.12.2026, Q5 – 21.12.2026) |
| `oc/t_deeplink.js` | `kontrola/oc/t_deeplink.js` | `oc-beauty.html`: odnośnik `#slug` przy aktywnym filtrze – przewinięcie, czyszczenie filtra; od kroku 3 oba przypadki to aliasy (do 19.12.2026 slug wycofanej pozycji → `#podologia`, od 19.12.2026 dawny slug przywróconej g3-11 → poz. 27 listy nr 3; `zabiegi-z-uzyciem-nici-pdo` → g4-06); od 21.12.2026 dawny slug pozycji g) w brzmieniu CRM `zabiegi-z-uzyciem-nici-pdo-plla-i-pla-cl` → `li#nici-pdo-plla-i-pla-cl` (Q5 a); od 22.12.2026 (D50) link do wyceny na `makieta-v3.html` z zabiegiem z innej listy – 980 zł, to samo po przejściu na stronę OC i „Wstecz”, po usunięciu zabiegu 500 zł | raport, element w widoku (po płynnym przewinięciu); werdykt `OK` dla aliasu Q5 i linku D50 |
| `oc/t_main.js` | `kontrola/oc/t_main.js` | `oc-beauty.html` × szerokości × ruch: przewijanie w poziomie, konsola, zasoby, < 12 px, tafle, nagłówki, cele | `errs`, `fails`, `bad` puste |
| `oc/t_sweep.js` | `kontrola/oc/t_sweep.js` | `oc-beauty.html` 360–1440 px co 20 px, z JS i bez: przewijanie w poziomie, tekst < 12 px | `problemy: []` |
| `oc/cmp_klauzula.py` | `kontrola/cmp_klauzula.py` | klauzula na `oc-beauty.html` = `klauzula-ochrona-prawna.json` (tytuł, 12 punktów, wyliczenia; od 17.11.2026 z twardymi spacjami z `typografia.py`, inne encje – błąd) | `ROZNIC: 0` |
| `oc/links_faq.py` | `kontrola/links_faq.py` | linki między 4 stronami, FAQPage `oc-beauty.html` vs `snippets/schema-faq-oc-beauty.json` | FAQ zgodne od kroku 3 (snippet generuje `gen_oc_beauty.py`); „złe linki” to fałszywe trafienia (`?produkt=…`, szablon JS) |
| `dam-prace/run.js` (+ `expect.json`) | `kontrola-zab-1311/run.js` | filtr i pole „Zabiegi” w „Dam pracę”: wyniki wyszukiwania vs `expect.json` (bez powtórzeń – zabieg z obu list ma dwa checkboxy), sekcje list, chipy, licznik, okno, bez JS, 5 szerokości; stary adres z wycofanym id (`?zabieg=g3-18`, `?zabieg=g3-18&zabieg=g1-17`: filtr działa, chip z dopiskiem, ukryte pole, usunięcie chipa i „Wyczyść”), karta z wycofanymi id (nazwa z dopiskiem, klasa `zab-tag-wycofany`, z JS i bez) | `wszystkie asercje OK` (weryfikacja, runda 1: przypadki wycofanych id, liczba ogłoszeń z DOM zamiast stałej 6, etykiety „120 pozycji (100 zabiegów)”; krok 4: licznik z dopiskiem „· N ogłoszeń” po poprawce z 13.11, zabieg z obu list zaznaczony w obu sekcjach; krok 3: selektory `data-lista`, fraza „lipoliz”) |
| `dam-prace/expect.py` | `kontrola-zab-1311/expect.py` | tworzy `expect.json` z `zabiegi-oc-beauty.json` (zapis obok skryptu) | `expect.json` odtworzony z wersji 2 (krok 3) |
| `dam-prace/cmp_data.py` | `kontrola-zab-1311/cmp_data.py` | dane i checkboxy w `dam-prace.html` = JSON v2 i archiwum (listy, zabiegi, wycofane; sekcje lista-1, lista-2, lista-3 (podologia, Q1), ankieta; `nazwa_pdf` przy wyjątku Q4; `checked` w każdym wystąpieniu; chipy z wycofanymi na końcu) | `OK: dane 1:1` |
| `dam-prace/axe.js`, `contrast.js`, `keyboard.js`, `misc.js` | `kontrola-zab-1311/…` | axe (WCAG 2.2 AA), kontrast, ścieżka klawiatury, duplikaty `id` i limit 30 zabiegów | raport (`keyboard.js` od weryfikacji, runda 1: Tab do ostatniej sekcji list zamiast stałych 4× Tab – po kroku 3 sekcje są 3; przechodzi do końca, kod 0, 1440 i 390 px) |
| `dam-prace/verify.js`, `foot.js` | `kontrola-zab-1311b/…` | komunikaty filtra, stopka okna przy niskim oknie (fokus niezasłonięty) | raport, `errors: []` |
| `strefa/zakladki.js` | – (nowy, 16.11.2026) | „Zakładki w Strefie” – preferencja widoku salonu, nie kontrola dostępu (prośba zleceniodawcy 16.11.2026) w `strefa/panel.html`, `dam-prace.html` i `szkolenia.html`: ten sam skrypt w `<head>` i `<script src="zakladki.js">` na trzech stronach; przełączniki w „Ustawieniach” (`#zakladki`: `input type=checkbox role=switch` z etykietą, Tab + Spacja, klik w etykietę, stan tekstowy „Widoczna” / „Ukryta”, `aria-describedby` z opisem i informacją o aktywnych ogłoszeniach / nadchodzących zapisach, komunikat `aria-live`, widoczny fokus, wpis w „Historii konta” i w „Ostatnich zdarzeniach”); ukrycie pozycji menu (menu boczne, szuflada 390 px) i kafli na pulpicie właściciela i pracownika (kafle „Na skróty” bez pustych kolumn; u pracownika podpowiedź przy jednej ukrytej i pusty stan przy obu) na trzech stronach; informacja „Zakładka … jest ukryta w ustawieniach salonu” na początku aktywnego ekranu przy wejściu pod adres modułu (jedno zdanie „Moduł działa normalnie…”; **położenie w oknie pod paskiem przy wejściu z kotwicą ekranu – 9 adresów × 390 i 1280 px – i po zmianie ekranu na przewiniętej stronie; kotwice stanów w głębi ekranu (`data-trasa`: „Zamówienia i faktury”, kroki zamówienia i zapisu, stany po wysłaniu formularza – 11 adresów × 390 i 1280 px i zmiana ekranu) – informacja tuż przed kartą z celem, cel pod nią; zwykłe fragmenty (`#f-nowe`, `#sp-lista`) – informacja na początku ekranu, jak w produkcji**; potwierdzenie „… jest znowu widoczna” znika po zmianie ekranu) i „Pokaż zakładkę” (Enter, fokus na potwierdzeniu); zdania przy przełącznikach (ogłoszenie w moderacji osobno, zapisy salonu = „Zapisy zespołu”) z adnotacją „tylko wtedy, gdy…”; kontrakt formularzy bez JS (`formularz=zakladki` + zbiór `widoczne`; „Pokaż zakładkę” – `zakladka` + `widoczna`); globalny przełącznik „Szukam pracy” wyłączony (`?szukam=wylaczone`: „Praca – Dam pracę”, menu i historia bez „Szukam pracy”); synchronizacja z drugą kartą (zdarzenie `storage`); publiczna tablica, konto pracodawcy z rejestracji i profil organizatora bez zmian; stopka menu `dam-prace.html` w Strefie salonu z ukrytą „Pracą” – „Opiekun” zamiast skrótu do tablicy (konto pracodawcy – bez zmian); `?zakladki=bez-pracy`, `bez-szkolen`, `wszystkie` – parametr działa raz (stan zapisany, parametr usunięty z adresu z zachowaniem `?rola`, `?szukam` i kotwicy; po „Pokaż zakładkę” i F5 stan zostaje); wariant pracownika (`?rola=pracownik` i „Pulpit pracownika”: przełączniki tylko do odczytu, informacja bez przycisku, linki z rolą); bez JS (wszystko widoczne, informacje jako wzory); zablokowany `localStorage`; 7 szerokości 320–1440 px (przewijanie w poziomie, tekst ≥ 12 px, cele ≥ 24 px poza linkami w zdaniu); axe (WCAG 2.2 AA) na widokach z nowymi elementami (właściciel i pracownik) | `OK` (560 asercji; weryfikacja, runda 2) |
| `strefa/potwierdzenia.js` | – (nowy, 17.11.2026) | uwagi raportu 16 (rozdz. 3.3) w Strefie: akcje nieodwracalne w dwóch krokach (`details.mini`: Usuń konto, Usuń ogłoszenie, Zwróć 390,00 zł, Odbierz dostęp) i „Cofnij” przez 10 s (Zamknij, Usuń szkic, Zrezygnuj: fokus, przywrócenie stanu, czas stoi przy fokusie); licznik kodu `role="timer"` bez ogłoszeń co sekundę; błędy przy polach (`.field-error`, `aria-invalid`, `aria-describedby`, `role="alert"` przy Enter; widełki, liczba miejsc – 3 komunikaty, „Zgłoś nadużycie”, kod pocztowy 5 cyfr → 00-000); „Pobieranie…” bez kasowania sr-only; `aria-disabled` zamiast `disabled`; kotwice `#p-szkody` / `#p-archiwum` i adres po kliknięciu zakładki; filtry w adresie; ostrzeżenie przed utratą danych; teksty (druga osoba, strona czynna, cyfry, placeholdery z „…”, `spellcheck`, `autocomplete="off"`, `fieldset` „Adresaci”, h2); formaty `Intl` (1 234,50 zł, 3.12.2026); axe (WCAG 2.2 AA) na 4 stronach przy 320 i 1280 px; brak przewijania w poziomie 320–1440 px, także przy tytule z 85 znaków bez spacji | `OK` (289 asercji; integracja 17.11.2026) |
| `strefa/ankieta.js` | – (nowy, 21.12.2026, 00 Q5 c) | pusty wzór ankiety ERGO Hestii tylko po zalogowaniu: karta „Wzory dokumentów” w `strefa/panel.html` na pulpicie właściciela (`#wzory`) i pracownika (`#wzory-prac`) – nazwa pozycji, „Pusty wzór · PDF”, jeden odnośnik z `download` do pliku z `dokumenty-produktowe.json` (sha256, `dostep: strefa-klienta`), rozmiar w nazwie odnośnika = plik (KB), pobranie (zdarzenie `download`, nazwa i rozmiar), opis (kiedy potrzebna; wypełnienie i podpis pod osobistym linkiem, nie w Strefie), bez `data-zakladka` i bez `aria-live`; widoczna przy obu ukrytych zakładkach (właściciel i pracownik – obok pustego stanu), w widoku pracownika (`#pracownik`, `?rola=pracownik`) i bez JS; strony publiczne (12 plików, także `strefa/logowanie.html`, `dam-prace.html`, `szkolenia.html`) – w DOM żadnego odnośnika ani atrybutu z adresem pliku ankiety; kalkulator – `#ankieta-wzor` w `#ankieta-pozycje` za `#ankieta-info`, ukryte do „Wykonuję…”, potem widoczne, bez JS widoczne, jedyny odnośnik → `strefa/logowanie.html` (przejście działa), żaden region `aria-live` nie powtarza zdania; strona OC – `#ankieta-wzor` w nagłówku sekcji `#ankieta`; axe (WCAG 2.2 AA) i brak przewijania w poziomie przy 320 i 1280 px; od 22.12.2026 (00, Q11) zdanie kart także o więcej niż 8 osobach i zdanie w „Załóż konto” „…do indywidualnej wyceny OC.” (szyk celowy – „wycena indywidualna” to alias hasła słownika i generator terminów wstawiłby odnośnik) | `OK` (252 asercje) |
| `strony/t_glowna_stan.js` | – (nowy, 17.11.2026) | strona główna (`MAKIETA=` – inna kopia, od 21.12.2026): hero – wyłącznie OC gabinetu z taryfy, bez 350 zł i bez „stałej” (od 21.12.2026, Q14 (8), Q6), powrót „wstecz” bez bfcache (pageshow – OC, Tax – od 19.12.2026 z liczbą sporów, bo Tax nie ma wartości domyślnych, „co dalej”; od 21.12.2026 – Q14 – odpowiedź „Nie” po pageshow: kwota wariantu, pola gabinetu ukryte), odpowiedzi kalkulatorów w adresie (zapis, odtworzenie, nieznane wartości pomijane), zakładka w kotwicy, komunikat braku przy polu (`aria-describedby`), wysyłka formularza (stan wysyłania, błąd sieci, podziękowanie), długie dane przy 320 px | `OK` |
| `strony/t_v4_przewijanie.js [1 … 6]` | – (nowy, 27.12.2026) | strona główna v4 (`MAKIETA=` – inna kopia): 1. kliknięcie i dotknięcie odpowiedzi kalkulatora przy krawędzi okna nie przewija strony (5 rozmiarów okna, 220 prób, także „Nie” → „Tak” i pozycja ankiety, które odsłaniają treść pod sobą); 2. Tab i Shift+Tab przez całą stronę – obrys fokusu nieucięty i niezasłonięty nagłówkiem ani paskami (5 rozmiarów, 3 stany), a w 8 małych oknach nazwa każdej karty ubezpieczenia widoczna; 3. bez skryptu – strona przewija się po wyborze sekcji z menu; 4. dotyk nie przechodzi przez nagłówek; 5. wydruk; 6. domyślna czcionka przeglądarki 125–200% na telefonie: nic poza oknem, kwoty i godziny niezłamane, taryfa czytelna, klauzula ma miejsce do czytania. Bez numerów uruchamia wszystkie części, ok. 6 min; część 2 trwa najdłużej, więc można ją puścić osobno | `OK` |
| `strony/t_axe_strony.js` | – (nowy, 17.11.2026) | 9 stron publicznych: axe (WCAG 2.2 AA) przy 320 i 1280 px, przewijanie w poziomie przy 320–1440 px (od 22.12.2026 także przy 320 px z ograniczonym ruchem i otwartymi wszystkimi `<details>` – żaden tekst poza oknem, z próbą kontrolną na stronie OC), błędy JS, jeden H1, Z1 (hero podstron = 1 ekran, panel ≥ 24 px nad dołem okna), Z2 (przycisk w 1. ekranie 320×640 i 390×844), Z3, Z29, Z37 (także H1 podstron jednym rozmiarem), Z8–Z10 (sekcje 1 albo 2 ekrany przy 1440×900, 1280×900, 1366×768 i 1536×864, poza hero i K6; przy 1280×720 i 1024×768 1 / 2 ekrany albo `"n"`; zawsze przycięty padding ≤ 96 px, K6 – `"n"`; H2 sekcji 2-ekranowej w pierwszej połowie ekranu; `.chapter-no` w obrysie sekcji – rundy 2 i 3) | `OK` (runda 3) |
| `strony/typografia_stron.py` | – (nowy, runda 3 weryfikacji 17.11.2026) | 14 stron (9 publicznych z `design-preview.html`, 4 Strefy i od 27.12.2026 strona główna v4) są punktem stałym `typografia.html()`: treść `<body>` poza komentarzami, `<script>`, `<style>`, `<svg>`, `<textarea>` i `<pre>` bez zmian po przepuszczeniu (także bloki generowane) | `OK (14 stron)` |
| `strony/k4_seo_links.js` | `kontrola/tech/k4_seo_links.js` | 4 strony: JSON-LD, FAQPage = widoczne FAQ, linki i kotwice, odwołania `id`, brak adresów `/w/` | raport; 1 uwaga na stronę: pusty `#` „Więcej w słowniku” (szablon dymka) |
| `check_v4.py [--plik PLIK]` | – (nowy, 26.12.2026) | strona główna v4 względem v3, bez przeglądarki: aktualność (`gen_v4.py --check`), `id`, adresy, pola formularza, teksty i skrypty takie jak w v3. Pary na strukturze strony: ubezpieczenie (nazwa, partner, opis, cena, adresy, `data-produkt`), zawód (nazwa, `data-rodzaj`, zabiegi, kwota z taryfy), etykieta i kwota, link i jego adres, pole i etykieta. `<head>` (tytuł, meta, canonical, bez `noindex`), poziomy nagłówków, atrybuty dostępności i formularza, dozwolone domeny, style tylko z tokenów, bez tekstu dopisanego w CSS i bez ukrywania informacji RODO, zgód i informacji o agencie. Dozwolone różnice są na zamkniętych listach na początku skryptu | `check_v4: OK` |
| `check_v4.py --mutacje` | – (nowy, 26.12.2026) | ta sama kontrola na kopiach w pamięci z celowo wstawionymi błędami, np. zamienione kwoty, dopisany `noindex`, ukryta informacja RODO. Każdy błąd ma być wykryty; nowa kontrola wymaga nowej mutacji. Trwa ok. 10 s | `86 z 86 wykrytych` |

Na stronie głównej v4 działają też `oc/t_kalkulator.js`, `oc/t_przewodnik.js`, `oc/t_przewodnik_tax.js`, `oc/t_podpowiedz_list.js`,
`oc/t_bez_dzialalnosci.js`, `oc/t_deeplink.js` (część o kalkulatorze) i `strony/t_glowna_stan.js`. Plik wskazuje zmienna `MAKIETA`,
bez niej testy otwierają v3:

```bash
MAKIETA=docs/koncepcja/design/v4/index.html node narzedzia/makiety/kontrola/oc/t_kalkulator.js
```

Działanie strony jest sprawdzane tak samo jak na v3. Tam, gdzie v4 ma inny układ, skrypt sam rozpoznaje wersję strony.
Po zmianie `makieta-v3.html` albo plików `v4/` uruchom te testy na obu stronach.

Kontrole przepisane w kroku 4 (rozdz. 7): `oc/t_func.js` (sekcje `.zlista` vs `listy`, 18 aliasów, `#grupa-1…4` także bez JS),
`oc/calc_search_check.js` i `oc/test_zab.js` (nowy kalkulator), nowy `oc/t_kalkulator.js` (49 przypadków); `slownik/test_slownik.js`
liczy hasła z `slownik.json` (wcześniej na sztywno 95). W kroku 3 dostosowane do list
w wersji 2: `dam-prace/*` (selektory `data-lista`, `expect.json`, `cmp_data.py`, `run.js`), `oc/t_fix.js`.

`slownik/e_static.py` (dawniej `kontrola-slownik-tech2/e_static.py`) – statyczna kontrola słownika i oznaczeń na 11 stronach:
JSON-LD wszystkich stron się parsuje, `DefinedTerm` = `slownik.json`, dane dymków = oznaczenia, oznaczenia tylko w `<p>`/`<li>` w `<main>`,
poza zakazanymi przodkami, elementami ukrytymi i przykładami (`data-przyklad="tak"`); link „Słownik pojęć” w stopce i szufladzie; linki
i kotwice. Stan: `PROBLEMÓW: 0` (po integracji 15.11.2026). Wymaga `bs4` i `lxml` (pakiety systemowe Pythona).

### Nieprzeniesione (wycofane 14.11.2026)

Kryterium: przenoszone są kontrole, które działają na dzisiejszych stronach i są potrzebne w kolejnych krokach planu
(rozdz. 7 i uwaga K18) albo dają werdykt (lista błędów) dla stron, których plan dotyczy. Pozostałe zostały w katalogu sesji:

- `tools/check_zabiegi.py` – starszy schemat danych, 356 błędów na obecnym JSON, plan (rozdz. 7) przewiduje usunięcie;
  `tools/build_cf.py` – to samo co `narzedzia/podglad-cloudflare/build.py` (różnią się tylko ścieżki `REPO`/`OUT`);
  `tools/build_preview.py` i `tools/check_preview.js` – dawny podgląd jako Artifact (3 produkty), zastąpiony podglądem na Cloudflare;
  `tools/header_shot.js`, `ledger_shot.js`, `logo_check.js` – zrzuty.
- `slownik/test_szer_slownik.js` – starsza kopia `test_slownik.js` (przegląd szerokości to dziś `test_slownik.js szer`).
- Kalkulator OC na `makieta-v3.html` (przegląd 12.11, przed `a82d8b1`): `kontrola/a_combobox.js` (czerwony: po Tab fokus przechodzi
  do „Wszystkie zabiegi”, lista zostaje otwarta), `kontrola/b_dialog.js` (czerwony: Tab z ostatniego elementu natywnego `<dialog>` wychodzi
  do przeglądarki – zachowanie Chromium), `kontrola/tech/t_fix_search.js`, `kontrola/tech/t_all.js` i pozostałe sondy z `kontrola/`
  i `kontrola/tech/` (zrzuty, piksele, pomiary, wersje `k4_all`/`k4_nojs` – część nojs się przerywa). Kalkulator przebudowuje krok 4;
  dialog klauzuli i wyszukiwarkę sprawdzają `oc/test_zab.js` i `oc/calc_search_check.js`, szerokości i błędy JS – `slownik/test_slownik.js szer`.
- `oc-beauty.html`: `kontrola/oc/gen_dry.py` (zastąpiony przez `gen_oc_beauty.py --check`), `t_shots.js`, `fonts_probe.js`, `t_perf.js`,
  `t_contrast.js` + `contrast.py`, `t_menu.js` (raporty, zrzuty), `t_obscured.js`/`t_obscured2.js` (fałszywe trafienia przy płynnym przewijaniu),
  `kontrola/klauzula_obie.py` (zawsze „różne” przez podpisy wokół klauzuli; klauzulę pilnują asercje generatorów i `oc/cmp_klauzula.py`),
  `kontrola/cmp_ld.py`, `html2txt.py` (pomocnicze), `zab/t_head.js`, `measure.js`, `opt.js`, `overflow.js`, `turbo/*.js`
  (`test_oc.js` powiela `oc/t_func.js` i `oc/t_deeplink.js`; reszta to pomiary i zrzuty; `script-backup.js` to skrypt przepływu, nie test).
- `kontrola-zab-1311/short*.js`, `shot2.js`, `wide.js` – zrzuty i próby poprawek CSS.
- `slownik-review/*.py` poza `anchors.py` – raporty z przeglądu treści słownika (część na zrzucie tekstów `texts.json`).
- `kontrola-slownik-tech/`, `kontrola-slownik-tech2/` (poza `e_static.py`) – przegląd dostępności słownika 13.11; wnioski są w
  `slownik/test_poprawki.js`, część skryptów działa na kopiach stron (`sb/`, `sb_base/`, `sb_nojs/`).
- `kontrola-om/` (opieka medyczna), `kontrola-szkpay2/` (płatności za szkolenia), `kontrola123/`, `kontrola123fix/` (ulepszenia 1+2+3) –
  przeglądy z raportami do oceny ręcznej, część wymaga serwera HTTP na stałym porcie; `kontrola-om/k1.js` przerywa się na dzisiejszej stronie.
