from sympy import Rational as Q, symbols, factor, solve
from pathlib import Path
rows=[list(map(Q,l.split())) for l in Path('cut.log').read_text().splitlines()]
a,b,c=rows[0]
D=symbols('D')
y=15*a*a+D
p=[]
for (x,v,w),[old] in zip(rows[1:3],rows[3:],strict=True):
    P=factor(sum((15*a*x*t-y*u)/(y+t*t) for t,u in [(b,v),(c,w)]))
    assert P.subs(D,0)==15*a*old
    print(P)
    p.append(P)
print('tuned delta^2',solve(p[0]+p[1],D))
