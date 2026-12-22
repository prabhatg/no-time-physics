"""Deterministic SVG built from the replay logs."""
from pathlib import Path
from math import log10
ink='#192e45';muted='#476176';grid='#d6e0e8';blue='#205c96';teal='#037864';red='#ae402c'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="457" viewBox="0 0 1160 457"><rect width="1160" height="457" fill="#f7f9fb"/>']
def label(x,y,t,size=14,col=ink,weight=400,anc='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anc}">{t}</text>')
def line(x,y,r,t,col=grid,width=1):
    s.append(f'<path d="M{x:.2f} {y:.2f} L{r:.2f} {t:.2f}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,col):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{col}" stroke="white"/>')
from fall import y,s as err,z,bf,np
err[-1]/=3
label(36,39,"Free fall agrees with zero across three material pairs",25,ink,700)
label(36,68,"Published summaries • 95% marginal intervals in units of each measurement’s error",16,muted)
label(37,113,"Estimated shift / σ",18,ink,700)
label(629,113,"Evidence for zero / independent shifts",18,ink,700)
X=lambda x:393+49*x
for i in range(-4,4):
    line(X(i),136,X(i),341,muted if not i else grid,2 if not i else 1)
    label(X(i),364,str(i),14,muted,400,'middle')
for i,name in enumerate(['Ti / Pt','Be / Ti','Earth / Moon']):
    h=170+i*68
    a=y[i]/err[i]
    label(36,h+4,name,15,ink,600)
    line(X(a-z),h,X(a+z),h,blue,3)
    dot(X(a),h,blue)
    label(X(a),h-15,f'{a:+.2f}',14,blue,600,'middle')
x=lambda t:655+138*t
Y=lambda a:339-43*log10(a)
for t in range(0,5):
    line(650,Y(10**t),1084,Y(10**t))
    label(640,Y(10**t)+5,str(10**t),13,muted,400,'end')
for i,name in enumerate(['10⁻¹⁵','10⁻¹⁴','10⁻¹³','10⁻¹²']):
    label(x(i),364,name,14,muted,400,'middle')
prev=None
for i in range(121):
    t=i/40
    b=bf(y,err,10**t).prod()
    pt=(x(t),Y(b))
    if prev:line(*prev,*pt,teal,3)
    prev=pt
    if i in (0,80,120):
        dot(*pt,teal)
        label(pt[0]+(-13 if i==80 else 7),pt[1]-12,f'{b:,.2f}',14,teal,700,'middle')
label(868,391,'Prior rms per shift',15,muted,400,'middle')
label(36,429,"A broad prior penalizes large, unseen shifts. Two descriptions with identical material responses tie for every prior width.",15,ink)
Path('results.svg').write_text('\n'.join(s+['</svg>','']))
