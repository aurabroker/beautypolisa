# Zmiana dla CRM: kogo liczymy w pytaniu o osoby (Q10) i ankieta ERGO Hestii przy więcej niż 8 osobach (Q11)

| | |
|---|---|
| Dla | zespołu CRM Aura Expert (repozytorium `crmaura`) |
| Data | 22.12.2026 |
| Źródło decyzji | zleceniodawca, 22.12.2026; rejestr decyzji portalu: `docs/koncepcja/00-koncepcja-portalu-beautypolisa.md`, Q10, Q11 i D51; wymaganie 14 P1-17 |
| Stan kodu CRM, do którego odnosi się ten opis | `crmaura` @ `e11c8d2` (v1.104.0, 2.12.2026) – numery linii z tego commita; przeszukane całe `src/` |
| Stan portalu | od 22.12.2026 kalkulator, strony, FAQ, słownik, Strefa Klienta i lead mówią: liczą się osoby wykonujące zabiegi, a przy więcej niż 8 takich osobach składkę ustala ERGO Hestia na podstawie ankiety |
| Zależność | **warunek uruchomienia portalu** (część Q11, p. 4): portal obiecuje ankietę w osobistym linku, a CRM przy więcej niż 8 osobach bez zabiegów a–h jej nie otwiera. Część Q10 (p. 3) można wdrożyć od razu. Niezależne od D45, D50 i Q7; z Q6 łączy się w p. 5, a w p. 4.2 i 4.4 zmienia brzmienia, które brief Q6 kazał zostawić (tam są odsyłacze) |

Plik możesz w całości wkleić jako zadanie do sesji pracującej na repozytorium `crmaura`.

## 1. Decyzje

**Q10.** Pytanie do zleceniodawcy: kogo liczymy w pytaniu „Ile osób wykonuje zabiegi w gabinecie (łącznie z Tobą)?”. Odpowiedź (dosłownie, cała):

> „liczymy tylko osoby zabiegowe a nie recepcję czy sprzątające”

**Q11.** Pytanie do zleceniodawcy: czy przy więcej niż 8 osobach potrzebna jest ankieta. Odpowiedź (dosłownie, cała):

> „tak, wycena indywidualna w naszym programie to zawsze ankieta”

Wnioski:

1. Liczbę osób tworzą wyłącznie osoby wykonujące zabiegi, łącznie z klientem – bez recepcji i osób sprzątających.
2. Każda wycena indywidualna w programie OC odbywa się na podstawie ankiety ERGO Hestii – przy zabiegach a–h i przy więcej niż 8 osobach, także gdy gabinet nie wykonuje żadnego z zabiegów a–h.

**Zmiany opisane niżej to wniosek wykonawcy z tych odpowiedzi, nie cytat zleceniodawcy.** Kwoty, progi (do 5, 6–8, więcej niż 8 osób) i dopłata 25% zostają bez zmian. Pytania, których odpowiedzi nie rozstrzygają, są w p. 8.

## 2. Co jest dziś w CRM

| Sytuacja | Dziś | Powinno być |
|---|---|---|
| Pierwsza polisa, zabiegi a–h | krok „Osoby i dokumenty”, krok „Ankieta Ergo Hestii”, wycena indywidualna | bez zmian |
| Pierwsza polisa, więcej niż 8 osób bez a–h | wycena indywidualna, **bez kroku ankiety**; wniosek idzie bez ankiety | wycena indywidualna z krokiem ankiety |
| Odnowienie ze zmianą sumy albo działalności, więcej niż 8 osób bez a–h | jw. | jw. |
| Odnowienie z samą ochroną prawną, adresem albo „Innymi zmianami”, więcej niż 8 osób | CRM nie sprawdza liczby osób: zostaje obecna składka albo obecna składka + 92 zł, bez ankiety | wycena indywidualna z krokiem ankiety (p. 5) |
| Odnowienie bez zmian, więcej niż 8 osób | obecna składka, bez ankiety | jw. |

Skutek: klient, który wybrał w kalkulatorze portalu „więcej niż 8 osób”, czyta, że w osobistym linku wypełni ankietę, a w linku jej nie znajdzie. Lead z portalu ostrzega o tym doradcę (`notatka_dla_doradcy`, p. 7).

## 3. Q10 – dopisek pod pytaniem i brzmienie powodu

