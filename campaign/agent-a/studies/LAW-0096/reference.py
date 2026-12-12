import numpy as np,json
from apparatus import rows,prepare,axes
from finite import coupled,one
T=np.arange(0,461,2)
x,k=axes(320)
g=prepare(rows[1],320)
u,v=g[:,135],g[132,:]/g[132,135]
a,b=7/6,1/1.15+1/6
def gate(g,p,lo):
    r,k=axes(len(g))
    y=np.fft.ifft(np.exp(-1j*np.outer(T,p*(1-np.cos(k))))*np.fft.fft(g))
    return (abs(y[:,(r>=lo)&(r<=lo+20)])**2).sum(1)/(abs(g)**2).sum()
onegate=gate(u,a,90)
twogate=onegate*gate(prepare(rows[1],448)[196,:],b,75)
amp=np.zeros((len(T),143,145),complex)
P=np.zeros(len(T))
for i,j in np.ndindex(2,3):
    vx=.21*i*((x>0)&(x<13))
    vy=[0,.135,.246][j]*((x>0)&(x<11))
    if i*j:
        Z=coupled(g,a,b,vx[:,None]+vy[None,:],T,extra=165)[:,177:,175:]
    else:
        Z=one(u,a,vx,T)[:,177:,None]*one(v,b,vy,T)[:,None,175:]
    amp+=Z/6
    P+=(abs(Z)**2).sum((1,2))/6
    del Z
Q=(abs(amp)**2).sum((1,2))
np.savetxt('visits.csv',np.array([T,onegate,twogate,P,Q]).T,delimiter=',',header='t,gate1,gates12,both,ground',comments='',fmt='%.13g')
timed=json.load(open('timed.json'))['sign']
for t in [30,94,112,210,340]:
    d=timed[str(t)]
    assert np.max(abs(np.array([P[t//2],Q[t//2]])-np.array(d['output'])[[3,10]]))<1.e-9
target=np.array(json.load(open('locked.json'))['sign']['output'])[[3,10]]
for horizon in [160,460]:
    for j,w in enumerate([onegate,twogate]):
        R=[]
        for mask in [T<=horizon,(T<=horizon)&(T%4==0),(T<=horizon)&(T%4==2)]:
            result=np.average(np.array([P,Q])[:,mask],axis=1,weights=w[mask])
            R.append(result)
            print(horizon,j+1,'accept',w[mask].mean(),'both,ground',result,'error',abs(result-target))
        print('grid change',abs(R[1]-R[2]))
