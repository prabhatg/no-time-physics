"""Two oppositely directed ND insertions in the Euclidean magnetic kernel.
Beta = i b. No photon-slope or anomaly input. See crossed.md.
"""
from itertools import product
from functools import lru_cache
from math import factorial as fac
from collections import defaultdict
from sympy.polys.rings import ring
import sympy as S
import moments as m
R,a,b,c,W,E=ring('a,b,c,W,e',S.QQ)
one=R.one;zero=R.zero
s=[a,b,c];cyc=[(0,1,2),(1,2,0),(2,0,1)]
def poly(x):return x.as_expr().subs(S.Symbol('W'),1/m.U)
# Clifford basis as bit sets
@lru_cache(None)
def word(seq):
    sign=1;mask=0
    for i in seq:
        if (mask>>(i+1)).bit_count()%2:sign=-sign
        mask^=1<<i
    return mask,sign
@lru_cache(None)
def transports(i,z,d,k,spin,reverse=False):
    rows=[]
    for n in range(5):
        for w in product((0,1),repeat=n):
            h=sum(w);p=n-h
            if h>2 or p>2 or (h and not d) or (p and not z):continue
            # Exponential coefficient. At h=1 the proper-time distribution is Beta.
            coeff=s[i]**n*((-z)**p*d**h)*(1 if spin else 2**n)*(-1 if reverse else 1)**n/fac(n)
            j=None
            if h==1:
                m0=w.index(1)
                j=(i,m0 if reverse else p-m0,p)  # number of earlier magnetic insertions
            ops=[(k,6) if l else (0,1) for l in w]
            if spin:
                rows.append((p,h,j,sum(ops,()),coeff))
            else:
                for A in range(10):
                    B=A;v=coeff
                    for f,g in ops:
                        if B==f:B=g
                        elif B==g:B=f;v=-v
                        else:break
                    else:rows.append((p,h,j,A,B,v))
    return rows
