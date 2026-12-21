"""Validated Taylor enclosures of the geometric likelihood at three specified parameter points."""
from flint import arb as A,arb_series as S,arb_mat as M,ctx
from math import ceil
p=16
ctx.prec=172;ctx.cap=p+1
pi=A.pi()
rows=[s.split() for s in open('desi_mean.txt') if not s.startswith('#')]
col=lambda a:M([[q] for q in a])
mat=lambda path:M([[A(x) for x in l.split()] for l in open(path)])
Q=mat('desi_cov.txt').inv()
sn=mat('full20.dat')
sig=list(map(A,['.0046','.0895','.00015']))
C=M([[sig[i]*sig[j]*A(r) for j,r in enumerate(row)] for i,row in enumerate(
    [['1','.46','-.66'],['.46','1','-.33'],['-.66','-.33','1']])]).inv()
def quad(x,B):return (x.transpose()*B*x)[0,0]
U,D=[1/A(x).sqrt() for x in ['1090.9','1060.9']]
b=3*A('.02236')/(4*A('.00002472'))
X=[A('.6')*(1+(pi*(2*i+1)/40).cos()) for i in range(20)]
def score(label,o,h,c=None):
    o,h=A(o),A(h)
    R=A('.0000418')/h**2
    de=1-o-R
    inv=1/de.sqrt()
    def root(t,y):
        dark=de*t**8 if c is None else (t**2/(inv+y*(1/A(c))))**2
        return (R+o*t*t+dark).sqrt()
    def series(t,r):
        v=S([t,1]); y=S([r])
        for j in range(1,p+1):
            f=-2*v/root(v,y)
            y[j]=f[j-1]/j
        return y,(f/(3*(1+b*v*v)).sqrt()).integral()
    # Bound the p-th Taylor coefficient at every intermediate point.
    def step(t,r,s,dt):
        assert dt<0
        a=series(t,r)
        e=series(t.union(t+dt),r.union(r-2*dt/o.sqrt()))
        def inc(i):
            v=e[i][p]
            for j in range(p-1,0,-1):v=a[i][j]+dt*v
            return dt*v
        return r+inc(0),s+inc(1)
    ts=[1/(1+A(z)).sqrt() for z,_,_ in rows]+[(-x/2).exp() for x in X]+[D,U,A(0)]
    t=A(1);r=A(0);s=A(0);vals={}
    for i in sorted(range(len(ts)),key=lambda i:-float(ts[i])):
        target=ts[i]
        if not (t-target).contains(0):
            n=ceil(float((t-target)/(target+A('.012')))*125)
            dt=(target-t)/n
            for j in range(n):
                r,s=step(t,r,s,dt)
                t=t+dt
            t=target
        else:assert i<13 and any(rows[m][0]==rows[i][0] for m in vals if m<13)
        vals[i]=(r,s)
    dc=vals[34][0]
    rd=s-vals[33][1];rs=s-vals[34][1]
    bao=[]
    for i,(z,data,kind) in enumerate(rows):
        u=ts[i];dm=vals[i][0];dh=u**4/root(u,dm)
        f=dm if kind.startswith('DM') else dh if kind.startswith('DH') else (A(z)*dm**2*dh).root(3)
        bao.append(f/rd-A(data))
    a=quad(col(bao),Q)
    k=quad(col([o.sqrt()*dc-A('1.7502'),pi*dc/rs-A('301.471'),A(0)]),C)
    j=quad(col([A(1)]+[-5*(vals[i+13][0]/x.expm1()).log()/A(10).log() for i,x in enumerate(X)]),sn)
    costs=[a,k,j,a+k+j]
    assert all(v.rad()<A('1e-6') for v in costs),costs
    print(label,'BAO CMB SN total',*(v.str(11,radius=False) for v in costs))
score('Lambda','.30441','.68314')
score('sat','.33890','.62922','1')
score('free','.30033','.67941','.68973')
