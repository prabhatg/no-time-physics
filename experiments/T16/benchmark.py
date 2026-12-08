"""Conventional clocked benchmark. Computes first-click effects on finite windows."""
import numpy as np
from scipy.linalg import expm


def assemble(upper, lower, controls, connected=True):
    # Internal-major ordering, chain cells first, both junctions last.
    n, launch, port = 40, 39, 38
    h = np.zeros((n*3, n*3), complex)
    def couple(i,j,x):
        h[i,j] += x
        h[j,i] += x
    def hop(i,j,strength):
        for s in range(3):
            couple(s*n+i,s*n+j,-strength)
    for arm_id,(word,offset) in enumerate(((upper,32),(lower,35))):
        previous=launch
        for pos,letter in enumerate(word,offset):
            hop(previous,pos,controls[arm_id] if pos==offset else 1.)
            if letter in ('A','B'):
                idx=1 if letter=='A' else 2
                couple(pos,idx*n+pos,2/3 if idx==1 else 1.)
            previous=pos
        hop(previous,port,controls[2] if arm_id==0 else 1.)
    if connected:
        hop(port,0,1.)
    for site in range(31):
        hop(site,site+1,1.)
    k = -1j*h
    for state in range(3):
        q=np.arange(32)+state*n
        k[q,q] -= .25
    rows=np.array([np.arange(32)+state*n for state in range(3)]).T
    return k, launch, rows


def time_benchmark(upper,lower,controls):
    k,launch,rows = assemble(upper,lower,controls)
    n=len(k)
    # E[i,j] acts on a launch vector and returns the complex detected entry D[i,j].
    effect = np.zeros((2,3,3,n,n),complex)
    nodes,weights=np.polynomial.legendre.leggauss(16)
    for node,weight in zip(nodes,weights):
        projection=expm(k*((node+1)/2))[rows]
        for channel,r in enumerate((projection[:2],projection[2:])):
            # Sum rank-one matrix products over detected sites.
            for i in range(3):
                for j in range(3):
                    effect[channel,i,j] += (.5*weight/2)*(r[:,j].conj().T@r[:,i])
    step=expm(k)
    snapshots=[]
    for power in range(17):
        t=2**power
        if t in (1,16,256,4096,65536):
            snapshots.append((t,effect[:,:,:,launch,launch].copy(),
                              np.linalg.norm(step[:,launch])**2))
        if t<65536:
            effect+=step.conj().T@effect@step
            step=step@step
    return snapshots
