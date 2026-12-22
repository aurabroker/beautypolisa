# Zmiana dla CRM: wariant OC dla kosmetyczek/kosmetologów nieprowadzących działalności gospodarczej (Q14)

| | |
|---|---|
| Dla | zespołu CRM Aura Expert (repozytorium `crmaura`) |
| Data | 21.12.2026 |
| Źródło decyzji | zleceniodawca, 21.12.2026; rejestr decyzji portalu: `docs/koncepcja/00-koncepcja-portalu-beautypolisa.md`, Q14 (tabela pytań OC po Aneksie nr 5) |
| Źródło treści | Aneks nr 5 do Programu nr WA50/003353/24/A (z dniem 06.11.2026), pkt 3 – wierny wyciąg: `docs/koncepcja/snippets/aneks-5-wa50-003353-24-a.json` (PDF poza repozytorium portalu) |
| Stan kodu CRM, do którego odnosi się ten opis | `crmaura` @ `e01fbfb` (11.11.2026) – `src/lib/renewals/program.ts`: `RODZAJE_GABINETU`, `LICZBA_OSOB`, `SUMY`, `KATEGORIE`, `OCHRONA_PRAWNA_SKLADKA`, `OCHRONA_PRAWNA_LIMIT`, `ZABIEGI_LISTY`, `ZABIEGI_ANKIETA`; wariantu bez działalności gospodarczej w CRM nie ma |
| Stan portalu | dane i wycena wariantu są gotowe (`snippets/taryfa-oc-beauty.json` → `bez_dzialalnosci`, `snippets/oc-skladka.js` – `skladkaOc` z `dzialalnosc: 'nie'`), lead OC niesie wariant (`snippets/lead-schema.ts` – `variant`), cennik i polisy w bazie portalu znają wariant (`snippets/schema.sql`, `snippets/strefa-klienta.sql`); kalkulator z pierwszym pytaniem (adres `?dzialalnosc=tak` / `?dzialalnosc=nie`, pole leada `dzialalnosc` → `OcCalcInput.variant`) i treści stron (strona OC, `llms.txt`, słownik, Strefa Klienta) – gotowe 21.12.2026 (etapy 2 i 3; poprawki po weryfikacji: ścieżka zakupu na stronach obiecuje e-mail z linkiem do APK i wniosku tylko przy OC gabinetu, w wariancie – kontakt doradcy); formularze z wariantem czekają na etap A po stronie CRM (punkt przyjęcia – 14 P1-13) |

Plik możesz w całości wkleić jako zadanie do sesji pracującej na repozytorium `crmaura`. Zastępuje p. 3 briefu `2026-12-21-Q5-zabiegi-ankiety-aneks-5.md` (tam były pytania sprzed przekazania taryfy).

## 1. Decyzje zleceniodawcy (21.12.2026)

Aneks nr 5 pkt 3: „Rozszerza się wariant ubezpieczenia dla kosmetyczek/kosmetologów nieprowadzących działalności gospodarczej o listę zabiegów dla kosmetyczek/kosmetologów nr 2.”

| # | Pytanie | Odpowiedź zleceniodawcy |
|---|---|---|
| 1 | Wariant w kalkulatorze OC | „Pełny wariant – podam taryfę” |
| 2 | Składka | „350 zł rocznie, suma gwarancyjna 50.000 zł” – jedna składka i jedna suma gwarancyjna (bez wyboru sumy) |
| 3 | Ochrona prawna | „mogą dokupić do tych 350 zł”, doprecyzowane: „Jak w OC gabinetu: 92 zł” – ta sama klauzula ochrony prawnej, limit 100.000 zł, dopłata 92 zł; razem 442 zł |
| 4 | Zabiegi | „Listy nr 1 i 2” – zabiegi z list nr 1 i 2 są objęte; lista nr 3 (podologia) nie jest objęta; pozycje a–h (Aneks nr 5 pkt 2, zabiegi wymagające ankiety ERGO Hestii) – jak w OC gabinetu: ankieta i wycena indywidualna zamiast kwoty |
| 5 | Miejsce | „Pierwsze pytanie” – kalkulator zaczyna się od pytania „Prowadzisz działalność gospodarczą?” (Tak / Nie); „Nie” ukrywa rodzaje działalności, liczbę osób i sumy i od razu pokazuje cenę |

Wariant roboczy portalu (wniosek z decyzji, **nie** decyzja zleceniodawcy – 00, Q14): wariant dotyczy jednej osoby – ubezpieczonej kosmetyczki/kosmetologa – więc bez pytania o liczbę osób i bez dopłaty za 6–8 osób; nazwa wariantu słowami Aneksu, bez dodatkowych warunków kwalifikacji.

Kwota: `round2(350 + (ochrona prawna ? 92 : 0))` – 350,00 zł albo 442,00 zł. Opis w formacie CRM (portal: `skladkaOc(…).opisCrm`): „Wariant ubezpieczenia dla kosmetyczek/kosmetologów nieprowadzących działalności gospodarczej, suma 50.000 zł: 350 zł” i „…: 350 zł, +92 zł ochrona prawna”.

