#!/usr/bin/env python3
"""Dokument do przejrzenia: potoczne nazwy zabiegów (00, Q15) z snippets/zabiegi-oc-beauty-nazwy-potoczne.json.
Uruchomienie: python3 gen_nazwy_potoczne.py [--check]"""
import html,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[2]/'docs/koncepcja'
CEL=R/'do-akceptacji/2026-12-26-Q15-nazwy-potoczne.html'
J=json.loads((R/'snippets/zabiegi-oc-beauty.json').read_text(encoding='utf-8'))
N=json.loads((R/'snippets/zabiegi-oc-beauty-nazwy-potoczne.json').read_text(encoding='utf-8'))
B=[(x['nazwa'],x['watpliwosc'],x['propozycja']) for x in N['do_decyzji']]; C=', '.join(N['poza_listami'])
obce=set(N['nazwy'])-{z['id'] for z in J['zabiegi']}
assert not obce,f'nieznane id zabiegu: {obce}'
D={z['id']:N['nazwy'].get(z['id'],[]) for z in J['zabiegi']}
Z=J['zabiegi']; e=html.escape
def listy(z):
    t=[]
    for p in z['pozycje']:
        l=p['lista']; s='ankieta' if l=='ankieta' else l.replace('lista-','nr ')
        if s not in t: t.append(s)
    return t
def grupa(z):
    l=listy(z)
    return 'Ankieta, wycena indywidualna (a–h)' if 'ankieta' in l else 'Lista nr 3 (podologia)' if 'nr 3' in l else 'Lista nr 1' if l==['nr 1'] else 'Lista nr 2' if l==['nr 2'] else 'Listy nr 1 i 2'
G={}
for z in Z: G.setdefault(grupa(z),[]).append(z)
KOL=['Lista nr 1','Listy nr 1 i 2','Lista nr 2','Lista nr 3 (podologia)','Ankieta, wycena indywidualna (a–h)']
assert set(G)==set(KOL),G.keys()
ile=sum(len(v) for v in D.values()); rozne=len({n for v in D.values() for n in v}); zn=sum(1 for v in D.values() if v)
H=['''<!doctype html><html lang="pl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Potoczne nazwy zabiegów – do akceptacji</title><style>
:root{--a:#2A3B68;--t:#1d2438;--l:#d5dbe8;--b:#f6f7fb;color-scheme:light}body{margin:0;background:#fff;color:var(--t);font:16px/1.55 system-ui,sans-serif}main{max-width:980px;margin:auto;padding:32px 20px 80px}
h1{font-size:32px;line-height:1.2;color:var(--a);margin:0 0 12px}h2{font-size:22px;color:var(--a);margin:44px 0 8px}h3{font-size:18px;margin:32px 0 4px}p{max-width:72ch}table{border-collapse:collapse;width:100%}
th,td{text-align:left;vertical-align:top;padding:9px 12px 9px 0;border-bottom:1px solid var(--l)}th{font-size:14px;color:var(--a)}td:first-child{width:38%;font-weight:600}.b td:first-child{width:28%}.b td:last-child{width:27%}
@media(max-width:640px){thead{display:none}tr{display:block;padding:10px 0;border-bottom:1px solid var(--l)}td,td:first-child,.b td:first-child,.b td:last-child{display:block;width:auto;border:0;padding:2px 0}}</style><main>
<h1>Potoczne nazwy zabiegów w wyszukiwarce</h1>''',
f'<p>Po wpisaniu nazwy potocznej wyszukiwarka pokaże zabieg z listy programu pod jego oficjalną nazwą. Nazwa potoczna nie pojawi się na stronie. Lista ma {rozne} nazw dla {zn} ze 141 zabiegów; pozostałe {141-zn} nie mają nazwy potocznej innej niż oficjalna.</p><p>Jeśli nazwa pasuje do kilku zabiegów, jest przy każdym z nich. Wtedy w wynikach widać wszystkie listy, na których zabieg się znajduje.</p>',
'<h2>1. Do decyzji: nazwy niejednoznaczne</h2><p>Tych nazw nie ma w spisie poniżej, z wyjątkiem nazw handlowych i warkoczyków afrykańskich.</p><table class="b"><thead><tr><th>Nazwa</th><th>Dlaczego jest wątpliwość</th><th>Propozycja</th></tr></thead><tbody>']
H+=[f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a,b,c in B]
H.append(f'</tbody></table><h2>2. Popularne usługi, których nie ma na żadnej liście</h2><p>Wyszukiwarka nie znajdzie dla nich zabiegu i odeśle do doradcy: {e(C)}.</p><h2>3. Spis nazw do akceptacji</h2>')
for k in KOL:
    zs=[z for z in G[k] if D[z['id']]]
    H.append(f'<h3>{k}</h3><table><thead><tr><th>Zabieg na liście programu</th><th>Znajdzie się też po wpisaniu</th></tr></thead><tbody>'+''.join(f'<tr><td>{e(z["nazwa"])}</td><td>{e(", ".join(D[z["id"]]))}</td></tr>' for z in zs)+'</tbody></table>')
b=[z['nazwa'] for z in Z if not D[z['id']]]
H.append('<h3>Bez nazwy potocznej</h3><p>'+e('; '.join(b))+'.</p></main></html>')
T='\n'.join(H)+'\n'
if '--check' in sys.argv:
    ok=CEL.exists() and CEL.read_text(encoding='utf-8')==T
    print('gen_nazwy_potoczne: '+('aktualne' if ok else 'NIEAKTUALNE')); sys.exit(0 if ok else 1)
CEL.write_text(T,encoding='utf-8'); print('zapisano',CEL.name,rozne,'nazw,',zn,'zabiegów')
