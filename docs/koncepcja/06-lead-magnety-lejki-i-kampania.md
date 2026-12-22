# 06 · Lead magnety, lejki i kampania kreatywna

> Sekcja koncepcji portalu **beautypolisa.eu**. Fakty o produktach, cenach, marce i infrastrukturze pochodzą wyłącznie z `01-audyt-stanu-obecnego.md`; przepływ leada, model danych, ochrona formularzy i polityka zgód – z `02-architektura-i-bezpieczenstwo.md`; lista treści narzędziowych, adresy URL narzędzi i kalendarz publikacji – z `05-strategia-tresci.md`; dane strukturalne i pomiar GEO – z `04-seo-geo-i-schema.md`. Wszystkie wskaźniki konwersji są hipotezami do zweryfikowania po starcie. Dokument nie generuje grafik, nie wysyła e-maili, nie zawiera sekretów ani identyfikatorów projektów.

## TL;DR

- Cztery magnesy wg ramy MAGNET, każdy zakotwiczony w produkcie, który dziś ma parametry w briefie: **quiz składki OC** (OC dla branży beauty (ERGO Hestia): rodzaj działalności → liczba osób → zabiegi wymagające ankiety → taryfa i składka, jak kalkulator – 00, D43; góra lejka, bez bramki, e-mail opcjonalny), **wzór zgody na zabieg + checklista dokumentacji** (OC, środek, bramka e-mail), **checklista kontroli sanepid / ZUS / US** (Tax Protect (Colonnade), środek, bramka e-mail), **kalkulator kosztu rotacji vs pakiet** (Grupowe ERGO dla beauty, dół lejka, na liczbach użytkownika).
- Kalkulator „ile tracisz na L4 jako JDG” odrzucony jako magnes nr 3: produkt „Utrata dochodu” nie miał w briefie żadnych parametrów (01, pkt 3.5), więc magnes nie miałby kotwicy; zostaje narzędziem edukacyjnym bez bramki (05, C1.4). Od 12.11.2026 strona produktu ma treść z naszego serwisu utratadochodu.pl i wniosek na utratadochodu.pl, bez kwot składek (00, D33, D34) – narzędzie kieruje więc do `/ubezpieczenia/utrata-dochodu` i wniosku na utratadochodu.pl; powrót kalkulatora jako magnesu z bramką – do decyzji (pytanie 13).
- Wynik zawsze natychmiast na ekranie. E-mail służy dostarczeniu kopii, a seria pielęgnująca (4 wiadomości z gałęziami na zachowanie) startuje dopiero po osobnej zgodzie i jej potwierdzeniu (double opt-in). Orkiestracja serii w Supabase + Cron Worker z sekcji 02, wysyłka i zdarzenia przez Resend (tagi, webhooki).
- Zgody jako trzy osobne elementy (informacja RODO, zgoda e-mail, zgoda na telefon – ta ostatnia tylko tam, gdzie zbieramy numer), bez domyślnych zaznaczeń, bez pilności i ciemnych wzorców. Obowiązki informacyjne dystrybutora (IDD) warstwowo: stopka, `/o-nas`, `/dokumenty`, strona sukcesu formularza leada i pierwszy kontakt doradcy. Treści klauzul – do weryfikacji prawnej.
- Kampania startowa 30 dni: brief, kalendarz (17 pozycji Canva, 3 e-maile, 4 posty LinkedIn, 3 Reels), inwentarz slotów dwóch szablonów, tabela luk (w repo nie ma zdjęć poza logo i `AEX.png`) i budżet generowania do zatwierdzenia. **Generowanie projektów w Canva wymaga osobnej zgody właściciela i dostępu do kont – ten dokument dostarcza wyłącznie brief, kalendarz i copy.**
- KPI lejka jako przedziały [hipoteza], 3 testy A/B, macierz odpowiedzialności dev / marketing / doradca / prawnik, lista narzędzi i jawna lista tego, czego dokument nie robi.
- **Koniec każdego lejka to prawdziwa ścieżka zakupu (ustalenia z 12.11.2026, 00, D32; pkt 0.1):** OC – kalkulator albo formularz → doradca Aura Expert → e-mail z osobistym linkiem do analizy potrzeb (APK) i wniosku w serwisie portal.beautypolisa.eu → podpis → polisa (dokumenty i polisa także w Strefie Klienta), plus „Nie masz polisy? Zarejestruj się na beautyrazem.pl/polisa”; Tax Protect – kalkulator albo formularz → doradca prowadzi wniosek; utrata dochodu – utratadochodu.pl; NNW dzieci – zakup online na platformie Colonnade albo formularz → doradca (00, D35); grupowe – wniosek dla salonu na ergo.auraexpert.pl albo kalkulator ERGO Razem na ergo.beautypolisa.eu, obok formularz → doradca (00, D36); opieka medyczna – formularz → doradca (lejki NNW i grupowe – pkt 0.2). Link z kodem nigdy nie pojawia się w treściach, e-mailach serii ani na stronach sukcesu.

---

## 0. Zakres i rama MAGNET

Portal nie sprzedaje polis (01, pkt 8.1). Magnesy mają trzy zadania: **zakwalifikować** (rodzaj działalności, liczba osób wykonujących zabiegi, zawód), **zbudować zaufanie** dokumentami, których klient faktycznie użyje w salonie, i **oddać kontakt doradcy Aura Expert** (agenta ubezpieczeniowego) w momencie, gdy osoba sama o to prosi. Każdy magnes przechodzi przez ramę MAGNET:

| Litera | Zasada | Jak egzekwujemy w BeautyPolisa |
|---|---|---|
| **M** – jedna grupa, jeden problem, jedna szybka wygrana | Magnes nie jest „dla całej branży” | Persony z 05 (właścicielka salonu 1–8 osób, kosmetolog JDG, fryzjer, linergistka, stylistka paznokci, tatuażysta, trycholog, masażysta, manager sieci); jeden magnes = jedna persona główna |
| **A** – zakotwiczenie w produkcie płatnym i etapie lejka | Góra: quiz / kalkulator; środek: szablon / checklista; dół: case / ROI | Produkt musi mieć parametry w 01 (cennik, sumy, zakres). Bez parametrów – brak magnesu, tylko treść edukacyjna |
| **G** – natychmiastowy, interaktywny wynik | Zamiast PDF-a „sprawdź skrzynkę” | Wynik renderowany na stronie; PDF i e-mail to kopia, nie warunek |
| **N** – nazwa od efektu | Nie „e-book o OC”, lecz „sprawdź, ile kosztuje OC…” | Nazwy w tabeli poniżej; H1 testowane A/B (pkt 4.2) |
| **E** – cały lejek | Landing (korzyść-first) → krótki formularz (e-mail + imię) → strona sukcesu → dostarczenie → 3–5 e-maili rozgałęzionych na zachowanie | Pełny przykład dla magnesu 1 w pkt 2; mechanika wspólna w pkt 1.5 |
| **T** – pielęgnacja bez wczesnego pitchu | Dostarczenie → szybka wygrana → dowód → miękki następny krok | Seria 4 e-maili: pierwszy pitch (kalkulator) dopiero w 3. wiadomości; rozmowa z doradcą – w 4. |

Przegląd czterech magnesów (adresy URL spójne z tabelą „Treści narzędziowe” w 05; adres magnesu 4 jest propozycją):

| # | Nazwa robocza (od efektu) | Persona główna | Problem | Produkt płatny (kotwica) | Etap lejka | Bramka | URL |
|---|---|---|---|---|---|---|---|
| 1 | „Sprawdź, ile kosztuje OC Twojego gabinetu” (quiz) | kosmetolog JDG; wtórnie wszystkie zawody | „Nie wiem, czy moje zabiegi w ogóle da się ubezpieczyć i ile to kosztuje” | OC dla branży beauty (ERGO Hestia) | góra | brak; e-mail opcjonalny po wyniku | `/baza-wiedzy/quiz-skladka-oc` |
| 2 | „Komplet przed zabiegiem: wzór zgody + checklista dokumentacji” | linergistka, kosmetolog, tatuażysta | „Mam zgodę na kolanie, nie wiem, co powinna zawierać i czego zażąda ubezpieczyciel” | OC dla branży beauty (ERGO Hestia) – ankieta wymaga formularzy zgody (01, pkt 3.1) | środek | e-mail + imię; dostęp natychmiast na stronie sukcesu + kopia e-mailem | `/baza-wiedzy/zgoda-na-zabieg-wzor` |
| 3 | „Gotowość na kontrolę: sanepid, ZUS, US – checklista” | właścicielka salonu 1–8 osób | „Boję się kontroli, nie wiem, co powinnam mieć przygotowane” | Tax Protect (Colonnade): sekcja 1 ochrona karno-skarbowa właściciela, sekcja 2 jeden pełny spór podatkowy w roku (01, pkt 3.2) | środek | e-mail + imię; lista online bez bramki, PDF i zapis postępu po e-mailu | `/baza-wiedzy/checklista-kontroli` |
| 4 | „Rotacja vs pakiet: policz różnicę na własnych liczbach” | manager sieci / właścicielka zatrudniająca | „Ludzie odchodzą, a ja nie wiem, czy benefit się opłaca” | Grupowe ERGO dla beauty – pakiety 58 / 68 / 76 zł za osobę miesięcznie (wg cennika programu) | dół | brak; e-mail opcjonalny („wyślij podsumowanie”) | `/baza-wiedzy/kalkulator-rotacji` [propozycja] |

### 0.1 Prawdziwa ścieżka zakupu na końcu lejka (ustalenia z 12.11.2026, 00, D32)

Magnes oddaje kontakt doradcy; to, co dzieje się potem, opisujemy zgodnie z rzeczywistym procesem Aura Expert. Osobisty link do analizy potrzeb (APK) i wniosku dotyczy **na razie tylko OC**.

| Magnes | Produkt | Krok po magnesie | Co dzieje się dalej |
|---|---|---|---|
| 1, 2 | OC dla branży beauty | kalkulator (prewypełniony) albo formularz kontaktowy | Doradca Aura Expert kontaktuje się → CRM wysyła e-mail z osobistym linkiem do APK i wniosku w serwisie portal.beautypolisa.eu (zawsze ta domena, z datą ważności, nie przekazuj go innym) → podpis APK i wniosku → polisa; dokumenty i polisa także w Strefie Klienta. Obok zawsze: „Nie masz polisy? Zarejestruj się na beautyrazem.pl/polisa” |
| 3 | Tax Protect | kalkulator albo formularz kontaktowy | Doradca Aura Expert kontaktuje się i prowadzi wniosek – bez wzmianki o osobistym linku (Tax Protect dołączy do ścieżki z linkiem w etapie 2, opisanym tylko w dokumentacji) |
| narzędzie C1.4 (05) | Utrata dochodu | `/ubezpieczenia/utrata-dochodu` | Wniosek na utratadochodu.pl (`https://utratadochodu.pl/wniosek/?zawod=<slug>`) albo zakup online okresowej niezdolności u Leadenhall (`https://utratadochodu.pl/kup-online?z=beautypolisa`); bez kwot składek |
| 4 | Grupowe ERGO – ERGO Życie w Biznesie (00, D36) | `/ubezpieczenia/grupowe-ergo#dla-salonu` → „Złóż wniosek dla salonu” (`https://ergo.auraexpert.pl/wniosek?branza=beauty`) albo formularz kontaktowy („Zapytaj doradcę”) | Wniosek na stronie Aura Expert; przy formularzu doradca Aura Expert kontaktuje się |
| treści D (05) | NNW dzieci (00, D35) | `/ubezpieczenia/nnw-dzieci` → „Kup online u Colonnade” (`https://bit.ly/szkolneNNW2026`) albo „Zapytaj doradcę” | Zakup na platformie Colonnade (market.colonnade.pl), polisa i certyfikat e-mailem; przy formularzu – doradca |
| treści E (05) | Grupowe ERGO – ERGO Razem (00, D36) | `/ubezpieczenia/grupowe-ergo#dla-rodziny` → „Sprawdź składkę dla swojego wieku” (`https://ergo.beautypolisa.eu/`) | Kalkulator ERGO Razem: wiek → ankieta medyczna → wybór oferty → agent Aura Expert oddzwania |

Zasady: (1) strona sukcesu, e-maile E0–E4 i posty nigdy nie zawierają linku z kodem ani adresu `portal.beautypolisa.eu/w/…` – co najwyżej zdanie, że link przyjdzie e-mailem z tej domeny; (2) formularz nie „otwiera wniosku” i nie przekierowuje na osobisty link – kod wysyła wyłącznie CRM na adres zapisany w CRM (wpisanie cudzego NIP lub e-maila nie może otworzyć sprawy istniejącej firmy); (3) `konsultacja.beautypolisa.eu` nie jest APK ani wnioskiem i nie występuje w lejkach.

### 0.2 Lejki NNW dla dzieci (zakup online) i grupowe ERGO (dwie drogi) – 00, D35, D36

Oba lejki kończą się wyjściem z portalu do zakupu lub wniosku u ubezpieczyciela albo na stronie Aura Expert. Portal nie zbiera wtedy danych i nie wie, czy zakup nastąpił – mierzymy tylko kliknięcia wyjścia (zdarzenia first-party bez danych osobowych, 02 decyzja 11). Bez bramki e-mail, bez pilności („tylko do…”), warianty równorzędne – bez wskazywania „najlepszego”.

**NNW dla dzieci – zakup online u Colonnade**

| Etap | Co widzi użytkownik | Mierzymy |
|---|---|---|
| Wejście | Treści D1–D2 (05; sezon: publikacja 6–8 tygodni przed wrześniem), posty kampanii (IX), link w stopce i na stronach zawodów („NNW dzieci – jako rodzic”) | wejścia na `/ubezpieczenia/nnw-dzieci` (źródło, UTM) |
| Rozważanie | `/ubezpieczenia/nnw-dzieci`: dla kogo (do 19 lat, przy nauce do 27), ochrona 24 h na świecie, tabela wariantów I–III `#warianty` (40 / 94 / 175 zł rocznie za osobę), pełna tabela świadczeń, OWU Colonnade, FAQ | przewinięcie do `#warianty`, otwarcie pełnej tabeli |
| Decyzja | „Kup online u Colonnade” (`https://bit.ly/szkolneNNW2026`, nowa karta) – zakup w 4 krokach na platformie ubezpieczyciela; obok „Zapytaj doradcę” (formularz `product = nnw-dzieci` → doradca) | zdarzenie `outbound_click` z `target = colonnade_nnw`; leady `nnw-dzieci` w `/panel` |
| Po zakupie | Polisa i certyfikat od Colonnade e-mailem; portal nie wysyła żadnej wiadomości | – (konto w Strefie tylko, jeśli polisa trafi do CRM – 11, do potwierdzenia) |

