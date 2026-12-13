# Agent B checks of LAW-0136 parallel.md, matter.md Ward step, transfer.md tables
import sympy as sp, numpy as np
gs,N,al,ap,r,m,q=sp.symbols('g_s N alpha alphap r m q',positive=True)
T=1/((2*sp.pi)**3*gs*ap**2); H1=4*sp.pi*gs*N*ap**2/r**4
kap=sp.simplify((H1/T).subs(r,2*sp.pi*ap*m).subs(gs,2*al))   # q^2=2 pi g_s, alpha=q^2/4pi -> g_s=2 alpha
print('kappa =',kap,' one-loop N vector multiplets quartic 4N alpha^2/m^4 == kappa/2:',sp.simplify(4*N*al**2/m**4-kap/2)==0)
ratio=sp.simplify((8*N*al**2*q**4/m**12)/kap**3).subs(q**4,16*sp.pi**2*al**2)
lam=sp.symbols('lambda_q',positive=True)
print('octic prefactor ratio',sp.simplify(ratio),' in lambda_q:',sp.simplify(ratio.subs(al,lam/(4*sp.pi*N))))
# pressure bookkeeping example T=2,K=1,X=3
Tn,K,X=2,1,3; D=1+X/K; rho=K*np.sqrt(D); p=-K/np.sqrt(D); c0=Tn-K
print('-p/rho',-p/rho,' 1/D',1/D,' with offset',-(p-c0)/(rho+c0))
# spinor identity [13]^2<34>^2 == [12]^2<24>^2 for random massless 4-point kinematics
rng=np.random.default_rng(3)
def mom():
    # random complex spinors with momentum conservation: solve lambda4, lambdatilde3/4 from sum=0
    lam=rng.normal(size=(4,2))+1j*rng.normal(size=(4,2)); lt=rng.normal(size=(4,2))+1j*rng.normal(size=(4,2))
    # enforce sum_i lam_i lt_i = 0 by solving for lt3, lt4: lam3 lt3^T + lam4 lt4^T = -(lam1 lt1^T + lam2 lt2^T)
    Mx=-(np.outer(lam[0],lt[0])+np.outer(lam[1],lt[1])); L=np.column_stack([lam[2],lam[3]]); sol=np.linalg.solve(L,Mx)
    lt[2],lt[3]=sol[0],sol[1]; return lam,lt
lamv,ltv=mom(); ang=lambda i,j: lamv[i][0]*lamv[j][1]-lamv[i][1]*lamv[j][0]; sq=lambda i,j: ltv[i][0]*ltv[j][1]-ltv[i][1]*ltv[j][0]
print('momentum conservation residual',np.abs(sum(np.outer(lamv[i],ltv[i]) for i in range(4))).max())
print('[13]^2<34>^2 / [12]^2<24>^2 =',(sq(0,2)**2*ang(2,3)**2)/(sq(0,1)**2*ang(1,3)**2))
# two-mode mixing toy
for b in (sp.Rational(5,16),3):
    x=sp.symbols('x'); print('mixing b=',b,' roots',sp.solve((x-1)*(x-1-1)-b,x))
# transfer drift table
Nt=2**20; a=0.01
for f,g,mu in [(0,0,1),(.05,0,1),(.10,0,1),(.05,0,2),(.05,.05,1),(.05,-.05,1)]:
    print((f,g,mu), round(-Nt*a*(f-g)**2/(12*np.pi*mu**4),6))
