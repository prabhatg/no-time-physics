from pathlib import Path
from release import calc,channels
from math import sqrt
ink='#153147';gray='#53677a';blue='#1561af';red='#b14621'
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 400" width="1000" height="400" font-family="DejaVu Sans,sans-serif"><rect width="1000" height="400" fill="white"/>']
def text(x,y,t,size=15,anchor='start',color=ink):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{t}</text>')
def line(x,y,w,h,color='#cad6df',size=1):
    s.append(f'<line x1="{x}" y1="{y}" x2="{w}" y2="{h}" stroke="{color}" stroke-width="{size}"/>')
text(22,34,'Two ways to drive the same wall',22)
text(22,63,'Strength of the 3/2 line relative to 5/2',15,'start',gray)
gap,M,V=channels()
for i,(y,t,col) in enumerate([(M,'Scalar potential',gray),(V,'Energy-weighted',blue)]):
    p=135+i*95
    value=y[0]/y[1]
    text(22,p-22,t)
    line(22,p,22+1200*value,p,col,21)
    text(36+1200*value,p+6,f'{value:.5f}',17,'start',col)
for i in range(4):
    x=22+120*i
    line(x,271,x,280)
    text(x,302,str(i/10),14,'middle')
line(22,271,382,271)
line(444,19,444,347)
text(471,34,'What changes when the clamp opens?',22)
text(471,63,'Ideal common response   /   frequency × R/c',15,'start',gray)
X=lambda x:500+225*x
for i in range(5):
    x=X(i*.5)
    line(x,92,x,299,'#e6edf4')
    text(x,324,str(i/2),14,'middle')
def dot(x,y,color,fill):
    s.append(f'<circle cx="{X(x)}" cy="{y}" r="6" fill="{fill}" stroke="{color}" stroke-width="2.5"/>')
for y,label,col in [(126,'Clamped branches',gray),(208,'Direct transfer',blue),(289,'Conserved stress estimate',red)]:
    text(479,y-19,label,15,'start',col)
    line(500,y,950,y)
    for g in gap:dot(g,y if y==126 else y+10,col,col if y==126 else 'white')
    if y==126:
        for g in gap:text(X(g),y+23,f'{g:.3f}',13,'middle',col)
    else:
        d=sqrt(calc(y==289)[4])
        dot(0,y-6,col,col)
        dot(d,y-6,col,col)
        text(X(d)+15,y-12,f'{d:.3f}',15,'start',col)
text(478,351,'●  normal mode      ○  zero in common response',14,'start',gray)
line(22,364,975,364)
text(22,387,'LAW-0458    •    Calculated at equal gaps, no damping and zero common inertia. No measured spectra.',14,'start',gray)
Path("response.svg").write_text('\n'.join(s+['</svg>'])+'\n')
