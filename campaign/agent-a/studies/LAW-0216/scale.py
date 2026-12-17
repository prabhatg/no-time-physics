from flint import arb as A,ctx
from math import factorial
ctx.prec=600
pi=A.pi()
k=(2*pi/3).sqrt()
z=A(1)/4
def F(x):
    q=x*4/k
    assert abs(q.log())<60 and q<100
    S=A(1)
    for j in range(1,203):
        y=A(j+1)/2
        c=y.gamma()/pi.sqrt()/4**j/factorial(j-1)/factorial(j)
        if j>200:
            S+=A(0,2*c*100**j*70*j)
            continue
        b=y.digamma()/2-A(j).digamma()-A(j+1).digamma()-A(4).log()
        t=z**(j+2)
        S+=q**j*c*2/((1-z*z)*(j+2))*((1-t)*(q.log()+b-A(1)/(j+2))-t*z.log())
    assert S>0 and S<1
    return S
def fmt(*a):return ' '.join(v.str(11) for v in a)
def loss(x):return 1-2*F(x)+F(2*x)
if __name__=='__main__':
 print('eps Q one two three normalized massless hops')
 for e in [A(1),A(1)/2,A(1)/4]:
  for Q in [A(1)/4,A(1),A(4),A(16)]:
     f=F(Q*e*e)
     print(fmt(e,Q,f,f*f,f**3))
 R=2*A(2).log()*A(7)/10/(k*pi.sqrt())
 print('loss slope',fmt(R),'density coefficient',fmt(16*R**2))
 for j in [1,0,-1,-2,-3,-4,-6,-10,-20]:
     x=A(10)**j
     L=loss(x)
     print('log10 x, loss, ratio to linear ceiling',j,fmt(L,L/(R*x)))
     assert 0<L<R*x
 for delta in ['.1','.01','.001']:
     l=A(0);r=A(1)
     for i in range(86):
         m=(l+r)/2
         if loss(m)>A(delta):r=m
         else:l=m
     assert loss(l)<A(delta)<loss(r)
     x=l.union(r)
     print('asymptotic allowed deficit, x threshold, n/Q^2',delta,fmt(x,16/x**2))
