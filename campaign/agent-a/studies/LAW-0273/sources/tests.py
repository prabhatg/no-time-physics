"""Physical probe of the scalar orientation. Decimal input parameters in GeV."""
from flint import arb as F, ctx
from z3 import Solver, Reals, sat, unsat
from sympy import symbols, factor
ctx.prec=180
def row(label,*a):
    print(label,*[x.str(10) if isinstance(x,F) else x for x in a])
pi=F.pi()
v=F(246); mz=F('91.19'); mh=F(125)
gZ=2*mz/v
sw=F('29.57')/(F('29.57')+F(59)*5/3)
m=F(1100); n=F('9059.320649'); y=F('.02549897756')
u=y*v/F(2).sqrt()
D=((n-m)**2+4*u*u).sqrt()
d=(D-(n-m))/2
l=m-d; M=n+d
S=d/D; C=1-S
width=m*F('1e-14')/(16*pi)
row('light heavy d C S gZ sin2weak',l,M,d,C,S,gZ,sw)
row('GammaB ct_mm d/GammaB coherent_amplitude_bound',width,F('1.973269804e-13')/width,d/width,width/d)
k=m*m-l*l
row('light kappa 1pct_mass2 D_equal_kappa D_fraction0.1',k,k/100,k/mz**2,k/mz**2/10)
assert d>10**10*width
# Current convention Q=diag(1,-1,0), Lagrangian gZ Q /2.
def phase(E,i,j):
    if E<i+j:return F(0)
    b=(1-(i+j)**2/E**2)*(1-(i-j)*(i-j)/E**2)
    return b*b.sqrt()
def pair(E,show=True):
    E=F(E)
    assert E<l+M
    D1=C*C*phase(E,l,l)
    D2=phase(E,m,m)
    A=D1+D2
    B=2*C*phase(E,l,m)
    f=gZ**4*((sw-F('.5'))**2+sw**2)*E**2/(384*pi*(E**2-mz**2)**2)*F('3.89379372e11')
    if show:row('E sigma_match_fb sigma_pure_fb',E,f*B,f*A)
    if B>0:
        T=B/(A+B)
        q=(1+T.sqrt())/2
        def Fmix(t):
            return ((1-t)*A*t+(1+t)*B*(1-t))/(2*(A*t+B*(1-t)))
        if show:
            row('pure/match-1 exact_rival_t rival_q rival_rate/match-1',(A-B)/B,T,q,T*(A-B)/B)
            row('mixed t0,.25,.5,.75,1',*[Fmix(F(i)/4) for i in range(5)])
        assert abs(Fmix(T)-F(".5"))<F("1e-30")
        return A,B,f,T
for E in ['2199.994','2199.996','2199.999','2200.002','2200.1','2201','3000']:
    pair(E)
A,B,f,T=pair(3000,False)
assert abs((A-B)/B)<F('1e-10')
for E in ['2199.999','2200.002','2201']:
    a,b,ff,_=pair(E,False)
    row('fixed_3TeV_rival E sigma_fb Fmixed',E,(a*T+b*(1-T))*ff,((1-T)*a*T+(1+T)*b*(1-T))/(2*(a*T+b*(1-T))))
# Calibrated heavy cascade and ideal joint charge tags
gh=y*(m+n)*(n-m)/(F(2).sqrt()*D)
bw=phase(M,l,mh)
wh=gh**2*bw**(F(1)/3)/(16*pi*M)
wz1=S*C*M**3*phase(M,l,mz)/(16*pi*v**2)
wz2=S*M**3*phase(M,m,mz)/(16*pi*v**2)
row('h_partial Z_partial_pure Z_partial_aligned',wh,wz1,wz2)
# High-energy extrapolation, only Z production of one heavy and one light neutral
for E in [F(12000),F(30000)]:
    f=gZ**4*((sw-F('.5'))**2+sw**2)*E**2/(384*pi*(E**2-mz**2)**2)*F('3.89379372e11')
    row('E sigma_HB_fb expected_HB_10ab-1',E,2*S*phase(E,M,m)*f,2*S*phase(E,M,m)*f*10000)
# A finite flavor discriminator using flight lengths in units of the light mean
b=F('.1')
for eps in [F('1'),F('.9'),F('.5')]:
    row('relative_tau_eff aligned_conditioned_mixed',eps,2*eps/(1+eps)**2)
# Exploratory: projected transverse Z pair, both linear polarizations normal to plane
gll=-4*l*u*u/(D*v)
dim=C+v*gll/(F(3000)**2-mh**2)
row('h_ll_GeV normalized_TT_ll TT_BB F2Z_rival',gll,dim,F(1),(1-T)/2)
assert abs(dim-1)<F('2e-6')
# Independent matrix evaluation for arbitrary order and Higgs coordinates
import numpy as np
rng=np.random.default_rng(273)
def scalar(z,H,theta):
    r,w=H
    p=np.cos(theta)*np.array([w.conjugate(),-r.conjugate(),0,0])+np.sin(theta)*np.array([0,0,r,w])
    h=float(y)
    K=np.diag([float(m)**2]*4+[float(n)**2]).astype(complex)*abs(z)**2
    K[:4,:4]+=h*h*np.outer(p,p.conj())
    K[:4,4]=h*float(m+n)*p*z.conjugate()
    K[4,:4]=K[:4,4].conj()
    K[4,4]+=h*h*np.vdot(H,H)
    return K
for i in range(100):
    z=rng.normal()+1j*rng.normal()
    H=240*(rng.normal(size=2)+1j*rng.normal(size=2))
    theta=rng.uniform(0,np.pi/2)
    k1=scalar(z,H,theta);k2=scalar(z,H,np.pi/4)
    ref=np.linalg.eigvalsh(k2)
    assert np.max(abs(np.linalg.eigvalsh(k1)-ref))<1e-12*np.max(ref)
    U=np.diag(np.exp(1j*(abs(z)**2-1)*np.array([1,1,-1,-1,1])))
    assert np.max(abs(np.linalg.eigvalsh(U@k1@U.conj().T)-ref))<1e-12*np.max(ref)
print('100 constant-background isospectral controls passed')
t,a,b=symbols('t a b')
z=(1-t)*a*t+(1+t)*b*(1-t)-(a*t+b*(1-t))
assert factor(z-t*(b-(a+b)*t))==0
print('twice mixed numerator minus denominator',factor(z))
def test(tag,*constraints,result=unsat):
    solver=Solver()
    solver.add(*constraints)
    out=solver.check()
    print(tag,out)
    assert out==result
a,b,t,q,qa,qb=Reals('a b t q qa qb')
domain=[a>0,b>0,t>=0,t<=1,q>=0,q<=1,t==(2*q-1)**2]
match=(1-t)*a*t+(1+t)*b*(1-t)==a*t+b*(1-t)
test('other_root',*domain,match,t!=0,(a+b)*t!=b)
test('rival',*domain,match,t>0,a==b,result=sat)
test('two_distinct_ratios',*domain,match,t>0,qa>0,qb>0,a*qb!=b*qa,(1-t)*qa*t+(1+t)*qb*(1-t)==qa*t+qb*(1-t))
test('h_tags',*domain,match,q==.5,t>0)
test('zero_signal_with_no_losses',*domain,(1-t)*a*t+(1+t)*b*(1-t)==0,t!=1)
test('two_Z_breaks_rival',*domain,match,(1-t)/2==.5,t>0)
