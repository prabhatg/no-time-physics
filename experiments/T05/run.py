from pathlib import Path
import csv,itertools
import numpy as np
from scipy.linalg import expm

ROOT=Path(__file__).resolve().parent
BASIS=[s for s in itertools.product(range(3),repeat=3) if sum(s)==2]
THETA=np.arcsin(2/3)
WORDS=['','A','AB','BA','ABA','BAAB']
ANGLES=np.arange(32)*2*np.pi/32
FRAMES=np.exp(-1j*ANGLES[:,None]*np.arange(3))/np.sqrt(32)
EPS=1e-12

def lowering(n,site):
    return np.sqrt(n*(3-n)/2) if site==1 else np.sqrt(n)

def contact(site):
    h=np.zeros((len(BASIS),len(BASIS)))
    for j,state in enumerate(BASIS):
        for dest,src in ((site,2),(2,site)):
            if state[src]==0 or state[dest]==2: continue
            other=list(state)
            other[src]-=1
            other[dest]+=1
            h[BASIS.index(tuple(other)),j]=lowering(state[src],src)*lowering(state[dest]+1,dest)
    assert np.allclose(h,h.T)
    e,v=np.linalg.eigh(h)
    return (v*np.exp(-1j*THETA*e))@v.T

def full_contact(site):
    eye=np.eye(3)
    op=[]
    for s in range(3):
        l=np.diag([lowering(1,s),lowering(2,s)],1)
        f=[eye,eye,eye]
        f[s]=l
        op.append(np.kron(np.kron(f[0],f[1]),f[2]))
    h=op[site].T@op[2]+op[2].T@op[site]
    return expm(-1j*THETA*h)

def marked_density(v,mark):
    expanded=np.zeros((3,3,3,3),complex)
    for (a,b,s),amp in zip(BASIS,v):
        expanded[a,b,s,0]=amp
    if mark in ('retain','undo'):
        for b in range(3):
            expanded[:,b,:,:]=np.roll(expanded[:,b,:,:],b,axis=-1)
    if mark=='undo':
        for b in range(3):
            expanded[:,b,:,:]=np.roll(expanded[:,b,:,:],-b,axis=-1)
    flat=expanded.reshape(-1,3)
    return (flat@flat.conj().T).reshape((3,)*6)

def observe(rho,site):
    r=rho if site==0 else rho.transpose(1,0,2,4,3,5)
    r=np.trace(r,axis1=1,axis2=4)
    states=[]
    for theta,f in zip(ANGLES,FRAMES):
        m=np.einsum('i,isjt,j->st',f.conj(),r,f)
        assert abs(np.trace(m)-1/32)<EPS
        m*=32
        assert np.linalg.eigvalsh(m).min()>-EPS
        states.append(m)
        u=np.diag(np.exp(-1j*theta*np.arange(3)))
        assert np.max(abs(m-u@states[0]@u.conj().T))<EPS
    return np.array(states)

def write(name,headers,rows):
    with (ROOT/name).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(headers);w.writerows(rows)

def main():
    gates={name:contact(i) for i,name in enumerate('AB')}
    full={name:full_contact(i) for i,name in enumerate('AB')}
    fullidx=[np.ravel_multi_index(state,(3,3,3)) for state in BASIS]
    for i,name in enumerate('AB'):
        initial=[0,0,0];initial[i]=1; j=np.ravel_multi_index(initial,(3,3,3))
        one_in_signal=np.ravel_multi_index((0,0,1),(3,3,3))
        assert abs(abs(full[name][one_in_signal,j])**2-4/9)<EPS
    start=np.zeros(len(BASIS),complex);start[BASIS.index((2,0,0))]=1
    summary=[];raw=[];res=[]
    for word in WORDS:
        v=start.copy(); alt=np.zeros(27,complex);alt[fullidx]=v
        waited=v.copy();detuned=v.copy()
        for k,letter in enumerate(word):
            v=gates[letter]@v; alt=full[letter]@alt
            waited=(gates[letter]@waited)*np.exp(-2j*(k+.75))
            detuned=gates[letter]@detuned
            if k==1:
                detuned*=np.exp(-.73j*np.array([s[1] for s in BASIS]))
        err=np.max(abs(v-alt[fullidx]))
        assert err<EPS and abs(np.vdot(v,v)-1)<EPS
        rho=marked_density(v,'none')
        same=np.max(abs(rho-marked_density(waited,'none')))
        assert same<EPS
        observed={}
        for mark in ('none','retain','undo'):
            r=marked_density(v,mark)
            if mark=='undo': assert np.max(abs(r-rho))<EPS
            for i,name in enumerate('AB'):
                states=observe(r,i)
                observed[mark,name]=states
                v1=2*abs(states[0,1,0]);v2=2*abs(states[0,2,0])
                summary.append((word or 'empty',mark,name,v1,v2))
                for j,m in enumerate(states):
                    raw.append((word or 'empty',mark,name,j,m[1,0].real,m[1,0].imag,m[2,0].real,m[2,0].imag))
        mark_error=np.max(abs(observed['none','A']-observed['retain','A']))
        assert mark_error<EPS
        b_mark=observed['retain','B']
        assert max(np.max(abs(b_mark[:,r,0])) for r in (1,2))<EPS
        a_v=2*abs(observed['none','A'][0,1,0]);b_v=2*abs(observed['none','B'][0,1,0])
        if word=='': assert max(a_v,b_v)<EPS
        if word=='A': assert a_v>.2 and b_v<EPS
        if word=='AB': assert min(a_v,b_v)>.1
        change=max(np.max(abs(observe(marked_density(detuned,'none'),i)[:,1:,0]-observed['none',name][:,1:,0])) for i,name in enumerate('AB'))
        if word=='ABA': assert change>.01
        res.append((word or 'empty',err,same,mark_error,change))
    write('contrasts.csv',['word','B_energy_record','reader','visibility_01','visibility_02'],summary)
    write('readings.csv',['word','B_energy_record','reader','phase_bin','Re10','Im10','Re20','Im20'],raw)
    write('checks.csv',['word','independent_solver','resonant_wait_error','clock_A_marker_error','detuned_coherence_change'],res)
    print(len(raw),'conditional readouts; all checks passed')
if __name__=='__main__': main()
