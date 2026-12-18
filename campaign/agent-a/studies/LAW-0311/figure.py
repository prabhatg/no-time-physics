from pathlib import Path
from math import log,exp
l=[x.split() for x in Path('memory.log').read_text().splitlines() if x.startswith('rep fast')]
curves={int(r[4]):(float(r[5].strip('[')),float(r[8]),float(r[9].strip('['))) for r in l}
print('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="412" viewBox="0 0 960 412"><title>Predicted color force ratios and measured readout error</title><rect width="960" height="412" fill="#fcfcfb"/>')
def label(x,y,s,size=14,c='#172f40',anchor='middle'):
    print(f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="{size}" fill="{c}" text-anchor="{anchor}">{s}</text>')
def line(points,c='#d3dce2',w=1):
    d=' '.join(f'{x:.2f},{y:.2f}' for x,y in points)
    print(f'<polyline points="{d}" stroke="{c}" stroke-width="{w}" fill="none"/>')
label(251,32,'A common color process',21)
label(722,32,'Binary error on the signed field',21)
label(251,58,'Force relative to the fundamental',15)
label(722,58,'Median error of the optimized linear reader',15)
colors=['#126c73','#b43f25','#54448d']
for i in range(6):
    y=310-42*i
    line([(62,y),(444,y)])
    label(53,y+5,f'{i/2:g}',13,anchor='end')
for i in range(5):label(62+382*i/4,331,str(5*i))
for i,j in enumerate([8,6,3]):
    a,b,w=curves[j]
    def f(x):
        u=(1-w)*exp(-a*x);v=w*exp(-b*x)
        return (a*u+b*v)/(u+v)
    line([(62+382*k/400,310-84*f(k/20)) for k in range(401)],colors[i],3)
    label(120+130*i,86,['Octet','Sextet','Triplet'][i],15,colors[i])
label(250,358,'Width in model units')
r=[list(map(float,x.split()[-10:])) for x in Path('fits.log').read_text().splitlines() if x.startswith('read n')]
X=lambda u:540+(u-5)*54
Y=lambda u:310-210*log(u/.001)/log(40)
for u in [.001,.002,.005,.01,.02,.04]:
    line([(540,Y(u)),(891,Y(u))])
    label(534,Y(u)+5,str(u),13,anchor='end')
for j in range(6,12):label(X(j),331,str(j))
for j in range(2):
    pts=[(X(row[0]),Y(row[7+j])) for row in r]
    line(pts,colors[j],3)
    for x,y in pts:print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{colors[j]}"/>')
    label(615+177*j,86,['Unit cost','Logarithmic cost'][j],15,colors[j])
label(720,358,'Diamond height in density units')
label(480,394,'The color model uses supplied rows. Each readout point summarizes four or eight independent orders.',14)
print('</svg>')
