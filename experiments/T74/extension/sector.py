"""Pure SU(3), one four-link electric plaquette. Magnetic and quark terms omitted."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common import write_rows
import numpy as np
from itertools import combinations_with_replacement
from actuator import trial
def generators(rep):
    basis=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        a=np.zeros((3,3),complex);a[i,j]=a[j,i]=.5;basis.append(a)
        b=np.zeros_like(a);b[i,j]=-.5j;b[j,i]=.5j;basis.append(b)
    basis.extend([np.diag([1,-1,0])/2,np.diag([1,1,-2])/(2*np.sqrt(3))])
    if rep=='3':return basis
    if rep=='8':
        return [np.array([[2*np.trace(x@(a@y-y@a)) for y in basis] for x in basis]) for a in basis]
    sym=[]
    for i,j in combinations_with_replacement(range(3),2):
        s=np.zeros((3,3));s[i,j]+=1;s[j,i]+=1;sym.append(s.ravel()/np.linalg.norm(s))
    V=np.stack(sym,axis=1);I=np.eye(3)
    return [V.T@(np.kron(a,I)+np.kron(I,a))@V for a in basis]
def run():
    rows=[]
    for v in [0.,.4,.6]:
        d=trial(v=v);tau=20*np.sqrt(1-v*v)
        for rep,(p,q) in {'3':(1,0),'6':(2,0),'8':(1,1)}.items():
            gen=generators(rep);C=sum(a@a for a in gen)
            eig=np.linalg.eigvalsh(C);cf=(p*p+p*q+q*q+3*p+3*q)/3
            # Four links; freeze electric coefficient 0.2/(4*C_F) on the fundamental.
            phase=4*(.2/(4*(4/3)))*tau*eig
            bright=float(np.mean((1+np.cos(phase))/2))
            pred=(1+np.cos(.2*cf/(4/3)*tau))/2
            assert max(abs(eig-cf))<1e-11 and abs(bright-pred)<1e-11
            rows.append(dict(v=v,representation=rep,casimir=float(eig.mean()),proper_duration=tau,
                conditional_bright=bright,joint_bright=bright*d['return_yield'],return_yield=d['return_yield'],
                missed=d['miss'],external_work=d['external_work'],clock_reunion_error=d['reunion_error']))
    return rows

if __name__=='__main__':
    write_rows(sys.argv[1],run())
