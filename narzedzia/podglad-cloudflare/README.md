# Podgląd roboczy makiet na Cloudflare Workers

Zamknięty podgląd makiet z `docs/koncepcja/design/v3` (strona główna, strony produktów z opieką medyczną, słownik pojęć,
Strefa Klienta ze szkoleniami) oraz propozycji nowej strony głównej z `docs/koncepcja/design/v4` i `docs/koncepcja/design/kierunki`
pod adresem https://podglad.beautypolisa.eu (Workers Custom Domain; workers.dev wyłączone). To nie jest produkcja.

- Dostęp tylko z hasłem (HTTP Basic, użytkownik `beautypolisa`). Hasło jest wyłącznie sekretem Workera
  `PODGLAD_HASLO` – nigdy w repozytorium. Bez sekretu Worker zwraca 503 dla wszystkiego.
- `noindex` (nagłówek `X-Robots-Tag` i `robots.txt`), `Cache-Control: private, no-store`, `Referrer-Policy: no-referrer`.
- Pliki są wbudowane w skrypt (`src/assets.js` generowany z `public/`), bez Workers Assets.

## Aktualizacja

```bash
python3 -I build.py       # makiety → public/ (linki przepięte na pliki podglądu; --bez-pdf: bez PDF-ów)
python3 -I gen_assets.py  # public/ → src/assets.js
npx -y wrangler@4.155.0 deploy --dry-run --outdir <katalog roboczy>   # rozmiar paczki bez wdrażania („Total Upload … / gzip …”)
npx -y wrangler@4.155.0 deploy
```

Zmiana hasła: `npx -y wrangler@4.155.0 secret put PODGLAD_HASLO`.
Usunięcie podglądu: `npx -y wrangler@4.155.0 delete beautypolisa-podglad`.

Przed `build.py` uruchom generatory makiet, na końcu `gen_v4.py` (`narzedzia/makiety/README.md`, „Kolejność uruchamiania”).

## Zawartość i rozmiar paczki

- **Nowa strona główna „Ochrona szyta na miarę” (00 D53, dokument 18 § 9), od 31.12.2026:**
  https://podglad.beautypolisa.eu/kierunki/szyta-na-miare/, wejście z odnośnikami do porównania: `/kierunki/`. Zajęła miejsce strony
  z kloszami (D52, w podglądzie tylko 30.12.2026). Z `docs/koncepcja/design/kierunki/` `build.py` bierze tylko to, co wymienia
  `KIERUNKI_W_PACZCE`, i kończy się błędem, gdy czegoś brakuje; sprawdza też zdjęcia i kroje wskazane w arkuszu i skryptach.
  Pozostałe strony (`a`, `a-klosze`, `b`, `c`) i zamienniki flakonów zostają w repozytorium. Adresy `../../v3/…` są przepinane
  na strony podglądu. Adres katalogu bez końcowego ukośnika Worker przekierowuje (302).
- **Nowa strona główna (v4), od 26.12.2026:** `v4.html` = `docs/koncepcja/design/v4/index.html`, adres
  https://podglad.beautypolisa.eu/v4. Obecna strona główna (v3) zostaje pod `/`. Logo w v4 prowadzi do `v4.html`, pozostałe linki
  do tych samych podstron co w v3, a podstrony wracają do strony głównej v3. Zdjęcia są wspólne (`img/`).
- `fonty/` – kroje pisma strony v4: 6 plików `.woff2` (Poltawski Nowy, Poppins; zakresy latin i latin-ext) i 2 pliki licencji OFL (`.txt`),
  kopia `docs/koncepcja/design/v4/fonty/`. Strony v3 dalej biorą kroje z Google Fonts.
