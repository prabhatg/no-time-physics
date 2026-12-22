"""Exact decimal inputs and outward balls. Dimensionless H in units of y_b²."""
from flint import arb as T,acb as C,ctx
from data import raw,err
import itertools
ctx.prec=140
M=T('513974356.2636227')
w=(M.log()/T(10).log()-7)/2
def inputrow(t,i):
    return (T(str(t[i,0]))*(1-w)+T(str(t[i,1]))*w)*T(10)**[-6,-5,-4,-3,-2,0,0,-2,-3,0][i]
def inputs(k):
    return [inputrow(raw,i)+T(0,k)*inputrow(err,i) for i in range(10)]
def rect(k):
    _,d,s,_,b,_,x,y,z,f=inputs(k)
    return [((q.lower()/b.upper())**2,(q.upper()/b.lower())**2) for q in [d,s]]+[(v.lower(),v.upper()) for v in [x,y,z,f]]
def test(v,k,al=T(1)/4):
    d,s,x,y,z,f=v
    a,h,g=x.sin(),y.sin(),z.sin()
    A,B,D=x.cos(),y.cos(),z.cos()
    o=C(f.cos(),f.sin())
    V=[[A*D,a*D,g*o.conjugate()],[-a*B-A*h*g*o,A*B-a*h*g*o,h*D],
       [a*h-A*B*g*o,-A*h-a*B*g*o,B*D]]
    V=[[C(c) for c in r] for r in V]
    L=[d,s,T(1)]
    I=a*h*g*A*B*D**2*f.sin()*(s-d)*(1-s)*(1-d)
    i,j=(k+1)%3,(k+2)%3
    def G(m,n):
        return (s-d)*V[m][1]*V[n][1].conjugate()+(1-d)*V[m][2]*V[n][2].conjugate()
    W=[abs(c)**2 for c in V[k]]
    H=sum(q*r for q,r in zip(W,L))
    E=sum(W[m]*W[n]*(L[m]-L[n])**2*L[3-m-n] for m,n in itertools.combinations(range(3),2))
    p=2/(1+(1+4*al*(1-al)*d*s/E).sqrt())
    u=al*p*H/(1-al*p)
    A0=abs(u*G(i,j)+G(i,k)*G(k,j))
    if not (E>0 and A0>0 and H>0 and p>0 and p<1 and I>0):return None
    num=(1-al)*I**2*H
    den=(1-2*al)*E*(1-al*p)*A0**2
    if not den>0:return None
    return num/den
def certify(k,width,cut):
    todo=[(rect(width),0)]
    count=depth=0
    worst=T(0)
    while todo:
        box,dep=todo.pop()
        ratio=test([a.union(b) for a,b in box],k)
        if ratio is not None and ratio<cut:
            count+=1
            depth=max(depth,dep)
            worst=max(worst,ratio.upper())
            continue
        assert dep<48
        idx=[2,3,4,5,1,3,4,2,5,1,0][dep%11]
        a,b=box[idx]
        mid=(a+b)/2
        for x,y in [(a,mid),(mid,b)]:
            todo.append((box[:idx]+[(x,y)]+box[idx+1:],dep+1))
    print('isolated',k+1,'half-width',width,'cells',count,'depth',depth,'max upper %.9f'%float(worst),flush=True)
if __name__=='__main__':
    for k in [2,0,1]:
        certify(k,0,T(1))
        certify(k,5,T('.999'))
