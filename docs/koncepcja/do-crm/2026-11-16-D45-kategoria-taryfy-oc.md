# Zmiana dla CRM: kategoria taryfy OC – rodzaje działalności z obu list (D45) i zabieg z innej listy (D50)

| | |
|---|---|
| Dla | zespołu CRM Aura Expert (repozytorium `crmaura`) |
| Data | 16.11.2026; 22.12.2026 dodana reguła z zabiegami (p. 7) i odświeżone numery linii |
| Źródło decyzji | zleceniodawca, 16.11.2026 (D45) i 22.12.2026 (D50); rejestr decyzji portalu: `docs/koncepcja/00-koncepcja-portalu-beautypolisa.md`, D45, D47 i D50 |
| Stan kodu CRM, do którego odnosi się ten opis | `crmaura` @ `e11c8d2` (v1.104.0, 2.12.2026) – numery linii z tego commita (pierwsza wersja opisu: `e01fbfb`, 11.11.2026) |
| Sprawdzenie 22.12.2026 | na `e11c8d2` (v1.104.0, 2.12.2026) niewdrożone ani D45, ani D50 – `kategoriaZRodzajow` w `src/lib/renewals/program.ts:53-65` bez zmian, a zabiegów z list nr 1–3 wniosek nie zbiera. Od tej zmiany zależy brief `2026-12-21-Q6-slowa-przy-skladce.md` (kwota bez słowa „orientacyjna”) |
| Stan portalu | kalkulator OC portalu liczy według D45 i (od 22.12.2026) D50; do czasu zmiany w CRM obie aplikacje dają różne kwoty dla 9 kombinacji z tabeli w p. 3 i dla salonu z co najmniej jednym zabiegiem z innej listy (p. 7) |
| Kolejność | **część 1** (p. 1–6, same rodzaje) można wdrożyć od razu; **część 2** (p. 7, zabiegi) wymaga najpierw listy zabiegów klienta w CRM. Brief Q6 czeka na część 1 (a do czasu części 2 dodaje przy kwocie zdanie o zabiegach z listy – Q6, p. 2), a brief Q7 (`2026-12-22-Q7-plakietka-najczesciej-wybierany.md`) na nic nie czeka |

Plik możesz w całości wkleić jako zadanie do sesji pracującej na repozytorium `crmaura`.

## 1. Co zmienić – część 1: rodzaje działalności (D45)

Zleceniodawca zdecydował (16.11.2026): **gabinet kosmetyczny razem z gabinetem kosmetologicznym płaci według pełnej taryfy**, czyli 850 / 980 / 1250 zł przy sumie 100 000 / 200 000 / 300 000 zł. Dziś CRM liczy dla tej kombinacji taryfę „Gabinety kosmetologiczne”: 650 / 790 / 950 zł.

Portal stosuje decyzję jako zasadę ogólną, tak jak dawny portal („grupy 1 i 2 razem → stawki grupy 3”). Zasada w języku rodzajów działalności z CRM (`RODZAJE_GABINETU`):

- **Załącznik nr 1** (gabinety kosmetyczne i fryzjerskie): `kosmetyczny`, `fryzjerski`, `masaz`;
- **Załącznik nr 2** (gabinety kosmetyczne i kosmetologiczne): `kosmetologiczny`, `tatuaz`;
- **pełna** (`pelny`): `podologiczny` z czymkolwiek albo co najmniej jeden rodzaj z Załącznika nr 1 razem z co najmniej jednym rodzajem z Załącznika nr 2;
- **kosmetologiczna** (`kosmetologiczny`): tylko rodzaje z Załącznika nr 2;
- **podstawowa** (`kosmetyczny_fryzjerski`): tylko rodzaje z Załącznika nr 1.

Różnica wobec obecnej reguły: dziś pełną taryfę daje z Załącznikiem nr 2 tylko `fryzjerski`. Po zmianie dają ją też `kosmetyczny` i `masaz`.

> **Potwierdzone przez zleceniodawcę 18.11.2026:** „każde połączenie co najmniej dwóch list zabiegowych daje stawkę z kolumny 3, więc najwyższe stawki”. Zasada obejmuje wszystkie rodzaje, także salon masażu i salon tatuażu – wdrożyć w CRM całą tabelę z p. 3 (9 połączeń).

## 2. Gdzie w kodzie

Jedno miejsce reguły, wiele miejsc użycia. Wystarczy zmienić funkcję, ale sprawdź każde użycie.

