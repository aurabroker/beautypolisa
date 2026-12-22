// packages/schemas/lead.ts
import { z } from "zod";
import { isValidNip } from "./nip";
// Generowane przy budowaniu z snippets/zabiegi-oc-beauty.json (wersja 2) – krotki `as const`:
// ANKIETA_IDS – 8 pozycji a–h (g4-xx), LISTY_IDS – rekordy list nr 1, 2 i 3 (zabieg z kilku list = jeden id).
// Identyfikatorów wycofanych (zabiegi-oc-beauty-wycofane.json) tu nie ma – nowe zgłoszenie ich nie przyjmie.
import { ANKIETA_IDS, LISTY_IDS } from "../content/oc/zabiegi-ids";

export const Product = z.enum([
  "oc-beauty", "tax-protect", "utrata-dochodu",
  "nnw-dzieci", "grupowe-ergo", "opieka-medyczna",
]);

// Slugi = adresy /dla-kogo/* z sekcji SEO (8 stron; trycholog i masazysta od 16.11.2026 – 00, D46 e). Rodzaj gramatyczny
// slugów (kosmetolog/linergistka) i ewentualne dodanie "stylistka-rzes" – do ujednolicenia wspólnie z sekcją SEO [do decyzji].
export const Profession = z.enum([
  "kosmetolog", "fryzjer", "podolog", "linergistka",
  "stylistka-paznokci", "tatuazysta", "trycholog", "masazysta", "inny",
]);

// Telefon: normalizacja (spacje, myślniki, nawiasy) → E.164; 9 cyfr bez prefiksu = +48.
// UI podpowiada +48, ale numery zagraniczne (częste w branży) są akceptowane – nie tracimy leadów
// z powodu sztywnego formatu 123 456 789.
const phone = z.string().trim()
  .transform((s) => s.replace(/[\s()-]/g, ""))
  .transform((s) => (/^\d{9}$/.test(s) ? `+48${s}` : s))
  .pipe(z.string().regex(/^\+[1-9]\d{7,14}$/, "Podaj numer z kierunkowym, np. +48 123 456 789"));

// Identyfikatory wersji treści prawnych z packages/content/legal (np. rodo-v1-2026-11)
const version = (prefix: string) =>
  z.string().regex(new RegExp(`^${prefix}-v\\d+-\\d{4}-\\d{2}$`));

export const LegalVersions = z.object({
  privacyNotice: version("rodo"),       // klauzula informacyjna art. 13 RODO
  distributorNotice: version("idd"),    // informacje o dystrybutorze (F10)
});

// OC beauty (00, D43): klucze i wartości = CRM (crmaura program.ts: RODZAJE_GABINETU, LICZBA_OSOB, SUMY), żeby doradca
// przeniósł odpowiedzi do APK i wniosku w CRM bez tłumaczenia (CRM bez komunikatu pomija wartości spoza swoich list).
// Stałe: snippets/taryfa-oc-beauty.json. Taryfę (kategorię) wyznaczają rodzaje działalności i wybrane zabiegi z list nr 1–3
// (00, D50, 22.12.2026): co najmniej jeden zabieg z innej listy niż lista zaznaczonego rodzaju → taryfa pełna ("pelny", kolumna 3).
// Serwer liczy ją i kwotę sam z businessTypes + procedureIds, funkcją quoteOc = snippets/oc-skladka.js (skladkaOc; procedureIds
// zamienia przed wyceną na całe rekordy z zabiegi-oc-beauty.json, listy w pozycje[].lista – na sam identyfikator albo rekord bez list
// funkcja zwraca TypeError), więc taryfa i kwota w leadzie i w CRM są takie jak na ekranie; kategorii ani kwoty z przeglądarki serwer nie bierze.
export const RodzajGabinetu = z.enum(["kosmetyczny", "fryzjerski", "kosmetologiczny", "podologiczny", "masaz", "tatuaz"]);
export const LiczbaOsob = z.enum(["1-5", "6-8", "9+"]);   // osoby wykonujące zabiegi (łącznie z klientem, bez recepcji i osób
// sprzątających – 00, Q10, decyzja zleceniodawcy z 22.12.2026) – pytanie APK CRM
export const KategoriaOc = z.enum(["kosmetyczny_fryzjerski", "kosmetologiczny", "pelny"]); // taryfa = zakres na certyfikacie
// Wariant programu (00, Q14; decyzje zleceniodawcy z 21.12.2026): pierwsze pytanie kalkulatora „Prowadzisz działalność gospodarczą?”
// (pole dzialalnosc: "tak" | "nie" | puste). "nie" → "bez_dzialalnosci" – wariant dla kosmetyczek/kosmetologów nieprowadzących
// działalności gospodarczej (Aneks nr 5 pkt 3): 350 zł rocznie, jedna suma gwarancyjna 50 000 zł, ochrona prawna jak w OC gabinetu
// (+92 zł), zabiegi z list nr 1 i 2 (lista nr 3 – poza wariantem), a–h – wycena indywidualna; "tak" albo brak odpowiedzi → "gabinet"
// (jak dotąd – dawne leady i odnośniki bez pola). Stałe: taryfa-oc-beauty.json → bez_dzialalnosci; wycena: skladkaOc z dzialalnosc.
export const WariantOc = z.enum(["gabinet", "bez_dzialalnosci"]);
const SUMA_BEZ_DZIALALNOSCI = 50_000;   // = taryfa-oc-beauty.json → bez_dzialalnosci.suma (jedna suma wariantu)

