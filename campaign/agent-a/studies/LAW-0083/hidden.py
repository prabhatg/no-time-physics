"""Independent path amplitudes in the interior sector, including invisible modes."""
import numpy as np
from itertools import product
I=np.eye(2,dtype=complex)
J=np.array([[0,-1],[1,0]],complex)
ops=[np.kron(x,I) for x in [I,I[::-1],1j*J,np.diag([1,-1]),J]]
def rot(x):return np.cos(x)*I+np.sin(x)*J
def cases():
    for i in range(12):
        for label in ('plus','minus','quiet','handling'):
            yield i,label
def hardware(i,label):
    A=np.eye(4,dtype=complex)
    rng=np.random.default_rng(83010+i)
    def rand():return rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    def unitary():return np.linalg.qr(rand())[0]
    if label in ('plus','minus'):
        orient=(-1)**i
        alpha=.65+.04*i
        chi=(.58+.03*i)*(1 if label=='plus' else -1)
        W=np.kron(rot(.11+.02*i),rot(alpha))
        D=np.kron(rot(.47-.01*i),rot(chi))*np.exp(1j*orient*(.24+.03*i))
        V=A
        state=np.kron(rot(.1*i)[:,:1],rot(-.06*i)[:,:1])
    else:
        W,D,V=unitary(),unitary(),unitary()
        if label=='quiet':V=A
        state=rand()
        state/=np.linalg.norm(state)
    for U in (W,D,V):assert np.max(abs(U.conj().T@U-A))<1e-12
    return state,W,V,D
def reduced(u,v):
    return (u@v.conj().T).reshape(2,2,2,2).trace(axis1=1,axis2=3)
def norm(v):return float(np.sum(abs(v)**2))
angles=np.array([1,1j,-1,-1j])
def witness(arm,double):
    # Equal final source and receiver charges. Four 1/sqrt(2) factors
    # for the pair and two for the double, with transfer signs compensated.
    x=(2/np.sqrt(5))*arm/4
    y=double/(2*np.sqrt(5))
    return np.array([[norm((x+r*t*y)/np.sqrt(2)) for r in [1,-1]] for t in angles])
def decode(scan):
    return 2*np.mean(angles.conj()*(scan[:,0]-scan[:,1]))/scan.sum(axis=1).mean()
def calibration(case):
    state,W,V,D=hardware(*case)
    zero=V@state
    two=V@W@state
    U=V@W@V.conj().T
    maps=[];traces=[];measures=[]
    for x in [zero,zero,two]:
        y=D@x
        maps.extend([reduced(x,x),reduced(y,y),reduced(y,x)])
        traces.extend([np.vdot(x,np.linalg.matrix_power(D,n)@x) for n in range(-9,10)])
        measures.extend([decode(witness(T@x,y)) for T in ops])
    h=np.array([np.vdot(two,T@zero) for T in ops])
    plain=witness(W@zero,D@zero)
    inverse=witness(U@zero,D@zero)
    assert abs(inverse.sum(axis=1).mean()-.1)<1e-12
    return dict(visible=np.r_[np.ravel(maps),traces,measures,h],
                naive=h[0]*measures[0]+h[-1]*measures[4],
                plain=decode(plain),inverse=decode(inverse),ports=inverse)
def read(case,k,l):
    state,W,V,D=hardware(*case)
    # Write by adding no-launch and one-launch alternatives into each charge.
    amps={0:state}
    for b in (k,l):
        new={}
        for j,v in amps.items():
            new[j]=new.get(j,0)+v/2
            new[j+1]=new.get(j+1,0)+(2*b-1)*v/2
        amps=new
    weight=sum(map(norm,amps.values()))
    amps={j:V@(W@v if j==2 else v)/np.sqrt(weight) for j,v in amps.items()}
    # Lump ONLY paths with identical final charge, recoil, parity and count.
    raw=[]
    for t in angles:
        row=[]
        for bit in (0,1):
            paths={}
            for loss,v in amps.items():
                for launch in (0,1):
                    key=loss+2*launch,loss%2
                    term=t*(2*bit-1)*(D@v) if launch else v
                    paths[key]=paths.get(key,0)+term/2
            row.append(sum(map(norm,paths.values())))
        raw.append(row)
    assert np.max(abs(np.sum(raw,axis=1)-1))<1e-12
    return weight,np.array(raw)
