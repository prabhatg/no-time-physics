"""Deterministic figure. Source data are records.csv and results.csv."""
import csv
from pathlib import Path
from html import escape
rs=list(csv.DictReader(open('results.csv')))
measured={r['id']:r for r in csv.DictReader(open('records.csv'))}
p={r['kind']:measured[r['id']] for r in rs if r['boundary']=='material' and r['zero']=='0' and r['lost']=='0'}
ink='#122d46'
teal='#09776c'
rust='#b74d23'
grey='#50677b'
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 570" width="1020" height="570">',
   '<title>Where the two missing-count histories separate</title>',
   '<desc>Both Y counters finish thirty ticks short. Their first contacts differ by fifteen ticks and three hundred storage units. A separate graph compares the balance prediction to the quiet prediction.</desc>',
   '<rect width="1020" height="570" fill="#f6f8fa"/><g font-family="DejaVu Sans,sans-serif">']
def text(x,y,msg,size=16,color=ink,bold=False,anchor='start'):
    s.append(f'<text x="{x}" y="{y}" fill="{color}" font-weight="{700 if bold else 400}" font-size="{size}" text-anchor="{anchor}">{escape(str(msg))}</text>')
def rect(x,y,w,h,c):
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="3"/>')
text(38,48,'The intermediate record separates two identical endings',27,ink,True)
text(38,82,'Simulated Y counter   /   3,000 nominal advances per cell   /   zero meter offset',16,grey)
rect(34,110,952,198,'#ffffff')
for x,m in [(55,'Where packets stop'),(320,'Y shortfall at M'),(559,'Y shortfall at F'),(812,'Stored at M')]:
    text(x,144,m,16,ink,True)
for j,(kind,title,c) in enumerate([('steady_Y','Across both cells',teal),('late_Y','Second cell only',rust)]):
    row=p[kind]
    y=198+66*j
    text(55,y,title,18,c,True)
    for x,amt in [(320,3000-int(row['my'])),(559,6000-int(row['fy']))]:
        rect(x,y-19,140,20,'#eef2f6')
        rect(x,y-19,140*amt/30,20,c)
        text(x+152,y,amt,18,ink,True)
    text(813,y,row['mk']+' units',18,c,True)
text(38,353,'Exact Y predictions on the 84 complete records',22,ink,True)
for j,(key,title,color) in enumerate([('error','Energy balance',teal),('blind_error','Quiet calibration',grey)]):
    n=sum(r[key]=='0' for r in rs)
    y=402+48*j
    text(38,y,title,17)
    rect(248,y-20,588,24,'#dee6ec')
    rect(248,y-20,n*7,24,color)
    text(860,y,f'{n} / 84',18,ink,True)
text(38,506,'Nine balance errors. In each, 300 units returned from outside the meter, adding 15 Y ticks.',17,rust,True)
text(38,539,'The other 84 issued preparations lost their intermediate copy. Neither rule gave a prediction.',16,grey)
Path('contact.svg').write_text('\n'.join(s+['</g></svg>'])+'\n')