const bezPowtorzen = (a: readonly unknown[]) => new Set(a).size === a.length;

// Front buduje calc z ukrytych pól formularza (makieta: #lead; mapowanie – 02 §2.3): rodzaje → businessTypes, osoby → teamSize,
// suma → sumInsured (Number), prawna → legalProtection (=== '1'), ankieta → surveyProcedureIds, zabiegi → procedureIds;
// listy po przecinku (puste → []), puste osoby i suma (wycena indywidualna – K10) pomija zamiast wysyłać ''.
// dzialalnosc → variant ("nie" → "bez_dzialalnosci", "tak" i puste → "gabinet"); w wariancie bez działalności front NIE wysyła
// rodzajów, liczby osób ani sumy z taryfy gabinetu (pola ukryte w kalkulatorze; pominięte albo puste), suma wariantu – opcjonalnie.
export const OcCalcInput = z.object({
  variant: WariantOc.default("gabinet"),
  businessTypes: z.array(RodzajGabinetu).max(6).refine(bezPowtorzen, "Rodzaj wybrany dwa razy").default([]),
  teamSize: LiczbaOsob.optional(),
  // gabinet: 100 000 / 200 000 / 300 000 zł (taryfa – sumy); wariant bez działalności: tylko 50 000 zł (albo brak – serwer bierze ją z taryfy)
  sumInsured: z.union([z.literal(100_000), z.literal(200_000), z.literal(300_000), z.literal(50_000)]).optional(),
  legalProtection: z.boolean().default(false),
  // Zabiegi wymagające ankiety ERGO Hestii (Aneks nr 5, pkt 2 lit. a–h): każda pozycja → cała składka do wyceny indywidualnej.
  // Do CRM idą jako dosłowne nazwy z ZABIEGI_ANKIETA: pole nazwa_crm (mapa id ↔ litera ↔ nazwa ↔ nazwa_crm: zabiegi-oc-beauty.json,
  // pozycje[].nr), dopóki CRM nie zmieni ZABIEGI_ANKIETA na brzmienie Aneksu nr 5 (00, Q5 a; brief do-crm/2026-12-21-…);
  // nazwa = brzmienie Aneksu nr 5 – tylko na stronach (CRM bez komunikatu pomija nazwy spoza swojej listy).
  surveyProcedureIds: z.array(z.enum(ANKIETA_IDS)).max(ANKIETA_IDS.length)
    .refine(bezPowtorzen, "Zabieg wybrany dwa razy").default([]),
  // Zabiegi z list nr 1–3 wybrane w wyszukiwarce kalkulatora – razem z businessTypes wyznaczają taryfę: zabieg z innej listy niż
  // zaznaczony rodzaj → taryfa pełna (00, D50; QuoteResult.otherListProcedureIds), zabieg z listy zaznaczonego rodzaju – bez zmiany.
  // W wariancie bez działalności listy nr 1 i 2 są w jednej składce, a zabieg z listy nr 3 jest poza wariantem (wynik bez kwoty,
  // powód "outside_variant" – lead przyjęty, decyduje doradca).
  procedureIds: z.array(z.enum(LISTY_IDS)).max(LISTY_IDS.length)
    .refine(bezPowtorzen, "Zabieg wybrany dwa razy").default([]),
}).superRefine((v, ctx) => {
  // Wariant bez działalności gospodarczej (00, Q14): bez pól taryfy gabinetu – rodzaj działalności, liczba osób i suma 100 000–300 000 zł
  // to błąd frontu (pola ukryte po odpowiedzi „Nie”), nie brak danych; reszta (ochrona prawna, a–h, zabiegi) – jak w gabinecie.
  if (v.variant === "bez_dzialalnosci") {
    if (v.businessTypes.length > 0) {
      ctx.addIssue({ code: "custom", path: ["businessTypes"], message: "Wariant bez działalności gospodarczej – bez rodzaju działalności." });
    }
    if (v.teamSize !== undefined) {
      ctx.addIssue({ code: "custom", path: ["teamSize"], message: "Wariant bez działalności gospodarczej – bez liczby osób." });
    }
    if (v.sumInsured !== undefined && v.sumInsured !== SUMA_BEZ_DZIALALNOSCI) {
      ctx.addIssue({ code: "custom", path: ["sumInsured"], message: "Wariant bez działalności gospodarczej – suma gwarancyjna 50 000 zł." });
    }
    return;
  }
  if (v.sumInsured === SUMA_BEZ_DZIALALNOSCI) {
    ctx.addIssue({ code: "custom", path: ["sumInsured"], message: "Wybierz sumę gwarancyjną, żeby zobaczyć składkę." });
  }
  // Pola wymagane tylko tam, gdzie wynik ma być kwotą z taryfy (plan, uwaga K10; kolejność sprawdzeń jak skladkaOc w portalu –
  // dla kompletu odpowiedzi wynik = wycenaNowej w CRM, która bez sumy nie wycenia; braki to stany interfejsu portalu, F1–F5):
  // zabieg z ankiety → wycena indywidualna bez dalszych pól; bez rodzaju – brak wyniku; więcej niż 8 osób → wycena
  // indywidualna, suma opcjonalna; 1–5 i 6–8 osób → suma wymagana. Każda wycena indywidualna OC gabinetu – także przy więcej niż
  // 8 osobach bez a–h – na podstawie ankiety ERGO Hestii (00, Q11, 22.12.2026). Komunikaty = taryfa-oc-beauty.json → komunikaty_brakow.
  // CRM przy pierwszej polisie wymaga rodzaju, liczby osób i sumy zawsze – braki uzupełnia doradca w APK i we wniosku.
  if (v.surveyProcedureIds.length > 0) return;
  if (v.businessTypes.length === 0) {
    ctx.addIssue({ code: "custom", path: ["businessTypes"], message: "Zaznacz rodzaj działalności." });
  }
  if (!v.teamSize) {
    ctx.addIssue({ code: "custom", path: ["teamSize"], message: "Podaj liczbę osób wykonujących zabiegi." });
  } else if (v.teamSize !== "9+" && v.sumInsured === undefined) {
    ctx.addIssue({ code: "custom", path: ["sumInsured"], message: "Wybierz sumę gwarancyjną, żeby zobaczyć składkę." });
  }
});

