"""A mixed 0111 direction beyond triangular families. Exact rational jets."""
from variation import Base,combine
from obstruction import *
import sys

def wt(u):
    i,j,_,x=u[:4]
    return phase(u[:4])+((x[0]+G[i][3][0]-G[j][3][0])%3,)
def weight_sum(x,y,i,j):return tuple((i*r+j*s)%3 for r,s in zip(x,y))

def jet(base,N):
    a,b,c=[base.A[j] for j in (16,21,24)]
    x,=set(map(wt,a))
    y,=set(map(wt,c))
    assert set(map(wt,b))=={y}
    blocked=set(map(wt,base.cols))
    print('weights',x,y)
    for k in range(2,8):
        allowed=[(i,k-i) for i in range(k+1) if weight_sum(x,y,i,k-i) in blocked]
        print('possible obstruction bidegrees',k,allowed)
        if k==5:assert not allowed
    A=[None,combine((a,b,c),(1,3,1))]
    closed(base.M,A[1])
    for n in range(2,N+1):
        rhs={}
        for i in range(1,n):add(rhs,mul(A[i],A[n-i]),-1)
        assert all(wt(u) in {weight_sum(x,y,i,n-i) for i in range(n+1)} for u in rhs)
        z=base.solve(rhs)
        print('order',n,'source',len(rhs),'verified primitive',len(z))
        assert all(wt(u) in {weight_sum(x,y,i,n-i) for i in range(n+1)} for u in z)
        A.append(z)
    return A

def charged(M,A):
    T,dec=compute(M,False)
    B=list(T[1]);C=list(T[2])
    # A primitive may be solved for any closed source of vanishing class.
    image=Span()
    for u in basis(False)[1]:image.push(M.transfer(u),{u:-1})
    def solve(w):
        left,q=image.reduce(M.retract(w),{})
        assert not left
        z=combine([M.transfer(u,True) for u in q],q.values())
        p=w
        for n in range(7):
            h=H(p)
            if not h:break
            add(z,h,sign(n))
            p=M.delta(h)
        test=M.delta(z);add(test,cech(z));assert test==w
        return z
    modes={i:[include(u)] for i,u in enumerate(B)}
    piv=Span()
    used={}
    lifts={k:[] for k in (0,2,1)}
    for n in range(1,len(A)):
        for j,col in list(modes.items()):
            # remove any leading terms along previous pivots with shifted inputs
            w={}
            for i in range(1,n+1):add(w,mul(A[i],col[n-i]))
            closed(M,w)
            left,r=dec[2].reduce(M.retract(w),{})
            assert not left and all(char(u)==char(B[j]) for u in r)
            rem,coef=piv.reduce(r,{})
            if rem:
                print('pivot',n,'sector',char(B[j]),'column',j,'reduced',[(C.index(u),v) for u,v in rem.items()])
                assert piv.push(r,{j:1}) is None
                used[j]=(col,w)
                lifts[char(B[j])].append(n)
                del modes[j]
                continue
            for k,c in coef.items():
                hist,rhs=used[k]
                for l,h in enumerate(hist):add(col[n-len(hist)+l],h,c)
                add(w,rhs,c)
            col.append(solve({u:-v for u,v in w.items()}))
        print('orders of nonzero charged pivots through',n,lifts)
    print('surviving columns checked',list(modes))
    for j,col in modes.items():
        for n in range(1,len(A)):
            w=cech(col[n]);add(w,M.delta(col[n]))
            for i in range(1,n+1):add(w,mul(A[i],col[n-i]))
            assert not w
    print('all surviving lifts rechecked')
if __name__=='__main__':
    base=Base('0111')
    A=jet(base,int(sys.argv[1]))
    charged(base.M,A)
