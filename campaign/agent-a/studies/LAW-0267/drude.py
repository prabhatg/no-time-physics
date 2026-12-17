"""Positive spectral response with a fixed contact. Dimensionless time m_sigma t."""
from flint import arb as A,ctx
ctx.prec=150
def show(label,*xs):print(label,*[v.str(10) for v in xs])
u=A('.99')
ini=(1-(1-u**4)**2).sqrt()/4
a=(100-A(6000).sqrt())/2;b=100-a
T=A('.3')
K=(b*(-a*T).exp()-a*(-b*T).exp())/(b-a)
L=100*((-a*T).exp()-(-b*T).exp())/(b-a)
B=(b*(1-(-a*T).exp())/a-a*(1-(-b*T).exp())/b)/(b-a)
# Bootstrapped restoring force plus a negligible Hubble drag, absolute magnitude <=.025
err=A('.025')
assert A('1.02')**3*(A('1.02')**4-1)/4+1/A(10)**8<err
lo=ini*K-err/10; vmax=ini*K+err/10; ymax=ini*L+err/10
rlo=u+ini*B-err*T/10; hi=u+ini/10+err*T/10
show('a b K L B',a,b,K,L,B)
show('vLo rLo rHi vHi memoryHi',lo,rlo,hi,vmax,ymax)
assert lo>0 and 1<rlo and hi<A('1.02')
# memory is positive since v>0
left=16*vmax**2+A('1.6')*ymax**2+(1-hi**4)**2
show('left and outgoing lower',left,1-left-A('1e-8'))
assert left<A('.01')
# At u=f the energy has not yet reached the final value.
def displacement(t):return ini*(b*(1-(-a*t).exp())/a-a*(1-(-b*t).exp())/b)/(b-a)
t1=A('.04');t2=A('.08')
assert u+displacement(t1)+err*t1/10<1<u+displacement(t2)-err*t2/10
assert 16*(ini*(b*(-a*t2).exp()-a*(-b*t2).exp())/(b-a)-err/10)**2>A('.2')
# Trapping after the first turn, w=v-c*y
c=10/b
assert lo>c*ymax
k=A('.16');d=A('.20')
maxu=A('1.025')
J=maxu**3*(1+maxu+maxu**2+maxu**3)/4
assert (maxu**4-1)**2>left
assert a*k-J-k*(k+c*d)>0 and 100*((1-c)*d-k)-d*(k+c*d)>0
show('cone margins',a*k-J-k*(k+c*d),100*((1-c)*d-k)-d*(k+c*d))
# Empty static response, positive spectral weight and bounded subtraction
G=A('1555848.307');M=A('2.435e18');f=(M*A('.938272')).sqrt()
H=G**2/(A(3).sqrt()*M);m=A(32).sqrt()*G**2/f
assert 3*H/m<A('1e-9')
w=A('.00372875')/A('1e9')
show('m Lambda Gamma DeltaN contact GeV^2 ratio_at_light',m,100*m,10*m,T*H/m,1000*m*m,10*w/m)
from scipy.integrate import solve_ivp
def solve(g,h,tol):
    def rhs(t,s):
        u,v,y,E=s
        return [v,(1-u**4)*u**3/4-g*y,h*(v-y),32*g*y*y]
    def hit(t,s):return s[0]-1
    res=solve_ivp(rhs,[0,.3],[.99,float(ini),0,0],events=hit,method='DOP853',rtol=tol,atol=tol*1e-3,max_step=.003)
    assert res.success
    r,v,y,E=res.y
    assert max(abs((1-r**4)**2+16*v*v+16*g*y*y/h+E-1))<1e-8
    return [res.t_events[0][0],res.y_events[0][0,3],r[-1],v[-1],y[-1],E[-1]]
for g,h in [(10,100),(8,100),(10,50),(10,200),(5,100)]:
    s=solve(g,h,1e-11)
    r=solve(g,h,1e-9)
    print('G L firstTime firstLoss r v memory loss convergence',g,h,*['%.9g'%x for x in s],max(abs(x-y) for x,y in zip(s,r))<1e-8)
