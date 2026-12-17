"""Past cone Laplace benchmark. Constants and finite-series rounding via Arb."""
from math import factorial
from flint import arb as A, ctx
ctx.prec=224
pi=A.pi()
c=pi/24
def poly(s):
    return (1-2*s)*(1-s)*(1-2*s/3)
def derivative(s):
    return -2*(1-s)*(1-2*s/3)-(1-2*s)*(1-2*s/3)-(1-2*s)*(1-s)*2/3
def measure(h):
    T=[A(0) for _ in range(5)]
    X=[A(0) for _ in range(3)]
    for k in range(46):
        s=1+A(k)/2
        amp=4/A(6).sqrt()/h**2*2*pi*(h/2)**(2*k)*s.gamma()/(4*c**s*factorial(k)*factorial(k+1))
        # B(p) contributes p^2k (a + b log p), p=Laplace frequency, evaluated at p=1
        a=amp*(poly(s)*((h/2).log()-(A(k+1).digamma()+A(k+2).digamma())/2+(s.digamma()-c.log())/4)+derivative(s)/4)
        b=amp*poly(s)
        def add(arr,n,a,b):
            for i in range(len(arr)):
                arr[i]+=(-1)**i*a
                a,b=(n-i)*a+b,(n-i)*b
        add(T,2*k,a,b)
        add(X,2*k-2,-2*k*a-b,-2*k*b)
    err=A("0 +/- 1e-45")
    T=[v+err for v in T]
    X=[v+err for v in X]
    return -T[2]*X[0]/4,-X[0]**2/4,-(5*T[4]*X[0]+5*T[2]*X[2]+8*T[3]*X[1])/72
print('j   E                     B                    E=t')
for j in range(1,13):
    v=measure(A(1)/2**j)
    print(j,*[x.str(15) for x in v])
assert all(abs(x-y)<A('0.01') for x,y in zip(v,[1,-1,0]))