| Plik | Co | Zmiana |
|---|---|---|
| `src/lib/renewals/program.ts:53-65` | komentarz i `kategoriaZRodzajow()` | nowa reguła (niżej) i nowy komentarz |
| `src/lib/renewals/program.test.ts:49-50`, `:114-130` | testy kategorii i kwot | zmienić oczekiwania (test z linii 49: `['kosmetyczny', 'kosmetologiczny']` przy 200 000 zł 790 → 980 zł; `['masaz','kosmetologiczny']` → `'pelny'`, `['tatuaz','kosmetyczny','masaz']` → `'pelny'`), dopisać `['kosmetyczny','kosmetologiczny']` → `'pelny'` i kwotę 980 zł przy 200 000 zł |
| `src/lib/renewals/program.ts:568-579` | `wycenaNowej()` – pierwsza polisa | bez zmian w kodzie; zmienia się wynik |
| `src/lib/renewals/program.ts:678-710` | `wycenaWniosku()` – odnowienie ze zmianą działalności lub sumy | bez zmian w kodzie; zmienia się wynik |
| `src/lib/components/renewal/stan.svelte.ts:235-251` | `skladkiSum` – kwoty przy kafelkach sum we wniosku | bez zmian w kodzie; zmienia się wynik |
| `src/lib/server/renewalDocs.ts:259-268` | `wariantySum()` – warianty sum w PDF APK (załącznik do e-maila) | bez zmian w kodzie; zmienia się wynik |
| `src/lib/policyImport/wniosek.ts:161-172` | porównanie zakresu na certyfikacie z kategorią z wniosku | bez zmian w kodzie; **skutek dla istniejących polis** – p. 4 |

Proponowana funkcja (ten sam kontrakt i typy):

```ts
// Kategoria taryfy z rodzajów działalności (decyzja zleceniodawcy z 16.11.2026, D45):
// podologia → pełna; rodzaj z Załącznika nr 1 (kosmetyczny, fryzjerski, masaż) razem z rodzajem
// z Załącznika nr 2 (kosmetologiczny, tatuaż) → pełna; tylko Załącznik nr 2 → kosmetologiczna;
// tylko Załącznik nr 1 → podstawowa.
const RODZAJE_LISTY_1: RodzajGabinetu[] = ['kosmetyczny', 'fryzjerski', 'masaz'];
const RODZAJE_LISTY_2: RodzajGabinetu[] = ['kosmetologiczny', 'tatuaz'];
export function kategoriaZRodzajow(rodzaje: RodzajGabinetu[]): Kategoria | null {
	if (!rodzaje.length) return null;
	const r = new Set(rodzaje);
	const lista1 = RODZAJE_LISTY_1.some((x) => r.has(x));
	const lista2 = RODZAJE_LISTY_2.some((x) => r.has(x));
	if (r.has('podologiczny') || (lista1 && lista2)) return 'pelny';
	if (lista2) return 'kosmetologiczny';
	return 'kosmetyczny_fryzjerski';
}
```

## 3. Kombinacje, które zmieniają kategorię

Z 63 niepustych kombinacji sześciu rodzajów zmienia się 9. Pozostałe 54 dają tę samą kategorię co dziś.

| Rodzaje działalności | Dziś w CRM | Po zmianie (portal już tak liczy) | Składka do 5 osób, 100 000 / 200 000 / 300 000 zł |
|---|---|---|---|
| kosmetyczny + kosmetologiczny | kosmetologiczna | pełna | 650 / 790 / 950 → 850 / 980 / 1250 zł |
| kosmetyczny + tatuaż | kosmetologiczna | pełna | jw. |
| masaż + kosmetologiczny | kosmetologiczna | pełna | jw. |
| masaż + tatuaż | kosmetologiczna | pełna | jw. |
| kosmetyczny + kosmetologiczny + masaż | kosmetologiczna | pełna | jw. |
| kosmetyczny + kosmetologiczny + tatuaż | kosmetologiczna | pełna | jw. |
| kosmetyczny + masaż + tatuaż | kosmetologiczna | pełna | jw. |
| kosmetologiczny + masaż + tatuaż | kosmetologiczna | pełna | jw. |
| kosmetyczny + kosmetologiczny + masaż + tatuaż | kosmetologiczna | pełna | jw. |

Dopłata 6–8 osób (+25 %), ochrona prawna (+92 zł, bez dopłaty), zabiegi z ankiety i więcej niż 8 osób – bez zmian.

## 4. Skutki dla istniejących klientów – do decyzji przed wdrożeniem

