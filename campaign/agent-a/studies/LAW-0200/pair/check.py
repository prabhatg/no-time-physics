"""Independent Arb evaluation and SMT checks. No eigenvectors shared."""
from flint import arb as A,ctx
from itertools import product,combinations_with_replacement
import z3
ctx.prec=112
beta=A(235164)/10**8

def show(x):
    return int((x*10**10).floor().unique_fmpz())

def check(W):
    a=2*A.pi()/W
    V=(a*W)**3
    m=range(W)
    half=W//2
    def w(i):
        return (3*(2+a.cosh())/(2+(a*i).cos())-2).acosh()/a
    f=[w(i)**2-1 for i in m]
    k2=[(2*(a*i/2).sin()/a)**2 for i in m]
    d2=[4*w(i)**2*((2+(a*w(i)).cosh())*(a*i).sin()/((2+(a*i).cos())*(a*w(i)).sinh()))**2 for i in m]
    ix=list(product(m,repeat=3))
    x={p:(1+sum(f[i] for i in p)).sqrt() for p in ix}
    mag=beta*a*a*sum(1/u for u in x.values())/V
    def Z(q):
        den=A(0)
        for (i,j,l),u in x.items():
            v=x[(i+q[0])%W,(j+q[1])%W,(l+q[2])%W]
            den+=(u-v)*(u-v)/(2*u*v*(u+v))
        return den/V
    strength=Z((1,0,0))/k2[1]
    pre=strength/(8*V)
    C=[sum(d2[i]/(4*u**3) for (i,j,l),u in x.items())/V]
    for q in range(1,W):
        C.append(sum((f[(i+q)%W]+f[(i-q)%W]-2*f[i])/(2*u*k2[q]) for (i,j,l),u in x.items())/V)
    assert all(v>0 for v in C)
    def seagull(i,q):
        if q:return (f[(i+q)%W]-f[i])/k2[q]
        assert i in (0,half)
        return w(i)*a*(2+(a*w(i)).cosh())*(-1 if i else 1)/((2+(a*i).cos())*(a*w(i)).sinh())
    ms=ds=A(0)
    for p in ix[1:]:
        j=p[0]
        B=A(sum(k2[i] for i in p))
        h=[C[i]+mag*B for i in p]
        den=1-mag*sum(k2[i]/v for i,v in zip(p,h))
        assert den>0
        r=pre*(1/h[0]+mag*k2[j]/(h[0]**2*den))
        u=seagull(0,j)
        v=seagull(half,j)
        assert r>0 and u>0 and v<0
        ms+=r*u/2
        ds+=r*(v-u)/(4*w(half))
    print('slopes',W,show(ms),show(ds),show(w(half)))
    for cap in (256,1024):
        bound=ms*cap**2/(cap+w(half))
        print('lower',W,cap,show(bound))
        assert bound>1
    nu={8:112,12:62,16:43}[W]
    bound=2*(nu-w(half))*ms*99/100
    print('one percent floor obstruction',W,nu,show(bound))
    assert bound>1
    k=[2*(a*i/2).sin()/a for i in m]
    d=[2*w(i)*(2+(a*w(i)).cosh())*(a*i).sin()/((2+(a*i).cos())*(a*w(i)).sinh()) for i in m]
    J=[d]+[[(f[(i+j)%W]-f[i])/k[j] for i in m] for j in range(1,half+1)]
    counts={}
    for q in combinations_with_replacement(range(half+1),3):
        if not any(q):continue
        xx=xy=yy=A(0)
        den=A(0)
        for (i,j,l),u in x.items():
            v=x[(i+q[0])%W,(j+q[1])%W,(l+q[2])%W]
            g=1/(2*u*v*(u+v))
            h=J[q[0]][i]
            r=J[q[1]][j]
            xx+=h*h*g
            yy+=r*r*g
            xy+=h*r*g
            den+=(u-v)*(u-v)*g
        xx=C[q[0]]+mag*(k2[q[1]]+k2[q[2]])-xx/V
        yy=C[q[1]]+mag*(k2[q[0]]+k2[q[2]])-yy/V
        xy=-mag*k[q[0]]*k[q[1]]-xy/V
        assert xx>0 and xx*yy>xy*xy and den>0
        counts[q]=den/V
    print('positive static minors',W,len(counts),W**3-1)
    for n in (1,2):
        work=sum(pre*(1-(a*p[0]*n).cos())/counts[tuple(sorted(min(i,W-i) for i in p))] for p in ix[1:])
        print('work',W,n,show(work))
        if W==8:assert show(work)==[333982157,401015150][n-1]
    vals=[w(i) for i in m]
    xmax=w(half)
    coul=A(0)
    for p in ix[1:]:
        y=vals[(half+p[0])%W]
        charge=(xmax*xmax+y*y)/(4*xmax*y)
        coul+=pre*charge/counts[tuple(sorted(min(i,W-i) for i in p))]
    upper=xmax+coul+2*(1280-xmax)*ds*99/100
    print('charged ceiling',W,show(coul),show(upper))
    assert upper<0
    corner=x[half,half,half]
    test={8:44,12:29,16:25}[W]
    lower=2*(test-corner)*3*ms*99/100
    C3=A(0)
    for p in ix[1:]:
        y=x[tuple((half+i)%W for i in p)]
        charge=(corner*corner+y*y)/(4*corner*y)
        C3+=pre*charge/counts[tuple(sorted(min(i,W-i) for i in p))]
    high=corner+C3+2*(1024-corner)*3*ds*xmax/corner*99/100
    print('bulk',W,test,show(corner),show(lower),show(C3),show(high))
    assert lower>1 and ((high<0) if W<16 else (high>0))
    extra=corner+C3+2*(1280-corner)*3*ds*xmax/corner*99/100
    print("bulk at 1280",W,show(extra))
    assert extra<0
for W in (8,12,16):check(W)
def unsat(msg,*prem):
    s=z3.SolverFor('QF_NRA')
    s.add(*prem)
    assert s.check()==z3.unsat
    print(msg,'unsat')
o,y,b,w,t,k,z,c=z3.Reals('o y b w t k z c')
den=(o+y)**2-1
# Cleared rest kernel, including both orders and the seagull
unsat('factor', y*den-(y*y-1)*(o+y)!=y*o*(o+y)+o)
unsat('positive',o>0,y>=1,w>=y,y*z*den==y*o*(o+y)+o,z*(o+w)<o)
unsat('floor',z>=0,b>0,o>0,w>=1,b*o*o>(o+w),z*(o+w)>=b*o*o,z<=1)
# Positive spectral contact as frequency increases
unsat('monotone',t>o,o>0,c>0,k>=0,c*t*t*(o*o+k)<c*o*o*(t*t+k))
unsat('charged slope',w>0,c>0,y>0,b<0,4*z*w==c*(b-y),z>=0)

unsat('all positive completions',o>0,t>w,w>=y,y>0,2*(o+y)*(t-w)>o*o+t*t)

a,b,c,x,y,z=z3.Reals('a b c x y z')
unsat('Cauchy', (a*x+b*y+c*z)**2 + (a*y-b*x)**2 + (a*z-c*x)**2 + (b*z-c*y)**2 != (a*a+b*b+c*c)*(x*x+y*y+z*z))
