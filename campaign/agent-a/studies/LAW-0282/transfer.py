from chain import M,w,p,q,A,ctx,s,product
from functools import cache
ctx.prec=244
def fmt(t):return '%.10g'%float(t)
def aa(r):return A(int(r.p))/int(r.q)
_,a,b,c=M.charpoly().all_coeffs()
assert all(t>0 for t in s.Poly(a*b-8*c,p,q).coeffs())
print('AB-8C',s.expand(a*b-8*c))
# Independent matching DP. Each of four colors is absent or picks one ray.
@cache
def partition(n,mask):
    if n==0:return 1
    result=0
    for choices in product(*[range(1 if mask>>i&1 else 5) for i in range(4)]):
        k=tuple(sorted((choices.count(i) for i in range(1,5)),reverse=True))
        if k in w:
            out=sum(1<<i for i in range(4) if choices[i]==4)
            result+=w[k]*partition(n-1,out)
    return s.expand(result)
for i in range(1,5):
    assert s.expand(partition(i,0)-sum((M**i)[0,:]))==0
print('open transfer verified against four distinguishable colors n=1..4')
def run(l,k):
    m=M.subs({p:l*l,q:k*k})
    _,at,bt,ct=m.charpoly().all_coeffs()
    H,B,C=-aa(at),-aa(bt),aa(ct)
    def val(t):return ((t-H)*t-B)*t+C
    def iso(start,end):
        lo,hi=A(start),A(end)
        sign=val(lo)
        assert sign*val(hi)<0
        for _ in range(177):
            mid=(lo+hi)/2
            v=sign*val(mid)
            if v>0:lo=mid
            else:assert v<0;hi=mid
        return lo.union(hi)
    top=H+B+C+2
    minus,small,r=iso(-top,0),iso(0,H),iso(H,top)
    assert 8*small<r and 8*(r+minus)>7*H
    xi=-1/(-minus/r).log()
    occ=A(8)*l*l/25*aa(m[1,0])/(3*r**2-2*H*r-B)
    print('L K, ratios, xi, occupation',l,k,*map(fmt,[minus/r,small/r,xi,occ]))
    if k==1 and l>=10:
        # Open boundaries. The c_r contribution is projected out.
        Z1,Z2=[aa(sum((m**n)[0,:])) for n in (1,2)]
        def amplitude(i,j,h):return (Z2-(j+h)*Z1+j*h)/((i-j)*(i-h))
        cr=amplitude(r,minus,small)
        cm=amplitude(minus,small,r)
        cs=amplitude(small,r,minus)
        def residual(n):
            v=[A(1)]*3
            # exact length via binary tensor blocking on occupation states
            block=[[aa(t)/r for t in row] for row in m.tolist()]
            while n:
                if n&1:v=[sum(x*y for x,y in zip(row,v)) for row in block]
                block=[[sum(x*y for x,y in zip(row,col)) for col in zip(*block)] for row in block]
                n//=2
            return v[0]-cr
        for n in (4,8,16,32,64,128,256,512,1024,2048,4096,8192):
            u=residual(n)
            assert u.overlaps(cm*(minus/r)**n+cs*(small/r)**n)
            print('N, residual',n,fmt(u) if abs(u)>A('1e-32') else '<1e-31')
        for n in (4,8,16,64,256,1024):
            if n>max(8,4*float(xi)):continue
            fit=n/abs(residual(n)/residual(2*n)).log()
            print('N:2N fit, abs discrepancy',n,fmt(fit),fmt(abs(fit-xi)) if abs(fit-xi)>A('1e-28') else '<1e-27')
            assert abs(fit-xi)<A('0.00001')
for l in (0,1,10,100,1000):
    print('L only',l,fmt((1+(1+A(32)*l*l/25).sqrt())/2))
    for k in (1,10,100,1000):run(l,k)
