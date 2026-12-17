from audit import A,chi,lam,C,delta,e,fmt
from itertools import product
import numpy as np
import csv,sys
n=8;h=A('.001');w=A('.002')
Z=A(128)-A('.054')
a=64/Z;b=32/Z
def tail(x):return C(x**n)/n
park=lam*(1+h)*(tail(a)+tail(b)+h*(C(a)+C(b))+(1+h)*(C(w/(Z-64))+C(w/(Z-32))))
d=delta(n,h)
def budget(s,half):
    return (s*d+(7-s)*park)/(2 if half else 1)
extra=3*(d+6*park)/2
worst=max(extra,3*7*d/2)
rng=np.random.Generator(np.random.PCG64(228071))
def fit(obs,half,V):
    axes=[]
    for axis in (0,1):
        low=A(-1);high=A(1)
        for s in [1,7]:
            plus,minus,zero=map(int,obs[s,axis])
            m=plus+minus+zero
            assert min(plus,minus,zero)>=0 and m>0
            sign=-1 if s==7 and half else 1
            center=A(sign*(plus-minus))/m
            r=A(zero)/m+e(m,4)+budget(s,half)
            low=max(low,center-r);high=min(high,center+r)
        if low>high:return 'reject-box'
        axes.append([low,high])
    least=sum(max(A(0),lo,-hi)**2 for lo,hi in axes)
    most=sum(max(abs(lo),abs(hi))**2 for lo,hi in axes)
    if least>1 or most<V*V:return 'reject-radius'
    return 'feasible-envelope'
def emit():
    # Worst-axis demonstration, using coherent nominal equilibrium and
    # extra dephasing to a .65 fringe. Lost signs lean toward the rival.
    raw=[]
    for m in [10**4,10**6]:
        for truth in ['full','half','tracking','dephased']:
            obs={}
            for s,axis in product([1,7],[0,1]):
                visible=.65 if truth!='dephased' else 0
                full=visible if axis==0 else 0
                half=0 if axis==0 else (1 if s==1 else -1)*visible
                a,b=(half,full) if truth=='half' else (full,half)
                # remove probability .2 from the majority relative to rival
                positive=(1+a)/2-.2*(a>b)
                negative=(1-a)/2-.2*(a<=b)
                assert min(positive,negative)>=0
                obs[s,axis]=rng.multinomial(m,[positive,negative,.2])
                raw.append([m,truth,s,axis,*obs[s,axis]])
            if len(sys.argv)==1:
                print('M truth, full and half tests at visibility .65',m,truth,
                      fit(obs,False,A('.65')),fit(obs,True,A('.65')))
                if truth=='dephased':
                    print('zero floor test',fit(obs,False,A(0)),fit(obs,True,A(0)))
    return raw
if __name__=='__main__':
    raw=emit()
    if len(sys.argv)>1:
        out=csv.writer(sys.stdout,lineterminator='\n')
        out.writerow('attempts truth dose axis plus minus absent'.split())
        out.writerows(raw)
    else:
        print('park error per bank, full plus half angular allowances at s=1,7',*map(fmt,[park,extra,3*7*d/2]))
        for m in (10**4,10**6):
            threshold=worst+A('.4')+3*e(m,4)
            print('M, sufficient visibility strictly above',m,fmt(threshold))
            assert threshold<A('.65')