- Strony: `index.html` (= `makieta-v3.html`), `oc-beauty`, `tax-protect`, `utrata-dochodu`, `nnw-dzieci`, `grupowe-ergo`,
  `opieka-medyczna`, `slownik` (od 15.11.2026 także dwie ostatnie) i wszystkie `strefa/*.html` (logowanie, panel, Dam pracę, szkolenia)
  z `strefa/strefa.css`, `strefa/zakladki.js` (od 16.11.2026; „Zakładki w Strefie”, wspólny skrypt panelu, „Dam pracę” i szkoleń)
  i `strefa/strefa.js` (od 17.11.2026; wspólne wzorce Strefy po raporcie 16: potwierdzenia, „Cofnij”, błędy przy polach; 4 strony).
  Z `img/` – zdjęcia scen (`.webp`) oraz od 17.11.2026 logo 320 px, ikony strony (`.png`) i obraz udostępniania `og-beautypolisa.jpg`
  (raport 15, Z24 i Z25; typ `image/jpeg` w `gen_assets.py`, reguła `Data` dla `*.jpg` w `wrangler.jsonc`).
  Ścieżki produkcyjne `/ubezpieczenia/<produkt>` są przepinane na pliki podglądu, pozostałe ścieżki bezwzględne (np. `/o-nas`,
  `/dokumenty`) – na `#` z `data-podglad="podstrona w przygotowaniu"`. `build.py` wypisuje linki względne do plików spoza paczki
  (stan 17.11.2026: brak; przed dodaniem `strefa.js` do `build.py` – 4 strony Strefy bez tego skryptu).
- PDF-y: tylko te, do których prowadzą linki ze stron – dziś 3 listy zabiegów z `oc-beauty.html` (ok. 290 KB; od 19.12.2026 także
  lista nr 3 – podologia, 00 Q1) i od 21.12.2026 pusty wzór ankiety ERGO Hestii (`dokumenty/oc-beauty/ankieta-oceny-ryzyka-wa50-003353-24-a.pdf`,
  254 KB – kopia do publikacji bez pola autora i bez XMP, `narzedzia/makiety/pdf_bez_autora.py`) – **wyłącznie jako cel odnośnika z kart
  „Wzory dokumentów” w widokach Strefy**: `strefa/panel.html`, a od poprawek po weryfikacji 21.12.2026 także `strefa/dam-prace.html`
  (pulpit pracodawcy, „Twoje ogłoszenie”) i `strefa/szkolenia.html` (widok organizatora) – 00 Q5 c: wzór tylko po zalogowaniu, z każdego
  konta Strefy; podgląd jest za hasłem, widoki publiczne pliku nie pokazują. `build.py` wypisuje strony z odnośnikiem do pliku ankiety
  i kończy się błędem, gdy lista ≠ `STRONY_Z_WZOREM` (strona spoza Strefy albo brak karty – lista nie zależy od `--bez-pdf`), a także
  gdy plik ankiety w paczce ma pole autora albo XMP albo sha256 inny niż w `snippets/dokumenty-produktowe.json`. Listy zabiegów nr 1–3
  pakowane są bez zmian (ich metadane też podają autora – do decyzji, poprawki po weryfikacji Q5, „otwarte”). Stan 21.12.2026 po
  poprawkach: 33 pliki, 4 350 109 B, „złe ścieżki: []”, bez linków do plików spoza paczki. Całego katalogu `design/v3/dokumenty/` (25 plików, 10,6 MiB, po gzip ok. 7,9 MiB) nie dodajemy: pliki są wbudowane w skrypt Workera, a limit rozmiaru
  skryptu po kompresji to 3 MB w planie Workers Free i 10 MB w Workers Paid – z całym katalogiem paczka miałaby ok. 9,1 MiB po gzip
  (trzykrotnie ponad limit Free, tuż pod limitem Paid; planu konta nie udało się odczytać – brak uprawnień do subskrypcji w API). Gdyby podgląd miał pokazywać wszystkie dokumenty, trzeba przejść na Workers Assets
  (pliki poza skryptem) albo R2.
- Rozmiar 15.11.2026 (25 plików): `Total Upload: 3380.86 KiB / gzip: 1436.13 KiB` (`wrangler deploy --dry-run`).
  17.11.2026 (31 plików): `Total Upload: 3721.49 KiB / gzip: 1610.18 KiB`. 19.12.2026 (32 pliki, `build.py`: 4 063 571 B) – bez
  `wrangler --dry-run` w tym etapie. 29.12.2026 z trzema kierunkami (101 plików): `Total Upload: 8316.74 KiB / gzip: 5376.52 KiB`,
  wdrożone bez błędu, czyli konto ma limit 10 MB. 30.12.2026 ze stroną z kloszami i bez odrzuconych kierunków (170 plików):
  `Total Upload: 11768.92 KiB / gzip: 8958.35 KiB`. 31.12.2026 z „Ochroną szytą na miarę” zamiast kloszy (137 plików):
  `Total Upload: 7939.43 KiB / gzip: 5165.87 KiB`. Gdy zabraknie miejsca na strony ze zdjęciami, zostają Workers Assets albo R2,
  albo usunięcie z paczki strony v4.
