# 18 · Trzy kierunki wyglądu strony głównej – propozycje

| | |
|---|---|
| Wersja | 1.4 (**wybrane: „Ochrona szyta na miarę”**, decyzja D53 w `00`; klosze odłożone) |
| Data | 29 grudnia 2026, strona z kloszami i nowy wybór 30 grudnia 2026, „Ochrona szyta na miarę” z czterema ruchami 31 grudnia 2026 |
| Powód | Zleceniodawca o v4: „twoje poprawki ograniczyły się do zmiany czcionki i lekkiej zmiany układu… miałbyś jeszcze jakieś propozycje?” |
| Pliki | `design/kierunki/szyta-na-miare/` (wybrany kierunek, rozdział 9), `design/kierunki/index.html` (wejście), `design/kierunki/a-klosze/` (pełna strona z kloszami, odłożona), `design/kierunki/a/`, `b/`, `c/` i `zamiast-flakonow/` (odrzucone, zostają do wglądu w repozytorium) |
| Podgląd | `/kierunki/` i `/kierunki/szyta-na-miare/` w podglądzie Cloudflare (na hasło). Stron `a`, `a-klosze`, `b`, `c` w podglądzie już nie ma |
| Powiązane | `10` (v3), `17` (v4), `00` D13, D14, D46, D52 i D53 |

**Decyzja zleceniodawcy, 30.12.2026: „3!!!”, czyli kierunek „Ochrona szyta na miarę” (rozdział 9).** Dzień wcześniej wybrał A z kloszami, ale po obejrzeniu gotowej strony napisał: „nie jestem przekonany do tych kloszy szklanych. co masz w zapasie?”. Stronę z kloszami opisuje rozdział 8. Do przeniesienia pełnej treści obowiązuje v3 razem z decyzjami D13 (paleta) i D14 (szkło).

## 1. Co było nie tak z v4

Zestawienie v3 i v4 obok siebie potwierdziło uwagę: to samo zdjęcie na pierwszym ekranie, ten sam nagłówek, te same sekcje w podobnej kolejności i ten sam granat. Dodatkowo v4 usunęło szkło, o które zleceniodawca prosił przy v2 (`10` § 1). Dlatego nowe propozycje różnią się pomysłem na stronę: tym, co widać najpierw i co się na niej robi.

## 2. Trzy kierunki

| | A „Linia ochrony” | B „Wzór Twojego salonu” | C „Twój fach” |
|---|---|---|---|
| Krój pisma | Ysabeau Office | Noto Serif Display i Noto Serif | Ysabeau i Commissioner |
| Pomysł | Sześć ubezpieczeń jako linia sześciu szklanych flakonów. Zdjęcie półki jest interfejsem | Zdanie do uzupełnienia o salonie. Z odpowiedzi powstaje wzór giloszowy, jak na banknotach | Strona zaczyna od pytania, czym się zajmujesz, i ustawia się pod wybrany zawód |
| Pierwszy ekran | Półka na całe okno, nazwa linii za zakrętkami, ceny na krawędzi półki | Zdanie ogromnym pismem, obok wzór ze składką w środku | Osiem zawodów jako wielka lista, zdjęcie rąk przy pracy, cena |
| Kalkulator | Pytania w tafli szkła, składka „drukuje się” na flakonie | Kalkulatorem jest samo zdanie | Pytania w wierszach, obok karta z wynikiem i zdjęciem zawodu |
| Kolory | Chłodny błękit światła, szkło, granat, mosiądz tylko na zdjęciu | Prawie biel, granatowy atrament, cienkie linie błękitne i w czerwieni serca | Ciemny granat, ciepła skóra, biel; czerwień tylko przy bieżącym kroku |
| Obrazy | Jedno zdjęcie flakonów i jego kadry | Bez zdjęć. Wzory liczone na żywo, ryciny z linii | Osiem zdjęć, po jednym na zawód |
| Mocna strona | Najbliżej życzeń: szkło i glamour. Zostaje w pamięci | Najkrótsza droga do ceny | Najszybciej mówi „to dla mnie” |
| Ryzyko | W pierwszej chwili wygląda jak sklep z perfumami. Metafora musi się spodobać | Bardziej „bankowy” niż salonowy | Najdłuższa strona. Każdy zawód potrzebuje dobrych zdjęć |

