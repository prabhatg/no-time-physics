from common import *
from scipy.linalg import expm
RULES=[('covariant','drop_scalar'),('covariant','zero_flux'),('covariant','drop_scalar'),('covariant','zero_flux'),('covariant','drop_scalar')]
def hop(A):
    h=np.zeros((4,4),complex)
    for j,a in enumerate(A):
        k=(j+1)%4;h[k,j]=-.67*np.exp(1j*a);h[j,k]=h[k,j].conjugate()
    return h
def run(i,rule):
    for c,flux,gauge in product(list(contacts()),(0.,1.35),(0.,.52)):
        t=flight(c,rule=='observe')[0]*.59
        A=np.array([.12,-.23,.31,flux-.20]);mu=gauge*np.array([0.,1.,-1.,.5])
        if rule=='zero_flux':A=np.array([.12,-.23,.31,-.2])
        h=hop(A);psi0=np.array([1.,0,0,0],complex)
        def U(z):return np.exp(1j*mu*z)
        def transformed(z):
            u=U(z)
            return u[:,None]*h*u.conj()[None,:]-np.diag(mu)
        if rule=='observe' or rule=='drop_scalar':
            def f(z,s):
                hh=transformed(z)+(np.diag(mu) if rule=='drop_scalar' else 0.)
                return -1j*hh@s
            psi=advance(f,t,psi0)*U(t).conj()
        else:psi=expm(-1j*t*h)@psi0
        J=-2*(psi[0].conjugate()*h[0,1]*psi[1]).imag
        vals=[{'local_return_real':psi[0].real,'local_return_imag':psi[0].imag},
              {'opposite_click':abs(psi[2])**2},{'transported_phase_quadrature':(psi[1]*np.exp(-1j*A[0])).imag},
              {'signed_link_current':J},{'mean_ring_distance':np.dot(abs(psi)**2,[0,1,2,1])}][i]
        yield from yield_values(name(*c,flux,gauge),vals)
