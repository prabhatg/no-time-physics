"""Independent sign challenge. Only dimensionless scalar spectral profiles."""
from fractions import Fraction as Q
from math import prod,log1p
from scipy.integrate import quad
from flint import arb,ctx
ctx.prec=260

anchors=[Q(1,8),Q(1,2),Q(2)]
def deltas(xx):
    t=[Q(2**j) for j in range(2*len(xx)+5)]
    def numerator(z):
        return z*z*prod((z-x)**2 for x in xx)
    d=[numerator(-a)/prod(b-a for b in t if a!=b) for a in t]
    total=sum(map(abs,d))
    d=[v/total for v in d]
    assert sum(d)==sum(a*b for a,b in zip(d,t))==0
    for x in [Q(0)]+xx:
        for k in [1,2]:
            assert sum(a/(x+b)**k for a,b in zip(d,t))==0
    def delta(z):
        return numerator(z)/total/prod(z+b for b in t)
    assert sum(a/(64+b) for a,b in zip(d,t))==delta(64)
    return t,d,delta

def R(x):
    return arb(x.numerator)/x.denominator

def roots(t,r):
    # Positive lambda with G(-lambda)=0. One zero in each gap, then one beyond.
    lam=[]
    tails=[*t,t[-1]+sum(r)]
    for lo,hi in zip([Q(0)]+t,tails):
        for _ in range(170):
            x=(lo+hi)/2
            value=Q(1)+sum(w/(s-x) for w,s in zip(r,[Q(0)]+t))
            if value==0:
                lo=hi=x
                break
            if value>0: hi=x
            else: lo=x
        b=R(lo).union(R(hi))
        assert b>0
        lam.append(b)
    assert sum(lam).contains(R(sum(t)+sum(r)))
    return sum(b*b.log() for b in lam)

def box(x,n=10):
    unit=10**n
    lo,hi=round(float(x.lower())*unit)-1,round(float(x.upper())*unit)+1
    assert arb(lo)/unit<x and x<arb(hi)/unit
    return ('[%.*f,%.*f]'%(n,lo/unit,n,hi/unit))

def trial(xx):
    t,d,delta=deltas(xx)
    def base(z):
        return 1+1/z+sum(abs(v)/(z+a) for v,a in zip(d,t))
    print('anchors',*xx,'pole count incl massless',len(t)+1)
    print('contact 1 total weight 2 mass2 moment %.10g'%sum(abs(v)*a for v,a in zip(d,t)))
    print('reference G at anchors',*('%.9g'%base(z) for z in xx))
    budget=arb(1)/10**6
    shift=48*budget*(1+(1+2/budget).log())
    print('bound on independent mass shift to signed coefficient',box(shift))
    central=roots(t,[Q(1)]+list(map(abs,d)))
    print('lambda signed_48moment independent heldout_relative_64 heldout_relative_512')
    for x in [Q(-1,2),Q(0),Q(1,4),Q(1,2)]:
        weights=[Q(1)]+[abs(v)+x*v for v in d]
        assert min(weights)>0 and sum(weights)==2
        assert sum(a*b for a,b in zip(weights[1:],t))==sum(abs(v)*a for v,a in zip(d,t))
        cert=48*(central-roots(t,weights))
        if x:
            assert (cert>0 if x>0 else cert<0)
        else:assert cert.contains(0)
        def fn(y):
            z=y/(1-y)
            vf=1+1/z+sum(float(abs(v))/(z+float(a)) for v,a in zip(d,t))
            dv=float(delta(Q(z)))
            return 48*log1p(float(x)*dv/vf)/(1-y)**2
        val,_=quad(fn,0,1,points=[float(a/(1+a)) for a in [*xx,*t]],epsabs=1e-11,epsrel=1e-11)
        assert abs(val-float(cert))<1e-8
        print(x,box(cert),'%.9g'%val,*('%.9g'%(x*delta(z)/base(z)) for z in [Q(64),Q(512)]))
        print('sign survives mass budget',int(abs(cert)>shift))

if __name__=='__main__':
    trial(anchors)
    trial(anchors+[Q(64)])

def two_directions():
    print('exploratory shared 13-heavy-pole calibration')
    t,d,delta=deltas(anchors+[Q(64)])
    # remove the (z-64)^2 factor and restore l1 normalization of the direction.
    e=[v/(64+a)**2 for v,a in zip(d,t)]
    l1=sum(map(abs,e))
    e=[v/l1 for v in e]
    # same reference weights as the second trial. Use half the maximum
    # extension allowed when moving in the alternative direction.
    step=min(abs(v/w) for v,w in zip(d,e))/2
    assert sum(e)==sum(a*b for a,b in zip(t,e))==0
    for x in [Q(0)]+anchors:
        for k in [1,2]:
            assert sum(a/(x+b)**k for a,b in zip(e,t))==0
    def base(z):
        return 1+1/z+sum(abs(v)/(z+a) for v,a in zip(d,t))
    central=roots(t,[Q(1)]+list(map(abs,d)))
    for sign in [-1,1]:
        weights=[Q(1)]+[abs(v)+sign*step*w for v,w in zip(d,e)]
        assert min(weights)>0 and sum(weights)==2
        cert=48*(central-roots(t,weights))
        assert sign*cert>0
        gap=sign*step*sum(v/(64+a) for v,a in zip(e,t))/base(Q(64))
        assert sign*gap>0
        print('sign, step, signed 48moment, relative 64',sign,'%.9g'%step,box(cert),'%.9g'%gap)

if __name__=='__main__':
    two_directions()

def shuffle():
    # Two spinor pair resolutions, with the same marginal and adjusted count
    # scale in both vector completions. X,Y are uniform on the four atoms.
    atoms=list(map(Q,[1,2,16,32]))
    A,B=[sum(x**(-j) for x in atoms)/4 for j in [1,2]]
    target=16*arb.pi()**2
    mf=R(A)*(target/R(B)).sqrt()
    print('axis swap',A,B,'Mf',box(mf))
    store=[]
    for lo,p in [(0,Q(1,512)),(2,Q(1,2))]:
        # Swap the designated pair with probability p, leave all else fixed
        law={(u,v):Q(0) for u in atoms for v in atoms}
        for j,x in enumerate(atoms):
            y=atoms[2*lo+1-j] if j in (lo,lo+1) else x
            law[x,x]+=(1-p)/4
            law[x,y]+=p/4
        assert all(sum(law[u,t] for t in atoms)==sum(law[t,u] for t in atoms)==Q(1,4) for u in atoms)
        C,D=[sum(prob*((u+v)/2)**(-j) for (u,v),prob in law.items()) for j in [1,2]]
        x,y=atoms[lo:lo+2]
        assert (B-D)/(A-C)==1/x+1/y+2/(x+y)
        assert (C*C*B>A*A*D)==(lo==0)
        scale=(R(D)/target).sqrt()
        induced=48*(mf-R(C)/scale)
        values=[sum(R(prob)*(-R((u+v)/2)*scale*k).exp() for (u,v),prob in law.items()) for k in [1,10,100]]
        store.append([C,D])
        print('pair',x,y,'prob',p,'unscaled A B',C,D,'signed 48difference',box(induced))
        print('vector filter 1 10 100',*(box(m) for m in values))
    assert store[0][1]==store[1][1] and store[0][0]!=store[1][0]

if __name__=='__main__':
    shuffle()
