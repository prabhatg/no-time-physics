"""Same single-quantum control, causal response and delayed-junction response.
Exact enumeration on three active and two reserve rails. Phases 0,pi/2,pi.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import prod
words=list(product((0,1),repeat=3))
def slot(u,method):
    # dictionary of flag atom counts out of six, 0=empty, 1,2,3 listeners
    w=[0]*4
    if method=='late':
        majority=[i for i,b in enumerate(u) if u.count(b)==2]
        for c in range(6):
            w[1+majority[c%2] if majority else 0]+=1
    if method=='early':
        for i,c in product(range(3),range(2)):
            w[i+1 if u[i-1]!=u[i-2] or c else 0]+=1
    return w

T={m:[slot(u,m) for u in words] for m in ['early','late']}
for m,t in T.items():
    assert [sum(a) for a in zip(*t)]==[12]*4
    for i in range(3):
        for j,u in enumerate(words):
            assert t[j][i+1]==t[j^(4>>i)][i+1]
    # all pairs of sites at fixed local settings and references
    for i in range(3):
        for x,y,r,s in product(range(2),repeat=4):
            pair=Counter()
            for z,q in product(range(2),repeat=2):
                a,b,c=x^s^q,y^r^q,z^r^s
                u=[0]*3
                u[i],u[i-1],u[i-2]=a,b,c
                for f,n in enumerate(t[words.index(tuple(u))]):
                    pair[(int(f==i+1),int(f==((i-1)%3+1)))]+=n
            assert pair=={(0,0):12,(1,0):6,(0,1):6}
    print(m,'uniform word',t[0],'mixed 001',t[1],'over 6')
def model(m,cosine):
    rails=[1+cosine,1-cosine,1]
    flags=Counter()
    success=[0,0,0]
    for U in product(range(8),repeat=3):
        # integer weights / (5*54), 3 listeners and 6*3*3 seeds
        joint=Counter()
        for i in range(3):
            f=tuple((i+1)*int(words[u][i-1]!=words[u][i-2]) for u in U)
            joint[f]+=36
        for k,mass in enumerate(rails):
            for f in product(range(4),repeat=3):
                if f[k-1] and f[k-2]:
                    joint[f]+=mass*T[m][U[k]][f[k]]
        assert sum(joint.values())==270
        for f,n in joint.items():
            flags[f]+=n
            for k,u in enumerate(U):
                if f[k] and words[u].count(words[u][f[k]-1])==2:
                    success[k]+=n
    p=[F(s,270*6*8*8) for s in success]
    assert p==[F(2,3)+(m=='late')*F(r,15) for r in rails]
    assert F(sum(n for f,n in flags.items() if not f[0] and not f[1]),270*512)==F(1,10)
    print(m,'cos',cosine,'p',*(str(x) for x in p),'empty pair 1/10')
    return flags
for t in (0,1,-1):
    assert model('early',t)==model('late',t)
print('all 64 flag patterns agree for each phase after averaging logical words')
