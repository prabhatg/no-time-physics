"""Interval interpolation of a pole without a width. y is squared momentum in discreteness units."""
from flint import arb, arb_mat, ctx
from math import factorial
ctx.prec=560
pi=arb.pi();j=1/(2*pi*arb(6).sqrt());alpha=pi/24
N=120
w=[];a=[];p=[];dp=[]
for n in range(N):
    x=arb(n+2)/2
    w.append(pi/2*x.gamma()/(alpha**x*4**n*factorial(n)*factorial(n+1)))
    a.append((x.digamma()-alpha.log())/4-arb(2).log()-(arb(n+1).digamma()+arb(n+2).digamma())/2)
    p.append([arb(1),x,x*(x+1)/2,x*(x+1)*(x+2)/6])
    dp.append([arb(0),arb(1),x+arb('.5'),(3*x*x+6*x+2)/6])
x=arb(N+2)/2
tail=2*(pi/2*x.gamma()/(alpha**x*4**N*factorial(N)*factorial(N+1)))*50**N*(N+4)**8
assert tail<arb('1e-110')
err=arb(0,tail.upper())
def val(X,y,r=0):
    z=arb(0)
    for n in reversed(range(r,N)):
        z=z*y+X[n]*(n if r==1 else n*(n-1) if r==2 else 1)
    return z+err
def coeff(t):
    B=[[arb(1),arb(1)/2,arb(3)/8,arb(5)/16],p[2]]
    for r in [0,1]:
        B.append([val([w[n]*p[n][i] for n in range(N)],-t,r) for i in range(4)])
    return list(arb_mat(B).solve(arb_mat([[1],[-1],[0],[0]])))
def series(b):
    Q=[];A=[]
    for n in range(N):
        v=sum(u*h for u,h in zip(b,p[n]));d=sum(u*h for u,h in zip(b,dp[n]))
        Q.append(w[n]*v)
        A.append(j*w[n]*(v*a[n]+d/4))
    return A,Q
def fmt(t):return t.str(12)
print('tail',fmt(tail))
for s in ['box','1e-8','1e-12','1e-20','1e-30','1e-40']:
    t=arb('0.5e-8','0.5e-8') if s=='box' else arb(s)
    b=coeff(t)
    print(s,'weights',*[fmt(x) for x in b])
    assert max(abs(x) for x in b)<100
    A,Q=series(b)
    D=arb(0,'.01')
    q2=val(Q,D,2)
    assert q2<0 and q2>-100
    assert abs(val(A,D))<100 and abs(val(A,D,1))<1000
    f=1-t*val(A,-t)
    bare=t/f
    residue=f/(1+bare*(val(A,-t)-t*val(A,-t,1)))
    print('Qsecond F bare residue',*[fmt(x) for x in (q2,f,bare,residue)])
    assert f>0 and residue>0
    if s=='box':
        assert val([abs(x) for x in A],arb(".01"))<1 and val([abs(x) for x in A],arb(".01"),1)<1 and val([abs(x) for x in Q],arb(".01"),2)<1
        assert val(Q,arb(-8))>0 and val(Q,arb(-10))>0
        print('wrong sign tests',[(v,fmt(val(Q,-arb(v)))) for v in (1,2,4,8,10,16,20,30,40,50)])
    else:
        print('relative bare shift, line weight shift, log coefficients at ±1 percent',*[fmt(x) for x in [1/f-1,residue-1,val(Q,-t*99/100),val(Q,-t*101/100)]])
