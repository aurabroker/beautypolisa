-- Wzory dokumentów w Strefie Klienta (00, Q5 c – decyzja zleceniodawcy 21.12.2026; snippets/strefa-klienta.sql, sekcja 9;
-- dok. 11 §10.1a): prywatny kubełek client-forms z pustym wzorem ankiety ERGO Hestii (zabiegi a–h, Aneks nr 5 pkt 2).
-- Odczyt (= możliwość wygenerowania podpisanego URL sesją użytkownika) dla każdego aktywnego konta Strefy Klienta („tylko po
-- zalogowaniu” – poprawka po weryfikacji 21.12.2026): członek aktywnego salonu (właściciel w sesji aal2; pracownik bez TOTP – aal1,
-- z TOTP – aal2), właściciel konta pracodawcy z rejestracji (aal2), członek aktywnego zweryfikowanego organizatora (aal2), aktywna
-- osoba szukająca pracy – i personel; zawieszony salon, odebrany dostęp, zawieszona osoba szukająca pracy, sesja aal1 właściciela
-- albo organizatora, użytkownik bez konta i anon – bez odczytu. Bez polityk zapisu dla authenticated.
-- Dane wyłącznie przykładowe (example.com / .example).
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
-- liczba widocznych obiektów kubełka (RLS na storage.objects – jak przy podpisywaniu URL sesją użytkownika)
create function t.widzi(p_bucket text) returns bigint language sql as $$
  select count(*) from storage.objects where bucket_id = p_bucket
$$;
grant execute on function t.widzi(text) to anon, authenticated, service_role;

grant select, insert, update, delete on all tables in schema public to service_role;
grant usage on all sequences in schema public to service_role;
revoke update, delete, truncate on client_audit_log from service_role;

-- ===================== fikstury =====================
-- a = właścicielka salonu A, e1 = pracownica A bez TOTP, e2 = pracownica A z TOTP, r1 = pracownica A z odebranym dostępem,
-- s3 = właścicielka salonu C (zawieszony), d1 = właściciel konta pracodawcy D (rejestracja P1b), x1 = zalogowany bez konta,
-- j1 = osoba szukająca pracy (aktywna), j2 = osoba szukająca pracy (zawieszona), o1 = członek organizatora O (aktywny, zweryfikowany),
-- f1 = admin, f2 = agent
\set A '''aaaaaaaa-0000-0000-0000-000000000001'''
\set C '''cccccccc-0000-0000-0000-000000000001'''
\set D '''dddddddd-0000-0000-0000-000000000001'''
\set ua '''00000000-0000-0000-0000-00000000000a'''
\set ue1 '''00000000-0000-0000-0000-0000000000e1'''
\set ue2 '''00000000-0000-0000-0000-0000000000e2'''
\set ur1 '''00000000-0000-0000-0000-0000000000e3'''
\set us3 '''00000000-0000-0000-0000-0000000000a3'''
\set ud '''00000000-0000-0000-0000-0000000000d1'''
\set ux '''00000000-0000-0000-0000-0000000000b1'''
\set uj1 '''00000000-0000-0000-0000-0000000000c1'''
\set uj2 '''00000000-0000-0000-0000-0000000000c2'''
\set uo1 '''00000000-0000-0000-0000-0000000000c3'''
\set uf1 '''00000000-0000-0000-0000-0000000000f1'''
\set uf2 '''00000000-0000-0000-0000-0000000000f2'''
insert into auth.users values
 ('00000000-0000-0000-0000-00000000000a','ownera@example.com'), ('00000000-0000-0000-0000-0000000000e1','emp1@example.com'),
 ('00000000-0000-0000-0000-0000000000e2','emp2@example.com'),   ('00000000-0000-0000-0000-0000000000e3','emp3@example.com'),
 ('00000000-0000-0000-0000-0000000000a3','ownerc@example.com'), ('00000000-0000-0000-0000-0000000000d1','pracodawca1@example.com'),
 ('00000000-0000-0000-0000-0000000000b1','bezkonta@example.com'),
 ('00000000-0000-0000-0000-0000000000c1','szukam1@example.com'), ('00000000-0000-0000-0000-0000000000c2','szukam2@example.com'),
 ('00000000-0000-0000-0000-0000000000c3','org1@example.com'),
 ('00000000-0000-0000-0000-0000000000f1','admin@example.com'),  ('00000000-0000-0000-0000-0000000000f2','agent@example.com');
