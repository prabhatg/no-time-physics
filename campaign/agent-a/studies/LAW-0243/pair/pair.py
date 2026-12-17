from math import sqrt,pi,sin,cos
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
import z3
def say(tag,*xs):print(tag,*('%.10g'%x for x in xs))
def result(tag,*constraints,expected=z3.unsat):
    s=z3.SolverFor('QF_NRA');s.add(*constraints)
    r=s.check();assert r==expected
    print(tag,r)
w,b,h,u,y,k,t=z3.Reals('w b h u y k t')
result('weight',w>0,b*2*w==4*w**2,b!=2*w)
result('inverse moment',w>0,b==2*w,y*(2*w)**2==b,2*w*y!=1)
result('positive quartic completion',k>=1,12+4*h*u+k*h*h*u*u<=0)
result('bulk null',h==-4,w>0,y==w*(4+h),y!=0)
result('dimer residual',h==-4,w>0,y==w*(3+h),y!=0,expected=z3.sat)
result('unmeasured cubic',t!=h,(4+h)**2!=(4+t)**2,h>=-4,h<=0,t>=-4,t<=0,expected=z3.sat)
# one harmonic ground-to-two transition, plus first-order cubic correction at fixed linear frequency
A=np.diag(np.sqrt(np.arange(1,9)),1)
for w in [.2,1.,3.7]:
    Q=(A+A.T)/sqrt(2*w); P=1j*sqrt(w/2)*(A.T-A)
    X=2.7;g=w*w/X # derivative wrt dimensionless h
    V3=g*Q@Q@Q/6
    T=P@P-w*w*Q@Q-X*w*w*Q
    Td=-X*g*Q@Q/2-3*V3
    E=w*(np.arange(len(A))+.5)
    mix=sum(T[2,j]*V3[j,0]/(E[0]-E[j]) for j in range(1,len(E)))
    mix+=sum(V3[2,j]*T[j,0]/(E[2]-E[j]) for j in range(len(E)) if j!=2)
    assert abs(T[2,0]+sqrt(2)*w)<1e-12
    assert abs(Td[2,0]/T[2,0]-.25)<1e-12
    assert abs((mix+Td[2,0])/T[2,0]-1/3)<1e-12
    say('dimer frequency direct mixing full',w,*[x.real/T[2,0].real for x in (Td[2,0],mix,mix+Td[2,0])])

# mechanical input and LAW-0242 scalar convention in eV
hb=6.582119569e-16; hc=1.973269804593025e-7
d=5.431e-10/4; v=8430.; c=299792458.
slope=(hb*v/d)**2
x=(2*pi*hb*12.3e12)**2; G=(2*pi*hb*15.5e12)**2
natom=5e22/(2.329e-3); mass=c**2/1.602176634e-19/natom
m=.020; W=.5*m*1e-6; M=2.435e27; density=.4e9*(100*hc)**3
yr=31557600/hb
mult=pi*density*yr/(12*m*M*M*W)
lo=m+W;hi=m+2*W
base=mass*slope*(d/hc)**2
say('atoms/kg mass B_per_site linear_flat_cap',natom,mass,base,base*natom*mult)

