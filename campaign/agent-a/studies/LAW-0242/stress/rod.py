"""Linear stress, recoil phase space, and a certified matched-support counterexample."""
from math import cos, sin, pi, sqrt
from fractions import Fraction as F
from scipy.integrate import quad
import z3 as z
import sympy as sp
from mpmath import mp
mp.dps=55

a,b,x,y,v,t,k,m=z.Reals("a b x y v t k m")
def test(label,*props,out=z.unsat):
    S=z.SolverFor('QF_NRA')
    S.add(*props)
    assert S.check()==out
    print(label,out)
test("conformal cancellation",a!=0,t>0,x==-a,t*(x+a)**2!=0)
test("omit binding guard",a!=0,t>0,x==-a,t*(x*x+2*x*a)<0,out=z.sat)
test("massive wave positivity",k>=0,k<t,t>0,x*x<=k*k,t*t<=x*x)
test("recoil threshold zero",m>0,k>0,t>0,y>0,y*y==t*t+k*k,2*m*t==2*m*y+k*k)
test("subluminal rival",v>=0,2*v<=1,x>=.45,y<=1.55,y>=.45,v*v*y>=x)
test("neglected beam nodes",k==t,t>0,x==k,x*x==t*t,out=z.sat)
u=sp.Symbol('u',real=True)
for h in [2,3]:
    B=(sp.cos((2*h+1)*u)/(2*h+1)-sp.cos((2*h-1)*u)/(2*h-1))/2
    assert sp.trigsimp(sp.diff(B,u)+sp.sin(u)*sp.cos(2*h*u),method='fu')==0
    assert sp.integrate(sp.cos(2*h*u)*sp.sin(u)**2,(u,-sp.pi/2,sp.pi/2))==0
    w=F((-1)**h,2)*(F(1,(2*h-1)**2)+F(1,(2*h+1)**2))
    assert sp.integrate(u*sp.sin(u)*sp.cos(2*h*u),(u,-sp.pi/2,sp.pi/2))==2*sp.Rational(w.numerator,w.denominator)
print('symbolic mode, mass and stress identities verified')
# Exact integral enclosure using the constant Laurent coefficient of a finite series.
def compliance(c,d,N=48):
    # cos((2s+1)u)/cos(u) = sum_{j=-s}^s (-1)^(s-|j|) exp(2iju)
    def A(s,j):return F((-1)**(s-abs(j)),2*s+1) if abs(j)<=s else F(0)
    p={i: (c*(A(2,i)-A(1,i))+d*(A(3,i)-A(2,i)))/2 for i in range(-3,4)}
    # |κ−1| ≤ |c|+|d| by the pointwise defining integrals
    r=abs(c)+abs(d)
    assert r<F(55,100)
    # Put all powers over one common denominator.
    from math import lcm
    D=lcm(*(a.denominator for a in p.values()))
    ints={i:int(-a*D) for i,a in p.items()}
    z={0:1}; total=1
    for _ in range(N):
        new={}
        for i,X in z.items():
            for j,Y in ints.items():new[i+j]=new.get(i+j,0)+X*Y
        z=new
        total=total*D+z[0]
    e=r**(N+1)/(1-r)
    val=F(total,D**N)-1
    return val-e,val+e
print('η ζ_lower ζ_upper strength ratio bounds for matched static response')
for ic,j in [(5,76654961186),(10,151236835464),(15,223971047672)]:
    c=F(ic,100); l=F(j,10**12); d=F(j+1,10**12)
    assert compliance(c,l)[1]<0< compliance(c,d)[0]
    strength=lambda h: 1+F(17,225)*c-F(37,1225)*h
    assert strength(d)>F(1001,1000)
    print(c,l,d,strength(d),strength(l))
