"""Arb intervals for conditional matching and likelihood stresses in common GeV units."""
from flint import arb as A,ctx
from math import log,pi
import numpy as np
from scipy.special import logsumexp
ctx.prec=190
M=A('2.435e18'); f=(M*A('.938272')).sqrt()
l=4/A(6).sqrt()/M
H2=A('1555848.307')**4/(3*M*M); S=3*H2*A('.002030978105'); W=S/l
v=A(246)
def line(tag,*values):
    print(tag,*[A(x).str(13) for x in values])
def corner(mh,mt,J):
    # Force requires W_H(0)+J=-W. Match W_H(0)=-(W+J).
    D=mh**2*v**2/8
    z=((W+J)/D+1).sqrt()-1
    k=(4*(W+J)/(v*v*(2+z)))/f**2
    q=k*f*f
    db=k*v*v*(1+z)/(3*H2)
    ct=3*mt**4/(16*A.pi()**2)
    # Cold quadratic jet removed. At zero this is O(z^3).
    top=-ct*((1+z)**2*(1+z).log()-z-3*z*z/2)
    slope=ct*z*(2*(1+z)*(1+z).log()-2*z)
    raw= -ct*((1+z)**2*((1+z).log()-A('1.5'))+A('1.5'))
    return z,q,k,db,raw,top,slope
def nc(limit,root):
    return root**4*limit/(l*f)
print('chi quartic root, dn slope (e fm), theta, J, J/W')
jbox=[]
for root,d in [('.0755','.00152'),('.0750','.00223'),('.0760','.00081')]:
    th=A('1.8e-26')/(A(d)*A('1e-13'))
    J=nc(th,A(root))
    jbox.append(J)
    line('neutron',root,d,th,J,J/W)
line('fixed theta 1e-10 J',nc(A('1e-10'),A('.0755')))
print('mass inputs, signed J | zeta delta_mu^2 kappa delta_b raw_top matched_top matched_top_prime')
for mh,mt,J in [('125','173',0),('125.20','172.4',0),('125.31','171.7',-jbox[-1]),('125.09','173.1',jbox[-1])]:
    L=corner(A(mh),A(mt),J)
    line('point',mh,mt,J,*L)
    assert 0<-L[5]<A('2e-8') and L[4]>400
# noncancelling expressions over the interval stress, with log remainder bracketed by alternating terms
mh=A('125.20','.11'); mt=A('172.4','.7'); j=A(0,'7.5e-6')
assert jbox[-1]<A('7.5e-6')
z,q,k,db=corner(mh,mt,j)[:4]
ct=3*mt**4/(16*A.pi()**2)
line('box zeta delta_mu^2 kappa delta_b',z,q,k,db)
line('matched |top| lower upper',ct*(z**3/3-z**4/12),ct*z**3/3)
line('relative q enclosure vs PDG central',q/corner(A('125.20'),A('172.4'),0)[1]-1)
# Independent prior on force amplitude, shared with the two-coefficient rival.
# Condition first on a force proxy; its evidence cancels. Integrate over that posterior.
alpha=float(2*W/(3*f**2*H2))
w=float(W/(A('125.20')**2*v**2/8))
def grid(n,prior_b,rho,obs=None):
    # r~N(0,2²), residual slope u~N(0,rho²), b has a prior centered on old b.
    p2=1/(1/4+1/.005**2)
    x,a=np.polynomial.hermite.hermgauss(n)
    r=p2/.005**2+x*(2*p2)**.5
    z=w*r/(np.sqrt(1+w*r)+1)
    # Portal potential gives ratio 2(1+z)/(2+z); u not present.
    def ln(d,v):
        return -.5*(np.log(2*pi*v)+d*d/v)
    v2=.0005**2+prior_b**2
    P=ln(alpha*r*2*(1+z)/(2+z),v2)
    Q=ln(alpha*r,v2+(alpha*rho)**2)
    if obs is not None:
        P+=ln(obs-z/((1+w)**.5-1),.1**2)
        Q+=ln(obs,.1**2)
    return logsumexp(P+np.log(a))-logsumexp(Q+np.log(a))
print('priorB sigma_u logBF_noH BF_noH logBF_H0 logBF_H1')
for prior_b,rho in [(.01,2),(.0005,2),(.1,2),(.01,.1),(.01,20)]:
    g,h=[np.array([grid(n,prior_b,rho,t) for t in [None,0,1]]) for n in [32,64]]
    assert np.max(np.abs(g-h))<1e-9
    print('comparison',*['%.9g'%x for x in (prior_b,rho,h[0],np.exp(h[0]),h[1],h[2])])
# Delta theta sourced by J at stable mixing; use Schur complement of the cold Hessian.
c=(3*(3*A(100000)**4+4*A(30000)**4)+2*A(1100)**4)/(16*A.pi()**2)
for root,d in [('.0755','.00152'),('.0750','.00223'),('.0760','.00081')]:
    th=A('1.8e-26')/(A(d)*A('1e-13'))
    R=2*l*c/(A('9059.32')*A(root)**2)
    assert R<A('.16')
    line('100/100/30 R J_theta J_neutron',R,nc(A('1e-10'),A(root))*(1-R**2),nc(th,A(root))*(1-R**2))
# Pole top contribution to prior LAW-0265 signed contrast at fixed gauge coupling
n=(5*A(45000)**2+2*A(300000)**2)/f**2
q=A('.01')
u=((1+q)*(1+q).log()+(1-q)*(1-q).log())/4
for mt in ('171.7','172.4','173.1'):
    line('top gauge contrast m H2units',mt,192*2*A('1.16')**4*n*A(mt)**2*u/((16*A.pi()**2)**3*H2))