KPI [hipoteza]: kliknięcia „Kup online” 5–15 % wejść na stronę w sezonie VIII–IX; statystyki zakupów z platformy Colonnade lub z bit.ly – czy zleceniodawca może je udostępnić, do potwierdzenia. Gdzie przy zakupie online odbywa się analiza potrzeb (platforma Colonnade) – do potwierdzenia (pkt 2.6).

**Grupowe ERGO – dwie drogi**

| Droga | Wejście | Strona | Wyjście | Mierzymy |
|---|---|---|---|---|
| Dla salonu z zespołem – ERGO Życie w Biznesie | magnes 4 „Rotacja vs pakiet” (1.4), artykuły E1–E2 (05; sezon XI–XII), posty kampanii | `/ubezpieczenia/grupowe-ergo#dla-salonu`: firma 2–100 osób, pracownicy 15–70 lat, 58 / 68 / 76 zł miesięcznie za osobę (stawki 1.07–31.12.2026), tabela świadczeń | „Złóż wniosek dla salonu” → `https://ergo.auraexpert.pl/wniosek?branza=beauty` (nowa karta) albo formularz `product = grupowe-ergo` → doradca | `outbound_click` z `target = ergo_wniosek_salon`; leady `grupowe-ergo` |
| Dla Ciebie i rodziny – ERGO Razem (grupa otwarta) | treści o ochronie rodziny, strony zawodów, link „Dla Ciebie i rodziny” na stronie | `/ubezpieczenia/grupowe-ergo#dla-rodziny`: wiek 18–65 lat, bez badań lekarskich, warianty Dla Mnie / Dla Nas / Dla Rodziny, od 57 zł miesięcznie | „Sprawdź składkę dla swojego wieku” → `https://ergo.beautypolisa.eu/` (nowa karta): wiek → ankieta medyczna → oferta → agent oddzwania | `outbound_click` z `target = ergo_razem_kalkulator` |

Sekcja „Która droga dla mnie” (`#ktora-droga`) porównuje fakty (kto zawiera umowę, wiek, składka, bliscy, OWU, jak zacząć) i nie wskazuje drogi. Magnes 4 kończy się teraz przyciskiem „Złóż wniosek dla salonu” obok „Poproś o ofertę grupową”. KPI [hipoteza]: wyjścia do wniosku 3–8 % wejść na `#dla-salonu` w sezonie XI–XII; wyjścia do kalkulatora ERGO Razem 5–12 % wejść na `#dla-rodziny`; czy ergo.auraexpert.pl i ergo.beautypolisa.eu mogą odczytać źródło `utm_source=beautypolisa` (bez danych osobowych) – do potwierdzenia.

---

## 1. Cztery magnesy

### 1.1 Magnes 1 – quiz „Sprawdź, ile kosztuje OC Twojego gabinetu”

Uwaga do nazwy: tytuł z zadania („…są objęte OC”) obiecuje potwierdzenie ochrony, którego quiz dać nie może – zakres ochrony wynika z OWU i oceny wniosku. Taryfa wynika z rodzaju działalności i listy zabiegów (00, D43 i D50). Quiz nie pyta o pojedyncze zabiegi z list, więc liczy składkę dla salonu, który wykonuje zabiegi z listy zaznaczonego rodzaju, i mówi to przy wyniku – zabieg z innej listy oznacza taryfę pełną, a swoje zabiegi klient sprawdza w kalkulatorze. Poza tym zadaje pytania jak kalkulator i pokazuje taryfę ze składką albo wycenę indywidualną. Tytuł „Sprawdź, ile kosztuje OC Twojego gabinetu”, wariant „Jaką działalność prowadzisz? Zobacz składkę OC w 60 sekund” testujemy A/B. Wynik nigdy nie używa słów „jesteś objęta / masz ochronę”.

| Litera | Zastosowanie |
|---|---|
| M | Kosmetolog JDG, czasem z zabiegami wymagającymi ankiety; szybka wygrana: w 60 s wie, jaka taryfa wynika z jego działalności, ile wynosi składka i czy czeka go wycena indywidualna |
| A | OC dla branży beauty (ERGO Hestia); góra lejka → wynik prowadzi do `/kalkulator/oc` z zaznaczonym rodzajem działalności, liczbą osób i zabiegami wymagającymi ankiety (05, narzędzie 2) |
| G | Wynik na ekranie natychmiast po ostatnim kroku; brak pola e-mail przed wynikiem |
| N | „Sprawdź, ile kosztuje OC Twojego gabinetu” (A) vs „Jaką działalność prowadzisz? Zobacz składkę OC w 60 sekund” (B) |
| E | Landing → quiz (3 kroki + zawód opcjonalnie) → wynik → opcjonalny e-mail (e-mail + imię) → strona sukcesu → E0 dostarczający → po potwierdzeniu seria E1–E4 (pkt 2) |
| T | E1 szybka wygrana (co oznacza taryfa), E2 dowód (jak wygląda roszczenie), E3 miękki krok (kalkulator), E4 zamknięcie (rozmowa albo cisza) |

**Obietnica:** „Zaznacz, jaką działalność prowadzisz i ile osób wykonuje zabiegi. W 60 sekund zobaczysz taryfę programu, składkę roczną dla każdej sumy gwarancyjnej i to, czy potrzebna jest wycena indywidualna. Bez podawania e-maila.”

**Kroki quizu i pola:**

| Krok | Pole | Typ | Źródło wartości |
|---|---|---|---|
| 1 | Jaką działalność prowadzisz? (możesz zaznaczyć kilka) | wielokrotny wybór, bez wartości domyślnej | 6 rodzajów działalności z `snippets/taryfa-oc-beauty.json` (= CRM: gabinet kosmetyczny, salon fryzjerski, gabinet kosmetologiczny, gabinet podologiczny, salon masażu, salon tatuażu); przy wejściu z `/dla-kogo/<zawod>` zaznaczony rodzaj dla profilu (00, D43 g) |
| 2 | Ile osób wykonuje zabiegi w gabinecie (łącznie z Tobą)? | do 5 osób / 6–8 osób / więcej niż 8 osób | `liczba_osob` z taryfy (= pytanie APK w CRM) z dopiskiem „Nie licz recepcji ani osób sprzątających.” pod pytaniem (00, Q10); więcej niż 8 → wycena indywidualna na podstawie ankiety ERGO Hestii (00, D51) |
| 3 | Czy wykonujesz zabiegi wymagające ankiety ERGO Hestii? | wielokrotny wybór pozycji a–h w brzmieniu Aneksu nr 5 albo „żadnego z nich” | lista „ankieta” z `snippets/zabiegi-oc-beauty.json` (00, D43) – jedyne źródło także dla quizu, bez osobnej kopii (w aplikacji `packages/content/oc/zabiegi.json`) |
| 4 | Twój zawód (opcjonalnie) | lista: kosmetolog, fryzjer, podolog, linergistka, stylistka paznokci, tatuażysta, trycholog, masażysta, inny (00, D46 e) | enum `Profession` z 02; prewypełnione, gdy wejście z `/dla-kogo/<zawod>` |
| wynik | – | – | – |
| po wyniku | E-mail, imię (oba opcjonalne) + checkbox zgody marketingowej | formularz | `POST /api/magnets` (pkt 1.5) |

**Wynik (reguła):** ta sama czysta funkcja co kalkulator (`skladkaOc` z `snippets/oc-skladka.js`, taryfa `snippets/taryfa-oc-beauty.json`; 00, D43). Zabieg wymagający ankiety → „Składka do indywidualnej wyceny – zabiegi wymagające ankiety podlegają ocenie ubezpieczyciela” i CTA „Poproś o wycenę indywidualną”; więcej niż 8 osób → „Składka do indywidualnej wyceny – zabiegi wykonuje więcej niż 8 osób”; w obu przypadkach nota jak w kalkulatorze: składkę ustala ERGO Hestia na podstawie ankiety, a doradca wysyła osobisty link (00, D51). W pozostałych przypadkach: taryfa (np. „Gabinety kosmetologiczne”) i składka roczna wg taryfy programu dla każdej z trzech sum gwarancyjnych (100 000 / 200 000 / 300 000 zł; przy 6–8 osobach z dopłatą 25 %, kwoty do grosza, np. 987,50 zł) – bez wyróżnionej sumy i bez rekomendacji; klauzula ochrony prawnej +92 zł rocznie jako informacja. Przy taryfie innej niż pełna pod składką stoi zdanie: „Składka dotyczy zabiegów z listy tego rodzaju działalności. Jeden zabieg tylko z innej listy oznacza taryfę pełną – sprawdź swoje zabiegi w kalkulatorze.” (00, D50; quiz podaje kwoty bez pytania o zabiegi). Zawsze adnotacja: „Quiz nie potwierdza ochrony – zakres wynika z OWU i oceny wniosku”. Trzy przyciski: **Policz w kalkulatorze** (→ `/kalkulator/oc` z rodzajami działalności, liczbą osób i zaznaczonymi pozycjami ankiety), **Listy zabiegów programu** (→ `/ubezpieczenia/oc-beauty#zabiegi` i artykuł A2.1 z 05), **Wyślij mi wynik na e-mail** (rozwija formularz).

**Mechanika (Next.js / Supabase, opis):** strona jest komponentem serwerowym, który – jak `/kalkulator/oc` w 02, pkt 2.3 – pobiera aktywną wersję cennika przez cache z rewalidacją 5 min oraz listę zabiegów z JSON w repozytorium i przekazuje je jako props do wyspy klienckiej. Quiz liczy w przeglądarce czystą funkcją z `packages/pricing` (ta sama, która zasila kalkulator), bez żądań sieciowych między krokami. Wynik jest zakodowany w adresie strony wyniku (`/baza-wiedzy/quiz-skladka-oc/wynik?r=kosmetyczny,kosmetologiczny&o=1-5&a=&z=kosmetolog` – klucze CRM) – bez danych osobowych, więc link z e-maila działa bezterminowo i nadaje się do udostępnienia. Podanie e-maila wywołuje `POST /api/magnets` (pkt 1.5); do bazy trafia subskrybent, zapis dostarczenia z ładunkiem `{rodzaje, osoby, ankieta, profession}` i wiersz outbox dla e-maila E0. Zdarzenia do kolektora przez Service Binding (02, pkt 7.1): `magnet_view`, `quiz_started`, `quiz_completed {kategoria, individual}`, `quiz_to_calculator`, `magnet_email_submitted`.

**KPI [hipoteza]:** start quizu 40–60 % odwiedzin landingu; ukończenie 60–80 % startów; przejście do kalkulatora 25–40 % ukończeń; podanie e-maila 10–25 % ukończeń; zgoda marketingowa wśród podających e-mail 40–60 %.

### 1.2 Magnes 2 – „Komplet przed zabiegiem: wzór zgody + checklista dokumentacji”

| Litera | Zastosowanie |
|---|---|
| M | Linergistka / kosmetolog / tatuażysta; szybka wygrana: gotowy wzór i lista dokumentów, które powinny powstać przed i po zabiegu |
| A | OC dla branży beauty – ankieta ERGO Hestii pyta o formularze zgody na zabieg i kwalifikacje personelu (01, pkt 3.1); środek lejka, łączy się z artykułem A3.1 „Co przygotować do wniosku” (05) |
| G | Po wysłaniu formularza wzór i checklista otwierają się od razu na stronie sukcesu (podgląd HTML + pobranie PDF); e-mail to kopia |
| N | „Komplet przed zabiegiem: wzór zgody + checklista dokumentacji” |
| E | Landing (artykuł G1.1 z 05 jako nośnik) → formularz (e-mail, imię; zawód prewypełniony z kontekstu) → sukces z dokumentami → E0 kopia → seria „dokumentacja” (3 e-maile: jak wdrożyć wzór, karta zabiegu i zdjęcia, co z tego widzi ubezpieczyciel) |
| T | Pitch dopiero w ostatnim e-mailu: „co przygotować do wniosku OC” z linkiem do kalkulatora |

**Obietnica:** „Wzór zgody na zabieg w wersji do edycji i checklista dokumentacji, którą prowadzi się przed zabiegiem, w trakcie i po. Do użycia od razu. Zweryfikowane prawnie [do czasu weryfikacji – nie publikować].”

**Pola formularza:** e-mail (wymagane), imię (wymagane – personalizacja E0), zawód (opcjonalne, prewypełnione). Checkbox zgody marketingowej osobno, niezaznaczony. **Wynik:** strona sukcesu z zakładkami „Wzór zgody” (podgląd, pobranie PDF, pobranie DOCX [do decyzji – wersja edytowalna zwiększa użyteczność, ale wymaga utrzymania dwóch formatów]) i „Checklista” (interaktywne pola wyboru; stan zapamiętany w `localStorage` – wygoda per urządzenie, nie dane osobowe). Warianty wzoru wg zawodu to osobne pliki (np. makijaż permanentny, tatuaż, zabiegi z listy nr 2) – treść do opracowania przez eksperta i zatwierdzenia przez prawnika (05, pytanie 9).

**Mechanika:** pliki PDF powstają w CI z MDX w `packages/content/dokumenty/` (stempel wersji i daty w stopce, zgodnie z zasadą „treść w repozytorium” z 02, pkt 2.5) i są publikowane jako assety statyczne. Dokument jest treścią bezpłatną – bramka ma funkcję wymiany wartości, nie zabezpieczenia, więc adres pobrania nie musi być tajny; parametr `?src=email` służy tylko atrybucji. Zapis jak w pkt 1.5.

**KPI [hipoteza]:** formularz rozpoczęty 8–15 % odwiedzin artykułu-nośnika; wysłany 60–80 % rozpoczętych; pobranie PDF 70–90 % wysłanych; potwierdzenie zgody (double opt-in) 50–70 % zaznaczonych zgód.

### 1.3 Magnes 3 – wybór: kalkulator L4 czy checklista kontroli

