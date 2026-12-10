"""Render signed estimates and return rates from the scored table."""
import csv
from pathlib import Path
with open('population.csv') as f:rows={(r['world'],r['wiring'],r['v']):r for r in csv.DictReader(f)}
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 590" width="980" height="590">',
   '<title>Routing corrects physical line bias. Reference noise also changes record recovery.</title>',
   '<rect width="980" height="590" fill="#f6f8fb"/>']
ink='#192f47';teal='#007064';rust='#b74526';blue='#456a97'
def label(x,y,t,k=16,c=ink,b=False,anchor='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{k}" font-weight="{700 if b else 400}" fill="{c}" text-anchor="{anchor}">{t}</text>')
def box(x,y,w,h,c):
    s.append(f'<rect x="{x}" y="{y}" width="{w:.4f}" height="{h}" fill="{c}"/>')
label(32,39,'Which losses can a private key correct?',26,b=True)
label(32,72,'Wrong reports per 100 admitted specimens at full reference visibility',17)
for x,t,c in [(34,'Actual',teal),(180,'Estimated',rust)]:
    box(x,94,20,14,c);label(x+30,107,t,16,b=True)
for j,(p,w,name) in enumerate([('biased','direct','Direct wiring'),('biased','keyed','Keyed, loss on wire'),('logical','keyed','Keyed, loss on label')]):
    y=130+64*j
    label(32,y+29,name,17,b=True)
    for i,(key,color) in enumerate([('wrong',teal),('estimated',rust)]):
        value=float(rows[p,w,'1'][key])*100
        top=y+i*23
        box(275,top,560,16,'#dde5ee')
        box(275,top,value*140,16,color)
        label(284+value*140,top+14,('%.3f'%value).rstrip('0').rstrip('.')+'%',15,color,True)
box(32,326,915,1,'#b5c3d3')
label(32,363,'The recovery forecast failed when the reference was noisy',22,b=True)
label(32,393,'Chance of restoring the clock sector on linked, damaged records',16)
for x,t in [(30,'Reference visibility'),(440,'Forecast'),(658,'Simulated'),(902,'Difference')]:
    label(x,430,t,15,b=True,anchor='start' if x==30 else 'end')
for j,v in enumerate(['1','1/2','1/4','0']):
    y=461+30*j
    a=float(rows['linked_D','direct','1']['recovery'])
    b=float(rows['linked_D','direct',v]['recovery'])
    for x,t,c in [(30,v,ink),(440,'%.3f%%'%(a*100),blue),(658,'%.3f%%'%(b*100),teal),(902,('%+.3f pp'%((b-a)*100)) if j else '0.000 pp',rust)]:
        label(x,y,t,16,c,True,'start' if x==30 else 'end')
label(32,578,'pp = percentage points. The last row uses a completely uncorrelated reference.',14)
Path('routing.svg').write_text('\n'.join(s+['</svg>','']))
