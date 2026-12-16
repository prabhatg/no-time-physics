from flint import arb as A,ctx
from z3 import Solver,Reals,Q,sat,unsat
ctx.prec=190
one=A(1)
def out(*a):return ' '.join('%.10g'%float(x) for x in a)
def H(z):return z*z*(3-z)/(1+z)
def inverse(h):
    assert 0<h<1
    l=A(0)
    r=one
    for _ in range(104):
        m=(l+r)/2
        if H(m)<h:l=m
        elif H(m)>h:r=m
        else:
            eps=A('1e-29')
            assert H(m-eps)<h<H(m+eps)
            l,r=m-eps,m+eps
            break
    return (1-r)/r.sqrt(),(1-l)/l.sqrt()
z=(3-A(5).sqrt())/2
h=H(z)
assert h>one/4
print('v delta parallel+ parallel- transverse two-way ratio')
for v in [A('-.6'),A(0),A('.6')]:
    for d in [A(0),A('.0001'),A('.001'),A('.01')]:
        g2=one/(1-v*v)
        a=d*g2
        assert a<1
        p=((1-d).sqrt()+a*v)/(1-a)
        q=((1-d).sqrt()-a*v)/(1-a)
        t=one/(1-a).sqrt()
        assert (p*p-1-a*(p+v)**2).contains(0)
        assert (q*q-1-a*(q-v)**2).contains(0)
        assert (t*t-1-a*t*t).contains(0)
        R=(p+q)/(2*t)
        assert (R*R-1-d*(g2-1)/(1-a)).contains(0)
        print(out(v,d,p,q,t,R))
def intervals(n,double):
    # 3 boost counts + 2 x 2 chord counts + 2 x 2 duration counts.
    eps=(12*A(440).log()/A(10)**n).sqrt()
    r=(1+eps)/(1-eps)
    if double:r=r*r
    # L_2/L_1 from overlap inversions, times from direct counts
    hi=inverse(h/r)[1]
    lo=inverse(h*r)[0]
    F=hi/lo*r.sqrt()
    # gamma=1/2(y+1/y-z^2/y), y=4, z^2=7
    a,b=4/r**(one/4),4*r**(one/4)
    x,y=7/r.sqrt(),7*r.sqrt()
    gl=(a+(1-y)/a)/2
    gh=(b+(1-x)/b)/2
    assert gl>1
    return eps,F,gl**2,gh**2
def bound(R,G):
    return (R**2-1)/(G*R**2-1) if R>1 else A(0)
for n in [6,9,12,15]:
    eps,f,G,Hg=intervals(n,False)
    _,F,glo,ghi=intervals(n,True)
    print('n, eps, direct ratio factor, compatible ratio factor, compatible G endpoints',n,out(eps,f,F,glo,ghi))
    for d in map(A,['0','.0001','.001','.01']):
        r=((1-d)/(1-d*A(25)/16)).sqrt()
        lower=bound(r/F,ghi)
        upper=bound(r*F,glo)
        print('d, compatible outer bounds, nonzero',out(d,lower,upper),bool(lower>0))
        if n==12 and A('.0009')<d<A('.0011'):assert lower>0
# Algebra and adversaries
p,q,x,y,v,c,g,r=Reals('p q x y v c g r')
def test(label,expected,*clauses):
    s=Solver()
    s.add(*clauses)
    status=s.check()
    print(label,status)
    assert status==expected
    if status==sat:print('witness',*(str(i)+'='+str(s.model()[i]) for i in (p,q,x,y,v,c,g,r) if s.model()[i]!=None))
test('inversion',unsat,g>1,x>=0,x*g<1,r*(1-x*g)==1-x,x*(g*r-1)!=r-1)
test('no boost',sat,x==Q(1,100),g==1,r*(1-x*g)==1-x,r==1)
test('unequal squared length restores time ratio',sat,x==Q(1,100),g==Q(25,16),r*(1-x*g)==1-x,y*r==1,y>0)
test('kinematics do not set coupling',sat,x==0,y==0,g==Q(25,16),r*(1-x*g)==1-x,p==1,q==2,p!=q)
test('extra Ward premise',unsat,p>0,q>0,v!=0,(p-q)*v==0,p!=q)