def kernel(mass,kind,k,endpoint=True):
    z={0:(1,-1,0),4:(1,1,-2),1:(1,0,-1)}[mass]
    Q=kind=='Q';tw=kind=='T'
    d=(0,0,1) if Q else (1,-1,0)
    v=[s[i]*z[i] for i in range(3)]
    r=a*b*c*W;fix=r*sum(s[i]*z[i]**2 for i in range(3))/3
    orb=fix+sum(x*x for x in v)/6
    def tr(i):return transports(i,z[i],d[i],k,False)
    def spin(i,reverse=False):return transports(i,z[i],d[i],k,True,reverse)
    def parity(A):return 1 if A<6 else -1
    def vec(i):
        for p,h,j,A,B,vv in tr(i):
            if Q and i==2 and max(A,B)>=6:continue
            yield p,h,j,A,B,vv*(parity(A) if tw and i==2 else 1)
    T=[list(vec(i)) for i in range(3)]
    # Matrix entries of I and bare real antisymmetric plane generator J
    def J(f,g):return int(f==0 and g==1)-int(f==1 and g==0)
    @lru_cache(None)
    def cov(i,j,f,g,p):
        if f==g==4:return one*(z[i]*z[j] if not p else 0)
        if f>3 or g>3:return zero
        if i==j:return -sum(cov(i,l,f,g,p) for l in range(3) if l!=i)
        pref=-s[3-i-j]*W/2
        if p==0:return pref*int(f==g)*(1-2*E if f==3 else 1)
        if p==1:return -pref*(v[i]+v[j])*J(f,g)
        if f==g and f<2:
            return pref*(fix-(v[i]**2+v[j]**2)/3-v[i]*v[j])
        return zero
    @lru_cache(None)
    def bridge(i,ell,early,power,right,f,p):
        # (delta_iell - L_i A) M^T or (delta_iell - L_i^T A)(I-M)^T
        # polynomials in the two-plane generator J, represented by I,J,J^2=-I
        x=s[(i+1)%3]*s[(i+2)%3]*W
        t=one*(early+1)/(power+2)
        t2=t*(early+2)/(power+3)
        t3=t2*(early+3)/(power+4)
        l0=one*int(i==ell and endpoint)-x
        l1=x*v[i]*(-1 if right else 1)
        l2=x*(v[i]**2/3-fix)
        u0=(1-t) if right else t
        u1=(t-t2)*v[ell]*(1 if right else -1)
        u2=-(t-3*t2+2*t3)*v[ell]**2/3*(-1 if right else 1)
        if p==0:return l0*u0*int(f==k)
        if k==2:return zero
        if p==1:return (l1*u0+l0*u1)*J(f,k)
        return (l2*u0-l1*u1+l0*u2)*int(f==k)
    @lru_cache(None)
    def contraction(i,j,f,g,p,h,ins):
        # picks physical b^2 k^2. Spin-spin and YY terms each bring minus k^2,
        # beta^2=-b^2. Y-spin includes the derivative of M on the same edge.
        if h==2:
            return cov(i,j,f,g,2-p)+(orb*cov(i,j,f,g,0) if not p else zero)
        if h==0:
            if f!=6 or g!=6:return zero
            return r*d[i]*d[j]*(one if p==2 else orb+(fix if k==0 else zero) if not p else zero)
        if (f==6)==(g==6):return zero
        if g==6 and f<3:
            return d[j]*(bridge(i,*ins,False,f,2-p)+(orb*bridge(i,*ins,False,f,0) if not p else zero))
        if f==6 and g<3:
            return -d[i]*(bridge(j,*ins,True,g,2-p)+(orb*bridge(j,*ins,True,g,0) if not p else zero))
        return zero
    def sources(i,j,p,h,ins):
        if h==2:
            for f in range(5):yield f,f,contraction(i,j,f,f,p,h,ins)
            if p==1:
                for f,g in [(0,1),(1,0)]:yield f,g,contraction(i,j,f,g,p,h,ins)
        if h==1:
            for f in [k] if p!=1 else [1] if k==0 else []:
                yield f,6,contraction(i,j,f,6,p,h,ins)
                yield 6,f,contraction(i,j,6,f,p,h,ins)
        if h==0:yield 6,6,contraction(i,j,6,6,p,h,ins)
    answer=defaultdict(lambda:zero)
    def collect(who,p,h,vv):
        if vv:answer[who,h]+=vv
    def labels(ix):
        return [(j,l,ix[i]) for i,j,l in cyc if ix[j]==ix[l]]
    if not Q:
        for q0,q1,q2 in product(*T):
            p=q0[0]+q1[0]+q2[0];h=q0[1]+q1[1]+q2[1]
            if p>2 or h>2:continue
            ins=(q0[2] or q1[2] or q2[2]) if h==1 else None
            ls=labels([q0[3],q1[3],q2[3]])
            if not ls:continue
            rs=labels([q0[4],q1[4],q2[4]])
            for i,j,f in ls:
                for l,u,g in rs:
                    def cc(r,t):return contraction(r,t,f,g,p,h,ins)
                    vv=cc(i,l)-cc(i,u)-cc(j,l)+cc(j,u)
                    if vv:collect('cubic',p,h,-vv*q0[5]*q1[5]*q2[5]/2)
    for i,j,l in cyc:
        if Q and l!=2:continue
        for p,h,ins,A,B,vv in T[l]:
            def C(r,t):return contraction(r,t,A,B,p,h,ins)
            if Q:collect('cubic',p,h,-2*vv*(C(i,i)+C(j,j)-2*C(i,j)))
            else:collect('ghost',p,h,-vv*C(i,j))
    if Q:collect('triplet',0,0,-6*r*(orb+(fix if k==0 else zero)))
    for i,j,l in cyc:
        if tw and l!=2:continue
        vbos=T[l] if not Q or l==2 else [(0,0,None,A,A,one) for A in range(6,10)]
        for (px,hx,ix,U,x),(py,hy,iy,V,y),(pz,hz,iz,A,B,zz) in product(spin(i),spin(j,True),vbos):
            p=px+py+pz;h=hx+hy+hz
            if p>2 or h>2:continue
            ins=(ix or iy or iz) if h==1 else None
            for f,g,amp in sources(i,j,p,h,ins):
                if not amp:continue
                mask,sign=word((A,f)+U+(B,g)+V)
                if mask==0:collect('spin',p,h,amp*sign*(-4 if Q else -8)*x*y*zz)
    quart=[]
    for i,j,l in cyc:
        q=zero
        if Q and l==2:continue
        for (p,h,_,A,B,x),(p1,h1,_,C,D,y) in product(T[i],T[j]):
            if h+h1!=2 or p+p1 not in (0,2):continue
            if Q:
                weight=4*int(A==B and C==D)
                # One of the two lines is a fundamental scalar doublet.
                if (i!=2 and A!=0) or (j!=2 and C!=0):continue
            else:
                weight=int(A==B and C==D)+int(A==C and B==D)-2*int(A==D and B==C)
                if tw and l==2:weight*=parity(A)*parity(C)
            q+=x*y*weight*(one if p+p1==2 else (v[i]**2+v[j]**2)/6)/2
        quart.append((l,q))
    return answer,dict(quart)

