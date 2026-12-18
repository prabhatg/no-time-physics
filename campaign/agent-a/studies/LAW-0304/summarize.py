from collections import defaultdict
from math import pi,sqrt
import numpy as np,sys
data=defaultdict(list)
for row in open(sys.argv[1] if len(sys.argv)>1 else 'sj.log'):
    t,*a=row.split()
    data[t].append([float(x) for x in a])
data={t:np.array(x) for t,x in data.items()}
assert len(data['state'])==90 and len(data['entropy'])==810
print('states, max residual',len(data['state']),data['state'][:,4].max())
def report(*x):print(*['%.6g'%i if isinstance(i,float) else i for i in x])
def get(t,M,r,s=None):
    x=data[t]
    y=x[(x[:,0]==M)&(x[:,2]==r)]
    if s is not None:y=y[y[:,3]==s]
    return y
for r in [4,2,8]:
    print('r',r)
    for M in [128,512,2048]:
        print('M',M)
        for mode in [1,2,0]:
            leak=get('leak',M,r,mode)[:,-1]
            report('cut, mean and min leakage',mode,leak.mean(),leak.min())
            for a in [.55,.7,.85]:
                E=get('entropy',M,r,mode)
                Z=E[(E[:,4]==a)&(E[:,-1]>=0)]
                if not len(Z):print('missing',a);continue
                area=Z[0,-2]
                S=Z[:,-1]
                h=S.mean()/area
                report('a,n,p,q,S,se,eta,G,beta',a,len(S),*Z[0,6:8],S.mean(),S.std(ddof=1)/sqrt(len(S)),h,1/(4*h),2*h/(pi*sqrt(6)*r*r))
                if M==512 and a==.7 and mode==1:base=S.mean()
                if M==2048 and a==.7 and mode==1:
                    report('test/cal, percent errors A,V3,V4',S.mean()/base,*[100*(base*4**(j/4)/S.mean()-1) for j in [2,3,4]])
    for name in ['time','space','wave']:
        for y in sorted(set(data[name][:,3])):
            z=get(name,2048,r,y)
            report(name,y,*z[:,4:].mean(axis=0))
