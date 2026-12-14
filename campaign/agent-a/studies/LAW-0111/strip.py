"""Spatial rail spectra. Z attracts the left rail, X is real rung tunneling."""
from field import *
from scipy.linalg import eigh_tridiagonal, eigh
def equivalent(e):
    return 4*(root(4,.95)-root(4,geo(e,10,.75,1,0,2)[4]))
large=equivalent(.02)
gap=np.array([equivalent(.02/128),d*.75])
orig=np.array([large,gap[1]])
angle=1e-5
bare=np.array([fA,fB])/sqrt(1-angle**2)
material=[(.00010,.75),(.000080,.90)]
def strip(n,spec,R,t):
    K,lam=spec
    z=np.linspace(-1,1,n+2)[1:-1]
    a=K*((n+1)/2)**2
    w=1+lam*z
    c=np.sqrt(1-t*t)
    def solve(sign):
        E,V=eigh_tridiagonal(2*a-sign*R*w/2,-a*np.ones(n-1),select='i',select_range=(0,1))
        return E,abs(V[:,0])
    E,p=solve(1)
    F,q=solve(-1)
    assert abs(F[0]-E[0]-R)<1e-12 and max(abs(p-q[::-1]))<1e-9
    return np.array([E[0],F[0],E[1]-E[0],p@q,c,t*(p@q),c*(p@q),p@(z*p),p@(w*p),q@(w*q)])
def device(n=193,hold=False):
    t=angle*orig/gap if hold else np.full(2,angle)
    return np.array([strip(n,spec,R,u) for spec,R,u in zip(material,gap,t)]),t
def independent(n,spec,R,t,f):
    K,lam=spec
    z=np.linspace(-1,1,n+2)[1:-1]
    k=K*((n+1)/2)**2
    H=np.kron(k*(2*np.eye(n)-np.eye(n,k=1)-np.eye(n,k=-1)),np.eye(2))
    c=sqrt(1-t*t)
    Z=np.diag([1.,-1.])
    H-=np.kron(np.diag(1+lam*z),np.array([[c,t],[t,-c]]))*R/2
    D=np.kron(np.eye(n),Z)
    def calc(Q):return eigh(H-f*Q*D,subset_by_index=(0,1))
    E,V=calc(0)
    eps=1.e-5
    g=(calc(eps)[0]-calc(-eps)[0])/(-2*eps)
    return E[1]-E[0],g[0],g[1],abs(V[:,0]@D@V[:,1])
if __name__=='__main__':
    f,w=table('rails','n site mode R bias bridge low high orbitalGap overlap diag transZ transX z0 w0 w1 force upperForce Wlow Whigh')
    for n in (97,193,385):
        for j,spec in enumerate(material):
            old=strip(n,spec,orig[j],angle)
            for mode,R,t,mat in [('cal',orig[j],angle,(.001,0)),('initial',orig[j],angle,spec),('both',gap[j],angle,spec),('bias',gap[j],angle*orig[j]/gap[j],spec),('mix',gap[j],.8,spec),('resonance',gap[j],1.,spec)]:
                r=strip(n,mat,R,t)
                w([n,'AB'[j],mode,R,r[4]*R,t*R,*r,bare[j]*r[4],-bare[j]*r[4],*(r[:2]-old[:2])])
                if n==193 and mode in ('bias','both','mix','resonance'):
                    vals=independent(n,mat,R,t,bare[j])
                    diff=abs(np.array(vals)-[R,bare[j]*r[4],-bare[j]*r[4],r[5]])
                    print(j,mode,'direct',*vals,'max error',max(diff))
                    assert max(diff)<2e-8
    f.close()
    print('calibration',orig,gap,bare,'ratio',orig/gap)
