import json,numpy as np
from scipy.optimize import brentq
from design import cases
def sector(M,L,k,product=False,scale=1.):
    a,b=np.indices((2,3))
    U=[]
    for same in [False,True]:
        r2=4*same
        x=5+scale*(.21*a+k*a*b)
        y=7+scale*(.135*b-.012*b*(b-1))
        p=np.zeros((2,3))
        for q in np.ndindex(p.shape):
            p[q]=brentq(lambda v:np.hypot(x[q],v)+np.hypot(y[q],v)+np.hypot(M,np.sqrt(r2)*v)-(M+14),0,12,xtol=1e-14)
        phase=L*(p-p[0,0])
        if product:phase=phase[:,:1]+phase[:1]-phase[0,0]
        Z=np.exp(1j*phase)/np.sqrt(6)
        A=abs(np.fft.fft2(Z,norm='ortho'))**2
        eig=np.linalg.svd(Z,compute_uv=False)**2
        U.append([A[0,:].sum(),A[:,0].sum(),A[0,0],np.mean(np.hypot(M,np.sqrt(r2)*p))-M,p.mean(),np.prod(eig)])
    return np.array(U)
def fold(weights,U,orientation):
    # signs on 00 are (-,-), impulse on the support is +2p
    a,b,c,d=weights
    y=(a+d)*U[1]+(b+c)*U[0]
    y[4]=2*(a-d)*U[1,4]*orientation
    return y
def gravity(R):
    def static(mu):
        f=1-mu/R
        M=mu-mu**2/(2*R)
        p=(1-f)**2/(16*np.pi*R*f)
        return np.array([f,M/(4*R**2*np.sqrt(1-M/R)),M,p,mu-M])
    return static(6)-static(4)
if __name__=='__main__':
    records=json.load(open('grid640_68_12.json'))
    data=[]
    for c in cases:
        w=np.array(records[c[0]][1])[:,3:].sum((0,1))
        for M in [10,30]:
            for L in [0,7,19,43]:
                for k in [0,.035]:
                    full=sector(M,L,k)
                    rival=sector(M,L,k,True)
                    data.append([[c[0],M,L,k],full.tolist(),fold(w,full,c[-1]).tolist(),fold(w,rival,c[-1]).tolist()])
    grav=[[c[0],R,gravity(R).tolist(),(w*gravity(R)).tolist()] for c in cases for R in [40,100]
          for w in [np.array(records[c[0]][1])[:,3:].sum()]]
    print(json.dumps([data,grav]))
