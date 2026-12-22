-- Wariant OC dla kosmetyczek/kosmetologów nieprowadzących działalności gospodarczej (Aneks nr 5 pkt 3; decyzje zleceniodawcy
-- z 21.12.2026 – 00, Q14; snippets/taryfa-oc-beauty.json → bez_dzialalnosci): 350 zł rocznie, jedna suma gwarancyjna 50 000 zł,
-- ochrona prawna jak w OC gabinetu (legal_protection_addon, 92 zł – razem 442 zł).
--   1. cennik (schema.sql): pricing_oc_params.no_business_annual_premium / no_business_sum_insured – domyślnie 350.00 / 50000,
--      obie albo żadna (NULL = wersja cennika bez wariantu), tylko suma 50000, składka > 0; odczyt dla anon jak reszta cennika
--      (aktywna wersja); kwota wariantu z cennika = 350.00 / 442.00;
--   2. polisy w Strefie (strefa-klienta.sql): client_policies.oc_wariant – każda polisa OC ma wariant, inne produkty – nie;
--      wariant bez działalności bez rodzajów działalności, kategorii taryfy gabinetu i liczby osób, suma tylko 50 000 zł (aktywna polisa
--      z kwotą – suma i ochrona prawna wymagane; szkic i wycena indywidualna a–h – bez sumy); polisa gabinetu bez sumy 50 000 zł;
--      ścieżka gabinetu jak dotąd; granty kolumnowe z oc_wariant; właścicielka widzi wariant swojej polisy;
--   3. zabieg z innej listy niż rodzaj działalności (00, D50 – decyzja zleceniodawcy z 21.12.2026): client_policies.oc_zabiegi_inna_lista –
--      polisa z rodzajem z listy nr 1 i taryfą 'pelny' przechodzi z zapisanym powodem (zabieg z listy nr 2); powód bez taryfy pełnej,
--      poza OC gabinetu, spoza listy zabiegów albo z pozycji a–h – odrzucony.
-- Dane wyłącznie przykładowe (example.com).
\set ON_ERROR_STOP 0
\pset tuples_only on
\set VERBOSITY terse
create schema t; grant usage on schema t to anon, authenticated, service_role;
create function t.expect(p_label text, p_sql text, p_code text) returns text language plpgsql as $$
begin
  execute p_sql;
  return 'FAIL ' || p_label || ' (no error, expected ' || p_code || ')';
exception when others then
  if sqlstate = p_code then return 'ok   ' || p_label || ' [' || sqlstate || ']';
  else return 'FAIL ' || p_label || ' [' || sqlstate || ': ' || sqlerrm || ']'; end if;
end $$;
grant execute on function t.expect(text, text, text) to anon, authenticated, service_role;
create function t.ok(p_label text, p_sql text) returns text language plpgsql as $$
begin
  execute p_sql;
  return 'ok   ' || p_label;
exception when others then
  return 'FAIL ' || p_label || ' [' || sqlstate || ': ' || sqlerrm || ']';
end $$;
grant execute on function t.ok(text, text) to anon, authenticated, service_role;
create function t.eq(p_label text, p_got anyelement, p_want anyelement) returns text language sql as $$
  select case when p_got is not distinct from p_want then 'ok   ' else 'FAIL ' end || p_label || ' = ' || coalesce(p_got::text, 'NULL')
$$;
grant execute on function t.eq(text, anyelement, anyelement) to anon, authenticated, service_role;
create function t.as_user(p_sub text, p_aal text) returns void language sql as $$
  select set_config('request.jwt.claim.sub', p_sub, false), set_config('request.jwt.claims', '{"aal":"' || p_aal || '"}', false);
$$;
grant execute on function t.as_user(text, text) to anon, authenticated, service_role;
create function t.h(p text) returns text language sql immutable as $$ select encode(digest(p, 'sha256'), 'hex') $$;
grant execute on function t.h(text) to anon, authenticated, service_role;

