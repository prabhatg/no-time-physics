"""Three-state gauge group on product orders. Exact integer transfer and positive-vector brackets."""
import numpy as np
from fractions import Fraction as F
from itertools import product
from flint import arb as A,ctx
ctx.prec=170
def show(*args):print(*(v.str(10) if isinstance(v,A) else v for v in args))
def rows(w):
    return np.array(list(product(range(3),repeat=w)),int)
def support(q):return np.count_nonzero(q%3,axis=1)
def gradient(q):return np.diff(q,axis=1,prepend=0,append=0)
def power(b,p):return np.array([int(b)**int(i) for i in p],dtype=object)
def intra(x,w,B):
    # Kronecker product of matrices with diagonal B and off-diagonal 1
    for j in range(w):
        t=x.reshape(3**j,3,-1)
        x=((B-1)*t+t.sum(axis=1,keepdims=True)).ravel()
    return x
def weights(q,Ai,B,J,mask=None):
    w=q.shape[1]
    d=power(Ai,w-support(q))*power(B,w+1-support(gradient(q)-J))
    if mask is not None:d[q[:,mask]!=0]=0
    return d
def rectangle(w,Ai,B,mask=None):
    q=rows(w)
    def run(p):
        s=np.full((1,w),p)
        d=weights(q,Ai,B,gradient(s),mask)
        end=power(B,w-support(q-s))
        x=d*end
        for j in range(6):
            yield x@end
            x=d*intra(x,w,B)
    return [F(i,j) for i,j in zip(run(1),run(0))]
def brute(w,h,Ai,B):
    E=w*(h+1)+h*(w+1)
    assert E<=7
    num=den=0
    for x in product(range(3),repeat=E):
        a=np.array(x[:w*(h+1)]).reshape(h+1,w)
        b=np.array(x[w*(h+1):]).reshape(h,w+1)
        flux=a[:-1]-a[1:]+b[:,1:]-b[:,:-1]
        f=np.prod([Ai+2 if i%3==0 else Ai-1 for i in flux.ravel()],dtype=object)
        g=np.prod([B+2 if i==0 else B-1 for i in x],dtype=object)
        den+=f*g
        num+=f*g*(2 if flux.sum()%3==0 else -1)
    return F(num,2*den)
def bounds(q,Ai,B,J):
    # y <- D M y with directed integer scaling. Collatz-Wielandt endpoints stay rigorous.
    w=q.shape[1];d=weights(q,Ai,B,J)
    v=d
    for step in range(64):
        y=d*intra(v,w,B)
        if step in [15,63]:
            r=[F(i,j) for i,j in zip(y,v)]
            lo,hi=min(r),max(r)
            if hi-lo<lo*F(1,10**18):break
        drop=max(0,int(max(y)).bit_length()-500)
        v=np.array([max(1,int(i)>>drop) for i in y],dtype=object)
    return (A(lo.numerator)/lo.denominator).union(A(hi.numerator)/hi.denominator)
if __name__=='__main__':
    for Ai,B in [(3,27),(3,3),(81,531441)]:
        grid={}
        for w in range(1,6):
            z=rectangle(w,Ai,B)
            for h,val in enumerate(z,1):
                grid[w,h]=val
                if w>=h:assert val==grid[h,w]
                if w*h<=2:assert val==brute(w,h,Ai,B)
                assert max(F(1,Ai**(w*h)),F(1,B**(2*(w+h))))<=val<1
                print('rectangle',Ai,B,w,h,val)
            q=rows(w);s=gradient(np.ones((1,w),int))
            I=np.zeros_like(s);one=I.copy();one[0,0]=1
            vac,mass,pair=[bounds(q,Ai,B,j) for j in [I,one,s]]
            m=(vac/mass).log();p=(vac/pair).log()
            e=w*(1+A(2)/B).log()
            assert abs(m-A(B).log())<e
            assert abs(p-A(min(Ai**w,B**2)).log())<e
            show('static Ainv Binv W M V V-2M bound',Ai,B,w,m,p,p-2*m,e)
        lost=rectangle(3,Ai,B,1)
        assert all(v<grid[3,i] for i,v in enumerate(lost,1))
        show('missing middle column 3x3, full, ratio',lost[2],grid[3,3],float(lost[2]/grid[3,3]))
        # Remove a single face from a one-cell strip in the bulk by transposing the grid
        q=rows(3);s=gradient(np.ones((1,3),int))
        show('one missing face 3x1 full damaged',grid[3,1],lost[0])
    for j in [1,2,3,4,6,8,12]:
        x=A(1)/10**j
        u=(-x*x).exp();v=(-x).exp()
        fail=(1-v)*((1-u)+3*(1-v))
        show('spacing and upper bounds unit open, square, energy',x,fail/x,4*(1-u)*(1-v)/(x*x),-(1-fail).log()/x)
        assert fail/x < 4*x