insert into admin_users(user_id, role) values ('00000000-0000-0000-0000-0000000000f1','admin'),('00000000-0000-0000-0000-0000000000f2','agent');
insert into client_accounts(id, display_name, nip, city) values
 (:A,'Salon Przykładowy A','9876543210','Kraków'), (:C,'Salon Przykładowy C','5555555555','Łódź');
-- polisa dowolnego produktu aktywuje konto (D-A); wzór jest dla każdego salonu, nie tylko z polisą OC
insert into client_policies(account_id, product, insurer, product_label, policy_number, status, valid_from, valid_to, published_at)
 select id, 'tax-protect','colonnade','Tax Protect','BP/2026/0001' || n || ' (przykład)','active','2026-01-01','2026-12-31',now()
   from (values (:A::uuid, 1), (:C::uuid, 3)) v(id, n);
select public.app_activate_client_account(:A, :uf1, 'ownera@example.com', t.h('tokA')) is not null;
select public.app_activate_client_account(:C, :uf1, 'ownerc@example.com', t.h('tokC')) is not null;
select public.app_accept_invitation(t.h('tokA'), :ua, 'ownera@example.com') is not null;
select public.app_accept_invitation(t.h('tokC'), :us3, 'ownerc@example.com') is not null;
select public.app_create_invitation(:A, :ua, 'emp1@example.com', 'employee', t.h('tokE1')) is not null;
select public.app_accept_invitation(t.h('tokE1'), :ue1, 'emp1@example.com') is not null;
select public.app_create_invitation(:A, :ua, 'emp2@example.com', 'employee', t.h('tokE2')) is not null;
select public.app_accept_invitation(t.h('tokE2'), :ue2, 'emp2@example.com') is not null;
select public.app_create_invitation(:A, :ua, 'emp3@example.com', 'employee', t.h('tokE3')) is not null;
select public.app_accept_invitation(t.h('tokE3'), :ur1, 'emp3@example.com') is not null;
insert into auth.mfa_factors(user_id, status) values (:ue2, 'verified');
update client_members set status = 'revoked', revoked_at = now() where account_id = :A and user_id = :ur1;
update client_accounts set status = 'suspended', suspended_at = now() where id = :C;
-- konto pracodawcy z rejestracji (P1b) – wprost, bo test dotyczy tylko odmowy
insert into client_accounts(id, kind, display_name, legal_name, nip, city, status, activated_at, employer_verified_at)
 values (:D, 'employer', 'Studio Przykładowe', 'Studio Przykładowe sp. z o.o.', '2223334443', 'Poznań', 'active', now(), now());
insert into client_members(account_id, user_id, role, status) values (:D, :ud, 'owner', 'active');
-- osoby szukające pracy (P1a) i organizator szkoleń – wprost (backend_only_guard dopuszcza postgres), bo test dotyczy tylko odczytu
insert into job_seekers(user_id, adult_confirmed, terms_version, notice_version) values
 (:uj1, true, 'reg-v1', 'iod-v1'), (:uj2, true, 'reg-v1', 'iod-v1');
update job_seekers set status = 'suspended', suspended_at = now() where user_id = :uj2;
insert into training_organizers(id, kind, display_name, legal_name, nip, city, status, verified_at, verified_by, terms_version) values
 ('eeeeeeee-0000-0000-0000-000000000001','firma','Organizator przykładowy','Organizator Przykładowy sp. z o.o.','5556667776','Kraków','active',now(),:uf1,'org-v1');
insert into organizer_members(organizer_id, user_id, role, status) values ('eeeeeeee-0000-0000-0000-000000000001', :uo1, 'owner', 'active');
-- obiekty: pusty wzór ankiety (client-forms) i dokument polisy salonu A bez wpisu w client_policy_documents (client-documents)
insert into storage.objects(bucket_id, name) values
 ('client-forms', 'oc-beauty/ankieta-oceny-ryzyka-wa50-003353-24-a.pdf'),
 ('client-documents', 'aaaaaaaa-0000-0000-0000-000000000001/00000000-0000-0000-0000-000000000000/x.pdf');

-- ===================== kubełek i polityki =====================
select t.eq('kubełek client-forms: prywatny, tylko PDF, 5 MB',
  (select public::text || ' ' || allowed_mime_types::text || ' ' || file_size_limit from storage.buckets where id = 'client-forms'),
  'false {application/pdf} 5242880');
select t.eq('polityki client-forms: tylko SELECT (2)',
  (select string_agg(policyname || ':' || cmd, ',' order by policyname) from pg_policies
    where schemaname = 'storage' and tablename = 'objects' and coalesce(qual, '') || coalesce(with_check, '') like '%client-forms%'),
  'client_forms_account_read:SELECT,client_forms_staff_read:SELECT');
