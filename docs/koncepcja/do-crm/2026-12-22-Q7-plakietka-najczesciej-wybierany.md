# Zmiana dla CRM: bez plakietki „najczęściej wybierany” przy sumie 200 000 zł (Q7)

| | |
|---|---|
| Dla | zespołu CRM Aura Expert (repozytorium `crmaura`) |
| Data | 22.12.2026 |
| Źródło decyzji | zleceniodawca, 22.12.2026; rejestr portalu: `docs/koncepcja/00-koncepcja-portalu-beautypolisa.md`, Q7; wymaganie 14 P1-16 |
| Stan kodu CRM, do którego odnosi się ten opis | `crmaura` @ `e11c8d2` (v1.104.0, 2.12.2026) – numery linii z tego commita; przeszukane całe `src/` i `docs/` |
| Stan portalu | plakietki nie ma i nie będzie – bez zmian |
| Zależność | żadna; można wdrożyć od razu, także przed D45, D50 i zmianą słów przy składce (Q6) |

Plik możesz w całości wkleić jako zadanie do sesji pracującej na repozytorium `crmaura`.

## 1. Decyzja

Pytanie do zleceniodawcy: „Czy CRM ma usunąć plakietkę „najczęściej wybierany” przy sumie 200 000 zł, której portal nie używa?”. Odpowiedź (dosłownie, cała):

> „tak. jeśli conajmniej jeden zabieg jest z innej listy, składka idzie z kolumny 3!”

Pierwsze słowo dotyczy plakietki – ten brief. Drugie zdanie to osobna reguła taryfy (D50) i osobny brief: `2026-11-16-D45-kategoria-taryfy-oc.md`, p. 7.

## 2. Co zmienić

| Plik i linia | Jest | Ma być |
|---|---|---|
| `src/lib/components/renewal/KrokWniosekNowy.svelte:176-178` (pierwsza polisa) | pod kwotą przy 200 000 zł blok `{#if suma === SUMA_NAJCZESCIEJ_WYBIERANA}` z plakietką „najczęściej wybierany” | blok usunięty; przy sumie zostaje nazwa sumy i składka |
| `src/lib/components/renewal/KrokWniosekNowy.svelte:10` | import `SUMA_NAJCZESCIEJ_WYBIERANA` | usunięty |
| `src/lib/components/renewal/KrokWniosek.svelte:138-140` (odnowienie, zmiana sumy) | taki sam blok | usunięty |
| `src/lib/components/renewal/KrokWniosek.svelte:8` | import stałej | usunięty |
| `src/lib/server/renewalDocs.ts:264` (`wariantySum`) | `const opis = (suma: Suma) => (suma === SUMA_NAJCZESCIEJ_WYBIERANA ? ' (najczęściej wybierany)' : '');` | linia usunięta |
| `src/lib/server/renewalDocs.ts:267` | ``…rocznie` : ''}${opis(suma)}`;`` | ``…rocznie` : ''}`;`` |
| `src/lib/server/renewalDocs.ts:259-260` | „Bez rekomendacji — środkowy wariant oznaczony tylko jako najczęściej wybierany.” | „Bez rekomendacji i bez wyróżniania wariantu.” |
| `src/lib/server/renewalDocs.ts:24` | import stałej | usunięty |
| `src/lib/renewals/program.ts:18-19` | komentarz i `export const SUMA_NAJCZESCIEJ_WYBIERANA: Suma = 200000;` | usunięte – po zmianach wyżej nikt jej nie używa |

**PDF APK (załącznik do e-maila).** `wariantySum()` trafia tylko do pozycji „Warianty sumy gwarancyjnej” (`propozycjaApk()`, `renewalDocs.ts:295`), a ta tylko do PDF APK (`:882`). W treści e-maila (`mailApk()`, `:322-341`) wariantów sum ani plakietki nie ma – e-mail odsyła do załącznika. Przykład dla gabinetu kosmetycznego do 5 osób – jest: „200.000 zł — 500,00 zł rocznie (najczęściej wybierany)”, ma być: „200.000 zł — 500,00 zł rocznie”. Zapisane i wysłane już PDF-y zostają bez zmian.

**Style.** Plakietka ma klasy Tailwind wpisane w znaczniku (`mt-1.5 inline-block rounded-full bg-rose-100 px-2 py-0.5 text-xs font-semibold text-rose-800`), więc znika razem z nim. Osobnych stylów, tokenów ani komponentu nie ma.

**Bez zmian:** kolejność sum, kwoty, brak sumy zaznaczonej domyślnie, układ trzech pól w jednym wierszu od `sm`. Nie zastępuj plakietki innym wyróżnieniem (np. „polecany”, ramka, inny kolor).

## 3. Testy

Na `e11c8d2` żaden test nie sprawdza plakietki ani stałej, więc nic nie trzeba poprawiać. Dopisz jeden test tekstowy (np. w `src/lib/renewals/program.test.ts`): moduł `program.ts` nie eksportuje `SUMA_NAJCZESCIEJ_WYBIERANA`, a w plikach `src/lib/components/renewal/*.svelte` i `src/lib/server/renewalDocs.ts` nie ma słów „najczęściej wybieran”.

## 4. Kryteria odbioru

1. `grep -rniE "SUMA_NAJCZESCIEJ_WYBIERANA|najczęściej wybieran" src` zwraca tylko nowy test.
2. Pierwsza polisa i odnowienie ze zmianą sumy: trzy sumy wyglądają tak samo, żadna nie jest oznaczona ani zaznaczona na starcie. W odnowieniu obecna suma jest nadal nieaktywna, z dopiskiem „obecna suma”.
3. Propozycja w PDF APK dołączonym do e-maila: trzy warianty bez dopisku, kwoty bez zmian.
4. `npm test` i sprawdzenie typów przechodzą bez błędów o nieużywanym imporcie.
5. Po wdrożeniu daj znać portalowi (commit lub wersja) – odnotujemy to w 14 (P1-16) i w 00 (Q7), a z „celowych różnic portalu” w `narzedzia/makiety/check_zgodnosc_crm.py` usuniemy pozycję o wyróżnionej sumie. Kontrola nie wymaga stałej `SUMA_NAJCZESCIEJ_WYBIERANA`: po jej usunięciu wypisuje „plakietka usunięta w CRM (Q7)” i dalej porównuje kwoty.
