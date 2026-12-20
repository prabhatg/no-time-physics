"""Pure jump clocks. Arb arithmetic at stated input values, conditional observational conversion."""
from flint import arb as R,ctx
import numpy as np
from math import pi,exp
from scipy.linalg import expm
ctx.prec=192
c=R(299792458);lp=R('1.616255e-35');T=R(8)
w=2*R.pi()*R('1121015393207859.50')
for n in ['0','1','1.644854','2']:
    A=(R('1.8')+R('.5')*R(n))*R('1e-16')
    C=1/(w*A*T.sqrt())
    G=-(2*C).log()/T
    dt=G/w**2
    print('sigma step, C, Gamma, tick_s, cube ell_m, ell/lP, 1nm tube ell/lP',n,
          *(x.str(10) for x in [C,G,dt,c*dt,c*dt/lp,(R('1e-27')*c*dt).sqrt().sqrt()/lp]))
    assert dt>0
print('Planck predicted independent log loss', (T*w**2*lp/c).str(10))
# Sample a Poisson process via disjoint cells: full diamond and its two halves.
rng=np.random.default_rng(360024)
K=240000;mu=2000;omegaT=12.
a,b,other=rng.poisson([mu/16,mu/16,7*mu/8],(K,3)).T
full=omegaT*(a+b+other)/mu
split=8*omegaT*(a+b)/mu
base=omegaT**2/mu
rr=np.var(full)/base,np.var(split)/base,np.var(split-full)/base
print('variance factors full split difference',*('%.6f'%x for x in rr))
assert np.allclose(rr,[1,8,7],rtol=.015)
for overlap in [0.,.5,1.]:
    common=rng.poisson(overlap*mu,K)
    X,Y=rng.poisson((1-overlap)*mu,(2,K))+common
    q=2*omegaT/mu
    theory=exp(-4*(1-overlap)*mu*np.sin(q/2)**2)
    sample=np.mean(np.exp(1j*q*(X-Y))).real
    print('tube common fraction, contrast analytic and sample',overlap,'%.8f %.8f'%(theory,sample))
    assert abs(sample-theory)<.003
# Exact random-unitary balance: one pump quantum and four final paths need a common update.
from pump import p
H=np.zeros((5,5));H[0,1:]=H[1:,0]=np.sqrt(p)
S=np.diag([1.,1.,1.,1.,1.])
ground=np.linalg.eigh(H)[1][:,0]
for name,Js in [('local',[np.diag(np.exp(1j*.4*x)) for x in S]),
                ('common',[np.exp(1j*.4)*S]),('energy',[expm(-1j*.4*H)])]:
    D=sum(U.conj().T@H@U-H for U in Js)
    heat=ground@D@ground
    comm=sum(np.linalg.norm(H@U-U@H)**2 for U in Js)
    diss=-2*np.trace(H@D)
    assert abs(comm-diss)<1e-12
    print(name,'ground drift, commutator sum, HS defect',*(format(float(x.real) if abs(x)>1e-12 else 0,'.10g') for x in [heat,comm,diss]))
# Same local rates under a finite relative phase factor, true ground of driven resonant block
# (not the field-theory vacuum). Test completely filled initial pump.
import scipy.linalg as la
I=np.eye(5);initial=np.diag([1.,0.,0.,0.,0.]).flatten()
for r in [0.,.1,1.,100.]:
    deph=np.diag((I-1).flatten())*r
    L=-1j*(np.kron(H,I)-np.kron(I,H.T))+deph
    v=(la.expm(L*.8)@initial).reshape(5,5)
    assert abs(np.trace(v)-1)<1e-12 and min(la.eigvalsh(v))>-1e-12
    print('dephase, total one-pair conversion at area .8',r,'%.9g'%(1-v[0,0].real))