- **Odnowienia.** Salon z kombinacją z p. 3, ubezpieczony dziś w taryfie „Gabinety kosmetologiczne”, przy odnowieniu ze zmianą sumy albo działalności dostanie wyższą składkę z pełnej taryfy (np. 790 → 980 zł przy 200 000 zł). Trzeba ustalić, od kiedy nowa reguła obowiązuje: od wniosków złożonych po dacie wdrożenia, od nowego okresu ochrony, czy także dla trwających odnowień (szkice wniosków, otwarte linki).
- **Import polis** (`policyImport/wniosek.ts:161-172`). Certyfikaty wystawione wcześniej dla tych kombinacji mają zakres „Gabinety kosmetologiczne”. Po zmianie porównanie z wnioskiem pokaże różnicę „zakres na polisie … z wniosku wynika Gabinety kosmetyczne, kosmetologiczne, fryzjerskie i podologiczne”. Proponuję porównywać kategorię według reguły z dnia złożenia wniosku albo oznaczać takie różnice jako „sprzed D45”. Dla części 2 (p. 7) to samo: certyfikat gabinetu z jednym rodzajem i zabiegiem z innej listy, wystawiony wcześniej na niższy zakres, pokaże różnicę „sprzed D50”.
- **Zgodność z programem.** Przed wdrożeniem warto potwierdzić u ERGO Hestii, że zakres „Gabinety kosmetyczne, kosmetologiczne, fryzjerskie i podologiczne” jest właściwy dla tych kombinacji i dla gabinetu z jednym rodzajem działalności i zabiegiem z innej listy (Program WA50/003353/24/A z Aneksem nr 5), bo nazwa kategorii trafia na certyfikat.

## 5. Kryteria odbioru części 1

1. `kategoriaZRodzajow()` daje dla wszystkich 63 kombinacji wynik z zasady w p. 1. Test może wygenerować kombinacje i porównać je z regułą zapisaną w teście albo z tabelą z p. 3 i kategoriami pozostałych 54 bez zmian.
2. `wycenaNowej()` i `wycenaWniosku()` dla `['kosmetyczny','kosmetologiczny']`, do 5 osób, 200 000 zł, bez ochrony prawnej → 980 zł; z 6–8 osobami → 1225 zł; z ochroną prawną → 1072 zł.
3. Kafelki sum we wniosku i warianty w PDF APK dołączonym do e-maila pokazują 850 / 980 / 1250 zł dla tej kombinacji.
4. Decyzja z p. 4 (od kiedy, import polis) zapisana w kodzie i w dokumentacji CRM.
5. Po wdrożeniu daj znać portalowi: wtedy usuwamy oznaczenia `odstepstwo_D45` z `narzedzia/makiety/kontrola/kalkulator-przypadki.json` i wyjątek D45 z `narzedzia/makiety/check_zgodnosc_crm.py`. Oznaczenia `odstepstwo_D50` zostają do wdrożenia części 2 (p. 7); po niej kontrola zgodności portalu z CRM wraca do pełnej, bez wyjątków.

## 6. Zasada jednej listy i podpowiedź przy zabiegach (D47, 18.11.2026; teksty od 22.12.2026)

Zleceniodawca doprecyzował (18.11.2026, 00 D47): „jeśli trycholog robi oba zabiegi czyli zabieg/diagnostykę trychologiczną + mezo to robi to z JEDNEJ listy! czyli składka z tej listy”. O składce decyduje lista zabiegów, nie nazwa gabinetu.

| Lista | Rodzaje działalności | Zabiegi w CRM |
|---|---|---|
| nr 1 | `kosmetyczny`, `fryzjerski`, `masaz` | `ZABIEGI_LISTA_1` (`program.ts:116`, 49 pozycji) |
| nr 2 | `kosmetologiczny`, `tatuaz` | `ZABIEGI_LISTA_2` (`program.ts:138`, 63 pozycje) |
| nr 3 | `podologiczny` | brak – tylko odnośnik do dokumentu; 41 pozycji jest w portalu (`docs/koncepcja/snippets/zabiegi-oc-beauty.json`, `pozycje[].lista = lista-3`) i w PDF Załącznika nr 3 |

Pozycja 29 listy nr 2: w CRM i PDF „Metaterapia”, w portalu „Mezoterapia” z przypisem (00, Q4) – do CRM portal przekazuje brzmienie z PDF (`nazwa_pdf`).

Portal pokazuje pod wybranymi zabiegami podpowiedź z czystej funkcji `OcSkladka.podpowiedzList({ zabiegi, rodzaje, zabiegiAnkieta, osoby, ankietaBezPozycji }, T)` (`docs/koncepcja/snippets/oc-skladka.js`; listy w `taryfa-oc-beauty.json` → `regula_kategorii.listy`). Wynik: `stan`, `wariant`, wymagane i brakujące listy, taryfa z zaznaczeń, taryfa po zaznaczeniu rodzaju z właściwej listy i gotowy `tekst`. Aktualne teksty:

