"""Validated Taylor flow + continuous interval obstruction for reduced gauge equations."""
from flint import arb as A,arb_series as S,ctx
from gauge import exact,cy,tc,groups,X,delta,reps
from fractions import Fraction as R
from functools import lru_cache
ctx.prec=144;ctx.cap=12
pi=A.pi()
def cv(q):return A(q.numerator)/q.denominator
def project(v):return v[0]-R(3,5)*v[1]-R(2,5)*v[2]
def obstacle():
    b,B=exact('')
    print('SM',project(b),*[project(v) for v in zip(*B)],'top',project(cy))
    assert project(b)==R(44,5) and project(cy)==0
    assert [project(v) for v in zip(*B)]==[3,R(-13,5),12]
    for a,r in zip(groups,reps):
        b,B=delta(r)
        w=[project(v) for v in zip(*B)]
        print(a,project(b),*w)
        if a!='Q':
            assert project(b)>=0 and sum(min(v,0) for v in w)>=-4
    # x >=5, at most six Dirac multiplets active. All schedules allowed.
    k=44/(10*pi)-A('26.6')/(5*8*pi*pi)
    span=(A(10)**A('15.5')/A('91.19')).log()
    P=A('59.05')-3*A('29.52')/5-2*A('8.37')/5
    print('k span Pmax Pend',k,span,P,P-k*span)
    assert P-k*span<-3
@lru_cache(None)
def coeff(tag):
    b,B=exact(tag)
    return ([-cv(v)/(2*pi) for v in b],[[-cv(v)/(8*pi*pi) for v in row] for row in B],
        [cv(v)/(32*pi**3) for v in cy],[cv(v)/(2*pi) for v in tc])
def dot(a,b):return sum((x*y for x,y in zip(a,b)),0)
def rhs(tag,X):
    b,B,c,t=coeff(tag)
    y=[1/v for v in X[:4]]
    out=[dot(r,y)+y[3]*j+i for r,i,j in zip(B,b,c)]+[dot(t,y)*X[3]-9/(16*pi*pi)]
    if len(X)>4:
        v=X[4]
        out[0]+=v*3/(320*pi**3)
        out[1]+=v/(64*pi**3)
        out[3]-=X[3]*v/(8*pi*pi)
        out.append(v*((5*v/2+3*y[3])/(8*pi*pi)-(9*y[0]/20+9*y[1]/4)/(2*pi)))
    return out
def series(tag,V,d):
    x=[S([v],prec=d+1) for v in V]
    for i in range(d):
        y=rhs(tag,x)
        for v,u in zip(x,y):v[i+1]=u[i]/(i+1)
    return x
def step(tag,V,h,d):
    # enclose every intermediate point with an invariant Picard box
    H=A(0).union(h)
    box=[v+A(0,z) for v,z in zip(V,[2,2,2,3,.25])]
    for j in range(4):
        if box[3]>V[3].lower()/4:break
        box[3]=V[3]+A(0,V[3].lower()/2)
    assert all(x>0 for x in box[:4])
    for _ in range(2):
        image=[x+H*f for x,f in zip(V,rhs(tag,box))]
        if all(i.lower()>b.lower() and i.upper()<b.upper() for i,b in zip(image,box)):break
        box=[i.union(b)+A(0,'.03') for i,b in zip(image,box)]
    else:raise RuntimeError('invariant box failed',V,box)
    assert min(v.lower() for v in image[:3])>5
    # Taylor polynomial through d-1 at initial data. dth jet on tube.
    P=series(tag,V,d-1);E=series(tag,image,d)
    out=[]
    for p,e in zip(P,E):
        t=e[d]
        for i in reversed(range(d)):t=p[i]+h*t
        out.append(t)
    return out
def advance(tag,x,span,d=7):
    n=int(float(span.upper())*4)+1
    for _ in range(n):
        x=step(tag,x,span/n,d)
    return x
f=(A('2.435e18')*A('.938272')).sqrt()
G=A('1555850')
def calc(tag,masses,bracket,stress=False,d=7):
    x=list(map(lambda y:A(str(y)),X))
    if stress:
        x=[v+A(0,e) for v,e in zip(x,['.05','.05','.10','.04'])]
    prev=A('91.19');active=''
    for m in sorted(masses,key=float):
        if m is prev:continue
        # all simultaneous masses are shared objects in this table
        x=advance(active,x,(m/prev).log(),d)
        active+=''.join(c for q,c in zip(masses,tag) if q is m)
        prev=m
    lo,hi=map(A,bracket)
    assert lo>prev
    x=advance(active,x,(lo/prev).log(),d)
    assert x[0]>x[1],(tag,x)
    end=advance(active,x,(hi/lo).log(),d)
    assert end[0]<end[1],(tag,end)
    J=(hi/lo).log()
    # Use a single interval step (arbitrary stopping time on the bracket).
    y=step(active,x,A(0).union(J),d)
    r=rhs(active,y)
    assert r[0]<r[1]
    # difference directly avoids decorrelating the common scale
    gap=x[2]-x[0]+A(0).union(J)*(r[2]-r[0])
    print('box',tag or 'SM',bool(stress),d,*bracket,'gap',gap.mid().str(10),gap.rad().str(6),'ends',gap.lower().str(10),gap.upper().str(10),flush=True)
    return gap
if __name__=='__main__':
    obstacle()
    a=A(60000)
    for tag,l,h in [('', '1.0851e13','1.0853e13'),('D','5.487e12','5.489e12'),('DL','1.122e13','1.124e13'),('L','2.345e13','2.347e13'),('DLLL','5.68e13','5.69e13'),('DUQQ','3.53e17','3.54e17'),('DDQQE','3.76e17','3.78e17'),('DDUQQL','4.20e17','4.22e17')]:
        q=calc(tag,[a]*len(tag),(l,h))
        assert q>A('.25') or q<A('-.25')
    for tag,n,m,l,h in [('DDQL',1,f,'5.810e15','5.811e15'),('DDUQQL',4,G,'1.0193e17','1.0195e17'),('DUQQ',3,G,'8.745e16','8.747e16'),('DDQQE',3,G,'9.296e16','9.298e16')]:
        t=[a]*len(tag);t[n]=m
        for d in (6,8):
            q=calc(tag,t,(l,h),d=d)
            assert abs(q)<A('.25')
    for tag,m,i,lo,hi in [('DDQL',f,1,'4.75e15','7.09e15'),('DDUQQL',G,4,'8.4e16','1.25e17')]:
        t=[a]*len(tag);t[i]=m
        calc(tag,t,(lo,hi),stress=True)