| Kryterium | „Kalkulator: ile tracisz na L4 jako JDG” (Utrata dochodu) | „Checklista kontroli: sanepid, ZUS, US” (Tax Protect) |
|---|---|---|
| Produkt z parametrami w briefie (A) | Nie – brak danych produktowych; oferta ma dostarczyć zespół produktowy (01, pkt 3.5) | Tak – sekcja 1 (karno-skarbowa właściciela, sumy 50 000 / 100 000 zł) i sekcja 2 (jeden spór podatkowy w roku; progi przychodu firmy do 250 000 / 500 000 / 1 000 000 / 3 000 000 zł); składki sztywne wg taryfy programu potwierdzonej 12.11.2026 (1 532–2 901 zł rocznie za 1 spór), przy przychodach powyżej 3 mln zł lub 2–4 sporach – wycena indywidualna (01, pkt 3.2) |
| Natychmiastowy wynik (G) | Tak – kwota dziennego przestoju | Tak – „gotowość” per moduł, lista braków |
| Ryzyko merytoryczne | Wynik prowadzi do pytania „co dalej?”, na które bez OWU (definicja niezdolności, karencja, wyłączenia) nie ma odpowiedzi | Lista dotyczy obowiązków salonu, nie OWU; wymaga weryfikacji eksperta i prawnika, ale nie zależy od ubezpieczyciela |
| Sezonowość | I–II (zimowe L4) | I–II (podatki) oraz III–V (kontrole) – dwa okna (05, nakładka sezonowa) |
| Spójność z 05 | C1.4 – narzędzie bez bramki, CTA „zapytaj o ofertę” | G2.1 – lead magnet 2 z bramką PDF |
| Następny krok w lejku | „Zapytaj o ofertę” bez oferty | Strona `/ubezpieczenia/tax-protect` + „zapytaj o ofertę” z realnym zakresem i składkami wg taryfy programu |

**Decyzja: checklista kontroli.** Kalkulator L4 zostaje narzędziem edukacyjnym bez bramki pod `/baza-wiedzy/kalkulator-przestoju` (05) i staje się magnesem, gdy produkt „Utrata dochodu” dostanie parametry. Nazwa z zadania wymienia sanepid, ZUS i US; 05 (G2.1) wymienia sanepid / PIP / skarbową / UODO. Łączymy: jedna checklista z pięcioma modułami, trzy podstawowe (sanepid, ZUS, urząd skarbowy) i dwa rozszerzone (PIP, UODO) – do uzgodnienia z autorem 05.

| Litera | Zastosowanie |
|---|---|
| M | Właścicielka salonu 1–8 osób; szybka wygrana: w 10 minut wie, czego jej brakuje przed kontrolą |
| A | Tax Protect (Colonnade) – przejście „kontrola → spór” jest naturalnym pomostem do sekcji 2 (jeden pełny spór podatkowy w roku) i sekcji 1 (odpowiedzialność karno-skarbowa właściciela); środek lejka |
| G | Lista interaktywna online bez bramki; e-mail daje PDF, zapis postępu i przypomnienie |
| N | „Gotowość na kontrolę: sanepid, ZUS, US – checklista” |
| E | Artykuł G2.1 / B2.1 (05) → lista online → „Zapisz postęp i pobierz PDF” (e-mail, imię) → sukces → E0 kopia → seria „kontrola” (3 e-maile: co sprawdza sanepid, co ZUS, co US; czwarty: „gdy kontrola kończy się sporem” → Tax Protect) |
| T | Produkt pojawia się dopiero w ostatnim e-mailu; składki wg taryfy programu – na stronie produktu (link z e-maila), bez pitchu cenowego w serii |

**Pola:** e-mail, imię. **Wynik:** stan „X z Y pozycji” per moduł, lista braków na górze, przycisk „Drukuj / PDF”, link do `/ubezpieczenia/tax-protect`. **Mechanika:** treść listy jako JSON w `packages/content` (każda pozycja: tytuł, wyjaśnienie, podstawa / źródło [do uzupełnienia przez eksperta], moduł); stan w `localStorage`; po podaniu e-maila stan (bez PII poza adresem) zapisany w ładunku dostarczenia, żeby link z e-maila odtworzył postęp na innym urządzeniu. **KPI [hipoteza]:** rozpoczęcie listy 30–50 % odwiedzin; e-mail 10–20 % rozpoczętych; przejście na stronę Tax Protect 10–20 % subskrybentów serii.

### 1.4 Magnes 4 – „Rotacja vs pakiet: policz różnicę na własnych liczbach”

| Litera | Zastosowanie |
|---|---|
| M | Manager sieci / właścicielka zatrudniająca; szybka wygrana: jedna liczba – ile rocznie kosztuje ją rotacja – obok kosztu pakietu |
| A | Grupowe ERGO dla beauty – ERGO Życie w Biznesie (warianty 58 / 68 / 76 zł za osobę miesięcznie wg cennika branżowego `branze-2607`, stawki do 31.12.2026 – 00, D36); dół lejka, CTA „Złóż wniosek dla salonu” (ergo.auraexpert.pl) albo „Poproś o ofertę grupową” (formularz) – pkt 0.2 |
| G | Wynik liczony na żywo przy każdej zmianie pola |
| N | „Rotacja vs pakiet: policz różnicę na własnych liczbach” |
| E | Artykuł E1.1 (05) → kalkulator → „Wyślij podsumowanie dla wspólnika / księgowej” (e-mail, imię) → E0 z linkiem do podsumowania → 2 e-maile (moduły MediOpieki wg OWU; jak wygląda wdrożenie grupowego w małej firmie) → „Poproś o ofertę” |
| T | Oferta dopiero na prośbę; kalkulator nie twierdzi, że pakiet obniża rotację o X % – nie ma źródła |

**Pola (wszystkie liczby użytkownika, bez wartości domyślnych):** liczba pracowników; liczba odejść w ostatnich 12 miesiącach; średnia liczba dni wakatu; dzienny przychód jednego stanowiska; koszt rekrutacji na jedno stanowisko (ogłoszenia, czas); dni wdrożenia i orientacyjna produktywność w tym okresie (%). **Wynik:** roczny koszt rotacji = odejścia × (dni wakatu × dzienny przychód + koszt rekrutacji + dni wdrożenia × dzienny przychód × (1 − produktywność)); obok: roczny koszt pakietu = pracownicy × 12 × cena pakietu (wybór 58 / 68 / 76 zł, oznaczony „wg cennika programu”). Liczba „koszt rotacji ok. 15 000 zł” i argument „pakiet zamiast podwyżki 50 zł” z obecnej argumentacji sprzedażowej (01, pkt 3.3) **nie są** wbudowane jako domyślne – pojawią się jako przycisk „wczytaj przykład branżowy” wyłącznie po dostarczeniu cytowalnego źródła (05, pytanie 6).

**Mechanika:** czysta funkcja w `packages/pricing`; ceny pakietów z aktywnej wersji cennika programu (stawki sztywne; wersja z datą obowiązywania zostaje jako ślad zmian taryfy) – wymaga tabeli `pricing_group_packages` analogicznej do `pricing_oc_tiers` [propozycja uzupełnienia modelu z 02, pkt 3.1]. Podsumowanie e-mailowe to link do strony wyniku z parametrami w adresie (bez PII). **KPI [hipoteza]:** ukończenie 50–70 % rozpoczętych; e-mail 15–30 % ukończeń; prośba o ofertę 10–20 % ukończeń w sezonie XI–XII, 5–10 % poza sezonem.

### 1.5 Wspólna mechanika magnesów (Next.js / Supabase)

- **Jeden endpoint `POST /api/magnets`** obok `/api/leads` i `/api/newsletter` z 02, pkt 2.4, z tymi samymi pięcioma warstwami ochrony (Turnstile, rate limit Cloudflare, rate limit w Workerze, honeypot, walidacja Zod po stronie serwera – 02, pkt 4.4). Odpowiedź zawsze `202 {status:"accepted", resultUrl}` – brak enumeracji adresów. Ładunek wyniku ma schemat per magnes i nie zawiera PII.
- **Dane:** subskrybent w `newsletter_subscribers` (upsert po `email_normalized`, status `pending` dla nowego adresu), zgody w `consents` (nowy cel `magnet_delivery` obok istniejących – [propozycja zmiany w 02]), dostarczenia i zapisy do serii w dwóch nowych tabelach:

```sql
create table magnet_deliveries (
  id            uuid primary key default gen_random_uuid(),
  subscriber_id uuid not null references newsletter_subscribers(id) on delete cascade,
  magnet        text not null check (magnet in ('quiz-oc','zgoda-na-zabieg','checklista-kontroli','kalkulator-rotacji')),
  payload       jsonb not null,            -- wynik bez PII, np. {"rodzaje":["kosmetologiczny"],"osoby":"1-5","ankieta":[],"profession":"kosmetolog"}
  source_path   text, utm jsonb,
  created_at    timestamptz not null default now()
);

create table nurture_enrollments (
  id            uuid primary key default gen_random_uuid(),
  subscriber_id uuid not null references newsletter_subscribers(id) on delete cascade,
  sequence      text not null,             -- 'quiz-oc' | 'dokumentacja' | 'kontrola' | 'grupowe'
  step          smallint not null default 0,
  branch        text not null default 'default',   -- 'clicked_calc' | 'no_open' | 'replied' | 'asked_contact'
  status        text not null default 'active' check (status in ('active','paused_replied','converted','completed','unsubscribed')),
  next_send_at  timestamptz,
  created_at    timestamptz not null default now(),
  unique (subscriber_id, sequence)
);
-- anon/authenticated: brak grantów (ALTER DEFAULT PRIVILEGES z 02); zapis wyłącznie z serwera kluczem serwisowym
```

- **Dostarczenie:** funkcja SQL w jednej transakcji tworzy subskrybenta, dostarczenie, zgody i wiersz `outbox_emails` z szablonem `magnet_delivery_<slug>` (E0, wiadomość transakcyjna). Jeśli zaznaczono zgodę marketingową – E0 zawiera przycisk potwierdzenia (token hashowany, 48 h, mechanizm `/api/newsletter/confirm` z 02). Potwierdzenie ustawia `status='confirmed'`, tworzy `nurture_enrollments` i synchronizuje kontakt do Audience w Resend. Bez potwierdzenia nie wychodzi nic poza E0; niepotwierdzeni usuwani po 7 dniach (02, pkt 4.7).
- **Wysyłka serii:** Worker `beautypolisa-jobs` (Cron co 5 min, 02) pobiera zapisy z `next_send_at <= now()`, renderuje szablon z gałęzią, wysyła przez Resend z kluczem idempotencji `enrollment_id:step` i tagami, zapisuje wiersz outbox i przesuwa `step`/`next_send_at`.
- **Zatrzymanie serii:** formularz leada (`/api/leads`) z tym samym `email_normalized` → `status='converted'`; odpowiedź na e-mail → `paused_replied`; rezygnacja → `unsubscribed` i `consents.granted=false` z datą (dowód).
- **Pomiar:** zdarzenia first-party bez PII do kolektora Aura (02, decyzja 11): `magnet_view`, `magnet_start`, `magnet_complete`, `magnet_email_submitted`, `magnet_confirmed`, `nurture_sent`, `nurture_clicked`, `magnet_to_calculator`, `magnet_to_lead`; GA4 wyłącznie po zgodzie przez Zaraz.

---

## 2. Pełny lejek magnesu nr 1 (quiz składki OC)

### 2.1 Landing `/baza-wiedzy/quiz-skladka-oc`

Układ od góry: nagłówek i podtytuł → widżet quizu (karta „glass” z fallbackiem, 01, pkt 8.6) → 3 korzyści → dowód → FAQ (z `FAQPage`, 04) → stopka z informacją dystrybutora. Formularz e-mail pojawia się dopiero na ekranie wyniku.

| Element | Treść |
|---|---|
| H1 (wariant A) | Sprawdź, ile kosztuje OC Twojego gabinetu |
| H1 (wariant B, test A/B) | Jaką działalność prowadzisz? Zobacz składkę OC w 60 sekund |
| Podtytuł | Zaznacz rodzaj działalności, liczbę osób wykonujących zabiegi i zabiegi wymagające ankiety, jeśli je wykonujesz. W 60 sekund zobaczysz taryfę programu ERGO Hestii i składkę roczną dla każdej sumy gwarancyjnej albo informację, że składkę ustala indywidualnie ubezpieczyciel. Bez podawania e-maila. |
| Korzyść 1 | Wynik od razu na ekranie – bez PDF-a i czekania na skrzynkę. |
| Korzyść 2 | Listy zabiegów programu w brzmieniu Aneksu nr 5, nie ogólniki: lista nr 1 (49 pozycji), lista nr 2 (63 pozycje) i 8 zabiegów wymagających ankiety. |
| Korzyść 3 | Składka roczna wg taryfy programu, do grosza – tak samo jak we wniosku u doradcy – i jasna informacja, kiedy potrzebna jest wycena indywidualna. |
| Dowód (fakty, bez opinii) | Program OC dla branży beauty realizowany z Sopockim TU ERGO Hestia S.A. (nr WA50/003353/24/A) we współpracy z Fundacją Beauty Razem; dystrybutor: Aura Expert sp. z o.o., agent ubezpieczeniowy (RPU 11229690/A); 3 taryfy według rodzaju działalności i listy zabiegów i 3 sumy gwarancyjne (100 000 / 200 000 / 300 000 zł). Opinie klientów pojawią się dopiero, gdy będą prawdziwe i za zgodą autorów – do tego czasu sekcja „dowód” zawiera wyłącznie fakty o programie. |
| CTA główne | Zacznij quiz |
| FAQ 1 | **Czy wynik quizu oznacza, że mam ochronę?** Nie. Quiz pokazuje taryfę programu dla zaznaczonego rodzaju działalności i zabiegów z jego listy oraz składkę roczną wg taryfy programu. Informacja nie stanowi oferty w rozumieniu art. 66 Kodeksu cywilnego; zakres ochrony określają OWU, a zawarcie umowy poprzedza ocena wniosku (wniosek pyta m.in. o NIP, REGON, datę rozpoczęcia działalności, liczbę osób wykonujących zabiegi, szkodowość z 3 lat, zabiegi wymagające ankiety, formularze zgody i kwalifikacje personelu). |
| FAQ 2 | **Co z zabiegami wymagającymi ankiety ERGO Hestii?** Aneks nr 5 wymienia osiem takich pozycji (a–h), m.in. h) „Toksyna botulinowa” i a) „Wypełniacze na bazie kwasu hialuronowego” (brzmienie Aneksu nr 5 pkt 2 – 00, Q5 a) – wszystkie są na stronie OC. Przy nich całą składkę wycenia indywidualnie ubezpieczyciel; quiz nie poda kwoty – przekieruje Cię do formularza „Poproś o wycenę indywidualną”. |
| FAQ 3 | **Czy muszę podać e-mail?** Nie. E-mail jest opcjonalny – wyślemy kopię wyniku, a jeśli zaznaczysz osobną zgodę i potwierdzisz ją w wiadomości, dostaniesz 4 krótkie e-maile o OC. Rezygnacja jednym kliknięciem w każdej wiadomości. |

