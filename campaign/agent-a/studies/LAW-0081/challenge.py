import numpy as np,json
from itertools import product
from tomography import devices,cases,estimate
def trial(U,z):
    p,angle,mix=z
    # Interfere output amplitudes directly for a mixture of opposite phases.
    P=np.diag(np.exp(1j*(.55+np.array([4,2])*np.pi/3)))
    ans=dict(B=0j,K=0j,cells=np.zeros(4))
    assert np.max(abs(U.conj().T@U-np.eye(2)))<1e-12
    for sign in [-1,1]:
        w=(1+mix*sign)/2
        v=np.array([np.sqrt(p),sign*np.sqrt(1-p)*np.exp(1j*angle)])
        out=np.kron(np.eye(2),P)@U@v
        r=np.r_[v,0,0]
        ref=np.r_[P@v,0,0]
        def port(t):
            return np.linalg.norm(r+t*.85**2*out)**2/4
        ans['B']+=w*complex(port(1)-port(-1),port(-1j)-port(1j))
        ans['K']+=w*np.vdot(ref,out)
        ans['cells']+=w*abs(out)**2
    ans['cells']=ans['cells'].tolist()
    return ans
errors=[1e-4,-1e-4,1e-4j,-1e-4j]
data=[]
for U,record in zip(devices(),json.load(open('tomography.json')),strict=True):
    controls=np.array([complex(*q) for q in record['controls']])
    group=[]
    for z,forecast in zip(cases(),record['predictions'],strict=True):
        x=trial(U,z)
        x['error']=abs(x['B']-complex(*forecast))
        x['diagonal']=abs(x['B']-estimate(controls,z[0],0,0))
        x['noisy']=max(abs(x['B']-estimate(controls+e,*z)) for e in product(errors,repeat=4))
        group.append(x)
    data.append(group)
json.dump(data,open('challenge.json','w'),default=lambda z:[z.real,z.imag],indent=1)
