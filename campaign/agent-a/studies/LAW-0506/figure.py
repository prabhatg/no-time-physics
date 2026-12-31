ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="495" font-family="DejaVu Sans,sans-serif"><title>Charged propagation and positronium cycle tests.</title><rect width="1120" height="495" fill="#f9fbfa"/>']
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
mass=0.000510999
floor=float(Path('gap.log').read_text().split('scale GeV ')[1].split()[0])
cycles=float(Path('charge.log').read_text().split('directional inverse ')[1].split('cycles ')[1].split()[0])
ps=Path('ps.log').read_text()
obs=float(ps.split('cycles ')[1].split()[0])
qed=1/float(ps.split('R bound_QED ')[1].split()[0])
label(38,46,'Two tests of the same exchange rule',26,ink,b=700)
label(38,78,'Logarithmic scales   /   Reference cutoff of 1.22 × 10¹⁹ GeV   /   One light branch assumed for the clock test',16,gray)
line(38,103,1082,103)
line(555,127,555,453)
def panel(x,title,unit,lo,hi,ticks,rows):
    label(x,149,title,20,ink,b=700)
    label(x,175,unit,15,gray)
    X=lambda a:x+13+440*(a-lo)/(hi-lo)
    for n in ticks:
        u=X(n)
        line(u,197,u,375)
        label(u,397,('1' if n==0 else '10'+str(n).translate(str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))),14,gray,'middle')
    for i,(name,val,txt,c) in enumerate(rows):
        y=232+57*i
        label(x,y-14,name,14,ink,b=600)
        label(x+470,y-14,txt,14,c,'end',700)
        line(X(lo),y,X(hi),y,grid,2)
        u=X(log10(val))
        line(X(lo),y,u,y,c,4)
        dot(u,y,c,6)
panel(40,'Charged threshold','Energy in GeV',-5,9,range(-4,9,2),[('Electron',mass,'0.000511',teal),('Lower bound in tested channels',floor,'12,208,900',red)])
panel(600,'Positronium clock','Transition cycles per triplet ground-state lifetime',3,9,range(3,10),[('Induced charge, leading terms',cycles,'7,375',red),('Measured rates',obs,'175,225,809 ± 26,922',teal),('Conventional QED',qed,f'{qed:,.0f}',ink)])
label(40,441,'The bound requires a positive spectral reading',15,gray)
label(40,463,'of a correlation covered by the decay argument.',15,gray)
label(600,441,'The clock estimate grants a photon and an electron.',15,gray)
label(600,463,'The two lower points agree within measurement error.',15,gray)
Path('test.svg').write_text('\n'.join(z+['</svg>'])+'\n')
