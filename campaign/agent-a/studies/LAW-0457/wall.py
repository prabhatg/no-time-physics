"""Radial BVP in two joined domains. Units hbar=c=R=1."""
import numpy as np
from scipy.integrate import solve_bvp,simpson
from scipy.optimize import brentq
from math import hypot,sqrt,tanh
def solve(M,soft,n=1,offset=0.,fine=True,P=None,g=0.,seed=None):
    pair=P is not None
    left=1e-6 if fine else 2e-6
    end=1+(21 if fine else 16)/M
    x=np.linspace(0,1,241 if fine else 121)
    def coord(t):return [left+(1-left)*t,1+(end-1)*t]
    def mass(r,i):return offset+M*(np.tanh(M*(r-1)) if soft else (2*i-1))
    d=4 if pair else 2
    def deriv(x,y,p):
        e=p[0]
        out=[]
        for i,r in enumerate(coord(x)):
            m=mass(r,i)
            a,b=y[i*d:i*d+2]
            u=n*a/r+(m+e)*b
            v=-n*b/r+(m-e)*a
            if pair:
                # H in (u, Gamma v) basis, generalized weight 1+g z.
                c,f=y[i*d+2:i*d+4]
                w=e*g*r/3
                rhs=[u-P*f+w*c,v+P*c-w*f,n*c/r+(m-e)*f+P*b-w*a,
                     -n*f/r+(m+e)*c-P*a+w*b]
            else:rhs=[u,v]
            out.extend(np.array(rhs)*[1-left,end-1][i])
        return np.array(out)
    def bc(a,b,p):
        e=p[0]
        k=sqrt(max(.001,(M+offset)**2+(P or 0)**2-e*e))
        # Regular inner data and an evaporating outer tail. Dirichlet at remote
        # edge in paired run to avoid a g-dependent boundary approximation.
        if pair:conds=[a[1],a[3],b[d],b[d+2]]
        else:conds=[a[1]-a[0]*left*(mass(left,0)-e)/(2*n+1),
                    b[d+1]*(M+offset+e)+b[d]*(k+n/end)]
        return np.r_[b[:d]-a[d:],b[0]-1.,conds]
    if pair:
        e0=hypot(seed.p[0],P)
        guess=np.vstack([v for block in np.split(seed.sol(x),2)
                         for v in (block,block*P/(seed.p[0]+e0))])
    else:
        e0=n
        rows=[]
        for r in coord(x):
            a=1/np.cosh(M*(r-1)) if soft else np.exp(-M*abs(r-1))
            a*=np.minimum(1,M*r)**n
            rows.extend([a,-a*np.minimum(1,M*r)])
        guess=np.array(rows)
    z=solve_bvp(deriv,bc,x,guess,p=[e0],tol=2e-9 if fine else 2e-7,max_nodes=40000)
    assert z.success and 0<z.p[0]<M+offset,(M,soft,n,z.message,z.p)
    if pair:return z.p[0]
    t=np.linspace(0,1,8001)
    vals=[]
    for r,(a,b) in zip(coord(t),np.split(z.sol(t),2)):
        w=a*a+b*b
        vals.append(simpson(np.array([w,a*a-b*b,-2*r*a*b,-2*r**3*a*b,
                                   r*r*w,r*r*(a*a-b*b)]),x=r))
    v=sum(vals)
    assert np.min(z.y[[0,2]])> -1e-7
    return z,v[1:]/v[0]
def check(M,soft):
    z,(B,I,J,N,D)=solve(M,soft)
    l=z.p[0]
    zc,vc=solve(M,soft,fine=False)
    mesh=max(abs(zc.p[0]-l),max(abs(vc-[B,I,J,N,D])))
    step=1.e-4
    hf=(solve(M,soft,offset=step)[0].p[0]-solve(M,soft,offset=-step)[0].p[0])/(2*step)
    assert max(mesh,abs(hf-B),abs(l*I-1-B/2),abs(l*J-N-1.5*D))<2.e-5
    if not soft:
        def match(u):
            a=sqrt(M*M-u*u)
            return a*((u+M)/tanh(a)+(u-M))-2*M
        assert abs(l-brentq(match,.8,1.25))<1.e-7
    l2=solve(M,soft,2)[0].p[0]
    print('soft M lambda B I J E2/E1 sharpScaled',int(soft),M,
          *[f'{x:.8f}' for x in (l,B,I,J,hypot(l2,l)/hypot(l,l),(I-1)*M**4)])
    print('mesh HF and two moment residuals below 2e-5')
    for a in [0,1,-1,2]:
        P=l*a
        h=1.e-4
        k=(solve(M,soft,P=P,g=h,seed=z)-solve(M,soft,P=P,g=-h,seed=z))/(2*h)
        assert abs(k-P*I/3)<2.e-5 and abs(k-a*(2+B)/6)<2.e-5
        print('P/lambda direct k',a,format(k if a else 0.,'.7f'))
if __name__=='__main__':
    for soft in [False,True]:
        for M in [4,6,10,16,24]:check(M,soft)
