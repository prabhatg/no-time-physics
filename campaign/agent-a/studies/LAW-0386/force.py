from flint import arb as R,ctx
from scipy.stats import norm
from pathlib import Path
ctx.prec=160
rows=[list(map(R,l.split())) for l in Path('force.tsv').read_text().splitlines()[1:]]
def interp(x,x0,x1,y0,y1):
 return y0+(y1-y0)*(x-x0)/(x1-x0)
A=R(1)/3
t=R('52.3')
def lr(x,m,s):
 z=A*(2*m-A)/(2*s*s)
 print('L',x.str(5),'mu sigma dchisq LR',*(v.str(10) for v in (m,s,-2*z,z.exp())))
for x,m,s,*_ in rows:lr(x,m,s)
mu,sd=[interp(t,50,56,rows[1][i],rows[2][i]) for i in [1,2]]
lr(t,mu,sd)
print('sigma 3SD, reduction, 90% power, fixed central',1/9,float(1-1/(9*sd)),1/(3*(3+norm.ppf(.9))),float(mu/3))
for delta in [R('-.0005'),R(0),R('.0005')]:
 u,v=rows[2][3]+delta,rows[3][3]+delta
 assert v<A<u
 print('signed crossing linear, logarithmic',interp(A,u,v,R(56),R(63)).str(11),interp(A.log(),u.log(),v.log(),R(56).log(),R(63).log()).exp().str(11))
