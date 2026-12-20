"""Shear dispersion. All normalizations are specified by dispplan.md."""
from math import prod
from itertools import combinations,product
from scipy.integrate import quad
from flint import arb as B, acb, ctx
ctx.prec=180
def fmt(*xx):return ' '.join('%.12g'%float(x) for x in xx)
t=[4,16,64]
a,b=.25,1
def D(x,ymax=1):
    f=lambda y:(1-y)**2.5/4/prod(1+p*y/4 for p in (a,b,x))
    value=quad(f,0,ymax,epsabs=1e-15,epsrel=5e-14)[0]
    u=(1-B(ymax)).sqrt()
    def g(r,analytic):
        return r**6/2/prod(1+p*(1-r*r)/4 for p in (a,b,x))
    z=acb.integral(g,u,1,rel_tol=B('1e-40'),abs_tol=B('1e-40'))
    assert z.imag.contains(0) and abs(z.real-value)<B('2e-14')
    assert z.real.rad()<B('1e-35')
    return z.real
def mom(ds):
    return [sum(d*(-p)**j/prod(q-p for q in t if p!=q) for p,d in zip(t,ds)) for j in range(3)]
def pars(ds):
    A,K,L=mom(ds)
    m=K/A
    v=L/A-m*m
    assert A>0 and m>4 and v>0
    return A,m,v
def poly(x,ds):
    A,K,L=mom(ds)
    return L+(sum(t)-x)*K+(sum(p*q for p,q in combinations(t,2))-x*sum(t)+x*x)*A
def bound(x,ds):
    A,m,v=pars(ds)
    j=m+v/(m-4)
    p=v/(v+(m-4)**2)
    rlo=A/(m+x);rhi=A*(p/(4+x)+(1-p)/(j+x))
    h=prod(p-x for p in t)
    return sorted([poly(x,ds)+h*r for r in (rlo,rhi)])
def two(x,ds):
    d=ds[0];z=ds[1]/d
    f=lambda u:12*u/(x-4+(16-x)*u)
    p=(1-z)/(1-B(8)/20)
    return sorted([d*f(z),d*(p*f(B(8)/20)+1-p)])
def dual(x,ds,upperR):
    # p(s) approximates 1/(s+x). Evaluate the combined quadratic at -t_i.
    A,m,v=pars(ds);h=prod(p-x for p in t)
    j=m+v/(m-4)
    def err(s):
        if upperR:return (s-4)*(s-j)**2/((4+x)*(j+x)**2*(s+x))
        return -(s-m)**2/((m+x)**2*(s+x))
    return [h*err(-p)/prod(q-p for q in t if p!=q) for p in t]
def dot(a,b):return sum(k*d for k,d in zip(a,b))
def signs(c):return [1 if v>0 else -1 for v in c]
def box(x,ds,eps):
    vals=[]
    for upperR in [False,True]:
        side=(1 if x==0 else -1)*(1 if upperR else -1) # maximize (+) or minimize (-)
        s=signs(dual(x,ds,upperR))
        corner=[d*(1+eps*side*i) for d,i in zip(ds,s)]
        c=dual(x,corner,upperR)
        assert s==signs(c)
        v=dot(c,corner)
        assert abs(v-bound(x,corner)[int(side>0)])<B('1e-29')
        vals.append(v)
        print('dual',side,'weights',fmt(*c),'corner',*[side*i for i in s])
    return sorted(vals)
def atoms(ds,near):
    A,m,v=pars(ds)
    dl=m-B('4.001') if near else v/(100000-m)
    dr=v/dl
    return [(m-dl,A*dr/(dl+dr)),(m+dr,A*dl/(dl+dr))]
def atomD(pts,x):
    return sum(w*prod(s+p for p in t)/(s+x) for s,w in pts)
def enclosing(X):
    return tuple(v.str(16) for v in X)
C=[D(p) for p in t];eps=B('1e-4')
print('C',fmt(*C),'M0,m,v',fmt(*pars(C)))
for x in (256,0):
    truth=D(x)
    I=two(x,C);J=bound(x,C)
    assert I[0]<J[0]<truth<J[1]<I[1]
    print('target',x,truth.str(16),'two',fmt(*I),'three',*enclosing(J))
    K=box(x,C,eps)
    assert K[0]<J[0]<J[1]<K[1]
    print('box',*enclosing(K))
    for ss in product([-1,1],repeat=3):
        r=bound(x,[d*(1+i*eps) for d,i in zip(C,ss)])
        assert K[0]-B('1e-28')<r[0] and K[1]+B('1e-28')>r[1]
# Preserve the reference tail beyond 10^6, plus 1% of the entire continuum to fix exact gap
def shared(u):return D(u)/100+99*D(u,B(4)/1000000)/100
resid=[d-shared(u) for d,u in zip(C,t)]
target=[]
for near in (False,True):
    pts=atoms(resid,near)
    print('rival',near,'s,W weight',*[fmt(s,w*prod(s+p for p in (0,a,b,*t))) for s,w in pts])
    read=lambda u:atomD(pts,u)+shared(u)
    assert all(abs(read(p)/d-1)<B('1e-29') for p,d in zip(t,C))
    print('matched',fmt(*[read(p) for p in t]),'held',fmt(read(256)),'slope',fmt(1-B(a)*b*read(0)))
    target.append(read(256))
gap=abs(target[0]-target[1])/D(256)
print('relative difference',gap.str(16))
assert gap>B('.01')
# Exploratory continuous rivals after seeing atom sizes. Four disjoint positive bumps,
# bounded relative to the original density, equal to reference near both ends.
from flint import arb_mat
edges=[5,12,32,128,4096]
def bumps(x):
    def cell(l,h):
        yl,yh=B(4)/h,B(4)/l
        def w(r,analytic):
            u=(1-r*r-yl)/(yh-yl)
            return 4*u*(1-u)*r**6/2/prod(1+p*(1-r*r)/4 for p in (a,b,x))
        val=acb.integral(w,(1-yh).sqrt(),(1-yl).sqrt(),rel_tol=B('1e-38'),abs_tol=B('1e-38'))
        assert val.imag.contains(0) and val.real>0
        return val.real
    return [cell(l,h) for l,h in zip(edges,edges[1:])]
Q=[bumps(u) for u in t]
cof=[(-1)**j*arb_mat([row[:j]+row[j+1:] for row in Q]).det() for j in range(4)]
cc=[v*B('.99')/max(map(abs,cof)) for v in cof]
assert all(abs(v)<1 for v in cc) and all(abs(dot(row,cc))<B('1e-29') for row in Q)
print('bumps',fmt(*cc))
for x in (256,0):
    delta=dot(bumps(x),cc)
    print('continuous',x,fmt(D(x)-delta,D(x)+delta,2*abs(delta)/D(x)))
