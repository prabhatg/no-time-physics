"""Plot reproduced statistics, using only rounded published records."""
from pathlib import Path
import csv
read=lambda name:[s.split() for s in Path(name+'.log').read_text().splitlines()]
T=[list(map(float,row)) for row in read('transfer') if row[0]=='33']
M=[list(map(float,row)) for row in read('motion') if len(row)==10 and row[0] in ['-99','0','1','1.673796159']]
assert len(T)==len(M)==4
S=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="470" viewBox="0 0 1100 470"><rect width="1100" height="470" rx="15" fill="#f4f6fa"/>']
def label(x,y,t,n=17,w=400,a='start',fill='#10283f'):
    S.append(f'<text font-family="DejaVu Sans,sans-serif" font-size="{n}" text-anchor="{a}" x="{x}" y="{y}" fill="{fill}" font-weight="{w}">{t}</text>')
def line(x,y,x2,y2,c='#a5b3c4',lw=1):
    S.append(f'<path d="M{x:.2f} {y:.2f} L{x2:.2f} {y2:.2f}" stroke="{c}" stroke-width="{lw}"/>')
label(35,45,'Who carries the response?',24,700)
label(35,75,'Relaxed slopes per 3J at return phase π/2',16)
label(580,45,'What changes when the source moves?',23,700)
label(580,75,'Signed first spectral moment × 10⁴',16)
line(548,28,548,435)
for x in [-.6,0,.6]:
    X=325+310*x
    line(X,101,X,352)
    label(X,101-1,str(x),13,400,'middle')
for j,row in enumerate(M):
    y=140+j*58
    label(34,y+5,['No term','λ = 0','λ = 1','Tuned λ'][j],16)
    x=325
    for k,(z,c) in enumerate(zip(row[-3:],['#b04c2e','#15648b','#12806a'])):
        if k==1:x=325
        line(x,y,x+310*z,y,c,20);x+=310*z
for x,t,c in [(40,'Matter','#b04c2e'),(188,'Gauge','#15648b'),(330,'Support','#12806a')]:
    line(x,395,x+24,395,c,15);label(x+35,400,t,16)
label(37,443,'Static balance leaves the split undetermined.',16)
for y in [-2,0,2,4]:
    line(646,246-27*y,1048,246-27*y)
    label(631,252-27*y,str(y),15,400,'end')
for i,row in enumerate(sorted(T)):
    x=703+i*95;v=row[3]*1e4
    line(x,246,x,246-27*v,'#15648b' if v>=0 else '#b04c2e',41)
    label(x,246-27*v+(-11 if v>=0 else 23),f'{v:.2f}',15,700,'middle')
    label(x,378,f'{row[1]:g}',17,400,'middle')
label(851,409,'Inertia coupling κ',16,400,'middle')
label(580,443,'All four models agree with the source held fixed.',16)
Path('test.svg').write_text(''.join(S)+'</svg>\n')
