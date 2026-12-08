"""Propagate full loss-inclusive density matrices and read a three-outcome detector."""
from common import read,load,write,check,paired_plot
import numpy as np,sys,math
from scipy.linalg import expm
def run(out):
    h=next(r for r in read('T28_calibration.csv') if r['material']=='H');mix=float(h['theta_fit']);phase=2*mix
    c,s=np.cos(mix),np.sin(mix); basis=np.array([[c,s,0],[-s,c,0],[0,0,1.]])
    launch=np.outer(basis[0],basis[0]);rot=expm(-.5j*phase*np.diag([1.,-1.,0]))
    swap=np.array([[0.,1,0],[1.,0,0],[0,0,1.]])
    lam=float(read('G101_calibration.csv')[0]['cos'])
    # Each weak measurement writes one distinguishable environmental state overlap lambda.
    mark0=np.diag([1.,lam,1.]);mark1=np.diag([0,math.sqrt(1-lam**2),0])
    def evolve(n,echo,model,q=1.):
        rho=launch.copy()
        for step in range(n):
            if echo and step==n//2:rho=swap@rho@swap
            rho=rot@rho@rot.conj().T
            if model=='dephase':rho=mark0@rho@mark0+mark1@rho@mark1
            if model=='loss':
                stay=np.diag([np.sqrt(q),np.sqrt(q),1]); la=np.zeros((3,3));lb=la.copy()
                la[2,0]=lb[2,1]=np.sqrt(1-q)
                rho=stay@rho@stay+la@rho@la.T+lb@rho@lb.T
        probs=np.diag(basis@rho@basis.T).real
        return probs,rho
    # Single allowed training reading. Numerically invert the instrument's count.
    from scipy.optimize import brentq
    target=evolve(2,0,'dephase')[0][1]
    q=brentq(lambda x:evolve(2,0,'loss',x)[0][1]-target,.2,.9999999999)
    rows=[]; tests=[]
    for model in load()['models']:
        for echo in [0,1]:
            for n in load()['echo_fronts'] if echo else load()['fronts']:
                (a,b,miss),rho=evolve(n,echo,model,q);alive=a+b
                purity=np.trace(rho[:2,:2]@rho[:2,:2]).real/alive**2
                rows.append(dict(model=model,echo=str(echo),n=str(n),A=a,B=b,missing=miss,conditional_B=b/alive,purity=purity))
                tests.append((f'all outcomes {model} {n} {echo}',abs(a+b+miss-1),'<=',1e-10))
    sel=lambda model,n,echo=0: next(r for r in rows if r['model']==model and r['n']==str(n) and r['echo']==str(echo))
    tests.extend([('training match',abs(sel('dephase',2)['B']-sel('loss',2)['B']),'<=',1e-10),
                  ('four-front split',sel('dephase',4)['B']-sel('loss',4)['B'],'>=',.29),
                  ('coherent echo',max(abs(sel('coherent',n,1)['A']-1) for n in load()['echo_fronts']),'<=',1e-10)])
    write(out,'observations.csv',rows)
    write(out,'measured_calibration.csv',[dict(mixing_angle=mix,phase_per_front=phase,lambda_environment=lam,appearance_at_two=target,uniform_survival_per_front=q)])
    check(out,rows,read('forecast.csv'),['A','B','missing','conditional_B','purity'],tests)
    paired_plot(out,'Flavor counts after a one-bin calibration','Absolute B detection probability per launch',[(f'{n} fronts',sel('dephase',n)['B'],sel('loss',n)['B']) for n in range(1,9)],['Undetected phase mark','Uniform loss'])
if __name__=='__main__':run(sys.argv[1])
