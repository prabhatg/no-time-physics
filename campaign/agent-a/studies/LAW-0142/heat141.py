"""Two-loop constant magnetic field in the background Feynman gauge.
See two-loop.md for edge normalization, pinches and DRED convention.
The three slots of a series hold coefficients of B^0, B^2 and B^4.
sh() represents sinh(kB)/B, with the missing B restored by shift.
"""
import sympy as S
from functools import lru_cache
from collections import defaultdict
from itertools import permutations
q=S.Rational
a,b,c,U,e,y=S.symbols('a b c U e y')
t=[a,b,c]
def add(*xs): return tuple(map(sum,zip(*xs)))
def scale(h,f):return tuple(h*u for u in f)
def mul(x,z):return tuple(sum(x[j]*z[i-j] for j in range(i+1)) for i in range(3))
def const(k):return (k,0,0)
def ch(k):return (1,k*k/2,k**4/24)
def sh(k):return (k,k**3/6,k**5/120)
def shift(f):return (0,f[0],f[1])
def geom(z):
    # z_i signed magnetic charge vector, scalar orbital factor
    w=[x*h for x,h in zip(t,z)]
    O=const(1)
    for i in w:O=mul(O,(1,-i*i/6,7*i**4/360))
    H=[(1/x,x*h**2/3,-x**3*h**4/45) for x,h in zip(t,z)]
    R=a*b*c/U
    _,l,m=add(*H)
    inv=scale(R,(1,-l*R,l*l*R*R-m*R))
    O=mul(O,scale(1/R,inv))
    # i E times spin, contract orbital momentum C+JQ with exp(-wJ).
    @lru_cache(None)
    def cov(i,j):
        if i==j:
            r,s=[v for v in range(3) if v!=i]
            u1,v1=cov(i,r);u2,v2=cov(i,s)
            return scale(-1,add(u1,u2)),scale(-1,add(v1,v2))
        u=mul(scale(-q(1,2),inv),add(mul(H[i],H[j]),(0,z[i]*z[j],0)))
        v=mul(scale(q(1,2),inv),add(scale(z[i],H[j]),scale(z[j],H[i])))
        return u,v
    return O,w,cov
def kernel(z,dd,nd,flavor=False,parent=False):
    O,w,cov=geom(z)
    def gram(i,j,h=0,plus=1,minus=1,plane=1):
        C,Q=cov(i,j)
        # h is a linear polynomial, use SymPy powers
        term=add(mul(C,ch(h)),shift(mul(Q,sh(h))))
        return add(scale(2*plane,term),const(plus*((2-2*e)*C[0]+dd[i]*dd[j])+minus*nd[i]*nd[j]))
    ans=const(0)
    if not flavor:
        # delta_{jk} (Pj-Pk)_i at left and analogous at right
        for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
            r=1 if parent or i!=2 else -1
            val=add(gram(j,j,2*w[i],1,r),gram(k,k,2*w[i],1,r),scale(-2,gram(j,k,2*w[i],1,r)))
            trace=add(scale(2,ch(2*(w[j]-w[k]))),const(8 if parent or i==2 else 0))
            ans=add(ans,scale(-q(1,2),mul(val,trace)))
            ans=add(ans,scale(-1,gram(j,k,2*w[i],1,r)))
        for i,j,k in permutations(range(3)):
            # leg i left times leg j right

            def pair(r,s):
                return gram(r,s,2*(w[i]+w[j]-w[k]),1,1 if parent else -1)
            ans=add(ans,scale(-q(1,2),add(pair(j,k),pair(k,i),scale(-1,pair(j,i)),scale(-1,pair(k,k)))))
    else:
        # 37: two fundamental hypers, one short vector. Include the triplet potential.
        val=add(gram(0,0,2*w[2]),gram(1,1,2*w[2]),scale(-2,gram(0,1,2*w[2])))
        ans=add(scale(-2,val),const(-6*y))
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
        if not parent and not flavor and k!=2:continue
        C,Q=cov(i,j)
        p=(2-2*e)*C[0]+dd[i]*dd[j]
        h=nd[i]*nd[j]
        outside=8 if parent else 4 if flavor else 0
        v=int(k==2 or not flavor)
        s=1 if parent or (flavor and k!=2) else -1 if not flavor else 0
        # 37: no ND momentum in spin numerator between fundamental fermions
        spin=add(scale(2*(v*p+s*h)-outside*(p+h),ch(w[i]-w[j])),
                 scale(-2*v*(p+h),ch(2*w[k]-w[i]-w[j])),
                 scale(-2*outside,add(mul(C,ch(w[i]+w[j])),shift(mul(Q,sh(w[i]+w[j]))))))
        ans=add(ans,scale(-4 if flavor else -8,spin))
    quart=[]
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
        def tr(i):return add(scale(2,ch(2*w[i])),const(8))
        if flavor:
            if k==2:continue
            Q=scale(4,add(scale(2,ch(2*w[2])),const(4)))
        elif parent:
            Q=add(mul(tr(i),tr(j)),scale(-2,ch(2*(w[i]+w[j]))),const(-8))
        elif k==2:
            Q=add(scale(4,mul(ch(2*w[i]),ch(2*w[j]))),scale(-2,ch(2*(w[i]+w[j]))),const(-8))
        else:
            l=i if i!=2 else j
            Q=add(mul(tr(l),scale(2,ch(2*w[2]))),scale(-2,ch(2*(w[i]+w[j]))))
        # Same-commutator tadpoles after the color Jacobi identity.
        if not flavor:Q=add(Q,scale(-4,shift(mul(sh(2*w[i]),sh(2*w[j])))))
        for l in (i,j):
            v=w[l];Q=mul(Q,(1,-v*v/6,7*v**4/360))
        quart.append((k,scale(q(1,2),Q)))
    return mul(O,ans),quart

