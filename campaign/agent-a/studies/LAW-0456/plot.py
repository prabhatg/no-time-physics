"""Plot model-conditional results without smoothing the tested cases."""
from pathlib import Path
lump=[[float(x) for x in l.split()[-8:]] for l in Path('lump.log').read_text().splitlines() if l.startswith('eps ')]
spin=[l for l in Path('bench.log').read_text().splitlines() if l.startswith(('Xe129-H','Xe131-H','He-H','Xe129-Xe131'))]
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="556" viewBox="0 0 1120 556">','<rect width="1120" height="556" fill="#f7f9fb"/>']
ink='#142d48'
teal='#00776d'
red='#b94625'
def txt(x,y,w,n=16,col=ink,b=400,align='start'):
    s.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-family="DejaVu Sans,sans-serif" font-size="{n}" fill="{col}" font-weight="{b}">{w}</text>')
def line(x,y,a,b,c='#c5d2dc',t=1):
    s.append(f'<path d="M{x:.2f} {y:.2f} L{a:.2f} {b:.2f}" stroke="{c}" stroke-width="{t}"/>')
def dot(x,y,c,r=7):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}" stroke="white"/>')
txt(32,46,'Two tests of opposing rotations',30,ink,700)
txt(32,82,'A finite lump can bind even when the spin signal cancels at its surface.',19)
line(537,125,537,497)
txt(32,137,'Binding in the rotating lump',22,ink,700)
txt(32,172,'Energy per charge in units of μ',16)
for y in [1,1.05,1.1,1.15,1.2,1.25]:
    h=429-(y-1)*920
    line(91,h,499,h)
    txt(80,h+5,f'{y:.2f}',15,ink,400,'end')
f=429-(1.5**.5-1)*920
line(91,f,499,f,red,2)
txt(96,f-8,'Free particles',15,red,700)
for t,w,q,e,v,*rest in lump:
    dot(91+t*408,429-(v-1)*920,teal if v<1.5**.5 else red)
for i in range(6):
    txt(91+i*81.6,455,f'{i/5:.1f}',15,ink,400,'middle')
txt(295,488,'Frequency parameter ε',17,ink,400,'middle')
txt(567,137,'Choosing two spin measurements',22,ink,700)
txt(567,172,'Signed differential frequency in nHz, imposed lock',16)
X=lambda x:734+(x+5)*55
for i in range(-5,2):
    line(X(i),190,X(i),431,ink if not i else '#c5d2dc')
    txt(X(i),456,str(i),15,ink,400,'middle')
for k,(row,name) in enumerate(zip(spin,['Xe-129 / H','Xe-129 / He-3','Xe-131 / H','He-3 / H','Xe-129 / Xe-131'])):
    y=214+48*k
    vals=[float(x) for x in row.split('raw nHz ')[1].split(' min_abs')[0].split()]
    txt(567,y+6,name,16,ink,700 if k<2 else 400)
    line(X(min(vals)),y,X(max(vals)),y,teal,3)
    for v in vals:
        dot(X(v),y,teal if k<2 else '#5c7191',5)
txt(567,488,'Dots give alternative nuclear projections.',16)
txt(32,532,'Four energies below threshold among seven computed profiles. Sensor projections are forecasts. No data collected.',16)
Path('response.svg').write_text('\n'.join(s+['</svg>'])+'\n')