- jedna lista, rodzaj z innej listy: „Wybrany zabieg jest na liście nr 2, a zaznaczony rodzaj działalności jest z listy nr 1, więc składka jest z taryfy pełnej „Gabinety kosmetyczne, kosmetologiczne, fryzjerskie i podologiczne”. Jeśli wszystkie Twoje zabiegi są na liście nr 2, zaznacz rodzaj z tej listy (gabinet kosmetologiczny lub salon tatuażu) i odznacz gabinet kosmetyczny – składka będzie z taryfy „Gabinety kosmetologiczne”.”;
- jedna lista, rodzaje z dwóch list: „Wybrany zabieg jest na liście nr 2, a zaznaczone rodzaje działalności są z list nr 1 i 2, więc składka jest z taryfy pełnej „Gabinety kosmetyczne, kosmetologiczne, fryzjerskie i podologiczne”. Jeśli wszystkie Twoje zabiegi są na liście nr 2, odznacz gabinet kosmetyczny – wystarczy gabinet kosmetologiczny, a składka będzie z taryfy „Gabinety kosmetologiczne”.”;
- zabiegi z dwóch list: „Część wybranych zabiegów jest tylko na liście nr 1, a część – tylko na liście nr 2, więc składka jest z taryfy pełnej „Gabinety kosmetyczne, kosmetologiczne, fryzjerskie i podologiczne”.”;
- jedna lista, rodzaj z tej listy: „Wszystkie wybrane zabiegi są na liście nr 2 – zaznaczony rodzaj działalności jest z tej listy, składka z taryfy „Gabinety kosmetologiczne”.”.

**Od 22.12.2026 podpowiedź nie jest już tylko informacją obok ceny.** Wcześniej zabieg nie zmieniał kwoty, a podpowiedź mówiła, co można zaznaczyć. Teraz zabieg z innej listy od razu daje taryfę pełną (p. 7), a podpowiedź wyjaśnia, skąd wyższa kwota i kiedy wystarczy inny rodzaj działalności. Dlatego:

- przed częścią 2 nie pokazuj tych tekstów w CRM – mówiłyby o taryfie pełnej przy kwocie z niższej taryfy;
- razem z częścią 2 wniosek pokazuje przyczynę taryfy pełnej przy kwocie (kryterium 6 w p. 7.6); może użyć funkcji portalu bez zmian.

Podpowiedź nigdy nie zmienia zaznaczeń, a przy zabiegach z ankiety (także przy samym „Wykonuję zabiegi wymagające ankiety…” bez pozycji) i przy więcej niż 8 osobach nie podaje taryfy, tylko kto ustala składkę. Komunikat CRM „Dopisanie zabiegów z innej listy zmienia rodzaj działalności i składkę według taryfy programu — nową składkę widzisz niżej.” (`KrokWniosek.svelte:293`) zostaje bez zmian. Zmienia się tylko następna linia (294): zdanie „Pojedyncze zabiegi dopisujesz tylko z listy ankietowej (pozycja poniżej).” po części 2 jest nieprawdziwe – p. 7.3.

## 7. Część 2: co najmniej jeden zabieg z innej listy → taryfa pełna (D50, 22.12.2026)

### 7.1 Decyzja

Zleceniodawca (dosłownie, 22.12.2026, drugie zdanie odpowiedzi na 00, Q7):

> „tak. jeśli conajmniej jeden zabieg jest z innej listy, składka idzie z kolumny 3!”

Reguła w portalu (zapis wykonawcy):

- zabieg **z innej listy** – zabieg z list nr 1–3, którego żadna lista nie należy do list zaznaczonych rodzajów działalności;
- co najmniej jeden taki zabieg i co najmniej jeden zaznaczony rodzaj → `pelny` (850 / 980 / 1250 zł);
- w pozostałych przypadkach kategoria z rodzajów (p. 1). Zabieg, który jest na obu listach, nie podnosi składki, jeśli jedna z nich należy do zaznaczonego rodzaju;
- **klient nie podał zabiegów → kategoria z samych rodzajów**, jak w części 1;
- zabiegi z ankiety i więcej niż 8 osób → wycena indywidualna, przed tą regułą. Dopłata za 6–8 osób i ochrona prawna liczą się jak dotąd, od stawki z taryfy pełnej.

Interpretacja wykonawcy, nie cytat: rodzaj działalności to deklaracja listy. Gabinet kosmetyczny z zabiegami wyłącznie z listy nr 2 dostaje więc taryfę pełną, a po zaznaczeniu gabinetu kosmetologicznego – taryfę listy nr 2.

Różnica dziś (pierwsza polisa, do 5 osób, 200 000 zł, bez ochrony prawnej):

