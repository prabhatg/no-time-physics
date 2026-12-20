"""Portable plot of stellar predictions and paired regional slopes."""
from pathlib import Path
data=[l.split() for l in Path('star.log').read_text().splitlines() if ' 100 ' in l]
rows=[l.split() for l in Path('regions.log').read_text().splitlines()[1:] if l.split()[2]=="1" and not l.startswith("matched")]
o=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="535" viewBox="0 0 1140 535"><title>Gravity from matter and entropy from events</title><rect width="1140" height="535" fill="#f7f8f5"/>']
ink='#163443';green='#006e68';red='#b74728';mute='#486373'
def lab(x,y,s,n=16,col=ink,w=400,align="start"):
    o.append(f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="{n}" fill="{col}" font-weight="{w}" text-anchor="{align}">{s}</text>')
def line(x,y,X,Y,c='#d2dedb',w=1):
    o.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
    o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
lab(35,46,'Two ways a gravity prediction can change',30,ink,700)
lab(35,76,'LAW-0352     /     Conditional calculations. Neither panel shows an observed signal.',17,mute)
line(35,95,1095,95);line(543,116,543,510)
lab(35,137,'Change the nuclear equation of state',21,ink,700)
lab(35,165,'1.4 solar masses, fundamental radial oscillation',16,mute)
lab(35,204,'Radiated power / static force scale¹',16)
for i in range(6):
    x=118+72*i
    line(x,222,x,394);lab(x,416,'%.1f'%(i/5),14,mute,400,'middle')
for j,q in enumerate(data):
    y=262+90*j;v=float(q[15]);c=(green,red)[j]
    lab(35,y+5,q[0],17,c,700)
    line(118,y,118+360*v,y,c,15)
    lab(127+360*v,y+5,'%.3f'%v,15,ink,700)
    lab(120,y+29,'%.3f kHz   /   %.2f km'%(float(q[4]),float(q[3])),15,mute)
lab(35,461,'¹ Natural units, divided by squared fractional surface',15,mute)
lab(35,484,'displacement. The scalar model is a comparator.',15,mute)
lab(575,137,'Change the global spectral cutoff',21,ink,700)
lab(575,165,'Paired sites, four scalar copies, 95% t intervals',16,mute)
lab(575,204,'Hosts',15)
lab(698,204,'Slope in nats per area in spacing units',15)
def X(z):return 875+61*z
for j in range(-3,4):
    line(X(j),222,X(j),394,mute if j==0 else '#d2dedb')
    lab(X(j),416,str(j),14,mute,400,'middle')
for i,q in enumerate(rows):
    y=239+27*i; c=red if i%2==0 else green
    m,l,h=map(float,q[6:9])
    line(X(l),y,X(h),y,c,2.5);dot(X(m),y,c)
    lab(578,y+5,q[5]+'/12',14,c)
    if i%2==0:lab(635,y+18,q[0],14,ink,700)
lab(635,219,'Events',12)
lab(575,461,'Cut 0.5',16,red,700);lab(680,461,'Cut 1.0',16,green,700)
lab(575,484,'Only hosts with all three finite entropies enter each fit.',15,mute)
Path('tests.svg').write_text('\n'.join(o+['</svg>'])+'\n')