-- ===================== fikstury =====================
-- a = właścicielka konta A (kosmetolog bez działalności – konto bez NIP), f1 = admin; V1 – aktywna wersja cennika OC, V0 – archiwalna
\set A '''aaaaaaaa-0000-0000-0000-000000000001'''
\set V1 '''11111111-0000-0000-0000-000000000001'''
\set V0 '''11111111-0000-0000-0000-000000000000'''
\set ua '''00000000-0000-0000-0000-00000000000a'''
\set uf1 '''00000000-0000-0000-0000-0000000000f1'''
insert into auth.users values ('00000000-0000-0000-0000-00000000000a','ownera@example.com'), ('00000000-0000-0000-0000-0000000000f1','admin@example.com');
insert into admin_users(user_id, role) values ('00000000-0000-0000-0000-0000000000f1','admin');
insert into client_accounts(id, display_name, city) values (:A, 'Kosmetolog A (przykład)', 'Kraków');
insert into pricing_versions(id, product, label, valid_from, is_active, source_note, approved_by_label, approved_at) values
 (:V0, 'oc-beauty', 'OC – wersja archiwalna (przykład)', '2026-11-06', false, 'taryfa-oc-beauty.json – stan sprzed 21.12.2026 (przykład)', null, null),
 (:V1, 'oc-beauty', 'OC – cennik programu (przykład)', '2026-12-21', true, 'taryfa-oc-beauty.json; Aneks nr 5 pkt 3 i decyzja z 21.12.2026 (przykład)', 'admin@example.com', now());
-- wersja archiwalna: kolumny wariantu NULL (jak po migracji bez wartości domyślnej); aktywna – wartości domyślne
insert into pricing_oc_params(version_id, no_business_annual_premium, no_business_sum_insured) values (:V0, null, null);
insert into pricing_oc_params(version_id) values (:V1);

-- ===================== 1. Cennik =====================
select '--- 1. cennik: pricing_oc_params ---';
select t.eq('domyślna składka i suma wariantu = taryfa (350.00 / 50000)',
  (select no_business_annual_premium || ' / ' || no_business_sum_insured from pricing_oc_params where version_id = :V1), '350.00 / 50000');
select t.eq('ochrona prawna wariantu = ochrona prawna OC gabinetu (92.00, limit 100000)',
  (select legal_protection_addon || ' / ' || legal_protection_limit from pricing_oc_params where version_id = :V1), '92.00 / 100000');
select t.eq('kwota wariantu z cennika: bez / z ochroną prawną',
  (select round(no_business_annual_premium, 2) || ' / ' || round(no_business_annual_premium + legal_protection_addon, 2)
     from pricing_oc_params where version_id = :V1), '350.00 / 442.00');
select t.eq('wersja archiwalna bez wariantu (NULL w obu kolumnach)',
  (select count(*) from pricing_oc_params where version_id = :V0 and no_business_annual_premium is null and no_business_sum_insured is null), 1::bigint);
select t.expect('tylko składka bez sumy → CHECK', format($q$update pricing_oc_params set no_business_sum_insured = null where version_id = %L$q$, :V1), '23514');
select t.expect('tylko suma bez składki → CHECK', format($q$update pricing_oc_params set no_business_annual_premium = null where version_id = %L$q$, :V1), '23514');
select t.expect('suma wariantu inna niż 50000 → CHECK', format($q$update pricing_oc_params set no_business_sum_insured = 100000 where version_id = %L$q$, :V1), '23514');
select t.expect('składka wariantu 0 → CHECK', format($q$update pricing_oc_params set no_business_annual_premium = 0 where version_id = %L$q$, :V1), '23514');
select t.eq('anon: SELECT kolumn wariantu (publiczny cennik)',
  has_column_privilege('anon', 'pricing_oc_params', 'no_business_annual_premium', 'SELECT')
  and has_column_privilege('anon', 'pricing_oc_params', 'no_business_sum_insured', 'SELECT'), true);
set role anon;
select t.eq('anon czyta cenę wariantu aktywnej wersji', (select string_agg(no_business_annual_premium || '/' || no_business_sum_insured, ',') from pricing_oc_params), '350.00/50000');
select t.expect('anon nie zmienia cennika', format($q$update pricing_oc_params set no_business_annual_premium = 1 where version_id = %L$q$, :V1), '42501');
reset role;

-- ===================== 2. Polisy w Strefie =====================
select '--- 2. polisy: client_policies.oc_wariant ---';
-- polisa wariantu bez działalności: bez rodzajów, kategorii i liczby osób; suma 50000, ochrona prawna, składka z cennika
select t.ok('wariant bez działalności – aktywna polisa 350,00 zł (bez rodzajów, kategorii, liczby osób)', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to, published_at,
    premium_amount, premium_period, oc_wariant, oc_sum_insured, oc_legal_protection, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC dla branży beauty – program ERGO Hestia', 'BP/OC/0001 (przykład)', 'active', '2026-12-21', '2027-12-20', now(),
    350.00, 'year', 'bez_dzialalnosci', 50000, false, %L)$q$, :A, :V1));
