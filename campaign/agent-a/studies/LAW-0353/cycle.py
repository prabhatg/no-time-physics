"""Independent finite-cycle checks, paired Dirac plus two complex scalars."""
import csv
from math import expm1, exp, log, log1p, sqrt, sin, cos, pi
import numpy as np
from scipy.integrate import quad
from scipy.special import expn
from flint import arb, ctx

ctx.prec = 180
HBARC = .1973269804                 # eV um
H0 = 67400 / 3.085677581491367e22 * 6.582119569e-16
TARGET = 3 * .685 * (2.435e27 * H0)**2
FAC = 1 / (8*pi*pi)                 # s=p^2, 2 integral d4p/(2pi)^4
Q = 1023

def series(n):
    """Retain odd m<=Q. Bound omitted positive terms by integral_Q^infty x^-5 dx."""
    m2 = arb(n)**(-2)
    A = 6 / arb.pi()**2
    v = sum(1/(m*(m*m-4*m2)*(m*m-m2)) for m in range(1,Q+1,2))
    tail = 1/(4*arb(Q)**4 * (1-4*m2/Q**2)*(1-m2/Q**2))
    enclosure = A * v.union(v+tail)
    assert enclosure.rad() < arb('1e-12')
    return enclosure

def kinetic(r,w,theta):
    """Generalized problem in normalized site variables."""
    I = np.eye(len(r))
    D = np.roll(I,-1,axis=0).astype(complex) - I
    D[-1,0] = -1 if theta==pi else np.exp(1j*theta)
    D /= np.sqrt(w)
    return D.conj().T @ (D/r[:,None])

def signed_moments(n):
    """Exact integer traces, flat unit k and unit w, via one source and symmetry."""
    def run(seam):
        v = [1]+[0]*(n-1)
        out = []
        for j in range(n+1):
            out.append(n*v[0])
            v = [2*v[i] - (seam if i==0 else 1)*v[i-1]
                 - (seam if i==n-1 else 1)*v[(i+1)%n] for i in range(n)]
        return out
    a,b = run(-1),run(1)
    d = [x-y for x,y in zip(a,b)]
    assert d[:-1] == [0]*n and d[n]==4*n*(-1)**(n+1)
    # A uniform positive scalar mass-square offset of .01 spoils even moment 1.
    assert (100*a[1]+a[0])-100*b[1]==n
    return d[n]

def transfer(r,w):
    """Independent current recurrence for tr(product) - 2 at squared momentum s."""
    cells = list(zip(map(float,r),map(float,w)))
    def delta(s):
        a,b,c,d = 1.,0.,0.,1.
        extra = 0.
        for x,y in cells:
            c += s*y*a
            d += s*y*b
            extra += s*y*b + x*c
            a += x*c
            b += x*d
            # Remaining transfer terms are nonnegative. Huge deltas are negligible.
            if extra > 1.e230: return float('inf')
        return extra
    return delta

def spectrum(masses2):
    """log(det_pi/det_0) from all antiperiodic eigenvalues alone."""
    inv = tuple(map(float,1/masses2))
    def logratio(s):
        a = sum(log1p(s*u) for u in inv)
        return -log(-expm1(-a)) if a<.7 else -log1p(-exp(-a))
    return logratio

def integral(logratio):
    v,e=quad(lambda s:s*logratio(s),0,np.inf,epsabs=2e-11,epsrel=2e-11,limit=250)
    assert e < 1e-8*max(1,abs(v))
    return FAC*v

