from flint import arb as A,ctx
from sorter import sorter
ctx.prec=180
def out(label,*v):print(label,*[x.str(10) for x in v])
def conv(f):return A(f.numerator)/f.denominator
def line(j):
    w=[(8,1024),(32-j,32-j),(32+j,32+j)]
    t=[n*A(50-s)**A('1.5') for s,n in w]
    p=[sum(x*conv(sorter(s)[k])/2 for (s,n),x in zip(w,t))/sum(t) for k in (0,1)]
    return t[0]/sum(t),*p,1-sum(p)
t,a,b,c=line(0)
s,d,e,f=line(7)
for n in [866,867]:
 for name,r,u,v in [('target',c,a,b),('split',f,e,d)]:
    timeout=r**n+n*(1-r)*r**(n-1)+n*(n-1)//2*(1-r)**2*r**(n-2)
    z=v/(u+v)
    err=timeout+(1-timeout)*z*z*(3-2*z)
    out(name+' '+str(n)+' timeout and risk',timeout,err)
    if n==867:assert err<1/A(40)
    elif name=='split':assert err>1/A(40)
def exposures(name,p,q):
    h=p+q
    assert 0<h<1
    # Same stopping tree on both controls; coarse positive pointer or hidden line.
    g=[A(1)]*4
    for n in range(867):g=[A(1)]+[q*g[i]+p*g[i-1] for i in [1,2,3]]
    assert h**867<g[-1]<1
    out(name+' h, fixed decrement, fixed contrast, stopped contrast, stopped decrement',h,-h.log(),h**867,g[-1],-g[-1].log())
    return h
over=(s*t).sqrt()
p=sum(map(conv,sorter(8)))/2
full=exposures('line',over*p,over*(1-p))
coarse=exposures('pointer',(a*d).sqrt()+(b*e).sqrt(),(c*f).sqrt())
assert full<coarse
# Prior enclosures rounded outward
pi=A.pi();alpha=1/A('137.036')
kp=1+alpha*(pi**2/4-5)/pi
ko=1+alpha*A('-10.28661480862826224','1e-17')/pi
def best(name,k,l):
    q=(k*l).sqrt()
    v=4*q/(k.sqrt()+l.sqrt())**2
    n=129511
    assert 0<v<1
    out(name+' common factor, log cost/pair, contrast, equivalent rate/us',q,-v.log(),v**n,-v.log()/(1/A('7990.9')+1/A('7.0401')))
    return v
pair=best('matched',kp,ko)
best('central',A('7990.9')/A('8032.502671256'),A('7.0401')/A('7.211166838339'))
for n,k in [('4.8','1.71'),('8.1','2.39')]:
    n=A(n);k=A(k)
    for d in ['.02','.05']:
        x=(k*2*pi*A(d))**2/2
        out('Na d/lambda='+d+' n, decrement/photon, contrast',n,x/n,(-x).exp())
    for name,h in [('line',full),('pointer',coarse),('matched lifetime pair',pair)]:
        d=(-2*n*h.log()).sqrt()/(2*pi*k)
        assert d<A('.3')
        out(name+' equivalent spacing d/lambda',d)