**Dopisek** „Nie licz recepcji ani osób sprzątających.” pod pytaniem o osoby – to samo zdanie co w kalkulatorze portalu. Samo pytanie zostaje bez zmian. Tekst dodaj w jednym miejscu, np. obok `APK_PYTANIA` (`src/lib/renewals/program.ts:191`):

```ts
// Q10 (22.12.2026): liczą się tylko osoby wykonujące zabiegi. To samo zdanie jest w kalkulatorze portalu.
export const OSOBY_PODPOWIEDZ = 'Nie licz recepcji ani osób sprzątających.';
```

| Miejsce | Plik:linia | Co zrobić |
|---|---|---|
| APK | `src/lib/components/renewal/KrokApk.svelte:296` (szablon pytania: `:221-233`) | dopisek pod legendą; szablon `radia` potrzebuje opcjonalnego parametru z podpowiedzią |
| Odnowienie: nowa suma, gdy klient odmówił APK | `KrokWniosek.svelte:170` | dopisek pod legendą |
| Odnowienie: zabiegi z innej listy, gdy klient odmówił APK | `KrokWniosek.svelte:281` | dopisek pod legendą |
| Pierwsza polisa, gdy klient odmówił APK | `KrokWniosekNowy.svelte:204` | dopisek pod legendą |

W trzech ostatnich miejscach treść pytania jest wpisana drugi raz zamiast `APK_PYTANIA.osoby` – przy okazji użyj stałej. Dopisek powiąż z grupą (`aria-describedby` na `fieldset`), żeby czytnik ekranu odczytał go razem z pytaniem.

**Powód wyceny indywidualnej** (`program.ts:73`): „gabinet zatrudnia więcej niż 8 osób” → **„zabiegi wykonuje więcej niż 8 osób”**. „Zatrudnia” obejmuje też recepcję, więc przeczy odpowiedzi Q10. Tekst widzi klient (`WycenaInfo.svelte:28`).

Miejsca, które już mówią o osobach wykonujących zabiegi i zostają: `program.ts:417`, `:493`, `:498`, `:557`, `renewalDocs.ts:273`, `:317`, `:480`, `KrokPodsumowanie.svelte:50`.

**Nie zmieniać:** „Liczba zatrudnionych osób” w ankiecie (`KrokAnkieta.svelte:98`, `program.ts:618`, `renewalDocs.ts:1034`, `CrmRenewalPanel.svelte:445`) i klauzuli „Liczba zatrudnionych od 6 do 8” na certyfikacie (`src/lib/policyImport/wniosek.ts:150-156`, szablon `ergo-oc-zawodowe.ts:134`). To brzmienie ubezpieczyciela. Czy „zatrudnieni” oznacza tam to samo, co „osoby wykonujące zabiegi” – pytanie do ERGO Hestii (p. 8 a).

## 4. Q11 – krok ankiety także przy więcej niż 8 osobach

### 4.1 Jedna reguła dla strony i serwera

Dziś o ankiecie decyduje tylko lista zabiegów – osobno na stronie i na serwerze. Propozycja: jedna funkcja w `src/lib/renewals/program.ts`, używana w obu miejscach:

```ts
// Dlaczego wniosek wymaga ankiety ERGO Hestii (null = nie wymaga). Q11 (22.12.2026): każda wycena indywidualna to ankieta.
// Zabiegi a–h mają pierwszeństwo w tekstach, tak jak w wycenaNowej i wycenaWniosku.
export type PowodAnkiety = 'zabiegi' | 'osoby';
export function powodAnkiety(w: Pick<Wniosek, 'decyzja' | 'zmiany'> | null, apk: Pick<Apk, 'osoby'> | null): PowodAnkiety | null {
	if (!w || w.decyzja === 'nie') return null;
	if (w.zmiany?.zabiegi_ankieta.length) return 'zabiegi';
	return (apk?.osoby || w.zmiany?.osoby) === '9+' ? 'osoby' : null;
}
```

Liczba osób jest brana tak jak w wycenie: z APK, a gdy klient odmówił APK – z wniosku. Dzięki temu działa przy pierwszej polisie, przy nowej sumie i przy zmianie działalności. „Brak danych do wyceny” nie jest powodem ankiety – to brak odpowiedzi, nie ocena ryzyka.

### 4.2 Strona klienta

