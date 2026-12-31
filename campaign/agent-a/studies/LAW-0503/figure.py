ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="495" font-family="DejaVu Sans,sans-serif"><title>All orientations and reduced propagation errors.</title><rect width="1120" height="495" fill="#f9fbfa"/>']
def line(x,y,u,v,c=grid,w=1):
    z.append(f'<path d="M{x:.3f} {y:.3f}L{u:.3f} {v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def label(x,y,s,size=14,c=ink,a='start',b=400):
    z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def dot(x,y,c,r):
    z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def curve(vals,c):
    pts=' '.join('%.3f,%.3f'%xy for xy in vals)
    z.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"/>')
from math import log10
label(50,43,'Can the axes hide the effect?',22,ink,'start',700)
label(50,75,'Lower bound on conflict with at least one directional limit',15,gray)
x=lambda t:70+420*(log10(t)+.25)/6.25
for t,v in [(1,'1×'),(10,'10×'),(100,'100×'),(1000,'1k×'),(10000,'10k×'),(100000,'100k×'),(1e6,'1M×')]:
    line(x(t),108,x(t),371,ink if t==1 else grid)
    label(x(t),397,v,13,gray,'middle')
from pathlib import Path
vals=[float(l.split('min peak/limit ')[1].split()[0]) for l in Path('sky.log').read_text().splitlines() if 'min peak/limit' in l]
for j,(lab,t) in enumerate(zip(['27 spectropolarimetry limits','With lower harmonics','36 broadband sources','With lower harmonics'],vals)):
    y=151+j*63
    label(x(1)+6,y-14,lab,14,ink)
    line(x(1),y,x(t),y,red,5)
    dot(x(t),y,red,5)
    label(x(t)+10,y+5,f'{t:,.0f}×',14,red,'start',600)
label(50,449,'Ratios to published bounds, not standard deviations.',15,gray)
line(561,26,561,469)
label(608,43,'What reversing the moves buys',22,ink,'start',700)
label(608,75,'Leading absolute phase-speed error on a body diagonal',15,gray)
X=lambda t:663+382*(t+3)/2
Y=lambda t:367-(t+14)*17
for t in [-14,-11,-8,-5,-2]:
    line(663,Y(t),1045,Y(t))
    label(650,Y(t)+5,'10^'+str(t),13,gray,'end')
for t in [-3,-2,-1]:
    label(X(t),394,str(10**t),14,gray,'middle')
for coef,power,col,lab,dy in [(1/(2*27**.5),1,red,'One pass',-14),(1/18,2,'#1c64a6','Symmetric double pass',33),(13/270,4,teal,'Balanced 12-step advance',40)]:
    curve([(X(t),Y(log10(coef)+power*t)) for t in [-3,-1]],col)
    label(683,Y(log10(coef)-power*2.9)+dy if power<4 else 370,lab,14,col,'start',600)
label(846,449,'Wave number × pitch',15,gray,'middle')
open('test.svg','w').write('\n'.join(z+['</svg>'])+'\n')