### 2.2 Strona sukcesu (po podaniu e-maila)

Nagłówek: „Gotowe. Wynik masz poniżej, kopia leci na {e-mail}.” Pod nim powtórzona karta wyniku (taryfa, składka roczna wg taryfy programu dla każdej sumy lub informacja o wycenie indywidualnej), CTA główne **Policz składkę w kalkulatorze** (kalkulator prewypełniony), CTA drugorzędne **Listy zabiegów programu** (link `/ubezpieczenia/oc-beauty#zabiegi`). Jeśli zaznaczono zgodę marketingową: ramka „W e-mailu znajdziesz przycisk potwierdzenia – bez kliknięcia nie wyślemy nic więcej.” Jeśli nie zaznaczono: brak ponownej prośby o zgodę (bez „czy na pewno?”). Pod spodem: skrócona informacja dystrybutora i link do `/rodo`. Żadnego licznika, pop-upu ani komunikatu w stylu „nie, nie chcę chronić swojego salonu”.

### 2.3 E-mail dostarczający (E0)

Wiadomość transakcyjna: dostarcza zamówiony wynik, nie zawiera oferty. Wariant z potwierdzeniem – gdy zaznaczono zgodę; wariant bez – gdy nie.

| Pole | Treść |
|---|---|
| Nadawca | Imię i nazwisko doradcy, BeautyPolisa (05, decyzja 6 – imienny nadawca) |
| Temat (≤ 50) | Twój wynik quizu: taryfa OC i następny krok |
| Preheader (≤ 90) | Taryfa „{taryfa}” i składka dla każdej sumy gwarancyjnej. Listy zabiegów w środku. |

Treść:

> Cześć {imię},
>
> dziękuję za wypełnienie quizu. Oto wynik dla odpowiedzi, które zaznaczyłaś/eś:
>
> **Taryfa „{taryfa}” programu OC dla branży beauty (ERGO Hestia)** – wynika z rodzaju działalności, który zaznaczyłaś/eś{, gdy taryfa nie jest pełna: , i dotyczy zabiegów z jego listy; jeden zabieg tylko z innej listy oznacza taryfę pełną}. Składka roczna wg taryfy programu{, gdy zabiegi wykonuje 6–8 osób – z dopłatą 25 %}: **{kwota przy 100 000 zł} / {kwota przy 200 000 zł} / {kwota przy 300 000 zł}** przy sumie gwarancyjnej 100 000 / 200 000 / 300 000 zł; klauzula ochrony prawnej +92 zł rocznie. {Jeśli zabiegi wymagające ankiety ERGO Hestii albo więcej niż 8 osób: Składka do indywidualnej wyceny – {powód}; składkę ustala ERGO Hestia na podstawie ankiety, którą wypełnisz pod osobistym linkiem od doradcy.}
>
> Wynik nie jest potwierdzeniem ochrony – zakres wynika z OWU i oceny wniosku. Listy zabiegów programu i wynik masz pod tym linkiem: {link do strony wyniku}.
>
> {Wariant ze zgodą:} Zaznaczyłaś/eś, że chcesz dostać 4 krótkie e-maile o OC w branży beauty (co oznacza taryfa, jak wygląda roszczenie, jak policzyć składkę, co dalej). Żeby je wysłać, potrzebuję jednego kliknięcia:
>
> **[Tak, chcę serię 4 e-maili]**
>
> Bez kliknięcia nie wyślę nic więcej. {Wariant bez zgody: Na tym kończę – nie wyślę kolejnych wiadomości, chyba że sama/sam o to poprosisz.}
>
> {podpis doradcy}
> Aura Expert sp. z o.o., ul. Bolkowska 2A/28, 01-466 Warszawa · agent ubezpieczeniowy, RPU nr 11229690/A (rpu.knf.gov.pl) · Informacje o dystrybutorze: beautypolisa.eu/o-nas · Polityka prywatności: beautypolisa.eu/rodo

(ok. 190 słów; jeden przycisk CTA zależny od wariantu).

### 2.4 Sekwencja pielęgnująca E1–E4

Harmonogram liczony od potwierdzenia zgody: E1 +2 dni, E2 +5, E3 +9, E4 +14. Jedna CTA w każdej wiadomości. Gałęzie:

| Gałąź | Sygnał | Działanie |
|---|---|---|
| Kliknął kalkulator | zdarzenie `nurture_clicked` z linku do `/kalkulator/oc` lub wejście na kalkulator z `?src=nurture` | E3 zastąpiony przez E3b („masz wycenę – co dalej?”), E4 bez zmian |
| Nie otworzył | brak `email.opened` i `email.clicked` dla E1 przez 72 h (otwarcia są niewiarygodne przy ochronie prywatności w klientach pocztowych – traktujemy jako wskazówkę, decydują kliknięcia) | E1b – ten sam tekst, nowy temat „Taryfa OC: 3 rzeczy, które warto wiedzieć” (+3 dni); brak reakcji na E1b i E2 → seria przechodzi od razu do E4 i kończy się |
| Odpowiedział | wiadomość przychodząca na adres nadawcy (skrzynka doradcy, M365) | `status='paused_replied'`; doradca odpowiada w ≤ 1 dzień roboczy; automat milczy |
| Poprosił o kontakt | formularz leada (`/api/leads`) z tym samym adresem lub kliknięcie „Umów rozmowę” | `status='converted'`; dalej przepływ leada z 02, pkt 2.2 (zgoda telefoniczna zbierana w formularzu) |

**E1 (+2 dni) – szybka wygrana**

| Temat (≤ 50) | Co właściwie obejmuje OC Twojego gabinetu |
|---|---|
| Preheader (≤ 90) | Taryfa to poziom składki, nie zakres ochrony. Trzy rzeczy, które warto sprawdzić. |

> Cześć {imię},
>
> w quizie wyszła taryfa „{taryfa}”. Wyjaśnię, co to oznacza, bo często jest mylone.
>
> **Taryfa to poziom składki. Wynika z rodzaju działalności i z listy, na której są Twoje zabiegi.** {reguła kategorii z `oc_taryfa.py`, jak na stronie OC – z zabiegiem z innej listy}. Zabieg z listy Twojego rodzaju działalności składki nie zmienia; przy zabiegach wymagających ankiety ERGO Hestii całą składkę wycenia indywidualnie ubezpieczyciel.
>
> **Zakres ochrony to OWU, nie taryfa.** OC zawodowe odpowiada za szkody wyrządzone klientce w związku z zabiegiem – granice, wyłączenia i obowiązki są w ogólnych warunkach, które znajdziesz na beautypolisa.eu/dokumenty.
>
> **Trzy parametry do wyboru:** suma gwarancyjna (100 000 / 200 000 / 300 000 zł), klauzula ochrony prawnej (+92 zł/rok) i liczba osób wykonujących zabiegi, bez recepcji i osób sprzątających (więcej niż 8 – wycena indywidualna na podstawie ankiety ERGO Hestii).
>
> Jeśli nie wiesz, na której liście programu jest Twój zabieg – odpisz, sprawdzę.
>
> **[Zobacz listy zabiegów programu]**
>
> {podpis, stopka dystrybutora, link rezygnacji}

(ok. 150 słów)

**E2 (+5 dni) – dowód**

| Temat (≤ 50) | Jak wygląda roszczenie po zabiegu – krok po kroku |
|---|---|
| Preheader (≤ 90) | Bez straszenia: co dzieje się po zgłoszeniu i jaką rolę gra dokumentacja. |

> Cześć {imię},
>
> nie będę opowiadać historii o zrujnowanych salonach – nie mamy takich, które moglibyśmy uczciwie zacytować. Zamiast tego proces, krok po kroku, tak jak wygląda po stronie ubezpieczonego.
>
> 1. **Zgłoszenie.** Klientka zgłasza powikłanie lub niezadowolenie z efektu. Ty zgłaszasz zdarzenie do ubezpieczyciela – przez doradcę, formularz na beautypolisa.eu/szkoda lub bezpośrednio.
> 2. **Dokumentacja.** Ubezpieczyciel prosi o kartę zabiegu, zgodę klientki na zabieg, zdjęcia, opis produktów. To moment, w którym zgoda „na kolanie” zaczyna kosztować.
> 3. **Ocena.** Likwidator ustala, czy zdarzenie mieści się w zakresie OWU i czy zachowano obowiązki (kwalifikacje, procedury).
> 4. **Decyzja i wypłata** albo odmowa z uzasadnieniem, od której można się odwołać.
>
> Na stronie /szkoda opisaliśmy, co przygotować przed zgłoszeniem, żeby nie szukać dokumentów po fakcie. Wzór zgody na zabieg i checklistę dokumentacji dostaniesz tam bezpłatnie.
>
> **[Zobacz, jak wygląda zgłoszenie szkody]**
>
> {podpis, stopka dystrybutora, link rezygnacji}

(ok. 170 słów; opis procesu do weryfikacji przez doradcę z OWU)

**E3 (+9 dni) – miękki następny krok**

| Temat (≤ 50) | Policz składkę w 2 minuty (bez zobowiązań) |
|---|---|
| Preheader (≤ 90) | Kalkulator ma już Twoje odpowiedzi. Zobaczysz składkę wg taryfy i listę rzeczy do wniosku. |

> Cześć {imię},
>
> masz wynik quizu, więc kalkulator na beautypolisa.eu/kalkulator/oc zaznaczy za Ciebie rodzaj działalności i liczbę osób. Wybierasz sumę gwarancyjną, decydujesz o klauzuli ochrony prawnej – i widzisz składkę roczną wg taryfy programu, do grosza.
>
> Co dalej, jeśli kwota ma sens? Wniosek do ERGO Hestii wymaga kilku danych: NIP, REGON, data rozpoczęcia działalności, liczba osób wykonujących zabiegi, szkodowość z ostatnich 3 lat, zabiegi wymagające ankiety ERGO Hestii (jeśli je wykonujesz; ankieta jest potrzebna także przy więcej niż 8 osobach wykonujących zabiegi), formularze zgody na zabieg i kwalifikacje personelu. Większość masz pod ręką, resztę pomogę skompletować.
>
> Nie ma tu zakupu online – wynik kalkulatora możesz po prostu zapisać. Jeśli zostawisz kontakt, odezwę się w ciągu jednego dnia roboczego, nie wcześniej niż chcesz.
>
> **[Policz składkę w kalkulatorze]**
>
> {podpis, stopka dystrybutora, link rezygnacji}

(ok. 150 słów)

**E3b (+9 dni, gałąź „kliknął kalkulator”)**

| Temat (≤ 50) | Twoja wycena czeka – masz pytania? |
|---|---|
| Preheader (≤ 90) | Kalkulator policzył składkę. Trzy pytania, które najczęściej padają po tym kroku. |

> Cześć {imię},
>
> kalkulator pokazał Ci kwotę. Po tym kroku najczęściej słyszę trzy pytania: czy pracownice są objęte tą samą polisą (w programie liczy się liczba osób wykonujących zabiegi), czy warto brać wyższą sumę niż 100 000 zł (zależy od zabiegów i liczby klientek – to rozmowa, nie reguła) oraz co, jeśli wykonuję też zabieg wymagający ankiety ERGO Hestii (wtedy całą składkę wycenia indywidualnie ubezpieczyciel).
>
> Jeśli któreś z nich jest Twoje – odpisz albo zostaw numer, oddzwonię w dogodnej porze.
>
> **[Zadaj pytanie doradcy]**
>
> {podpis, stopka dystrybutora, link rezygnacji}

(ok. 110 słów; odpowiedzi na pytania do weryfikacji z OWU przez doradcę)

**E4 (+14 dni) – zamknięcie serii**

| Temat (≤ 50) | Ostatni e-mail z tej serii – co dalej? |
|---|---|
| Preheader (≤ 90) | Trzy możliwości i żadnej presji. Nie wyślę kolejnych wiadomości bez Twojej decyzji. |

> Cześć {imię},
>
> to ostatnia wiadomość z serii o OC. Masz trzy możliwości i każda jest w porządku:
>
> **Rozmowa z doradcą.** Jeśli chcesz przejść od składki z kalkulatora do oferty i wniosku, zostaw kontakt – zadzwonię lub odpiszę w ciągu jednego dnia roboczego, w porze, którą wskażesz. Po rozmowie dostaniesz e-mail z osobistym linkiem do analizy potrzeb i wniosku. Link zawsze prowadzi do serwisu portal.beautypolisa.eu i ma datę ważności – nie przekazuj go innym. Wniosek podpisujesz online, a polisę i dokumenty znajdziesz też w Strefie Klienta. Nie masz polisy? Zarejestruj się na beautyrazem.pl/polisa.
>
> **Zostajesz na liście.** Zgoda, którą potwierdziłaś/eś, obejmuje też okazjonalne aktualizacje (zmiany w programie, nowe wzory dokumentów, terminy kontroli sezonowych). Jeśli to wystarczy – nie musisz nic robić.
>
> **Nic.** Rezygnacja jest jednym kliknięciem na dole i działa od razu.
>
> Dziękuję za czas poświęcony quizowi i tym wiadomościom.
>
> **[Umów rozmowę z doradcą]**
>
> {podpis, stopka dystrybutora, link rezygnacji}

(ok. 170 słów; opis kroków po rozmowie zgodny z 00, D32 – bez linku z kodem)

### 2.5 Mechanika w Resend

Resend jest już skonfigurowany w strefie (`send.`/`links.`, DKIM – 01, pkt 6); portal używa własnego klucza API ograniczonego do wysyłki (02, pkt 4.5). Logika serii żyje w Supabase (pkt 1.5); Resend odpowiada za dostarczenie, zdarzenia i listę rezygnacji.

| Element Resend | Użycie |
|---|---|
| Audience „BeautyPolisa – portal” | Lustro potwierdzonych subskrybentów (e-mail, imię, właściwości: `profession`, `oc_rodzaje` (rodzaje działalności – klucze CRM, 00 D43), `magnet_last`, `consent_version`, `stage`); flaga `unsubscribed` jest listą blokującą dla wszystkich wysyłek |
| Tematy / segmenty (jeśli dostępne w planie – [do weryfikacji]) | „Seria OC”, „Dokumentacja”, „Kontrola”, „Grupowe”, „Aktualizacje” – odbiorca wybiera zakres na stronie preferencji zamiast rezygnować ze wszystkiego |
| Tagi na każdej wiadomości | `sequence`, `step`, `branch`, `magnet`, `variant` (A/B) – wracają w webhookach i pozwalają liczyć lejek bez PII |
| Webhook `POST /api/webhooks/resend` | Weryfikacja podpisu (nagłówki Svix: id, timestamp, signature), zapis zdarzenia, decyzja o gałęzi |
| Nagłówki `List-Unsubscribe` i `List-Unsubscribe-Post` | Rezygnacja jednym kliknięciem z poziomu klienta pocztowego; link w stopce prowadzi do `/rezygnacja?t=` |
| Klucz idempotencji | `enrollment_id:step` – ponowienie z Cron nie zdubluje wiadomości |

