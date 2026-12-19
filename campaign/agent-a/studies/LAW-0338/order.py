"""Finite retarded, symmetric and oscillatory response. No absolute normalization across sizes."""
from math import prod,log,pi,sqrt,factorial,fsum
from cmath import exp,phase
from itertools import permutations
from collections import Counter
from fractions import Fraction as Q
from flint import fmpz_mat
import numpy as np
from junction import bits,ratio
pairs=[('025413','134052'),('410352','315024'),('50476213','46072513'),('56104732','52607413')]
def exact(p,eps=Q(1,2),mu=Q(1,16),check=False):
    n=len(p);D=1<<max(4,n)
    A=[[0]*n for _ in p];diag=-D//2-int(D*mu)
    H=[0]*n
    for i,x in enumerate(p):
        A[i][i]=diag;seen=0
        for j in range(i+1,n):
            if x<p[j]:
                k=(seen&((1<<p[j])-1)).bit_count()
                seen|=1<<p[j];H[k]+=1
                a=(D>>(k+2))*(1-2*k+k*(k-1)//2) if eps!=1 else (D//2)*[1,-2,1,0][min(3,k)]
                A[i][j]=A[j][i]=a
    M=fmpz_mat(A)
    c=[int(v) for v in M.charpoly().coeffs()]
    det=(-1)**n*c[0]
    def changes(row):
        t=[v>0 for v in row if v]
        return sum(x!=y for x,y in zip(t,t[1:]))
    pos=changes(c);neg=changes([(-1)**i*v for i,v in enumerate(c)])
    null=next(i for i,v in enumerate(c) if v)
    assert pos+neg+null==n
    if check:
        assert det==M.det()
        e=np.linalg.eigvalsh(np.array(A,dtype=float)/D)
        assert (pos,neg,null)==(sum(e>1e-9),sum(e< -1e-9),sum(abs(e)<=1e-9))
        # Verify action from the entire interval histogram, removing the mass term
        w=[sum([Q(1),-2*k*eps/(1-eps),Q(k*(k-1),2)*(eps/(1-eps))**2])*(1-eps)**k if eps!=1 else [1,-2,1,0][min(k,3)] for k in range(n)]
        assert Q(sum(map(sum,A)),D)+mu*n==-Q(n,2)+eps*sum(x*y for x,y in zip(H,w))
    return det,D**n,pos-neg,null
def signature(t):return t[2]
def testpairs():
    from scipy.special import i0e,i1e
    for x,y in pairs:
        def props(p):
            v=list(map(int,p));A=np.triu(np.less.outer(v,v),1).astype(int)
            H=A@A;U=A*(H==0);G=U+U.T
            T=int(fmpz_mat((np.diag(G.sum(0))-G)[1:,1:].tolist()).det())
            return sorted(H[A>0]),sorted(zip(U.sum(0),U.sum(1))),T,int(U.sum())-len(p)+1
        hx,dx,tx,bx=props(x);hy,dy,ty,by=props(y)
        assert hx==hy and bx==by and tx*ty>0
        print('pair',x,y,'degree match',dx==dy,'T ratio',Q(ty,tx),'b',bx,'U1 SU2','%.8g %.8g'%(i0e(1)**bx,(2*i1e(1))**bx))
        for eps in (Q(1,2),Q(1)):
            for mu in (Q(0),Q(1,16),Q(1,4)):
                a,b=(exact(list(map(int,p)),eps,mu,True) for p in [x,y])
                print('eps mu detA detB sigA sigB',eps,mu,Q(*a[:2]),Q(*b[:2]),a[2],b[2],end=' ')
                if a[3]+b[3]:print('singular');continue
                v=abs(Q(b[0],a[0]))
                print('two',v,'%.10g'%float(v),'phase1/pi',Q(a[2]-b[2],4),'visibility1 %.9g'%(2*sqrt(float(v))/(1+float(v))))
    for L in [0,1,2,4,8]:
        A=[]
        for b in bits:
            n=8+6*L
            u=np.arange(n)
            for j in range(3):
                if b[j]:
                    l=1+j*(2*L+2)+L
                    u[l:l+2]=u[l:l+2][::-1]
            p=[0]+list(u[1:-1].reshape(3,-1)[::-1].ravel())+[n-1]
            v=exact(np.argsort(p).tolist(),check=True)
            A.append(v)
        if any(k[3] for k in A):print('junction singular',L);continue
        print('junction L',L,'real logR phase2/pi', '%.10g'%log(float(ratio([Q(abs(k[0]),k[1]) for k in A]))),sum(y[2]*(-1)**(3-sum(b)) for y,b in zip(A,bits))//2)
def all_orders(n):
    # Use inversion and simultaneous rank reversal orbits to count every permutation once.
    hist=Counter()
    for p in permutations(range(n)):
        q=tuple(n-1-i for i in reversed(p))
        if q<p:continue
        r=tuple(p.index(i) for i in range(n))
        t=tuple(n-1-i for i in reversed(r))
        if min(r,t)<p:continue
        det,D,sg,z=exact(p,check=n<=5)
        hist[det,sg,z]+=len({p,q,r,t})
    assert sum(hist.values())==factorial(n)
    with open('order_hist.dat','a') as f:
        for (det,sg,z),h in sorted(hist.items()):print(n,det,sg,z,h,file=f)
    zero=sum(h for (d,sg,z),h in hist.items() if z)
    print('n count classes singular minabs',n,factorial(n),len(hist),zero,Q(min(abs(d) for d,sg,z in hist if d),D))
    for S in (1,2):
        weights=[h*abs(d/D)**(-S/2) for (d,sg,z),h in hist.items() if d]
        a=[(1,1j,-1,-1j)[(S*sg//2)%4] if S*sg%2==0 else exp(1j*pi*S*sg/4) for d,sg,z in hist if d]
        W=fsum(weights);mean=complex(fsum(w*u.real for w,u in zip(weights,a)),fsum(w*u.imag for w,u in zip(weights,a)))/W
        print('regular-only' if zero else 'all','S',S,'absweight phase_average_re_im coherence','%.10g %.10g %.10g %.10g'%(W,mean.real,mean.imag,abs(mean)))
if __name__=='__main__':
    testpairs()
    open('order_hist.dat','w').close()
    for n in range(1,10):all_orders(n)
