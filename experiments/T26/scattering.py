"""Stationary scattering, unit incident amplitude, outgoing right boundary in equal leads."""
import numpy as np


def matched(k,v):
    v=np.asarray(v,dtype=float)
    z=np.exp(1j*k)
    energy=-2*np.cos(k)
    n=len(v)
    matrix=np.diag((energy-v).astype(complex))
    index=np.arange(n-1)
    matrix[index,index+1]=1
    matrix[index+1,index]=1
    # For a one-site device both lead self-energies belong to the same entry.
    matrix[0,0]+=z
    matrix[-1,-1]+=z
    source=np.zeros(n,complex)
    source[0]=z-1/z
    state=np.linalg.solve(matrix,source)
    return np.array([state[-1]/z**(n-1),state[0]-1]),state,matrix


def backwards(k,v):
    z=np.exp(1j*k)
    n=len(v)
    right,center=z**n,z**(n-1)
    energy=-2*np.cos(k)
    for offset in reversed(v):
        left=(offset-energy)*center-right
        right,center=center,left
    # At loop exit right=ψ(0), center=ψ(−1) with the outgoing amplitude fixed to 1.
    incoming=(z*right-center)/(z-1/z)
    reflected=right-incoming
    return np.array([1/incoming,reflected/incoming])


def infinitesimal(k,v,mask):
    amp,state,mat=matched(k,v)
    derivative=np.linalg.solve(mat,mask*state)
    spatial_phase=np.exp(1j*k*(len(v)-1))
    da=np.array([derivative[-1]/spatial_phase,derivative[0]])
    prob=abs(amp)**2
    cond=[-np.imag(aa*np.conj(a))/p if p>1e-14 else None
          for aa,a,p in zip(da,amp,prob)]
    dwell=np.dot(mask,abs(state)**2)/(2*np.sin(k))
    return prob,cond,float(dwell)


def measure(k,v,mask,g):
    amplitudes=[]
    independent=[]
    for sign in (1,-1):
        profile=v+sign*g*mask/2
        a,_,_=matched(k,profile)
        amplitudes.append(a)
        independent.append(backwards(k,profile))
    plus,minus=amplitudes
    rec=np.array(independent)
    numer=plus*np.conj(minus)
    mass=(abs(plus)**2+abs(minus)**2)/2
    longitudinal=(abs(plus)**2-abs(minus)**2)/2
    return dict(plus=plus,minus=minus,raw=numer,mass=mass,longitudinal=longitudinal,
                pooled=numer.sum(),independent=rec)
