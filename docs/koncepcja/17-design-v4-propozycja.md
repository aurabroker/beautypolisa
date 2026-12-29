# 17 · Nowy wygląd strony głównej (v4) – propozycja

| | |
|---|---|
| Wersja | 1.0 (**nieprzyjęta** – 29.12.2026 zleceniodawca: „twoje poprawki ograniczyły się do zmiany czcionki i lekkiej zmiany układu”; nowe kierunki w dokumencie `18`) |
| Data | 27 grudnia 2026 |
| Zlecenie | Zleceniodawca, 26.12.2026: „użyj hallmark do rewizji designu. wgraj wszystkie skills do nowego designu” |
| Zakres | Tylko strona główna. Podstrony, Strefa Klienta i `DESIGN.md` zostają w v3, dopóki zleceniodawca nie zaakceptuje kierunku |
| Pliki | `design/v4/index.html` (wynik), `narzedzia/makiety/v4/` (źródła), `narzedzia/makiety/gen_v4.py` (składanie) |
| Podgląd | `/v4` w podglądzie Cloudflare, obok obecnej wersji (na hasło) |
| Powiązane | `10` (design v3), `15` i `16` (wcześniejsze przeglądy), `00` rozdz. 11, D46 (uwagi do strony głównej) |

v3 pozostaje obowiązującym wyglądem. Decyzje D13 (paleta) i D14 (szkło) się nie zmieniają, dopóki zleceniodawca nie wybierze v4.

## 1. Dlaczego

Przegląd v3 regułami Hallmark (automatyczna kontrola stylu i układu) dał 200 błędów, 181 ostrzeżeń o nawykowych rozwiązaniach i 30 uwag. Najważniejsze przyczyny:

- beżowe tło, złote linie i ozdobny szeryf wyglądają dziś jak domyślny szablon strony luksusowej;
- nad każdą sekcją stał nadtytuł rozstrzelonymi wersalikami z numerem rozdziału;
- treść była pocięta na jednakowe szklane karty, a cena produktu była drobna.

## 2. Kierunek „Aksamit i cennik”

Dwa rzeczywiste elementy salonu wyznaczają wygląd: granatowy aksamit łóżka zabiegowego i cennik (nazwa, linia, cena po prawej).

| Element | v3 | v4 |
|---|---|---|
| Nagłówki i kwoty | Cormorant Garamond | Połtawski Nowy, średni |
| Tekst | Poppins | Poppins |
| Tło | kość słoniowa, pergamin | chłodna jasna szarość |
| Kolor główny | granat logo `#2A3B68` | bez zmian; ciemniejszy odcień tylko pod kalkulatorem i Strefą Klienta |
| Akcent | złoto `#B8975A` | czerwień serca z logo `#D30C54`, tylko przy bieżącym kroku, fokusie i błędach |
| Powierzchnie | szkło nad zdjęciami | pełne kolory, zdjęcia bez nakładek |
| Produkty | karty | sześć osobnych pozycji cennika z ceną po prawej |

Uwagi zleceniodawcy do strony głównej (D46) obowiązują także w v4: pozycje w sekcji „Ubezpieczenia” się nie stykają i mają zaokrąglone rogi, przełączniki OC i Tax Protect są duże, a kalkulator podświetla bieżący krok.

## 3. Co jest takie samo

- Teksty, ceny, taryfa, listy zabiegów, formularze, zgody, informacje prawne i skrypty. Generator pobiera je z `design/v3/makieta-v3.html`, a `check_v4.py` porównuje obie strony. Każda dozwolona różnica jest wpisana na zamkniętej liście z powodem.
- Adresy i kotwice (`#kalkulator`, `#kontakt`, `#kalkulator-tax` itd.).
- Logo i cztery zdjęcia z Bloom.

## 4. Co się zmieniło w treści

1. **„Dla kogo”**: przy każdym z ośmiu zawodów jest cena „od … zł rocznie” z taryfy programu. Nad listą stoi warunek: do 5 osób wykonujących zabiegi, suma gwarancyjna 100 000 zł.
2. **Karta OC**: pod ceną są dwa wiersze: OC gabinetu od 400 zł rocznie i wariant bez działalności gospodarczej za 350 zł rocznie z sumą gwarancyjną 50 000 zł.
3. **Kolejność sekcji**: „Dzień w salonie” przeszedł za „Dla kogo”, więc ubezpieczenia i kalkulator są tuż pod pierwszym ekranem.
4. **Przykładowa karta klienta** w sekcji Strefy Klienta ma logo.
5. **Pierwszy ekran**: cena „od 400 zł rocznie” jest częścią zdania. Zniknął rząd trzech liczb pod przyciskami; zakres sum gwarancyjnych 100 000–300 000 zł stoi teraz w karcie OC.
6. Zniknęły nadtytuły sekcji, numery rozdziałów, strzałki przy odnośnikach i ozdobne ikony.

