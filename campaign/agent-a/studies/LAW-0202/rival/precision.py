from model import *
x=1-kappa(0,2)
y=1-kappa(1,2)
delta=A(1)/32
u=x*(delta*h).exp()
p=(u-x)/(y-x)
assert 0<p<1
print('mix',*ticks(p))
w=A(1)/50
E=A(5).sqrt()-delta
speed=(E**2-1).sqrt()/2
assert speed<A('.99')
print('true',*ticks(E),*ticks(speed))
def ratio(T):return (1-w)+w*(delta*T).exp()
for T in [1,4,16,64,128]:
 err=(ratio(T)/ratio(2*T)).log()/T/(A(5).sqrt()-1)
 assert (abs(err)<A('.01')) if T<=64 else abs(err)>A('.01')
 print('relative error',T,*ticks(err))