| Plik:linia | Dziś | Ma być |
|---|---|---|
| `stan.svelte.ts:261` (`potrzebnaAnkieta`) | tylko przy zaznaczonych zabiegach a–h i tylko przy „ze zmianami” albo pierwszej polisie (`zZakresem`, `:253`) | `powodAnkiety(…) !== null`; przy odnowieniu także „bez zmian” (p. 5) |
| `stan.svelte.ts:263` (`zabiegiAnkiety`), `:266-267` (`zabiegiZgloszone`, `potrzebneDokumenty`) | zabiegi a–h z wniosku | bez zmian: przy samym „więcej niż 8 osób” lista jest pusta, a krok „Osoby i dokumenty” się nie włącza (do potwierdzenia, p. 8 c) |
| `stan.svelte.ts:274-280` (`kroki`) | ankieta po „Osobach i dokumentach” | bez zmian – kolejność wynika z `potrzebnaAnkieta` |
| `stan.svelte.ts:384` | „Zaznacz zabiegi wymagające ankiety (albo odznacz tę pozycję).”, gdy pozycja jest zaznaczona, a lista pusta | bez zmian, ale komunikat nie może się pojawić przy samym „więcej niż 8 osób”: pozycji „Zabiegi wymagające ankiety” nie zaznaczaj za klienta |
| `stan.svelte.ts:439-448` (`synchronizujOsobyAnkiety`), `:147` i `:592` (`pustaAnkieta`, szkic), `KrokAnkieta.svelte:196-223` | osoby w ankiecie pochodzą tylko z kroku „Osoby i dokumenty”. Bez a–h ankieta ma jedną pustą osobę (`pustaOsoba()`): pokazuje „Osoba 1” z polami kwalifikacji i doświadczenia, ale imię i nazwisko to zwykły tekst (`:200`), a nie pole, i nie ma przycisku dodania osoby. `waliduj_ankiete` (`program.ts:624`) wymaga imienia i nazwiska, więc **klient nie przejdzie dalej**. Gdy klient miał zaznaczone a–h i je odznaczył, `synchronizujOsobyAnkiety` kończy się bez zmian (`:444`) i w ankiecie zostają osoby z zabiegów a–h | gdy nie ma kroku „Osoby i dokumenty”, ankieta ma pole imienia i nazwiska oraz dodawanie i usuwanie osób – albo sekcja 3 znika razem z wymaganiem w `waliduj_ankiete`; które z dwojga, rozstrzyga p. 8 c. Po odznaczeniu a–h osoby przeniesione z „Osób i dokumentów” znikają z ankiety (przypadek 14) |
| `KrokAnkieta.svelte:66-67` | „Wybrane zabiegi wymagają oceny ryzyka przez ubezpieczyciela. …” | przy powodzie „osoby”: „Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia na podstawie ankiety. …” |
| `KrokAnkieta.svelte:149-153` | „Zabiegi wykonywane w gabinecie (zaznaczone we wniosku):” i lista | przy pustej liście nie zostawiaj pustego wyliczenia – treść po odpowiedzi na p. 8 b |
| `KrokAnkieta.svelte:171`, `:175`, `:194-223` | pytania o wybrane zabiegi („jak długo…”, zgoda klientów) i sekcja 3 „Osoby wykonujące te zabiegi” | po odpowiedziach na p. 8 b i c |
| `KrokAnkieta.svelte:225` | „Osoby, ich dyplomy i certyfikaty zmienisz w kroku „Osoby i dokumenty”.” | ukryć, gdy tego kroku nie ma |
| `KrokWniosek.svelte:146-150`, `KrokWniosekNowy.svelte:184-188` (zdanie pod kafelkami sum) | przy a–h „Przy zabiegach wymagających ankiety składkę ustala indywidualnie ubezpieczyciel.”, w pozostałych przypadkach „Składki orientacyjne według taryfy programu…” – także przy więcej niż 8 osobach, gdy każdy kafelek mówi „składka do wyceny” | trzeci przypadek, gdy powodem jest liczba osób: „Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia na podstawie ankiety.” (to samo zdanie stoi pod sumami w kalkulatorze portalu); zdanie przy a–h bez zmian |
| `KrokWniosekNowy.svelte:245` (opis pozycji „Wykonuję zabiegi wymagające ankiety Ergo Hestii”) | „… Zabiegi z list programu są objęte ochroną bez ankiety.” | przy więcej niż 8 osobach nieprawda; ukryć to zdanie przy `9+` albo uzupełnić na stałe: „Zabiegi z list programu nie wymagają ankiety, gdy zabiegi wykonuje do 8 osób.” |
| `KrokWniosek.svelte:374`, `KrokWniosekNowy.svelte:318` | przycisk: „Dalej: osoby i dokumenty” albo „Dalej: podsumowanie” | trzeci przypadek: „Dalej: ankieta”, gdy ankieta jest potrzebna, a „Osoby i dokumenty” nie |
| `KrokKwalifikacje.svelte:186`, `KrokPodsumowanie.svelte:64`, `:102-110`, `:205` | zależą od `potrzebnaAnkieta` | bez zmian – zadziałają po zmianie reguły; sprawdź przypadek bez kroku „Osoby i dokumenty” |
| `KrokPodsumowanie.svelte:50` | „Osoby wykonujące zabiegi: …” tylko, gdy liczba jest we wniosku (odmowa APK) | bez zmian |
| `+page.svelte:299` (`src/routes/odnowienie/[klucz]/`) | krok ankiety istnieje, „Wstecz” liczy się z listy kroków | bez zmian; sprawdź, że bez „Osób i dokumentów” prowadzi do „Wniosku” |
| `+page.svelte:67` | komentarz: ankieta „tylko przy nowych zabiegach” | uzupełnić o liczbę osób |
| `+page.svelte:198`, `:275` | „Jeśli wykonujesz [zgłosisz] zabiegi wymagające oceny ubezpieczyciela (…), dojdzie krótka ankieta Ergo Hestii z dokumentami kwalifikacji i podpisem.” | dopisać drugi przypadek, np. „…albo gdy zabiegi wykonuje więcej niż 8 osób” |
| `+page.svelte:326`, `:353` | „Składka zostanie wyceniona indywidualnie — doradca skontaktuje się z Tobą.” | propozycja: „Składkę ustali ERGO Hestia na podstawie ankiety — doradca skontaktuje się z Tobą.” |
| `WycenaInfo.svelte:29` | „Doradca przygotuje wycenę i skontaktuje się z Tobą.” | wycenia ERGO Hestia, nie doradca; propozycja: „Składkę ustali ERGO Hestia na podstawie ankiety. Doradca skontaktuje się z Tobą.” Przy powodzie „brak danych do wyceny” – jak dziś |