select t.eq('polityki client-forms: tylko dla authenticated',
  (select bool_and(roles = '{authenticated}') from pg_policies
    where schemaname = 'storage' and tablename = 'objects' and coalesce(qual, '') || coalesce(with_check, '') like '%client-forms%'),
  true);
select t.eq('polityka członka nie czyta ukryte_zakladki (D44)',
  (select count(*) from pg_policies where coalesce(qual, '') like '%client-forms%' and coalesce(qual, '') like '%ukryte_zakladki%'), 0::bigint);

-- ===================== odczyt według sesji =====================
set role authenticated;
select t.as_user('00000000-0000-0000-0000-00000000000a', 'aal2');
select t.eq('właścicielka A (aal2): widzi wzór', t.widzi('client-forms'), 1::bigint);
select t.eq('właścicielka A (aal2): dokument polisy bez wpisu – niewidoczny', t.widzi('client-documents'), 0::bigint);
select t.as_user('00000000-0000-0000-0000-00000000000a', 'aal1');
select t.eq('właścicielka A (aal1, bez TOTP w sesji): nie widzi', t.widzi('client-forms'), 0::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000e1', 'aal1');
select t.eq('pracownica A bez TOTP (aal1): widzi wzór', t.widzi('client-forms'), 1::bigint);
select t.eq('pracownica A: dokumenty polis niewidoczne', t.widzi('client-documents'), 0::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000e2', 'aal1');
select t.eq('pracownica A z TOTP w sesji aal1: nie widzi', t.widzi('client-forms'), 0::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000e2', 'aal2');
select t.eq('pracownica A z TOTP (aal2): widzi wzór', t.widzi('client-forms'), 1::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000e3', 'aal2');
select t.eq('pracownica A z odebranym dostępem: nie widzi', t.widzi('client-forms'), 0::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000a3', 'aal2');
select t.eq('właścicielka zawieszonego salonu C: nie widzi', t.widzi('client-forms'), 0::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000d1', 'aal2');
select t.eq('właściciel konta pracodawcy D (rejestracja, aal2): widzi wzór', t.widzi('client-forms'), 1::bigint);
select t.eq('właściciel konta pracodawcy D: dokumenty polis niewidoczne', t.widzi('client-documents'), 0::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000d1', 'aal1');
select t.eq('właściciel konta pracodawcy D w sesji aal1: nie widzi', t.widzi('client-forms'), 0::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000c1', 'aal1');
select t.eq('osoba szukająca pracy (aktywna, aal1): widzi wzór', t.widzi('client-forms'), 1::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000c2', 'aal1');
select t.eq('osoba szukająca pracy (zawieszona): nie widzi', t.widzi('client-forms'), 0::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000c3', 'aal2');
select t.eq('członek organizatora (aktywny, zweryfikowany, aal2): widzi wzór', t.widzi('client-forms'), 1::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000c3', 'aal1');
select t.eq('członek organizatora w sesji aal1: nie widzi', t.widzi('client-forms'), 0::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000b1', 'aal2');
select t.eq('zalogowany bez konta: nie widzi', t.widzi('client-forms'), 0::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000f1', 'aal2');
select t.eq('admin (aal2): widzi wzór', t.widzi('client-forms'), 1::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000f2', 'aal1');
select t.eq('agent w sesji aal1: nie widzi (app_is_staff wymaga aal2)', t.widzi('client-forms'), 0::bigint);
select t.as_user('00000000-0000-0000-0000-0000000000f2', 'aal2');
select t.eq('agent (aal2): widzi wzór', t.widzi('client-forms'), 1::bigint);
-- zapis: brak polityk i grantów dla authenticated – wgrywa tylko serwer (service_role)
select t.as_user('00000000-0000-0000-0000-00000000000a', 'aal2');
select t.expect('właścicielka A: wgranie pliku do client-forms – odmowa',
  'insert into storage.objects(bucket_id, name) values (''client-forms'', ''oc-beauty/inny.pdf'')', '42501');
select t.expect('właścicielka A: podmiana wzoru – odmowa',
  'update storage.objects set name = ''oc-beauty/x.pdf'' where bucket_id = ''client-forms''', '42501');
reset role;
set role anon;
select t.expect('anon: brak odczytu storage.objects', 'select count(*) from storage.objects', '42501');
reset role;
select t.eq('obiekt wzoru bez zmian', (select string_agg(name, ',') from storage.objects where bucket_id = 'client-forms'),
  'oc-beauty/ankieta-oceny-ryzyka-wa50-003353-24-a.pdf');