// Kalkulator Tax Protect (02 §2.3; taryfa stała – 00, D26): 4 progi przychodu × 2 sumy gwarancyjne,
// składka za 1 spór w roku. Przychód powyżej 3 mln zł albo 2–4 spory → wycena indywidualna (bez kwoty).
// Wartości jak w makiecie design/v3/makieta-v3.html#kalkulator-tax; serwer przelicza składkę sam.
export const TaxCalcInput = z.object({
  revenueBand: z.enum(["250000", "500000", "1000000", "3000000", "powyzej-3000000"]),
  sumInsured: z.union([z.literal(50_000), z.literal(100_000)]),
  disputes: z.enum(["1", "2-4"]),
});

export const LeadInput = z.object({
  idempotencyKey: z.string().uuid(),
  product: Product,
  fullName: z.string().trim().min(2).max(120),
  email: z.string().trim().toLowerCase().email().max(254),
  phone: phone.optional(),
  companyName: z.string().trim().max(200).optional(),
  nip: z.string().regex(/^\d{10}$/).refine(isValidNip, "Nieprawidłowy NIP").optional(),
  profession: Profession.optional(),
  message: z.string().trim().max(2000).optional(),
  // Tylko oc-beauty; opcjonalne – brak = zgłoszenie OC bez wyniku kalkulatora (temat wybrany w formularzu albo z adresu
  // ?produkt=oc-beauty). Front wysyła calc tylko po przycisku kalkulatora (#kontakt-wynik z data-produkt="oc-beauty").
  calc: OcCalcInput.optional(),
  taxCalc: TaxCalcInput.optional(),              // tylko tax-protect; opcjonalne (formularz bez kalkulatora)
  // Obowiązek informacyjny – BEZ checkboxa (klauzula pod przyciskiem wysyłki); zapisujemy
  // wersje wyświetlonych treści. Serwer odrzuca wersje inne niż aktualne w repo (422).
  legalVersions: LegalVersions,
  // Wyłącznie prawdziwe zgody (art. 6 ust. 1 lit. a RODO + art. 398 PKE), osobno per kanał,
  // domyślnie NIEzaznaczone; każda z własną wersją treści.
  consents: z.object({
    marketingEmail: z.boolean().default(false),
    marketingPhone: z.boolean().default(false),
    textVersions: z.object({
      marketingEmail: version("marketing-email").optional(),
      marketingPhone: version("marketing-phone").optional(),
    }).default({}),
  }),
  utm: z.record(z.string().max(40), z.string().max(100)).optional(),
  landingPath: z.string().startsWith("/").max(300).optional(),
  turnstileToken: z.string().min(1).max(2048),
  // Honeypot: sprawdzany na SUROWYM JSON przed parse (2.2 krok 4b). Tu tylko po to,
  // by niepusta wartość nie generowała 422 z nazwą pola pułapki.
  extraInfo: z.string().max(200).optional(),
}).superRefine((v, ctx) => {
  if (v.calc && v.product !== "oc-beauty") {
    ctx.addIssue({ code: "custom", path: ["calc"], message: "Dane kalkulatora OC tylko dla oc-beauty" });
  }
  if (v.taxCalc && v.product !== "tax-protect") {
    ctx.addIssue({ code: "custom", path: ["taxCalc"], message: "Dane kalkulatora Tax Protect tylko dla tax-protect" });
  }
  if (v.consents.marketingEmail && !v.consents.textVersions.marketingEmail) {
    ctx.addIssue({ code: "custom", path: ["consents", "textVersions", "marketingEmail"], message: "Brak wersji treści zgody" });
  }
  if (v.consents.marketingPhone && !v.consents.textVersions.marketingPhone) {
    ctx.addIssue({ code: "custom", path: ["consents", "textVersions", "marketingPhone"], message: "Brak wersji treści zgody" });
  }
});
export type LeadInput = z.infer<typeof LeadInput>;

