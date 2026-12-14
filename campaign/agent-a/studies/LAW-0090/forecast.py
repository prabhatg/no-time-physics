import numpy as np,itertools,json,math
from cases import cases,setup,hop,pump,stores
P=(-2,-2,-2,-1)
def labels():
    states=[P]
    for x,y in [(-1,-1)]+list(itertools.product(range(6),repeat=2)):
        for z in range(-1,6):
            clicks=[i for i,t in enumerate((x,y,z)) if t>=2]
            states.extend((x,y,z,j) for j in (clicks or [-1]))
    return states
def model(case):
    S=labels()
    pos={v:i for i,v in enumerate(S)}
    H=np.zeros((len(S),len(S)))
    p,k,g,angles=setup(case)
    def edge(u,v,w):
        a,b=pos[u],pos[v]
        H[a,b]=H[b,a]=w
    edge(P,(-1,-1,-1,-1),pump)
    for state in S[1:]:
        x,y,z,j=state
        if x<0:edge(state,(0,0,z,j),stores[0])
        if z<0:edge(state,(x,y,0,j),stores[1])
        for i,n in enumerate(state[:3]):
            if n>=1:H[pos[state],pos[state]]+=k[i]+(.11*(i-1) if n==1 else .031*(n-2))
            if 0<=n<5:
                v=list(state)
                v[i]+=1
                if n==1 and j<0:v[-1]=i
                edge(state,tuple(v),g[i] if n<2 else hop[i])
    return S,H
def stationary(H):
    eig,U=np.linalg.eigh(H)
    out=np.zeros(len(H))
    for group in np.split(np.arange(len(H)),np.flatnonzero(np.diff(eig)>1e-10)+1):
        out+=(U[:,group]@U[0,group])**2
    return out
def measures(case,S,prob):
    p,k,g,phase=setup(case)
    q=np.array(S)
    d=q[:,:3]
    hit=d>=2
    seen=hit.all(axis=1)
    labels=q[:,3,None]==np.arange(3)
    def read(x):return (prob@x).tolist()
    reservoir=2*read((d>=3).sum(axis=1))
    report=dict(first=read(labels),marginal=read(hit),pair=read(hit&np.roll(hit,-1,axis=1)),
        triple=read(seen),ordered=read(labels&seen[:,None]),none=read(q[:,3]<0),
        impulse=read((d>=1)@p),kinetic=read((d>=1)@k),store=6*read(hit.sum(axis=1)),
        reservoir=reservoir,latch=2*read((d==2).sum(axis=1)),source=8*read((d<0).sum(axis=1)),
        flight=8*read(((d==0)|(d==1)).sum(axis=1)),detune=read(np.where(d==1,.11*(np.arange(3)-1),
            np.where(hit,.031*(d-2),0)).sum(axis=1)))
    report['bond']=-report['kinetic']-report['detune']
    report['phase']=[]
    for eff in [1,.85]:
        for v in [1,.45,0,-1]:
            scale=report['triple']*eff**3*v
            t=scale*math.cos(sum(phase))
            report['phase'].append([t,-t,-t,-t,scale*math.sin(sum(phase))])
    return report
if __name__=='__main__':
    locked=[]
    for case in cases:
        S,H=model(case)
        locked.append([measures(case,S,prob) for prob in (stationary(H),np.ones(len(S))/len(S))])
    print(json.dumps(locked,separators=(',',':')))
