"""Render the central matched comparisons without external dependencies."""
import csv
from pathlib import Path
from html import escape


def index(name):
    with open(name+'.csv', newline='') as f:
        return {r['id']: r for r in csv.DictReader(f)}


results, truth = index('results'), index('truth')
central = {r['kind']: r for r in results.values()
           if r['q'] == '180000' and r['lost'] == 'none' and r['k0'] == r['k1'] == '0'}
selected = [('one_dump', 'One shunt'), ('five_back', 'Five reverse steps'),
            ('five_warm', 'Five warm forward steps')]
rows = [central[k] for k,_ in selected]
assert {truth[r['id']]['work'] for r in rows} == {'179980'}
assert {r['b'] for r in rows} == {'20'}
ink, muted, teal, red = '#112f43', '#4d6572', '#006e70', '#a9381b'
lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="524" viewBox="0 0 1100 524">',
         '<title>Same work and heat, different signed clock readings</title>',
         '<desc>Five reverse steps and five warm forward steps leave identical records, including both heat readings. The signed clock advances are 2990 and 3000.</desc>',
         '<rect width="1100" height="524" fill="#fbfcfb"/>',
         '<g font-family="DejaVu Sans, sans-serif">']


def label(x, y, s, size=18, color=ink, weight=400, anchor='start'):
    lines.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>')


def rule(x, y, x1, y1, color='#cfdbde', sw=1):
    lines.append(f'<path d="M{x},{y} L{x1},{y1}" stroke="{color}" stroke-width="{sw}"/>')


def px(v):
    return 607+(v-2990)*42


label(35,38,'T613   /   SIMULATED CLOCK READINGS',15,teal,700)
label(35,83,'The same work and heat can hide ten ticks',34,ink,700)
label(35,120,'All three runs deliver 179,980 units of work and 20 units of heat. The store begins and ends empty.',18,muted)
for x, name in [(35,'Intervention'),(315,'Disposal'),(445,'Friction'),(607,'Signed reading Y  (ticks)')]:
    label(x,172,name,17,ink,700)
rule(35,187,1065,187)
lines.append('<rect x="26" y="260" width="1048" height="140" fill="#e7f4f1" rx="9"/>')
for v in range(2990,3001,2):
    rule(px(v),205,px(v),400)
    label(px(v),426,f'{v:,}',16,muted,400,'middle')
for idx, ((_, name), r) in enumerate(zip(selected,rows)):
    y = 225+idx*70
    val = int(r['y'])
    label(35,y+6,name,18,ink,700 if idx else 400)
    label(350,y+6,r['j'],20,ink,400,'middle')
    label(475,y+6,truth[r['id']]['friction'],20,ink,400,'middle')
    rule(px(2990),y,px(3000),y,'#b4c7cb')
    col = (muted,red,teal)[idx]
    lines.append(f'<circle cx="{px(val)}" cy="{y}" r="8" fill="{col}"/>')
    left = val >= 2996
    label(px(val)+(-15 if left else 15),y-10,f'{val:,}',21,col,700,'end' if left else 'start')
rule(35,453,1065,453)
label(35,485,'The highlighted pair matches on every input to the instrument. A ±3 tick estimate cannot fit both.',18,ink,700)
lines.extend(['</g>', '</svg>'])
Path('heat.svg').write_text('\n'.join(lines)+'\n')
