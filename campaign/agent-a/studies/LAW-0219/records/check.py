from flint import arb as A, ctx
from fractions import Fraction as F
import z3 as z
ctx.prec=180
rows=[('A',500,0,50),('C+',375,125,50),('C-',375,-125,50),
      ('U+',600,350,40),('V+',500,-350,40),
      ('U-',600,-350,40),('V-',500,350,40)]
rows=[(i,F(t,1000),F(x,1000),F(u,1000)) for i,t,x,u in rows]
def ar(v):
    return A(v.numerator)/v.denominator if isinstance(v,F) else A(v)
def out(tag,*xs):
    print(tag,*[x.str(10) if isinstance(x,A) else x for x in xs])
def cells(t,x,u):
    S=(t*t-x*x)**2
    J=((t-u)**2-(x-u)**2)**2
    assert t-u>abs(x-u) and t<1 and t+u<1
    return S,J,S-J
K=A.pi()/384
N=2*10**12
eps=F(1,1000)
def infer(h):
    a,c,d,u,v,w,z=h
    return a/(c*d).sqrt(),((v-u)/(v+u)-(z-w)/(z+w))/2
targets=(A(1)/A(2).sqrt(),A(7)/11)
def errs(vs): return [abs(v/t-1) for v,t in zip(vs,targets)]
def evaluate(tag,cosine,rad,drift=False):
    hs=[]
    fail=A(0)
    for i,t,x,u in rows:
        if drift and i[0] in ('C','U'):
            u*=2
        assert t>2*u
        sq=ar(t*t-x*x)
        d=sq-2*ar(u)*(ar(t)-ar(x)*cosine)
        assert d>0
        s,j=K*sq**2,K*d**2
        h=1-(j*A(1,str(rad))/ (s*A(1,str(rad)))).sqrt()
        hs.append(h)
        if rad:
            for p in (s,j):
                fail+=2*(-N*p*ar(eps)**2/3).exp()
        if tag=='aligned':
            out(i,'first, joint, h',s,j,h)
            assert h.overlaps(ar(2*u/(t+x)))
    values=infer(hs)
    out(tag,'clock, arm, relative errors',*values,*errs(values))
    if rad:
        out('simultaneous failure bound',fail)
        assert fail<A('.01')
        assert all(e<A('.05') for e in errs(values))
    return values
evaluate('aligned',A(1),0)
evaluate('sampling',A(1),'.001')
evaluate('sampling and angle',A('.9995','.0005'),'.001')
for case in (evaluate('transverse',A(0),0), evaluate('drift',A(1),0,True)):
    assert errs(case)[0]>A('.05')

# Separate, direct marginal-volume estimator for the two panels.
a,c,d,u,v,w,y=[(ar(cells(t,x,u)[0])).sqrt().sqrt() for i,t,x,u in rows]
k=(a+ar(F(3,5)))/2
# U± have equal invariant volume, V± likewise. Use externally known k only as an evaluator.
delta=(u*u-v*v)/(4*k)
out('marginal verification, external k for arm', c/a, (k*k+delta**2-(u*u+v*v)/2).sqrt()/k)

# Independent rational feasibility witness for the full two-bit censoring law.
def q(a): return z.Q(a.numerator,a.denominator)
jkeep,okeep=z.Reals('jkeep okeep')
for i,t,x,u in rows:
    s,j,o=cells(t,x,u)
    T,X=t,x
    if i[0]=='C':
        T*=F(11,10)
        X*=F(11,10)
    if i[0] in ('U','V'): X*=F(9,10)
    S,J,O=cells(T,X,u)
    m=K*ar(J+2*O-j-2*o)
    assert m<A('.01')
    b=z.Solver()
    b.add(jkeep>=0,jkeep<=1,okeep>=0,okeep<=1,
          q(J)*jkeep==q(j), q(O)*okeep==q(o))
    assert b.check()==z.sat
    assert b.model()[jkeep].as_fraction()==j/J and b.model()[okeep].as_fraction()==o/O
    out(i,'sat joint keep, one-only keep, erased per trial',j/J,o/O,m)
    assert J*(j/J)+O*(o/O)==s
    if i!='A':
        b.add(jkeep==okeep)
        assert b.check()==z.unsat
out('all six altered labels require selective censoring')
def reflection(name,drift,speed=F(1),noise=False):
    hs=[]
    fail=A(0)
    for i,t,x,u in rows[1:]:
        if i in drift:
            u*=2
        sq=ar(t*t-x*x)
        d=ar((t-u)**2-(x-u*speed)**2)
        assert d>0
        s,j=K*sq**2,K*d**2
        fact=A(1,'.001') if noise else A(1)
        hs.append(1-(j*fact/(s*fact)).sqrt())
        for p in (s,j):
            fail+=2*(-N*p*ar(eps)**2/3).exp()
    c,d,u,v,w,z=hs
    dil=2*(d*c).sqrt()/(d+c)
    a=(w-u)/(w+u)
    b=(v-z)/(v+z)
    arm=2*a*b/(a+b)
    err=errs((dil*3/4,arm))
    out(name,'proper/lab, arm, relative errors',dil,arm,*err)
    if noise:
        out('failure bound',fail)
        assert all(e<A('.05') for e in err)
        if N==4*10**12: assert fail<A('.005')
    return err
group=['U+','U-','C+','C-']
assert all(e<A('1e-45') for e in reflection('group drift',group))
reflection('group drift plus noise',group,noise=True)
reflection('timelike v=.999',group,F(999,1000),True)
reflection('one sign drift',['C+','U+'])
N=4*10**12
reflection('larger budget',group,noise=True)
extra=[]
fail=A(0)
for t,u in ((F(1,2),F(1,20)),(F(3,8),F(1,10))):
    hs=[]
    for x in (F(1,8),F(-1,8)):
        s,j,_=cells(t,x,u)
        fact=A(1,'.001')
        hs.append(1-(ar(j)*fact/(ar(s)*fact)).sqrt())
        for p in (s,j):
            fail+=2*(-N*K*ar(p)*ar(eps)**2/3).exp()
    extra.append((hs[1]-hs[0])/(hs[1]+hs[0]))
a,c=extra
clock=a/c*(1-c*c).sqrt()
out('two mirrored clock settings',clock,'relative error',abs(clock/targets[0]-1),'failure bound',fail)
assert abs(clock/targets[0]-1)<A('.05') and fail<A('.005')
