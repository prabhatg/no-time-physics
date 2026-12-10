"""Plot the exact-reader comparison from the measured branch table."""
import csv
from pathlib import Path
with open('results.csv') as f:
    rows={(r['policy'],r['truth']):r for r in csv.DictReader(f)}
ink='#162f48'
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 445" width="980" height="445">',
   '<title>Labels on damaged records when the reader reaches the right or wrong memory</title>',
   '<rect width="980" height="445" fill="#f6f8fa"/>']
def label(x,y,t,k=16,c=ink,b=False,anchor='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{k}" font-weight="{700 if b else 400}" fill="{c}" text-anchor="{anchor}">{t}</text>')
def box(x,y,w,h,c):
    s.append(f'<rect x="{x}" y="{y}" width="{w:.4f}" height="{h}" fill="{c}"/>')
ok,wrong,silent='#006b61','#b74427','#d4dfe9'
label(32,43,'The same reach can deliver a different record',27,b=True)
label(32,75,'Outcome on damaged records per 100 admitted full-load specimens',17)
for x,t,c in [(34,'Correct',ok),(190,'Wrong',wrong),(334,'Abstain',silent)]:
    box(x,100,20,15,c);label(x+30,114,t,16,b=True)
for x,t in [(706,'Correct'),(812,'Wrong'),(944,'Abstain')]:
    label(x,150,t,15,b=True,anchor='end')
for j,(name,p) in enumerate([('10 marks · two labels','base3'),('13 marks · linked','linked'),('13 marks · substitute','substitute')]):
    r=rows[p,'D'];values=[float(r['D']),float(r['I'])+float(r['S']),float(r['abstain'])]
    y=167+63*j
    label(32,y+22,name,16,b=True)
    x=244
    for v,c,t in zip(values,[ok,wrong,silent],[706,812,944]):
        box(x,y,360*v,31,c);x+=360*v
        label(t,y+22,('%.3f'%(100*v)).rstrip('0').rstrip('.')+'%',16,c if c!=silent else ink,True,'end')
box(32,357,913,1,'#afc0cf')
label(32,392,'The substitute passes the intact and slip controls. On damage, two of every three calls fail.',17,b=True)
label(32,420,'The short reader has no damage label. Its 40% wrong-call rate uses the strongest two-history setting.',15)
Path('reach.svg').write_text('\n'.join(s+['</svg>','']))