# analytic dimension d=4-2e. Strip Gamma(e)^2. Keep two independent scales 1 and 4^-e.
Qfield=S.QQ.frac_field('eps','L')
E,l4=Qfield.gens
@lru_cache(None)
def gamma(i):
    if i==0:return 1
    return S.prod(E+k for k in range(i)) if i>0 else 1/S.prod(E-k for k in range(1,-i+1))
def fall(x,n):return S.prod(x-k for k in range(n))

@lru_cache(None)
def F4(i,j,d):
    # denominator shift d. i,j powers (a+b)^i c^j in 114
    D=2+d-E
    if j:return (i-2*D+2+j)*F4(i,j-1,d)/4-F4(i+1,j-1,d)/4
    # d/dc F= ((2D−3) F−a d/da F)/c
    return (-1)**i*gamma(-d)*gamma(-1-d)*(fall(2*D-3,i)-4**(1+d)*l4*fall(D-2,i))/(2*i-2*D+3)
@lru_cache(None)
def sun(i,j,k,d,mass):
    D=2+d-E
    if mass==4:
        # symmetrized a^i b^j = (ab)^min (a^diff+b^diff)/2
        lo,hi=sorted((i,j))
        def powSum(n):
            if n==0:return 1
            if n==1:return S.Symbol('h')/2
            return S.Symbol('h')*powSum(n-1)-(U-S.Symbol('h')*c)*powSum(n-2)
        h=S.Symbol('h')
        expr=S.Poly((U-h*c)**lo*powSum(hi-lo),h,c,U)
        return sum(Qfield.from_sympy(v)*F4(l,k+m,d-r) for (l,m,r),v in expr.terms())
    if mass==1: j,k=k,j # flavor neutral line b
    # B(k+1,D-k-1) B(i+k+2-D,j+k+2-D) Gamma(i+j+k+3-2D)
    return int(S.factorial(k))/fall(D-1,k+1)*gamma(i+k-d)*gamma(j+k-d)/S.prod(i+j+k+3-2*D+p for p in range(k+1))
