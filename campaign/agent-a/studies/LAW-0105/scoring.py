"""Independent re-read of saved energy changes and exploratory model selection."""
import numpy as np, csv
from scipy.linalg import lstsq
def read(file):return np.loadtxt(file+'.csv',delimiter=',',skiprows=1)
def margins():
    x=np.linspace(0,1,5);s=11/13
    profiles=np.array([np.ones(5),1+.1*x,(3*s-np.cos(np.arccos(s)*x))/(3*s-1)])
    U=profiles/np.linalg.norm(profiles,axis=1)[:,None]
    raw=read('blind')
    truth=read('records')
    # Use the same synthetic errors as the first estimator to isolate the estimator change.
    rng=np.random.default_rng(5105)
    with open('comparison.csv','w') as file:
        out=csv.writer(file,lineterminator='\n')
        out.writerow('history,sigma,flat,linear,star,runner_up_rms'.split(','))
        for i in range(3):
            y=raw[raw[:,0]==i,3:].reshape(21,2,5)
            D=y[1:]-y[0]
            A=D[:,0];B=D[:,1]
            w,res,rank,_=lstsq(A[:,1:],-A[:,0],lapack_driver='gelsy')
            w=np.r_[1,w]
            assert rank==4 and max(abs(B@w))<1.e-8
            print('fit via QR',i,w,rank,max(abs(B@w)))
            if i<2:
                a=truth[(truth[:,:4]==[2,1,i,0]).all(1)]
                assert np.max(abs(a[:,8]-y.reshape(-1,5).sum(1)))<1e-10
                assert np.max(abs(a[:,7]-y.reshape(-1,5)@profiles[i]))<1e-10
            gap=np.sort(np.sqrt(((A@U.T)**2).mean(0)))[1]
            for noise in [1e-7,1e-5,1e-3]:
                samples=A+rng.normal(0,noise,(4000,*A.shape))
                errors=(samples@U.T)**2
                label=errors.sum(axis=1).argmin(axis=1)
                out.writerow([i,noise,*np.bincount(label,minlength=3),gap])
margins()
# Validate saturated rank bounds and detector controls and display independent budgets.
for r in csv.DictReader(open('rank.csv')):
    assert int(r['nullity_bound'])==dict(pins=1,free=4,cut=5)[r['mode']]
for r in csv.DictReader(open('cases.csv')):
    assert float(r['residue'])<1e-6 and float(r['work_error'])<1e-6
    assert abs(float(r['dD'])/float(r['D']))<.002 and abs(float(r['dDelta']))<.002
for r in csv.DictReader(open('hierarchy.csv')):
    assert max(abs(float(r[k])) for k in ['dcold','dmass'])<.001
print('matched cycle: work added to one unit on last edge',1.01-1.,'per unit arriving there',1.05*.01)