## 2. Co CRM musi przyjąć

| Obszar | Dziś w CRM | Potrzebne dla wariantu |
|---|---|---|
| Stałe (`program.ts`) | `KATEGORIE` (3 taryfy gabinetu), `SUMY` 100 000 / 200 000 / 300 000 zł, `DOPLATA_6_8_OSOB` | osobna stała wariantu – składka 350 zł, jedna suma 50.000 zł, listy zabiegów nr 1 i 2, bez dopłaty za 6–8 osób; ochrona prawna z istniejących `OCHRONA_PRAWNA_SKLADKA` (92) i `OCHRONA_PRAWNA_LIMIT` (100.000) i ta sama klauzula (`KLAUZULA_OCHRONY_PRAWNEJ`) – bez kopii tych liczb. Wartości = `docs/koncepcja/snippets/taryfa-oc-beauty.json` → `bez_dzialalnosci` (stałe wspólne, jak dziś taryfa gabinetu = `program.ts`) |
| APK (`KrokApk.svelte`, `APK_PYTANIA`, `waliduj_apk`) | pytania o rodzaje działalności i liczbę osób – wymagane | pierwsze pytanie „Prowadzisz działalność gospodarczą?”; przy „Nie” bez pytań o rodzaj i liczbę osób, a `waliduj_apk` nie może ich wtedy wymagać. Odpowiedź „Tak” – ścieżka gabinetu bez zmian |
| Wniosek i wycena (`wycenaNowej`, `skladkaProgramu`, `stan.svelte.ts` – `skladkiSum`) | kafelki sum 100 000–300 000 zł, kategoria z `kategoriaZRodzajow` | jedna suma 50.000 zł (bez kafelków sum gabinetu), bez kategorii taryfy gabinetu; ochrona prawna do zaznaczenia jak dziś; pozycje a–h (`ZABIEGI_ANKIETA`) – cała składka do wyceny indywidualnej, ten sam powód („zabiegi wymagające ankiety podlegają ocenie ubezpieczyciela”) |
| Zabiegi (`ZABIEGI_LISTY`, „Zabiegi z innej listy programu”) | listy nr 1 i 2 dla gabinetu | w wariancie – zabiegi z list nr 1 i 2; zabieg z listy nr 3 (podologia) – poza wariantem (portal pokazuje stan „poza wariantem” bez kwoty i kieruje do doradcy) |
| Certyfikat, PDF wniosku, e-maile (`renewalDocs.ts` – `wariantySum`) | zakres = kategoria gabinetu | zakres na certyfikacie wariantu – **otwarte** (00, Q14 (6)); CRM nie może drukować kategorii gabinetu dla tej polisy |
| Import polis i przekaz do Strefy Klienta (12 §5.2, `policyImport/wniosek.ts`) | polisa = rodzaje + kategoria + suma 100 000–300 000 zł | polisa wariantu: `oc_wariant = 'bez_dzialalnosci'`, suma 50.000 zł, bez rodzajów, kategorii i liczby osób (`snippets/strefa-klienta.sql`, `client_policies` – CHECK `client_policies_oc_wariant`); każda inna polisa OC – `oc_wariant = 'gabinet'` |

## 3. Lead z portalu do czasu wdrożenia w CRM

CRM wariantu nie zna, a z leadem OC postępuje tak (14 §4.4–4.5): `dane` trafiają do `crm_wnioski_portalu.dane` (jsonb, widoczne na karcie zgłoszenia w panelu, P1-4), a wartości spoza list CRM (`RODZAJE_GABINETU`, `SUMY`, `ZABIEGI_ANKIETA`) CRM **bez komunikatu pomija** przy przenoszeniu do APK i wniosku. Gdyby portal wysłał lead wariantu jak lead gabinetu (pusty rodzaj, suma 50.000 zł), doradca zobaczyłby niepełny lead gabinetu i mógłby założyć APK gabinetu – inna polisa i inna składka. Dlatego lead wariantu (`calc.variant = "bez_dzialalnosci"`, 14 §4.4):

- niesie: `wariant: "bez_dzialalnosci"`, `suma: 50000`, `ochrona_prawna`, `zabiegi_ankieta[]` (brzmienie `ZABIEGI_ANKIETA` – pole `nazwa_crm`, jak dziś), `zabiegi[]` (nazwy pozycji z list nr 1–3, informacyjnie), `skladka_taryfowa` (350.00 albo 442.00; brak przy wycenie indywidualnej i przy zabiegu z listy nr 3), `powod_wyceny_indywidualnej` (`survey_procedures` albo `outside_variant`), `opis_wyceny` (opis w formacie CRM z p. 1), `cennik_wersja`;
- **nie** niesie kluczy `rodzaje`, `osoby` i `kategoria` – żeby nic nie wyglądało na lead gabinetu;
- niesie `notatka_dla_doradcy` – stałe zdanie bez danych osobowych, widoczne na karcie zgłoszenia: „{opis_wyceny} (Aneks nr 5 pkt 3). CRM nie obsługuje jeszcze tego wariantu – nie zakładaj APK gabinetu; skontaktuj się z klientem.” Przy wycenie indywidualnej albo zabiegu z listy nr 3 zamiast `{opis_wyceny}`: „Wariant ubezpieczenia dla kosmetyczek/kosmetologów nieprowadzących działalności gospodarczej, {powód}” (powód: „zabiegi wymagające ankiety podlegają ocenie ubezpieczyciela” albo „zabieg z listy nr 3 poza wariantem”);
- trafia jako zgłoszenie OC (`produkt = oc-beauty` → zainteresowanie `oc`, 14 §4.5) z zadaniem dla opiekuna – jak każdy lead z portalu.

