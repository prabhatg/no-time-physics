"""Amplitude sums over signal outputs. Closed amplitudes indexed by XOR masks,
logged and fresh trials sum sector probability matrices instead."""
import numpy as np,math,json,gzip
sizes=(0,1,3,7)
def get(N):
    Q=N+1
    S=[(a,b,k) for a in (0,1) for b in (0,1) for k in range(Q+1-a-b)]
    idx={z:i for i,z in enumerate(S)}
    start=np.zeros(len(S))
    for k in range(N+1):start[idx[1,0,k]]=math.sqrt(math.comb(N,k)*.5**N)
    return S,idx,start
def matrix(N,s):
    S,ix,start=get(N)
    G=np.zeros((len(S),len(S)))
    for i,(x,y,k) in enumerate(S):
        for a,b in ([(x,y)] if x==y else [(1,0),(0,1)]):
            amp=(1 if x==y else (-1)**(b*y)/math.sqrt(2))*s**b
            A=k+a;B=N+1-A
            for r in range(1+(A>0)):
                for t in range(1+(B>0)):
                    G[ix[r,t,A-r],i]+=amp*s**t*(-1)**(r*a+b*t)/math.sqrt(2**((A>0)+(B>0)))
    assert np.allclose(G.T@G,np.eye(len(S)))
    return G
def trial(N,s,mode):
    S,ix,z=get(N);U=matrix(N,s)
    bits=np.array([2*a+b for a,b,k in S])
    h=np.array([i.bit_count() for i in range(4)])
    decay=7/8
    w=0.;last=0.
    if mode=='closed':
        state=np.zeros((4,4,len(S)));state[0,0]=z
    else:state={(0,0):np.outer(z,z)}
    rows=[]
    for n in range(32):
        if mode=='closed':
            v=state@U.T
            for bit in range(4):
                mask=bits==bit
                state[:,:,mask]=v[np.arange(4)[None,:]^bit,np.arange(4)[:,None],:][:,:,mask]
            prob=(state**2).sum(axis=(0,1))
            wh=(state**2).sum(axis=(0,2))
        else:
            nxt={}
            for (f,d),rho in state.items():
                v=U@rho@U.T
                for bit in range(4):
                    m=(bits==bit)
                    key=(d,f^bit) if mode=='logged' else (0,bit)
                    nxt[key]=nxt.get(key,0)+v*m[:,None]*m[None,:]
            prob=sum(v.diagonal() for v in nxt.values())
            wh=np.array([sum(v.trace() for (_,b),v in nxt.items() if b==j) for j in range(4)])
            state=nxt
        P=np.bincount(bits,weights=prob,minlength=4)
        # F and D initially thermally mixed. A branch carries their initial bits permuted and XOR-translated.
        x=wh@h
        w+=math.log(15)*decay*(x-last)
        last=x if mode!='fresh' else 0.
        rows.append([*P,P@((-1.)**h),decay**2*(wh@((-1.)**h)),.125+decay*x,
                     P[1]-P[2],N+1-P@h,w])
    return rows
if __name__=='__main__':
    table=[[[trial(n,s,m) for m in ['closed','logged','fresh']] for s in [1,-1]] for n in sizes]
    open('locked.json','w').write(json.dumps(table,separators=(',',':')))
