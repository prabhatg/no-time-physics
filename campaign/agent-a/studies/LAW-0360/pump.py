"""Finite pump, all pair occupations and final records. No use of the predicted shares."""
import numpy as np
from math import sqrt,sin,log,ceil
from scipy.linalg import expm
from scipy.stats import binom
from itertools import combinations
from pathlib import Path
p=np.array([.50,.25,.01,.24])
m,h=.0656413936337,1.25114250128
def readout(i):
    M=m if i<2 else h
    x=(4+m*m-M*M)/4
    k=sqrt(x*x-m*m)
    j=k*(1/x+1/(2-x))
    assert abs(x+sqrt(k*k+M*M)-2)<1e-12
    return [int(i>=2),j*(1-i%2),j*(i%2),(-1)**i*k*j, x,2-x]
O=np.array([readout(i) for i in range(4)])
def distribution(w,n,dose,ph,labels):
    # Pairs are even fermion operators. Disjoint pair moves have positive sign.
    states=[s for j in range(n+1) for s in combinations(range(len(w)),j)]
    H=np.zeros((len(states),len(states)),complex)
    for i,s in enumerate(states):
        if len(s)==n:continue
        for k in range(len(w)):
            if k in s: continue
            j=states.index(tuple(sorted(s+(k,))))
            H[j,i]=sqrt((n-len(s))*w[k])*np.exp(1j*ph[k])
    H+=H.conj().T
    pr=abs(expm(-1j*dose*H)[:,0])**2
    assert abs(pr.sum()-1)<1e-11
    grouped=np.zeros(n+1)
    paths=np.zeros(4)
    pair=np.zeros((4,4))
    for x,s in zip(pr,states):
        assert 2*(n-len(s))+sum(O[labels[i],4:].sum() for i in s)==2*n
        assert sum(+1-1 for _ in s)==0
        grouped[len(s)]+=x
        if len(s)==n:
            for i in s:paths[labels[i]]+=x/n
            if n==2: pair[tuple(sorted(labels[list(s)]))]+=x
    if grouped[-1]==0:return grouped,paths,pair
    return grouped,paths/grouped[-1],pair/grouped[-1]
def fmt(*seq):return ' '.join('%.10g'%x for x in seq)
def entropy(q):return -sum(x*log(x) for x in np.ravel(q) if x>0)
if __name__=='__main__':
    data=[]
    print('O mixed Ax Ay H E+ E-')
    for row in O:print(fmt(*row))
    print('single',fmt(*(p@O)))
    for d in [1,3]:
        w=np.repeat(p/d,d);lab=np.arange(len(w))//d
        D=1-w@w; weak=p*(1-p/d)/D
        print('labels weak D and shares',d,fmt(D,*weak))
        for a in [.04,.08,.4,1.2]:
            ph=np.arange(len(w))*.37
            S=distribution(w,1,a,ph,lab)
            pair,shares,joint=distribution(w,2,a,ph,lab)
            Z=distribution(w,2,a,np.zeros_like(ph),lab)
            assert max(abs(S[1]-p))<1e-11 and abs(S[0][1]-sin(a)**2)<1e-12
            assert abs(joint-Z[2]).max()<1e-11
            ratio=pair[2]/S[0][1]**2
            err=max(abs(shares-weak))
            print(d,a,'probabilities, ratio, repeat, maximum share error',fmt(*pair,ratio,np.trace(joint),err))
            print('conditional',fmt(*(shares@O)),'mean pump loss, pair record entropy',fmt(2*(pair[1]+2*pair[2]),entropy(joint)))
            for i in range(4):
                for j in range(i,4):
                    data.append(fmt(d,a,i,j,joint[i,j],pair[2]*joint[i,j],(O[i,3]+O[j,3])/2))
            if a==.08:
                assert abs(ratio-D)<.005 and err<.005 and np.sign(shares@O[:,3])==(-1 if d==1 else 1)
                print('shares',fmt(*shares),'entropy of single distribution, single detection',fmt(entropy(p),S[0][1]))
                print('mean attempts per 100 double tags perfect and .8 per pair',fmt(100/pair[2],100/(pair[2]*.8**2)))
                # Blind rescaling of accepted pairs by path gains, post-selection bias
                for eps in [.01,.05,.2]:
                    Z=(O[:,3,None]+O[:,3])/2
                    W=joint*(1+eps*np.sign(Z))
                    print('event bias eps and H',fmt(eps,np.sum(W*Z)/W.sum()))
                if d==1:
                    H=shares@O[:,3]; zmax=max(abs(O[:,3]))
                    N=ceil(2*zmax**2*log(20)/(abs(H)-.01)**2)
                    print('Hoeffding sign sufficient accepted N, mean attempts',N,ceil(N/pair[2]))
            if a==.4: assert abs(ratio-D)>.005
    save=Path('joint.dat');save.write_text('\n'.join(data)+'\n')
    for w in [np.array([1.,0,0,0]),np.ones(4)/4]:
        t,q,_=distribution(w,2,.08,np.zeros(4),np.arange(4))
        print('single or uniform control',fmt(t[2],*q))
    q0=.98*(p@p)
    for n in [10,30,100]:
        k=int(binom.ppf(.05,n,q0))-1
        print('n reject at or below k size power',n,k,fmt(binom.cdf(k,n,q0),binom.cdf(k,n,.02)))
    # Fully distinct time bins and independent draws restore the elementary distribution
    print('distinguishable bin repeat, H',fmt(sum(np.diag(np.outer(p,p))),p@O[:,3]))
    print('critical independently-timed admixture',fmt(-(p*(1-p)@O[:,3])/(1-p@p)/(p@O[:,3]-(p*(1-p)@O[:,3])/(1-p@p))))