select t.ok('wariant bez działalności z ochroną prawną – 442,00 zł', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    premium_amount, premium_period, oc_wariant, oc_sum_insured, oc_legal_protection, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC dla branży beauty – program ERGO Hestia', 'BP/OC/0002 (przykład)', 'active', '2026-12-21', '2027-12-20',
    442.00, 'year', 'bez_dzialalnosci', 50000, true, %L)$q$, :A, :V1));
select t.ok('wariant bez działalności – szkic bez sumy', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to, oc_wariant)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC dla branży beauty – program ERGO Hestia', 'BP/OC/0003 (przykład)', 'draft', '2026-12-21', '2027-12-20',
    'bez_dzialalnosci')$q$, :A));
select t.ok('wariant bez działalności – a–h: wycena indywidualna (pozycja g4-xx z listy)', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    oc_wariant, oc_zabiegi_ankieta, oc_individual_quote)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC dla branży beauty – program ERGO Hestia', 'BP/OC/0004 (przykład)', 'active', '2026-12-21', '2027-12-20',
    'bez_dzialalnosci', (select array[min(x)] from unnest(public.zabiegi_ids()) x where x like 'g4-%%'), true)$q$, :A));
-- naruszenia wariantu (każde jako aktywna polisa z kwotą – poza jednym polem jak w poprawnej polisie)
select t.expect('wariant bez działalności z rodzajem działalności → CHECK', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    oc_wariant, oc_rodzaje, oc_sum_insured, oc_legal_protection, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0010 (przykład)', 'active', '2026-12-21', '2027-12-20',
    'bez_dzialalnosci', array['kosmetologiczny'], 50000, false, %L)$q$, :A, :V1), '23514');
select t.expect('wariant bez działalności z kategorią taryfy gabinetu → CHECK', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    oc_wariant, oc_kategoria, oc_sum_insured, oc_legal_protection, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0011 (przykład)', 'active', '2026-12-21', '2027-12-20',
    'bez_dzialalnosci', 'kosmetologiczny', 50000, false, %L)$q$, :A, :V1), '23514');
select t.expect('wariant bez działalności z liczbą osób → CHECK', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    oc_wariant, oc_team_size_band, oc_sum_insured, oc_legal_protection, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0012 (przykład)', 'active', '2026-12-21', '2027-12-20',
    'bez_dzialalnosci', '1-5', 50000, false, %L)$q$, :A, :V1), '23514');
select t.expect('wariant bez działalności z sumą 100000 → CHECK', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    oc_wariant, oc_sum_insured, oc_legal_protection, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0013 (przykład)', 'active', '2026-12-21', '2027-12-20',
    'bez_dzialalnosci', 100000, false, %L)$q$, :A, :V1), '23514');
select t.expect('wariant bez działalności z sumą 100000 – także w szkicu → CHECK', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to, oc_wariant, oc_sum_insured)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0014 (przykład)', 'draft', '2026-12-21', '2027-12-20', 'bez_dzialalnosci', 100000)$q$, :A), '23514');
select t.expect('wariant bez działalności: aktywna polisa z kwotą bez sumy → CHECK taryfy', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    oc_wariant, oc_legal_protection, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0015 (przykład)', 'active', '2026-12-21', '2027-12-20', 'bez_dzialalnosci', false, %L)$q$, :A, :V1), '23514');
select t.expect('wariant bez działalności: aktywna polisa z kwotą bez ochrony prawnej (tak/nie) → CHECK taryfy', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    oc_wariant, oc_sum_insured, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0016 (przykład)', 'active', '2026-12-21', '2027-12-20', 'bez_dzialalnosci', 50000, %L)$q$, :A, :V1), '23514');
select t.expect('nieznany wariant → CHECK', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to, oc_wariant)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0017 (przykład)', 'draft', '2026-12-21', '2027-12-20', 'osoba')$q$, :A), '23514');
-- każda polisa OC ma wariant, inne produkty – nie
select t.expect('polisa OC bez wariantu → CHECK', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0020 (przykład)', 'draft', '2026-12-21', '2027-12-20')$q$, :A), '23514');
select t.expect('Tax Protect z wariantem OC → CHECK', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to, oc_wariant)
  values (%L, 'tax-protect', 'colonnade', 'Tax Protect', 'BP/TP/0021 (przykład)', 'draft', '2026-12-21', '2027-12-20', 'gabinet')$q$, :A), '23514');
select t.ok('Tax Protect bez wariantu – jak dotąd', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to)
  values (%L, 'tax-protect', 'colonnade', 'Tax Protect', 'BP/TP/0022 (przykład)', 'draft', '2026-12-21', '2027-12-20')$q$, :A));
