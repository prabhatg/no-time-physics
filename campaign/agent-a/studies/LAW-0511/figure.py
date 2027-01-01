ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="495" font-family="DejaVu Sans,sans-serif"><title>The timing of charge transfer changes a pair current.</title><rect width="1120" height="495" fill="#f9fbfa"/>']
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
label(32,42,'Same static spectrum, different pair response',26,ink,b=700)
label(33,75,'The time of charge transfer within a virtual cycle changes which transitions a drive can excite.',16,gray)
line(552,105,552,463)
label(32,125,'Normalized pair current squared',18,ink,b=700)
label(32,151,'Transfer on the last or the middle edge',14,gray)
label(586,125,'First magnetic doublet',18,ink,b=700)
label(586,151,'Separation divided by center frequency',14,gray)
for i in range(6):
    y=383-38*i
    line(73,y,505,y)
    label(60,y+5,f'{i/5:.1f}',13,gray,'end')
for i,(r,x,y) in enumerate([('.010',.997896,.185016),('.025',.987757,.192050),('.050',.960929,.216911)]):
    a=145+140*i
    for v,c,dx in [(x,teal,-20),(y,red,20)]:
        line(a+dx,383,a+dx,383-190*v,c,31)
        label(a+dx,375-190*v,f'{v:.2f}',12,c,'middle',700)
    label(a,406,r,14,ink,'middle')
label(501,406,'r',15,gray)
for i,(s,c) in enumerate([('Last edge',teal),('Middle edge',red)]):
    dot(114+190*i,449,c,6)
    label(130+190*i,454,s,15,c)
for i in range(4):
    y=383-i*64
    label(619,y+5,f'{i/5:.1f}',13,gray,'end')
    line(629,y,1070,y)
X=lambda v:630+436*v/.2
Y=lambda v:383-320*v
for i in range(5):
    label(X(i*.05),406,f'{i*.05:.2f}',13,gray,'middle')
curve([(X(i/1000),Y((2*i/1000)**.5)) for i in range(201)],teal)
for N,v in [(32,.599928),(64,.43301),(128,.309626),(152,.284652),(256,.220223),(384,.18017)]:
    dot(X(6.283185307/N),Y(v),ink,5)
label(1009,282,'Exact lattice',14,ink,'end',700)
label(1035,310,'Leading square root',14,teal,'end',700)
label(855,451,'Flux per cell in radians',15,gray,'middle')
z.append('</svg>')
Path('test.svg').write_text('\\n'.join(z)+'\\n')
