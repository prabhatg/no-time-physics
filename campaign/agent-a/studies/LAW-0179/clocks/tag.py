import numpy as np
from pathlib import Path
import sys, os, subprocess, shutil, json,tempfile
from math import pi
rng=np.random.default_rng(179392)
I=np.eye(2)
X=np.flip(I,axis=0)
S=np.ones(4)/2
M=np.zeros((8,8))
for i in range(4):
    M[i*2:i*2+2,i*2:i*2+2]=X if i==3 else I
Q=np.kron(np.outer(S,S),I)
G=np.kron(np.eye(8),np.diag([2.,4.]))
T=np.kron(M,I)
assert (G@T==T@G).all()
assert (M@M==np.eye(8)).all()
ket=np.kron(S,I[:,0])
for name,z in [('independent mark',np.kron(S,np.array([np.sqrt(.75),.5]))),('charged tag',M@ket),('erased',M@M@ket)]:
    print(name,'reverse',round(np.linalg.norm(Q@z)**2,8))
    assert abs(np.linalg.norm(Q@z)**2-(.625 if name=='charged tag' else 1))<1e-12
rows=[]
for j in range(24):
    phi=2*pi*(j+1/3)/24
    state=T@(np.exp(-1j*np.diag(G)*phi/2)*np.kron(ket,np.ones(2)/np.sqrt(2)))
    counts=[]
    for phase in [0,pi/2]:
        probe=np.array([[1,np.exp(1j*phase)],[1,-np.exp(1j*phase)]])/np.sqrt(2)
        amp=state.reshape(4,2,2)@probe.T
        prob=(abs(amp)**2).sum(axis=0)
        assert abs(prob.sum(axis=1)-[.75,.25]).max()<1e-12
        assert abs(prob[:,0]/prob.sum(axis=1)-(1+np.cos(phi-phase))/2).max()<1e-12
        counts.append(rng.multinomial(32768,prob.ravel()).reshape(2,2))
    rows.append((phi,np.array(counts)))
packets=[]
for _,n in rows:
    packets.extend([n.sum(axis=1).ravel().tolist(),n[:,0,:].ravel().tolist()])
order=rng.permutation(len(packets))
with tempfile.TemporaryDirectory() as d:
    shutil.copy('decode.py',d)
    out=subprocess.check_output([sys.executable,'-I','decode.py'],cwd=d,text=True,
        input=json.dumps([packets[i] for i in order]))
    hats=np.array(list(map(float,out.splitlines())))[np.argsort(order)].reshape(24,2)
err=np.angle(np.exp(1j*(hats-np.array([phi for phi,_ in rows])[:,None])))
print('paired circular rms',np.sqrt(np.mean(err**2,axis=0)),'max',abs(err).max(axis=0))
assert abs(err).max()<.04
n=sum(n for _,n in rows)
assert n.sum()==24*2*32768
seen=n[:,0,:].sum()
f=seen/n.sum()
print('markers',n.sum(),'seen',seen,'dump',n.sum()-seen,'linear and fourth-root percent biases %.7f %.7f ideal %.7f'%(100*(f-1),100*(f**.25-1),100*(.75**.25-1)))
assert abs(f**.25-.75**.25)<.0025
with open(sys.argv[1],'w') as f:
    print('phase Xplus Xminus XdumpPlus XdumpMinus Yplus Yminus YdumpPlus YdumpMinus all_error retained_error',file=f)
    for (phi,n),e in zip(rows,err):
        print('%.10f'%phi,*n.ravel(),'%.10f %.10f'%tuple(e),file=f)
