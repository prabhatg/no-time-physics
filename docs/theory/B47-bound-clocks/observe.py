import sys
from functools import lru_cache
import numpy as np
from scipy.linalg import expm
from common import SIGNS,WORLDS,CONTROLS,integrate,save,read
from acquire import ANGLES
def apparatus():
    x=np.array([[0,1],[1,0]],complex); y=np.array([[0,-1j],[1j,0]]); z=np.diag([1.,-1.]);id2=np.eye(2);id4=np.eye(4)
    coupling=sum(np.kron(op,op) for op in (x,y,z))
    reference=.39*(coupling-id4)
    total_z=(np.kron(z,id2)+np.kron(id2,z))/2
    # Subtraction sets the traceless triplet anisotropy accessible by a local deformation.
    anis=total_z@total_z-2*id4/3
    gates={}
    for s,op in zip(SIGNS,(x,y,z),strict=True):
        spin=ANGLES[s]*op/2
        for active in (True,False):
            pair=reference+np.kron(spin,id2)+np.kron(id2,spin)+.47*active*anis
            gates[s,active]=expm(-1j*spin),expm(-1j*pair)
    @lru_cache(None)
    def calc(seq,world):
        u=np.array([1,0],complex);v=np.array([1,0,0,0],complex);previous='';c=1+0j
        for s in seq:
            active=world=='deformed' and previous+s in ('+-','-+')
            g,h=gates[s,active];u=g@u;v=h@v;c*=g[0,0];previous=s
            assert max(abs(v[1]-v[2]),abs(np.linalg.norm(v)-1),abs(np.linalg.norm(u)-1))<1e-11
        return u[0],v[0],u[0]**2,c
    return calc
def main():
    calc=apparatus()
    observations=integrate(sys.argv[1],calc)
    save('observations.csv',observations)
    controls=[]
    for seq in CONTROLS:
        for world in WORLDS:
            a,b,_,c=calc(seq,world)
            controls.append(dict(word=seq,world=world,a_re=a.real,a_im=a.imag,b_re=b.real,b_im=b.imag,count_re=c.real,count_im=c.imag))
    save('observed-controls.csv',controls)
    pred={(r['route'],int(r['receipt']),r['world'],r['reading']):r for r in read('predictions.csv')}
    scores=[]
    for r in observations:
        if r['reading'] not in ('single','bound') or r['mass']<1e-6:continue
        for candidate in WORLDS:
            spec=[(candidate,r['reading'])]+([('square_from_single','single_square')] if r['reading']=='bound' and candidate=='isotropic' else [])+([('count_only','count_scalar')] if r['reading']=='single' and candidate=='isotropic' else [])
            for label,stat in spec:
                f=pred[r['route'],r['receipt'],candidate,stat]
                diff=abs(complex(r['re'],r['im'])-complex(float(f['re']),float(f['im']))) if float(f['mass'])>0 else 2.
                scores.append(dict(route=r['route'],receipt=r['receipt'],world=r['world'],reading=r['reading'],candidate=label,complex_error=diff,passed=int(diff<.01),mass=r['mass']))
    save('scores.csv',scores)
if __name__=='__main__':main()