def moments(expr,mass,pinch=None):
    out=defaultdict(lambda:S.Integer(0))
    for z0 in S.expand(expr).as_ordered_terms():
        if z0==0: continue
        f=z0.as_powers_dict()
        i,j,k,d=(int(f[arg]) for arg in [a,b,c,U])
        assert min(i,j,k)>=0 and d<=0,(z0,i,j,k,d)
        out[i,j,k,-d]+=z0/a**i/b**j/c**k/U**d
    tot=0
    for (i,j,k,d),v in out.items():
        if pinch is None: val=sun(i,j,k,d,mass)
        else:
            val=1
            for n,(m,p) in enumerate(zip((1,1,4) if mass==4 else (1,0,1) if mass==1 else (1,1,0),(i,j,k))):
                if n==pinch:continue
                if m==0:val=0;break
                val*=gamma(p-1)*(l4*int(4**max(0,1-p))/int(4**max(0,p-1)) if m==4 else 1)
        tot+=Qfield.from_sympy(S.cancel(v).subs(e,S.Symbol("eps")))*val
    return tot
def run(mass,parent=False,orders=(0,1,2),degree=1):
    z=[S.Integer(v) for v in {0:[1,-1,0],4:[1,1,-2],1:[1,0,-1]}[mass]]
    nd=[S.sqrt(y),-S.sqrt(y),0] if mass!=1 else [0]*3
    sun0,quart=kernel(z,z,nd,mass==1,parent)
    # y is the squared relative displacement in short mass units
    out=[]
    for order in orders:
        for diff in range(degree+1):
            def integrand(v,pinch=None):
                factor=sum(t[i] for i in ([2] if mass==1 else [0,1]) if i!=pinch)
                v=S.sympify(v); f=v.subs(y,0)
                return moments(f if not diff else (-factor)**(diff-1)*(v.diff(y)-factor*f/diff)/S.factorial(diff-1),mass,pinch)
            v=integrand(sun0[order])
            for k,r in quart:v+=integrand(r[order],k)
            v=Qfield.to_sympy(v)
            print(mass,parent,order,diff,S.factor(v),flush=True)
            out.append(v)
    return out
def sqed():
    # One complex hyper doublet. The generic flavor triangle counts two
    # orientations. The D-term vacuum contraction gives 3 scalar products.
    z=list(map(S.Integer,[1,-1,0]))
    ss,qq=kernel(z,z,[0,0,0],True,False)
    tad=mul((1,-a*a/6,7*a**4/360),(1,-b*b/6,7*b**4/360))
    for n in range(3):
        f=S.sympify(ss[n]).subs(y,0)
        v=moments(f,0)
        for k,r in qq:v+=moments(r[n],0,k)
        w=S.factor(Qfield.to_sympy(v/2+3*moments(tad[n],0,2)))
        print('SQED',n,w)
        eps=S.Symbol('eps')
        assert S.cancel(w-(eps**2*(eps+1)/(eps-1) if n==2 else 0))==0
if __name__=='__main__':
    eps,ell=S.symbols('eps L')
    sqed()
    for mass in [0,4]:
        assert all(v==0 for v in run(mass,True))
    for mass in [0,4,1]:
        assert all(v==0 for v in run(mass,False,(0,1)))
    parts=[run(m,False,(2,),4) for m in (0,4,1)]
    # One triangle from each long mass and eight 37 kernels. There are
    # two conjugate copies of this packet per physical stack brane.
    for order,(x1,x2,x3) in enumerate(zip(*parts)):
        total=S.factor(x1+x2+8*x3)
        print('packet',order,total)
        physical=total.subs(ell,S.exp(-eps*S.log(4)))
        assert S.limit(physical/eps,eps,0)==0
        finite=S.expand_log(S.simplify(S.limit(physical/eps**2,eps,0)),force=True)
        print('finite',order,finite)
        if order==0:assert finite==0
        if order==1:
            assert S.simplify(finite-64*(1-S.log(2))/3)==0
            poles=[S.limit(w.subs(ell,1)/eps,eps,0) for w in (x1,x2,x3)]
            assert poles==[16,16,-4]
            print('simple poles',poles)
            vertex=-8*finite/(16*S.pi**2)
            kinetic=-16*2*S.log(2)/S.pi**2
            K=vertex+kinetic
            assert S.simplify(K+32*(1+2*S.log(2))/(3*S.pi**2))==0
            for N in [1,2]:
                print('USp',2*(N+1),'vertex, legs, total slope / g²',
                      *[str(S.N((N+1)*v,13)) for v in (vertex,kinetic,K)])
