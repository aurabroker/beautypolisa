# 18 · Trzy kierunki wyglądu strony głównej – propozycje

| | |
|---|---|
| Wersja | 1.1 (**do wyboru przez zleceniodawcę**) |
| Data | 29 grudnia 2026 |
| Powód | Zleceniodawca o v4: „twoje poprawki ograniczyły się do zmiany czcionki i lekkiej zmiany układu… miałbyś jeszcze jakieś propozycje?” |
| Pliki | `design/kierunki/index.html` (zestawienie), `design/kierunki/a/`, `b/`, `c/` (działające strony) |
| Podgląd | `/kierunki/`, `/kierunki/a/`, `/kierunki/b/`, `/kierunki/c/` w podglądzie Cloudflare (na hasło) |
| Powiązane | `10` (v3), `17` (v4), `00` D13, D14 i D46 |

Obowiązującym wyglądem pozostaje v3. Decyzje D13 (paleta) i D14 (szkło) zmienią się dopiero po wyborze kierunku.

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

Rekomendacja: klosze. Szkło zostaje, a obraz tłumaczy, czym jest ubezpieczenie. To na razie same obrazy, strona A ma nadal flakony.

## 6. Zdjęcia

Zdjęcie flakonów, cztery zamienniki i osiem zdjęć zawodów powstały w Bloom (29.12.2026). Nie przedstawiają prawdziwych osób ani gabinetów. Użycie obrazów wygenerowanych na stronie produkcyjnej wymaga zgody zleceniodawcy (`10` § 7).

## 7. Do decyzji

1. Który kierunek rozwijamy: A, B czy C. Rekomendacja: A z wyborem zawodu z C.
2. Jeśli A: co zastąpi flakony (rozdz. 5).

Po wyborze: zmiana D13 i D14, nowy `DESIGN.md`, przeniesienie pełnej treści strony głównej, potem podstrony i Strefa Klienta.
