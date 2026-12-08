import numpy as np
from common import CASES,TRIALS,write
def specimen(label):
    n=3 if label=='short' else (7 if label.startswith('violet') else 5)
    target=n//2; edges=[(j,(j+1)%n) for j in range(n)]
    if label.endswith('chord'):edges.append((0,target))
    p=np.zeros((n,n))
    for i,j in edges:p[i,j]=p[j,i]=1
    if label=='biased_loop':
        for i in range(n):p[i,(i+1)%n]=4
    return target,edges,p/p.sum(axis=1)[:,None]

def excursions(label,seed):
    b,edges,p=specimen(label)
    rng=np.random.default_rng(seed);ids=np.arange(TRIALS);pos=np.zeros(TRIALS,int)
    marked=np.zeros(TRIALS,bool);counts=np.zeros(TRIALS,int);cdf=p.cumsum(axis=1)
    while len(ids):
        u=rng.random(len(ids))
        pos[ids]=(u[:,None]>=cdf[pos[ids]]).sum(axis=1)
        counts[ids]+=1;marked[ids]|=pos[ids]==b;ids=ids[pos[ids]!=0]
    hist=np.bincount(2*counts+marked)
    return [dict(case=label,events=k//2,visited=k%2,frequency=int(c)) for k,c in enumerate(hist) if c]
def rod(edges,b):
    seen={0};front={0};depth=0
    while b not in seen:
        front={j for edge in edges for i,j in (edge,edge[::-1]) if i in front}-seen
        assert front;seen|=front;depth+=1
    return depth
def acquire():
    st=[];hist=[]
    for i,case in enumerate(CASES):
        b,e,p=specimen(case)
        # Soft control is given precisely the same trace since token material is matched.
        seed=476000+(CASES.index('amber_chord') if case=='soft_chord' else i)
        hist.extend(excursions(case,seed))
        st.append(dict(case=case,home_degree=int((p[0]>0).sum()),rod=rod(e,b)))
    write('excursions.csv',hist);write('local-ports.csv',st)
    # Three equal branches around a triangle give 2/3 of a unit bond response.
    write('short-reference.csv',[dict(voltage=(2/3)/1.7,thermal=(2/3)*.7/2.5,rod=1)])
if __name__=='__main__':acquire()
