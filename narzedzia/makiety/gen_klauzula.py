"""Generuje HTML klauzuli ochrony prawnej z snippets/klauzula-ochrona-prawna.json
i wstawia go między znaczniki <!-- gen:klauzula --> … <!-- /gen:klauzula --> w podanych plikach.
Użycie: python3 -I gen_klauzula.py JSON PLIK_HTML [INDENT] [--check]
--check: nic nie zapisuje, kończy się kodem 1, gdy blok w pliku różni się od wygenerowanego.
Dziś: strefa/panel.html (wcięcie domyślne); w makieta-v3.html blok gen:klauzula odświeża gen_kalkulator_dane.py.
Stopka okna klauzuli (.klauzula-foot, tekst pisany ręcznie): limit ochrony prawnej w <span data-gen="op-limit"> – kwota z taryfa-oc-beauty.json
(oc_taryfa.wypelnij_data_gen; 00, Q8 – decyzja zleceniodawcy z 22.12.2026), dopłata sprawdzana z taryfą; blok klauzuli bez limitu (D30).
Polska typografia (twarde spacje) przy wypisywaniu HTML – typografia.esc(), ta sama funkcja co w gen_kalkulator_dane.py
i gen_oc_beauty.py; JSON i brzmienie bez zmian (raport 16, 3.1)."""
import json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import typografia  # noqa: E402
import oc_taryfa as ot  # noqa: E402

check = '--check' in sys.argv
args = [a for a in sys.argv[1:] if a != '--check']
src, target = args[0], args[1]
ind = args[2] if len(args) > 2 else '    '
d = json.load(open(src, encoding='utf-8'))
e = typografia.esc
out = [f'{ind}<p class="klauzula-tytul">{e(d["tytul"])}</p>', f'{ind}<ol>']
for p in d['punkty']:
    if p.get('wyliczenie'):
        out.append(f'{ind}  <li>{e(p["tekst"])}')
        out.append(f'{ind}    <ul>')
        out += [f'{ind}      <li>{e(x)}</li>' for x in p['wyliczenie']]
        out.append(f'{ind}    </ul>')
        out.append(f'{ind}  </li>')
    else:
        out.append(f'{ind}  <li>{e(p["tekst"])}</li>')
out.append(f'{ind}</ol>')
block = '\n'.join(out)
s = open(target, encoding='utf-8').read()
pat = re.compile(r'(<!-- gen:klauzula -->\n).*?(<!-- /gen:klauzula -->)', re.S)
assert len(pat.findall(s)) == 1, 'oczekiwano dokładnie jednej pary znaczników'
new = pat.sub(lambda m: m.group(1) + block + '\n' + m.group(2), s)
new = ot.wypelnij_data_gen(new, {'op-limit': 1})
OP = ot.T['ochrona_prawna']
assert d['skladka_dodatkowa_zl_rocznie'] == OP['skladka'], 'dopłata za klauzulę: klauzula-ochrona-prawna.json ≠ taryfa-oc-beauty.json'
stopka = re.search(r'<div class="klauzula-foot">.*?</div>', new, re.S)
assert stopka and 'Dopłata: %s rocznie. Limit:&nbsp;<span data-gen="op-limit">%s</span>.' % tuple(ot.zl(OP[k]).replace(ot.NB, '&nbsp;') for k in ('skladka', 'limit')) in stopka.group(0), \
    'Q8: stopka okna klauzuli bez dopłaty albo limitu z taryfy (taryfa-oc-beauty.json → ochrona_prawna)'
assert ot.LIMIT_OP not in block.replace('&nbsp;', ' '), 'Q8, D30: limit dopisany do dosłownej treści klauzuli'
if check:
    print('OK' if new == s else 'RÓŻNICA – uruchom bez --check')
    sys.exit(0 if new == s else 1)
s = new
open(target, 'w', encoding='utf-8').write(s)
print('OK', target, len(out), 'linii')
