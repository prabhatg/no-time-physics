"""Inputs are branch operators and a prepared density matrix. No access to the selected law."""
import numpy as np
J = .25
tol = 1e-10

def norm(a):
    return float(np.linalg.norm(a,2))

def compare(l,r,rho):
    dim=len(rho)
    eye=np.eye(dim)
    assert all(norm(u.conj().T@u-eye)<tol for u in (l,r))
    # Generate the complete two-arm output and trace out memory.
    launch=np.vstack((l,-r))/np.sqrt(2)
    out=(launch@rho@launch.conj().T).reshape(2,dim,2,dim)
    port=np.trace(out,axis1=1,axis2=3)
    dark=float((port.sum()/2).real)
    work=float((J*(port[0,1]+port[1,0]+1)).real)
    q=float(-2*port[0,1].imag)  # L minus R
    a=l-r
    direct=float(np.trace(a@rho@a.conj().T).real/4)
    assert abs(direct-dark)<tol and abs(work-2*J*dark)<tol
    assert abs(q-np.trace(l@rho@r.conj().T).imag)<tol
    return direct,work,q

def residual(w):
    # U_n squared is evaluated in the vacuum frame. The second clock uses v versus r.
    n=w['00'].conj().T@w['n0']
    return w['0r'].conj().T@w['0v'], n@n

def mixed(w):
    # Exact for scalar branch phases. A mixed difference needs four separate arm calibrations.
    return w['nd']@w['0d'].conj().T, w['n0']@w['00'].conj().T