## 3. Co jest wspólne

- Kwoty liczy ta sama taryfa i ta sama funkcja co na obecnej stronie (`snippets/taryfa-oc-beauty.json`, `snippets/oc-skladka.js`).
- Zakres propozycji: pierwszy ekran, sześć ubezpieczeń, kalkulator OC i Tax Protect, osiem zawodów, sześć chwil dnia, Strefa Klienta, kontakt i stopka.
- Uwagi D46 obowiązują w każdym kierunku: kafle się nie stykają i mają zaokrąglone rogi, wybór OC / Tax Protect jest duży, bieżący krok jest podświetlony.
- Po wyborze przejdą bez zmian w treści: pytania i odpowiedzi, pełna klauzula ochrony prawnej, zgody i informacje prawne, wyszukiwarka zabiegów, promocja na otwarcie.

## 4. Czego te strony jeszcze nie mają

- Formularz kontaktu niczego nie wysyła.
- To strony do obejrzenia i kliknięcia, nie kod produkcyjny. Nie obejmują ich generatory ani zestaw kontroli z `narzedzia/makiety`.
- Sprawdzone tylko w Chromium. Safari, Firefox i prawdziwe telefony – po wyborze kierunku.

## 5. Co może zastąpić flakony w kierunku A

Zleceniodawca, 29.12.2026: „a co możemy użyć zamiast flakonów? daj 3/4 alternatywy”. Obrazy: `design/kierunki/zamiast-flakonow/`, pokazane na stronie zestawienia. Kolejność na każdym: OC, Tax Protect, Utrata dochodu, NNW dla dzieci, Grupowe, Opieka medyczna.

| | Pomysł | Mocna strona | Ryzyko | Możliwy nagłówek |
|---|---|---|---|---|
| Klosze (`klosze.webp`) | Pod szkłem stoi to, co chronione: narzędzia salonu, pióro, klepsydra, miś, filiżanki zespołu, stetoskop | Od razu widać ochronę i to, czego dotyczy każde ubezpieczenie | Najspokojniejszy obraz | „Pod ochroną” |
| Kryształowe przedmioty (`krysztal.webp`) | Nożyczki, pióro, klepsydra, bączek, lusterka i serce z kryształu | Najbliżej branży beauty, dużo blasku | Kryształ sam nie mówi o ochronie | „Linia ochrony” (bez zmian) |
| Klucze (`klucze.webp`) | Klucze z breloczkami z ciętego szkła na drążku | Gładkie breloczki pomieszczą nazwy i ceny | Skojarzenie z hotelem albo nieruchomościami | „Pod kluczem” |
| Klejnoty (`klejnoty.webp`) | Sześć wielkich kamieni na aksamicie | Najwięcej luksusu | Wygląda jak sklep jubilerski, a kamienie nie mówią, co jest czym | „Kolekcja ochrony” |

Rekomendacja: klosze. Szkło zostaje, a obraz tłumaczy, czym jest ubezpieczenie. Zleceniodawca wybrał klosze 29.12.2026.

## 6. Zdjęcia

Zdjęcie flakonów, cztery zamienniki, osiem zdjęć zawodów i wszystkie zdjęcia kloszy powstały w Bloom (29–30.12.2026). Nie przedstawiają prawdziwych osób ani gabinetów. Użycie obrazów wygenerowanych na stronie produkcyjnej wymaga zgody zleceniodawcy (`10` § 7).

## 7. Decyzja z 29.12.2026 (wycofana 30.12.2026)

