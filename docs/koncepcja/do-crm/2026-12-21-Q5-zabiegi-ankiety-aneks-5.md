# Zmiana dla CRM: pozycje a–h (zabiegi wymagające ankiety) w brzmieniu Aneksu nr 5 i wariant bez działalności gospodarczej (Q5, Q14)

| | |
|---|---|
| Dla | zespołu CRM Aura Expert (repozytorium `crmaura`) |
| Data | 21.12.2026 |
| Źródło decyzji | zleceniodawca, 21.12.2026; rejestr decyzji portalu: `docs/koncepcja/00-koncepcja-portalu-beautypolisa.md`, Q5 i Q14 (tabela pytań OC po Aneksie nr 5) |
| Źródło treści | Aneks nr 5 do Programu nr WA50/003353/24/A (z dniem 06.11.2026), PDF przekazany przez zleceniodawcę 21.12.2026. PDF nie jest w repozytorium portalu (podpis i pieczęć imienna pracownika ubezpieczyciela – dane osobowe); wierny wyciąg treści: `docs/koncepcja/snippets/aneks-5-wa50-003353-24-a.json` (z sha256 PDF) |
| Stan kodu CRM, do którego odnosi się ten opis | `crmaura` @ `e01fbfb` (11.11.2026) – stałe `ZABIEGI_ANKIETA`, `ZABIEGI_ANKIETA_DAWNE`, `ZABIEGI_ANKIETA_PODSTAWA` w `src/lib/renewals/program.ts` |
| Stan portalu | strony pokazują pozycje a–h w brzmieniu Aneksu nr 5; lead do CRM nadal niesie dotychczasowe brzmienie `ZABIEGI_ANKIETA` (pole `nazwa_crm` w `snippets/zabiegi-oc-beauty.json`) |

Plik możesz w całości wkleić jako zadanie do sesji pracującej na repozytorium `crmaura`.

## 1. Co zmienić: `ZABIEGI_ANKIETA` = Aneks nr 5 pkt 2 lit. a–h

Aneks nr 5 pkt 2: „Aktualizuje się listę zabiegów podlegającą indywidualnej ocenie na:” – osiem pozycji a–h. Zleceniodawca zdecydował (21.12.2026), że portal pokazuje je 1:1 z Aneksem (litera + brzmienie), tak jak listy zabiegów nr 1–3. CRM ma dziś te same zabiegi w innym, dłuższym brzmieniu. Prośba: zmienić `ZABIEGI_ANKIETA` na brzmienie Aneksu, a dotychczasowe brzmienia przenieść do `ZABIEGI_ANKIETA_DAWNE`.

| Lit. | Dziś w CRM (`ZABIEGI_ANKIETA`) – portal wysyła to w leadzie | Aneks nr 5 pkt 2 – nowe `ZABIEGI_ANKIETA` |
|---|---|---|
| a | Zabiegi z użyciem wypełniaczy na bazie kwasu hialuronowego | Wypełniacze na bazie kwasu hialuronowego |
| b | Zabiegi lipolizy iniekcyjnej | Lipoliza iniekcyjna |
| c | Zabiegi z użyciem fibryny, osocza bogatopłytkowego i wypełniaczy autologicznych | Fibryna, osocze bogatopłytkowe, wypełniacze autologiczne |
| d | Zabiegi urządzeniami opartymi na technologii HIFU (skupiona wiązka fal ultradźwiękowych o dużym natężeniu) | HIFU |
| e | Zabiegi z użyciem urządzeń wykorzystujących technologię PLASMA | Plasma |
| f | Zabiegi laserami ablacyjnymi i frakcyjno-ablacyjnymi | Lasery ablacyjne i frakcyjno-ablacyjne |
| g | Zabiegi z użyciem nici PDO, PLLA i PLA/CL | Nici PDO, PLLA i PLA/CL |
| h | Zabiegi z użyciem toksyny botulinowej | Toksyna botulinowa |

