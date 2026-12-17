from math import hypot,log,exp,pi,sqrt
from scipy.stats import norm
import numpy as np
import z3
m=20.0
w=1e-5
sigma=hypot(5.8,2.8)
S=[.0050760736731,3.452031993e-8]
def show(label,*v):print(label,*['%.11g'%x for x in v])
def fi(width):
    z=(13-m)/width
    t=norm.sf(z)
    u=norm.pdf(z)/t
    return t,t*(1+z*u-u*u)*(m/width)**2
def full(S,B,width,N):
    x,l=np.polynomial.legendre.leggauss(N)
    E=13+(x+1)*47/2
    z=(E-m)/width
    p=S*norm.pdf(z)/width
    b=B/47
    d=[p*z*m/width,p]
    if B:d.append(b*np.ones_like(p))
    M=np.array(d)
    a=(M*(l*47/2)/(b+p))@M.T
    if B:a[2,2]+=B
    return a[0,0]-a[0,1:]@np.linalg.solve(a[1:,1:],a[0,1:])
show('E,W,threshold,sigma,total/width,TESS/signal,TESS/width',m,w,13,sigma,sigma/w,361.5/m,361.5/w)
for width in [hypot(4.6,2.6),sigma,hypot(7.,3.)]:
    t,I=fi(width)
    show('sigma retention information_per_primary per_retained',width,t,I,I/t)
    for s in S:
        show('S logFI sigma_mFI_per_meV2 ten_years_p required_rate_gain',s,I*s,I*s/m**2,1-exp(-10*s*t),-log(.05)/(10*s*t))
for s in S:
    for B in [0,.01,1,400]:
        f=full(s,B,sigma,128)
        assert abs(full(s,B,sigma,64)/f-1)<1e-8
        if B==0:assert abs(f/fi(sigma)[1]/s-1)<1.e-6
        show('finite S B profiled_logFI',s,B,f)
# weak broadening of a Gaussian by a centered flat band of width W
show('optimistic centroid primaries_for_W width_increment_variance_ratio width_logFI', (sigma/w)**2,w*w/(12*sigma**2),(w/sigma)**4/72)
p,u,v,c,g=z3.Reals('p u v c g')
q=z3.SolverFor('QF_NRA')
q.add(p>0,u>0,v>=0,c>=0,g>0,u*v>=c*c, (u*v-c*c)*g>u*v*g)
assert q.check()==z3.unsat
print('profiling cannot help unsat')
q=z3.SolverFor('QF_NRA')
q.add(p>0,u>0,v>0,c>0,p!=v,p*u==v*c)
assert q.check()==z3.sat
print('free gain sat')
