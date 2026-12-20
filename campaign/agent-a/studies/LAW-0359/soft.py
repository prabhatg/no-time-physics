"""Secondary and support challenge for transverse memory. Standard library."""
from math import sqrt,hypot,log,exp,cos

L,B=0.0656413936337,1.25114250128
a,b=1.98,2.02

def pair(E,m,mu=0):
    x=(E*E+L*L-m*m)/(2*E)
    y=E-x
    p=sqrt(x*x-L*L)
    assert abs(hypot(m,p)-y)<1e-12
    t=p*sqrt(1-mu*mu)
    A=t*(1/(x-mu*p)+1/(y+mu*p))
    return A,t*A,p,x,y

def fmt(name,*vals):
    print(name,*('%.9f'%v for v in vals))

for energy in (a,2.,b):
    for typ in (L,B):
        fmt('E m A H p E+ E-',energy,typ,*pair(energy,typ))
        A,H,p,x,y=pair(energy,typ)
        assert abs(A-(p/x+p/y))<1e-10
        assert abs(H-(p*p/x+p*p/y))<1e-10
gap=pair(a,L)[0]-pair(b,B)[0]
mu=.001
gain=.002
freq=.01
t_cap=.3
offset=.002
loss=.02
delta=2*mu/(1-mu) + freq*t_cap + gain*(2/(1-mu)+freq*t_cap)+offset
err=delta/gap
fmt('gap_lower field_error fraction_error',gap,delta,err)
def score(r):
    lo=max(0.,r-err)
    hi=min(1.,r+err)
    flo=(1-loss)*lo
    fhi=1-(1-loss)*(1-hi)
    lower=(1-hi)*pair(a,L)[1]+hi*pair(a,B)[1]
    upper=(1-lo)*pair(b,L)[1]+lo*pair(b,B)[1]
    fmt('r retained_lo hi triggered_lo hi H_retained_lo hi',r,lo,hi,flo,fhi,lower,upper)
    return flo,fhi,lower,upper
for r in (0.,.45,.76404,1.):
    score(r)
A=pair(2,L)[0]
fmt('reversed_axis_LL_r',2*A/(A-pair(2,B)[0]))
N=500
c=.45+sqrt(log(20)/(2*N))
threshold=err+c/(1-loss)
def missed(p): return exp(-2*N*max(p-loss-threshold-err,0)**2)
fmt('N full_count_cut retained_mean_cut power_lower',N,c,threshold,1-missed(.76404))
print('worst_miss_upper %.9e'%missed(.76404))

# Hard line in observer sky plane. Output components are Ax,Ay,Hplus,Hcross.
def out(E,px,py,q):
    return q*px/E,q*py/E,(px*px-py*py)/E,2*px*py/E
def total(records):
    return tuple(sum(t) for t in zip(*records))
for E in (a,2.,b):
    A,H,p,x,y=pair(E,B)
    light=out(x,p,0.,1)
    heavy=out(y,-p,0.,-1)
    old=total([light,heavy])
    assert max(abs(v-w) for v,w in zip(old,(A,0.,H,0.)))<1e-10
    d=(B-L)/2
    k=sqrt(d*d-L*L)
    daughters=[(y*e/B,-p*e/B,py,q) for e,py,q in ((d,k,-1),(d,-k,-1),(L,0,1))]
    balance=total(daughters)
    assert max(abs(v-w) for v,w in zip(balance,(y,-p,0.,-1)))<1e-10
    assert all(abs(u*u-i*i-j*j-L*L)<1e-10 for u,i,j,q in daughters)
    new=total([light]+[out(*w) for w in daughters])
    dh=-2*k*k*B/(d*y)
    assert max(abs(v-w) for v,w in zip(new,(A,0.,H+dh,0.)))<1e-10
    fmt('secondary E Ax Ay Hplus Hcross dH',E,*new,dh)
    if E==2:
        for delay in (0.,100.,200.):
            fmt('delay ReH_at_frequency',delay,H+dh*cos(delay*freq))
for angle in (0,1):
    dx,dy=1-angle,angle
    fmt('support Ax Ay Hplus Hcross',*total([out(.1,sign*.1*dx,sign*.1*dy,0) for sign in (-1,1)]))