### 4.3 Serwer

| Plik:linia | Dziś | Ma być |
|---|---|---|
| `src/routes/api/odnowienie/[klucz]/+server.ts:339` | ankieta wymagana i zapisywana tylko przy `zabiegi_ankieta.length`; przy 9+ bez a–h ankieta wysłana ze strony byłaby **pominięta bez komunikatu** (`ankieta = null`) | `powodAnkiety(wniosek, apk) !== null` |
| `+server.ts:331-334` (`brakiDokumentow`) | dyplomy i certyfikaty tylko przy zabiegach a–h | bez zmian do odpowiedzi na p. 8 c |
| `program.ts:594-629` (`waliduj_ankiete`) | wymaga `jak_dlugo`, `zgoda_klientow` i co najmniej jednej osoby z kwalifikacjami i doświadczeniem | przy powodzie „osoby” wymagania dla sekcji 2 i 3 według odpowiedzi na p. 8 b i c; sekcja 1 (dane, NIP, szkodowość) i oświadczenie – zawsze |
| `program.ts:573`, `:690` | powód „zabiegi wymagające ankiety podlegają ocenie ubezpieczyciela” | bez zmian – przy a–h razem z 9+ ten powód ma pierwszeństwo, tak jak w portalu |
| `src/lib/server/podpis.ts:130-145` | skrót podpisu ankiety obejmuje listę zabiegów | bez zmian; pusta lista to poprawna wartość |

### 4.4 PDF, e-maile i widok doradcy

