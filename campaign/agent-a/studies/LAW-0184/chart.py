from pathlib import Path
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="408" viewBox="0 0 1060 408"><title>Carrier and field response to hopping, and conditional impulse predictions</title><rect width="100%" height="100%" fill="#f7f9fc"/>']
ink='#162d42';grey='#466479';teal='#00796e';orange='#b3481f'
def lab(x,y,t,n=15,c=ink,w=400,align='start'):
    svg.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{n}" font-weight="{w}" font-family="DejaVu Sans, sans-serif" text-anchor="{align}">{t}</text>')
def line(x,y,X,Y,c='#d3dee7',w=1):
    svg.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):svg.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
line(529,22,529,383)
lab(27,41,'One hopping rate changes',23,ink,700)
lab(27,71,'Change in the y minus z energy difference',16,grey)
lab(27,96,'3D charge, h = .8 → 1.2, mixed momenta',15,grey)
lab(551,41,'A sharper impulse prediction',23,ink,700)
lab(551,71,'Response one unit after a pulse',16,grey)
lab(551,96,'Prior film with 2D charge motion',15,grey)
x=lambda q:172+q*1250
for j in [-.05,0,.05,.10,.15,.20,.25]:
    line(x(j),130,x(j),300,grey if j==0 else '#d3dee7')
    lab(x(j),323,f'{j:.2f}',13,grey,400,'middle')
a,b=Path('mobile/paired.log').read_text().splitlines()[-2:]
for i,y,t,c in [(0,166,'Charge',teal),(2,252,'Field',orange)]:
    val=float(a.split()[4+i]);e=float(b.split()[1+i])
    lab(25,y+5,t,15,c,700)
    line(x(val-e),y,x(val+e),y,c,4);dot(x(val),y,c)
    lab(x(val),y+28,f'{val:.4f} ± {e:.4f}',14,c,600,'middle')
lab(25,368,'Paired estimates with block errors',15,grey)
X=lambda q:648+q*1140
for j in [0,.1,.2,.3]:
    line(X(j),130,X(j),300)
    lab(X(j),323,f'{j:.1f}',13,grey,400,'middle')
for y,t,lo,hi,c in [(149,'Prior T24',.07014,.28444,grey),(214,'New T24',.21125,.25588,teal),(279,'New T36',.18437,.26077,teal)]:
    lab(548,y+5,t,15,c,600)
    if c!=grey:line(X(lo),y,X(hi),y,c,6)
    dot(X(lo),y,c);dot(X(hi),y,c)
    for v in (lo,hi):lab(X(v),y-12,f'{v:.3f}',13,c,600,'middle')
lab(551,368,'Prior dots are examples. Bars are conditional bounds.',15,grey)
print(''.join(svg)+'</svg>')
