from fluid import kernel as k
from flint import arb as R
samples=[]
for i in range(101):
    h=R(i)/100
    k.prepare(h)
    frac=float(k.Tc*k.dens(h)/k.T)
    ang=float(k.response(2)[0])
    samples.append((i/100,frac,ang))
print('''<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="535" viewBox="0 0 1060 535">
<title>Density threshold and angular response in the compressible stellar model</title>
<rect width="1060" height="535" fill="#fafaf7"/>
<g font-family="DejaVu Sans,sans-serif" fill="#122c44">''')
def label(x,y,t,size=15,anchor='start',color='#122c44',bold=400):
    print(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{bold}" fill="{color}">{t}</text>')
def line(x,y,X,Y,c,w=1):
    print(f'<path d="M{x},{y} L{X},{Y}" stroke="{c}" stroke-width="{w}" />')
label(40,43,'A falling density reverses the angular restoring force',26,bold=700)
label(40,76,'Compressible model   /   surface load 1,000   /   the shaded strip confines the finite angular mode test',16)
for side,name in enumerate(['Local density / enclosed mean','Angular action coefficient on L']):
    X=96+side*506
    scale=lambda h:X+379*h
    y=(lambda f:393-245*f) if not side else (lambda a:223-a*.34)
    label(X,121,name,18,bold=700)
    for x in [0,.25,.5,.75,1]:
        label(scale(x),425,f'{.99+.01*x:.4f}',13,'middle')
        line(scale(x),141,scale(x),403,'#e5e7ea')
    for a,b in ([(0,'0'),(1/3,'1/3'),(2/3,'2/3'),(1,'1')] if not side else [(-500,'−500'),(-250,'−250'),(0,'0'),(200,'200')]):
        key=a==(0 if side else 1/3)
        label(X-12,y(a)+5,b,14,'end')
        line(X,y(a),X+379,y(a),'#273b54' if key else '#c1cbd0',1.7 if key else 1)
    print(f'<rect x="{scale(.69)}" y="141" width="7.58" height="262" fill="#c79f39" fill-opacity=".48"/>')
    coords=' '.join(f'{scale(p[0]):.3f},{y(p[1+side]):.3f}' for p in samples)
    color='#006f70' if not side else '#b54126'
    print(f'<polyline points="{coords}" stroke="{color}" stroke-width="3.7" fill="none"/>')
    label(X+189,457,'Visible radius / stellar radius',15,'middle')
    if side:label(X+311,270,'Growth',14,'middle',color,700)
    else:label(X+178,326,'Threshold',14,'middle',color,700)
label(40,501,'At finite load the angular coefficient changes sign near radius 0.99615. The confined test spans 0.9969–0.9971.',16)
print('</g></svg>')
