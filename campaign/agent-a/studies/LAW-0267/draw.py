from floquet import trace
from pathlib import Path
from math import log10
s=['<svg xmlns="http://www.w3.org/2000/svg" width="970" height="438" viewBox="0 0 970 438">',
   '<rect width="970" height="438" fill="#f6f8fc"/><g font-family="DejaVu Sans, sans-serif" fill="#182f48">']
def text(x,y,t,size=15,wt=400,col='#182f48',align='start'):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{wt}" fill="{col}" text-anchor="{align}">{t}</text>')
def line(points,c,w=1):
    p=" ".join(f'{x:.2f},{y:.2f}' for x,y in points)
    s.append(f'<polyline points="{p}" stroke="{c}" stroke-width="{w}" fill="none"/>')
blue='#2859ad';red='#ba4826';teal='#006e70';gray='#c4cdd7'
text(26,38,'A finite band destabilizes a coherent radial oscillation',25,700)
text(26,68,'Half the initial energy   •   Linear modes on the leading potential   •   No thermalization assumed',16)
text(31,111,'Growth per unit of mσ t',17,700)
text(525,111,'Log₁₀ (band energy bound / G⁴)',17,700)
Y=lambda v:326-1350*v
for v in [0,.05,.10,.15]:
    text(60,Y(v)+5,f'{v:.2f}',13,400,align='end')
    line([(68,Y(v)),(449,Y(v))],gray)
for j in range(5):
    text(68+95*j,348,f'{j*.2:.1f}',13,400,align='middle')
for kind,color in [(1,blue),(0,teal)]:
    line([(68+380*j/160,Y(trace(.5,j/200,kind)[1])) for j in range(161)],color,2.6)
text(260,370,'Physical momentum / mσ',14,400,align='middle')
text(220,143,'Radial',14,700,teal)
text(340,188,'Angular',14,700,blue)
line([(234.25,165),(234.25,326)],red,1.3)
text(240,317,'0.35',13,700,red)
X=lambda v:566+7.5*v
Z=lambda v:214-5.6*v
for v in [-20,-10,0,10]:
    text(556,Z(v)+4,str(v),13,400,align='end')
    line([(566,Z(v)),(941,Z(v))],gray if v else '#182f48',1.6 if v==0 else 1)
for n in range(0,51,10):text(X(n),348,n,13,400,align='middle')
for kind,col in [(0,teal),(1,red)]:
    pts=[]
    for n in range(2,51):
        x=2.3**n/2
        y=4.25e-15*(x*x/4-.5 if kind==0 else x/2-1)
        if -20<log10(y)<15:pts.append((X(n),Z(log10(y))))
    line(pts,col,2.7)
text(572,203,'Budget',14,700)
text(630,166,'Vacuum',14,700,teal)
text(784,286,'Two endpoints',14,700,red)
text(750,370,'Complete periods',14,400,align='middle')
text(30,407,'Left panel uses numerical modes. Right panel uses the certified narrow shell and conservative transfer bounds.',15)
s.append('</g></svg>')
Path('resonance.svg').write_text('\n'.join(s)+'\n')