def check(r,w,n,trial,low):
    """Normalized sums imply L=1. Compare dynamic probes at sL^2=1 and 16."""
    A = kinetic(r,w,0)
    B = kinetic(r,w,pi)
    I = np.eye(n)
    b = np.linalg.eigvalsh(B)
    zero,vec = np.linalg.eigh(A)
    assert abs(zero[0])<1e-7 and zero[1]>0 and b[0]>0
    residue = abs(vec[:,0])**2
    G = np.linalg.inv(B).real
    static = np.diag(G)/residue
    assert max(abs(static-.25))<1e-7
    D = transfer(r,w)
    logratio = spectrum(b)
    energy = integral(logratio)
    energy2 = integral(lambda s:log1p(4/D(s)))
    assert abs(energy2/energy-1) < 1e-6
    assert energy >= (1-1e-7)*low
    gap = sqrt(b[0])
    assert 2 < gap <= 2*n*sin(pi/(2*n))*(1+1e-7) and gap < pi
    ports=[]
    for s in (1.,16.):
        x = np.linalg.inv(A+s*I)
        y = np.linalg.inv(B+s*I)
        ratio = np.diag(x)/np.diag(y)
        pred = 1+4/D(s)
        assert np.max(abs(ratio/pred-1)) < 1e-7
        assert abs(exp(logratio(s))/pred-1)<1e-7
        ports.append(float(ratio[0].real))
    path = np.cumsum(np.r_[0.,r[:-1]])
    full = G / np.sqrt(np.outer(np.diag(G),np.diag(G)))
    assert np.max(abs(full-(1-2*abs(path[:,None]-path[None,:]))))<1e-7
    return [n,trial,gap,energy,energy2,static[0],*ports,full[0,1],*r,*w]

def uniform():
    limit=93*arb(5).zeta()/(16*arb.pi()**2)
    limitF=float(limit.mid())
    print('target_eV4 %.10g continuum %.12f L_um %.8f gap_meV %.8f'%
        (TARGET,limitF,HBARC*(limitF/TARGET)**.25,1000*pi*(TARGET/limitF)**.25))
    print('n firstNonzeroTrace(vsUnitLinks) arbLo arbHi spectral transfer m0L L_um gap_meV CminScalar Cconformal')
    for n in (3,4,8,16,64):
        H=series(n)
        assert H>limit
        u=np.full(n,1/n)
        row=check(u,u,n,-1,float(H.mid()))
        value=float(H.mid())
        assert max(abs(row[i]/value-1) for i in (3,4))<1e-7
        # Outward decimal display checked by Arb.
        a=int((value-2e-12)*1e12)
        b=int((value+3e-12)*1e12)
        assert arb(a)/10**12<H and H<arb(b)/10**12
        print(n,signed_moments(n),'%.12f %.12f %.10f %.10f %.9f %.8f %.8f'%
              (a/1e12,b/1e12,row[3],row[4],row[2],HBARC*(value/TARGET)**.25,
               1000*row[2]*(TARGET/value)**.25),6*n,2*n)

def trials():
    print('n trials gapMin gapMax rhoMin rhoMax maxRelativeDisagreementUnder1e-8')
    with open('trials.csv','w',newline='') as f:
        csvout=csv.writer(f,lineterminator='\n')
        csvout.writerow(['n','trial','m0L','rhoL4_eig','rhoL4_transfer','Gpi00_over_residue',
                         'portRatio_s1','portRatio_s16','cross01','inverse_links','site_weights'])
        for n in (3,4,5,8,12,16):
            g=np.random.default_rng(353000+n)
            low=float(series(n).mid())
            values=[]
            for j in range(64):
                k,w=np.exp(g.uniform(-2.,2.,size=(2,n)))
                r=1/k;r/=sum(r);w/=sum(w)
                row=check(r,w,n,j,low)
                values.append(row[:5])
                csvout.writerow([n,j]+['%.8f'%x for x in row[2:9]]+
                    [' '.join('%.12g'%x for x in u) for u in (r,w)])
            gap,E,F=np.array(values).T[2:5]
            print(n,64,'%.7f %.7f %.7f %.7f'%(min(gap),max(gap),min(E),max(E)),
                  bool(max(abs(E/F-1))<1e-8))

def rival():
    p=2+sqrt(3);q=1/p
    a=1+sqrt(2);b=1/a
    edges=[[a,a,b,b],[sqrt(3*p),sqrt(3*q),sqrt(p/3),sqrt(q/3)]]
    print('rival L^2 m0 Gpi00 ratio_s1 cross01 Bpi11 Gpi00_s1')
    sols=[]
    for k in edges:
        r=1/np.array(k);w=np.ones(4);I=np.eye(4)
        for theta in [0.,.17,pi/2,pi]:
            for s in [0.,.75,2.,7.]:
                value=np.linalg.det(s*I+kinetic(r,w,theta))
                pred=s**4+8*sqrt(2)*s**3+32*s*s+16*sqrt(2)*s+2*(1-cos(theta))
                assert abs(value-pred)<1e-9
        A,B=kinetic(r,w,0),kinetic(r,w,pi)
        G=np.linalg.inv(B).real
        ratio=(np.linalg.inv(I+A)[0,0]/np.linalg.inv(I+B)[0,0]).real
        values=[4*sum(r),sqrt(min(np.linalg.eigvalsh(B))),G[0,0],ratio,G[0,1]/G[0,0],B[1,1].real,np.linalg.inv(I+B)[0,0].real]
        print(' '.join('%.8f'%x for x in values));sols.append(values)
    assert max(abs(np.subtract(*sols)[:4]))<1e-9 and abs(sols[0][4]-sols[1][4])>.04
    assert abs(sols[0][-1]-sols[1][-1])>.007