| Plik:linia | Dziś | Ma być |
|---|---|---|
| `renewalDocs.ts:272-273` (PDF APK, `wariantySum`) | „Składkę ustala indywidualnie STU Ergo Hestia SA (więcej niż 8 osób wykonujących zabiegi).” | „Składkę ustala indywidualnie STU Ergo Hestia SA na podstawie ankiety (więcej niż 8 osób wykonujących zabiegi).” |
| `renewalDocs.ts:317` (PDF APK, „Zgodność z potrzebami”) | „Więcej niż 8 osób wykonujących zabiegi — warunki ustala indywidualnie …” | dopisać „na podstawie ankiety” |
| `renewalDocs.ts:356` (`opisZmian`) | „Zabiegi wymagające ankiety: …” tylko przy a–h | przy powodzie „osoby” osobny wiersz, np. „Ankieta ERGO Hestia: więcej niż 8 osób wykonujących zabiegi” |
| `renewalDocs.ts:480` (`sygnalyApk`) | „APK: więcej niż 8 osób wykonujących zabiegi — poza taryfą programu” | dopisać „potrzebna ankieta ERGO Hestia” |
| `renewalDocs.ts:416-426` (`akapitAnkiety`) | „Zabiegi, które wskazano, wymagają ankiety ERGO Hestia.” i „Bez podpisanej ankiety ubezpieczyciel nie obejmie tych zabiegów ochroną.” | przy powodzie „osoby” oba zdania są nieprawdziwe – osobny wariant, np. „Zabiegi wykonuje więcej niż 8 osób, dlatego składkę ustala ERGO Hestia na podstawie ankiety.”; skutek braku podpisu – po odpowiedzi na p. 8 e |
| `renewalDocs.ts:439`, `:446` (`mailPotwierdzenie`: pierwsza polisa, odnowienie ze zmianami) | akapit o ankiecie dochodzi, gdy `r.ankieta` | bez zmian |
| `renewalDocs.ts:442-443` (`mailPotwierdzenie`: odnowienie bez zmian) | tylko „przyjęliśmy wniosek o odnowienie ubezpieczenia OC bez zmian … Przygotujemy odnowienie certyfikatu na okres …” – **bez akapitu o ankiecie**, choć przy `9+` (p. 5) ankieta będzie, a PDF ankiety pójdzie w załączniku | ten sam warunek co w `:439` i `:446` (`if (ankieta) …`, wariant „osoby”), a zdanie o certyfikacie bez zapowiedzi, że powstanie od razu, np. „przyjęliśmy wniosek o odnowienie ubezpieczenia OC bez zmian zakresu dla {nazwa}. Zabiegi wykonuje więcej niż 8 osób, dlatego składkę na okres {od}–{do} ustala ERGO Hestia na podstawie ankiety – doradca skontaktuje się z Tobą.” |
| `renewalDocs.ts:380` (`opisSkladki`) | „do indywidualnej wyceny przez doradcę” – PDF wniosku (`:671`, `:683`), e-mail do biura (`:530`), notatka w leadzie (`renewalFlow.ts:427`), zadanie dla doradcy (`renewalFlow.ts:473`) | gdy `powodAnkiety(r.wniosek, r.apk) !== null` (a–h albo więcej niż 8 osób): „do indywidualnej wyceny przez ERGO Hestię na podstawie ankiety”; przy powodzie „brak danych do wyceny” – jak dziś. Funkcja potrzebuje `wniosek` i `apk` w typie parametru; ten sam fragment zmienia brief Q6, p. 4.3 |
| `renewalDocs.ts:1014-1018`, `:1052-1066`, `:1085-1087`, `:1100-1130` (`pdfAnkieta`) | tytuł formularza mówi o zabiegach „o których mowa w p. 2”; w p. 2 zaznaczone są pozycje a–h, w p. 3 – osoby | układ i treść to formularz ERGO Hestii – nie zmieniać; co znaczy w nim brak zaznaczonej pozycji, rozstrzyga p. 8 b |
| `src/lib/server/renewalFlow.ts:319-320`, `:478` | PDF ankiety i wiersz w zadaniu, gdy `r.ankieta` | bez zmian; komentarz uzupełnić |
| `CrmRenewalPanel.svelte:396`, `:789` | nagłówek „Ankieta Ergo Hestii (zabiegi wymagające oceny ryzyka)” | nagłówek bez dopisku w nawiasie albo zależny od powodu |
| `src/lib/policyImport/wniosek.ts:157` | „powyżej 8 osób (składka indywidualna)” trafia do „zgodne” | propozycja: gdy wniosek z 9+ nie ma ankiety – ostrzeżenie dla doradcy |
| `src/lib/policyImport/wniosek.ts:135` (porównanie składki) | `w.skladka_nowa ?? (nowa ? null : w.skladka)` – przy odnowieniu pusta `skladka_nowa` oznacza „składka dotychczasowa” | przy wycenie indywidualnej (`powodAnkiety(…) !== null`) nie porównywać składki: dotychczasowa kwota dałaby fałszywą niezgodność z polisą po ocenie ankiety albo fałszywe „zgodna” |