- Kolejność a–h jak w Aneksie (ta sama co dziś w `ZABIEGI_ANKIETA`).
- Lit. h w Aneksie kończy się przecinkiem („Toksyna botulinowa,”) – to znak końca wyliczenia, nie część nazwy. Portal pisze „Toksyna botulinowa” bez przecinka i tego samego brzmienia oczekuje od CRM.
- `ZABIEGI_ANKIETA_DAWNE`: dopisać 8 par „dzisiejsze brzmienie → nowe brzmienie” (kolumny tabeli), a trzy wpisy, które już tam są (brzmienia sprzed Aneksu nr 5: „Zabiegi z użyciem osocza bogatopłytkowego”, „Zabiegi z użyciem nici PDO”, „Zabiegi laserem ablacyjnym”), przepiąć na nowe brzmienie lit. c, g i f – tak, żeby każde dawne brzmienie prowadziło do jednego bieżącego.
- `ZABIEGI_ANKIETA_PODSTAWA` („Aneks nr 5 z 06.11.2026 r.”) bez zmian – data i podstawa zgadzają się z Aneksem.
- Do sprawdzenia w CRM: gdzie jeszcze CRM porównuje lub wyświetla te nazwy (walidacja ankiety, wniosek, PDF wniosku i ankiety, szablony e-maili, zapisane szkice i wnioski z dawnymi brzmieniami). Wzór ankiety ERGO Hestii się nie zmienił (zleceniodawca 21.12.2026: „w ankiecie nie zmieniło się nic, poza uszczegółowieniem opisów procedur”) – jeśli PDF ankiety w CRM bierze pozycje z `ZABIEGI_ANKIETA`, trzeba zdecydować, czy pokazuje brzmienie Aneksu (jak portal), czy brzmienie wzoru – decyzja zleceniodawcy. Portal od 21.12.2026 (00, Q5 c) udostępnia pusty wzór ankiety (ten sam PDF wzoru, `ankieta-oceny-ryzyka-wa50-003353-24-a.pdf`; kopia do publikacji bez metadanych autora) **tylko po zalogowaniu w Strefie Klienta** (każde aktywne konto Strefy) – do wglądu; wypełnianie, podpis i odpowiedzi zostają w osobistym linku CRM, portal ich nie zbiera. Gdy CRM zmieni wzór ankiety, portal potrzebuje nowego pliku (sha256 do `snippets/dokumenty-produktowe.json`).

## 2. Portal do czasu zmiany w CRM wysyła dotychczasowe brzmienie

CRM bez komunikatu pomija nazwy spoza `ZABIEGI_ANKIETA`. Dlatego portal:

- pokazuje na stronach brzmienie Aneksu (pole `nazwa` w `snippets/zabiegi-oc-beauty.json`),
- w leadzie OC (`zabiegi_ankieta[]`, 14 §4.4) wysyła dotychczasowe brzmienie CRM (pole `nazwa_crm` – serwer portalu zamienia identyfikatory `g4-xx` z formularza na `nazwa_crm`),
- kontrola `narzedzia/makiety/check_zabiegi_pdf.py --crm KATALOG` porównuje `nazwa_crm` z `ZABIEGI_ANKIETA`, a `dawne_nazwy` z `ZABIEGI_ANKIETA_DAWNE`.

Kolejność wdrożenia (żaden lead nie może zginąć):

1. CRM wdraża nowe `ZABIEGI_ANKIETA` razem z mapą `ZABIEGI_ANKIETA_DAWNE`, która przyjmuje dzisiejsze brzmienia (lead z portalu dalej przechodzi).
2. Zespół CRM daje znać portalowi (commit lub wersja).
3. Portal usuwa pole `nazwa_crm` (dotychczasowe brzmienia przechodzą do `dawne_nazwy`), aktualizuje kontrolę Q5 w `check_zabiegi_pdf.py` i od tej chwili wysyła brzmienie Aneksu.

Kryteria odbioru po stronie CRM:

