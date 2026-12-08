"""First-click instrument on a finite two-body lattice with co-located reference qubits."""
import numpy as np
from scipy import sparse
from scipy.linalg import expm
from scipy.special import jv

Q=np.array([0.,.2,.65,.85,1e-4,-1e-4])
B=-.2
DT=.5
LABELS=('A','B','pair')

def lap(n,j):
    return sparse.diags([-j*np.ones(n-1),2*j*np.ones(n),-j*np.ones(n-1)],[-1,0,1],format='csr')

class System:
    def __init__(self,case,half=72,shalf=3):
        self.case=case
        self.x=np.arange(-half,half+1)
        self.y=np.arange(-shalf,shalf+1)
        self.n,self.m=len(self.x),len(self.y)
        left=sparse.eye(self.n,format='csr')
        support=sparse.eye(self.m,format='csr')
        internal=sparse.eye(2,format='csr')
        self.kc=sparse.kron(lap(self.n,1),sparse.eye(self.m*2),format='csr')
        self.ks=sparse.kron(left,sparse.kron(lap(self.m,.3),internal),format='csr')
        chan=np.tile([0.,1.],self.n*self.m)
        self.ec=.16*(1-chan)
        self.es=.28*chan
        same=(self.x[:,None]==self.y[None,:]).ravel().astype(float)
        self.mask=np.repeat(same,2)
        v=np.array([[.35,case['g']],[case['g'],-.15]])*(not case['transparent'])
        self.v=sparse.kron(sparse.diags(same),v,format='csr')
        self.eta=case['eta']*(not case['transparent'])
        self.h0=self.kc+self.ks+self.v+sparse.diags(self.ec+self.es)
        self.tag=self.mask[:,None]*self.eta*Q
        # [-2,9] encloses each rotating-frame spectrum by row sums, with spare margin.
        self.center=3.5
        self.radius=5.5
        self.hs=(self.h0-self.center*sparse.eye(self.n*self.m*2,format='csr'))/self.radius
        self.hs=self.hs.tocsr()
        self.bs=self.tag/self.radius
        order=np.arange(20)
        self.coeff=np.exp(-1j*self.center*DT)*jv(order,self.radius*DT)*(-1j)**order
        self.coeff[1:]*=2

    def propagate(self,psi,step=DT):
        order=np.arange(20)
        coeff=np.exp(-1j*self.center*step)*jv(order,self.radius*step)*(-1j)**order
        coeff[1:]*=2
        def apply(z):
            return self.hs @ z+self.bs*z
        previous,current=psi,apply(psi)
        result=coeff[0]*previous+coeff[1]*current
        for factor in coeff[2:]:
            previous,current=current,2*apply(current)-previous
            result+=factor*current
        return result*np.exp(-1j*B*Q*step)

    def energies(self,z):
        z=z[:,:4]
        def average(operator_z):
            return np.vdot(z,operator_z).real/4
        return np.array([average(self.kc@z),average(self.ks@z),average(self.ec[:,None]*z),
                         average(self.es[:,None]*z),average(self.v@z+self.tag[:,:4]*z),
                         average(.8*Q[:4]*z),average((.85-Q[:4])*z)])

    def total(self,z):
        z=z[:,:4]
        return np.vdot(z,self.h0@z+(self.tag[:,:4]+B*Q[:4]+.85)*z).real/4

    def pad(self,position,direction):
        offset=self.x-position
        mode=np.zeros(self.n,dtype=complex)
        width=abs(offset)<=2
        mode[width]=np.sin(np.pi*(offset[width]+3)/6)*np.exp(1j*direction*np.pi/2*offset[width])
        return mode/np.linalg.norm(mode)

def verify():
    toy=System(dict(g=.7,eta=.4,transparent=False),half=3,shalf=1)
    size=toy.h0.shape[0]
    inputs=np.eye(size,dtype=complex)[:,::max(1,size//6)][:,:6].copy()
    predicted=toy.propagate(inputs)
    errors=[]
    for idx,q in enumerate(Q):
        matrix=toy.h0.toarray()+np.diag(toy.tag[:,idx]+B*q)
        errors.append(np.max(abs(predicted[:,idx]-expm(-1j*DT*matrix)@inputs[:,idx])))
    return max(errors)

def overlaps(amps):
    # amps shape support-internal by 6 clock partitions; only first four are physical ensemble.
    return amps[:,:4].T @ amps[:,:4].conj() /4

def fringe(gram):
    tr=gram.trace().real
    return np.array([2*(gram[1,0]+gram[3,2])/tr,2*(gram[2,0]+gram[3,1])/tr,
                     2*gram[2,1]/(gram[2,2]+gram[1,1])])