-- ścieżka gabinetu bez zmian, ale bez sumy 50 000 zł
select t.ok('gabinet – aktywna polisa z kwotą jak dotąd (rodzaje, kategoria, osoby, suma 200000)', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    premium_amount, premium_period, oc_wariant, oc_rodzaje, oc_kategoria, oc_sum_insured, oc_legal_protection, oc_team_size_band, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0030 (przykład)', 'active', '2026-12-21', '2027-12-20',
    500.00, 'year', 'gabinet', array['kosmetyczny'], 'kosmetyczny_fryzjerski', 200000, false, '1-5', %L)$q$, :A, :V1));
select t.expect('gabinet bez rodzaju działalności → CHECK taryfy (jak dotąd)', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    oc_wariant, oc_kategoria, oc_sum_insured, oc_legal_protection, oc_team_size_band, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0031 (przykład)', 'active', '2026-12-21', '2027-12-20',
    'gabinet', 'kosmetyczny_fryzjerski', 200000, false, '1-5', %L)$q$, :A, :V1), '23514');
-- ZNANY BŁĄD (sprzed Q14, ścieżka gabinetu bez zmian w tym etapie): oc_team_size_band in ('1-5','6-8') przy NULL daje NULL,
-- a CHECK z wynikiem NULL przepuszcza wiersz – aktywna polisa gabinetu bez liczby osób przechodzi (FAIL we wzorcu; README)
select t.expect('gabinet bez liczby osób → CHECK taryfy', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    oc_wariant, oc_rodzaje, oc_kategoria, oc_sum_insured, oc_legal_protection, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0034 (przykład)', 'active', '2026-12-21', '2027-12-20',
    'gabinet', array['kosmetyczny'], 'kosmetyczny_fryzjerski', 200000, false, %L)$q$, :A, :V1), '23514');
delete from client_policies where policy_number = 'BP/OC/0034 (przykład)';
select t.expect('gabinet z sumą 50000 → CHECK', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    oc_wariant, oc_rodzaje, oc_kategoria, oc_sum_insured, oc_legal_protection, oc_team_size_band, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0032 (przykład)', 'active', '2026-12-21', '2027-12-20',
    'gabinet', array['kosmetyczny'], 'kosmetyczny_fryzjerski', 50000, false, '1-5', %L)$q$, :A, :V1), '23514');
select t.expect('gabinet z sumą 50000 – także szkic i wycena indywidualna → CHECK', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    oc_wariant, oc_sum_insured, oc_team_size_band, oc_individual_quote)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0033 (przykład)', 'draft', '2026-12-21', '2027-12-20', 'gabinet', 50000, '9+', true)$q$, :A), '23514');
select t.expect('zmiana wariantu polisy gabinetu na bez działalności przy zostawionych rodzajach → CHECK',
  $q$update client_policies set oc_wariant = 'bez_dzialalnosci' where policy_number = 'BP/OC/0030 (przykład)'$q$, '23514');
select t.eq('polisy OC w tabeli: 4 wariantu bez działalności, 1 gabinetu; Tax Protect: 1 bez wariantu',
  (select count(*) filter (where oc_wariant = 'bez_dzialalnosci') || '/' || count(*) filter (where oc_wariant = 'gabinet')
       || '/' || count(*) filter (where product = 'tax-protect' and oc_wariant is null) from client_policies), '4/1/1');

-- zabieg z innej listy niż rodzaj działalności (00, D50): taryfa pełna (980 zł przy 200 000 zł, do 5 osób) z powodem w oc_zabiegi_inna_lista
select '--- 2a. zabieg z innej listy: client_policies.oc_zabiegi_inna_lista (D50) ---';
select t.eq('dotychczasowa polisa gabinetu – bez zabiegów z innej listy (wartość domyślna)',
  (select oc_zabiegi_inna_lista from client_policies where policy_number = 'BP/OC/0030 (przykład)'), '{}'::text[]);
select t.ok('gabinet kosmetyczny + zabieg z listy nr 2 → taryfa pełna, 980,00 zł', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    premium_amount, premium_period, oc_wariant, oc_rodzaje, oc_kategoria, oc_sum_insured, oc_legal_protection, oc_team_size_band,
    oc_zabiegi_inna_lista, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0040 (przykład)', 'active', '2026-12-21', '2027-12-20',
    980.00, 'year', 'gabinet', array['kosmetyczny'], 'pelny', 200000, false, '1-5', array['g2-16'], %L)$q$, :A, :V1));
