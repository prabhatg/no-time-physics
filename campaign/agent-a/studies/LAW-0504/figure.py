ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="495" font-family="DejaVu Sans,sans-serif"><title>Calculated speed deficit and a real-pair count test.</title><rect width="1120" height="495" fill="#f9fbfa"/>']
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
from pathlib import Path
label(44,46,"Can a collective photon keep up?",22,ink,'start',700)
label(44,77,"Speed deficit at fixed charged-matter slope",15,gray)
X=lambda t:64+412*(log10(t)+12)/11
for i in [-12,-10,-8,-6,-4,-2]:
    line(X(10**i),112,X(10**i),370)
    label(X(10**i),395,'10^'+str(i),12,gray,'middle')
for i,(name,t) in enumerate([('LEP soft-emission bound',1.2e-11),('Floor with measured charge',4.47749e-5),('Fixed cubic state',.00483342)]):
    y=154+i*93
    c=teal if i==0 else red
    label(64,y-14,name,15,ink,'start',600)
    line(64,y,X(t),y,c,5)
    dot(X(t),y,c,6)
    label(X(t)+12,y+5,'%.2g'%t,14,c)
label(44,440,'The floor allows extra species with nonnegative electric excess.',14,gray)
label(44,464,'The cubic state uses an electron gap and Planck hopping.',14,gray)
line(548,32,548,467)
label(585,46,"How many fermion states would fit?",22,ink,'start',700)
label(585,77,"FIRAS minimum count per momentum, starting at 68 GHz",15,gray)
a=[tuple(map(float,l.split()[1:3])) for l in Path("firas.log").read_text().splitlines()[1:43]]
x=lambda t:614+(t-65)*.764
y=lambda t:370-(t-2)*68
for i in range(2,6):
    line(614,y(i),1057,y(i),red if i==4 else grid,2 if i==4 else 1)
    label(600,y(i)+5,str(i),14,gray,'end')
for t in range(100,601,100):label(x(t),395,str(t),13,gray,'middle')
curve([(x(t),y(g)) for t,g in a],teal)
for t,g in [a[4],a[-1]]:dot(x(t),y(g),teal,5)
label(687,134,'5.31',15,teal,'start',700)
label(1056,225,'Four-state model',14,red,'end')
label(1044,331,'2.45',15,teal,'end',700)
label(585,440,'Upper frequency of included band (GHz)',14,gray)
label(585,464,'Exploratory. Requires additive energy and a real-pair count.',14,gray)
Path('test.svg').write_text('\n'.join(z+['</svg>'])+'\n')
