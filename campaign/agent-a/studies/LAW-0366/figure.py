from pathlib import Path
import math
S=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440" font-family="DejaVu Sans, sans-serif"><rect width="100%" height="100%" fill="#f8fafc"/>']
ink='#152c44'
grey='#53687c'
red='#b03731'
teal='#00786d'
def txt(x,y,s,n=15,color=ink,w=400,anchor='start'):
    S.append(f'<text x="{x}" y="{y}" font-size="{n}" fill="{color}" font-weight="{w}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,v,c='#ccd7df',k=1):
    S.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{k}"/>')
txt(32,37,'The same material gives opposite answers',24,ink,700)
txt(32,63,'64 cells, 512 mobile pilots, B = 0.016. Stiffness is the response to a held compression.',16,grey)
data=[list(map(float,r.split())) for r in Path('modes.log').read_text().splitlines()[3:14]]
def x(t):return 83+math.log2(max(1,t))*71
def y(k):return 235-7900*k
for k in [-.015,-.01,-.005,0,.005,.01,.015]:
    txt(69,y(k)+5,f'{k:.3f}',13,grey,400,'end')
    line(83,y(k),935,y(k),grey if not k else '#dae2e9')
for t in [1,4,16,64,256,1024,4096]:
    txt(x(t),383,str(t),14,grey,400,'middle')
for i,c in [(3,teal),(4,red)]:
    pts=[(x(t[0]),y(t[i])) for t in data if 0<t[0]<=4096]
    for a,b in zip(pts,pts[1:]):line(*a,*b,c,3)
    for u,v in pts:S.append(f'<circle cx="{u}" cy="{v}" r="4" fill="{c}"/>')
txt(768,125,'Uniform load',16,teal,700)
txt(765,307,'One wavelength',16,red,700)
line(x(260),235,x(260),192,red,1.8)
txt(x(260)+7,188,'First negative step 260',15,red,700)
txt(509,417,'Elapsed update layers (log scale)',15,ink,500,'middle')
S.append('</svg>')
Path('response.svg').write_text(''.join(S))