| Rodzaj działalności i zabieg | CRM `e11c8d2` | Portal |
|---|---|---|
| gabinet kosmetyczny, „Mezoterapia igłowa” (tylko lista nr 2) | 500 zł | 980 zł |
| gabinet kosmetologiczny, „Diagnoza skóry głowy i USG włosa” (tylko lista nr 1) | 790 zł | 980 zł |
| gabinet kosmetyczny, „Manicure” (listy nr 1 i 2) | 500 zł | 500 zł |
| gabinet kosmetologiczny, „Kosmetyczny zabieg trychologiczny” (listy nr 1 i 2) i „Mezoterapia igłowa” (lista nr 2) | 790 zł | 790 zł |

### 7.2 Skąd CRM ma wziąć zabiegi klienta

Dziś nie ma skąd. `Zmiany.nowe_zabiegi` (`program.ts:240`) to pole starszych wniosków: formularze wysyłają `[]` (`stan.svelte.ts:315`, `:352`), a walidacja je zeruje (`program.ts:474-475`, `:545`; test `program.test.ts:71`). `Zmiany.zabiegi_ankieta` to tylko pozycje a–h. `Apk` (`program.ts:169`) ma rodzaje i osoby, bez zabiegów. Nie używaj ponownie `nowe_zabiegi` – stare szkice i zapisane wnioski mają tam inne znaczenie.

Propozycja: nowe pole opcjonalne `zabiegi_list?: string[]` **obok `rodzaje`** – w `Apk` i w `Zmiany`, bo wycena bierze rodzaje raz z APK, raz z wniosku, a zabiegi muszą pochodzić z tego samego miejsca. Brak pola = „nie podano”. Źródła:

1. **Pierwsza polisa** – pytanie o zabiegi z list przy pytaniu o rodzaj działalności: `KrokApk.svelte:285-289`, a przy odmowie APK `KrokWniosekNowy.svelte:197`.
2. **Odnowienie** – sekcja „Zabiegi z innej listy programu” (`KrokWniosek.svelte:257-296`) oraz pytanie o rodzaj przy nowej sumie, gdy klient odmówił APK (`KrokWniosek.svelte:155-168`, blok `{#if s.pytajODaneWyceny}`, pola `wn-rodzaje`). Dziś klient zaznacza w obu miejscach same rodzaje; dodaj wybór zabiegów. Bez niego przy nowej sumie źródłem dla `program.ts:702` jest formularz bez zabiegów i kwota wychodzi z samych rodzajów. W sekcji „Zabiegi z innej listy programu” `zmiana_dzialalnosci` jest `true`, więc wycena idzie istniejącą gałęzią (`program.ts:692`), także gdy klient zostawi dotychczasowy rodzaj.
3. **Lead z portalu** – `zabiegi[]` (p. 7.4).

Wybór ma obejmować listy nr 1, 2 i 3, więc CRM potrzebuje `ZABIEGI_LISTA_3` (41 pozycji, brzmienie z PDF). Kto podaje zabiegi przy odnowieniu bez zmian i przy wniosku założonym ręcznie – pytanie do zespołu CRM (14, C20). Do czasu odpowiedzi obowiązuje reguła „bez zabiegów – z rodzajów”.

### 7.3 Gdzie w kodzie

Za listami zabiegów (po `ZABIEGI_LISTY`, `program.ts:165`, bo stałe muszą już istnieć):

```ts
type NrListy = 1 | 2 | 3;
const LISTA_RODZAJU: Record<RodzajGabinetu, NrListy> = { kosmetyczny: 1, fryzjerski: 1, masaz: 1, kosmetologiczny: 2, tatuaz: 2, podologiczny: 3 };

// Załączniki różnią się wielkością liter („Masaż kobido” / „Masaż Kobido”), stąd klucz jak w ZABIEGI_LISTY.
const kluczZabiegu = (z: string) => z.trim().toLocaleLowerCase('pl');
const LISTY_ZABIEGU = new Map<string, Set<NrListy>>();
const LISTY: [NrListy, readonly string[]][] = [[1, ZABIEGI_LISTA_1], [2, ZABIEGI_LISTA_2], [3, ZABIEGI_LISTA_3]];
for (const [nr, lista] of LISTY)
	for (const z of lista) LISTY_ZABIEGU.set(kluczZabiegu(z), (LISTY_ZABIEGU.get(kluczZabiegu(z)) ?? new Set<NrListy>()).add(nr));
export const czyZabiegZList = (z: unknown): z is string => typeof z === 'string' && LISTY_ZABIEGU.has(kluczZabiegu(z));

// Zabiegi, których żadna lista nie należy do list zaznaczonych rodzajów działalności (decyzja z 22.12.2026, D50).
export function zabiegiZInnejListy(rodzaje: RodzajGabinetu[], zabiegi: readonly string[] = []): string[] {
	const listy = new Set(rodzaje.map((r) => LISTA_RODZAJU[r]));
	return zabiegi.filter((z) => {
		const l = LISTY_ZABIEGU.get(kluczZabiegu(z));
		return !!l && ![...l].some((nr) => listy.has(nr));
	});
}

// Kategoria do wyceny: rodzaje (D45), a przy co najmniej jednym zabiegu z innej listy – taryfa pełna (D50).
export function kategoriaTaryfy(rodzaje: RodzajGabinetu[], zabiegi: readonly string[] = []): Kategoria | null {
	const kategoria = kategoriaZRodzajow(rodzaje);
	return kategoria && zabiegiZInnejListy(rodzaje, zabiegi).length ? 'pelny' : kategoria;
}
```