// annualPremium – kwota do grosza (OC: round2(stawka × (6–8 osób ? 1,25 : 1) + ochrona prawna), jak skladkaProgramu w CRM;
// wariant bez działalności: round2(350 + ochrona prawna) – 350,00 / 442,00 zł, kategoria bez wartości, suma 50 000 zł).
// otherListProcedureIds – OC gabinetu (00, D50): zabiegi z innej listy niż zaznaczone rodzaje działalności, przez które taryfa jest pełna
// (zabiegiZInnejListy z skladkaOc, w kolejności z procedureIds); brak – taryfa wynika z samych rodzajów (także pełna). Niepuste tylko
// z category "pelny" i poza wariantem bez działalności – jak CHECK client_policies_oc_inna_lista w bazie (superRefine niżej).
export const QuoteResult = z.discriminatedUnion("individual", [
  z.object({ individual: z.literal(false), annualPremium: z.number(),
    category: KategoriaOc.optional(), legalProtection: z.number().optional(),   // tylko OC
    variant: WariantOc.optional(), sumInsured: z.number().int().optional(),     // tylko OC (00, Q14)
    otherListProcedureIds: z.array(z.enum(LISTY_IDS)).min(1).max(LISTY_IDS.length).optional(), // tylko OC (00, D50)
    pricingVersionId: z.string().uuid() }),
  z.object({ individual: z.literal(true), category: KategoriaOc.optional(),   // OC: przy więcej niż 8 osobach
    variant: WariantOc.optional(),                                             // tylko OC (00, Q14)
    otherListProcedureIds: z.array(z.enum(LISTY_IDS)).min(1).max(LISTY_IDS.length).optional(), // tylko OC (00, D50)
    reasons: z.array(z.enum([
    "survey_procedures", "team_over_8",          // OC: zabiegi wymagające ankiety (cała składka), więcej niż 8 osób wykonujących
                                                 // zabiegi – oba powody = wycena na podstawie ankiety ERGO Hestii (00, Q11)
    "outside_variant",                           // OC, wariant bez działalności: zabieg z listy nr 3 – poza wariantem (bez kwoty)
    "revenue_over_3m", "disputes_2_4",           // Tax Protect
  ])) }),
]).superRefine((v, ctx) => {
  if (v.otherListProcedureIds && (v.category !== "pelny" || v.variant === "bez_dzialalnosci")) {
    ctx.addIssue({ code: "custom", path: ["otherListProcedureIds"], message: "Zabieg z innej listy tylko w taryfie pełnej OC gabinetu" });
  }
});

