"""Independent closed-walk differentiation on both transverse branches."""
from functools import lru_cache
from itertools import product
from flint import arb as A, acb as C, ctx

ctx.prec=192
kap=A(1)/10**6
roots=[r for r in product((-1,0,1),repeat=4) if sum(map(abs,r)) == 2]
origin=(0,0,0,0)

def out(*args):
    print(*(v.str(13) if isinstance(v,A) else v for v in args))

def loop(E,k,angle):
    """Accumulate J+, J- and J+ J- over walks ending at a given site."""
    assert all(abs(v)<4 for v in angle.values())
    @lru_cache(None)
    def phase(t,w):
        return C(-E*t/2,k*w/2).exp()
    zero=(0,C(0),C(0),C(0))
    layer={origin:(1,C(0),C(0),C(0))}
    coeff=[]
    for n in range(1,7):
        nxt={}
        for q,(m,F,G,H) in layer.items():
            for r in roots:
                u=tuple(a+b for a,b in zip(q,r))
                if max(map(abs,u))>6-n or sum(map(abs,u))>2*(6-n):continue
                t=q[0]+u[0]
                w=q[1]+q[2]+u[1]+u[2]
                v=angle[r]
                P=v*phase(t,w)
                Q=v*phase(-t,-w)
                a,b,c,d=nxt.get(u,zero)
                nxt[u]=(a+m,b+F+m*P,c+G+m*Q,d+H+F*Q+G*P+m*v*v)
        layer=nxt
        if n>=2:
            count,_,_,H=layer[origin]
            assert H.imag.contains(0)
            val=H.real/n
            if n<=3:assert val.contains(0)
            if n==4:assert not val.contains(0)
            coeff.append(val)
            out('length',n,'closed',count,'projected Hessian',val)
    v=24*kap*(E/2).exp()
    assert v<1
    # |angle_r| <= 4, midpoint time span at most n/2 on a closed walk.
    tail=16*v**7*(7-6*v)/(24*(1-v)**2)
    return sum(a*kap**i for i,a in enumerate(coeff,2))+A(0,tail)

def mode(k,odd):
    b=(k/2).sin()
    y=b*b
    d=(k/2).cos()
    if odd:
        # x=sin^2(p0/2) is the negative root of -yx^2+g x+h=0.
        g=18-18*y-4*y*y
        h=36*y-4*y**3
        x=(g-(g*g+4*y*h).sqrt())/(2*y)
        c=(1-x).sqrt()
        s=(-x).sqrt()
        E=2*c.acosh()
        den=(2+y)**2-c*c
        u=c*d*(3+y)/den
        w=d*(2+y+c*c)/den
        z=-s*b/(3-y)
        assert ((2+y)*u-c*d-c*w).contains(0)
        assert (-c*d*u+2-d*w-s*b*z).contains(0)
        assert (-c*u-d+(2+y)*w).contains(0)
        assert (s*b+(3-y)*z).contains(0)
        # a10=u, a12=1, a13=w, a01=i z and antisymmetric partners
        angle={r:C((r[1]-r[2])*(u*abs(r[0])+w*abs(r[3]))
                   +r[1]*abs(r[2])-r[2]*abs(r[1]),z*r[0]*(abs(r[1])-abs(r[2])))
               for r in roots}
        der=16*(-s*u*(d+w)-c*b*z)
    else:
        c=((2-d*d)/(d*d)).sqrt()
        E=2*c.acosh()
        f=[a/(2+a*a) for a in (c,d,d)]
        angle={r:C(r[3]*sum(f[i]*abs(r[i]) for i in range(3))) for r in roots}
        der=8*(E/2).sinh()*(c*f[0]**2-f[0])
    out('odd' if odd else 'row','k E derivative',k,E,der)
    shift=-2*E*loop(E,k,angle)/der
    scaled=shift/(kap**4*(2*k*k)**3)
    assert not scaled.contains(0)
    out('delta E^2/e^2, normalized',shift,scaled)
    return scaled

previous=None
for n in (3,2):
    k=A.pi()/n
    row=mode(k,False)
    odd=mode(k,True)
    assert not (odd-row).contains(0)
    out('odd minus row normalized',odd-row)
    if previous is not None:
        assert not (odd-previous).contains(0)
        out('odd held-out minus first',odd-previous)
    previous=odd

# Exploratory continuity bracket after observing opposite signs on the two rays.
lo=mode(A('1.46380'),True)
hi=mode(A('1.46383'),True)
assert lo<0 and hi>0
out('bracket endpoint normalized shifts',lo,hi)