Sprawdzone 22.12.2026 w portalu: z listami odczytanymi z `e11c8d2` i listą nr 3 z portalu funkcja daje to samo co kalkulator dla każdej nazwy z list nr 1–3 i każdego zestawu rodzajów (9792 porównania, 0 różnic).

| Plik i linia | Jest | Ma być |
|---|---|---|
| `program.ts:576` (`wycenaNowej`) | `kategoriaZRodzajow(rodzaje)` – rodzaje z APK albo z wniosku | `kategoriaTaryfy(rodzaje, zabiegi)`; `zabiegi` z tego samego źródła co `rodzaje` w linii 574 |
| `program.ts:693` (`wycenaWniosku`, zmiana działalności) | `kategoriaZRodzajow(z.rodzaje)` | `kategoriaTaryfy(z.rodzaje, z.zabiegi_list)` |
| `program.ts:702` (`wycenaWniosku`, nowa suma) | `kategoriaZRodzajow(rodzaje)` | `kategoriaTaryfy(rodzaje, zabiegi)`; źródło jak w linii 700 |
| `stan.svelte.ts:230-241` (`rodzajeDoWyceny`, `skladkiSum`) | kwoty przy trzech sumach z samych rodzajów | obok `rodzajeDoWyceny` drugi odczyt `zabiegiDoWyceny` z tą samą kolejnością źródeł; w linii 241 `kategoriaTaryfy(…)`. Kwoty przy sumach zmieniają się od razu po wyborze zabiegu |
| `stan.svelte.ts:303-356` (`zbudujWniosek`) | `nowe_zabiegi: []` | bez zmian, a obok `rodzaje` – `zabiegi_list` |
| `renewalDocs.ts:263` (`wariantySum` – PDF APK, załącznik do e-maila) | `kategoriaZRodzajow(a.rodzaje)` | `kategoriaTaryfy(a.rodzaje, a.zabiegi_list)` |
| `policyImport/wniosek.ts:164-165` | rodzaje: wniosek ze zmianą działalności, potem APK, potem wniosek | ta sama kolejność dla zabiegów i `kategoriaTaryfy(…)`; bez tego poprawny certyfikat z pełnym zakresem dostanie ostrzeżenie „z wniosku wynika „Gabinety kosmetyczne i fryzjerskie”” |
| `program.ts:404-415` (`waliduj_apk`), `:467-480` (`waliduj_wniosek`), `:539-552` (pierwsza polisa) | brak pola | `zabiegi_list`: tylko nazwy z `czyZabiegZList`; nazwa spoza list to **błąd walidacji**, nie ciche pominięcie – pominięcie obniżyłoby składkę |
| `renewalDocs.ts:351-362` (`opisZmian`) i `:386` (APK), `KrokApk.svelte:171` (podsumowanie zapisanej APK na stronie klienta), `KrokPodsumowanie.svelte:46-49`, `CrmRenewalPanel.svelte:398`, `:425` | rodzaje działalności | także zabiegi z list i przyczyna, np. „Taryfa pełna – zabieg z innej listy: Mezoterapia igłowa (lista nr 2)” |

**Treści, które po części 2 byłyby nieprawdziwe.** Oświadczenie i APK to treści dla klienta, więc brzmienie „ma być” to propozycja wykonawcy – przed wdrożeniem potwierdza je zleceniodawca albo ERGO Hestia.