Przykładowe wywołanie wysyłki (bez sekretów):

```json
{
  "from": "Imię Nazwisko · BeautyPolisa <imie.nazwisko@send.beautypolisa.eu>",
  "to": ["subskrybent@example.com"],
  "reply_to": "imie.nazwisko@auraexpert.example",
  "subject": "Co właściwie obejmuje OC Twojego gabinetu",
  "html": "<!-- szablon E1 z gałęzi default -->",
  "text": "…",
  "headers": {
    "List-Unsubscribe": "<https://beautypolisa.eu/rezygnacja?t=TOKEN>, <mailto:rezygnacja@send.beautypolisa.eu>",
    "List-Unsubscribe-Post": "List-Unsubscribe=One-Click",
    "Idempotency-Key": "ENROLLMENT_UUID:1"
  },
  "tags": [
    { "name": "sequence", "value": "quiz-oc" },
    { "name": "step", "value": "1" },
    { "name": "branch", "value": "default" },
    { "name": "variant", "value": "A" }
  ]
}
```

Obsługa zdarzeń z webhooka:

| Zdarzenie | Zapis | Wpływ na serię |
|---|---|---|
| `email.delivered` | `outbox_emails.status='sent'`, zdarzenie `nurture_sent` | – |
| `email.opened` | zdarzenie (wskazówka) | zdejmuje gałąź „nie otworzył” |
| `email.clicked` | zdarzenie z adresem docelowym (bez PII w metrykach) | link do kalkulatora → gałąź `clicked_calc`; link „Umów rozmowę” → oczekiwanie na lead |
| `email.bounced` (twardy) | `status='unsubscribed'`, kontakt oznaczony | koniec serii, adres wykluczony |
| `email.complained` | jak wyżej + `consents.granted=false` | koniec; adres na liście blokującej |
| `contact.updated` z `unsubscribed=true` | synchronizacja do `consents` | koniec serii |

Odrzucone: prowadzenie serii w Broadcasts / Automations Resend jako silniku (rozgałęzianie na zdarzenia z kalkulatora i formularza leada wymaga danych, które są w Supabase; zgody i ich wersje też); zewnętrzny ESP (kolejny procesor PII i kopia bazy). Do rewizji, jeśli Automations Resend obejmą warunki na zdarzeniach zewnętrznych.

### 2.6 Zgody i prawo

**Trzy osobne elementy przy formularzu** (kolejność: informacja → zgoda e-mail → zgoda telefon). Treści przykładowe – **do weryfikacji przez prawnika**; administratorem danych jest Aura Expert sp. z o.o. (decyzja zleceniodawcy z 12.11.2026), kontakt do IOD: iod@auraexpert.pl (decyzja zleceniodawcy z 12.11.2026). Identyfikator wersji tekstu (np. `rodo-v1-2026-11`) trafia do `consents.text_version` (02). Jeżeli zgody marketingowe zebrane dotąd (stara strona, CRM Aura) wskazują spółkę pod nazwą wycofaną decyzją z 12.11.2026 (pełna nazwa – w historii repozytorium, wersja sprzed 12.11.2026; 01, pkt 2), prawnik musi potwierdzić, czy pozostają ważne dla Aura Expert sp. z o.o., czy trzeba je zebrać ponownie.

1. **Informacja RODO** (tekst stale widoczny pod formularzem; checkbox „zapoznałam/em się” tylko jeśli prawnik tego wymaga – nie jest zgodą):

> Administratorem Twoich danych jest Aura Expert sp. z o.o., ul. Bolkowska 2A/28, 01-466 Warszawa. Adres e-mail, imię i wynik quizu przetwarzamy, aby dostarczyć Ci zamówiony wynik i – jeśli wyrazisz zgodę – wysyłać informacje o ubezpieczeniach dla branży beauty. Podstawa: podjęcie działań na Twoje żądanie (art. 6 ust. 1 lit. b RODO) [alternatywnie lit. f – do rozstrzygnięcia] oraz Twoja zgoda (art. 6 ust. 1 lit. a RODO). Dane przechowujemy do wycofania zgody, a niepotwierdzone adresy usuwamy po 7 dniach. Masz prawo dostępu, sprostowania, usunięcia, ograniczenia, przenoszenia, sprzeciwu i skargi do Prezesa UODO. Pełna informacja: beautypolisa.eu/rodo.

2. **Zgoda na e-mail** (checkbox, domyślnie odznaczony, niewymagany do otrzymania wyniku):

> ☐ Chcę otrzymywać od Aura Expert sp. z o.o. na podany adres e-mail informacje o ubezpieczeniach dla branży beauty: serię 4 wiadomości o OC oraz okazjonalne aktualizacje. Zgodę mogę wycofać w każdej chwili linkiem w wiadomości.

Podstawa wskazana w zadaniu: art. 10 ustawy o świadczeniu usług drogą elektroniczną. **Uwaga [hipoteza – do weryfikacji przez prawnika]:** od 10.11.2024 r. obowiązuje Prawo komunikacji elektronicznej, które zastąpiło art. 172 Prawa telekomunikacyjnego i uchyliło art. 10 u.ś.u.d.e. – zgoda na komunikację marketingową opiera się obecnie na art. 398 PKE. Treść klauzuli i odwołanie do przepisu ma ustalić prawnik; mechanika (osobny checkbox, dowód w `consents`, double opt-in) nie zależy od tego, który przepis zostanie wskazany.

3. **Zgoda na kontakt telefoniczny** (checkbox wyłącznie tam, gdzie zbieramy numer: formularz leada, „Umów rozmowę”; w quizie numeru nie ma, więc checkbox nie występuje):

> ☐ Wyrażam zgodę na kontakt telefoniczny ze strony Aura Expert sp. z o.o. pod podanym numerem w celu przedstawienia informacji o ubezpieczeniach dla branży beauty. Zgodę mogę wycofać w każdej chwili.

Podstawa wskazana w zadaniu: art. 172 Prawa telekomunikacyjnego – ta sama uwaga o PKE jak wyżej.

**Reguły projektowe (anty-ciemne wzorce):** żadne pole zgody nie jest zaznaczone domyślnie; zgody nie są łączone w jeden checkbox ani z regulaminem; wynik i dokumenty są dostępne bez zgody marketingowej; przyciski „Zacznij quiz” i „Pomiń e-mail” mają tę samą wagę wizualną; brak liczników, komunikatów „tylko dziś”, „zostało 3 miejsc”, „inni już sprawdzili”; brak fałszywych powiadomień o aktywności; rezygnacja jednym kliknięciem i strona `/rezygnacja` bez logowania; potwierdzenie rezygnacji bez próby zatrzymania; strona preferencji zamiast „wszystko albo nic”; w e-mailach stopka z pełną nazwą administratora i adresem.

**Obowiązki informacyjne dystrybutora (ustawa o dystrybucji ubezpieczeń) – gdzie w lejku** [zakres do weryfikacji przez prawnika; Aura Expert jest agentem ubezpieczeniowym – 01, pkt 2, decyzja z 12.11.2026]:

