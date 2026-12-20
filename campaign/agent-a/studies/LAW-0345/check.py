from flint import arb,arb_mat,ctx
from math import comb,sin,cos,pi,sqrt,fsum
ctx.prec=320
def column(w):
    h=((1+arb(-4).exp()-2*arb(-2).exp()*(2*w).cos())/(1+w*w))**4
    return [arb(1),h,h*w**2,h*w**4]
def rows(z):
    return arb_mat([[t] for t in z])
def show(tag,ws,z):
    m=arb_mat([column(w) for w in ws]).transpose()*rows(z)
    k,a,b,c=m.entries()
    D=(c-b*b/a)/c
    x=sum(t/w for t,w in zip(z,ws))/2
    y=sum(t*w for t,w in zip(z,ws))/2
    assert all(t>0 for t in z) and D<arb('1e-6') and k.contains(1)
    print(tag,'weights',*[t.str(9) for t in z])
    print('defect',D.str(9),'X',x.str(10),'Y',y.str(10))
    return m,x,y
show('control',[arb(1)],[arb(1)])
ws=[arb(1)/2,arb(1),arb(2),arb(3)]
e=arb('1e-9')
z=[e,1-3*e,e,e]
A=arb_mat([column(w) for w in ws]).transpose()
assert not A.det().contains(0)
print('det',A.det().str(12))
m,x,y=show('anchors',ws,z)
for u in ['1e-14','1e14']:
    w=arb(u)
    t=arb('1e-12')
    z2=rows(z)-A.solve(rows(column(w)))*t
    m2,x2,y2=show(u,ws+[w],z2.entries()+[t])
    assert all(d.contains(0) and abs(d)<v*arb('1e-60') for d,v in zip((m-m2).entries(),m.entries()))
    assert abs(x2/x-1)>arb('.01') or abs(y2/y-1)>arb('.01')
    print('same four calibrations, residual <1e-60 relative')
h=pi*(3-2*sqrt(2))
eps=1e-6
r=1/sqrt(2)
M=1.5+r
def binom(j,l):
    return comb(2*j,j-l)/4**j if j>=l else 0
for J in [16,64,128]:
    coef=[fsum(binom(j,0)*(binom(j,l)-binom(j,l+1)) for j in range(l,J+1)) for l in range(J+1)]
    S=fsum(coef)
    assert min(coef)>0 and abs(S-fsum(binom(j,0)**2 for j in range(J+1)))<1e-13
    def error(z):
        x2=fsum(d for d,w in z)
        p=fsum(c*fsum(d*sin(w*h*(2*l+1)) for d,w in z) for l,c in enumerate(coef))
        return (abs(p-x2)+eps*S)/x2
    def bound(a,b):
        return max(abs(cos(h*a)),abs(cos(h*b)))**(2*J+2)+eps*b*S
    line=max(error([(1/w,w)]) for w in (.5+3.5*i/1000 for i in range(1001)))
    out=[error([(1/M,w) for w in ws]) for ws in [[M],[.5+r,1.5-r,r-.5]]]
    print('J',J,'records',J+1,'coefficients',3*(2*J+1),-2*(2*J+1),'L1',format(S,'.9g'))
    print('line error, bound, pair errors, pair bound',*[format(t,'.9g') for t in [line,bound(.5,4),*out,bound(r-.5,M)]])
    assert line<=bound(.5,4) and max(out)<=bound(r-.5,M)
    if J==128:assert bound(.5,4)<.01
