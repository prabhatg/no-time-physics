"""Try to hide nonlinear high-occupation scattering under all low-count calibrations."""
from counts import *
from scipy.optimize import linprog
from scipy.stats import binom
def test(N):
    S,Z,r,a=config('B',1.5)
    coords=[]
    blocks=[]
    for n,(J,P,w) in enumerate(fock(S,Z,r,N)):
        if n<2:continue
        start=len(coords)
        for i in range(n+1):
            for j in range(i):
                p=P[i,j]
                coords.append((i,j,p,w[j],w[i],J[i,j]))
        blocks.append((start,len(coords),n+1))
    constraints=[]
    for start,end,d in blocks:
        for k in range(d):
            constraints.append([float(start<=l<end and k in x[:2]) for l,x in enumerate(coords)])
    def row(f):
        return np.array([u*(f(q)-f(0))+v*(f(-q)-f(0)) for i,j,p,u,v,q in coords])
    A=np.array([row(lambda q:int(q%4==k)) for k in [1,2,3]]+[row(lambda q:q),row(lambda q:q*q)])
    orig=np.array([p for i,j,p,u,v,q in coords])
    upper=np.array(constraints)
    c=row(lambda q:int(abs(q)>=4))
    J,p=histogram(S,Z,r,45)
    ref=p[abs(J)>=4].sum()
    out('occupation changes up to',N,'rank',np.linalg.matrix_rank(A))
    for sign in [1,-1]:
        sol=linprog(sign*c,A_ub=upper,b_ub=np.ones(len(upper)),A_eq=A,b_eq=A@orig,method='highs',options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
        assert sol.success
        delta=sol.x-orig
        assert max(abs(A@delta))<1e-8 and min(sol.x)>-1e-9 and max(upper@sol.x)<1+1e-9
        change=np.array([row(lambda q:int(q==k))@delta for k in J])
        rival=p+change
        assert min(rival)>-1e-9 and abs(sum(rival)-1)<1e-9
        assert max(abs(rival[J<0][::-1]-rival[J>0]*np.exp(-a*J[J>0])))<1e-9
        out('base and rival Pabs>=4, p0, p5',ref,ref+c@delta,rival[J==0][0],rival[J==5][0])
        if sign==1:
            assert ref+c@delta<ref
            # Error budget is total absolute probability shift from classification, drift and calibration.
            hi=ref-.0005
            lo=ref+c@delta+.0005
            if hi>lo:
                for trials in range(500,200001,500):
                    cut=int(binom.ppf(.99,trials,lo))+1
                    if binom.cdf(cut-1,trials,hi)<.01:break
                out('trials cut size power',trials,cut,binom.sf(cut-1,trials,lo),binom.sf(cut-1,trials,hi))
if __name__=='__main__':
    for N in [6,10,16]:test(N)
