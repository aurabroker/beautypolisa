# Zmiana dla CRM: słowa przy składce OC – kwota bez zastrzeżeń, gdy salon nie wypełnia ankiety (Q6, D49)

| | |
|---|---|
| Dla | zespołu CRM Aura Expert (repozytorium `crmaura`) |
| Data | 21.12.2026, poprawki 22.12.2026: po weryfikacji (p. 1, 3, 4, 6–8, 10) i po decyzjach D50 i Q7 (p. 2, 10, 11) |
| Źródło decyzji | zleceniodawca, 21.12.2026; rejestr decyzji portalu: `docs/koncepcja/00-koncepcja-portalu-beautypolisa.md`, Q6 i D49 |
| Stan kodu CRM, do którego odnosi się ten opis | `crmaura` @ `e11c8d2` (v1.104.0, 2.12.2026) – numery linii z tego commita; przeszukane całe `src/`, a poza nim `supabase/`, `docs/`, `scripts/`, `static/` i pliki README |
| Stan portalu | strony od 21.12.2026: składka OC jest „stała” tylko z warunkiem: do 8 osób i bez ankiety; kwoty nie ma przy pozycjach a–h, przy więcej niż 8 osobach i (od 22.12.2026) przy zaznaczonej ankiecie bez wskazanej pozycji (`narzedzia/makiety/oc_taryfa.py`, `SKLADKA_STALA`) |
| **Zależność** | **najpierw (albo w tym samym wdrożeniu) D45** – `2026-11-16-D45-kategoria-taryfy-oc.md`, 14 P1-11 (p. 2 niżej) |

Plik możesz w całości wkleić jako zadanie do sesji pracującej na repozytorium `crmaura`.

## 1. Decyzja i wniosek z niej

Pytanie do zleceniodawcy: czy CRM ma usunąć słowa „Składka orientacyjna wg programu… Ostateczną składkę potwierdzi doradca”, skoro portal mówi o stałej taryfie programu. Odpowiedź (dosłownie, 21.12.2026):

> „składki są sztywne dla programu tylko jeśli salon nie musi wypełniać ankiety indywidualnej oceny ryzyka.”

Reguła z tej odpowiedzi:

1. Bez ankiety indywidualnej oceny ryzyka (żadnej pozycji a–h) składka OC z taryfy programu jest stała – bez zastrzeżeń.
2. Z ankietą (pozycje a–h z Aneksu nr 5) składka nie jest stała – ustala ją indywidualnie ERGO Hestia na podstawie ankiety; kwoty nie pokazujemy.

Bez zmian, bo zleceniodawca tego nie ruszał: więcej niż 8 osób wykonujących zabiegi to nadal wycena indywidualna (istniejąca reguła; w CRM działa tylko tam, gdzie kwotę liczy taryfa – p. 3 i 7 d). **Od 22.12.2026 (00, Q11 i D51) także na podstawie ankiety ERGO Hestii – brief `2026-12-22-Q10-Q11-osoby-i-ankieta.md` (14 P1-17).** Reguła dotyczy tylko programu OC ERGO Hestii.

**Zmiany w CRM opisane niżej to wniosek wykonawcy z tej reguły, nie cytat zleceniodawcy.** Liczenie jest już zgodne z regułą o ankiecie: `wycenaNowej` i `wycenaWniosku` (`src/lib/renewals/program.ts:569-579`, `:681-710`) przy zabiegach z ankiety zwracają `rodzaj: 'indywidualna'`, a kwotę podają tylko bez ankiety. Zmieniają się same słowa przy kwocie.

## 2. Najpierw D45 – inaczej klient zobaczy za niską kwotę jako pewną

CRM na `e11c8d2` nadal liczy kategorię taryfy według dawnej reguły (`kategoriaZRodzajow`, `src/lib/renewals/program.ts:58-65`). W 9 połączeniach rodzajów działalności daje przez to niższą składkę niż portal i niż decyzja D45. Dziś łagodzi to słowo „orientacyjna”. Bez niego klient dostanie zaniżoną kwotę jako stałą.

Przykład (`narzedzia/makiety/check_zgodnosc_crm.py`, przypadek A7): gabinet kosmetyczny + gabinet kosmetologiczny, 1–5 osób, suma 200 000 zł – portal liczy taryfę pełną, 980,00 zł, a CRM daje 790,00 zł.

