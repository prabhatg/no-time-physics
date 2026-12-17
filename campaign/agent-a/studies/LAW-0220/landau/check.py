from flint import arb as A,ctx
import sympy as s
import z3 as z
ctx.prec=220
def out(tag,*args):
    print(tag,*[x.str(13) if isinstance(x,A) else x for x in args])
x,y,b=s.symbols('x y b', real=True)
def cov(v,a,f): return s.diff(f,v)-s.I*a*f
def h(f,ax,ay): return -cov(x,ax,cov(x,ax,f))-cov(y,ay,cov(y,ay,f))
ax=-b*y/2
ay=b*x/2
chi=b*x*y/2
for i in (0,1):
    f=s.exp(-b*(x*x+y*y)/4)*(x-s.I*y)**i
    assert s.expand(h(f,ax,ay)-b*(2*i+1)*f)==0
    g=s.exp(s.I*chi)*f
    assert s.expand(h(g,0,b*x)-b*(2*i+1)*g)==0
    # Removing q^2 A^2 destroys the first identity
    assert s.expand(h(f,ax,ay)-(ax**2+ay**2)*f-b*(2*i+1)*f)!=0
    print('matched eigenmode, two gauges, seagull removal fails',i)
r=A('.045556987482','2.22e-13')/A('.06504655897','1.06e-12')
def levels(b,x):
    E=-x.exp()*(-x).ei()
    return E/b,(2-(1+2*x)*E)/b
for B in (40,240):
    for k2 in (24,32):
        q=A(k2)
        x=q/B
        w0,w1=levels(B,x)
        out('b Q W0 W1, minimal n=0 floor/cap, minimal n=1 floor/cap',B,k2,w0,w1,1/(q+B+1),1/(q+B),1/(q+3*B+1),1/(q+3*B))
        assert w0>1/(q+B)
        D=(26*(-A(25)).exp()).sqrt()
        space=4*D/(q-1)+A.pi()**2/(100**2*(q-1)**2)
        a=q.sqrt()-1
        time=(-5*a).exp()/(2*a)
        prep=A('.002')/(q-1)
        err=space+time+prep+A('.00001')
        out('finite, extra mode contamination, total incl read',space+time,prep,err)
        assert space+time<A('.00001')
        out('resolved cap, compressed cap, minimal floor after errors',w1+err,w1+r/q**2+err,1/(q+3*B+1)-err)
        if B==240:
            assert w1+err<0
            assert w1+r/q**2+err<-A('.00035')
            assert 1/(q+3*B+1)-err>A('.0012')
        else:
            assert w1+r/q**2+2*err < 1/(q+3*B+1)
for v in ((-A(50)).exp(),A(1)):
    d=1+levels(40,v)[1]
    out('x, analytic continuation denominator t=1 b=40',v,d)
    assert (v<1 and d<0) or (v==1 and d>0)
w,t,m,e=z.Reals('w t m e')
def check(tag,*f):
    g=z.Solver();g.add(*f)
    a=g.check()
    print(tag,a)
    assert a==z.unsat
check('resolvent cannot exceed bare projection',1+t*w>0,t>=0,m*(1+t*w)==w,m>w)
check('first-order cone pass lacks positivity',w<=-z.Q(35,100000),m>=0,w==m)
check('weak-field remainder',e>=0, (1-e)>(1-3*e+5*e*e)*(1+e)**2)