def test(mass,kind):
    print(kind,mass,flush=True)
    x,u=kernel(mass,kind,0);y,v=kernel(mass,kind,2)
    out=0
    for h in (0,1,2):
        val=sum(x[t]-y[t] for t in set(x)|set(y) if t[1]==h)
        q=m.moments(poly(val),mass)
        print(h,S.factor(m.Qfield.to_sympy(q)),flush=True)
        out+=q
    pinch=sum(m.moments(poly(u[t]-v[t]),mass,t) for t in u)
    print('pinch',S.factor(m.Qfield.to_sympy(pinch)),flush=True)
    total=S.factor(m.Qfield.to_sympy(out+pinch))
    print('total',total,flush=True)
    return total

if __name__=='__main__':
    e,L=S.symbols('eps L')
    for a0 in (0,4):assert test(a0,'P')==0
    parts=[test(0,'T'),test(4,'T'),test(1,'Q')]
    assert S.cancel(parts[2]+8*e*(e+1)**2/(e-1))==0
    v=S.factor(parts[0]+parts[1]+8*parts[2])
    print('packet',v)
    print('residues',[S.limit(x.subs(L,4**(-e))/e,e,0) for x in parts])
    # Only after completing the crossed calculation, compare with the prior slope
    prior=[S.sympify(row.split(' ',4)[4],locals={'eps':e,'L':L}) for row in open('photon141.txt')][:3]
    def finite(x):
        return S.expand_log(S.factor(S.limit(x.subs(L,4**(-e))/e**2,e,0)),force=True)
    differences=[finite(x+2*y) for x,y in zip(parts,prior)]
    print('sector mixed + twice magnetic',differences)
    assert S.simplify(differences[0]+differences[1]+8*differences[2])==0
    c=finite(v)
    print('anisotropy',c)
    assert S.simplify(c+128*(1-S.log(2))/3)==0
    vertex=-2*c/(16*S.pi**2)
    legs=16*S.log(2)/S.pi**2
    for N in (1,2):
        x=(N+1)*(vertex+legs)
        pred=(N+1)*16*(1+2*S.log(2))/(3*S.pi**2)
        assert S.simplify(x-pred)==0
        print('N vertex, residue, total, residual',N,*[str(S.N(u,14)) for u in
              [(N+1)*vertex,(N+1)*legs,x,S.simplify(x-pred)]])
    u,vv=S.symbols('u v')
    spin=2*S.cosh(2*u)+2*S.cosh(2*vv)+4-8*S.cosh(u)*S.cosh(vv)
    j=S.Symbol('j')
    control=S.series(spin.subs({u:j*u,vv:j*vv}),j,0,6).removeO().expand()
    assert S.expand(control-j**4*(u*u-vv*vv)**2)==0
    print('one loop anisotropy / magnetic',S.expand((u*u+vv*vv)**2-(u*u-vv*vv)**2).coeff(u,2).coeff(vv,2))