Dlatego: D45 wdrożyć przed tą zmianą albo razem z nią. Samej zmiany słów nie wdrażać.

**Zabieg z innej listy (00, D50, 22.12.2026).** Co najmniej jeden zabieg, którego nie ma na liście dla zaznaczonego rodzaju działalności, daje taryfę pełną, a CRM zabiegów z list nr 1–3 nie zbiera (brief D45, p. 7). Gabinet kosmetyczny z „Mezoterapią igłową” zobaczyłby więc 500,00 zł jako pewną kwotę zamiast 980,00 zł. Propozycja wykonawcy: jeśli słowa zmieniają się przed częścią 2 briefu D45, przy kwocie z taryfy innej niż pełna stoi zdanie „Składka dotyczy zabiegów z listy programu dla wskazanego rodzaju działalności.” – to samo, co klient potwierdza dziś w oświadczeniu (`program.ts:378`) przy pierwszej polisie; przy odnowieniu takiego oświadczenia nie ma, więc tam to zdanie jest nową informacją. Po wdrożeniu części 2 zdanie jest zbędne.

## 3. Skąd jest kwota – trzy przypadki, nie jeden

Dzisiejszy tekst „wg programu” stoi także przy kwotach, które z taryfy nie wynikają. Nowe słowa muszą je rozróżniać:

| Stan | Kod | Skąd kwota |
|---|---|---|
| Pierwsza polisa | `program.ts:578` | taryfa programu |
| Odnowienie: nowa działalność albo nowa suma | `program.ts:697`, `:704` | taryfa programu |
| Odnowienie: tylko ochrona prawna | `program.ts:706-708` | obecna składka + 92 zł. Obecna składka pochodzi z polisy i nie zawsze jest stawką z tabeli (przypadek w `program.test.ts:106`) |
| Odnowienie: tylko adres albo „Inne zmiany”; odnowienie bez zmian | `program.ts:709`; `src/routes/api/odnowienie/[klucz]/+server.ts:370-374` | obecna składka bez zmian |
| Zabiegi a–h – zawsze | `program.ts:573`, `:690` | brak kwoty – wycena indywidualna |
| Więcej niż 8 osób albo brak danych – tylko gdy kwotę liczy taryfa (pierwsza polisa, nowa działalność, nowa suma) | `program.ts:73`, `:577`, `:696`, `:703` | brak kwoty – wycena indywidualna |

**Więcej niż 8 osób nie zawsze oznacza brak kwoty.** Przy odnowieniu bez nowej działalności i bez nowej sumy `wycenaWniosku` nie sprawdza liczby osób ani rodzajów z APK. Przykład: APK „9+”, obecna składka 500 zł, zaznaczona tylko ochrona prawna → CRM pokazuje 592 zł (`program.ts:706-708`). Przy samej zmianie adresu, „Innych zmianach” i odnowieniu bez zmian zostaje obecna składka. Przy kwocie z ochroną prawną łagodzą to dziś słowa „orientacyjna” i „potwierdzi doradca”; po ich usunięciu klient dostałby ją jako pewną. Rozstrzygnięcie – p. 7 d. **[22.12.2026: wniosek wykonawcy (nie cytat) z odpowiedzi zleceniodawcy na Q11 – „tak, wycena indywidualna w naszym programie to zawsze ankieta”: więcej niż 8 osób także przy odnowieniu to ankieta i wycena indywidualna, bez kwoty; szczegóły w briefie `2026-12-22-Q10-Q11-osoby-i-ankieta.md`, p. 5.]**

Proponowana funkcja (kolejność jak w `wycenaWniosku`; `skladkaProgramu` i `wycenaNowej` zostają bez zmian):

```ts
// Skąd jest kwota we wniosku: taryfa programu (pierwsza polisa, nowa suma, nowa działalność) albo obecna składka
// (odnowienie bez zmian, zmiana adresu, dopisana ochrona prawna). Przy wycenie indywidualnej kwoty nie ma.
export type ZrodloKwoty = 'taryfa' | 'obecna';
export function zrodloKwoty(w: Pick<Wniosek, 'decyzja' | 'zmiany'> | null): ZrodloKwoty | null {
	if (!w || w.decyzja === 'nie') return null;
	if (w.decyzja === 'nowa') return 'taryfa';
	const z = w.decyzja === 'zmiany' ? w.zmiany : null;
	return z && (z.zmiana_dzialalnosci || z.wyzsza_suma) ? 'taryfa' : 'obecna';
}
```

