from guard import sorter
from flint import arb as A,ctx
ctx.prec=180
def tick(x):return int((x*10**12).floor().unique_fmpz())
def ar(f):return A(f.numerator)/f.denominator
def timeout(N,p):
    q=1-p
    return q**N+N*p*q**(N-1)+N*(N-1)//2*p*p*q**(N-2)
def maj(f):return f*f*(3-2*f)
def law(j):
    v=[(8,1024),(32-j,32-j),(32+j,32+j)]
    t=[w*A(50-s)*A(50-s).sqrt() for s,w in v]
    den=sum(t)
    def components(eta):
        pa,pb=[sum(r*(eta if s==8 else A(1)/2)*ar(sorter(s)[i]) for r,(s,_) in zip(t,v))/den for i in [0,1]]
        return pa+pb,maj((pb if j==0 else pa)/(pa+pb))
    panel=[components(A(1)/2+A(k)/2048) for k in range(1025)]
    def risk(N,l,m):
        p=panel[l][0]
        z=timeout(N,p)
        return z+(1-z)*panel[m][1]
    def sup(N):
        a=max(tick(risk(N,k,k)) for k in range(1025))
        b=max(tick(risk(N,k,k+1))+1 for k in range(1024))
        return a,b
    for N in [318,873]:
        p=panel[0][0]
        h=risk(N,0,0)
        print('j N',j,N,'half timeout and error lower ticks',tick(timeout(N,p)),tick(h),
              'worst bracket',*sup(N))
    N=3
    while risk(N,0,0)>A(1)/40:N+=1
    assert risk(N-1,0,0)>A(1)/40
    lo,hi=sup(N)
    print('constant-half first passing',N,'uniform risk bracket',lo,hi)
    while hi>=25*10**9:
        assert lo>25*10**9
        N+=1
        lo,hi=sup(N)
    print("uniform first",N,"bracket",lo,hi,"previous lower",sup(N-1)[0])
    assert hi<25*10**9
    print('half per trial with perfect persistent outage correlation gives minimax lower 1/4')
for j in (0,7):law(j)
