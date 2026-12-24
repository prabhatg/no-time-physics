"""Generate a deterministic SVG using only the standard library."""
from pathlib import Path
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 390" font-family="system-ui,sans-serif" fill="#173345">',
     '<rect width="820" height="390" rx="12" fill="#f7fafb"/>']
def text(x,y,s,size=15,c='#173345',anchor='start'):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,v,c="#c6d6df",w=1):
    out.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
text(28,34,'How much signal survives a second experiment?',23)
text(29,61,'Visibility v is the fraction of ideal trials in the single-use probability law.',15)
X=lambda p:104+p*50
Y=lambda v:312-(v-.50)*1500
for n,l in [(.5,'1/2'),(5/9,'5/9'),(5/8,'5/8')]:
    line(104,Y(n),754,Y(n))
    text(87,Y(n)+5,l,16,anchor='end')
for p in [0,3,6,9.375,13]:
    line(X(p),93,X(p),312)
    text(X(p),338,str(p),15,anchor='middle')
x=X(9.375)
a,b=Y(5/9),Y(5/8)
out.append(f'<path d="M104 {a} L{x} {b} H754 V{a} Z" fill="#b0e5de"/>')
line(104,a,754,a,'#8f5318',2)
line(104,a,x,b,'#086863',4)
line(x,b,754,b,'#086863',4)
for u,v in [(104,a),(x,b)]:out.append(f'<circle cx="{u}" cy="{v}" r="6" fill="#086863"/>')
text(121,111,'Maximum for two uses',16,'#086863')
text(121,137,'with private references',16,'#086863')
text(487,107,'Fixed-input limit',16,'#086863')
text(122,255,'Adaptive causal limit for one use',16,'#8f5318')
text(418,371,'Allowed change in a flag probability (percentage points)',16,anchor='middle')
Path('visibility.svg').write_text('\n'.join(out+['</svg>'])+'\n')
