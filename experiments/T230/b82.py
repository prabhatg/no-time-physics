from common import *
from scipy.linalg import eigh_tridiagonal,expm
RULES=[('characters','abelian_cost')]*5
def run(i,rule):
    # SU(2) single-plaquette class functions χ_n=sin((n+1)x)/sin x.
    # Multiplication by 2cos x connects n to n±1, electric cost j(j+1).
    for c,g in product(list(contacts()),(.35,1.15)):
        t=flight(c,rule=='observe')[0]*.56
        N=16;ns=np.arange(N);j=ns/2;cas=j*(j+1)
        if rule=='abelian_cost':cas=j**2  # normalization independently fixed here
        ini=np.zeros(N);ini[0]=1.
        if rule=='observe':
            # Haar quadrature at Chebyshev nodes, independent coordinate representation
            x=np.arange(1,N+1)*math.pi/(N+1)
            V=np.sqrt(2/(N+1))*np.sin(np.outer(x,ns+1))
            H=(V*(g*cas))@V.T-np.diag(2*.62*np.cos(x))
            s=V.T@expm(-1j*t*H)@(V@ini)
            wil=np.vdot(V@s,2*np.cos(x)*(V@s)).real
        else:
            e,V=eigh_tridiagonal(g*cas,np.full(N-1,-.62))
            s=V@(np.exp(-1j*t*e)*V[0]);wil=2*np.vdot(s[:-1],s[1:]).real
        prob=abs(s)**2
        vals=[{'vacuum_Ramsey_real':s[0].real,'vacuum_Ramsey_imag':s[0].imag},
              {'half_spin_return':prob[1]},{'center_parity':np.dot((-1)**ns,prob)},
              {'electric_energy':g*np.dot(cas,prob)},{'fundamental_character':wil}][i]
        yield from yield_values(name(*c,g),vals)