## 4. Teksty: było → ma być

W tabelach „certyfikat” to certyfikat programu i pierwsza polisa (`polisa_indywidualna = false`). Polisa zawarta indywidualnie (seria 436…) ma osobne brzmienie – p. 5.

### 4.1 Strona klienta

| Plik:linia | Było | Ma być (certyfikat) |
|---|---|---|
| `src/lib/components/renewal/WycenaInfo.svelte:17` | „Składka orientacyjna wg programu: **X zł** ({opis})” | kwota z taryfy: „Składka wg taryfy programu: **X zł** ({opis})”; obecna składka + ochrona prawna: „Składka po zmianach: **X zł** (obecna składka + 92 zł ochrona prawna)” |
| `WycenaInfo.svelte:26` | „Ostateczną składkę potwierdzi doradca.” | usunąć (zostaje tylko przy polisie 436…, p. 5) |
| `KrokWniosek.svelte:149` | „Składki orientacyjne według taryfy programu[, z ochroną prawną]. Ostateczną składkę potwierdzimy przed wystawieniem certyfikatu.” | „Składki według taryfy programu[, z ochroną prawną].” |
| `KrokWniosekNowy.svelte:187` | jw. | „Składki według taryfy programu[, z ochroną prawną].” |
| `KrokWniosekNowy.svelte:36` | „Podaj dane gabinetu, początek ochrony i sumę gwarancyjną — od razu zobaczysz orientacyjną składkę.” | „Podaj dane gabinetu, początek ochrony i sumę gwarancyjną — od razu zobaczysz składkę albo informację o indywidualnej wycenie.” |
| `KrokWniosekNowy.svelte:281` | „Wybierz sumę gwarancyjną, żeby zobaczyć orientacyjną składkę.” | „Wybierz sumę gwarancyjną, żeby zobaczyć składkę.” (to samo zdanie co w kalkulatorze portalu) |
| `src/routes/odnowienie/[klucz]/+page.svelte:188` | „…suma gwarancyjna i ochrona prawna — od razu zobaczysz orientacyjną składkę według taryfy programu.” | „…suma gwarancyjna i ochrona prawna — od razu zobaczysz składkę według taryfy programu albo informację o indywidualnej wycenie.” |
| `+page.svelte:265` | „Przy zmianach od razu zobaczysz orientacyjną składkę.” | „Przy zmianach od razu zobaczysz składkę albo informację o indywidualnej wycenie.” |
| `+page.svelte:328` (pierwsza polisa, po wysłaniu) | „Składka orientacyjna: **X zł**. Doradca potwierdzi ostateczną składkę i sposób płatności.” | „Składka wg taryfy programu: **X zł**. Doradca potwierdzi sposób płatności.” |
| `+page.svelte:355` (odnowienie ze zmianami, po wysłaniu) | „Składka orientacyjna: **X zł**. Doradca potwierdzi ostateczną składkę.” | kwota z taryfy: „Składka wg taryfy programu: **X zł**.”; tylko ochrona prawna: „Składka po zmianach: **X zł**.”; bez zmiany składki (np. adres): „Składka bez zmian: **X zł** rocznie.” |

`WycenaInfo` potrzebuje informacji, skąd jest kwota (np. `zTaryfy={zrodloKwoty(s.wniosek) === 'taryfa'}`) – używają go `KrokWniosek.svelte:348`, `KrokWniosekNowy.svelte:279` i `KrokPodsumowanie.svelte:184`. Na ekranie po wysłaniu (`+page.svelte`) `s.wniosek` jest jeszcze w stanie strony.

Brzmienia dla „obecnej składki” (także z ochroną prawną) dotyczą odnowień, w których APK podaje do 8 osób. Przy „9+” obowiązuje odpowiedź na p. 7 d.

Zdanie „Składki według taryfy programu…” pod kafelkami sum pokazywać tylko wtedy, gdy kafelki mają kwoty (np. `Object.keys(s.skladkiSum).length > 0`). Dziś stoi także przy więcej niż 8 osobach, obok „składka do wyceny”. **[22.12.2026: przy więcej niż 8 osobach ma tam stać zdanie z briefu `2026-12-22-Q10-Q11-osoby-i-ankieta.md`, p. 4.2: „Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia na podstawie ankiety.”]**

