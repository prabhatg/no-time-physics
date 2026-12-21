"""Free scalar mode, harmonic detailed balance and pulsar timing scale."""
from math import comb, factorial
from fractions import Fraction as Q
from flint import arb as R, ctx
ctx.prec=220

def show(s,*args):
    print(s,*(x.str(10) for x in args))

def f(k,n,kind):
    if k==0:return 1
    return n**k*dict(thermal=factorial(k),ring=1,binary=2**(k-1))[kind]

def weights(j,n,kind):
    # Positive-frequency weight from normal ordering a^j (a†)^j.
    up=sum(comb(j,k)**2*factorial(k)*f(j-k,n,kind) for k in range(j+1))
    down=f(j,n,kind)
    return up,down

for n in [1,10,10**6]:
    for j in range(1,4):
        A,B=weights(j,n,'thermal')
        assert (A,B)==(factorial(j)*(n+1)**j, factorial(j)*n**j)
        for kind in ['ring','binary']:
            a,b=weights(j,n,kind)
            assert a>b
            if j<=1+(kind=='binary'):assert (a,b)==(A,B)
            if j==2 and kind=='ring':
                assert a-b==A-B and Q(a+b,A+B)==Q((n+1)**2,2*n*n+2*n+1)
            if j==3 and kind=='binary':assert a-b==A-B
            # Ratio of observed symmetrized noise to the FDT inference
            # from the measured commutator using the fundamental temperature.
            mismatch=Q((a+b)*(A-B),(a-b)*(A+B))
            if j==1+(kind=='binary')+1:assert mismatch<1
            print('n',n,'j',j,kind,'up down',a,b,'FDT ratio',mismatch)
for b in (1,2,8,1000):
    # Quantum fluctuations for b unresolved independent rings in one port
    # reduce to the Poisson mixture over random resultant intensity.
    print('rings',b,'g2',Q(2*b-1,b))
# 2-node Laguerre quadrature for an exponential intensity of unit mean.
s=R(2).sqrt()
for j in range(5):
    M=((1+1/s)*(2-s)**j+(1-1/s)*(2+s)**j)/2
    show('two radii, normalized intensity moment '+str(j),M)
    if j<4:assert M.contains(factorial(j))
    else:assert M<factorial(j)

# Classical stress and clock phasors. Independent DFT check.
M=R('2.435e27')
hbar=R('6.582119569e-16')
c=R('299792458')
rho=R('.01')*10**9*(hbar*c*100)**3
kd=R('.35e-6')
year=R('31557600')
v=R('.001')
H=R('2.2e-18')
span=R('24.7')*year
show('rho eV4, inverse transfer',rho,1/(16*kd**2))
for m in map(R,['3e-24','1e-23','1e-22']):
    om=m/hbar
    f=om/(2*R.pi())
    phi=(2*rho).sqrt()/m
    Y=kd*phi/M
    psi=rho/(8*M**2*m**2)
    cross=Y**2/(16*kd**2)
    epta=R('6.52e-18')*(R('1e-22')/m)**2*R('.01')/R('.4')
    assert cross.overlaps(psi) and abs(psi/epta-1)<R('.02')
    assert om*span*v**2<1
    show('mass eV, clock Hz, cycles, strain of phase from v^2, H/omega',m,f,f*span,om*span*v**2,H/om)
    show('Y peak, Psi peak, ratio to EPTA, Earth residual s, local tilt Y/day max',Y,psi,psi/epta,psi/(2*om),om*Y*86400)
    # Cosmological gravitational mean field and energy exchange are ignored here.
    # Linear 2π average projects onto cosine and sine at harmonics 1 and 2.
    for tag,re,im in [('first',1,0),('interference',2,1),('cancellation',0,0)]:
        A=B=Pc=Ps=R(0)
        for j in range(16):
            t=R.pi()*j/8
            z=phi*(re*t.cos()-im*t.sin())
            dz=-m*phi*(re*t.sin()+im*t.cos())
            density=(dz**2+(m*z)**2)/2
            assert density.overlaps(rho*(re**2+im**2))
            pressure=(dz**2-(m*z)**2)/2
            clock=z*kd/M
            A+=t.cos()*clock/8
            B-=t.sin()*clock/8
            Pc+=(2*t).cos()*pressure/8
            Ps-=(2*t).sin()*pressure/8
        # Psi'' = p/(2M²) at this order, in natural units.
        C,D=-Pc/(8*m*m*M*M),-Ps/(8*m*m*M*M)
        assert C.overlaps((A*A-B*B)/(16*kd**2)) and D.overlaps(2*A*B/(16*kd**2))
        show(tag+' gravity phasor / reference',C/psi,D/psi)
        if tag=='first':assert not C.overlaps(-psi)
# Exploratory response to a sinusoid at m=1e-22 eV, Schwarz et al Table II
# CSF2 only. Days, frequency relative to 429228004229873 Hz, uncertainty, both cHz.
from flint import arb_mat
rows=[(57772,9,15),(58003,16,16),(58232,6,11),(58444,13,13),
      (58513,24,17),(58627,-45,23),(58675,16,13),(58771,19,16)]
nu=R(429228004229873)
omday=R('1e-22')/hbar*86400
Ysr=R(66899)/90000*R('1e-6')*(2*rho).sqrt()/(M*R('1e-22'))
show('Sr conditional peak Hz',Ysr*nu)
for annual,window in [(False,0),(False,5),(True,0)]:
    design=[]
    for day,x,u in rows:
        a=R(day-58232)
        b=a*omday
        c0=a*2*R.pi()/R('365.26')
        design.append([1,a/365,b.cos(),b.sin()]+([c0.cos(),c0.sin()] if annual else []))
    X=arb_mat(design)
    T=X.transpose()
    L=(T*X).solve(T)
    z=L*arb_mat([[R(x)/100] for _,x,u in rows])
    bias=(z[2,0]**2+z[3,0]**2).sqrt()
    # Circle of coefficients containing the linear image of the coordinate box.
    l=[(L[2,i]**2+L[3,i]**2).sqrt() for i in range(len(rows))]
    norm=sum(l)
    err=sum(l[i]*(3*R(u)/100+R('.02')) for i,(_,x,u) in enumerate(rows))
    phase=window*omday*norm
    assert phase<1
    ceiling=(bias+err)/(1-phase)
    show('annual '+str(annual)+' window '+str(window)+' fitted Hz, radius Hz, phase factor, ceiling Hz, d cap',bias,err,phase,ceiling,R('1e-6')*ceiling/(nu*Ysr))
show('Gaussian union bound coverage',1-len(rows)*(3/R(2).sqrt()).erfc())
