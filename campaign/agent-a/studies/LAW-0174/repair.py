import numpy as np
from flint import arb as R,ctx
ctx.prec=180
c=4/R(6).sqrt()
print("n sinc coherent metric at b=pi/4 classical cusp slope")
for n in (1,2,4,8,16,32,128):
    t=c/n
    print(n,*[v.str(12) for v in (t.sin()/t,n*(1-t.cos())**2,n*(1-t.cos())/(2*R.pi()))])
assert (c/6).sin()/(c/6)<R('.99') and (c/7).sin()/(c/7)>R('.99')
def state(b,t):
    u=np.array([[np.cos(b),-np.sin(b)],[np.sin(b),np.cos(b)]])
    return (u.T@np.diag([1,np.exp(-1j*t)])@u)[:,0]
for b in [0,.25,np.pi/4,1.25]:
    for n in [1,7,128]:
        t=float(c)/n
        s=state(b,t)
        assert abs(np.vdot(s,s)-1)<1e-14
        h=1e-5
        D=(state(b+h,t)-state(b-h,t))/(2*h)
        f=np.vdot(s,D)
        g=np.vdot(D,D)-abs(f)**2
        assert abs(f+1j*np.sin(t)*np.sin(2*b))<2e-10
        assert abs(g-(2*(1-np.cos(t))-(np.sin(t)*np.sin(2*b))**2))<4e-10
print("coherent central derivatives agree")
for N in [2,3,4,5,16,32,128,384]:
    # a single order W between -9P and 16P. Verify no unresolved winding intervals.
    M=25*N*(N-1)//2
    # Fractional phase distance minima can be located via continued fractions.
    alpha=c/(2*R.pi())
    x=alpha
    qold,q=0,1
    den=[]
    u,v=1,0
    while q<=M:
        den.append(q)
        x=1/(x-x.floor())
        qold,q=q,int(x.floor().unique_fmpz())*q+qold
    r=abs((c*den[-1]/2).cot())
    # For small N independently exhaust the bound.
    if M<20000:assert all(r.upper()>=abs((c*m/2).cot()).lower() for m in range(1,M+1))
    print('phase ratio bound N, max index, convergent, max cot',N,M,den[-1],r.str(11))
