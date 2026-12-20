"""Comparison of extrapolation sets, tree and loop predictions. Values from replay logs."""
from pathlib import Path
def cols(f):
    return [row.split() for row in Path(f+'.log').read_text().splitlines()]
def get(f,p):
    return next(r for r in cols(f) if r[:len(p)]==p)
def point(f,p,j):
    return float(get(f,p)[j])
A=[('Only static work','predict',['ref','error','None'],4),
   ('Two settings','predict',['ref','error','0.0001'],4),
   ('5% wave setting error','drift',['ref','0.05'],2),
   ('Constant contact','repair',['ref','0','0.0001'],3),
   ('Linear contact, three settings','repair',['ref','1','0.0001'],3)]
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="532" viewBox="0 0 1180 532"><rect width="1180" height="532" rx="10" fill="#f7fafc"/>']
ink='#102d40';blue='#046577';red='#ad4124';gray='#516476'
def txt(x,y,t,n=16,w=400,col=ink,a='start'):
    s.append(f'<text x="{x}" y="{y}" fill="{col}" font-size="{n}" font-weight="{w}" text-anchor="{a}" font-family="DejaVu Sans, sans-serif">{t}</text>')
def line(x,y,u,v,c='#cbd9e1',w=1,d=''):
    s.append(f'<path d="M{x:.1f} {y} L{u:.1f} {v}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d or "none"}"/>')
def pt(x,y,r,c):
    s.append(f'<circle cx="{x:.1f}" cy="{y}" r="{r}" fill="{c}"/>')
txt(32,43,'How tightly can a decay be predicted?',27,700)
txt(32,75,'Mixed primary fraction among two-body decays   •   κ = 0.25   •   synthetic model units',16,400,gray)
txt(32,126,'A    Gapped exchange',20,700);txt(775,126,'B    Original scalar theory',20,700)
line(750,105,750,463)
def X(n):return 282+(n-.3)*930
for i in range(30,61,5):
    x=X(i/100)
    line(x,157,x,397);txt(x,419,str(i)+'%',14,400,gray,'middle')
a=point('score',['ref','actual'],-1)
line(X(a),151,X(a),399,red,2,'4 4')
for j,(t,f,p,i) in enumerate(A):
    y=179+49*j
    l,h=[float(v) for v in get(f,p)[i:i+2]]
    txt(32,y+5,t,15,500)
    line(X(l),y,X(h),y,blue,10)
    txt(577,y+5,f'{l*100:.2f}–{h*100:.2f}%',15,600,blue)
txt(32,451,f'Dashed line     Held-out fraction  {a:.2%}',16,600,red)
txt(775,162,'Derivative coupling',15,500,gray);txt(1138,162,'Tree → one loop',15,500,gray,'end')
data=[r for r in cols('loop') if r[0].startswith('tree,strict')]
for i,t in enumerate(['Zero','Half step','Full step']):
    y=203+i*83
    l,h=map(float,data[i][1:3])
    txt(775,y,t,16,600);txt(1138,y,f'{l:.2%}  →  {h:.2%}',16,600,ink,'end')
    line(776,y+19,1138,y+19,'#d6e2eb',11)
    line(776,y+19,776+362*h,y+19,blue,11)
    pt(776+362*l,y+19,5,red)
txt(775,451,'Bars show one loop. Dots show tree level.',15,500,gray)
line(32,470,1148,470)
txt(32,503,'A gives allowed ranges for the specified mediator family. B includes open particle channels in a separate theory.',16,400,gray)
Path('transfer.svg').write_text(''.join(s)+'</svg>\n')
