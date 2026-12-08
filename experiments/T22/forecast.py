"""Calibrate on isolated two-sample stars, then predict held-out networks by port connection."""
import os
for variable in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[variable]='1'
import argparse
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag
from data import MODES,ARM_BANK,write,digest,signals


def isolated(k, kind):
    d=3 if kind=='J' else 2
    z=np.exp(1j*k); E=-2*np.cos(k)
    n=1+2*d
    # Explicit lead cells 1 and 2 on each arm. The site at the center is the reference plane.
    h=np.zeros((3*n,3*n),complex)
    if kind in ('A','B'):
        j=1 if kind=='A' else 2
        h[j,0]=h[0,j]=2/3 if j==1 else 1.
    first=[];second=[]
    for e in range(d):
        one,two=1+2*e,2+2*e
        for j in range(3):
            a,b,c=j,3*one+j,3*two+j
            h[a,b]=h[b,a]=h[b,c]=h[c,b]=-1.
            first.append(b);second.append(c)
    coefficient=E*np.eye(3*n)-h
    coefficient[second,second]+=z
    rhs=np.zeros((3*n,3*d),complex)
    rhs[second,:]=np.eye(3*d)*(z-1/z)/z**2
    states=np.linalg.solve(coefficient,rhs)
    # Infer incoming and outgoing amplitudes independently from two phase-sensitive samples.
    inverse=np.linalg.inv(np.array([[1/z,z],[1/z**2,z**2]]))
    A=inverse[0,0]*states[first]+inverse[0,1]*states[second]
    B=inverse[1,0]*states[first]+inverse[1,1]*states[second]
    return B@np.linalg.inv(A),A,states[first],states[second]


def calibrate(k):
    return {mark:isolated(k,mark)[0] for mark in ('.','A','B','J')}


def network(k,arms,local):
    z=np.exp(1j*k);vertices={'left':'.','right':'.'}; edges=[]
    paths=[]
    for count,word in enumerate(arms):
        path=['left']
        for j,letter in enumerate(word):
            key=f'{count}.{j}'
            vertices[key]=letter
            path.append(key)
        path.append('right')
        edges.extend(zip(path,path[1:]))
        paths.append(path)
    neighbors={v:[] for v in vertices}
    neighbors['left'].append('incoming')
    neighbors['right'].append('outgoing')
    for u,v in edges:
        neighbors[u].append(v); neighbors[v].append(u)
    ids={}; offset=0;matrices={}
    for v,mark in vertices.items():
        matrices[v]=local['J' if len(neighbors[v])==3 else mark]
        for leg in neighbors[v]:
            ids[v,leg]=slice(offset,offset+3)
            offset+=3
    S_local=block_diag(*matrices.values())
    P=np.zeros((offset,offset),complex)
    for u,v in edges:
        P[ids[u,v],ids[v,u]]=z*np.eye(3)
        P[ids[v,u],ids[u,v]]=z*np.eye(3)
    boundary=np.zeros((offset,6),complex)
    boundary[ids['left','incoming'],:3]=np.eye(3)
    boundary[ids['right','outgoing'],3:]=np.eye(3)
    K=np.eye(offset)-S_local@P
    out=np.linalg.solve(K,S_local@boundary)
    external=np.vstack([out[ids['left','incoming']],out[ids['right','outgoing']]])
    direct=np.zeros((3,3),complex)
    for path in paths:
        ordered=['incoming']+path+['outgoing']
        x=np.eye(3,dtype=complex)
        for prev,v,nxt in zip(ordered,ordered[1:],ordered[2:]):
            i=3*neighbors[v].index(prev);j=3*neighbors[v].index(nxt)
            x=matrices[v][j:j+3,i:i+3]@x
            if nxt!='outgoing':x*=z
        direct+=x
    return external,direct,np.linalg.cond(K)


def main(out):
    out.mkdir(parents=True,exist_ok=True)
    calibration=[];samples=[];diagnostics=[];predictions=[];raw=[]
    for mode,k in MODES:
        fitted={}
        for kind in ('.','A','B','J'):
            mat,inc,one,two=isolated(k,kind)
            fitted[kind]=mat
            for r in range(len(mat)):
                for c in range(len(mat)):
                    calibration.append(dict(mode=mode,specimen=kind,outgoing=r,incoming=c,
                                            real=mat[r,c].real,imag=mat[r,c].imag))
                    samples.append(dict(mode=mode,specimen=kind,read_channel=r,source_column=c,
                                        one_re=one[r,c].real,one_im=one[r,c].imag,two_re=two[r,c].real,
                                        two_im=two[r,c].imag,incident_re=inc[r,c].real,incident_im=inc[r,c].imag))
            diagnostics.append(dict(mode=mode,specimen=kind,incident_error=np.max(abs(inc-np.eye(len(inc)))),
                                    unitarity=np.max(abs(mat.conj().T@mat-np.eye(len(mat)))),
                                    reciprocity=np.max(abs(mat-mat.T))))
        for name,arms in ARM_BANK:
            S,forward,condition=network(k,arms,fitted)
            a=signals(S[3:,0]); rival=signals(forward[:,0])
            predictions.append(dict(mode=mode,case=name,arms='|'.join(arms),k=k,E=-2*np.cos(k),condition=condition,
                                    R=np.vdot(S[:3,0],S[:3,0]).real,**a,
                                    **{f'forward_{q}':rival[q] for q in ('T','Q_A','Q_B')}))
            for r in range(6):
                for c in range(6):
                    raw.append(dict(mode=mode,case=name,outgoing=r,incoming=c,real=S[r,c].real,imag=S[r,c].imag))
    for filename,rows in [('calibration',calibration),('calibration_samples',samples),('calibration_checks',diagnostics),
                          ('predictions',predictions),('predicted_scattering',raw)]:
        write(out/(filename+'.csv'),rows)
    files=('calibration.csv','calibration_samples.csv','calibration_checks.csv','predictions.csv','predicted_scattering.csv')
    (out/'prediction_lock.sha256').write_text(''.join(f'{digest(out/f)}  {f}\n' for f in files))
    print(f'Calibrated 8 specimens/modes and froze {len(predictions)} predictions; lock {digest(out/"prediction_lock.sha256")}')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);main(p.parse_args().out)