Zleceniodawca wybrał 29.12.2026 kierunek A z kloszami („Rozwijamy A z kloszami”). Wykonawca dołożył do niego wybór zawodu z kierunku C i nagłówek „Pod ochroną”, zgodnie z rekomendacją z rozdziałów 5 i 7 wersji 1.1.

Po obejrzeniu strony klosze zostały odłożone. Pytania, które dalej czekają na zleceniodawcę, są w rozdziale 9.

## 8. Strona A z kloszami

Plik: `design/kierunki/a-klosze/index.html` (style i skrypt są w nim w całości, zdjęcia w `foto/`, krój w `fonty/`). Razem 6,98 MB. Pierwszy ekran telefonu pobiera ok. 0,6 MB zdjęć.

| Sekcja | Co widać i co można zrobić |
|---|---|
| Pierwszy ekran | Sześć szklanych kloszy na jednym stole, nagłówek „Pod ochroną” prześwituje przez szkło. Klosz otwiera się po naciśnięciu i pokazuje cenę oraz krótki opis linii |
| „Czym się zajmujesz?” | Taca z ośmioma zawodami. Po wyborze pod kloszem OC pojawiają się narzędzia zawodu, a ceny i kalkulator na całej stronie ustawiają się same. Wybór można cofnąć |
| Ceny | Pod każdym kloszem cena jego linii. OC: „od 400 zł rocznie” z dopiskiem „bez działalności gospodarczej 350 zł” |
| Kalkulator | OC i Tax Protect. Składka jest wygrawerowana na podstawie klosza i zmienia się po każdej odpowiedzi. Bieżący krok jest podświetlony, zrobione zwijają się do odpowiedzi z przyciskiem „zmień” (D46) |
| Ile kosztuje OC w Twoim zawodzie | Osiem kloszy na trzech cokołach: 400, 650 i 850 zł. Wysokość cokołu odpowiada składce. Przełącznik sumy gwarancyjnej i rozwijana cała taryfa |
| Jeden dzień w salonie | Sześć godzin od rana do wieczora, po jednej na każdą linię. Światło na zdjęciu przechodzi z dnia w noc |
| Strefa Klienta | Przykładowa polisa jako przedmiot w mosiężnej podstawce, wejście do Strefy, praca i szkolenia |
| Kontakt i stopka | Formularz, telefon, e-mail, dane Aura Expert |

Kwoty liczą `snippets/taryfa-oc-beauty.json` i `snippets/oc-skladka.js`, wklejone do pliku bez komentarzy i pól opisowych. Strony nie obejmują generatory ani kontrole z `narzedzia/makiety`, więc po zmianie taryfy trzeba ją poprawić ręcznie. Wejdzie do nich przy przenoszeniu pełnej treści.

**Sprawdzone (Chromium, 30.12.2026):** składki OC dla wszystkich 40 824 kombinacji odpowiedzi i zawodów zgodne z taryfą; cały kalkulator Tax Protect; wybór i cofanie zawodu na tacy, w cenniku i w kalkulatorze; klawiatura i dotyk; szerokości od 320 do 2560 px bez przewijania w bok; kontrast tekstów; układ przy tekście 200%; działanie bez skryptu i bez obsługi AVIF; konsola bez błędów i brak zapytań na zewnątrz. Trzy niezależne oceny (wygląd, liczby i słowa, dostępność) dały 44 uwagi. Poprawione są wszystkie poza dwiema: ostatni klosz w sekcji dnia na 1920 px wchodzi na margines, tak jak klosz OC na pierwszym ekranie, a trzy odnośniki do Strefy prowadzą do stron w v3.

**Nie sprawdzone:** Safari, Firefox, prawdziwe telefony i czytniki ekranu.