// Lead OC do CRM (14 §4.4, dane): wariant "bez_dzialalnosci" CRM jeszcze nie zna (APK i wniosek mają tylko RODZAJE_GABINETU i SUMY
// 100 000–300 000 zł; CRM bez komunikatu pomija wartości spoza swoich list). Żeby lead nie zginął i nie trafił do APK gabinetu, serwer
// portalu wysyła w dane: wariant = "bez_dzialalnosci", suma = 50000, ochrona_prawna, zabiegi_ankieta[] (nazwa_crm), zabiegi[],
// skladka_taryfowa (350.00 / 442.00 albo brak), powod_wyceny_indywidualnej, opis_wyceny (opisCrm z skladkaOc) i notatka_dla_doradcy
// (stałe zdanie z wariantem, kwotą i informacją, że CRM wariantu nie obsługuje – bez danych osobowych); BEZ kluczy rodzaje, osoby
// i kategoria. Przed wdrożeniem wariantu w CRM (brief docs/koncepcja/do-crm/2026-12-21-Q14-wariant-bez-dzialalnosci.md) taki lead
// to zgłoszenie OC z zadaniem dla doradcy (crm_wnioski_portalu.dane – widoczne na karcie zgłoszenia), bez automatycznego APK.
// OC gabinetu z zabiegiem z innej listy (00, D50): kategoria = "pelny" i skladka_taryfowa = kwota z ekranu, zabiegi[] jak dotąd, a w
// notatka_dla_doradcy stały tekst „Taryfa pełna, bo co najmniej jednego zabiegu nie ma na liście dla zaznaczonego rodzaju działalności:
// {nazwy z numerami list}. CRM liczy taryfę tylko z rodzajów działalności i pod linkiem pokaże niższą kwotę – zanim wyślesz link,
// potwierdź klientowi składkę z taryfy pełnej (kwota ze zgłoszenia).” (bez danych osobowych; drugie zdanie do czasu zmiany w CRM; przy
// wycenie indywidualnej – bez tego tekstu). CRM nie ma pola taryfy, a rodzaje działalności zaznacza klient pod linkiem.
// OC gabinetu z powodem "team_over_8" bez pozycji a–h (00, Q11 – decyzja zleceniodawcy z 22.12.2026: „tak, wycena indywidualna w naszym
// programie to zawsze ankieta”): powod_wyceny_indywidualnej = „zabiegi wykonuje więcej niż 8 osób”, a w notatka_dla_doradcy stały tekst
// „Zabiegi wykonuje więcej niż 8 osób – składkę ustala ERGO Hestia na podstawie ankiety. CRM przy tej odpowiedzi nie otwiera ankiety, gdy
// klient nie zaznaczy zabiegów a–h – zanim wyślesz link, ustal, jak klient wypełni ankietę.” (bez danych osobowych; drugie zdanie do czasu
// zmiany w CRM – brief docs/koncepcja/do-crm/2026-12-22-Q10-Q11-osoby-i-ankieta.md; zmiana jest warunkiem uruchomienia portalu).

export const ClaimInput = z.object({
  idempotencyKey: z.string().uuid(),
  product: Product,
  policyNumber: z.string().trim().max(40).optional(),
  fullName: z.string().trim().min(2).max(120),
  email: z.string().trim().toLowerCase().email().max(254),
  phone: phone,
  incidentDate: z.string().date(),
  incidentType: z.enum(["injury_client", "property_damage", "other"]), // bez wolnego tekstu (art. 9 RODO)
  legalVersions: LegalVersions,
  turnstileToken: z.string().min(1).max(2048),
  extraInfo: z.string().max(200).optional(),
});

export const WebVitalInput = z.object({
  name: z.enum(["LCP", "INP", "CLS", "TTFB", "FCP"]),
  value: z.number().min(0).max(60_000),
  rating: z.enum(["good", "needs-improvement", "poor"]),
  path: z.string().startsWith("/").max(300),
  deviceType: z.enum(["mobile", "tablet", "desktop"]),
}); // celowo bez identyfikatora sesji/użytkownika
