"""Enumeration with exact counts, no random samples."""
from collections import Counter
from itertools import combinations,product
from causal import U,flag,label,bits
from fractions import Fraction as F

def sign(u,r):
    return tuple(x^r[(i+1)%3]^r[(i+2)%3] for i,x in enumerate(u))
def outcomes(r,u):
    return flag(*sign(u,r))
def record(r,u,a):
    return tuple(zip(r,u,a))
def law(ideal):
    d=Counter()
    for r,u in product(U,repeat=2):
        for w in U:
            d[record(r,u,outcomes(r,u) if ideal else flag(*w))]+=1
    return d
def marginal(d,S):
    m=Counter()
    for k,v in d.items(): m[tuple(k[i] for i in S)]+=v
    return m
if __name__=='__main__':
    D,Q=law(True),law(False)
    for n in [1,2,3]:
        for S in combinations(range(3),n):
            p,q=marginal(D,S),marginal(Q,S)
            tv=F(sum((p-q).values()),sum(p.values()))
            print('sites',S,'TV',tv,'atoms',len(p),len(q))
            assert tv==(F(3,4) if n==3 else 0)
    for d in D,Q:
        print('joint wins',F(sum(v for k,v in d.items() if outcomes(*list(zip(*k))[:2])==tuple(zip(*k))[-1]),sum(d.values())))
    # Given r, any local rule from (r_i,flag_i) to the outgoing bit reduces
    # to a unary Boolean map. The reference translations permute these maps.
    for r in U:
        counts=Counter()
        for maps in product(list(product(bits,repeat=2)),repeat=3):
            n=sum(all(maps[i][a]==u[i] for i,a in enumerate(outcomes(r,u))) for u in U)
            counts[n]+=1
        assert counts=={1:64}
    print('8 reference sectors x 64 deterministic maps: unique fixed point')
    valid=[]
    for f in product(bits,repeat=4):
        if all(sum(f[2*u[i-2]+u[i-1]] for i in range(3))==int(len(set(u))>1) for u in U):
            valid.append(f)
    print('boundary truth tables',valid)
    assert len(valid)==2
    # Effective setting u. A first guesses 0. If x=0, B announces 0,
    # then C knows y. Otherwise C announces 0, then B knows z.
    print('XYZ flag adaptive')
    for u in U:
        x,y,z=u
        print(''.join(map(str,u)),label(u),label((x,y,z)) if not flag(*u)[0] else 0)
    # Correlated join or product: loop trace for both feedback polarities.
    # For accessible references, choose logical ports directly.
    # For private ones, set raw z=r_C, x=a2 XOR r_A XOR s, y2=b1 XOR r_B2,
    # with the two unused settings fixed. Sum open kernel on feedback graph.
    for private in (False,True):
        for s in bits:
            for v,w in [(F(1),F(1)),(F(1,2),F(2,3)),(F(0),F(1))]:
                mass=0
                for r,t in product(U,repeat=2):
                    for b,a in product(bits,repeat=2):
                        if private:
                            b0=outcomes(r,(a^r[0]^s,0,r[2]))[1]
                            a0=outcomes(t,(0,b^t[1],t[2]))[0]
                        else:
                            b0=flag(a^s,0,0)[1]
                            a0=flag(0,b,1)[0]
                        mass+=(v*int(b==b0)+(1-v)*F(1 if b else 3,4))*(w*int(a==a0)+(1-w)*F(1 if a else 3,4))
                mass/=64
                print('product private',private,'flip',s,'visibilities',v,w,'mass',mass)
                assert mass==1+(-1)**s*v*w*(F(1,4) if private else -1)
