"""Couplings in 1/alpha units. Solve the two-loop integral boundary-value equations."""
import numpy as np
from numpy import pi, log, exp
from scipy.integrate import cumulative_simpson,solve_ivp
from scipy.optimize import root
from contextlib import redirect_stdout
from io import StringIO
from fractions import Fraction
from pathlib import Path
with redirect_stdout(StringIO()):
    import coeff408 as c
Z=91.1876
PL=2.435e18
b=np.array([41/10,-19/6,-7.])
B=np.array([[199/50,27/10,44/5],[9/10,35/6,12],[11/10,9/2,-26.]])
inp=np.loadtxt("inputs.tsv",skiprows=1,usecols=(1,2))
def obs(z):
    E,s,q=(inp[:,0]+z*inp[:,1]).T
    return np.column_stack((.6*(1-s)*E,s*E,1/q))
class Spec:
    def __init__(self,name,ref=False):
        self.name=name
        lr=name=='3221'
        g,fields=((2,2,1,3),c.lr) if lr else ((2,1,4),c.four)
        rows=Path('coeff408.log').read_text().splitlines()
        i=rows.index(('LR' if lr else '421')+(' 1911.11411' if ref else ' minimal'))+1
        a=np.array([[float(Fraction(x)) for x in r.split()] for r in rows[i:i+1+len(g)]])
        self.b,self.B=a[0],a[1:]
        self.P=np.array([[0,.6,.4,0],[1,0,0,0],[0,0,0,1]]) if lr else np.array([[0,.6,.4],[1,0,0],[0,0,1]])
        self.M=np.column_stack((b,self.P@self.b,np.ones(3)))
        self.inv=np.linalg.inv(self.M)
        self.S=np.array([c.trace(g,[f]) for f in fields],float)
        self.T=np.array([24/5,0,0] if lr else [64/5,0,5])
        self.V=np.array([6,6,8,5] if lr else [6,8,4])
        self.W=np.array([0,0,4,1] if lr else [0,2,0])
        self.J=np.array([6/5,0,0] if lr else [8/5,0,1])
        assert np.allclose(self.P@self.S.sum(0)+self.T,[70.4,72,74])
        assert np.allclose(self.P@self.V+self.J,[8,6,5])
    def thresh(self,L):
        # upper scalars, lower charged multiplet, lower neutral radial
        if L.shape[1]==1:L=np.repeat(L,len(self.S)+2,axis=1)
        U=-(self.V-21*log(2.)*self.W+L[:,:-2]@self.S)/(12*pi)
        I=-(self.J+L[:,[-2]]*self.T)/(12*pi)
        return U,I
    def solve(self,A,U,I,N=32,it=12):
        # Volterra iteration. x,y are log intervals / 2pi and w is inverse alpha_U
        sm=intm=0
        rhs=A-U@self.P.T-I
        grid=np.linspace(0,1,N+1)[None,:,None]
        old=rhs@self.inv.T
        for j in range(it):
            x,y,w=old.T
            def evolve(start,step,a,m,prev):
                T=step[:,None,None]
                Y=start[:,None,:]+T*grid*a+prev
                integrand=1/Y@m.T/(4*pi)
                return T*cumulative_simpson(integrand,dx=1/N,axis=1,initial=0),Y
            sm,Y=evolve(A,-x,b,B,sm)
            intm,R=evolve(U+w[:,None],y,self.b,self.B,intm)
            val=(rhs+sm[:,-1]-intm[:,-1]@self.P.T)@self.inv.T
            err=np.max(abs(val-old))
            old=val
        assert err<1e-8,err
        ok=(np.min(Y,axis=(1,2))>5)&(np.min(R,axis=(1,2))>5)&(w>5)&(2*pi*np.minimum(x,y)>=log(100))&(2*pi*(x+y)<log(PL/Z))
        return old,ok
    def check(self,A,U,I):
        def run(start,dt,a,m):
            return solve_ivp(lambda t,y:a+m@(1/y)/(4*pi),(0,dt),start,rtol=1e-12,atol=1e-13,method='DOP853').y[:,-1]
        def residual(v):
            x,y,w=v
            return run(A,-x,b,B)-self.P@run(w+U,y,self.b,self.B)-I
        ans=root(residual,self.inv@(A-I-self.P@U),tol=1e-11)
        assert np.max(abs(residual(ans.x)))<1e-9
        return ans.x

def display(v):
    x,y,w=v
    return np.array([Z*exp(2*pi*x),Z*exp(2*pi*(x+y)),w,1/w])
if __name__=='__main__':
    for name,target in [('3221',[1.57e10,5.18e15]),('421',[1.57e11,2.69e14])]:
        for ref in [True,False]:
            m=Spec(name,ref)
            A=obs(np.zeros((1,3)))
            U,I=m.thresh(np.zeros((1,1)))
            if ref:
                A[:]=[59,29.6,8.50]
                U*=0
                I*=0
            direct=m.check(A[0],U[0],I[0])
            v,ok=m.solve(A,U,I)
            x=display(direct)
            print(name,'reference' if ref else 'common k=1','DOP853 MI MU 1/alpha alpha',' '.join('%.7g'%a for a in x))
            print('one-loop',' '.join('%.7g'%a for a in display(m.inv@(A[0]-I[0]-m.P@U[0]))))
            for n in [16,32,64]:
                sim=display(m.solve(A,U,I,N=n)[0][0])
                print('steps',n,'max relative difference %.2g'%max(abs(sim/x-1)))
            if ref:print("reference relative shifts",*(round(i,5) for i in x[:2]/target-1))
            else: print('scale gate',ok[0])
    # Post-check. Fit one pair of values inside the rounding bins of A1,A2.
    # Does the same pair explain both rounded reference points?
    from scipy.optimize import least_squares
    refs=[(Spec(n,True),t) for n,t in [('3221',[1.57e10,5.18e15]),('421',[1.57e11,2.69e14])]]
    def errs(a):
        return np.concatenate([log(display(m.check(np.r_[a,8.50],np.zeros(len(m.b)),0))[:2]/t) for m,t in refs])
    res=least_squares(errs,[59,29.6],bounds=([58.95,29.55],[59.05,29.65]))
    print("rounding diagnostic, fitted AFTER benchmark",*np.round(res.x,5),"log residuals",*np.round(res.fun,5))
