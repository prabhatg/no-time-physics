"""Arb evaluation of the benchmark scalar thresholds and subtracted hard potential."""
from flint import arb as A,ctx
ctx.prec=440
def row(tag,*x):print(tag,*(v.str(12) for v in x))
def inv(v):
    return A(v)
p=A.pi()
P=A('3.8501188721e19')
M=A('2.435e18')
g=list(map(A,['1e15','1.921424573355e15','9.97163246934e14']))
x=list(map(A,['26.82439361024','24.74456946355','23.25957792406']))
C=[[A(1)/60,A(3)/4,A(4)/3],[A(4)/15,A(0),A(4)/3],[A(1)/15,A(0),A(4)/3],[A('.15'),A('.75'),A(0)]]
s=[sum(v*a*a/b for v,a,b in zip(c,g,x))*A(4).log()/p for c in C]
r=[A(i)**2 for i in (30000,100000,100000,1100)]
d=[12,6,3,2]
meas=[A(i) for i in ['2.735038064783e14','1.718688735811e14','1.620149243222e14','2.276962240747e14']]
assert all(abs((a+t).sqrt()/b-1)<A('1e-11') for a,t,b in zip(s,r,meas))
def endpoint(a,t,scale,b,c,r0):
    def F(z):
        return (z*z*((z/scale).log()-A('1.5')),2*z*((z/scale).log()-1)) if z>0 else (A(0),A(0))
    def W(z):
        y,dy=F(t*z+a);v,dv=F(t*z)
        return y-v+b+c*z+r0*z*z, t*(dy-dv)+c+2*r0*z
    W0,D0=W(0);W1,D1=W(1)
    return (2*(W0-W1)+D0+D1)/(16*p*p)
K=A(0);scalar=A(0)
for a,t,n in zip(s,r,d):
    E=endpoint(a,t,A(1),0,0,0)
    E2=endpoint(a,t,a,a*a,a*a,a*a)
    u=a/t
    ratio=1+2*u-2*u*(1+u)*(1/u).log1p()
    assert E.overlaps(E2) and E.overlaps(t*t*(ratio-1)/(16*p*p))
    assert ratio>0 and ratio<t/(3*a)
    row('a u eta',a,u,ratio)
    K+=n*E
    scalar+=n*ratio*t*t/(16*p*p)
cost=sum(n*t*a for a,t,n in zip(s,r,d))/(4*p*p)
row('endpoint abs/P residual_scalar',K,abs(K)/P,scalar)
row('origin_slope_per_log ratio',cost,cost/A('19817.32'))
row('min_D min_w_GeV',max(g)**2,max(g)**2/(A(6).sqrt()*M))
