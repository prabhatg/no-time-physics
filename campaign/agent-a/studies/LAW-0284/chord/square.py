"""Two-replica Cauchy--Binet contraction with Haar spectator links and coherent square."""
from itertools import product
from functools import cache
from collections import Counter
from fractions import Fraction as F
def choices(u,v,n): # row, col, number coherent uses (0 means ordinary)
    rows=[2*u,2*u+1];cols=[2*v,2*v+1]
    A,B=[1<<i for i in rows]
    C,D=[1<<j for j in cols]
    U,V=A+B,C+D
    if n==0:
        yield U,V,0,0,2
        yield 0,0,U,V,2
        for i,j in product([A,B],[C,D]):
            yield i,j,i,j,1
    else:
        for i,j in ((A,C),(B,D)):
            q,r=(0,0) if n==1 else (U,V)
            yield i,j,q,r,1
            yield q,r,i,j,1
def parity(x,a):
    y=0
    while a:
        y+=(x>>(a & -a).bit_length()).bit_count()
        a=a&(a-1)
    return y
fixed=[(0,0),(0,1),(1,0),(1,1)]
@cache
def minors(marks=(),edges=(),flow=False,neutral=False):
    blocks=[(u,v,1+2*((u,v) in marks)) for u,v in fixed]
    blocks+=[(u,v,0) for u,v in edges]
    states={(0,0,0,0):1}
    for j,block in enumerate(blocks):
        row=col=0
        for a,b,_ in blocks[j+1:]:
            row|=3<<(2*a);col|=3<<(2*b)
        nxt=Counter()
        for a,b,c,d,weight in choices(*block):
            if flow and j<4 and bool(a)!=(j in (0,3)):continue
            if neutral and j>=4 and not (a and c):continue
            for (x,y,z,w),v in states.items():
                if (x&a)|(y&b)|(z&c)|(w&d):continue
                if ((x^a^z^c)&~row)|((y^b^w^d)&~col):continue
                sign=(parity(x,a)+parity(y,b)+parity(z,c)+parity(w,d))%2
                # retain completed vertex occupancy in masks to determine ordering signs
                nxt[(x|a,y|b,z|c,w|d)]+=(-1 if sign else 1)*weight*v
        states={k:v for k,v in nxt.items() if v}
    return F(sum(states.values()),1<<len(edges))
def path(u,v,n,id=2):
    # corners 0,1 are centers, 2,3 old
    assert (u//2+v//2+n)%2==0
    verts=[u%2]+list(range(id,id+n-1))+[v%2]
    return [tuple(verts[i:i+2][::(-1)**(u//2+i)]) for i in range(n)]
def tests():
    for L in [1,3,5]:
        for pair,expected in [([], -4),([(0,1)],2),([(0,2)],-6),([(0,1),(2,3)],3),([(0,2),(1,3)],-9),([(0,3),(1,2)],-9)]:
            edges=sum((path(a,b,L+(a//2==b//2),id=2+7*j) for j,(a,b) in enumerate(pair)),[])
            val=minors((),tuple(edges))
            print('odd length',L,'even length',L+1,pair,val)
            assert val==expected
    for L in range(1,6):
        # open from corner C to a fresh center or old site
        ends=list(range(2,2+L))
        verts=[0]+ends
        edges=tuple(tuple(verts[i:i+2][::(-1)**i]) for i in range(L))
        assert minors((),edges)==-4
    print('one-corner tails, lengths 1..5 verified')
    assert minors((),((0,2),(1,3)))==-4
    for h in (0,1,2):
        results=[]
        for flow,neutral in [(False,False),(True,False),(True,True)]:
            e=[(0,2),(0,3),(1,2 if h>=1 else 4),(1,3 if h>=2 else 5)]
            s=0
            for bits in product([0,1],repeat=4):
                a=tuple(edge for edge,k in zip(e,bits) if k==0)
                b=tuple(edge for edge,k in zip(e,bits) if k==1)
                s+=minors((),a,flow,neutral)*minors((),tuple((x+6,y) for x,y in b),False,neutral)/(-4)
            if flow:s*=2
            results.append(s*2)
        print('spectator overlap',h,'zero angles, oriented, pure mode (times 5625)',*results)
        assert results==[[-288,-288,-288],[-176,-208,-208],[-136,-168,-152]][h]
    for marks,extra in [(((0,0),),()),(((0,0),),((1,1),)),(((0,0),(1,1)),())]:
        val=minors(marks,extra)
        ordinary=minors((),marks+extra)
        print('cubic',marks,extra,val,ordinary)
        assert val*12**len(marks)==ordinary*8**len(marks)
def rotations():
    import numpy as np
    I=np.eye(2,dtype=complex)
    H=np.array([I,np.array([[0,1j],[1j,0]]),np.array([[0,1],[-1,0]]),np.diag([1j,-1j])])
    # spherical cubature for all polynomials up to degree four
    points=np.vstack([np.eye(4),-np.eye(4),np.array(list(product([-0.5,0.5],repeat=4)))])
    check=np.einsum('vi,vj,vk,vl->ijkl',points,points,points,points)
    for a,b,c,d in product(range(4),repeat=4):
        assert check[a,b,c,d]==(a==b and c==d)+(a==c and b==d)+(a==d and b==c)
    assert np.array_equal(points.T@points,6*np.eye(4))
    # x,y independent. Both chiral orderings are included.
    for B in (H,H.conj().transpose(0,2,1)):
        q=points@B.reshape(4,-1)
        q=q.reshape(-1,2,2)
        P=q[:,None]@q.conj().transpose(0,2,1)[None,:]
        R=P@(P-(points@points.T)[:,:,None,None]*I)
        assert np.array_equal(R.sum(axis=(0,1)),-432*I)
        # chiral Haar transport moments. Two linear factors, or one cubic
        # reduced to one linear factor times determinant unity.
        K=np.concatenate([B,-B]).reshape(8,4)
        for U,V in [(K,K),(K,K.conj()),(K.conj(),K),(K.conj(),K.conj())]:
            assert np.array_equal(U.T@(2*K@K.conj().T)@V,8*(U.T@V))
    print('24-direction quartic spherical moments, both chiral averages, Haar coherence verified')
def logic():
    import z3 as z
    def check(name,ans,*rules):
        s=z.Solver()
        s.add(*rules)
        assert s.check()==ans
        print(name,ans)
    # per chiral lift, each ordinary spectator contributes two generator uses
    U,V,b=z.Ints('U V b')
    check('old parity disagreement',z.unsat,U>=0,U<=1,V>=0,V<=1,b>=0,U+V+2*b==4,U!=V)
    check('coincident inactive pair',z.sat,U==1,V==2,(U%2)==1,(V%2)==0,U+V==3)
    check('two marks at one mixed center',z.unsat,b>=2,6+2*b<=8)
    check('one same-side path changes sign',z.sat,U==2,V==-4,U*V<0)
if __name__=='__main__':
    tests();rotations();logic()
