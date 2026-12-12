import numpy as np
def estimate(data):
    n=len(data['plain']['order'])
    roots=np.exp(-2j*np.pi*np.arange(n)/n)
    def extract(d):
        p=np.array(d['scan']).reshape(n,n,2,2)
        H=4*np.einsum('a,b,i,j,abij',roots,roots,[-1,1],[-1,1],p)/n**2
        w=np.array(d['order'])
        success=w.sum(axis=1).mean()
        C=2*roots@(w[:,0]-w[:,1])/n/success
        return H,C,success
    H,C,q=extract(data['plain'])
    G,V,v=extract(data['crossed'])
    r=1/(16*data['prob'])
    radius=np.sqrt(max(0,r*r-abs(H)**2)*max(0,1-abs(C)**2))
    return dict(H=H,HJ=G,C=C,CJ=V,success=q,other=v,center=H*C,
                full=H*C+G*V,radius=radius)