| Plik i linia | Jest | Ma być (propozycja) |
|---|---|---|
| `program.ts:378` (`OSWIADCZENIA_NOWEJ[0]`; `KrokWniosekNowy.svelte:290`, PDF – `renewalDocs.ts:704`) | „…a w gabinecie wykonywane są zabiegi z list programu dla wskazanego rodzaju działalności oraz zabiegi wymagające ankiety wskazane w tym wniosku.” – gabinet kosmetyczny z „Mezoterapią igłową” podpisałby nieprawdę | „…a w gabinecie wykonywane są zabiegi z list programu dla wskazanego rodzaju działalności, zabiegi z innych list programu wskazane w tym wniosku oraz zabiegi wymagające ankiety wskazane w tym wniosku.” |
| `program.ts:217-219` (`LUKI_OCHRONY`; `KrokApk.svelte:324`, PDF APK – `renewalDocs.ts:305`) | ochrona nie obejmuje „zabiegów spoza listy zabiegów programu dla Twojego rodzaju gabinetu; zabiegi z listy wymagającej ankiety są chronione dopiero po akceptacji ubezpieczyciela” – klient płaci taryfę pełną właśnie za taki zabieg | przy taryfie pełnej: „zabiegów spoza list zabiegów programu (nr 1–3); zabiegi z listy wymagającej ankiety są chronione dopiero po akceptacji ubezpieczyciela”; przy pozostałych taryfach i bez podanych zabiegów – dotychczasowe brzmienie. Tekst zależy więc od `kategoriaTaryfy(…)`, nie jest stałą |
| `KrokWniosek.svelte:294` | „Dyplomów i certyfikatów nie dołączasz. Pojedyncze zabiegi dopisujesz tylko z listy ankietowej (pozycja poniżej).” | „Dyplomów i certyfikatów nie dołączasz.” – drugie zdanie usunięte, bo w tej samej sekcji klient wybiera zabiegi z list nr 1–3 (p. 7.2) |

Bez zmian w kodzie: `skladka_nowa` (`src/routes/api/odnowienie/[klucz]/+server.ts:367-374`) bierze kwotę z tych samych funkcji, a podpis klienta (`src/lib/server/podpis.ts`, `trescApk`, `trescWniosku`) obejmuje całe `apk` i `wniosek`, więc nowe pole wchodzi do skrótu. Starych podpisów to nie zmienia, o ile brakującego pola nie dopisujesz do zapisanych wniosków.

**Certyfikat.** Zakres na certyfikacie to nazwa kategorii (`KATEGORIE`, `program.ts:21-25`). Gabinet kosmetyczny z zabiegiem z listy nr 2 potrzebuje certyfikatu z zakresem „Gabinety kosmetyczne, kosmetologiczne, fryzjerskie i podologiczne”, mimo że ma jeden rodzaj działalności. Potwierdzenie ERGO Hestii – p. 4.

### 7.4 Lead z portalu: kategoria `pelny` i rodzaj z jednej listy

Portal wysyła w leadzie OC (14 §4.7) `rodzaje`, `zabiegi[]` (brzmienie z PDF), `kategoria`, `skladka_taryfowa` i `notatka_dla_doradcy`. Przykład – gabinet kosmetyczny, „Mezoterapia igłowa”, do 5 osób, 200 000 zł, bez ochrony prawnej:

```json
{
  "rodzaje": ["kosmetyczny"],
  "zabiegi": ["Mezoterapia igłowa"],
  "kategoria": "pelny",
  "skladka_taryfowa": 980.00,
  "notatka_dla_doradcy": "Taryfa pełna, bo co najmniej jednego zabiegu nie ma na liście dla zaznaczonego rodzaju działalności: Mezoterapia igłowa (lista nr 2). CRM liczy taryfę tylko z rodzajów działalności i pod linkiem pokaże niższą kwotę – zanim wyślesz link, potwierdź klientowi składkę z taryfy pełnej (kwota ze zgłoszenia)."
}
```

Klient zobaczył w portalu 980 zł. CRM z samych rodzajów policzy 500 zł, więc bez tej części pokazałby 500 zł zamiast 980 zł – na stronie klienta oraz w PDF APK i w PDF wniosku (załącznikach do e-maili).

- **Dziś** CRM nie przyjmuje leadów z portalu automatycznie (`POST /api/leady/zgloszenia` obsługuje zgłoszenia z arkusza, a punkt dla portalu to wymaganie 14, P1-1), więc wniosek zakłada pracownik. Taryfy nie ustawia: w CRM nie ma takiego pola, kategoria zawsze wynika z `kategoriaZRodzajow`, a rodzaje zaznacza klient pod linkiem (`utworzNowyWniosek`, `src/lib/server/renewals.ts:390-440`, zapisuje wniosek bez rodzajów). Do wdrożenia części 2 pracownik czyta więc `notatka_dla_doradcy`, zanim wyśle link, i potwierdza klientowi składkę z taryfy pełnej:
  - **przed częścią 1** żadne zaznaczenie rodzajów z list nr 1 i 2 nie da 980 zł, poza połączeniem z salonem fryzjerskim. Gabinet kosmetyczny daje 500 zł, a razem z gabinetem kosmetologicznym – 790 zł, więc klient zobaczy pod linkiem niższą kwotę;
  - **po części 1** klient zaznacza obok swojego rodzaju także rodzaj z listy tego zabiegu (tu gabinet kosmetologiczny) i widzi 980 zł. Który rodzaj zaznaczyć, mówi mu doradca; przy odnowieniu opisuje to też sekcja „Zabiegi z innej listy programu” (`KrokWniosek.svelte:263`).