**Znane braki:** formularz niczego nie wysyła (nie ma jeszcze adresu odbiorcy); logowanie, ogłoszenia o pracę i szkolenia prowadzą do stron w v3; nie ma pytań i odpowiedzi, pełnej klauzuli ochrony prawnej, zgód, wyszukiwarki zabiegów ani promocji na otwarcie (rozdz. 3).

**Skrypt a zmiany w pliku:** wybrany zawód trzyma jeden obiekt `Zawod` (`ustaw`, `sluchaj`, `skladki`, `klosz`). Nowe miejsce wyboru zawodu wystarczy oznaczyć atrybutem `data-wybierz-zawod`. Nazwy części zdjęć (`fach-…`, `mini-oc-…`, `klosz-oc-…`) składa skrypt, dlatego zwykłe wyszukiwanie pokazuje je jako nieużywane. Wysokości tacy na telefonie (`--taca-h`, `--tyt`, `--dol`) są wpisane w arkuszu i po zmianie tekstu na pierwszym ekranie trzeba je zmierzyć od nowa, inaczej układ skacze przy wczytywaniu.

## 9. „Ochrona szyta na miarę”

**Skąd się wziął.** Na pytanie „co masz w zapasie?” zleceniodawca dostał opis dwóch gotowych kierunków (B i C) oraz trzech nowych pomysłów bez szkła: „Podane na tacy” (srebrna taca), „Zanim otworzysz salon” (blat recepcji z góry, w świetle poranka) i „Ochrona szyta na miarę” (granatowa skóra, ręczny ścieg, tłoczone narzędzia salonu). Wybrał trzeci: „3!!!”. Dwa pozostałe nie mają zdjęć ani ekranów. Wspólną wadą flakonów, kloszy, kryształów, kluczy i klejnotów była ta sama kompozycja: sześć szklanych przedmiotów w rzędzie na niebieskim tle.

**Pomysł.** Hasło „ochrona szyta na miarę” wzięte dosłownie. Skórzany narzędziownik to przedmiot z tej branży, a każda jego kieszeń jest uszyta pod jedno narzędzie.

| Miejsce | Co widać |
|---|---|
| Pierwszy ekran | Rozwinięty narzędziownik: osiem kieszeni to osiem zawodów z ceną „od” |
| Sześć ubezpieczeń | Wyroby jednego kaletnika: narzędziownik (OC), teczka z dokumentami (Tax Protect), portfel (Utrata dochodu), tornister (NNW dla dzieci), skórzane zawieszki na wspólnym kółku (Grupowe ERGO), torba lekarska (Opieka medyczna) |
| Kalkulator | Otwarta teczka: po lewej pytania, po prawej kartka polisy |

**Narzędzia przypisane do zawodów (propozycja wykonawcy, do akceptacji):** Kosmetolog – pędzel do masek; Fryzjer i barber – nożyczki; Podolog – cążki; Linergistka – pen do pigmentacji; Stylistka paznokci – lakier; Tatuażysta – maszynka; Trycholog – grzebień; Masażysta – olejek.

**Materiały i kolory:** granat skóry, maślany zamsz, biel papieru, jasna nić, stal. Czerwień tylko w sercu logo. Bez szkła i bez niebieskiego tła. Zdjęcia powstały w Bloom 30.12.2026.

**Ruch (przyjęty przez zleceniodawcę 30.12.2026: „Dodaj wszystkie cztery”).** Zleceniodawca zapytał o animacje i dostał 17-sekundową próbę:

| Ruch | Kiedy | Co robi |
|---|---|---|
| Światło | na wejściu i za kursorem | poranne słońce z cieniem okna przesuwa się po skórze i wydobywa fakturę (WebGL2, relief liczony ze zdjęcia; bez WebGL2 zostaje zwykłe zdjęcie) |
| Klapa | raz, na wejściu | unosi się i odsłania osiem kieszeni z zawodami i cenami |
| Nić | przewijanie | stalowa igła szyje kolejne ubezpieczenia, przy przewijaniu w górę szew się cofa |
| Szew w kalkulatorze | odpowiedź na pytanie | każda odpowiedź dokłada odcinek; po ostatniej szew się zamyka i pojawia się składka |