### 4.2 E-maile

| Plik:linia | Było | Ma być |
|---|---|---|
| `src/lib/server/renewalDocs.ts:234` (zaproszenie, HTML) | „…i ochrona prawna — od razu z orientacyjną składką,” | „…i ochrona prawna — od razu ze składką według taryfy programu albo informacją o indywidualnej wycenie,” |
| `renewalDocs.ts:245` (zaproszenie, tekst) | „…suma gwarancyjna i ochrona prawna z orientacyjną składką, podpis.” | „…suma gwarancyjna i ochrona prawna — od razu ze składką według taryfy programu albo informacją o indywidualnej wycenie, podpis.” |
| `renewalDocs.ts:438` (potwierdzenie, pierwsza polisa) | „Doradca sprawdzi wniosek, potwierdzi składkę i przygotuje certyfikat na okres …” | gdy `skladka_nowa != null`: „Doradca sprawdzi wniosek i przygotuje certyfikat na okres …”; bez kwoty – jak dziś |
| `renewalDocs.ts:445` (potwierdzenie, odnowienie ze zmianami) | „Doradca sprawdzi zmiany i potwierdzi zakres oraz składkę przed wystawieniem certyfikatu na okres …” | gdy `skladka_nowa != null` i to certyfikat: „Doradca sprawdzi zmiany i przygotuje certyfikat na okres …”; bez kwoty, przy polisie 436… i w przypadku z p. 7 d (jeśli kwota zostaje) – jak dziś |
| `renewalDocs.ts:375` → `:530` (powiadomienie biura, wiersz „Składka”) | „X zł (orientacyjnie wg programu, potwierdzi doradca)” | z `opisSkladki`, p. 4.3 |

### 4.3 PDF i opisy dla doradcy

| Plik:linia | Było | Ma być |
|---|---|---|
| `renewalDocs.ts:271` (PDF APK, „Warianty sumy gwarancyjnej”; `wariantySum`) | „Składki orientacyjne według taryfy programu.” | „Składki według taryfy programu — stałe, gdy zabiegi nie wymagają ankiety indywidualnej oceny ryzyka. Przy zabiegach wymagających ankiety składkę ustala indywidualnie STU Ergo Hestia SA.” (nazwa z `UBEZPIECZYCIEL`) |
| `renewalDocs.ts:370-381` (`opisSkladki`) | „X zł (orientacyjnie wg programu, potwierdzi doradca)” | kwota z taryfy: „X zł (wg taryfy programu)”; obecna składka, także z dopisaną ochroną prawną: „X zł” |

W PDF APK warunek jest potrzebny: APK powstaje przed wnioskiem, więc klient nie wskazał jeszcze zabiegów a–h, a kwoty już w dokumencie są. O liczbie osób zdanie nie musi mówić: przy więcej niż 8 osobach kwot w tym miejscu nie ma, jest zdanie z `renewalDocs.ts:273`.

`opisSkladki` trafia do PDF wniosku (`:671`, `:683`), e-maila do biura (`:530`), notatki w leadzie (`renewalFlow.ts:427`) i zadania dla doradcy (`renewalFlow.ts:473`) – wystarczy zmiana w jednym miejscu **[22.12.2026: brzmienie „do indywidualnej wyceny przez doradcę” z bloku niżej zmienia brief `2026-12-22-Q10-Q11-osoby-i-ankieta.md`, p. 4.4]**:

```ts
export function opisSkladki(r: Pick<RenewalRow, 'decyzja' | 'skladka_nowa'> & Partial<Pick<RenewalRow, 'nr_polisy' | 'wniosek'>>): string {
	if (r.decyzja === 'nie') return '—';
	if (r.skladka_nowa == null) return 'do indywidualnej wyceny przez doradcę';
	const uwagi = [
		...(zrodloKwoty(r.wniosek ?? null) === 'taryfa' ? ['wg taryfy programu'] : []),
		...(r.decyzja !== 'nowa' && polisaIndywidualna(r) ? [ADNOTACJA_OCENY_RYZYKA] : [])
	];
	return formatZl(Number(r.skladka_nowa)) + (uwagi.length ? ` (${uwagi.join('; ')})` : '');
}
```

### 4.4 Oświadczenie klienta przy pierwszej polisie – treść do akceptacji zleceniodawcy