Pełna lista różnic w tekście jest na początku `narzedzia/makiety/kontrola/check_v4.py` (`ROZNICE`).

## 5. Do decyzji zleceniodawcy

1. Czy v4 ma zastąpić v3 na wszystkich stronach. Jeśli tak: zmiana D13 i D14, nowy `DESIGN.md`, przeniesienie podstron i Strefy Klienta.
2. Czy połączyć sekcję „Na otwarcie” ze Strefą Klienta. Obie opisują „Dam pracę” i Szkolenia.
3. Czy dłuższy akapit „Przy OC gabinetu…” zostawić tylko pod formularzem. Dziś stoi też w kroku 2 „Jak to działa”.
4. Tax Protect: progi przychodu są zapisane dwoma sposobami („do 250 000 zł” i „do 250 tys. zł”). Proponujemy pełne kwoty, jak w Q9.

## 6. Technika

- `gen_v4.py` składa stronę z szablonu `v4/strona.html`, sekcji `v4/sekcje/*.html` i arkuszy `v4/styl/*.css`. Uruchamia się go jako ostatni z generatorów, bo czyta gotową stronę v3.
- Kroje są w `design/v4/fonty/` (licencja OFL, pliki licencji obok). Strona nie pobiera niczego z obcych serwerów.
- Zdjęcia, logo i podstrony pochodzą z v3 (adresy `../v3/…`).
- Testy kalkulatora działają na obu wersjach: zmienna `MAKIETA` wskazuje plik (opis w `narzedzia/makiety/README.md`).

## 7. Sprawdzenie

Stan z 27.12.2026, Chromium:

- **Pełny zestaw kontroli projektu**: 60 z 60 bez błędów. Osiem testów przeglądarkowych kalkulatora i strony głównej przeszło na v3 i na v4.
- **Zgodność z v3** (`check_v4.py`): 187 identyfikatorów, 142 adresy i wszystkie teksty zgodne poza zamkniętą listą różnic. Test samej kontroli: 86 z 86 celowo wstawionych błędów wykrytych.
- **Kwoty**: 105 losowych stanów kalkulatora OC i Tax Protect na siedmiu szerokościach, 0 różnic między v3 i v4.
- **Hallmark** (`sloplint --render`):

  | | v3 | v4 |
  |---|---|---|
  | błędy | 200 | 2 |
  | nawykowe rozwiązania | 181 | 0 |
  | uwagi | 30 | 9 |

  Dwa błędy zostają celowo: nazwa ENEL-MED jest zapisana wielkimi literami, a podpowiedź „Najpierw odpowiedz, czy prowadzisz działalność gospodarczą” przy 320 px zajmuje dwa wiersze.
- **Układ**: szerokości od 320 do 1920 px, 31 stanów kalkulatora; bez nachodzenia tekstów i przewijania w bok.
- **Przewijanie i fokus** (`t_v4_przewijanie.js`, nowy test): 220 kliknięć i dotknięć odpowiedzi przy krawędzi okna, strona stoi w miejscu; przejście klawiszem Tab przez całą stronę w obie strony na pięciu rozmiarach okna, obrys fokusu nieucięty i niezasłonięty.
- **Druk**: 144 wydruki (6 stanów, A4 i Letter, pion i poziom, 6 marginesów); teksty nie nachodzą na siebie, a przy otwartej klauzuli drukuje się cała klauzula.
- **Brak skryptu i duża czcionka**: bez JavaScriptu menu i przewijanie działają; przy czcionce przeglądarki powiększonej do 200% teksty mieszczą się na telefonie, a kwoty nie łamią się w środku liczby.
- **Paczka podglądu**: strona `/v4` otwiera się bez błędów, wszystkie zdjęcia, kroje i odnośniki działają, brak zapytań do obcych serwerów.

Znane drobiazgi, zostawione: przy szerokości 320–375 px od jednej do pięciu najdłuższych nazw zabiegów łamie się w środku słowa; w oknie 1200×720 przycisk pod najdłuższym wyjaśnieniem taryfy jest ucięty o 15 px (kwota jest widoczna); na wydruku poziomym z wariantem bez działalności i ankietą jedna strona ma tylko pole wyszukiwarki.

Nie sprawdzono: Safari i Firefox, prawdziwe telefony, czytniki ekranu, tryb wysokiego kontrastu w prawdziwym Windows, wysyłka formularza (w makiecie formularz nie wysyła danych).

## 8. Poprawione przy okazji

Przegląd v4 znalazł dwa błędy kalkulatora, które były także w v3. Oba są poprawione w obu wersjach (27.12.2026), z testami:

- na ścieżce bez działalności gospodarczej wyszukiwarka zabiegów nie odpowiadała na „toksyna”, „nici”, „hifu” i „kwas” (błąd w `snippets/oc-skladka.js`);
- „Oblicz składkę OC” w menu, w menu telefonu i na pasku akcji zostawiało otwartą zakładkę Tax Protect (`gen_wspolne.py`).