select t.ok('gabinet kosmetologiczny + zabieg z listy nr 1, więcej niż 8 osób → wycena indywidualna, taryfa pełna', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    oc_wariant, oc_rodzaje, oc_kategoria, oc_team_size_band, oc_zabiegi_inna_lista, oc_individual_quote)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0041 (przykład)', 'active', '2026-12-21', '2027-12-20',
    'gabinet', array['kosmetologiczny'], 'pelny', '9+', array['g1-01'], true)$q$, :A));
select t.expect('zabieg z innej listy z taryfą z samych rodzajów (500,00 zł) → CHECK', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    premium_amount, premium_period, oc_wariant, oc_rodzaje, oc_kategoria, oc_sum_insured, oc_legal_protection, oc_team_size_band,
    oc_zabiegi_inna_lista, pricing_version_id)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0042 (przykład)', 'active', '2026-12-21', '2027-12-20',
    500.00, 'year', 'gabinet', array['kosmetyczny'], 'kosmetyczny_fryzjerski', 200000, false, '1-5', array['g2-16'], %L)$q$, :A, :V1), '23514');
select t.expect('zabieg z innej listy bez kategorii (szkic) → CHECK', format($q$
  insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to,
    oc_wariant, oc_rodzaje, oc_zabiegi_inna_lista)
  values (%L, 'oc-beauty', 'ergo-hestia', 'OC', 'BP/OC/0043 (przykład)', 'draft', '2026-12-21', '2027-12-20',
    'gabinet', array['kosmetyczny'], array['g2-16'])$q$, :A), '23514');
select t.expect('zmiana taryfy pełnej na tańszą przy zostawionym zabiegu z innej listy → CHECK',
  $q$update client_policies set oc_kategoria = 'kosmetyczny_fryzjerski' where policy_number = 'BP/OC/0040 (przykład)'$q$, '23514');
select t.expect('pozycja a–h jako zabieg z innej listy → CHECK',
  $q$update client_policies set oc_zabiegi_inna_lista = array['g4-01'] where policy_number = 'BP/OC/0040 (przykład)'$q$, '23514');
select t.expect('zabieg spoza listy zabiegów (g2-99) → CHECK',
  $q$update client_policies set oc_zabiegi_inna_lista = array['g2-99'] where policy_number = 'BP/OC/0040 (przykład)'$q$, '23514');
select t.expect('wariant bez działalności z zabiegiem z innej listy → CHECK',
  $q$update client_policies set oc_zabiegi_inna_lista = array['g2-16'] where policy_number = 'BP/OC/0001 (przykład)'$q$, '23514');
select t.expect('Tax Protect z zabiegiem z innej listy → CHECK',
  $q$update client_policies set oc_zabiegi_inna_lista = array['g2-16'] where policy_number = 'BP/TP/0022 (przykład)'$q$, '23514');

-- granty kolumnowe (sekcja 8.3) i odczyt przez właścicielkę
select '--- 2b. granty i odczyt ---';
select t.eq('authenticated: SELECT, INSERT, UPDATE kolumny oc_wariant',
  has_column_privilege('authenticated', 'client_policies', 'oc_wariant', 'SELECT')
  and has_column_privilege('authenticated', 'client_policies', 'oc_wariant', 'INSERT')
  and has_column_privilege('authenticated', 'client_policies', 'oc_wariant', 'UPDATE'), true);
select t.eq('authenticated: SELECT, INSERT, UPDATE kolumny oc_zabiegi_inna_lista',
  has_column_privilege('authenticated', 'client_policies', 'oc_zabiegi_inna_lista', 'SELECT')
  and has_column_privilege('authenticated', 'client_policies', 'oc_zabiegi_inna_lista', 'INSERT')
  and has_column_privilege('authenticated', 'client_policies', 'oc_zabiegi_inna_lista', 'UPDATE'), true);
select t.eq('anon: bez dostępu do polis', has_table_privilege('anon', 'client_policies', 'SELECT'), false);
select public.app_activate_client_account(:A, :uf1, 'ownera@example.com', t.h('tokA')) is not null;
select public.app_accept_invitation(t.h('tokA'), :ua, 'ownera@example.com') is not null;
set role authenticated; select t.as_user('00000000-0000-0000-0000-00000000000a', 'aal2');
select t.eq('właścicielka widzi opublikowaną polisę wariantu: wariant, suma, składka',
  (select string_agg(oc_wariant || ' ' || oc_sum_insured || ' ' || premium_amount, ',') from client_policies where product = 'oc-beauty'),
  'bez_dzialalnosci 50000 350.00');
reset role;
