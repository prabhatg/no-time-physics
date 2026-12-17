"""Exact continuous speed bounds and Arb sign brackets. No optimizer required."""
from flint import arb as A,ctx
import sympy as S
from math import comb
from itertools import combinations_with_replacement
ctx.prec=160
u=S.symbols('u')
R=S.Rational
pa=R(3141592653589,10**12)
assert A(int(pa.p))/int(pa.q)<A.pi()
def arb(x):return A(int(x.p))/int(x.q)
def positive(p):
    # Write p(2y−1) in Bernstein basis on [0,1]. Subdivide at 1/2.
    poly=S.Poly(p.subs(u,2*u-1),u)
    n=poly.degree()
    coeff=[sum(poly.nth(j)*R(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]
    def divide(b,depth):
        if min(b)>0:return 1
        assert depth<30 and b[0]>0 and b[-1]>0
        l=[b[0]]; r=[b[-1]]
        while len(b)>1:
            b=[(x+y)/2 for x,y in zip(b,b[1:])]
            l.append(b[0]);r.append(b[-1])
        return divide(l,depth+1)+divide(r[::-1],depth+1)
    return divide(coeff,0)
def charged(c,top,monotone):
    f=S.expand(sum(v*(1-S.chebyshevt(k,u)) for k,v in enumerate(c,1)))
    assert f.subs(u,1)==0 and f.diff(u).subs(u,1)==-2
    x=positive(-f.diff(u) if monotone else S.div(f,1-u)[0])
    y=positive(4*top*top*(pa**2/192+f)-(1-u*u)*f.diff(u)**2)
    return x,y
def coeff(line):
    c=list(map(R,line.split()))
    c[0]=2-sum(v*k*k for k,v in enumerate(c[1:],2))
    return c
def move(c,q):
    d=c.copy()
    d[0]-=4*q; d[1]+=q
    return d
def soft(c,W=16):
    n=2*W
    a=2*A.pi()/W
    jets=[]
    for i in range(n+1):
        t=A.pi()*i/n
        f=d=A(0)
        for k,v in enumerate(c,1):
            s,h=(k*t).sin_cos()
            f+=v*(1-h)
            d+=v*k*s
        jets.append((f/a**2,(d*d)/a**2,2 if 0<i<n else 1))
    K=H=U=A(0)
    for i,j,k in combinations_with_replacement(range(n+1),3):
        f,r,w=jets[i];g,s,v=jets[j];h,t,l=jets[k]
        X=1+f+g+h
        p=w*v*l*(1 if i==k else 3 if i==j or j==k else 6)/X.sqrt()
        U+=p
        p/=48*X*X
        K+=p*(r+s+t)
        H+=p*5*(r*s+s*t+t*r)/(4*X)
    return K,H,U,jets,a
def tick(x):
    k=round(float(x)*10**7)
    assert abs(10**7*x-k)<2
    return k
def runs():
    for i,top,limit in [(0,'1.03261','1.03259'),(1,'1.01965','1.01962'),(4,'1.00979','1.00977'),(5,'.98210','.98207'),(8,'.99412','.99409')]:
        c=coeff(open('refine.log').readlines()[2*i+1])
        assert len(c)==2*(i//2)+8
        signs=[]
        print('K',len(c),'start',i%2+1,'bound',limit,top)
        for q in [R(-1,10**10),R(1,10**10)]:
            b=move(c,q)
            leaves=charged(b,R(top),i%2==0)
            K,H,*_=soft(list(map(arb,b)))
            assert K>0 and (K>H or K<H)
            signs.append(K>H)
            print('leaves',*leaves,'sign(K-H)',int(K>H)*2-1)
        assert signs[0]!=signs[1]
        # At a single angle certify a lower witness throughout the bracket.
        d=[arb(x).union(arb(y)) for x,y in zip(move(c,R(-1,10**10)),move(c,R(1,10**10)))]
        K,H,U,jets,a=soft(d)
        best=0
        for j in range(1025):
            f=g=A(0)
            for k,b in enumerate(d,1):
                s,t=(A.pi()*j*k/1024).sin_cos()
                f+=b*(1-t)
                g+=k*b*s
            if g*g>4*A(limit)**2*(a*a/3+f):best=j;break
        assert best>0
        print('diagonal index /1024',best,'phase',*(tick(jets[p][0].sqrt()*4/p) for p in [1,4,8]))
        K,H,*_=soft(d,32)
        print('W32 soft',tick((H/K).sqrt()))
    K,H,U,jets,a=soft([A(2)])
    b=(K-H)/(a**2*U)
    assert b>0
    print('elementary beta',tick(b),'uncorrected',tick((H/K).sqrt()))
    K,H,U,jets,a=soft([A(2)],32)
    print('elementary W32',tick(((H+b*a*a*U)/K).sqrt()))
if __name__=='__main__':runs()