| Obowiązek | Etap lejka | Miejsce |
|---|---|---|
| Firma, adres, status dystrybutora (agent ubezpieczeniowy), numer wpisu w Rejestrze Pośredników Ubezpieczeniowych (11229690/A) i sposób jego weryfikacji (https://rpu.knf.gov.pl/) | każdy kontakt z treścią | stopka wszystkich stron i e-maili (skrót) + `/o-nas#dystrybutor` (pełna treść) |
| Charakter wynagrodzenia (prowizja od zakładu uwzględniona w składce; agent może otrzymywać także inny rodzaj wynagrodzenia); zakłady ubezpieczeń, na rzecz których działa agent (10 zakładów); brak udziałów ≥ 10% – wg ujawnienia Aura Expert (00, D37; `legal-distributor.json`) | przed propozycją umowy; przed wyjściem do zakupu online (NNW) lub wniosku (grupowe) – link „Informacje o agencie” przy przycisku | `/o-nas#dystrybutor`; strona sukcesu formularza leada; pierwsza wiadomość doradcy do leada; strony NNW i grupowe obok przycisków wyjścia |
| Procedura reklamacji (pisemnie: ul. Bolkowska 2A/28, 01-466 Warszawa; ustnie: +48 504 400 901 lub do protokołu; e-mail: reklamacje@auraexpert.pl), skargi i pozasądowe rozwiązywanie sporów (Rzecznik Finansowy, www.rf.gov.pl) – 00, D37 | j.w. | `/o-nas#dystrybutor`, `/kontakt`, stopka e-maili serii (link) |
| OWU i dokument informacyjny o produkcie (IPID) przed zawarciem umowy | strona produktowa / kontakt z doradcą | `/dokumenty` z wersjami OWU (05), link ze stron produktowych i z E1/E3 |
| Analiza potrzeb klienta przed zaproponowaniem umowy | po kontakcie doradcy, przed wnioskiem | poza portalem beautypolisa.eu (00, D32): **OC** – analiza potrzeb (APK) pod osobistym linkiem w serwisie portal.beautypolisa.eu (CRM Aura Expert), podpisywana przez klienta razem z wnioskiem; **Tax Protect** – prowadzi doradca (ten sam link dopiero w etapie 2); **utrata dochodu** – w procesie wniosku na utratadochodu.pl [gdzie dokładnie – do potwierdzenia]; **NNW dzieci kupowane online** – na platformie Colonnade [do potwierdzenia]; **ERGO Życie w Biznesie** – we wniosku na ergo.auraexpert.pl albo z doradcą [do potwierdzenia]; **ERGO Razem** – ankieta medyczna w kalkulatorze, potem rozmowa z agentem [gdzie analiza potrzeb – do potwierdzenia]; **pozostałe produkty** – doradca. Formularz leada zbiera tylko dane kontekstowe i nie zastępuje analizy (02, decyzja 10); `konsultacja.beautypolisa.eu` nie jest analizą potrzeb |
| Zastrzeżenie: treści portalu i kalkulator to informacja, nie oferta w rozumieniu art. 66 Kodeksu cywilnego; zakres ochrony określają OWU | kalkulator, quiz, e-maile | adnotacja pod każdym wynikiem i w stopce E0–E4 |

Landing magnesu sam w sobie nie jest czynnością dystrybucyjną, ale pochodzi od dystrybutora – stąd skrócona informacja w stopce każdej strony. Pełne obowiązki „przed zawarciem umowy” realizuje Aura Expert jako agent – przez doradcę w pierwszym kontakcie; portal ma zapewnić, że klient wcześniej widział, kim jest dystrybutor i gdzie są OWU.

---

## 3. Kampania startowa portalu (30 dni)

Rama „Canva creator” ma sześć etapów: brief → kalendarz → inwentarz zasobów → projekty Canva → copy → kolejkowanie. **Ten dokument dostarcza etapy 1–3 i 5 (brief, kalendarz, inwentarz, copy). Etapy 4 i 6 – generowanie projektów w Canva oraz kolejkowanie publikacji – wymagają osobnej, wyraźnej zgody właściciela oraz dostępu do kont Canva, Meta Business Suite, LinkedIn i Resend; nie są częścią tej koncepcji i nie zostały wykonane.**

### 3.1 Brief kampanii

| Pole | Treść |
|---|---|
| Cel | (1) Uruchomić portal jako pierwotne źródło informacji o programie OC dla branży beauty (01, pkt 7 – brak publicznych źródeł); (2) zbudować bazę e-mail z potwierdzoną zgodą; (3) pierwsze leady OC przez kalkulator. Mierniki w pkt 4.1 |
| Grupa | Persony z 05: właścicielka salonu 1–8 osób, kosmetolog JDG, fryzjer, linergistka, stylistka paznokci, tatuażysta, trycholog, masażysta (00, D46 e); wtórnie manager sieci (LinkedIn) |
| Przekaz główny | „Wiesz, ile kosztuje OC Twojego gabinetu? Sprawdź w 60 sekund.” |
| Przekazy wspierające | Program OC z ERGO Hestią we współpracy z Fundacją Beauty Razem; dokumenty, których używa się w salonie (zgoda, checklisty); bez sprzedaży online – rozmowa z doradcą wtedy, gdy klient chce |
| Ton | Ekspercki, ciepły, konkretny. Mówimy „Ty”, unikamy form rodzajowych tam, gdzie się da („Twoje zabiegi”, „wykonujesz”). Zakaz straszenia („jedno roszczenie zrujnuje Twój salon”), pilności, wykrzykników, emoji w nadmiarze |
| Elementy marki (01, pkt 2) | Granat `#2a3b69` – tła i typografia; róż `#e11d48` – akcent CTA, maks. ok. 10 % powierzchni; tło `#fafafa`; tekst `#1e293b`; tryb ciemny `#0f172a` (Stories); Montserrat Bold (nagłówki) / Regular i Medium (treść); logo poziome PNG z repo (`BeautyPolisa_logo_podstawowe_poziome.png`) – brak wersji białej i monochromatycznej [luka] |
| Ubezpieczyciele i partnerzy jako dowód | ERGO Hestia (program nr WA50/003353/24/A), Colonnade, ENEL-MED, LUX MED, Fundacja Beauty Razem – **wyłącznie jako nazwy tekstowe** do czasu potwierdzenia umownego zasad użycia logotypów i treści (05, pytanie 2) |
| Kanały | Instagram (feed, Reels, Stories), Facebook (strona), LinkedIn (strona Aura Expert + profil doradcy [założenie]), e-mail (tylko adresy z udokumentowaną zgodą) |
| Zakazy | Ceny inne niż z cennika programu (kwoty zawsze jako „składka wg taryfy programu”, z zastrzeżeniem art. 66 KC i odwołaniem do OWU w nocie dystrybutora lub stopce); składki Tax Protect spoza taryfy wariantów (`tax_warianty`) i kwoty przy przychodach powyżej 3 mln zł (tam wyłącznie „wycena indywidualna”); obietnice ochrony; wymyślone opinie i „historie klientek”; liczby bez źródła (koszt rotacji 15 000 zł); logotypy partnerów; grafiki z generowanymi osobami przedstawianymi jako klientki lub zespół |
| Zgody | Posty organiczne – bez dodatkowych; e-maile kampanii C1–C3 – wyłącznie do subskrybentów portalu z potwierdzoną zgodą oraz do kontaktów z CRM Aura **tylko po audycie zgód** (01, pkt 5.2: `crm_companies`, `email_messages` – status zgód nieznany) |
| Budżet mediowy | Brak płatnych kampanii w pierwszych 30 dniach [założenie]; decyzja o Meta Ads po danych z lejka i wdrożeniu zgód na piksele przez Zaraz (02) |

### 3.2 Kalendarz 30 dni

Dzień 1 = dzień uruchomienia portalu (data nieznana – 05 zakłada styczeń). Ścieżka „Canva (social)” = projekt graficzny z szablonu (pkt 3.3); „Tylko tekst” = post bez grafiki lub nagranie własne. Kolumna „Uwagi” oznacza konflikty (K) i sezonowość (S).

| Dzień | Kanał | Ścieżka | Temat | Typ zasobu | Kąt copy | Uwagi |
|---|---|---|---|---|---|---|
| 1 | Instagram feed | Canva (social) | Startujemy: portal BeautyPolisa | post 1080×1080 (szablon A) | dlaczego powstał – pierwotne źródło o programie OC | caption 1 |
| 1 | Facebook | Canva (social) | j.w. (ten sam projekt) | post 1080×1080 | j.w. | reuse projektu |
| 1 | LinkedIn | Tylko tekst | Start portalu z perspektywy doradcy | post tekstowy | branża bez publicznego źródła o programie | post LI 1 |
| 2 | Instagram Stories | Canva (social) | Quiz: składka OC w 60 sekund | 3 klatki 1080×1920 + link | „zaznacz rodzaj działalności, zobacz składkę” | tryb ciemny `#0f172a` |
| 3 | E-mail | Tylko tekst | C1 „Startujemy…” | e-mail | quiz + co znajdziesz na portalu | **K:** tylko adresy ze zgodą; CRM po audycie |
| 4 | Instagram feed | Canva (social) | Taryfa OC według rodzaju działalności | karuzela 5 slajdów (szablon B) | edukacja: trzy taryfy, listy zabiegów nr 1 i 2, lista nr 3 – podologia (41 pozycji), jeden zabieg z innej listy – taryfa pełna, zabiegi wymagające ankiety | caption 2; **S:** ever-green |
| 5 | Facebook | Tylko tekst | „Czy stylistka paznokci musi mieć OC?” | post-pytanie | dyskusja, odpowiedź w komentarzu z linkiem do A1.1 | bez twierdzeń prawnych o obowiązku |
| 6 | Instagram Reels | Tylko tekst (scenariusz) | Hook 1: gabinet kosmetologiczny vs salon fryzjerski | Reels 15 s, nagranie własne | taryfa OC wynika z rodzaju działalności i listy zabiegów | okładka z szablonu A |
| 8 | Instagram feed | Canva (social) | Co przygotować do wniosku OC | post 1080×1080 | lista z ankiety (NIP, REGON, szkodowość 3 lat, zgody, kwalifikacje) | link do A3.1 |
| 9 | LinkedIn | Tylko tekst | Odpowiedzialność karno-skarbowa właściciela | post tekstowy | Tax Protect sekcja 1 i 2 – składki wg taryfy na stronie produktu | post LI 2; **S:** I–II podatki |
| 10 | Instagram Stories | Canva (social) | Pytanie dnia: uczulenie na farbę | 2 klatki z naklejką pytania | zbieramy pytania do FAQ | odpowiedzi tylko ogólne, bez oceny przypadków |
| 11 | Facebook | Canva (social) | Co przygotować do wniosku OC | post 1080×1080 (reuse z dnia 8) | j.w. | reuse |
| 12 | E-mail | Tylko tekst | C2 „Zgoda na zabieg…” | e-mail | magnes 2 | **K:** publikacja dopiero po zatwierdzeniu wzoru przez prawnika |
| 13 | Instagram feed | Canva (social) | Zgoda na zabieg: 7 elementów | karuzela 5 slajdów | co powinna zawierać zgoda, dlaczego pyta o nią ankieta OC | caption 3; **K:** j.w. |
| 14 | Instagram Reels | Tylko tekst (scenariusz) | Hook 2: trzy rzeczy, o które zapyta ubezpieczyciel | Reels 15 s | szkodowość, zabiegi wymagające ankiety, zgody | – |
| 15 | – | – | Przegląd KPI połowy kampanii | – | korekta dni 16–30 wg danych | wewnętrzne |
| 16 | Instagram feed | Canva (social) | Jak zgłosić szkodę – 4 kroki | post 1080×1080 | proces, nie strach | caption 4; treść do weryfikacji z OWU |
| 17 | Facebook | Canva (social) | j.w. (reuse) | post 1080×1080 | j.w. | reuse |
| 18 | Instagram Stories | Canva (social) | Kto odpowiada na Wasze pytania | 3 klatki | doradca imiennie (E-E-A-T, 05) | **K:** wymaga zdjęcia zespołu – luka |
| 19 | LinkedIn | Tylko tekst | Czego nauczyliśmy się po 2 tygodniach portalu | post tekstowy | tylko realne dane z lejka; bez liczb – bez posta | zależny od dnia 15 |
| 20 | Instagram feed | Canva (social) | Kontrola w salonie: sanepid, ZUS, US | karuzela 5 slajdów | magnes 3; Tax Protect jako „co, jeśli spór” | caption 5; **K:** po weryfikacji prawnej listy; **S:** I–II, III–V |
| 22 | Instagram Reels | Tylko tekst (scenariusz) | Hook 3: liczba osób wykonujących zabiegi | Reels 15 s | 6–8 osób +25%, więcej niż 8 – wycena indywidualna na podstawie ankiety ERGO Hestii | – |
| 23 | Facebook | Canva (social) | Zespół do 8 osób – jedna polisa OC | post 1080×1080 | właścicielki zatrudniające | – |
| 24 | E-mail | Tylko tekst | C3 „Kontrola w salonie…” | e-mail | magnes 3 | **K:** jak dzień 20 |
| 25 | Instagram feed | Canva (social) | Grupowe ERGO dla beauty – od 58 zł/os./mies. | post 1080×1080 | benefity w małym salonie, moduły MediOpieki | caption 6; cena „wg cennika programu”; **S:** priorytet XI–XII; przy starcie we IX zamienić na edukację NNW dzieci |
| 26 | Instagram Stories | Canva (social) | Q&A: Wasze pytania o OC | 3 klatki z odpowiedziami | odpowiedzi z dnia 10 | ogólne, bez oceny przypadków |
| 27 | LinkedIn | Tylko tekst | Benefity a rotacja – jak policzyć na własnych liczbach | post tekstowy | kalkulator rotacji (magnes 4) | bez liczby 15 000 zł |
| 28 | Instagram feed | Canva (social) | Najczęstsze pytanie miesiąca | post 1080×1080 | odpowiedź z FAQ portalu | – |
| 29 | Facebook | Tylko tekst | Zaproszenie do rozmowy z doradcą | post | bez pilności, z informacją o dystrybutorze | – |
| 30 | Instagram feed | Canva (social) | 30 dni BeautyPolisa – co dalej | post 1080×1080 | podziękowanie, zapowiedź kalendarza treści z 05 | – |

Razem: 17 pozycji Canva, 3 e-maile, 4 posty LinkedIn, 3 Reels, 3 posty tekstowe FB. Reguły konfliktów: maks. jeden e-mail tygodniowo do całej bazy (seria nurture liczy się osobno, bo trafia do osób, które o nią poprosiły); Reels i post w feedzie nie tego samego dnia; żadna publikacja o magnesach 2 i 3 przed zatwierdzeniem prawnym dokumentów; przy innym terminie startu przesuwamy pozycje oznaczone S zgodnie z nakładką sezonową z 05.

### 3.3 Inwentarz slotów szablonów i tabela luk

**Szablon A – post kwadratowy 1080×1080**

| Slot | Typ | Specyfikacja | Treść przykładowa (dzień 1) |
|---|---|---|---|
| `Hero_Image` | obraz | 1080×1080, bezpieczny obszar tekstu 880×880; nakładka granat `#2a3b69` 55–65 % krycia | zdjęcie stanowiska pracy w salonie (dłonie, narzędzia) – brak w repo |
| `Headline` | tekst | ≤ 40 znaków, Montserrat Bold 64–72 px, biały | „Ile kosztuje OC Twojego gabinetu?” |
| `Subline` | tekst | ≤ 90 znaków, Montserrat Regular 30–34 px, biały 90 % | „Quiz: 60 sekund, bez e-maila. beautypolisa.eu” |
| `Logo` | obraz | wersja biała na granacie, wys. 72 px, prawy dolny róg | wymaga wersji białej – luka |

**Szablon B – karuzela 5 slajdów 1080×1350**

| Slajd | Sloty | Specyfikacja |
|---|---|---|
| 1 (okładka) | `Cover_Title` (≤ 50 zn.), `Cover_Sub` (≤ 80 zn.), `Logo`, `Swipe_Hint` | tło granat, akcent różowy pasek, typografia jak w A |
| 2–4 (treść) | `Slide_Number`, `Slide_Title` (≤ 40 zn.), `Slide_Body` (≤ 60 słów), `Slide_Icon` | tło `#fafafa`, tekst `#1e293b`, ikona liniowa granatowa 160 px |
| 5 (CTA) | `CTA_Title` (≤ 40 zn.), `CTA_Text` (≤ 90 zn.), `URL`, `Logo`, `Distributor_Note` (≤ 120 zn.) | tło granat; nota dystrybutora: „Aura Expert sp. z o.o. – [status do potwierdzenia]. Informacja, nie oferta.” |

**Tabela luk (w repozytorium są wyłącznie: logo poziome PNG, `AEX.png`, `AnkietaBPEH.pdf`):**

| Potrzebny zasób | Ilość | Użycie | Źródło do decyzji |
|---|---|---|---|
| Zdjęcia stanowisk pracy wg zawodu – 8 zawodów (kosmetolog, fryzjer, podolog, linergistka, stylistka paznokci, tatuażysta, trycholog, masażysta; 00, D46 e) | 8 | `Hero_Image`, okładki karuzel, OG strony `/dla-kogo/*` | sesja własna lub stock z licencją komercyjną; bez generowania osób |
| Portret doradcy / zespołu | 2 | Stories dzień 18, nadawca e-maili, `/o-nas` | sesja własna |
| Zestaw ikon liniowych (rodzaje działalności, dokument, tarcza, kontrola, zespół, kalkulator) | 10–12 | `Slide_Icon`, strony produktowe | biblioteka Canva lub własny zestaw SVG w repo |
| Logo w wersji białej i monochromatycznej, plik wektorowy | 1 komplet | wszystkie szablony | od właściciela marki |
| Logotypy partnerów (ERGO Hestia, Colonnade, ENEL-MED, LUX MED, Fundacja Beauty Razem) | 5 | dopiero po zgodzie umownej | partnerzy |
| Ilustracja procesu „zgłoszenie szkody – 4 kroki” | 1 | dzień 16, `/szkoda` | własna, z ikon |

### 3.4 Budżet generowania (do zatwierdzenia)

| Pozycja | Liczba | Komentarz |
|---|---|---|
| Projekty Canva wg kalendarza | 17 | 9 postów A, 3 karuzele B, 5 zestawów Stories |
| Kandydaci na projekt | 2 dla 8 pozycji kluczowych (dni 1, 2, 4, 13, 16, 20, 25, 30), 1 dla pozostałych | 25 generowanych wersji |
| Wywołania API (orientacyjnie) | ok. 70–90 | tworzenie / autofill 25, eksport 20, przesłanie zasobów 15, zmiana formatu IG → FB → Stories 10, odczyt i komentarze 10–20 |
| Generowanie obrazów AI | 0 w wariancie bazowym | wyłącznie tła abstrakcyjne i ikony, jeśli brak zdjęć; żadnych osób |
| Czas pracy marketingu | 10–14 h | copy, akceptacja kandydatów, kolejkowanie |
| Czas doradcy | 3–4 h | akceptacja merytoryczna 17 projektów i 3 e-maili |

Budżet jest szacunkiem [hipoteza]; limity i koszty zależą od planu Canva i zakresu udzielonego dostępu. Uruchomienie generowania wymaga pisemnej akceptacji tej tabeli przez właściciela.

### 3.5 Copy

Wszystkie ceny wyłącznie z cennika programu, opisane jako „składka wg taryfy programu” (składki są sztywne – bez dopisków „orientacyjna” czy „do potwierdzenia”; składka OC jest stała, gdy zabiegi wykonuje do 8 osób i żaden nie wymaga ankiety indywidualnej oceny ryzyka; w pozostałych przypadkach ustala ją indywidualnie ERGO Hestia na podstawie ankiety i kwoty nie podajemy – 00, D49 i D51); zastrzeżenie art. 66 KC i odwołanie do OWU – w nocie dystrybutora. Treści o dokumentach (zgoda, checklista) publikowane dopiero po zatwierdzeniu prawnym.

**Sześć podpisów Instagram / Facebook** (hook → korzyść → CTA → hashtagi)

1. (dzień 1) Gabinet kosmetyczny, kosmetologiczny czy salon fryzjerski? W programie OC dla branży beauty (ERGO Hestia) składka zależy od rodzaju działalności i listy zabiegów. → Trzy taryfy programu: zabiegi z jednej listy – taryfa tej listy, choć jeden z innej – taryfa pełna, a przy zabiegach wymagających ankiety ERGO Hestii – wycena indywidualna. Quiz na portalu pokaże Ci taryfę i składkę w 60 sekund – bez podawania e-maila. → Link w bio: quiz składki OC. → #beautypolisa #ockosmetyczki #salonkosmetyczny #kosmetolog #beautybiznes
2. (dzień 4) Która taryfa OC jest Twoja? Przesuń, żeby sprawdzić. → „Gabinety kosmetyczne i fryzjerskie”: tylko gabinet kosmetyczny, salon fryzjerski lub salon masażu (także razem) – od 400 zł/rok. „Gabinety kosmetologiczne”: tylko gabinet kosmetologiczny lub salon tatuażu (także razem) – od 650 zł/rok. „Gabinety kosmetyczne, kosmetologiczne, fryzjerskie i podologiczne”: gabinet podologiczny (z innymi rodzajami lub bez) albo gabinet kosmetyczny, salon fryzjerski lub salon masażu razem z gabinetem kosmetologicznym lub salonem tatuażu – od 850 zł/rok. Kwoty wg taryfy programu przy sumie gwarancyjnej 100 000 zł i do 5 osobach wykonujących zabiegi. Zabiegi wymagające ankiety ERGO Hestii (Aneks nr 5) – wycena indywidualna. → Zapisz post i policz składkę: beautypolisa.eu/kalkulator/oc → #ockosmetologa #makijazpermanentny #podolog #fryzjer #beautypolisa
3. (dzień 13) Zgoda na zabieg to nie podpis na kolanie pięć minut przed laserem. → Przygotowaliśmy wzór zgody i checklistę dokumentacji – to dokumenty, o które pyta też ankieta do ubezpieczenia OC. Otwierasz od razu online, kopię dostajesz na e-mail. → Pobierz: beautypolisa.eu/baza-wiedzy/zgoda-na-zabieg-wzor → #zgodanazabieg #dokumentacjasalonu #linergistka #kosmetolog #beautypolisa
4. (dzień 16) Klientka zgłasza powikłanie. Co robisz w pierwszych 24 godzinach? → Kolejność zamiast paniki: zabezpieczasz dokumentację (zgoda, karta zabiegu, zdjęcia), nie podejmujesz zobowiązań wobec klientki bez konsultacji z doradcą, zgłaszasz zdarzenie ubezpieczycielowi. Na portalu opisaliśmy cztery kroki zgłoszenia szkody z OC. → Zapisz na później: beautypolisa.eu/szkoda → #reklamacjazabiegu #ocbeauty #salonkosmetyczny #beautypolisa
5. (dzień 20) Sanepid, ZUS, urząd skarbowy – trzy kontrole, jedna checklista. → Zaznaczasz, co masz, widzisz, czego brakuje. Online bez logowania, PDF na e-mail. A jeśli kontrola skończy się sporem podatkowym – Tax Protect (Colonnade) to ochrona karno-skarbowa właściciela i jeden pełny spór podatkowy w roku dla firmy. Zakres i składki wg taryfy programu – na stronie produktu. → Link w bio: checklista kontroli → #kontrolasanepidu #taxprotect #wlascicielkasalonu #beautybiznes #beautypolisa
6. (dzień 25) Benefity nie są tylko dla korporacji. → Grupowe ERGO dla beauty: pakiety od 58 zł za osobę miesięcznie (wg cennika programu) z modułami MediOpieki – m.in. diagnostyka, rehabilitacja, zdrowie psychiczne, tele-EKG, assistance domowy. Dla salonów, które chcą zatrzymać ludzi, a nie tylko ich rekrutować. → Policz na własnych liczbach: beautypolisa.eu/baza-wiedzy/kalkulator-rotacji → #benefitypracownicze #grupoweergo #salonfryzjerski #managerkasalonu #beautypolisa

**Dwa posty LinkedIn**

Post 1 (dzień 1, profil doradcy / strona Aura Expert):

> Od dziś działa beautypolisa.eu – portal o ubezpieczeniach dla branży beauty, który prowadzimy w Aura Expert.
>
> Powód jest prosty. Program OC dla branży beauty realizowany z ERGO Hestią we współpracy z Fundacją Beauty Razem nie ma dotąd żadnego publicznego opisu: ani list zabiegów programu, ani taryfy według rodzaju działalności i listy zabiegów, ani zasad, kiedy potrzebna jest wycena indywidualna. Kosmetolożki pytają o to na grupach, a odpowiedzi są przypadkowe.
>
> Na portalu znajdziesz: quiz, który z rodzaju działalności i liczby osób pokazuje taryfę i składkę (bez podawania e-maila), kalkulator składki wg taryfy programu, opis zgłoszenia szkody krok po kroku oraz dokumenty do użycia w salonie – wzór zgody na zabieg i checklistę kontroli (po weryfikacji prawnej).
>
> Nie sprzedajemy polis online. Portal informuje, a rozmowa z doradcą jest wtedy, gdy ktoś o nią poprosi.
>
> Jeśli prowadzisz salon albo szkolisz branżę – chętnie usłyszę, czego brakuje. Link w komentarzu.

Post 2 (dzień 9, sezon podatkowy):

> Właściciel salonu odpowiada za rozliczenia osobiście – to nie jest odpowiedzialność „firmy”, tylko konkretnej osoby. Mało kto o tym myśli, dopóki nie przyjdzie wezwanie.
>
> Tax Protect (Colonnade) ma dwie sekcje: pierwsza to ochrona karno-skarbowa właściciela lub zarządu (sumy 50 000 lub 100 000 zł), druga – ochrona podatkowa firmy obejmująca jeden pełny spór podatkowy w roku (sumy od 250 000 do 3 000 000 zł; przychody powyżej 3 mln zł – wycena indywidualna).
>
> Składki są stałe, wg taryfy programu – warianty sum ze składką roczną znajdziesz na portalu. Jest tam też opis obu sekcji i checklista przygotowania do kontroli sanepidu, ZUS i urzędu skarbowego.
>
> Nie zachęcam do kupowania „na wszelki wypadek”. Zachęcam do sprawdzenia, czy w Twojej sytuacji to ryzyko jest realne. beautypolisa.eu/ubezpieczenia/tax-protect

(Twierdzenie o odpowiedzialności osobistej – do weryfikacji przez prawnika przed publikacją.)

**Trzy hooki do Reels (15 s)**

1. „Prowadzisz gabinet kosmetologiczny i myślisz, że za OC płacisz tyle co salon fryzjerski obok? Składka zależy od rodzaju działalności i listy zabiegów – to dwie różne taryfy programu. Sprawdź swoją w quizie, link w bio.” (tekst na ekranie: „rodzaj działalności + lista zabiegów = taryfa”)
2. „Trzy rzeczy, o które zapyta Cię ubezpieczyciel, zanim wyceni OC salonu: szkodowość z trzech lat, zabiegi wymagające ankiety ERGO Hestii, formularze zgody na zabieg. Masz wszystkie? Lista na portalu.” (tekst: „1 · 2 · 3”)
3. „Do pięciu osób wykonujących zabiegi – składka z taryfy. Sześć do ośmiu – o 25% wyższa. Więcej niż osiem – wycena indywidualna na podstawie ankiety. Pokazuję to w kalkulatorze.” (nagranie ekranu kalkulatora)

**Trzy e-maile kampanii** (do subskrybentów z potwierdzoną zgodą)

C1 (dzień 3)

| Temat (≤ 50) | Startujemy. Sprawdź składkę OC swojego gabinetu |
|---|---|
| Preheader (≤ 90) | Nowy portal o ubezpieczeniach dla beauty: quiz bez e-maila, kalkulator, dokumenty. |

> Cześć {imię},
>
> piszę, bo od dziś działa beautypolisa.eu – portal, na którym zbieramy w jednym miejscu to, o co pytacie najczęściej.
>
> **Quiz składki OC.** Zaznaczasz rodzaj działalności i liczbę osób wykonujących zabiegi, a w 60 sekund widzisz taryfę programu OC (ERGO Hestia), składkę roczną dla każdej sumy gwarancyjnej i to, czy potrzebna jest wycena indywidualna. Bez podawania e-maila.
>
> **Kalkulator składki.** Rodzaj działalności, liczba osób wykonujących zabiegi, suma gwarancyjna 100 000 / 200 000 / 300 000 zł i klauzula ochrony prawnej – i składka roczna wg taryfy programu, do grosza (zabiegi wymagające ankiety ERGO Hestii i więcej niż 8 osób – wycena indywidualna na podstawie ankiety).
>
> **Zgłoszenie szkody krok po kroku** oraz – w kolejnych tygodniach – wzór zgody na zabieg i checklista kontroli, po weryfikacji prawnej.
>
> Portal nie sprzedaje polis. Jeśli po sprawdzeniu taryfy i składki chcesz porozmawiać – zostawiasz kontakt, odzywam się w ciągu jednego dnia roboczego.
>
> **[Zacznij od quizu]**
>
> {podpis, stopka dystrybutora, link rezygnacji}

(ok. 160 słów)

C2 (dzień 12)

| Temat (≤ 50) | Zgoda na zabieg: wzór i checklista dokumentów |
|---|---|
| Preheader (≤ 90) | Dokumenty, o które pyta ankieta OC – gotowe do użycia w salonie, otwierane od razu. |

> Cześć {imię},
>
> ankieta do ubezpieczenia OC w programie pyta między innymi o formularze zgody na zabieg i kwalifikacje personelu. To nie przypadek – w razie roszczenia to właśnie te dokumenty są oglądane jako pierwsze.
>
> Na portalu udostępniliśmy dwa narzędzia, zweryfikowane prawnie: **wzór zgody na zabieg** (wersja ogólna oraz warianty dla makijażu permanentnego, tatuażu i zabiegów z listy nr 2) i **checklistę dokumentacji** – co powinno powstać przed zabiegiem, w trakcie i po nim.
>
> Wypełniasz krótki formularz (e-mail i imię), dokumenty otwierają się od razu na stronie, kopia trafia na skrzynkę. Checklistę możesz odhaczać online – stan zostaje na Twoim urządzeniu.
>
> Jeśli masz własny wzór zgody i chcesz wiedzieć, czego mu brakuje – odpisz na tę wiadomość, porównam z listą.
>
> **[Otwórz wzór zgody i checklistę]**
>
> {podpis, stopka dystrybutora, link rezygnacji}

(ok. 150 słów)

C3 (dzień 24)

| Temat (≤ 50) | Kontrola w salonie: checklista na 3 urzędy |
|---|---|
| Preheader (≤ 90) | Sanepid, ZUS, urząd skarbowy – zaznacz, co masz, zobacz, czego brakuje. Bez logowania. |

> Cześć {imię},
>
> kontrola rzadko przychodzi w dobrym momencie, ale prawie zawsze pyta o to samo. Zebraliśmy te pytania w jedną interaktywną checklistę: moduł sanepidu, ZUS i urzędu skarbowego (plus PIP i UODO dla tych, którzy chcą pójść dalej).
>
> Otwierasz listę bez logowania, zaznaczasz, co masz – braki widzisz na górze. Po podaniu e-maila dostajesz PDF i zapis postępu, żeby wrócić do listy z innego urządzenia.
>
> Jedna rzecz, o której warto wiedzieć wcześniej: kontrola skarbowa może skończyć się sporem, a spór kosztuje – czas, pełnomocnika, nerwy. Tax Protect (Colonnade) obejmuje ochronę karno-skarbową właściciela i jeden pełny spór podatkowy w roku dla firmy. Warianty sum ze składką roczną wg taryfy programu i opis zakresu są na portalu.
>
> **[Otwórz checklistę kontroli]**
>
> {podpis, stopka dystrybutora, link rezygnacji}

(ok. 150 słów)

---

## 4. Pomiar, testy, odpowiedzialność, narzędzia

### 4.1 KPI lejka magnesu 1

Dwie ścieżki: bezpośrednia (quiz → kalkulator → lead) i e-mailowa (quiz → e-mail → seria → lead). Baseline zero (01, pkt 6 – apex nie serwuje strony). Wartości to przedziały celów do rewizji po pierwszym kwartale, nie prognozy.

| Etap | Metryka | Cel [hipoteza] | Źródło pomiaru |
|---|---|---|---|
| Odwiedziny landing → start quizu | % sesji z `quiz_started` | 40–60 % | Analytics Engine (kolektor Aura) |
| Start → ukończenie | % `quiz_completed` / `quiz_started` | 60–80 % | j.w. |
| Ukończenie → kalkulator (ścieżka bezpośrednia) | % `quiz_to_calculator` | 25–40 % | j.w. |
| Kalkulator → lead | % `lead_submitted` / wejść z quizu | 5–12 % | j.w. + tabela `leads` (landing_path, utm) |
| Ukończenie → e-mail (ścieżka e-mailowa) | % `magnet_email_submitted` | 10–25 % | j.w. |
| E-mail → potwierdzenie zgody | % `magnet_confirmed` wśród zaznaczonych zgód | 50–70 % | Supabase |
| Potwierdzony → MQL (klik kalkulatora lub prośba o kontakt w 14 dni) | % zapisów z gałęzią `clicked_calc` lub `asked_contact` | 20–35 % | Supabase + webhooki Resend |
| MQL → kontakt (formularz leada / odpowiedź) | % `converted` + `paused_replied` | 25–45 % | Supabase |
| Kontakt → link wysłany → APK → wniosek złożony (OC, 00, D32) | % spraw z `wyslano_at`, `apk_at`, `zlozono_at` w 30 dni | [do ustalenia po pierwszym kwartale] | CRM Aura Expert (`crm_renewals`) – zestawienie zbiorcze bez danych osobowych; bez pikseli na stronie `/w/` |
| Kontakt → polisa | % leadów ze statusem `won` w 60 dni | 20–40 % | panel `/panel` (statusy z 02); numer polisy w CRM (`crm_renewals.nr_polisy`) |
| Higiena | odsetek rezygnacji na wiadomość; skargi | ≤ 0,5 %; ≤ 0,1 % | Resend |

Przykład skali [hipoteza]: 1000 odwiedzin landingu → ok. 500 startów → ok. 350 ukończeń → ok. 100 wejść do kalkulatora → ok. 8 leadów ścieżką bezpośrednią; równolegle ok. 60 e-maili → ok. 35 potwierdzonych → ok. 10 MQL → ok. 3–4 kontakty. Wniosek projektowy: ścieżka bezpośrednia jest głównym źródłem leadów, e-mail – źródłem powracających kontaktów i danych o zachowaniu; nie warto osłabiać pierwszej, żeby wzmocnić drugą.

### 4.2 Plan testów A/B (3 testy)

Przydział wariantu po stronie serwera (hash losowego identyfikatora w ciasteczku funkcjonalnym pierwszej strony, bez identyfikacji osoby [hipoteza prawna – do weryfikacji]), wariant jako wymiar zdarzeń w Analytics Engine i tag w Resend. Jeden test naraz na daną stronę.

| # | Test | Warianty | Metryka główna | Metryka ochronna | Próba [szacunek] |
|---|---|---|---|---|---|
| 1 | H1 landingu quizu | A „Sprawdź, ile kosztuje OC Twojego gabinetu” vs B „Jaką działalność prowadzisz? Zobacz składkę OC w 60 sekund” | start quizu | ukończenie quizu | ok. 400 odwiedzin na wariant (różnica 10 p.p. przy bazie 50 %) |
| 2 | Hierarchia CTA na ekranie wyniku | A „Policz składkę w kalkulatorze” jako główne, e-mail drugorzędne vs B „Wyślij mi wynik na e-mail” jako główne | przejścia do kalkulatora i podania e-maila (łącznie, ważone leadami) | leady z kalkulatora | ok. 350 ukończeń na wariant |
| 3 | Bramka magnesu 2 | A dostęp do dokumentów od razu na stronie sukcesu + kopia e-mailem vs B dostęp tylko z linku w e-mailu | pobrania PDF na 100 odwiedzin artykułu-nośnika | potwierdzone zgody, twarde odbicia | ok. 200 wysłanych formularzy na wariant |

### 4.3 Macierz odpowiedzialności

R – wykonuje, A – zatwierdza, C – konsultuje, I – informowany.

| Zadanie | Dev | Marketing | Doradca | Prawnik |
|---|---|---|---|---|
| Logika quizu i kalkulatorów (`packages/pricing`, JSON zabiegów i checklist) | R/A | I | C (zgodność z programem) | – |
| Landing, formularze, `/api/magnets`, webhook Resend, tabele | R/A | C | I | I |
| Treść wzoru zgody i checklisty kontroli | I | C (redakcja) | R (ekspert) | A |
| Klauzule zgód, `/rodo`, informacja dystrybutora (IDD) | I (wdraża wersje) | I | C | R/A |
| Copy e-maili E0–E4, C1–C3 i postów | I | R | A (merytoryka) | C |
| Szablony i projekty Canva (po zgodzie właściciela) | I | R/A | C | – |
| Konfiguracja Resend (nadawca, Audience, webhooki, rezygnacja) | R/A | C | I | I |
| Odpowiedzi na e-maile i leady, SLA 1 dzień roboczy | – | I | R/A | – |
| Dashboard KPI (Analytics Engine, Resend, panel) | R | A | I | – |
| Testy A/B | R | A | I | C (test 3 – zgody) |
| Zgody partnerów na nazwy i logotypy | – | I | R/A | C |

### 4.4 Narzędzia

| Narzędzie | Rola w lejku | Uwagi |
|---|---|---|
| Resend | Wysyłka E0–E4 i C1–C3, Audience jako lista blokująca, webhooki zdarzeń, nagłówki rezygnacji | już skonfigurowany w strefie (01, pkt 6); osobny klucz API (02) |
| Supabase (nowy projekt) | Subskrybenci, zgody z wersjami, dostarczenia, zapisy do serii, outbox, leady | zero dostępu `anon` do tabel z PII (02, decyzja 3) |
| Cloudflare | Workers (aplikacja + Cron `beautypolisa-jobs`), Turnstile, rate limit, Zaraz (tagi po zgodzie), Analytics Engine (lejek first-party) | kolektor Aura przez Service Binding (02, pkt 7.1) |
| Canva | Brand Kit (kolory, Montserrat, logo), 2 szablony z pkt 3.3, autofill, eksport, zmiana formatu | tylko po zgodzie właściciela i nadaniu dostępu |
| GA4 (przez Zaraz) lub Analytics Engine | GA4 wyłącznie po zgodzie – uzupełnienie dla marketingu; Analytics Engine jako podstawa lejka | zgodnie z 02, decyzja 11 |
| GitHub Actions | Budowa PDF-ów magnesów z MDX, walidacja JSON zabiegów i checklist, wdrożenia | 02, pkt 5.1 |
| Meta Business Suite, LinkedIn | Kolejkowanie publikacji z kalendarza | poza zakresem dokumentu |

### 4.5 Czego ten dokument NIE robi

- Nie generuje grafik ani projektów w Canva, nie tworzy szablonów ani Brand Kitu.
- Nie wysyła e-maili, nie tworzy kontaktów, Audience, webhooków ani kluczy w Resend.
- Nie publikuje ani nie kolejkuje postów w żadnym kanale.
- Nie zakłada wyników – każdy wskaźnik jest przedziałem hipotetycznym do zweryfikowania po starcie.
- Nie zastępuje opinii prawnej: klauzule zgód, treść wzoru zgody, checklisty i zakres informacji IDD wymagają zatwierdzenia przez prawnika.
- Nie ustala cen ani zakresów – wszystkie kwoty pochodzą z cennika programu (składki sztywne, taryfowe – rozstrzygnięte 11.11.2026; OC – bez ankiety indywidualnej oceny ryzyka, 00 D49), a zakres ochrony określają OWU.
- Nie modyfikuje istniejącego kodu w repozytorium ani nie tworzy plików poza tą sekcją.

---

## Decyzje

1. **Quiz bez bramki; e-mail opcjonalny dopiero po wyniku.** Uzasadnienie: wynik ma być natychmiastowy (G), a główna wartość quizu to kwalifikacja i skierowanie do kalkulatora (ścieżka bezpośrednia daje więcej leadów niż e-mailowa – pkt 4.1); spójne z 05, decyzja 5. Odrzucone: bramka przed wynikiem (spadek ukończeń, osłabienie linkowalności), dostarczenie wyniku tylko jako PDF.
2. **Magnes 3 = checklista kontroli (Tax Protect), nie kalkulator L4.** Uzasadnienie: produkt „Utrata dochodu” nie ma parametrów (01, pkt 3.5), więc magnes nie miałby kotwicy (A); Tax Protect ma zdefiniowane sekcje i sumy, a checklista ma dwa okna sezonowe. Odrzucone: kalkulator L4 jako magnes (brak oferty do pokazania), oba naraz (rozproszenie zespołu 1 autor + 1 recenzent z 05).
3. **Kalkulator rotacji liczy wyłącznie na liczbach użytkownika; ceny pakietów z aktywnej wersji cennika programu (58 / 68 / 76 zł – stawki sztywne, rozstrzygnięte 11.11.2026; wersja z datą obowiązywania zostaje jako ślad zmian taryfy).** Uzasadnienie: liczby z obecnej argumentacji sprzedażowej (15 000 zł, 50 zł podwyżki) nie mają źródła (05, pytanie 6). Odrzucone: wartości domyślne „średnie branżowe” (niecytowalne, podważają E-E-A-T).
4. **Double opt-in dla serii pielęgnującej; E0 transakcyjny i bez oferty.** Uzasadnienie: dowód zgody, jakość bazy, zgodność z newsletterem z 02 (F8); e-mail dostarczający nie powinien być informacją handlową. Odrzucone: single opt-in (więcej zapisów, słabszy dowód i dostarczalność), łączenie dostarczenia z pitchem.
5. **Orkiestracja serii w Supabase + Cron Worker; Resend jako dostarczenie, zdarzenia i lista blokująca.** Uzasadnienie: gałęzie zależą od zdarzeń z kalkulatora i formularza leada, które są w naszej bazie; zgody i wersje też. Odrzucone: Broadcasts / Automations Resend jako silnik, zewnętrzny ESP (kolejny procesor PII).
6. **Jeden endpoint `/api/magnets` z pięcioma warstwami ochrony z 02; wyniki jako strony bez PII z parametrami w adresie.** Uzasadnienie: jedna powierzchnia do zabezpieczenia, linki z e-maili działają bezterminowo i są udostępnialne. Odrzucone: osobne endpointy per magnes, strony wyniku z tokenami powiązanymi z osobą.
7. **PDF-y magnesów 2 i 3 budowane w CI z MDX jako assety statyczne; wynik quizu wyłącznie jako HTML.** Uzasadnienie: brak renderowania PDF w runtime Workers, wersjonowanie w repozytorium (02, pkt 2.5). Odrzucone: generowanie PDF na serwerze, zewnętrzne API do PDF.
8. **Trzy osobne elementy zgód, zgoda telefoniczna tylko tam, gdzie zbieramy numer; teksty wersjonowane w `consents.text_version`; zero ciemnych wzorców.** Uzasadnienie: dowód i czytelność, zgodność z 02, pkt 4.7. Odrzucone: jeden zbiorczy checkbox, domyślne zaznaczenia, zgoda jako warunek pobrania.
9. **Informacja dystrybutora warstwowo (stopka → `/o-nas` → `/dokumenty` → sukces leada → pierwszy kontakt).** Uzasadnienie: landing magnesu nie jest czynnością dystrybucyjną, ale klient ma zawsze wiedzieć, kto stoi za treścią; pełne obowiązki realizuje Aura Expert jako agent (przez doradcę) przed zawarciem umowy. Odrzucone: pełny tekst IDD na każdym landingu (szum), brak informacji do czasu kontaktu (ryzyko).
10. **Kampania organiczna przez 30 dni, partnerzy tylko jako nazwy, e-maile wyłącznie do bazy ze zgodą.** Uzasadnienie: brak danych do optymalizacji płatnych kampanii, brak zgód na piksele przed wdrożeniem Zaraz, nieznane zasady użycia logotypów i status zgód w CRM Aura. Odrzucone: Meta Ads od dnia 1, wysyłka do `crm_companies` bez audytu zgód.
11. **Analytics Engine jako podstawa pomiaru lejka, GA4 tylko po zgodzie przez Zaraz, Resend dla metryk e-mail** – zgodnie z 02, decyzja 11. Odrzucone: GA4 jako jedyne źródło (zależność od zgody dziurawi lejek).
12. **Generowanie w Canva dopiero po zatwierdzeniu budżetu z pkt 3.4 i nadaniu dostępu.** Uzasadnienie: koszty, dostęp do kont i akceptacja merytoryczna doradcy. Odrzucone: generowanie kandydatów „na próbę” bez zgody.
13. **Lejki kończą się prawdziwą ścieżką zakupu (pkt 0.1; 00, D32): osobisty link do APK i wniosku w serwisie portal.beautypolisa.eu opisujemy tylko przy OC i tylko słowami; Tax Protect – doradca prowadzi wniosek; utrata dochodu – utratadochodu.pl; pozostałe – formularz → doradca. Uzupełnione 13.11.2026 (00, D35, D36): NNW dzieci – zakup online na platformie ubezpieczyciela Colonnade (`https://bit.ly/szkolneNNW2026` → market.colonnade.pl) albo formularz → doradca; grupowe ERGO – wniosek dla salonu (ERGO Życie w Biznesie, ergo.auraexpert.pl) albo kalkulator ERGO Razem (ergo.beautypolisa.eu), obok formularz → doradca; opieka medyczna – formularz → doradca.** Uzasadnienie: klient wie, czego się spodziewać i po czym rozpozna prawdziwy link (ochrona przed podszywaniem się); obietnice w lejku nie mogą wyprzedzać procesu CRM. Odrzucone: sprzedaż i płatność w portalu (bez koszyka) – „kup online” w treściach magnesów tylko jako odesłanie do zakupu u ubezpieczyciela tam, gdzie on istnieje (00, D40); przekierowanie ze strony sukcesu na osobisty link, opis linku przy Tax Protect przed etapem 2, `konsultacja.beautypolisa.eu` jako analiza potrzeb.

## Pytania otwarte do zleceniodawcy

1. ~~Status dystrybutora~~ – rozstrzygnięte 12.11.2026: Aura Expert sp. z o.o. jest agentem ubezpieczeniowym (RPU 11229690/A; 01, pkt 2; 02, pytanie 9). Lista zakładów, charakter wynagrodzenia i procedura reklamacyjna – rozstrzygnięte 13.11.2026 wg ujawnienia Aura Expert (00, D37); trafiają do noty IDD w stopce i na `/o-nas#dystrybutor`. Otwarte: gdzie odbywa się analiza potrzeb przy zakupie NNW online i w drogach grupowych (pkt 2.6).
2. ~~Kontakt do IOD~~ – rozstrzygnięte 12.11.2026: w klauzulach z pkt 2.6 podajemy iod@auraexpert.pl; administrator danych portalu: Aura Expert sp. z o.o.
3. Kto zatwierdza prawnie wzór zgody na zabieg i checklistę kontroli oraz czy mogą być wydawane pod marką BeautyPolisa / Aura Expert (05, pytanie 9)?
4. Czy prawnik potwierdzi aktualną podstawę prawną zgód (art. 398 PKE vs art. 10 u.ś.u.d.e. i art. 172 Pt) oraz oceni, czy e-mail E0 z linkiem do strony wyniku jest informacją handlową?
5. Czy można używać nazwy „ERGO Hestia” i numeru programu w postach i e-mailach, i na jakich zasadach umownych wolno użyć logotypów ERGO Hestia, Colonnade, ENEL-MED, LUX MED i Fundacji Beauty Razem?
6. Czy istnieje baza kontaktów z udokumentowaną zgodą marketingową (CRM Aura, `email_messages`) do e-maili C1–C3 i kto przeprowadzi audyt zgód przed wysyłką – w tym ocenę, czy zgody zebrane dotąd pod poprzednią nazwą spółki są ważne dla Aura Expert sp. z o.o. (pkt 2.6)?
7. Czy liczby „koszt rotacji ok. 15 000 zł” i „pakiet zamiast podwyżki 50 zł” mają cytowalne źródło (05, pytanie 6)? Bez niego kalkulator rotacji pracuje tylko na liczbach użytkownika.
8. Czy seria pielęgnująca wchodzi do v1 (02 i 05, pytanie 11) i kto jest imiennym nadawcą e-maili (05, decyzja 6)? Czy doradca może odpowiadać w SLA 1 dnia roboczego?
9. Kto nadaje dostęp do Canva (Brand Kit, szablony), Meta Business Suite, LinkedIn i Resend, i czy właściciel akceptuje budżet generowania z pkt 3.4?
10. Jaka jest data startu portalu? Określa nakładkę sezonową kalendarza (I–II podatki, IX NNW dzieci, XI–XII grupowe).
11. Czy Aura lub Fundacja Beauty Razem dysponują zdjęciami z prawami do użycia (salony, zespół), czy planujemy sesję albo zakup stocku?
12. Czy uzupełnienie modelu danych z 02 o `magnet_deliveries`, `nurture_enrollments`, cel zgody `magnet_delivery` i tabelę `pricing_group_packages` jest akceptowane przez autora sekcji 02?
13. Utrata dochodu (00, D33, D34): czy kalkulator przestoju (05, C1.4) ma wrócić jako magnes z bramką, skoro strona produktu i wniosek na utratadochodu.pl już istnieją, czy zostaje narzędziem bez bramki z odesłaniem do wniosku? Gdzie w procesie utratadochodu.pl jest analiza potrzeb (pkt 2.6)?
14. Ścieżka zakupu OC (00, D32): czy CRM może udostępnić zbiorcze liczby spraw (link wysłany, APK wypełniona, wniosek złożony, polisa) do raportu lejka bez danych osobowych (pkt 4.1)?
