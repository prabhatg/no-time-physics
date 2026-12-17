"""Interval bounds. Lengths in units of a except longitudinal T and kinetic tests."""
from flint import arb as A,ctx
import itertools as it,csv,sys
ctx.prec=160
pi=A.pi()
L2=A(2).log()
chi=pi/3
lam=chi/L2
E=(250*lam).sqrt()
p=E/1000
a=A(10)**12
w=A(1)/500
d=A(1)/20
def loss(x):return -(1-x).log()
def polygon(x,n):return loss(x**n)/n
def fmt(x):return '%.11g'%float(x)
def lt(x,y):
    if x<y:return 1
    if x>y:return 0
    raise ValueError((x,y))
def e(m):return (2*A(80).log()/m).sqrt()/A('.8')
out=csv.writer(sys.stdout,lineterminator='\n')
widths=['0','.00001','.0001','.001','.01']
if sys.argv[1]=='copy':
    out.writerow('L N h j park_error active_error channel_gap pass005 min_rms_over_T bank_kinetic_fraction center_shift'.split())
    for L,N,H,J in it.product([8,16,32],[4,8,16],widths,['.00005','.0005','.002']):
        h,j=A(H),A(J)
        rho=(4+w)/L
        park=lam*(1+h)*(polygon(rho,N)+h*loss(rho)+(1+h)*loss((w+j)/(L-4-w)))
        active=lam*(1+h)*(h*(A(L)/(1-2*w)).log()+(1+h)*(j/d)**2/8)
        kx=(A(20)/3).sqrt()/(w*a)
        kt=(A(20)/3).sqrt()/(j*a)
        # per packet px,pt conjugate to X and xi; both routings bounded by
        # momenta kx+kt and kt; lower bound mu on each null momentum
        mu=p*(1-h)/N
        kin=((kx+kt)**2+kt**2)/(4*mu**2)
        out.writerow([L,N,H,J,*map(fmt,[park,active,park+active]),lt(park+active,A('.005')),
                      fmt(pi/(200*h)) if H!='0' else 'inf',fmt(kin),fmt((L-2-j-w)*a*p/(100*N))])
elif sys.argv[1]=='outer':
    out.writerow('L n h phase_error full_floor half_ceiling pass1e4 pass1e6'.split())
    for L,n,H in it.product([8,16,32],[1,2,4,8,16],widths):
        h=A(H)
        D=L+w+A('.002')+d
        x=D/(2*L)
        alias=polygon(x,n)+polygon(x/2,n)
        jitter=loss(w/(2*L-D))+loss(w/(4*L-D))
        err=lam*((2*h+h*h)*L2+(1+h)*(alias+h*(loss(x)+loss(x/2))+(1+h)*jitter))
        assert err<pi
        # Lipschitz of the sine, also if the interval wraps
        low=chi.sin()-err
        high=(chi/2).sin()+err/2
        out.writerow([L,n,H,*map(fmt,[err,low,high]),lt(high+2*e(10000),low),lt(high+2*e(10**6),low)])
else:
    print('G=1 E p T',fmt(E),fmt(p),fmt(800/p))
    for H in widths:
        h=A(H)
        # product source x joint meter-support. Center by shared total spectral bin averages,
        # every rail has same marginal mean momentum. iid independent of angle and offsets.
        n=8
        l=lam*A('.75')*(1+h)
        c=l*L2/2
        # if meter weights random, reduce to effective ideal by separate slope in log radius:
        # common absolute log diverges for hidden far positions. Require exact total p,
        # normalized per-ray weights 1+epsilon, mean one. Fourier norm for extra harmonics.
        v=l*(
             (1+A(2)**(-n))*pi/(A(12).sqrt()*n)
             +2*h*pi/A(12).sqrt()+2*(1+h)*w/(A(6*n).sqrt()*d))
        ov=c.cos()-v*v/2
        assert ov>0
        cap=(1-ov**2).sqrt()
        # honest supplied full product spectra, replace ideal active by uniform at zero width.
        # differential center minus outer arm bounded by log(6.004/.996);
        # parent angular loss rounded up at S=.5, plus parked error
        j=A('.002')
        rho=(4+w)/16
        park=lam*(1+h)*(polygon(rho,n)+h*loss(rho)+(1+h)*loss((w+j)/(16-4-w)))
        spectral=lam*(2*h+h*h)*((6+2*w)/(1-2*w)).log()
        low=A('.4999729')-spectral-2*park
        print('cut h delta cap honest lower margin1e4 margin1e6',H,*map(fmt,[v,cap,low,low-cap-2*e(10**4),low-cap-2*e(10**6)]))
    print('radii',fmt(e(10000)),fmt(e(10**6)))
    print('Poincare RMS-compatible min h',fmt(pi/200))
