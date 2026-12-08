from pathlib import Path
import csv
import itertools
import numpy as np

ROOT = Path(__file__).resolve().parent
M, TOTAL = 32, 12
EPS = 1e-12

def write(name, header, rows):
    with (ROOT/name).open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(header)
        out.writerows(rows)

def frequencies(levels):
    theta=2*np.pi*np.arange(M)/M
    return np.exp(-1j*np.outer(theta,levels))/np.sqrt(M)

def state(b_levels,g):
    a=np.arange(9)
    b=np.array(b_levels)
    signal=np.array([0,g])
    energies=a[:,None,None]+b[None,:,None]+signal[None,None,:]
    psi=np.where(energies==TOTAL,1+(b[None,:,None]%5)/10,0)
    psi/=np.linalg.norm(psi)
    assert np.all(energies[psi!=0]==TOTAL)
    return psi

def reduced(rho,axis):
    working=rho
    # Trace all other systems, high-numbered axes first.
    for other in sorted(set((0,1,2))-{axis},reverse=True):
        working=np.trace(working,axis1=other,axis2=other+working.ndim//2)
    return working

def analytic(psi,levels,axis,g):
    # For a fixed spectator, the total-energy constraint pairs signal 1 with
    # a reader energy g below the reader energy paired with signal 0.
    w=psi if axis==0 else psi.transpose(1,0,2)
    lookup={n:i for i,n in enumerate(levels)}
    off=0.
    for i,n in enumerate(levels):
        k=lookup.get(n+g)
        if k is not None:
            off+=np.dot(w[i,:,1],w[k,:,0])
    return off

def main():
    observations=[]
    summary=[]
    for variant,g in itertools.product(('even','bridged'),(1,2)):
        b=[0,2,4,6,8,10,12] if variant=='even' else [0,2,4,6,7,8,10,12]
        axes=(np.arange(9),np.array(b))
        psi=state(b,g)
        dims=psi.shape
        pure=np.outer(psi.ravel(),psi.ravel()).reshape(dims+dims)
        mixed=np.diag(psi.ravel()**2).reshape(dims+dims)
        marginal_error=max(np.max(abs(reduced(pure,i)-reduced(mixed,i))) for i in range(3))
        assert marginal_error<EPS
        for axis,levels in enumerate(axes):
            clock='AB'[axis]
            frames=frequencies(levels)
            assert np.max(abs(frames.conj().T@frames-np.eye(len(levels))))<EPS
            expected=analytic(psi,levels,axis,g)
            if variant=='even' and axis==1:
                assert np.max(abs(frames[:16]-frames[16:]))<EPS
            for name,rho in [('coherent',pure),('dephased',mixed)]:
                r=rho if axis==0 else rho.transpose(1,0,2,4,3,5)
                # Trace the spectator before contracting the reader's phase effect.
                r=np.trace(r,axis1=1,axis2=4)
                prior=None
                worst=0.
                vis=[]
                for j,frame in enumerate(frames):
                    unnorm=np.einsum('i,isjt,j->st',frame.conj(),r,frame)
                    prob=np.trace(unnorm).real
                    cond=unnorm/prob
                    theta=2*np.pi*j/M
                    if prior is None: prior=cond.copy()
                    u=np.diag([1,np.exp(-1j*g*theta)])
                    e=abs(cond[1,0]-(expected if name=='coherent' else 0)*np.exp(-1j*g*theta))
                    err=max(abs(prob-1/M),np.max(abs(cond-u@prior@u.conj().T)),e)
                    assert np.linalg.eigvalsh(cond).min()>-EPS
                    worst=max(worst,err)
                    visibility=2*abs(cond[1,0])
                    vis.append(visibility)
                    observations.append((variant,g,clock,name,j,prob,2*cond[1,0].real,
                                         2*cond[1,0].imag,visibility))
                assert worst<EPS
                v=float(np.mean(vis))
                if name=='dephased' or (axis==1 and variant=='even' and g==1): assert v<EPS
                elif axis==1 and variant=='bridged' and g==1: assert v>.05
                else: assert v>.25
                summary.append((variant,g,clock,name,v,worst,marginal_error))
    write('outcomes.csv',['reader_set','signal_gap','clock','state','outcome','probability','signal_X','signal_Y','visibility'],observations)
    write('checks.csv',['reader_set','signal_gap','clock','state','visibility','max_residual','marginal_error'],summary)
    print(len(observations),'conditional readouts;',len(summary),'case checks passed')

if __name__=='__main__':
    main()
