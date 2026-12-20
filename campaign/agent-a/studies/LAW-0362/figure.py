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
txt(30,38,'Two independent tests of the proposed gravity mechanism',25,ink,700)
txt(30,70,'4D ensemble mean   /   principal sheet and massless field counts',16,grey)
line(504,99,504,391)
txt(30,115,'Complex zeros of the wave operator',19,ink,700)
txt(540,115,'Induced Einstein coefficient C',19,ink,700)
X=lambda x:round(413+x*11,3)
Y=lambda y:round(250-y*23,3)
for n in (-4,-2,0,2,4):
    line(83,Y(n),435,Y(n))
    txt(72,Y(n)+5,str(n),14,grey,400,'end')
for n in range(-30,1,10):
    line(X(n),148,X(n),352)
    txt(X(n),374,str(n),14,grey,400,'middle')
line(83,250,413,250,grey,2)
txt(216,240,'branch cut',14,grey)
txt(30,144,'Im z',14,grey)
txt(445,373,'Re z',14,grey)
for sign in [1,-1]:
    x=X(-25.38404131);y=Y(sign*3.795224817)
    S.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{red}"/>')
    txt(x+17,y+5,'−25.38404 '+('+' if sign==1 else '−')+' 3.79522 i',15,red,700)
txt(540,145,'Scalar coupling',14,grey)
txt(715,145,'0',14,teal,700,'middle')
txt(865,145,'½',14,red,700,'middle')
for j,(name,u,v) in enumerate([('SM',1,-11),('SM + 3',4,-8),('MSSM',111,-183)]):
    y=186+64*j
    txt(540,y,name,16,ink,700)
    for x,a,c in [(715,u,teal),(865,v,red)]:
        txt(x,y,('+' if a>0 else '−')+str(abs(a)),20,c,700,'middle')
        line(x-56,y+12,x+56,y+12)
        line(x-56,y+12,x-56+abs(a)*.61,y+12,c,6)
txt(540,367,'Positive stiffness requires C > 0.',16,grey)
txt(30,414,'Markers enlarged for visibility. The zero at the branch endpoint is omitted. Bar lengths show |C|.',15,grey)
Path('shear.svg').write_text(chr(10).join(S+['</svg>'])+chr(10))