def interactions():
    # Two equal links k=1, variable last link g=|1+lambda X|^2.
    def E(g):
        return integral(lambda s:log1p(4*g/(s*(s*s+2*(2+g)*s+3*(1+2*g)))))
    slope = integral(lambda s:4/(s*(s+1)*(s+3)))
    assert abs(slope-log(3)/(4*pi*pi))<1e-11
    print('open curvature per lambda^2', '%.10f'%slope)
    for g in (0.,1e-7,1e-5,.01,1.,4.):
        print('linkSquared',g,'energy %.10g'%E(g))
    assert abs(E(1e-7)/1e-7/slope-1)<1e-5
    h=1e-4
    derivative=(E(1+h)-E(1-h))/(2*h)
    assert abs(derivative/(2*E(1)/3)-1)<1e-7
    print('unit-link dE/dg %.10g'%derivative)
    # A counterterm fixed at g=1 can erase the reference but leaves energy differences.
    offset=-E(1.)
    assert E(1.)+offset == 0. and E(0.)+offset < 0.
    print('free constant canceling unit-link reference %.10g'%offset)
    print('n holonomy_theta0 theta_pi2 theta_pi equalTwistAbsLogRatio_s1 SU3center SU3adjointAtCenterSymmetric')
    for n in [3,4,8,16,64]:
        u=np.full(n,1/n);D=transfer(u,u)
        def charge(c):
            if c<0:return -charge(-c)
            return integral(lambda s:log1p(4*c/(D(s)+2*(1-c))))
        v=charge(1)
        assert abs(v/float(series(n).mid())-1)<1e-8
        assert abs(charge(0))<1e-12 and 2*v+6*charge(-.5)<0
        for theta in [0.,.2,pi/2,2*pi/3,pi]:
            s=2
            ratio=np.linalg.det(s*np.eye(n)+kinetic(u,u,theta+pi))/np.linalg.det(s*np.eye(n)+kinetic(u,u,theta))
            assert abs(ratio-(D(s)+2+2*cos(theta))/(D(s)+2-2*cos(theta)))<1e-8
        # Compare the seam-gauge scalar matrix to a fermion incidence with pi/n
        # on every link. Equality of squared spectra removes the entire integrand.
        I=np.eye(n)
        F=n*(np.exp(1j*pi/n)*np.roll(I,-1,axis=0)-I)
        same=np.linalg.svd(F,compute_uv=False)[::-1]**2
        scalar=np.linalg.eigvalsh(kinetic(u,u,pi))
        assert max(abs(same/scalar-1))<1e-9
        equal_logratio=sum(np.log1p(scalar)-np.log1p(same))
        assert abs(equal_logratio)<1e-9
        print(n,'%.8f %.8f %.8f %.8f %.8f %.8f'%(v,charge(0),charge(-1),abs(equal_logratio),3*charge(-.5),2*v+6*charge(-.5)))

def curvature():
    # Unit site and link weights, proper-time lower limit 1/k=1.
    # Four signed scalar degrees each have C=1-6xi. One Dirac has C=+2.
    print('n finiteC_minimal finiteC_conformal at_k_cutoff_squared_1')
    for n in [3,4,8,16,64]:
        u=np.ones(n)
        a=np.linalg.eigvalsh(kinetic(u,u,0))
        b=np.linalg.eigvalsh(kinetic(u,u,pi))
        assert abs(a[0])<1e-12 and a[1]>0 and b[0]>0
        a[0]=0.
        cf=2*sum(expn(2,a))
        cm=cf+4*sum(expn(2,b))
        assert 2<cf<2*n and cf<cm<6*n
        print(n,'%.8f %.8f'%(cm,cf))

if __name__=='__main__':uniform();trials();rival();interactions();curvature()
