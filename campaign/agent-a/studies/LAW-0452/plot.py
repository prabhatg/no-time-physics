"""Two independent elastic tests and one mode test. Uses replay outputs."""
from pathlib import Path
from math import sqrt
A=[list(map(float,x.split()[-8:])) for x in Path('elastic.log').read_text().splitlines() if x.startswith('N lambda')]
B=[list(map(float,x.split()[-6:])) for x in Path('rings.log').read_text().splitlines() if x.startswith('d C2mag')]
assert len(A)==6 and len(B)==5
ink='#142d46'
teal='#006b65'
rust='#ab4327'
line='#d4dfe7'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="390" viewBox="0 0 980 390" font-family="DejaVu Sans,sans-serif"><rect width="980" height="390" fill="#f8fbfd"/>']
def text(x,y,s,size=14,col=ink,align='start',bold=400):
    out.append(f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" font-weight="{bold}" text-anchor="{align}">{s}</text>')
def rect(x,y,w,h,c):
    out.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h}" fill="{c}"/>')
text(26,34,'A    Does one medium predict both readings?',18,bold=700)
text(26,62,'Plane strain   /   96 cells per side   /   shear matched')
rect(487,22,1,343,line)
text(513,34,'B    Which current law fits the shape?',18,bold=700)
text(513,62,'Vertical wire deformation   /   same total length')
for x,c,t in [(26,teal,'Relaxed loops'),(233,rust,'Locked segments'),(513,teal,'Current integral'),(718,rust,'Local gradient')]:
    rect(x,86,12,12,c)
    text(x+20,98,t,14,c)
def bars(x,y,s,a,b,m):
    text(x,y,s,15,ink,bold=700)
    for i,(v,c) in enumerate([(a,teal),(b,rust)]):
        w=330*v/m
        rect(x,y+15+i*31,w,21,c)
        text(round(x+w+8),y+31+i*31,f'{v:.4g}',14,c)
bars(26,141,'Longitudinal / transverse speed',A[2][4],A[5][4],3)
bars(26,262,'Normalized outward flux',A[2][-1],A[5][-1],.35)
bars(513,141,'Two waves around the ring   ·   calibration',1,1,2)
bars(513,262,'Three waves   ·   relative inductance change',B[0][3],16,16)
text(26,370,'Simulation and theory only. Independent scales in each row. The wire comparison isolates the current term.',14)
Path('response.svg').write_text('\n'.join(out+['</svg>'])+'\n')
