from quench import *
E,P,_=spectrum(A('.5'))
w=42*E
u=1-3*P/E
target=A('.94')
allow=w-target
def h(s):return (s*(1+s/380)).tanh()
def potential(s):return (1-(R+s/200)**4)**2
N=800
dur=A(0)
dt=A(10)/N
loss=[]
haz=A(0)
for j in range(N):
    l,r=dt*j,dt*(j+1)
    z=h(l)
    a=z**2
    b=h(r)**2
    fast=1-potential(r)-w*z+allow
    slow=1-potential(l)-w*(1-(1-b)*u).sqrt()
    assert slow>0 and fast>0
    dur+=dt*((1-V)/slow).sqrt()
    loss.append((haz,(b-a)*u**A('1.5')/(2*(1-(1-b)*u).sqrt())))
    haz+=dt*((1-V)/fast).sqrt()*a
def cost(d):return sum((1-(-d*H0).exp())*B for H0,B in loss)
show('allowed duration',allow/w,dur)
def total(d1,d2):return cost(d1)+h(A(10))*(-d2*dur).exp()
for d in map(A,['.05','.06','.07','.08','.09','.1','.15','.20']):
    show('d loss upperRadiation',d,total(d,d),w*(1-total(d,d)))
vals=[total(A(i)/1000,A(i+1)/1000) for i in range(200)]+[cost(A('.2'))]
show('max envelope',w*(1-min(vals,key=float)))
assert all(w*(1-x)<target for x in vals)
show('coupling at d=.09 for width c^2 K/(8pi)',(8*pi*A('.09')/(A('.5')*L*T)).sqrt())
# No-decay turn. x=r/f. V=(1-x^4)^2.
x=A('1.02')
speed=(2*(1-w-(1-x**4)**2)).sqrt()
slope=8*x**3*(x**4-1)
assert 1-w*h(A(10))-(1-A('1.05')**4)**2<0
return_max=2*(dur*T+f/G**2*((x-1)/speed+(A('.06')/slope).sqrt()))
show('no decay turn return max Ht',return_max,H*return_max)