Wymaganie dla punktu przyjęcia (14 P1-1, P1-4; P1-13): **nie odrzucać** `dane` z kluczem `wariant` ani bez kluczy `rodzaje` / `osoby` (żadnego `422 dane.wariant` dla OC) – lead wariantu ma się zapisać w `crm_wnioski_portalu.dane` i dać zadanie dla opiekuna. Jeśli punkt przyjęcia waliduje `dane` OC listą dozwolonych kluczy, dopisać `wariant`, `opis_wyceny`, `notatka_dla_doradcy`. Do czasu wdrożenia wariantu w CRM doradca obsługuje taki lead poza ścieżką APK (jak – decyzja zleceniodawcy i zespołu CRM, 00 Q14 (7)).

## 4. Kryteria odbioru

Etap A – przed startem formularzy portalu (razem z P1 z 14 §4.7):

- lead OC z `wariant: "bez_dzialalnosci"` bez `rodzaje` i `osoby` zapisuje się w `crm_wnioski_portalu.dane`, zadanie dla opiekuna powstaje, notatka i opis wyceny są widoczne na karcie zgłoszenia; ten sam lead nie zakłada automatycznie APK gabinetu;
- lead gabinetu (bez klucza `wariant` albo z `wariant: "gabinet"`) – jak dotąd.

Etap B – wdrożenie wariantu w CRM:

- APK: „Nie” na pytanie „Prowadzisz działalność gospodarczą?” – bez pytań o rodzaj działalności i liczbę osób, walidacja przechodzi; „Tak” – jak dziś;
- wniosek: 350,00 zł; z ochroną prawną 442,00 zł; suma 50.000 zł bez wyboru; pozycja a–h – wycena indywidualna; zabieg z listy nr 3 – niedostępny w wariancie;
- wyniki ścieżki gabinetu bez zmian (`program.test.ts` – dotychczasowe przypadki);
- po stronie portalu `narzedzia/makiety/check_zgodnosc_crm.py --crm KATALOG` (punkt 5): dziś wypisuje wariant jako „BRAK W CRM”; gdy w `program.ts` pojawi się wariant, kontrola zgłasza to jako błąd – portal porównuje wtedy stałe CRM z `taryfa-oc-beauty.json` → `bez_dzialalnosci` (`w_crm: true`).

## 5. Kolejność wdrożenia (żaden lead nie może zginąć)

1. Portal (21.12.2026, etap 1): dane, wycena, kontrakt leadu i baza – gotowe; wariant w leadzie jak w p. 3.
2. CRM: punkt przyjęcia przyjmuje `dane.wariant` i lead bez `rodzaje` / `osoby` (etap A) – **przed** startem formularzy portalu z kalkulatorem wariantu.
3. Portal (21.12.2026, etapy 2 i 3): kalkulator z pierwszym pytaniem, strona OC (tabela wariantu, FAQ, JSON-LD), najniższa składka OC na stronach „od 350 zł”, `llms.txt`, słownik, Strefa Klienta (zakres polisy wariantu = nazwa wariantu), dokumenty – gotowe; 00 Q14 rozstrzygnięte, decyzja D48.
4. CRM: stałe wariantu, APK, wniosek, certyfikat, import polis (etap B); zespół CRM daje znać portalowi (commit lub wersja). Przekaz polisy wariantu do Strefy Klienta – `oc_wariant = "bez_dzialalnosci"`, bez rodzajów, kategorii i liczby osób, suma 50000 (14 P1-14).
5. Portal: porównanie stałych w `check_zgodnosc_crm.py` (`w_crm: true`), z leadu znika zdanie „CRM nie obsługuje jeszcze tego wariantu…” z `notatka_dla_doradcy`.

## 6. Otwarte (00, Q14)

- (1) kto kwalifikuje się do wariantu i jak to potwierdza (np. zatrudnienie, umowa zlecenia) – portal używa tylko słów Aneksu, bez dodatkowych warunków;
- (6) dokumenty wariantu – warunki / OWU, zakres na certyfikacie, czy to ten sam program WA50/003353/24/A;
- (7) czy i kiedy wariant obsłuży CRM (etap B) i jak do tego czasu doradca prowadzi taki lead;
- inny zawód bez działalności gospodarczej (np. fryzjer) – nierozstrzygnięte; portal najwyżej neutralnie odsyła do doradcy.
- konto w Strefie Klienta dla osoby z polisą wariantu (bez NIP i nazwy salonu) – razem z (7); pytanie do zespołu CRM: 14 C18.