`src/lib/renewals/program.ts:379` (`OSWIADCZENIA_NOWEJ[1]`) – pole do zaznaczenia (`KrokWniosekNowy.svelte:290`) i PDF wniosku (`renewalDocs.ts:704`).

- Było: „…które otrzymam przed wystawieniem certyfikatu, a ostateczną składkę potwierdza doradca.”
- Propozycja: „…które otrzymam przed wystawieniem certyfikatu. Wiem też, że przy zabiegach wymagających ankiety ERGO Hestii i przy więcej niż 8 osobach wykonujących zabiegi składkę ustala indywidualnie ubezpieczyciel.”

To oświadczenie, które klient składa, więc brzmienie zatwierdza zleceniodawca. Podpisany skrót treści zawiera tylko `oswiadczenia: true`, bez brzmienia (`src/lib/server/podpis.ts:112-124`): stare podpisy i zapisane PDF-y się nie zmienią, ale CRM nie wykaże ze skrótu, które brzmienie klient zaznaczył. Można to rozwiązać jak przy ankiecie (`oswiadczenie_tresc`, migawka tekstu we wniosku) – opcja, nie warunek odbioru.

### 4.5 Komentarze w kodzie

Bez wpływu na klienta, ale opisują dawną zasadę: `program.ts:71` („Wynik jest orientacyjny: ostateczną składkę potwierdza doradca.”), `WycenaInfo.svelte:4`, `stan.svelte.ts:235`, `KrokWniosek.svelte:21` i `:112`, `KrokWniosekNowy.svelte:23`, `renewalDocs.ts:259`. Propozycja dla `program.ts:71`: „Składka wg tabeli programu – stała, gdy salon nie musi wypełniać ankiety indywidualnej oceny ryzyka (decyzja zleceniodawcy z 21.12.2026). Zabiegi z ankiety i więcej niż 8 osób – wycena indywidualna na podstawie ankiety.”

### 4.6 Trafienia, które nie dotyczą składki

`src/lib/server/renewals.ts:443` („orientacyjnie” o dacie początku okresu), `src/lib/gwarancje.ts:37` i `supabase/migrations/20261012000001_sprzedaz_leady_zgloszenia.sql:309` („w ostateczności”), `renewalFlow.ts:351` i `README.md:348` („do potwierdzenia” o załączniku i odnowieniu). Testów z tymi słowami nie ma; `docs/`, `scripts/`, `static/` i `supabase/functions/` nie mają ich wcale.

## 5. Polisa zawarta indywidualnie (seria 436…) – zastrzeżenie zostaje

Taka polisa powstała po ocenie ryzyka (`polisaIndywidualna`, `program.ts:660-675`), więc według reguły z p. 1 jej składka nie jest stała. `ADNOTACJA_OCENY_RYZYKA` („może ulec zmianie po ocenie ryzyka”) zostaje bez zmian. Kwota pojawia się przy niej w czterech stanach:

| Stan przy `polisa_indywidualna = true` | Dziś | Ma być |
|---|---|---|
| Nowa suma albo nowa działalność – kwota z taryfy | „Składka orientacyjna wg programu: X zł (…)” + adnotacja + „Ostateczną składkę potwierdzi doradca.” | „Proponowana składka wg taryfy programu: X zł (…)” + „Proponowana składka może ulec zmianie po ocenie ryzyka.” + „Ostateczną składkę potwierdzi doradca.” |
| Tylko ochrona prawna – „obecna składka + 92 zł ochrona prawna” | jw. | „Proponowana składka po zmianach: X zł (obecna składka + 92 zł ochrona prawna)” + te same dwa zdania |
| „Składka bez zmian: X zł rocznie.” (np. zmiana adresu; `WycenaInfo.svelte:30-36`) | + „Proponowana składka może ulec zmianie po ocenie ryzyka.” | bez zmian |
| Odnowienie bez zmian (`KrokWniosek.svelte:36`, `+page.svelte:248-249` i `:360-363`, e-mail zaproszenia `renewalDocs.ts:116-118`) | składka z dopiskiem „może ulec zmianie po ocenie ryzyka” | bez zmian |

Pozostałe miejsca przy polisie 436…:

- `KrokWniosek.svelte:149-150` – „Składki według taryfy programu[, z ochroną prawną].” i bez zmian zdanie „Twoja polisa była zawarta indywidualnie, po ocenie ryzyka, dlatego proponowana składka może ulec zmianie po ocenie ryzyka.”;
- `+page.svelte:355` – „Proponowana składka [wg taryfy programu | po zmianach]: X zł, może ulec zmianie po ocenie ryzyka. Doradca potwierdzi ostateczną składkę.”;
- `opisSkladki` – „X zł (wg taryfy programu; może ulec zmianie po ocenie ryzyka)” albo „X zł (może ulec zmianie po ocenie ryzyka)”;
- **do dopisania:** `wariantySum` (`renewalDocs.ts:261-281`, PDF APK) nie sprawdza dziś `polisaIndywidualna(r)`. Po usunięciu słowa „orientacyjne” pokazałaby przy polisie 436… kwoty z taryfy bez żadnego zastrzeżenia. Gdy `polisaIndywidualna(r)`, w miejscu zdania z p. 4.3: „Składki według taryfy programu. Obecna polisa była zawarta indywidualnie, po ocenie ryzyka, dlatego proponowana składka może ulec zmianie po ocenie ryzyka.”

## 6. Czego nie zmieniać

- „**Składka do indywidualnej wyceny** — {powód}.” i „Doradca przygotuje wycenę i skontaktuje się z Tobą.” (`WycenaInfo.svelte:28-29`) – zabiegi a–h, więcej niż 8 osób, brak danych do wyceny. **[22.12.2026: powód przy więcej niż 8 osobach i zdanie „Doradca przygotuje wycenę…” zmienia brief `2026-12-22-Q10-Q11-osoby-i-ankieta.md`, p. 3 i 4 – wycenia ERGO Hestia na podstawie ankiety.]**
- „Przy zabiegach wymagających ankiety składkę ustala indywidualnie ubezpieczyciel.” (`KrokWniosek.svelte:147`, `KrokWniosekNowy.svelte:185`). **[22.12.2026: to zdanie zostaje, a obok dochodzi osobne dla więcej niż 8 osób – brief `2026-12-22-Q10-Q11-osoby-i-ankieta.md`, p. 4.2.]**
- „składka do wyceny” na kafelkach sum (`KrokWniosek.svelte:136`, `KrokWniosekNowy.svelte:174`), „Składkę ustala indywidualnie … (więcej niż 8 osób wykonujących zabiegi).” (`renewalDocs.ts:273`), „do indywidualnej wyceny przez doradcę” (`:380`), „Składka zostanie wyceniona indywidualnie — doradca skontaktuje się z Tobą.” (`+page.svelte:326`, `:353`). **[22.12.2026: brzmienia `renewalDocs.ts:273` i `:380` oraz `+page.svelte:326` i `:353` zmienia brief `2026-12-22-Q10-Q11-osoby-i-ankieta.md`, p. 4.2 i 4.4; „składka do wyceny” na kafelkach zostaje.]**
- „Doradca potwierdzi składkę i zakres…” (`+page.svelte:330`, `:357`) – stoi tylko wtedy, gdy kwoty nie ma.
- `ADNOTACJA_OCENY_RYZYKA` i wszystkie jej użycia (p. 5).
- „Dopisanie zabiegów z innej listy zmienia rodzaj działalności i składkę według taryfy programu — nową składkę widzisz niżej.” (`KrokWniosek.svelte:293`) – portal cytuje to zdanie dosłownie.
- Tytuł zadania „Odnowienie ze zmianami: sprawdź i potwierdź składkę” (`renewalFlow.ts:465`) – tekst wewnętrzny, klient go nie widzi.
- Liczenie: `skladkaProgramu`, `wycenaNowej`, `wycenaWniosku` – poza zmianą kategorii z D45 i, po odpowiedzi zleceniodawcy, przypadkiem z p. 7 d.
- `data-testid` w zmienianych miejscach (`wycena`, `wycena-adnotacja`, `wycena-obecna`, `wynik-skladka`).

## 7. Przypadki brzegowe – do decyzji zleceniodawcy

Reguła z p. 1 ich nie rozstrzyga. Do odpowiedzi proponuję wariant z ostatniej kolumny.