Wnioski złożone przed wdrożeniem zostają bez ankiety. Czy doradca ma ją od takich klientów dozbierać – p. 8 f.

## 5. Odnowienia – wniosek dla p. 7 d briefu Q6

Brief `2026-12-21-Q6-slowa-przy-skladce.md`, p. 3 i 7 d, opisuje lukę: przy odnowieniu bez nowej sumy i bez nowej działalności `wycenaWniosku` (`program.ts:681-710`) nie sprawdza liczby osób, więc przy APK „9+” CRM pokazuje obecną składkę albo obecną składkę + 92 zł, a przy odnowieniu bez zmian serwer zapisuje obecną składkę (`+server.ts:370-374`).

Wniosek wykonawcy z odpowiedzi na Q11 (nie cytat – o odnowienia zleceniodawca nie był pytany): **więcej niż 8 osób przy odnowieniu to też ankieta i wycena indywidualna**. Dlatego:

1. `wycenaWniosku` przy decyzji „ze zmianami” i `9+` (z APK albo z wniosku) zwraca wycenę indywidualną z powodem „zabiegi wykonuje więcej niż 8 osób” – także przy samej ochronie prawnej, adresie i „Innych zmianach”;
2. przy decyzji „bez zmian” i APK `9+` `wycenaWniosku` też zwraca wycenę indywidualną z tym samym powodem – dziś „bez zmian” nie przechodzi przez wycenę (`program.ts:688` zwraca `null`). To najprostsza reguła: jedna zmiana w `program.ts` daje naraz pustą `skladka_nowa` (`+server.ts:370-374`), `wycena_indywidualna: true` w odpowiedzi (`+server.ts:423`) i „do wyceny” w panelu doradcy (`CrmRenewalPanel.svelte:418`). Samo opróżnienie `skladka_nowa` nie wystarczy: panel pokazałby obecną składkę z dopiskiem „bez zmian” (`:419`). Krok ankiety włącza się wtedy z tej samej reguły `powodAnkiety` (p. 4.1);
3. żadne miejsce nie pokazuje wtedy obecnej składki jako składki na nowy okres ani nie każe wystawić certyfikatu bez wyceny – lista niżej;
4. gdy klient odmówił APK i nie zmienia sumy ani działalności, CRM nie zna liczby osób – p. 8 d.

Miejsca, których zmiana `wycenaWniosku` nie załatwi, bo zależą od samej decyzji „bez zmian”:

| Plik:linia | Dziś przy „bez zmian” | Ma być przy APK `9+` |
|---|---|---|
| `KrokWniosek.svelte:36` (opis wyboru „TAK — odnawiam bez zmian”) | „Ten sam zakres i suma gwarancyjna, składka X zł rocznie.” | bez kwoty, np. „Ten sam zakres i suma gwarancyjna. Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia na podstawie ankiety.” |
| `KrokPodsumowanie.svelte:181` | wiersz „Składka” tylko przy „ze zmianami” i pierwszej polisie | także przy „bez zmian”, gdy `s.wycena?.rodzaj === 'indywidualna'` |
| `+page.svelte:350-363` (po wysłaniu) | zdanie o wycenie indywidualnej tylko przy „ze zmianami”; przy „bez zmian” nic albo – przy polisie 436… – obecna składka (`:360-363`) | najpierw warunek `s.wynik?.wycena_indywidualna`, niezależnie od decyzji; gałąź `:360` tylko bez wyceny indywidualnej |
| `renewalFlow.ts:463` (tytuł zadania) | „Odnowienie bez zmian: wystaw certyfikat — {klient}” | np. „Odnowienie, więcej niż 8 osób: przekaż ankietę do ERGO Hestii i ustal składkę — {klient}” |
| `renewalDocs.ts:348` (`opisZmian`), `CrmRenewalPanel.svelte:378` (`zmiany`) | przy „bez zmian” pusta lista – wiersza o ankiecie (p. 4.4) nie będzie w PDF wniosku, w e-mailu do biura, w zadaniu ani w panelu | wiersz „Ankieta ERGO Hestia: więcej niż 8 osób wykonujących zabiegi” także przy „bez zmian” |
| `renewalDocs.ts:442-443` (e-mail do klienta) | zapowiedź certyfikatu, bez ankiety | p. 4.4 |
| `policyImport/wniosek.ts:135` | porównanie z dotychczasową składką | p. 4.4 |

