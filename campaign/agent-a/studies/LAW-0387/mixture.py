"""Certified real-cut and tail bounds, both finite lists, physical squared mass."""
from locus385 import R,C,pi,lip,scale,r0,outer
from fractions import Fraction
from math import factorial
from functools import lru_cache
ell=R(6).sqrt()/4
norm=ell*105/100
A=R('.045397047829250','1e-14') # LAW-0386 moments.log
eps=R(1)/200
a0=R(1)/10
def K(s):
    d,e,f,_=lip(s)
    return d/ell,(d+e/50+3*f/100)/norm
def densities(s):
    return [k.imag/(pi*abs(k)**2) for k in K(s)]
def repair(s):
    # Only used below s=2. Lower negative support >8 from LAW-0386.
    k=K(s)[1]
    bounds=A.union(A/(1-s/8))
    return (1+A)*k.imag/(pi*abs(k-s*bounds)**2)
def E(q,a):
    return [(4*i+a)*u-4*v for i,(u,v) in enumerate(zip(q+[0],[0]+q))]
def tail(weights,L):
    c=pi/24;m=20
    q=[Fraction(i,100*factorial(j)) for j,i in enumerate(weights)]
    for i in range(m):q=E(E(q,-2*i),-2*i+2)
    t=sum(u*v*factorial(i+j-m)/2**(i+j-m+1) for i,u in enumerate(q) for j,v in enumerate(q) if u and v)
    J=pi**2/2*c**(m-1)*R(t.numerator)/t.denominator
    return 2*J.sqrt()/L*outer**(a0-m)/(2*m-2*a0).sqrt()*(L/R('.33'))**2
def bounds():
    m=(pi/8).sin()
    far=8*pi/(m**6*outer**2)*(1+R('.8')+R('.15')+6*(R('.4')+5*R('.15')/4)/m+42*R('.15')/(4*m*m))
    assert 1-far>R('.33')
    # small radius: bound terms directly with a<=.02, b<=.03
    near=r0/(2*scale**2)*((1+R('.04')+R('.12'))*15+R('.14'))/(1-8*r0/scale)
    assert near<R('.005')
    assert R('1.16')/(2*scale**2*ell*(1-4*r0/scale))/(1-near/ell)**2<1
    print('small remainder/r, exterior deviation',near.str(6),far.str(6))
    tails=[tail([100,-900,1600,-800],ell),tail([108,-1292,4168,-6696,5632,-1920],norm)]
    print('absolute weighted tails',*(t.str(6) for t in tails))
    bands=[R(i).union(R(i)+R('.01')) for i in (1,15)]
    totals=[[[R(0) for _ in bands] for k in range(2)] for j in range(2)]
    cells=[]; acc=[R(0),R(0)]; var=[R(0),R(0)]
    def cell(l,r,n=0):
        s=l.union(r)
        rho=densities(s)
        if any(not y.is_finite() or not y.rad()<R('.00015')+abs(y.mid())/100 for y in rho):
            assert n<25
            h=(l+r)/2
            return cell(l,h,n+1)+cell(h,r,n+1)
        cells.append((l,r,rho[0]))
        if float(r)<=8:assert rho[0]>0
        for b in range(2):
            v=s/bands[b]
            for i,(a,d) in enumerate([(eps,eps),(a0,R(2))]):
                w=(v**a).min(v**(-d))*(r-l)
                for k in range(2):totals[i][k][b]+=rho[k]*w
        for j,y in enumerate(rho):
            acc[j]+=y*(r-l)
            var[j]+=abs(y)*(r-l)*((eps*abs(s.log())).exp()-1)
        return 1
    print('cells',sum(cell(R(i) if i else r0,R(i+1)) for i in range(512)))
    for j,(mass,err,t) in enumerate(zip(acc,var,tails)):
        mass+=R(0,(r0+t).upper())
        err+=r0**(1-eps)/(1-eps)+t
        print('anchor',j,'mass',mass.lower().str(7),mass.upper().str(7),'log-Laplace variation upper',err.upper().str(7))
        if j==0:assert mass>err
        else:assert mass.contains(-1) and mass < -err
    asymmetric(cells,tails[0])
    out={}
    for i,(a,d) in enumerate([(eps,eps),(a0,R(2))]):
        for k in range(2):
            pair=[(totals[i][k][b]+R(0,(r0+tails[k]).upper()))*a*d/(a+d)/bands[b] for b in range(2)]
            out[('BD','five')[k]+('-symmetric','-asymmetric')[i]]=pair
    return out
def poles():
    def cover(l,r):
        x,y=K(l.union(r))
        z=x*y.conjugate()
        for j,t in enumerate([z.real,z.imag,-z.real,-z.imag]):
            if t>0:return [j]
        m=(l+r)/2
        assert r-l>R('1e-10')
        return cover(l,m)+cover(m,r)
    z=cover(r0,outer)
    turns=[(b-a+2)%4-2 for a,b in zip(z,z[1:])]
    assert z[0]==z[-1]==0 and min(turns)>=-1 and sum(turns)==-4
    print('BD bank charts, quarter turns vs five',len(z),sum(turns))

def asymmetric(cells,t):
    # y=log u, weight proportional to exp(a0*y) left and exp(-2y) right.
    # Lower-bound the BD integral in the lower half of each split.
    a=a0
    J=R(0)
    suffix=[-t/outer**(2+a)]
    for l,r,rho in reversed(cells):
        s=l.union(r)
        suffix.append(suffix[-1]+(r-l)*rho/s**2)
    low=R(100)
    for i,(l,r,rho) in enumerate(cells):
        s=l.union(r)
        if float(l)>=8:
            b=J+s**(a+2)*suffix[-2-i]+(r-l)*s**a*rho.min(R(0))
            low=low.min(b)
        J+=s**a*rho*(r-l)
    print('BD finite-contact lower certificate, interior and far',low.lower().str(6),(J-t).lower().str(6))
    assert low>0 and J>t

if __name__=='__main__':
    poles()
    bounds()
