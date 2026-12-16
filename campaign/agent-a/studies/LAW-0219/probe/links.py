from fractions import Fraction as F
from flint import arb as A,ctx
import z3 as z
import sympy as sy
from itertools import product
ctx.prec=180
def out(label,*terms):
    print(label,*[t.str(12) if isinstance(t,A) else t for t in terms])
h=F(3,4)
for m in (3,4):
    p=sum(h**sum(s)*(1-h)**(m-sum(s)) for s in product((0,1),repeat=m) if all(s))
    assert p==h**m
    out('edges, independent mean/fourth, shared mean/fourth',m,p,p+(1-p)*2/81,h,h+(1-h)*2/81)
# Use conservative parent bounds for the same aperture.
M3=A('.045556987482','2.22e-13')
M4=A('.0361154272764','4.62e-14')
M5=A('.0300612219676','5.08e-14')
T=A('1','.01')
for f in [A('.75'),A(1)]:
    p=M4*T*T/8*f
    tail=(M5*T**4*f*f/192/(1-f*T*T/48)).upper()
    low=(p.lower()*A('.22547')-2*tail-M3*A('.001735'))/(M3-p+tail).upper()
    high=2*(p.upper()+tail)/(M3-p).lower()
    contrast=(low-high/36)*2/3
    residual=contrast-A('.002')*37/36
    out('retention after first loop, normalized color contrast, gap with errors',f,contrast,residual)
    assert residual>A('.001')
# Clockwise fluxes 01,12,23,30. Walker 0 to 2. Static charge -1 at 0.
n=z.Int('n')
def check(name,*violations):
    t=z.Solver()
    t.add(z.Or(*violations))
    ans=t.check()
    assert ans==z.unsat
    print(name,ans)
for path in ([0,1,2],[0,3,2]):
    E=[n]*4
    for i,j in zip(path,path[1:]):
        if j==(i+1)%4:E[i]+=1
        else:E[j]-=1
        # incoming minus outgoing
        check('Gauss after '+str((i,j)),*[E[(k-1)%4]-E[k]!=int(k==j)-int(k==0) for k in range(4)])
check('midpoint energy difference',(n+1)**2+3*n**2-(3*(n+1)**2+n**2)!=-4*n-2)
for theta in (0,sy.pi/4,sy.pi/2):
    overlap=0
    for i,j in product((-1,0,1),repeat=2):
        if [i+1,i+1,i,i]!=[j,j,j-1,j-1]:continue
        overlap+=sy.exp(sy.I*theta*(3*j*j+(j-1)**2-3*i*i-(i+1)**2))/3
    assert sy.simplify(overlap-2*sy.cos(2*theta)/3)==0
    s=A(16).log()/15
    m=A(2)/5
    I=int(sy.cos(2*theta))*A(2)/3
    plus=s*(s+m*m*I)/2
    minus=s*(s-m*m*I)/2
    out('hold, visibility, +, -, missing',theta,overlap,plus,minus,1-s*s)
out('held product independent / shared',s*s,A(1)/16)
# Definite finite-outcome held-port control from Chebyshev.
gap=2*s*m*m/3
miss=A('.002')
threshold=gap/2
N=5_000_000
bound=3*s*s/(N*(threshold-miss)**2)
out('port gap to zero, half gap, three-setting error bound',gap,threshold,bound)
assert bound<A('.001')
