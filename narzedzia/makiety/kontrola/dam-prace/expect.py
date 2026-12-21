import pathlib
REPO = str(pathlib.Path(__file__).resolve().parents[4])  # katalog główny repozytorium
import json, unicodedata, re
d=json.load(open(REPO + '/docs/koncepcja/snippets/zabiegi-oc-beauty.json',encoding='utf-8'))
def norm(s):
    s=s.lower().replace('ł','l'); s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if not unicodedata.combining(c)); return re.sub(r'\s+',' ',s).strip()
out={}
# nazwa i – przy wyjątku Q4 – brzmienie z PDF (pozycje[].nazwa_pdf: „Metaterapia” → „Mezoterapia”); lista nr 3 – Q1 z 18.11.2026;
# pozycje a–h (Q5 a, 21.12.2026): nazwa = brzmienie Aneksu nr 5, szukane też po dawnych brzmieniach – nazwa_crm (CRM) i dawne_nazwy
def tekst(z):
    aliasy = ([z['nazwa_crm']] if 'nazwa_crm' in z else []) + z.get('dawne_nazwy', [])
    return ' '.join([z['nazwa']] + [p['nazwa_pdf'] for p in z['pozycje'] if 'nazwa_pdf' in p] + [a for a in aliasy if a != z['nazwa']])
for q in ['wlos','WŁOS','lozysk','łożysk','Masaz','fotoodmladzanie','rzes','RZĘS','rzęs','mezo','peeling','żel','zel','ŁUSZCZ','luszcz','laser','pazn','Paznokc','  tatu  ','xyzxyz','g1-17','oczyszczanie twarzy','ń','ó','metaterapia','podolog','hifu','toksyna','zabiegi z użyciem toksyny','laserami','laserem ablacyjnym','osocza','plasma']:
    t=norm(q); hits=[z['id'] for z in d['zabiegi'] if t in norm(tekst(z))] if t else [z['id'] for z in d['zabiegi']]
    out[q]=hits
json.dump(out,open(pathlib.Path(__file__).resolve().with_name('expect.json'),'w'),ensure_ascii=False,indent=0)
for k,v in out.items(): print(repr(k),len(v),v[:8])
