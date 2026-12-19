from bound import interval,F
from pathlib import Path
import numpy as np
rows=[tuple(map(F,z.split())) for z in Path('blind.dat').read_text().splitlines()]
s=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="346" font-family="sans-serif" fill="#123247"><rect width="100%" height="100%" fill="#f8fafc"/>']
def line(x,y,u,v,c='#cedae0',w=1):
    s.append(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
def label(x,y,t,n=14):
    s.append(f'<text x="{x}" y="{y}" font-size="{n}">{t}</text>')
def dot(x,y,c='#006c64'):
    s.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>')
label(24,32,'Blind tensor interval by number of scales',20)
label(506,32,'Fourth response at larger exterior size',20)
label(24,60,'Absolute error allowance 0.00001 per input')
label(506,60,'Mean relative transfer error and 95% interval')
for i in range(6):
    x=70+i*72
    line(x,85,x,260)
    label(x-9,283,f'{i/5:.1f}')
line(70+360*11/14,85,70+360*11/14,260,'#ba4b28',2)
for n in range(3,7):
    y=102+46*(n-3)
    label(32,y+5,n)
    a,b=interval(rows[:n],F(1,100000))
    line(70+360*float(a),y,70+360*float(b),y,'#006c64',7)
label(24,317,'Orange line shows the hidden value 11/14.')
A=np.loadtxt('ir.dat')
for i in range(7):
    v=.25+i*.05
    label(506,267-i*29,f'{v:.2f}')
    line(554,262-i*29,908,262-i*29,'#ba4b28' if not i else '#cedae0',2 if not i else 1)
for j,L in enumerate([2,4,8]):
    x=612+118*j
    b=A[(A[:,1]==L)&(A[:,2]==1),36]
    y=262-580*(b.mean()-.25)
    e=580*2.364624*b.std(ddof=1)/np.sqrt(8)
    line(x,y-e,x,y+e,'#006c64',3)
    dot(x,y)
    label(x-29,287,f'{L} times')
    label(x+9,y+5,f'{b.mean():.3f}')
label(506,317,'Orange line marks the 0.25 error threshold.')
Path('results.svg').write_text('\n'.join(s+['</svg>','']))
