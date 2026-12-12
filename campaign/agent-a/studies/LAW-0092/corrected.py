import numpy as np,json
from predict import get,matrix,trial
sizes=(2,4,6)
def step(n,s,mode):
    S,_,z=get(n);D=len(S)
    U=matrix(n,s)
    if mode=='return':U=np.array([(-1)**(k+a) for a,b,k in S])[:,None]*U
    bits=np.array([2*a+b for a,b,k in S])
    h=np.array([0,1,1,2])
    # For sharp initial pair d, the reachable battery label is 1+d_i-currentD_i.
    # A two-level ladder blocks only the local transition D=1 to F=0 for d_i=1.
    # Mixture starts diagonal on F,D. The three-level case permits all swaps.
    mask=np.ones((16,16))
    if mode=='sum':mask=(h[np.arange(16)%4,None]==h[np.arange(16)%4][None,:])
    rows=np.zeros((12,5))
    if mode in ('copy','ideal'):
        for i,v in enumerate(trial(n,s,'logged' if mode=='copy' else 'closed')[:12]):
            rows[i,:4]=[v[4],v[5],v[6],v[9]]
        return rows
    if mode=='short' or mode=='return':
        for d0 in range(4):
            # propagate all four F preparations as columns
            pi=np.array([(15**(4-int(h[d0])-int(h[f])))/16**4 for f in range(4)])
            v=np.zeros((D,16,4))
            for f in range(4):v[:,4*f+d0,f]=z
            for j in range(12):
                w=(U@v.reshape(D,-1)).reshape(v.shape)
                v.fill(0)
                for k,x in enumerate(bits):
                    for mem in range(16):
                        f,d=divmod(mem,4);f=f^x
                        if mode=="short" and d0 & (~d):continue
                        refused=(d0 & d & (~f)) if mode=='short' else 0
                        v[k,4*(d^refused)+(f^refused)]=w[k,mem]
                        if refused:rows[j,4]+=(w[k,mem]**2)@pi
                P=(v*v)@pi
                assert np.allclose(np.sum(v*v,axis=(0,1)),1,rtol=0,atol=1e-10)
                rows[j,0]+=((-1.)**h[bits])@P.sum(1)
                out=P.sum(0).reshape(4,4).sum(0)
                rows[j,1]+=((-1.)**h)@out
                rows[j,2]+=h@out
                rows[j,3]+=np.log(15)*((h-h[d0])@out)
    else:
        # Density operator on memory and system only, dephasing total D after swap.
        weights=np.array([15**(4-i.bit_count())/16**4 for i in range(16)])
        V=np.kron(np.outer(z,z),np.diag(weights))
        gate=np.zeros_like(V)
        for i,x in enumerate(bits):
            for m in range(16):
                f,d=divmod(m,4)
                gate[16*i+4*d+(f^x),m::16]=U[i]
        for j in range(12):
            V=(gate@V@gate.T)*np.tile(mask,(D,D))
            P=V.diagonal().reshape(D,16);out=P.sum(0).reshape(4,4).sum(0)
            rows[j,:4]=[((-1.)**h[bits])@P.sum(1),(-1.)**h@out,h@out,np.log(15)*(h@out-.125)]
    return rows
if __name__=='__main__':
    print(json.dumps([[[step(n,s,m).tolist() for m in ["ideal","short","return"]] for s in (1,-1)] for n in (5,8)],separators=(',',':')))
