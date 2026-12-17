"""Dual integration of the anisotropic bulk one-loop kinetics in cutoff units."""
import numpy as np
from math import pi, log, sqrt
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
def D(r):return 3+9*r+11*r*r+r**3
def P(r):return 1+3*r+4*r*r
# Cross-check the fermion diagram including off-diagonal longitudinal contractions.
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
gamma=np.stack([np.kron(Z,I)]+[np.kron(X,s) for s in [X,Y,Z]])
def coeff(r):
    return np.array([(1-3*r*r)*2/(1+r)**2,-(1+r*r)*(4+2*r)/(3*r*(1+r)**2)])
def trace(r,n,xi):
    # Chebyshev 2 weights for u = q_time on S^3. Fix spatial q along z, average external spatial direction.
    M=np.array([1.,r,r,r])[:,None,None]*gamma
    t=np.arange(1,n+1)*pi/(n+1)
    W=2*np.sin(t)**2/(n+1)
    U=np.column_stack([np.cos(t),np.zeros(n),np.zeros(n),np.sin(t)])
    Q=np.einsum('na,aij->nij',U,M)
    B=Q/(U[:,0]**2+r*r*U[:,3]**2)[:,None,None]
    a=[]
    for J in M:
        R=-B@J@B
        L=sum(A@R@A for A in M)+(xi-1)*Q@R@Q
        a.append(np.sum(W*np.trace(L@J,axis1=1,axis2=2))/np.trace(J@J))
    assert max(abs(np.imag(a)))<1e-13
    return np.array([a[0].real,np.mean(a[1:]).real])
for r in [.25,.8,1,1.2,2]:
    q=coeff(r)
    for n in [64,128]:
        for xi in [0.,1.,2.5]:
            t=trace(r,n,xi)
            assert max(abs(t-q-(1-xi)))<1e-11
            assert abs((t[0]-t[1])*3/4-(1-r)*P(r)/(r*(1+r)**2))<1e-11
    print('r=%g trace temporal,spatial %.9f %.9f xi and shell tests PASS'%(r,*q))
# Quadratures with no near-lock pole, exact for this 1-loop ODE.
def quad1(f,a,b):return quad(f,a,b,epsabs=1e-12,epsrel=1e-12)[0]
def F(r):return (-2*r**3+3*r*r+6*r+3)/(r*D(r))
def free(r0,r,G0):
    G=G0*(abs((1-r0)/(1-r))*np.exp(quad1(F,r0,r)))**(1/3)
    c=np.exp(quad1(lambda s:-(1+s)**3/(s*D(s)),r0,r))
    return G,c
def implicit(r0,r,G0):
    G,c=free(r0,r,G0)
    l=quad1(lambda u:3*pi*free(r0,u,G0)[0]*(1+u)**2/((1-u)*D(u)),r0,r)
    return l/log(10), 4*pi*(G/(4*pi*c)), G,c,r*c
def ode(r0,G0):
    def rhs(t,y):
        A,B,v=y
        c=sqrt(B/A)
        r=v/c
        delta=coeff(r)
        return np.exp(t)*np.array([1/v,v,3*v*(delta[0]-delta[1])/(4*A*c)])/(6*pi*pi)
    return solve_ivp(rhs,(0,log(1+log(10)*1.e6)),[G0/(4*pi),G0/(4*pi),r0],rtol=2.e-12,atol=1.e-14,method='DOP853',dense_output=True).sol
def at(t,f):
    A,B,v=f(log(1+log(10)*t))
    c=sqrt(B/A)
    return np.array([t,4*pi*A,4*pi*A*c,c,v])
def print_row(name,row,G0):
    t,H,G,c,v=row
    print('%-10s %13.6f %13.6f %13.6f %.9f %.9f %.8f %.8f'%(name,t,H,G,c,v,v/c,G0/G))
def check(imp,num):
    assert max(abs(imp-num)/(1+abs(num)))<1e-7
print('case decades 4piA G=4piAc c v v/c retained_alpha')
for G0 in [54.93,53.55-1.86,53.55,53.55+1.86,137.025]:
    for r0 in [.8,1,1.2]:
        print('G0 %.3f r0 %.1f'%(G0,r0))
        f=ode(r0,G0)
        t=at(1,f)
        print_row('m=.1',t,G0)
        if r0==1:
            for u in [1,100,1.e5]:
                g=G0+2*u*log(10)/(3*pi)
                check(np.array([u,g,g,1,1]),at(u,f))
            continue
        check(implicit(r0,t[4]/t[3],G0),t)
        for u in [.5,2]:
            if G0==54.93:print_row('window',at(u,f),G0)
        h=brentq(lambda s:at(s,f)[2]-2*G0,0,1.e4)
        print_row('half',at(h,f),G0)
        if G0==54.93:
            cstar=np.exp(quad1(lambda s:-(1+s)**3/(s*D(s)),r0,1))
            print('asymptotic c %.9f frozen carrier approximation v %.2f'%(cstar,r0))
        for gap in [.01,.001,.00001]:
            r=1+np.sign(r0-1)*gap
            y=implicit(r0,r,G0)
            check(y,at(y[0],f))
            if gap==.01 or G0==54.93:print_row('d=%g'%gap,y,G0)
            if gap==.01:
                linear=(abs(r0-1)/gap)**(1/3)
                print('linear target G/G0 %.8f actual %.8f'%(linear,y[2]/G0))
print('independent quadrature vs ODE PASS')
r0=.806452
for G0 in [137.036,53.55]:
    target=1/(1+(1/r0-1)/10)
    f=ode(r0,G0)
    row=implicit(r0,target,G0)
    check(row,at(row[0],f))
    print('review G0 %.3f r0 %.6f'%(G0,r0))
    print_row('10x',row,G0)
    # dv/dl = v * 2/(3piG) (1-r) P/[r(1+r)^2], with v=r initially
    d=(1-r0)/(3*pi*G0)*(2*P(r0)/(1+r0)**2+(1+r0)/r0)
    assert abs(d-(at(1e-5/log(10),f)[4]-at(1e-5/log(10),f)[3]-(r0-1))/1e-5)<1e-8
    print('d(v-c)/dl %.9f ln 10x %.5f QED-fixed-linear %.5f QED-running-linear %.5f'%(d,row[0]*log(10),pi*G0*log(10)/2,1.5*pi*G0*(10**(1/3)-1)))
