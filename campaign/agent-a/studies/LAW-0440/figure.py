"""Plot exact return sums using the same closed-walk enumeration as growth.py."""
from math import comb
from pathlib import Path
s=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="385" viewBox="0 0 940 385"><rect width="940" height="385" fill="#f4f7fa"/><g font-family="DejaVu Sans,sans-serif" fill="#142d43">']
def text(x,y,v,sz=15,bold=400,color='#142d43'):
    s.append(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{color}" font-weight="{bold}">{v}</text>')
def path(v,col='#173c51',w=3):
    s.append(f'<path d="{v}" fill="none" stroke="{col}" stroke-width="{w}"/>')
text(28,39,'When does a new direction open?',25,700)
text(28,69,'A fresh packet starts each trial. Repeated visits count toward one unit of returned signal.',16)
def Y(v):return 312-162*v
for k in (0,.5,1):
    path(f'M72 {Y(k)} H622','#b0becb' if k!=1 else '#142d43',1 if k!=1 else 2)
    text(34,Y(k)+5,str(k),14)
for k in range(0,65,8):text(66+k*8.55,337,str(k),14)
text(270,364,'Hops since launch',15,700)
for d,stop,c,name,desc in [(1,6,'#b84626','One direction','Opens the second at hop 6'),(2,38,'#2263a0','Two directions','Opens the third at hop 38'),(3,64,'#007467','Three directions','Lifetime sum below 0.755')]:
    xy='M72 312'
    S=0
    for n in range(1,stop//2+1):
        b=comb(2*n,n)
        S+= [b/4**n,b*b/16**n,b*sum(comb(n,i)**2*comb(2*i,i) for i in range(n+1))/36**n][d-1]
        x=72+2*n*8.55
        xy+=f'H{x:.2f} V{Y(S):.2f}'
    path(xy,c,3.2)
    s.append(f'<circle cx="{x:.2f}" cy="{Y(S):.2f}" r="5" fill="{c}"/>')
    text(650,126+(d-1)*79,name,18,700,c)
    text(650,151+(d-1)*79,desc,15)
text(651,354,'Exact model, no observed data',14)
Path('returns.svg').write_text(''.join(s)+'</g></svg>\n')
