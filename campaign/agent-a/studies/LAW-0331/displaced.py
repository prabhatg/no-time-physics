"""Independent displaced evaluator. Only shared inputs are component matrices
and the baseline entropy, support coefficients, K and J in pred.dat."""
import numpy as np
from scipy.special import logsumexp
from scipy.optimize import brentq
from scipy.linalg import eigvalsh
from response import cell

def equilibrium(cells,S,L):
    spectra=[eigvalsh(t/L+v*L+r,driver='evd') for t,v,r in cells]
    def energy(b):
        U=0;Z=0
        for e in spectra:
            z=logsumexp(-b*e)
            U+=np.exp(-b*e-z)@e
            Z+=z
        return U,Z
    def residual(b):
        u,z=energy(b)
        return z+b*u-S
    b=brentq(residual,0,16,xtol=2e-14)
    assert abs(residual(b))<1e-10
    return energy(b)[0],b
def direct(cells,S,D,la,h):
    # two 4-point third derivatives at +/-h,+/-2h and +/-2h,+/-4h
    # Richardson removes leading h^2. K uses symmetric second differences.
    table={}
    for k in [0,-1,1,-2,2,-4,4]:
        L=1+k*h
        u,b=equilibrium(cells,S,L)
        table[k]=u+la*L+D/L
    assert abs(table[0])<1e-10
    def curv(k):
        g=lambda j:(1+h*j)*table[j]
        return np.array([(table[k]-2*table[0]+table[-k])/(k*h)**2,
            (g(2*k)-g(-2*k)-2*(g(k)-g(-k)))/(2*(k*h)**3)])
    return (4*curv(1)-curv(2))/3
def main():
    out=[]
    for row in np.loadtxt('pred.dat'):
        n,m,b,group,S,D,la,Kt,K,Ksep,Kp,J,error=row
        cells=[cell(j,int(n),m) for j in (0,1) if group==2 or j==group]
        assert D>0
        want=np.array([K,J])
        a=direct(cells,S,D,la,.02);c=direct(cells,S,D,la,.01)
        err=abs(c-want)/np.maximum(1,abs(want))
        print('n m b group coarse fine normalized errors',int(n),m,b,int(group),*a,*c,*err)
        out.append([*row,*a,*c,*err])
        if m==0:
            for L in (.6,.9,1.1,1.5,2.):
                u,_=equilibrium(cells,S,L)
                assert u+la*L+D/L<=1e-9
    A=np.array(out)
    np.savetxt('score.dat',A,fmt='%.16g')
    print('largest K and J errors',*A[:,-2:].max(0))
    print('passes both',sum(A[:,-2:].max(1)<2e-4))
    print('naive misses',sum(abs(A[:,12])>2e-4*np.maximum(1,abs(A[:,11]))))
    print('K positive by protocol T S pop',*(sum(A[:,i]>0) for i in (7,8,10)))
    print('offset shift flips and D remains positive',sum(A[:,5]>A[:,8]))
    print('J sign differs from equal time',sum(A[:,11]*(A[:,11]+A[:,12])<0))
if __name__=='__main__':main()