Pozostała część p. 7 d (inna liczba osób niż dotąd, ale do 8; inne rodzaje działalności) nie wynika z Q11 i nadal czeka na odpowiedź.

## 6. Przypadki testowe

| # | Dane | Oczekiwany wynik |
|---|---|---|
| 1 | Pierwsza polisa, APK: gabinet kosmetyczny, `9+`, suma 200 000 zł, bez a–h | wycena indywidualna, powód „zabiegi wykonuje więcej niż 8 osób”; kroki: APK, Wniosek, Ankieta, Podsumowanie; bez „Osób i dokumentów” |
| 2 | Jak 1, pozycja „Wykonuję zabiegi wymagające ankiety Ergo Hestii” niezaznaczona | przejście z „Wniosku” do „Ankiety” bez komunikatu „Zaznacz zabiegi wymagające ankiety” |
| 3 | Jak 1, wysłane bez ankiety (żądanie z pominięciem strony) | odpowiedź 400 „Uzupełnij ankietę Ergo Hestii.” |
| 4 | Jak 1, z ankietą i podpisem | ankieta zapisana, `podpis_ankiety_at` ustawione, PDF ankiety w e-mailu; w e-mailu nie ma zdania „Zabiegi, które wskazano, wymagają ankiety” |
| 5 | Jak 1 i dodatkowo toksyna botulinowa | powód z zabiegami a–h, kroki „Osoby i dokumenty” i „Ankieta” – jak dziś |
| 6 | Pierwsza polisa, odmowa APK, `9+` wybrane we wniosku | jak 1 |
| 7 | Pierwsza polisa, `6-8`, bez a–h | kwota z dopłatą 25%, bez ankiety – bez zmian |
| 8 | Odnowienie, zmiana działalności, odmowa APK, `9+` | wycena indywidualna i ankieta |
| 9 | Odnowienie, APK `9+`, tylko ochrona prawna, obecna składka 500 zł | wycena indywidualna i ankieta; bez „592,00 zł” na stronie, w PDF i w e-mailach; w panelu doradcy (`CrmRenewalPanel`) „do wyceny” z powodem „zabiegi wykonuje więcej niż 8 osób”; import polisy z inną składką bez „Niezgodność z wnioskiem … składka” |
| 10 | Odnowienie bez zmian, APK `9+`, obecna składka 500 zł | ankieta, `skladka_nowa` pusta, `wycena_indywidualna: true`; przy wyborze, w podsumowaniu i po wysłaniu bez „500,00 zł” jako składki na nowy okres; e-mail do klienta z akapitem o ankiecie (wariant „osoby”) i bez zapowiedzi certyfikatu przed wyceną; panel doradcy: „do wyceny” z powodem, nie „500,00 zł, bez zmian”; tytuł zadania bez „wystaw certyfikat”; import polisy z inną składką bez „Niezgodność z wnioskiem … składka” |
| 11 | Rezygnacja z odnowienia, APK `9+` | bez ankiety |
| 12 | Klient wraca do APK i zmienia `9+` na `6-8` | krok ankiety znika, kwota wraca; ankieta nie jest wysyłana |
| 13 | APK, wniosek i zmiana działalności: pytanie o osoby | pod pytaniem dopisek „Nie licz recepcji ani osób sprzątających.”, powiązany z grupą |
| 14 | Pierwsza polisa, APK `9+`, zaznaczona toksyna botulinowa, w „Osobach i dokumentach” wpisana osoba; klient wraca do „Wniosku” i odznacza pozycję a–h | krok „Osoby i dokumenty” znika, „Ankieta” zostaje z powodem „osoby”; w ankiecie nie ma osoby przeniesionej z zabiegów a–h, a klient może wypełnić ją do końca (według odpowiedzi na p. 8 c) – żaden krok nie zatrzymuje się na polu, którego nie widać |
| 15 | Pierwsza polisa, APK `9+`, krok „Wniosek” | pod kafelkami sum: „Gdy zabiegi wykonuje więcej niż 8 osób, składkę ustala ERGO Hestia na podstawie ankiety.”, bez „Składki orientacyjne według taryfy programu”; na ekranie nie ma zdania „Zabiegi z list programu są objęte ochroną bez ankiety.” |

