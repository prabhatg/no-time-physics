from fractions import Fraction as Q
from collections import Counter
from itertools import product
from math import gcd,sqrt
import csv
codes=(4,5,5,6)

def advance(r,tape):
    d=codes[tape[0]]
    h=int(r+d>=8)
    j=-(8-d) if h else d
    assert -(r)<=j<=7-r and j!=0
    return (r+j,tape[1:]+tape[:1]),h

def undo(s,t):
    d=codes[t[-1]]
    return ((s-d)%8,t[-1:]+t[:-1]),int(s<d)

def policy(signs):
    return 1-signs[-1]

def certain(signs):
    if not signs[-1]:return 1
    if signs[-3:]==(1,1,1):return 0
    return None

def check_tape():
    for n in range(1,6):
        seen=set()
        for word in product(range(4),repeat=n):
            period=n*8//gcd(sum(codes[t] for t in word),8)
            for r in range(8):
                initial=r,word
                a,h=advance(*initial)
                assert undo(*a)==(initial,h)
                seen.add(a)
                for _ in range(period-1):a=advance(*a)[0]
                assert a==initial
        assert len(seen)==8*4**n
        print('permutation verified',n,len(seen))

def words(n,swap=False):
    c=Counter()
    for t in product(range(4),repeat=n):
        for r in range(8):
            w=()
            s=r
            for digit in t:
                (s,_),h=advance(s,(digit,))
                w+=h,
                if swap:s=7-s
            c[w]+=1
    return c

def prob(c,pred,cond=lambda w:True):
    return Q(sum(v for w,v in c.items() if cond(w) and pred(w)),sum(v for w,v in c.items() if cond(w)))

def main():
    check_tape()
    with open('words.csv','w') as f:
        f.write("signs,ways,total,next_low,next_high,certain\n")
        for n in range(1,9):
            c=words(n)
            assert set(c)=={w for w in product(range(2),repeat=n) if '00' not in ''.join(map(str,w)) and '1111' not in ''.join(map(str,w))}
            if n==1:continue
            seen={w[:-1] for w in c}
            for u in sorted(seen):
                a,b=c[u+(0,)],c[u+(1,)]
                y=certain(u)
                assert y==(None if min(a,b) else int(b>0))
                print(''.join(map(str,u)),a+b,sum(c.values()),a,b,y,sep=',',file=f)
            assert prob(c,lambda w:policy(w[:-1])==w[-1])==Q(3,4)
            if n>=4:
                assert prob(c,lambda w:certain(w[:-1])!=None)==Q(25,64)
                if n==4:print('best 3-bit policy accuracy',Q(sum(max(c[u+(0,)],c[u+(1,)]) for u in seen),sum(c.values())))
    for swap in [False,True]:
        c=words(3,swap)
        cond=lambda w:w[0]==0
        win=prob(c,lambda w:w[1]==1,cond)
        skip=prob(c,lambda w:w[2]==1,cond)
        print("swap",swap,"P(high after low)",win,"skip one",skip,"accuracy",prob(c,lambda w:policy(w[:1])==w[1]))
        assert win==(Q(1,8) if swap else 1)
        if not swap:assert skip==Q(5,8)
    p=Q(1,100)
    observed=Counter()
    for (a,b),mass in words(2).items():
        for i,j in product([0,1],repeat=2):
            observed[a^i,b^j]+=mass*(p if i else 1-p)*(p if j else 1-p)
    accur=prob(observed,lambda w:policy(w[:1])==w[1])
    trial=Q(95,100)*Q(98,100)**2
    print("noise start-report",trial,"correct reported",accur,"correct/all",trial*accur,"wrong/all",trial*(1-accur),"missing/all",1-trial)
    print("apparent P(high after low)",prob(observed,lambda w:w[1]==1,lambda w:w[0]==0))
    assert accur==Q(3,4)-p*(1-p)
    print("forecast vs true label",Q(3,4)-p/2)
    for name,L in [('constant',lambda s:64),('lattice',lambda s:64+s),('irrational',lambda s:64+sqrt(2)*s)]:
        p=sum(L(s) for d in codes for s in range(d))/(4*sum(map(L,range(8))))
        print(name,'held high fraction',format(p,'.12f'))
    # Relative placement of unrelated updates with respect to contacts.
    for pos in product(range(5),repeat=2):
        for r,x,nxt in product(range(8),range(4),range(4)):
            tape=(x,nxt)
            (s,t),h=advance(r,tape)
            for reverse in [False,True]:
                # reversible decoupled counters interleaved at arbitrary cuts
                registers=[0,0]; f=0
                for cut in range(5):
                    for k in ([1,0] if reverse else [0,1]):
                        if pos[k]==cut:registers[k]+=1
                    if cut==0:f^=policy((h,))
                    if cut==1:copy=f
                    if cut==2:f^=1-undo(s,t)[1]
                    if cut==3:target=advance(s,t)[1]
                assert not f and (copy==target or h) and registers==[1,1]
                assert copy==policy((h,)) and target==int(s+codes[nxt]>=8)
    print("6400 spectator interleavings")
if __name__=='__main__':main()