Do tego narzędzie wysuwa się z kieszeni po najechaniu, fokusie lub dotknięciu. Przy ograniczonym ruchu w systemie wszystko jest widoczne od razu: klapa uniesiona, szew gotowy, bez igły. Nie ma nagrywanego wideo.

**Stan 31.12.2026.** Strona z czterema ruchami leży w [`design/kierunki/szyta-na-miare/`](design/kierunki/szyta-na-miare/index.html): pierwszy ekran, sześć ubezpieczeń, kalkulator w teczce i krótka stopka. Krój: Faculty Glyphic (licencja OFL). Całość ma 2,98 MB, w tym 82 zdjęcia (2,74 MB), bez zewnętrznych bibliotek i adresów.

| Plik | Za co odpowiada |
|---|---|
| `wspolne.js` | jedna pętla klatek, jeden nasłuch przewijania i obserwator widoczności dla całej strony; w spoczynku nic się nie liczy |
| `swiatlo.js`, `ruch.js` | światło okna na skórze, klapa na wejściu, narzędzia w kieszeniach |
| `nic.js`, `szew-dane.js` | igła i nić: szew ubezpieczeń i szew kalkulatora |
| `skrypt.js` | wybór zawodu i kalkulator |

Zmiany względem próby pokazanej zleceniodawcy: panel sześciu ubezpieczeń ma falisty brzeg, po którym idzie igła, a wyroby wsuwają się pod skórę. Ponowna odpowiedź na to samo pytanie pruje tylko kilka ściegów, żeby porównywanie sum nie męczyło. Kwota pojawia się od razu, bez czekania na szycie. Szew się nie zamyka, gdy kwoty nie ma (ankieta, przychód powyżej 3 000 000 zł, brak działalności w innym zawodzie niż kosmetolog).

**Sprawdzone 31.12.2026 w Chromium, na plikach z repozytorium:** 170 kombinacji kalkulatora zgodnych z taryfą; klapa otwiera się raz i do końca w 10 konfiguracjach łącza (9–60 Mb/s) i po szybkim przewinięciu w trakcie wejścia; brak przewijania w bok na 8 szerokościach od 320 do 1920 px; igła nie wchodzi na napisy, a nić na telefonie dotyka jednego odnośnika przez jedną klatkę przewijania; przy ograniczonym ruchu i bez skryptu wszystko jest widoczne, szew kompletny; w spoczynku 0 klatek; po powrocie przyciskiem „Wstecz” kwota zgadza się z zaznaczeniem. Kontrast z pikseli przy różnych położeniach światła: teksty co najmniej 4,6:1, duży nagłówek co najmniej 3,4:1 (próg 3:1).

**Niesprawdzone:** Safari, Firefox, prawdziwy telefon, prawdziwa karta graficzna i czytnik ekranu. Przy starcie jest jedno długie zadanie (ok. 0,7–0,8 s w tym środowisku, z programową grafiką); ile zajmie na zwykłym sprzęcie, trzeba zmierzyć na urządzeniu.

**Czego jeszcze nie ma:** kalkulator liczy jeden zawód i nie pyta o zabiegi z ankietą (jest zdanie z warunkiem), „Poproś o polisę” pokazuje podsumowanie i telefon doradcy zamiast formularza, brakuje pytań i odpowiedzi, klauzul i zgód.

**Czeka na zleceniodawcę:** przyjęcie wyglądu, zgoda na zdjęcia wygenerowane przez AI na stronie produkcyjnej, akceptacja narzędzi przypisanych do zawodów. Po przyjęciu: cała strona główna w tym kierunku, nowy `DESIGN.md`, przeniesienie pełnej treści z v3, potem podstrony i Strefa Klienta.
