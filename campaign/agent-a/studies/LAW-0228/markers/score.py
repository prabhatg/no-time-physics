"""Deterministic design certificates. Arbitrary correlations allowed."""
from fractions import Fraction as F
from flint import arb as A,ctx
import z3 as z

ctx.prec=160
def fmt(x):
    return '%.9f'%float(x.mid())
def arb(r):
    return A(r.numerator)/r.denominator

def refute(name,*bad):
    s=z.SolverFor('QF_NRA')
    s.set(timeout=10000)
    s.add(*bad)
    result=s.check()
    print(name,result)
    assert result==z.unsat

a,b,u,v,x,y,p,q=z.Reals('a b u v x y p q')
Q=z.Q
refute('incident energy minimum',a>=0,b>=0,x<=a,y>=-b,x-y==p,a-b==q,2*a<p+q)
refute('positive energy kicks',a*a==1+p*p,b*b==1+q*q,a>0,b>0,p>q,(a-b)**2>=(p-q)**2)
base=[a>=0,b>=0,a+b<=Q(3,2),u>=1,v>=1,u*u==1+a*a,v*v==1+b*b]
refute('weighted RMS',*base,4*(b*u+a*v)**2>25*(a+b)**2/4)
# convexity of speed -> momentum using tangent lower bound at v=.6
refute('momentum tangent',p>=0,x>=0,x<1,p*p*(1-x*x)==x*x,p<Q(3,4)+Q(125,64)*(x-Q(3,5)))
refute('half window escape',*base,5*a>3*u,5*b>3*v)
refute('summed range squared',a>=0,b>=0,a<=Q(3,2),b<=Q(3,2),a*a+b*b>Q(3,2)*(a+b))

def vertices(start,end,s):
    # (t,x) along worldline, velocity on each outgoing segment
    return [(start,F(1),s),(F(4),1+s*(end-start)/2,-s),(end,F(1),F(0))]
def out(t,path):
    x=F(1)
    for start,x0,s in path:
        if t>=start:x=x0+(t-start)*s
    return x
def kick(path):
    e,p=F(1),F(0)
    spent=returned=F(0)
    for t,x,s in path:
        E=F(5,4) if s else F(1)
        P=s*E
        assert E**2-P**2==1
        k=(abs(P-p)+E-e)/2
        h=(abs(P-p)-E+e)/2
        d=1 if P>p else -1
        assert k>=0 and h>=0 and e+k==E+h and p+d*k==P-d*h
        spent+=k
        returned+=h
        e,p=E,P
    assert spent==returned and spent<=F(3,2)
    return spent
def records(path,n):
    rec=[]
    for j in range(n+1):
        t=F(7,2)+F(j,n)
        x=out(t,path)
        U,V=t*t-x*x,(t-1)**2-x*x
        assert U>V>1 and x>=F(7,10)
        rec.append((U**2,V**2))
    return rec
def reader(rec):
    pts=[]
    for r,s in rec:
        U,V=arb(r).sqrt(),arb(s).sqrt()
        t=(U+1-V)/2
        x=(t*t-U).sqrt()
        pts.append((t,x))
    d=pts[(len(pts)-1)//2][1]
    total=A(0)
    for (t,x),(u,y) in zip(pts,pts[1:]):
        total+=((u-t)**2-(y-x)*(y-x)).sqrt()
    return d,total
print('gaps path energy same_records_as_rest D T D_read T_read')
for n in [1,9,65,257]:
    h=F(1,n)
    for key,width,sign in [('rest',0,0),('out',1,1),('hidden+',h,1),('hidden-',h,-1)]:
        w=F(width)
        path=vertices(4-w/2,4+w/2,F(3,5)*sign)
        energy=kick(path)
        rec=records(path,n)
        same=rec==records([],n)
        assert same==(n==1 or key!='out')
        d,t=reader(rec)
        D=arb(out(F(4),path))
        T=arb(1-w/5)
        assert abs(d-D)<arb(h/2)
        assert abs(t-T)<arb(h*F(9,8))
        if key=='out':
            assert abs(t-T-arb(h/5))<A('1e-38')
        print(n,key,energy,same,*map(fmt,(D,T,d,t)))

print('gaps log10lambda dt dx D_bound D_pass T_bound T_pass')
for n in [1,9,65,257]:
    m=1+2*(n+1)
    for k in [6,9,12,15]:
        eps=(3*A(40*m).log()/10**k).sqrt()
        # worst absolute bounds over all four designs.
        r=eps/(1-eps)
        dt=A('16.25')*r
        dx2=(9+dt)*dt+A('20.25')*r
        if dx2>=A('.49'):
            print(n,k,fmt(dt),'open open False open False')
            continue
        dx=dx2/(A('.7')+(A('.49')-dx2).sqrt())
        beta=3/A(13).sqrt()
        L=dx+beta/(2*n)
        row=[n,k,fmt(dt),fmt(dx),fmt(L),L<A('.01')]
        if 2*n*(dt+dx)>=1-beta:
            print(*row,'open False')
            continue
        b=(beta+2*n*dx)/(1-2*n*dt)
        T=A(9)/(8*n)+2*n*(dt+b*dx)/(1-b*b).sqrt()
        print(*row,fmt(T),T<A('.01'))