- **Punkt przyjęcia leada (P1-1)** zapisuje `zabiegi[]` do `zabiegi_list` i zachowuje `kategoria` oraz `skladka_taryfowa` z portalu. Kategorii `pelny` przy jednym rodzaju nie odrzuca i nie „poprawia”.
- **Porównanie:** jeśli `kategoriaTaryfy(rodzaje, zabiegi)` daje inną kategorię niż lead, panel pokazuje doradcy obie kwoty i przyczynę, a link do klienta czeka na decyzję doradcy. Nazwa zabiegu spoza list to też powód do ostrzeżenia.

### 7.5 Kolejność

1. Część 1 (p. 1–5).
2. `ZABIEGI_LISTA_3`, `kategoriaTaryfy()` i użycia z tabeli w p. 7.3 – bez zabiegów wynik jest taki sam jak po części 1, więc można to wdrożyć przed zmianą formularzy.
3. Pole `zabiegi_list` w formularzach, walidacji, dokumentach i panelu; decyzja, od kiedy reguła obowiązuje (p. 4).
4. Lead z portalu – razem z P1-1.

### 7.6 Kryteria odbioru części 2

1. Testy `kategoriaTaryfy`: `['kosmetyczny']` + „Mezoterapia igłowa” → `pelny`; `['kosmetologiczny']` + „Diagnoza skóry głowy i USG włosa” → `pelny`; `['kosmetyczny']` + „Manicure” → `kosmetyczny_fryzjerski`; `['kosmetologiczny']` + „Kosmetyczny zabieg trychologiczny”, „Mezoterapia igłowa” → `kosmetologiczny`; `['kosmetyczny']` + „Ozonoterapia” (lista nr 3) → `pelny`; `['podologiczny']` + „Pedicure kosmetyczny” → `pelny`; bez zabiegów – wynik jak `kategoriaZRodzajow` dla wszystkich 63 kombinacji; bez rodzajów → `null`.
2. `wycenaNowej()`, gabinet kosmetyczny + „Mezoterapia igłowa”, do 5 osób: 850 / 980 / 1250 zł przy 100 000 / 200 000 / 300 000 zł; 6–8 osób i ochrona prawna przy 200 000 zł → 1317 zł; dodatkowo zabieg z ankiety albo więcej niż 8 osób → wycena indywidualna, bez kwoty.
3. `wycenaWniosku()`, odnowienie: „Zabiegi z innej listy programu”, dotychczasowy rodzaj `kosmetyczny`, zabieg „Mezoterapia igłowa”, obecna suma 200 000 zł → 980 zł. To samo bez podanych zabiegów → 500 zł.
4. Kwoty przy sumach we wniosku i w PDF APK dołączonym do e-maila są takie jak w p. 2. Po usunięciu zabiegu wracają do 400 / 500 / 650 zł.
5. Import: certyfikat z zakresem „Gabinety kosmetyczne, kosmetologiczne, fryzjerskie i podologiczne” do wniosku z p. 2 → „zgodne”; certyfikat z zakresem „Gabinety kosmetyczne i fryzjerskie” → różnica.
6. Klient widzi przy kwocie, dlaczego taryfa jest pełna i który zabieg ją podniósł.
7. Lead z p. 7.4 daje we wniosku 980 zł. Lead z nieznaną nazwą zabiegu i `kategoria: "pelny"` → ostrzeżenie dla doradcy, nie 500 zł.
8. Nazwa zabiegu spoza list wysłana do walidacji → błąd z nazwą zabiegu.
9. Odnowienie, odmowa APK, nowa suma 200 000 zł, gabinet kosmetyczny i „Mezoterapia igłowa” podane w pytaniu przy nowej sumie, do 5 osób → 980 zł. To samo bez podanych zabiegów → 500 zł.
10. Klient z zabiegiem z innej listy nie dostaje oświadczenia ani luki ochrony sprzecznych z taryfą pełną: na stronie, w PDF APK i w PDF wniosku stoją brzmienia z drugiej tabeli w p. 7.3, a przy wyborze zabiegów nie ma zdania o samej liście ankietowej.
11. Po wdrożeniu daj znać portalowi: usuwamy `odstepstwo_D50` z `kalkulator-przypadki.json` i wyjątek D50 z `check_zgodnosc_crm.py`, a z `notatka_dla_doradcy` znika zdanie „CRM liczy taryfę tylko z rodzajów działalności i pod linkiem pokaże niższą kwotę – zanim wyślesz link, potwierdź klientowi składkę z taryfy pełnej (kwota ze zgłoszenia).”.
