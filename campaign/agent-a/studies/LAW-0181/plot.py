from pathlib import Path
from math import log2
S=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="450" viewBox="0 0 940 450" role="img"><title>Finite-volume magnetic response and conditional free speed comparisons</title><rect width="940" height="450" fill="#f8fafc"/><g font-family="sans-serif">']
ink='#162f46'
blue='#00639a'
red='#ae401d'
gray='#cbd7e3'
def label(x,y,t,c=ink,f=15,anchor='start',weight='normal'):
    S.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{f}" font-weight="{weight}" text-anchor="{anchor}" fill="{c}">{t}</text>')
def line(x,y,X,Y,c,width=1):
    S.append(f'<path d="M{x:.2f} {y:.2f}L{X:.2f} {Y:.2f}" stroke="{c}" stroke-width="{width}"/>')
def pt(x,y,c):
    S.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.4" fill="{c}"/>')
def panel(x,title,sub):
    label(x,39,title,f=20,weight='bold')
    label(x,66,sub,f=14)
panel(26,'Does a field keep its stiffness?','Compact faces only  ·  zero-angle start')
panel(490,'How close are the two slopes?','Free Wilson and quadratic photon  ·  m = 0.1')
table=Path('sample.log').read_text().splitlines()
for a in [0,1,2,3,4,5]:
    y=325-44*a
    label(55,y+5,str(a),anchor='end')
    line(65,y,426,y,gray)
for i,L in enumerate([3,4,6,8]):
    x=108+i*89
    for j,m in enumerate([1,4]):
        z=next(t for t in table if t.startswith(str(m)+str(L)+'0 acc'))
        value=float(z.split()[11])
        assert -1<value<6
        pt(x,325-44*value,[blue,red][j])
    label(x,358,str(L),anchor='middle')
label(133,144,'m = 0.1',blue,16,weight='bold')
label(133,300,'m = 0.4',red,16,weight='bold')
label(245,391,'Lattice side L',anchor='middle')
for h in [94,96,98,100]:
    y=100+36*(100-h)
    line(551,y,910,y,gray)
    label(542,y+5,str(h)+'%',anchor='end')
table=Path('dispersion.log').read_text().splitlines()[33:48]
for d,c in [(1,blue),(3,red)]:
    old=None
    for row in table:
        s=row.split()
        if int(s[1])!=d:continue
        x=569+80*log2(int(s[0])/16)
        y=100+36*(100-100*float(s[7]))
        if old:line(*old,x,y,c,2.5)
        old=x,y
        pt(x,y,c)
        if d==1:label(x,358,s[0],anchor='middle')
label(570,152,'Axis',blue,16,weight='bold')
label(675,245,'Body diagonal',red,16,weight='bold')
label(733,391,'L at component momentum 2π/L',anchor='middle')
label(26,431,'Stiffness uses the face action. The ratio removes the fermion rest gap. Neither panel establishes a bulk pole.',f=15)
S.append('</g></svg>')
Path('tests.svg').write_text('\n'.join(S)+'\n')