| # | Przypadek | Propozycja |
|---|---|---|
| a | Klient wpisał „Inne zmiany” albo „Uwagi do wniosku” (podpowiedź w polu: „np. zabiegi spoza list programu, pytania do doradcy”, `KrokWniosekNowy.svelte:274`). CRM pokazuje wtedy kwotę, choć opis może zmienić zakres | przy niepustym `zmiany.inne` pod kwotą: „Kwota dotyczy zakresu zaznaczonego we wniosku. Opisane uwagi sprawdzi doradca.” |
| b | Zaznaczone „Wykonuję zabiegi wymagające ankiety”, ale żadna pozycja a–h. Kwota nadal jest widoczna, a wysłanie blokuje walidacja (`stan.svelte.ts:384`). Portal od 22.12.2026 kwoty wtedy nie pokazuje (pole wyniku: „Zaznacz zabiegi wymagające ankiety.”, przy sumach „składka do wyceny”), bo z ankietą składka nie jest stała | jak w portalu: przy zaznaczonej ankiecie bez pozycji nie pokazywać kwoty w `WycenaInfo` ani przy sumach (`stan.svelte.ts:238` – warunek bez `zabiegi_ankieta.length`) |
| c | Odnowienie salonu, który w poprzednim okresie miał zabiegi a–h na certyfikacie 472… z osobnym potwierdzeniem ERGO Hestii (`policyImport/wniosek.ts:199-206`). `polisaIndywidualna` go nie rozpozna, a klient może nie zaznaczyć zabiegów ponownie – zobaczy kwotę bez zastrzeżeń | sprawdzić, czy takie certyfikaty istnieją (14 C19); jeśli tak – traktować je przy odnowieniu jak polisę 436… |
| d | Odnowienie certyfikatu, w którym APK podaje więcej niż 8 osób (`9+`), bez nowej sumy i bez nowej działalności. CRM pokazuje obecną składkę, a przy dopisanej ochronie prawnej – obecną składkę + 92 zł (p. 3). To samo pytanie dotyczy APK z inną liczbą osób (np. 6–8 zamiast 1–5) albo z innymi rodzajami działalności niż dotąd: bez nowej sumy i nowej działalności CRM składki nie przelicza | przy `apk.osoby === '9+'` – „Składka do indywidualnej wyceny”, także przy samym adresie i bez zmian (`wycenaWniosku` i wyliczenie `skladka_nowa` w `src/routes/api/odnowienie/[klucz]/+server.ts:370-374`). Jeśli liczenia nie ruszamy – przy tej kwocie zostawić „Ostateczną składkę potwierdzi doradca.” (`WycenaInfo.svelte:26`, `+page.svelte:355`) i dotychczasowe zdanie e-maila (`renewalDocs.ts:445`). **[22.12.2026, wniosek wykonawcy z odpowiedzi na Q11: przy `9+` obowiązuje propozycja z tej komórki i krok ankiety – brief `2026-12-22-Q10-Q11-osoby-i-ankieta.md`, p. 5. Pytanie o inną liczbę osób do 8 i inne rodzaje działalności zostaje otwarte.]** |

## 8. Kryteria odbioru

1. D45 wdrożone: pierwsza polisa, gabinet kosmetyczny + kosmetologiczny, 1–5 osób, 200 000 zł, bez ochrony prawnej → „Składka wg taryfy programu: 980,00 zł”.
2. Certyfikat, bez pozycji a–h, do 8 osób: na stronie klienta, w e-mailach i w PDF nie ma słów „orientacyjna”, „ostateczna składka”, „potwierdzi doradca” przy kwocie.
3. Ta sama ścieżka z jedną pozycją a–h: „Składka do indywidualnej wyceny — zabiegi wymagające ankiety podlegają ocenie ubezpieczyciela.”, żadnej kwoty składki po zmianach, w PDF wniosku „do indywidualnej wyceny przez doradcę” [22.12.2026: brzmienie zmienia brief Q10–Q11, p. 4.4]. Więcej niż 8 osób przy pierwszej polisie, nowej sumie albo nowej działalności – wycena indywidualna, jak dziś.
4. Certyfikat, APK do 8 osób, odnowienie tylko z ochroną prawną (obecnie 500 zł) → „Składka po zmianach: 592,00 zł (obecna składka + 92 zł ochrona prawna)”, bez słów „wg taryfy programu”.
5. Polisa 436…, nowa suma → „Proponowana składka wg taryfy programu: …”, adnotacja „może ulec zmianie po ocenie ryzyka” i zdanie o potwierdzeniu przez doradcę; tak samo adnotacja w PDF APK (p. 5).
6. PDF APK z kwotami ma zdanie o zabiegach wymagających ankiety.
7. `grep -rniE "orientacyjn|ostateczn\w+ składk|potwierdzi doradca|potwierdzimy przed wystawieniem" src` zwraca tylko: `renewals.ts:443` (data) oraz gałęzie polisy 436… w `WycenaInfo.svelte` i `+page.svelte` (i gałąź z p. 7 d, jeśli tam kwota zostaje). Do akceptacji nowej treści (p. 4.4) zostaje też oświadczenie w `program.ts:379` – dotyczy to również kryterium 2.
8. Test jednostkowy `zrodloKwoty` (pierwsza polisa, nowa suma, nowa działalność, sama ochrona prawna, sam adres, bez zmian, rezygnacja).
9. Po odpowiedzi na p. 7 d (dla `9+` od 22.12.2026 – wniosek wykonawcy z Q11, nie cytat: wycena indywidualna z ankietą, brief Q10–Q11, p. 5) – test jednostkowy: odnowienie certyfikatu, APK „9+”, obecna składka 500 zł, tylko ochrona prawna → wycena indywidualna, bez kwoty (propozycja). Jeśli liczenie zostaje: „Składka po zmianach: 592,00 zł (obecna składka + 92 zł ochrona prawna)” i zdanie „Ostateczną składkę potwierdzi doradca.”.

