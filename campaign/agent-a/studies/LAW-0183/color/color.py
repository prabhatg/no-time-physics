"""Frozen sign, scale, polarization and source-mixing tests. All cutoffs are inputs."""
import numpy as np
from math import pi,log,sqrt
from scipy.integrate import solve_ivp
u,W=np.polynomial.legendre.leggauss(128)
u=(u+1)/2; W=W/2; y=u**2
K0=54.93/(4*pi)
b=11/(8*pi**2)
limit=(K0-1/(4*pi*.1))/b
cF=4/3
def f(v):
    a=v*v;d=a+(1-a)*y
    val=W@((y+(1-2*a)*(d-2*y))/d**2)
    red=(1-a)*(W@(y*(1+2*a+(1-2*a)*y)/d**2))
    assert abs(red-val)<5.e-13
    return red
for v in [.2,.8,.99999,1,1.00001,1.2,2]:
    print('speed and angular coefficient',v,'%.9f'%f(v))
assert abs(f(1.00001)/1e-5+1.6)<4.e-5
def integrate(v0,end,slope,casimir=cF):
    z=solve_ivp(lambda l,z:[casimir*z[0]*f(z[0])/(4*pi*pi*(K0-slope*l))],(0,end),[v0],rtol=1e-11,atol=1e-13)
    assert z.success
    t=-log(1-slope*end/K0)/slope if slope else end/K0
    other=solve_ivp(lambda _,z:[casimir*z[0]*f(z[0])/(4*pi*pi)],(0,t),[v0],rtol=1e-12,atol=1e-14)
    assert abs(other.y[0,-1]-z.y[0,-1])<2.e-10
    return z.y[0,-1]
print('K0, log stop, log pole','%.9f %.8f %.8f'%(K0,limit,K0/b))
for m,end in [(.1,log(10)),(0,limit)]:
    for v0 in [.8,1,1.2]:
        vals=[integrate(v0,end,k) for k in [b,0]]
        vals.append(integrate(v0,end,0,1))
        print('m v0 running fixed Abelian',m,v0,'%.8f %.8f %.8f'%tuple(vals))
        assert (abs(1-vals[0])<.01)==(v0==1)
def chi(q,m,v):
    return .5*q*q/pi*(W@(u*(1-u)/np.sqrt(m*m+v*v*q*q*u*(1-u))))
print('q H m v Pi00 ratio uniform ratio local screened D')
for q in [1/8,1/32,1/128]:
    K=K0+b*log(q)
    for H in [8,32]:
        for m in [0,.1]:
            for v in [.8,1]:
                P=chi(q,m,v)
                if m==0: assert abs(P-q/(16*v))<3e-7*q
                r=P/(2*K*q)
                z=q*H
                uniform=r/np.tanh(z/2)
                D=1/(2*K*q*np.sqrt(1+r*r+2*r/np.tanh(z)))
                k=2*pi*np.arange(4096)/4096
                raw=np.sinh(z)/(2*K*q*(np.cosh(z)-np.cos(k)))
                assert abs(D-np.mean(raw/(1+P*raw)))<1e-11
                print(q,H,m,v,'%.9f %.8f %.8f %.8f'%(P,r,uniform,D))
# n=2 unpolarized moments using the two off-diagonal splitting functions.
A=cF*(W@(1+(1-u)**2)); B=W@(u*(u*u+(1-u)**2))
assert max(abs(A-16/9),abs(B-1/3))<1.e-13
print('moments',round(A,9),round(B,9))
print('model s links alpha_star coupling_exponents speed_gap constant_decades running_decades mass_.1_fraction')
def bz(p,k):
    n=16-3*k
    h=302+24*k
    star=1/h
    # Laplacian with one node per field, counting bifundamentals once.
    N=p*(n+1)+k
    L=np.zeros((N,N))
    weights=np.r_[np.full(p,16),np.full(p*n,3),np.full(k,9)]
    for g in range(p):
        for j in list(range(p+n*g,p+n*(g+1)))+list(range(N-k,N)):
            C=3*B if j>=N-k else B
            L[g,g]+=C;L[g,j]-=C;L[j,j]+=A;L[j,g]-=A
    assert np.max(abs(L.sum(1)))<1e-13
    S=np.sqrt(weights[:,None]/weights)*L
    assert abs(S-S.T).max()<1e-12
    eig=np.linalg.eigvalsh(S)
    assert np.sum(abs(eig)<1e-10)==(2 if p==2 and k==0 else 1)
    slow=A if p==1 else (64-sqrt(4096-576*k))/18
    assert abs(eig[1]-slow)<1e-12
    speed=4*star*slow
    rates=[2*t*star**2/3 for t in ([302] if p==1 else [302+24*k,302-24*k])]
    if speed:
        x0=1/(16*pi*pi*K0)
        def finish(l,x):return x[1]-log(100)
        finish.terminal=True
        def rhs(l,x):
            a=x[0]
            return 2*a*a*(1-h*a)/3,4*slow*a
        sol=solve_ivp(rhs,(0,1e5),[x0,0.],events=finish,dense_output=True,rtol=1e-12,atol=1e-15)
        end=sol.t_events[0][0]
        lost=np.exp(-sol.sol(log(10))[1])
        r0=h*x0
        rf=1/(1+(1/r0-1)*np.exp(-log(100)/(6*slow)))
        analytic=1.5*h*(log(100)/(6*slow)+1/r0-1/rf)
        assert abs(analytic-end)<1e-6
        run='%.3f %.3f %.8f'%(2/speed,end/log(10),lost)
    else:run='inf inf 1'
    print(p,n,k,'%.8f'%(4*pi*star),*(('%.9f'%v) for v in rates),'%.9f'%speed,run)
bz(1,0)
for k in range(6):bz(2,k)
