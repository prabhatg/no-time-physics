from pathlib import Path
from math import log10
from scipy.special import j0,hyp1f1
import numpy as np
def data(n):
    return [s.split() for s in Path(n+'.log').read_text().splitlines()]
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 390" role="img"><title>Color response and independent scalar noise test</title><rect width="940" height="390" fill="#f7fafc"/><g font-family="sans-serif" fill="#163348">')
def label(x,y,s,size=14,c='#163348',w=400):
    print(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{c}" font-weight="{w}">{s}</text>')
def line(x,y,a,b,c='#d6e1e9',w=1):
    print(f'<path d="M{x:.2f} {y:.2f}L{a:.2f} {b:.2f}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
    print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{c}" stroke="white"/>')
blue='#135693';orange='#ae4219'
for k,(title,sub) in enumerate([('Mean chain response','Triplet • density 8 • 512 rest intervals per point'),('Variance of scalar response','Density 1 • 4,096 intervals per point • log scale')]):
    x=66+k*463
    label(x-38,34,title,21,w=700);label(x-38,56,sub)
    Y=(lambda y:245-165*y) if not k else (lambda y:160-38*y)
    for v in ([-.25,0,.25,.5,.75,1] if not k else range(-3,3)):
        line(x,Y(v),x+360,Y(v));label(x-45,Y(v)+5,str(v) if not k else f'1e{v}',12)
    for i,t in enumerate(([0,.5,1,1.5,2,2.5,3] if not k else [2,4,8,16,32])):
        label(x-4+360*i/(4 if k else 6),311,str(t))
    label(x+93,335,'Proper time (1 / mass)')
    label(x,369,'Raw chain' if k else 'Undressed',14,blue,700)
    label(x+165,369,'Count projection' if k else 'Thin vortices',14,orange,700)
    for j,c in enumerate([blue,orange]):
        if not k:
            func=lambda t:hyp1f1(1/2.4,1,-.6*t*t) if j else j0(t)
            pairs=[(x+120*t,Y(func(t))) for t in np.linspace(0,3,101)]
            dots=[(x+120*float(r[5]),Y(float(r[7]))) for r in data('color') if r[:5]==['mean','8','1','open',str(j)]]
        else:
            dots=[(x+90*i,Y(log10(float(r[6])))) for i,r in enumerate(r for r in data('point') if r[:2]==['summary','1'] and r[3]==['raw','count'][j])]
            pairs=dots if j else [(x+90*i,Y(log10(float(r[12][1:])))) for i,r in enumerate(r for r in data('noise') if r[0]=='n' and r[9]=='1')]
        for a,b in zip(pairs,pairs[1:]):line(*a,*b,c,2.5)
        for a in dots:dot(*a,c)
print('</g></svg>')