- lead z dzisiejszym brzmieniem (kolumna 2) i lead z brzmieniem Aneksu (kolumna 3) dają we wniosku te same zaznaczone pozycje a–h i wycenę indywidualną;
- stare wnioski i szkice z brzmieniami sprzed Aneksu nr 5 i z dzisiejszymi brzmieniami otwierają się z poprawnie zaznaczonymi pozycjami;
- `check_zabiegi_pdf.py --crm KATALOG --wymagaj-crm` po stronie portalu przechodzi po kroku 3.

## 3. Aneks nr 5 pkt 3 – wariant bez działalności gospodarczej (czeka na taryfę)

Aneks nr 5 pkt 3: „Rozszerza się wariant ubezpieczenia dla kosmetyczek/kosmetologów nieprowadzących działalności gospodarczej o listę zabiegów dla kosmetyczek/kosmetologów nr 2.”

Zleceniodawca wybrał (21.12.2026) pełny wariant w kalkulatorze portalu i przekaże taryfę. **Do tego czasu portal nic nie zmienia** – nie pokazuje wariantu ani cen (00, Q14). Do CRM dziś nie trafi żaden lead tego wariantu. Pytania do zespołu CRM (14, C17):

- czy CRM obsługuje dziś wariant dla osób bez działalności gospodarczej (APK, wniosek, certyfikat) – `RODZAJE_GABINETU` zna tylko rodzaje działalności gabinetu;
- jakim kluczem portal ma oznaczać taki lead (rodzaj działalności, osobny produkt czy pole wariantu), żeby doradca przeniósł go do CRM bez tłumaczenia;
- skąd CRM weźmie taryfę wariantu (ta sama, którą zleceniodawca przekaże portalowi – stałe muszą być wspólne, jak dziś `taryfa-oc-beauty.json` = `program.ts`).

Dane, o które portal prosi zleceniodawcę (00, Q14): kto kwalifikuje się do wariantu, składki według sum gwarancyjnych, ochrona prawna, zakres list nr 1 i 2 (i czy lista nr 3 oraz pozycje a–h), liczba osób, dokumenty (warunki / OWU wariantu, zakres na certyfikacie).

## 4. Publiczny adres pustego wzoru ankiety w CRM (00, Q5 c) – do decyzji zleceniodawcy

Zleceniodawca zdecydował (21.12.2026, 00 Q5 c), że pusty wzór ankiety ERGO Hestii jest do pobrania **tylko po zalogowaniu**. Portal tak to wdrożył: plik leży w prywatnym kubełku i jest wydawany przez podpisany URL po sprawdzeniu sesji, a strony publiczne go nie linkują (kontrola `narzedzia/makiety/kontrola/check_oc_spojnosc.py`, część H – także publiczny adres CRM niżej).

CRM publikuje jednak ten sam pusty formularz pod stałym, publicznym adresem `https://pliki.auraexpert.pl/media/beautypolisa/ankieta-oceny-ryzyka.pdf` (`crmaura/src/lib/server/plikiPubliczne.ts:28-37` i `:55`; opis w `docs/koncepcja/snippets/dokumenty-produktowe.json`, wpis ankiety, pole `zrodlo_url_publiczny`). Dopóki ten adres jest publiczny, ograniczenie „tylko po zalogowaniu” działa tylko w portalu – każdy, kto zna adres, pobierze wzór bez logowania.

Do decyzji zleceniodawcy (portal nie zmienia niczego w CRM):

- czy adres w CRM zostaje publiczny (np. bo CRM wysyła go w e-mailach albo w osobistym linku `/w/<kod>`), czy wzór ma być wydawany tylko w osobistym linku (i w Strefie Klienta portalu) – wtedy CRM wyłącza publiczny adres albo wydaje plik po sprawdzeniu sprawy;
- jeśli adres zostaje – czy plik w CRM ma metadane bez danych osobowych (pole autora i XMP; portal publikuje kopię bez nich, 13/dokumenty-produktowe.md, „Metadane”).

Portal tego adresu nie linkuje i nie przepisuje go do stron ani do `llms.txt`.
