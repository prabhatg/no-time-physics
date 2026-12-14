import numpy as np,json,math
from cases import setup,hop,pump,stores
from forecast import measures,P
fresh=[('turn',.6,.8,1,1.),('load',-.8,.6,1,1.24)]
def prediction(case,n):
    S=[P]
    for u,v in [(-1,-1)]+[(u,v) for u in range(n) for v in range(n)]:
        for t in range(-1,n):
            clicks=[i for i,x in enumerate([u,v,t]) if x>=2]
            S.extend((u,v,t,j) for j in clicks or [-1])
    pos={v:i for i,v in enumerate(S)}
    H=np.zeros((len(S),len(S)))
    p,k,g,theta=setup(case)
    def bond(node,other,h):
        a,b=pos[node],pos[other]
        H[a,b]=H[b,a]=h
    bond(P,(-1,-1,-1,-1),pump)
    for node in S[1:]:
        w,v,t,j=node
        if w<0:bond(node,(0,0,t,j),stores[0])
        if t<0:bond(node,(w,v,0,j),stores[1])
        for i,x in enumerate(node[:3]):
            if x>=1:H[pos[node],pos[node]]+=k[i]+(.11*(i-1) if x==1 else .031*(x-2))
            if 0<=x<n-1:
                to=list(node);to[i]+=1
                if x==1 and j==-1:to[-1]=i
                bond(node,tuple(to),g[i] if x<2 else hop[i])
    e,U=np.linalg.eigh(H)
    assert min(np.diff(e))>1e-10
    occ=(U*U)@(U[0]**2)
    r=measures(case,S,occ)
    mask=np.min(np.array(S)[:,:3],axis=1)>=2
    B=U[mask]*U[0]
    G=B.T@B
    avg=np.sum(G*np.sinc((e[:,None]-e[None,:])*128/np.pi))
    return {k:r[k] for k in ('first','triple','impulse','store','reservoir')}|dict(M=4*r['triple']*math.cos(sum(theta)),M128=4*avg*math.cos(sum(theta)),levels=len(S))
if __name__=='__main__':
    print(json.dumps([[prediction(case,n) for n in [6,10,4]] for case in fresh]))
