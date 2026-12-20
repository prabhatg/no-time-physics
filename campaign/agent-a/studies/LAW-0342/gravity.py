"""Prescribed-order chain probabilities by convolution in a Rosen plane wave."""
from mpmath import mp
mp.dps=75
def S(k,x):
    if k==0:return x
    r=mp.sqrt(abs(k))
    return (mp.sin if k>0 else mp.sinh)(r*x)/r

def evaluate(k,l,N):
    def mul(a,b):
        out=[mp.mpf(0)]*(N+1)
        for i,p in enumerate(a):
            if p:
                for j in range(N+1-i):
                    if b[j]:out[i+j]+=p*b[j]
        return out
    def square(m):return [(-m)**i/mp.factorial(2*i+1) for i in range(N+1)]
    w=mul(square(k),square(l))
    # D(x)=x sqrt( S_1(x) S_2(x)/x² )
    d=[mp.mpf(1)]
    for i in range(1,N+1):
        d.append((w[i]-mp.fsum(d[j]*d[i-j] for j in range(1,i)))/2)
    D=mp.fsum(d)
    e=[mp.factorial(2*i+1)*p for i,p in enumerate(d)]
    values={}
    s=e
    # s corresponds to D^{*n} in the Laplace basis.
    for n in (1,2,4,8,16,32,64,128):
        t=mul(e,s)
        values[n]=mp.fsum(p/mp.factorial(2*n+2*i+1) for i,p in enumerate(t))
        if n<128:s=mul(s,s)
    I=values[1]/D
    r=D/mp.sqrt(6*I)
    c={n:p*mp.factorial(2*n+1)/(D*(6*I)**n) for n,p in values.items()}
    vals=[]
    for n in [1,2,4,8,16,32,64]:
        def order_ratio(x,y):
            return x**(2-1/mp.mpf(2*n))/y
        C=order_ratio(c[n],c[2*n])
        # Number of ordered subsets = (m)_(2n). p is per specified tuple.
        pt=c[2*n]*12**(2*n)/(mp.factorial(4*n+1)*mp.factorial(4*n))
        vals.append([c[n],C,r*C,-mp.log10(pt),mp.log10(1/pt)/(2*n)])
    return D,I,r,vals

def fmt(xs):
    return ' '.join(mp.nstr(z,13) for z in xs)

for k,l in [(0,0),(1,1),(-1,-1),(1,-1),(4,-4),(7,-7)]:
    def direct(x):return mp.sqrt(S(k,x)*S(l,x))
    check=mp.quad(lambda x:direct(x)*direct(1-x),[0,.5,1])/direct(1)
    a,b,t,first=evaluate(k,l,120)
    D,I,r,vals=evaluate(k,l,180)
    delta=max(abs(I-check),abs(D-direct(1)),abs(a-D),abs(b-I),abs(t-r),
              *(abs(u[2]-v[2]) for u,v in zip(first,vals)))
    print('K',k,l,'D I raw max_pair_gap',fmt([D,I,r,delta]))
    assert delta<mp.mpf('1e-9')
    for n,x in zip([1,2,4,8,16,32,64],vals):
        print(n,'c_n correction corrected -log10_p2n log10_minimum_m',fmt(x),
              'pass' if abs(x[2]-1)<mp.mpf('.05') else 'miss')
