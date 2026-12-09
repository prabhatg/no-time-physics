"""A trapped charged oscillator exchanges displacement with a second resonant mode."""
import cmath
import math
from functools import lru_cache
from impulse import calibration

def observables(a,b,phase,leaked,h,om):
    overlap=cmath.exp(1j*phase-.5*(abs(a)**2+abs(b)**2+leaked))
    vacuum=math.exp(-abs(b)**2)
    return dict(spin_y=overlap.imag,contrast=abs(overlap),herald_y=2*overlap.imag/(1+vacuum),
                central_E=h*om*abs(a)**2,memory_E=h*om*abs(b)**2,
                reserve_E=h*om*leaked,herald_p=.5*(1+vacuum),phase=phase)

def predict(c,variant):
    k,h=calibration()
    a=b=0j
    leaked=phase=0.
    omega=c["omega"]
    rows=[]
    for u,v,theta in c["word"]:
        z=k*c["charge"]*complex(u,v)/math.sqrt(2*h*c["mass"]*omega)
        phase+=(z*a.conjugate()).imag
        a+=z
        if variant=="fresh" and theta:
            leaked+=abs(b)**2
            b=0j
        ct,st=math.cos(theta),math.sin(theta)
        a,b=ct*a-st*b,st*a+ct*b
        obs=observables(a,b,phase,leaked,h,omega)
        rows.append(dict(**obs,central_real=a.real,central_imag=a.imag,memory_real=b.real,memory_imag=b.imag))
    return rows

@lru_cache(None)
def ops(cut):
    import numpy as np
    from scipy.sparse import diags,kron,eye
    lower=diags(np.sqrt(np.arange(1,cut)),1,shape=(cut,cut),format="csr")
    ident=eye(cut,format='csr')
    a=kron(lower,ident,format='csr')
    b=kron(ident,lower,format='csr')
    # Generator maps a coherent excitation on central mode a to +sin(theta) in b.
    return a,b,b.T@a-a.T@b

def evaluate(c,cut):
    import numpy as np
    from scipy.sparse.linalg import expm_multiply
    h,k=.9,.8
    a,b,mix=ops(cut)
    st=np.zeros(cut**2,complex)
    st[0]=1.
    rows=[]
    old_energy=0.
    cumulative_drive_work=0.
    both_occupations=(np.arange(cut)[:,None]+np.arange(cut)[None,:]).ravel()
    for u,v,theta in c["word"]:
        z=k*c["charge"]*complex(u,v)/math.sqrt(2*h*c["mass"]*c['omega'])
        if z:
            st=expm_multiply(z*a.T-z.conjugate()*a,st,traceA=0)
        before_mix=float(both_occupations@(np.abs(st)**2))*h*c['omega']
        source_to_modes=before_mix-old_energy
        cumulative_drive_work+=source_to_modes
        if theta:
            st=expm_multiply(theta*mix,st,traceA=0)
        probability=np.abs(st.reshape((cut,cut)))**2
        en_a=h*c['omega']*float(np.arange(cut)@probability.sum(axis=1))
        en_b=h*c['omega']*float(np.arange(cut)@probability.sum(axis=0))
        total_after=en_a+en_b
        exchange_residual=total_after-before_mix
        old_energy=total_after
        pb_empty=float(probability[:,0].sum())
        ov=st[0]
        rows.append(dict(spin_y=float(ov.imag),contrast=float(abs(ov)),herald_y=float(2*ov.imag/(1+pb_empty)),
              central_E=en_a,memory_E=en_b,source_work_step=source_to_modes,
              total_drive_work=cumulative_drive_work,passive_exchange_energy_residual=exchange_residual,herald_p=.5*(1+pb_empty),
              boundary_population=float(probability[-1,:].sum()+probability[:-1,-1].sum()),
              norm=float(probability.sum())))
    return rows

def policies(c,port):
    memo=predict(c,'coherent')
    fresh=predict(c,'fresh')
    # A reader that skips heralding on the meter reports the unconditional final Y instead.
    if port=='herald_y':
        alt=memo[-1]['spin_y']
    elif port=='memory_E':
        # An absorbing calorimeter lumps the still-local memory and irretrievably emitted energy.
        alt=fresh[-1]['memory_E']+fresh[-1]['reserve_E']
    else:
        alt=fresh[-1][port]
    return memo[-1][port],alt,memo