# Fermi gauge and conformal gauge. T0φ denotes the Fourier amplitude of the trace.
def verify(v,h,z):
    # argument z=cos angle, h=momentum/frequency, dimensionless u=πx/L
    a=v*h*z
    b=h*z
    sm=cos(pi*a/2)/(1-a*a)
    quad1=lambda f:quad(f,0,pi/2,epsabs=1e-12)[0]
    stress=quad1(lambda u:cos(u)*cos(a*u))
    dipole=quad1(lambda u:sin(u)*(sin(a*u)/a if a else u))
    trace=stress-b*b*dipole
    tidal=(1-b*b)*dipole
    assert max(abs(trace-(1-b*b)*sm),abs(trace-tidal))<1e-10
    return trace
def show(*a):print(*['%.10g'%x for x in a])
omega=.02
M=2.435e27
print('v mRatio normalized amplitudes: perpendicular, half, parallel')
for v in [1.e-5,.5]:
    for z in [1.,.99,.5,0.]:
        h=sqrt(1-z*z)
        show(v,z,*(verify(v,h,t) for t in [0,.5,1.]))
print('rest_energy v mRatio k/Ω kRecoil/Ω angular longwave exact, Γ[eV], Γrecoil/Γ−1 (NA at threshold)')
for mass in [1.e9,1.e24]:
    for v in [1e-5,.5]:
        # L=πv/Ω, m_eff=mass/2, x01=1/sqrt(mass*Ω)
        T0=2*sqrt(mass*omega)*v/pi
        for z in [1.,.99,.5,0.]:
            h=sqrt(1-z*z)
            def avg(y):
                return quad(lambda t:((1-(y*t)**2)*cos(pi*v*y*t/2)/(1-(v*y*t)**2))**2,0,1)[0]
            lw=1-2*h*h/3+h**4/5
            assert abs(avg(h)-lw)<1.0e-11 if v==1.e-5 else avg(h)<=lw+1.e-12
            if h==0:
                show(mass,v,z,h,h,lw,avg(h),0.)
                continue
            gamma=T0**2*omega*h*avg(h)/(12*pi*M*M)
            # Nonrelativistic recoil shell. Avoid cancellation even for ω/M ~ 1e-26.
            a=omega/mass
            hr=h*sqrt(2/(1+a+sqrt((1+a)**2-a*a*h*h)))
            assert abs(1-sqrt(z*z+hr*hr)-a*hr*hr/2)<1e-14
            R=hr/h*avg(hr)/avg(h)/(1+a*sqrt(z*z+hr*hr))
            assert abs(R-1)<3*a+1e-14
            # The last fraction rounds to zero in double precision on heavy examples.
            aa,zz,vv=map(lambda value:mp.mpf(str(value)),(a,z,v))
            hh=mp.sqrt(1-zz**2)
            rr=hh*mp.sqrt(2/(1+aa+mp.sqrt((1+aa)**2-aa*aa*hh*hh)))
            def J(y):return mp.quad(lambda t:((1-(y*t)**2)*mp.cos(mp.pi*vv*y*t/2)/(1-(vv*y*t)**2))**2,[0,1])
            R0=rr/hh*J(rr)/J(hh)/(1+aa*mp.sqrt(zz**2+rr**2))
            assert abs(R0-R)<1e-14
            show(mass,v,z,h,hr,lw,avg(h),gamma,R0-1)
# Recalibration after inspecting the other design. Averages of K_j and of u² cos(2ju).
j=[2,3,4]
A=sp.Matrix([[sp.Rational((-1)**h*2*h,4*h*h-1) for h in j],
             [sp.Rational((-1)**h,2*h*h) for h in j]])
delta=A.nullspace()[0]
delta=delta/(2*sum(abs(t) for t in delta))
assert A*delta==sp.zeros(2,1)
ratio=1+sum(delta[i]*sp.Rational((-1)**h,2)*(sp.Rational(1,(2*h-1)**2)+sp.Rational(1,(2*h+1)**2)) for i,h in enumerate(j))
assert ratio!=1
print('fixed B,I coefficients and vertex ratio',*delta,ratio)