Na `e11c8d2` żaden test nie sprawdza `9+` (`program.test.ts`, `policyImport/wniosek.test.ts`) – przypadki 1, 5, 7–11 dopisz jako testy jednostkowe `powodAnkiety`, `wycenaNowej` i `wycenaWniosku`, a 9 i 10 także jako testy `mailPotwierdzenie`, `opisSkladki` i `porownajZWnioskiem`.

## 7. Kryteria odbioru i co zmieni się w portalu

1. `grep -rn "gabinet zatrudnia" src` nic nie zwraca.
2. Dopisek jest przy każdym z czterech pytań o osoby (p. 3) i pochodzi z jednej stałej.
3. Przypadki 1–15 z p. 6 przechodzą na stronie i na serwerze; strona i serwer używają tej samej reguły.
4. Nie da się złożyć wniosku z więcej niż 8 osobami bez ankiety (poza rezygnacją).
5. Teksty dla klienta przy samym powodzie „osoby” nie mówią o „wybranych zabiegach” ani o „zabiegach, które wskazano”. Dawne „Doradca przygotuje wycenę” i „do indywidualnej wyceny przez doradcę” nie zostają przy a–h ani przy więcej niż 8 osobach w żadnym tekście – dla klienta, biura i doradcy.
6. Po wdrożeniu dajesz znać portalowi (commit lub wersja). Portal wtedy:
   - usuwa odstępstwo Q10 w `narzedzia/makiety/check_zgodnosc_crm.py` (kontrola stanie się czerwona sama, gdy CRM zmieni powód albo dopisze zdanie, i powie, co usunąć);
   - usuwa z leadu drugie zdanie notatki: „CRM przy tej odpowiedzi nie otwiera ankiety, gdy klient nie zaznaczy zabiegów a–h – zanim wyślesz link, ustal, jak klient wypełni ankietę.” (`snippets/lead-schema.ts`);
   - odnotowuje spełnienie warunku uruchomienia w 00 (Q11, D51) i w 14 (P1-17).

Do czasu wdrożenia doradca przed wysłaniem linku ustala z klientem, jak wypełni ankietę.

## 8. Otwarte pytania – odpowiada zleceniodawca albo ERGO Hestia

Tych punktów odpowiedzi Q10 i Q11 nie rozstrzygają. Nie rozstrzyga ich też ten brief.

| # | Pytanie | Do kogo |
|---|---|---|
| a | Czy „Liczba zatrudnionych osób” w ankiecie i klauzula „Liczba zatrudnionych od 6 do 8” na certyfikacie to też tylko osoby wykonujące zabiegi, czy cały personel? Od odpowiedzi zależy podpowiedź przy tym polu w ankiecie i porównanie wniosku z polisą | ERGO Hestia |
| b | Co wpisać w p. 2 ankiety („Zabiegi kosmetologiczne”: pozycje a–h, „jak długo w/w zabiegi są wykonywane”, zgoda klientów na zabieg), gdy gabinet nie wykonuje żadnego z zabiegów a–h? Czy p. 2 zostaje pusty, czy potrzebna jest adnotacja, np. „nie dotyczy”? Tytuł formularza mówi tylko o zabiegach z p. 2 – czy przy więcej niż 8 osobach obowiązuje ten sam formularz? | ERGO Hestia |
| c | Które osoby wpisać w p. 3 ankiety, gdy nie ma zabiegów a–h: wszystkie wykonujące zabiegi czy żadnej? Czy potrzebne są dyplomy i certyfikaty? Limity CRM: 10 osób z dokumentami (`MAKS_WYKONAWCOW`, `program.ts:257`), 20 osób w ankiecie (`program.ts:597`), 60 MB plików | ERGO Hestia |
| d | Odnowienie, w którym klient odmówił APK i nie zmienia sumy ani działalności: czy CRM ma zapytać o liczbę osób? Dziś jej wtedy nie zna | zleceniodawca |
| e | Czy do wyceny wystarczy skan ankiety podpisanej odręcznie, czy przy więcej niż 8 osobach musi to być ankieta z osobistego linku? Co dzieje się z wnioskiem bez podpisanej ankiety? | zleceniodawca, ERGO Hestia |
| f | Czy zebrać ankiety od gabinetów z więcej niż 8 osobami, które złożyły wniosek albo mają certyfikat bez ankiety? | zleceniodawca |
| g | Wariant dla osób bez działalności gospodarczej (Q14) nie pyta o liczbę osób – portal nic tu nie zmienia. Czy tak zostaje? | zleceniodawca |
