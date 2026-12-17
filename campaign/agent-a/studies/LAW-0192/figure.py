import csv
from fractions import Fraction as F
rows=list(csv.DictReader(open('current/levels.csv')))
def mark(x,y,s,size=15,color='#354961',weight=400,anchor='start'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>')
print('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="385" viewBox="0 0 900 385" font-family="DejaVu Sans,sans-serif"><rect width="900" height="385" fill="#fafbfd"/>')
blue='#155e86';red='#ac3a27'
mark(28,38,'Two tests of a shared response',24,'#16243a',700)
mark(28,64,'Finite models  /  certified intervals  /  no map between the two systems',15)
for x in [22,460]:
    print(f'<rect x="{x}" y="88" width="418" height="275" rx="10" fill="white" stroke="#d5dfe7"/>')
mark(42,119,'Cavity  ·  moving gap / target',18,blue,700)
mark(42,145,'Each dot is one coupling at P = 2.',14)
for j,L in enumerate([16,32,48,64]):
    y=175+36*j
    mark(42,y+5,'L = '+str(L),14)
    for r in rows:
        if int(r['L'])==L and r['rule']=='live' and r['P']=='2':
            v=(F(r['ratioLo'])+F(r['ratioHi']))/2
            print(f'<circle cx="{137+128*float(v-1):.3f}" cy="{y+(-4 if r["invH"]=="4" else 4)}" r="4" fill="{blue}"/>')
for k in [1,2,3]:
    x=137+128*(k-1)
    print(f'<path d="M{x} 157v139" stroke="{red if k==1 else "#c7d5db"}" stroke-dasharray="3 3"/>')
    mark(x,316,str(k),14,anchor='middle')
mark(42,342,'All eight gaps exceed twice the target.',14,red,700)
mark(480,119,'Order  ·  signed response ratio',18,blue,700)
mark(480,145,'Four circuits on one 1,024-event sample.',14)
def x(v):return 570+465*(v+5.8)
for v in [-5.8,-5.6,-5.4,-5.2]:
    print(f'<path d="M{x(v):.2f} 157v139" stroke="#c7d5db" stroke-dasharray="3 3"/>')
    mark(round(x(v)),316,str(v),14,anchor='middle')
for y,a,b,name in [(202,-5.36,-5.26,'f = 0'),(268,-5.75,-5.63,'f = 1.3')]:
    mark(480,y+5,name,14)
    print(f'<path d="M{x(a):.2f} {y}H{x(b):.2f}" stroke="{blue}" stroke-width="9"/>')
    mark(round(x((a+b)/2)),y-16,f'[{a}, {b}]',14,blue,700,'middle')
mark(480,342,'Independent port gains cancel in the ratio.',14,blue,700)
print('</svg>')
