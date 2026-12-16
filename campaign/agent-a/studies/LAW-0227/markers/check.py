import sympy as s
from flint import arb as A,ctx
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
ctx.prec=196
def H(z,U,V):return z*z*(1+2*(U-z)*(V-z)/(U*V-z*z))
def verify():
    y,m,d=s.symbols('y m d')
    a=m+d; b=m-d
    def cap(m,a,l):
        c=m-a*y
        g=lambda r:(r+c)**2*(2*r-c)/4
        y0=l*m/(1+l*a)
        y1=(1+m)/(1+a)
        r=s.integrate(y**3,(y,0,y0)) if l>0 else 0
        return s.factor(32*(r+s.integrate(g(y),(y,y0,s.Rational(1,2)))+s.integrate(g(1-y),(y,s.Rational(1,2),y1))))
    U=1-a*a;V=1-b*b
    z=(1-d)**2-m*m
    I=s.factor(U**2*cap(m,a,1)+V**2*cap(-m,-b,-1))
    print('intersection',I)
    assert s.cancel(I-H(z,U,V))==0 and s.cancel(4*d*d-(U-z)*(V-z)/z)==0
    assert s.cancel((I/U**2).subs(m,0)-(1-d)**2*(1+2*d)/(1+d)**2)==0
    z,U,V=s.symbols('z U V')
    for t in [z,U,V]:print('slope',t,s.factor(H(z,U,V).diff(t)))
def solve(U,V,J,outer):
    if J>=min(U,V)**2:return A(0)
    l=A(0);r=min(U,V)
    for _ in range(90):
        z=(l+r)/2
        test=H(z,U,V)
        if test<J:l=z
        elif test>J:r=z
        else:
            margin=A("1e-32")
            assert H(z-margin,U,V)<J and H(z+margin,U,V)>J
            l,r=z-margin,z+margin
            break
    z=l if outer else r
    return (U-z)*(V-z)/z
def independent(U,V,g):
    # Original frame integration at level time t; common three-ball volume by slicing.
    U,V,g=map(float,[U,V,g])
    m=(V-U)/(2*g)
    T=np.sqrt(U+(m+g/2)**2)
    def section(t):
        # integrate spatial x by polynomial pieces; transverse disk area = pi * min(r1²,r2²,r3²)
        a=m+g/2;b=m-g/2
        lo=max(-t,a-(T-t));hi=min(t,b+T-t)
        if hi<=lo:return 0
        pts=sorted([lo,hi]+[v for v in [m,(t*t-(T-t)**2+a*a)/(2*a) if a else 0,(t*t-(T-t)**2+b*b)/(2*b) if b else 0] if lo<v<hi])
        def disk(x):return min(t*t-x*x,(T-t)**2-(x-a)**2,(T-t)**2-(x-b)**2)
        return sum((q-p)*(disk(p)+4*disk((p+q)/2)+disk(q))/6 for p,q in zip(pts,pts[1:]))
    return 24*quad(section,0,T,epsabs=1e-10,epsrel=1e-10,limit=300)[0]
def fmt(x):return f'{float(x):.8g}'
def main():
    print('dt gap² overlap naive_over_true FI_gap U-conditional')
    for j in (0,1,-1,5,-5,10,-10,14,-14,15):
        t=A(j)/10
        U=A(15);V=(4+t)**2-1;W=A(8);Z=(3+t)**2-1
        k=2-t*t
        if k<=0:print('causal, rejected',j);continue
        z=(U+V+k-((U+V+k)**2-4*U*V).sqrt())/2
        J=H(z,U,V)
        assert abs(J-independent(U,V,k.sqrt()))<A('2e-6')
        assert J>1 and min(U,V,Z,W)>1
        x=solve(U,V,J,True)
        assert abs(solve(V,U,J,True)-k)<A("1e-24")
        assert abs(x-k)<A('1e-24') and abs((V-U+W-Z)/2-t)<A('1e-40')
        h=2*z*(U-z)*(V-z)*(3*U*V-z*z)/(U*V-z*z)**2
        dg=h*2*k.sqrt()/(1-U*V/(z*z))
        fi=dg**2/(J*(1-J/(U*U)))
        naive=solve(U,U,J,True)
        print(*map(fmt,[t,k,J,(naive/2).sqrt(),fi]))
        for power in (6,9,12,15):
            e=(3*A(240).log()/10**power).sqrt()
            lo=(1-e).sqrt();hi=(1+e).sqrt()
            TL=((V+W)*lo-(U+Z)*hi)/2
            TH=((V+W)*hi-(U+Z)*lo)/2
            eT=max(abs(TL/lo-t),abs(TH/lo-t),abs(TL/hi-t),abs(TH/hi-t))
            kmin=solve(U*lo,V*lo,J*(1+e),False)/hi
            kmax=solve(U*hi,V*hi,J*(1-e),True)/lo
            L=(kmin+max(A(0),abs(t)-eT)**2).sqrt()
            R=(kmax+(abs(t)+eT)**2).sqrt()
            rel=max(1-L/A(2).sqrt(),R/A(2).sqrt()-1)
            print('cell',j,power,fmt(eT),fmt(rel),eT<A('.01'),rel<A('.01'))
if __name__=="__main__":verify();main()