for n in [2,3]:
    K=np.linalg.solve(np.array([[1.,4,9],[2.,4,2],[4.,0,4]])[:n,:n],np.array([slope,x,G])[:n])
    assert min(K)>0
    def energy(q):return 4*sqrt(sum(k*sin(q*j/2)**2 for j,k in enumerate(K,1))) # sum of two mode energies
    def deriv(q):return 4*sum(k*j*sin(q*j) for j,k in enumerate(K,1))/energy(q)
    assert abs(energy(pi/2)**2/4-x)<1e-14
    predicted=energy(pi)/(4*pi*hb*1e12)
    say('bonds, coefficients eV2',n,*K)
    say('Gamma THz relative_error',predicted,predicted/15.5-1)
    # all crossings occur below pi/3, where derivative is positive
    assert 2*sqrt(K[0])>hi
    ql,qh,qc=[brentq(lambda q:energy(q)-z,0,pi/3,xtol=1e-16) for z in (lo,hi,(lo+hi)/2)]
    area=quad(energy,ql,qh,epsabs=1e-24)[0]/pi
    center=W*energy(qc)/(pi*deriv(qc))
    assert abs(area/center-1)<1.e-6
    area_all=quad(energy,0,pi,epsabs=1e-14)[0]/pi
    say('qcenter linewidth qspacing_length_m',qc,qh-ql,pi*d/(qh-ql))
    say('B_pair_per_site Bpair_to_linear Bband_to_pair Bband_to_linear',area_all,area_all/base,area/area_all,area/base)
    say('events/kgyr continuum all_tuned toy_tuned_10meV',natom*area*mult,natom*area_all*mult,natom*(lo+hi)/2*mult)
    for h in [0,-2,-4]:
        say('h relative_rate continuum/kgyr',h,(1+h/4)**2,natom*area*mult*(1+h/4)**2)
    for N in [10**5,10**6,10**7,10**8]:
        modes=range(int(ql*N/(2*pi))+1,int(qh*N/(2*pi))+1)
        total=2*sum(energy(2*pi*j/N) for j in modes)/N
        say('periodic N distinct_lines same_chains_kgyr',N,len(modes),natom*mult*total)
    for N in [8,33,128]:
        D=np.zeros((N,N));X=np.arange(N,dtype=float);X-=np.mean(X)
        for j,k in enumerate(K,1):
            dmat=np.eye(N)[j:]-np.eye(N)[:-j]
            D+=k*dmat.T@dmat
        assert np.max(abs((D@X)[n:-n]))<1e-13
        vals,U=np.linalg.eigh(D);om=np.sqrt(vals[1:]);modes=U[:,1:]
        positions=modes.T@X *sqrt(mass)*d/hc
        b1=(positions*om)**2
        mat2=(modes.T@D@modes).diagonal()
        V=(om+mat2/om)/sqrt(2)
        b2=V*V/om
        B=mass*(d/hc)**2*(X@D@X)
        I=mass*(d/hc)**2*(X@X)
        assert abs(sum(b1)/B-1)<1e-9 and abs(sum(b1/om**2)/I-1)<1e-9
        assert abs(sum(b2)/(2*sum(om))-1)<1e-9 and abs(sum(b2/(2*om)**2)/sum(1/(2*om))-1)<1e-9
        say('free N boundary_B/site pair_B/site Ipair/I',N,B/N,sum(b2)/N,sum(1/(2*om))/I)
# Independent finite axial momentum treatment, differential response at center energy
from math import sqrt as sq
w0=(lo+hi)/2
for angle in [0,.5,1]:
    P=angle*sq(w0**2-m*m)*d/hc
    q=brentq(lambda q:(energy(q)+energy(q-P))/2-w0,0,pi/3,xtol=1e-15)
    w1,w2=energy(q)/2,energy(q-P)/2
    J=(deriv(q)+deriv(q-P))/2
    # off-diagonal bond Fourier virial
    pot=sum(K[j-1]*(abs(np.exp(1j*j*q)-1)**2+abs(np.exp(1j*j*(P-q))-1)**2) for j in [1,2,3])
    amplitude=sq(w1*w2)+pot/(2*sq(w1*w2))
    assert abs(amplitude-w0**2/(2*sq(w1*w2)))<1e-12
    ratio=(amplitude*(1-(P*hc/d/w0)**2)/w0)**2*deriv(qc)/J
    say('abs_cosine phase_shift q split_eV response_ratio',angle,P,q,w1-w2,ratio)
    assert abs(ratio-1)<1e-5

# Isotropic Cartesian harmonic Debye model with one longitudinal and two transverse modes
kd=(6*pi**2*5e28)**(1/3)
Btot=0;rate=0
for multiplicity,cs in [(1,8430),(2,5840)]:
    Emax=2*hb*kd*cs
    assert Emax>hi
    area=3*W*(hi+lo)*(hi*hi+lo*lo)/(4*Emax**3)
    r=area*natom*mult
    say('Debye speed Emax Bpair/site kgyr_single',cs,Emax,3*Emax/4,r)
    rate+=multiplicity*r;Btot+=multiplicity*3*Emax/4
say('Debye all Bpair/site kgyr',Btot,rate)