## 9. Co zmieni się w kontrolach portalu

- `snippets/taryfa-oc-beauty.json` → `teksty_crm` nie zawiera żadnego z usuwanych zdań – bez zmian.
- `narzedzia/makiety/check_zabiegi_pdf.py` ich nie sprawdza – bez zmian.
- `narzedzia/makiety/check_zgodnosc_crm.py` sprawdza **jedno**: „Wybierz sumę gwarancyjną, żeby zobaczyć orientacyjną składkę.” w `KrokWniosekNowy.svelte`. Po wdrożeniu kontrola zgłosi błąd `komunikaty_brakow.suma`. Portal usuwa wtedy zamianę słów z warunku (`kb['suma'].replace('zobaczyć składkę', 'zobaczyć orientacyjną składkę')` → `kb['suma']`), a w `taryfa-oc-beauty.json` skraca komentarz przy `komunikaty_brakow`. Sprawdzone 21.12.2026 na kopii kodu z podmienionymi tekstami: to jedyny nowy błąd obu kontroli.
- Wdrożenie D45 zmienia te kontrole osobno (brief D45, p. 5).

## 10. Kolejność wdrożenia

1. CRM: D45 (`kategoriaZRodzajow`) razem z ustaleniem, od kiedy obowiązuje (brief D45, p. 4; 14 C16). Część 2 briefu D45 (zabiegi, D50) może iść później – ze zdaniem z p. 2.
2. Zleceniodawca: akceptacja treści oświadczenia (p. 4.4) i odpowiedzi na p. 7 a–d.
3. CRM: słowa przy składce (p. 3–5) – w tym samym wdrożeniu co D45 albo po nim. Oświadczenie z p. 4.4 dopiero po akceptacji, a słowa przy „obecnej składce” z APK „9+” – po odpowiedzi na p. 7 d; reszta może iść wcześniej. **[22.12.2026: dla „9+” – razem z krokiem ankiety, 14 P1-17.]**
4. CRM daje znać portalowi (commit lub wersja).
5. Portal: zmiana warunku w `check_zgodnosc_crm.py` (p. 9), odnotowanie w 14 (P1-15) i w 00 (Q6).

Wnioski złożone przed wdrożeniem: zapisane PDF-y i wysłane e-maile zostają. Wyjątek: gdy brakuje PDF APK i ktoś utworzy go później z panelu (`renewalFlow.ts:100`), dostanie nowe brzmienie i kwoty według bieżącej reguły.

## 11. Plakietka „najczęściej wybierany” – osobny brief

Rozstrzygnięte 22.12.2026 (00, Q7): plakietka przy sumie 200 000 zł znika z CRM. Zmiana jest w `2026-12-22-Q7-plakietka-najczesciej-wybierany.md` (14 P1-16) i nie zależy od tego briefu ani od D45 – można ją wdrożyć wcześniej. Obie zmiany dotykają `wariantySum()` w `renewalDocs.ts`, więc przy wdrażaniu ich osobno sprawdź, czy druga nie przywraca dopisku.
