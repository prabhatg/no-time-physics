from flint import arb as A,ctx
ctx.prec=180
pi=A.pi()
def show(tag,*a): print(tag,*[A(i).str(11) for i in a])
d=A('.1');T=pi/A(8).sqrt()
zmin=4*(1-d*T*(A(2)/3+A('.02')))*(-d*T/4).exp()/A('8.1')
zmax=d*T**3/3
c=A('.2')
show('Tmax bright lower dark upper',T,zmin,zmax)
show('event Pr≥.2 bright lower dark upper', (zmin-c)/(1-c),zmax/c)
assert zmin>A('.443') and zmax<A('.046')
assert (zmin-c)/(1-c)>zmax/c
# finite angular dephasing at preparation
for s in map(A,['0','.1','.5','1','2']):
    k=(-s*s).exp()
    show('phase σ, bright dark fractional initial response',s,(1+2*k)/3,(1-k)/3)
# finite kinematics
M=A('2.435e18')
f=(M*A('.938272')).sqrt()
G=A('1555848.307')
m=A(32).sqrt()*G**2/f
H=G**2/(A(3).sqrt()*M)
V=(4*pi/m)**3
lam=(m/(2*V)).sqrt()/f
D=A('1.5').sqrt()-1
show('V lam lambdaBym DeltaBym Deltaphys',V,lam,lam/m,D,m*D)
for e in map(A,['.5','.05','.01','.0001','1e-8']):
    n=e*V*G**4/m
    eps=e.sqrt()/8
    ratio=lam*n.sqrt()/m
    assert (eps-ratio).contains(0)
    show('e n λ√n/m, T* in m^-1 max, H0 tmax, minCoherenceTime m^-1, orthogonal off-axis probe',e,n,ratio,T/ratio,T/ratio*H/m,1/(d*ratio),e/(48*D*D))
# Exact norm identity for lowering and the Casimir, in a fixed orthant
from math import comb
from fractions import Fraction as F
for n in [1,2,4,12,24,48,100]:
    def mult(a,b,c):return comb(a+b+c,a)*comb(b+c,b)
    Z=Z1=dc=0
    for i in range(n+1):
        for j in range(n+1-i):
            k=n-i-j
            m0=mult(i,j,k)
            Z+=m0*m0
            dc+=m0*m0*(i*i+j*j+k*k)
            if k==0:continue
            b=mult(i,j,k-1)
            Z1+=b*b
            assert (i+1)*mult(i+1,j,k-1)==(j+1)*mult(i,j+1,k-1)==k*m0==n*b
    A0=F(9*Z1,Z)
    assert 1<=A0<=1+F(2,n)
    assert F(dc,Z*n*n)==A0/3
    print('exact n A0',n,A0)
# Exploratory binary record classifier with independent whole-event erasures.
bright=(zmin-c)/(1-c)
dark=zmax/c
for eff in map(A,['1','.8']):
    false=A('.01') if eff<1 else A(0)
    lo=false+(eff-false)*bright
    hi=false+(eff-false)*dark
    cut=(lo+hi)/2
    trials=2000
    err=(-2*trials*((lo-hi)/2)**2).exp()
    show('detection efficiency false cut one_sided_error_2000',eff,false,cut,err)
    assert err<A('.03')
