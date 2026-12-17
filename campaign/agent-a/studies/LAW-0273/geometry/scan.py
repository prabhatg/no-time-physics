"""Monodromy directly in time, with background period from opposite turning point."""
import numpy as np
from scipy.integrate import solve_ivp
from math import sqrt

def bg(t,s):
    u,w=s
    return w,u**3*(1-u**4)/4

def end(t,s):return s[1]
end.terminal=True
end.direction=1
modes=['radial','a','b','p','X','b_K4','b_soft','b_quartic']
k=np.arange(301,dtype=float)/200
def curvature(u):
    c=u*u*(1-u**4)/4
    return np.array([u*u*(7*u**4-3)/4,-c,c,u*u*(3+u**4)/4,u**6,
        c+u*u*(1-u**4)**2/4,c+1/4,c+u*u/4])
def solve(tol):
    x=(1+sqrt(.5))**.25
    sol=solve_ivp(bg,(0,10),[x,0],events=end,method='DOP853',rtol=tol,atol=.01*tol)
    assert sol.success and abs(sol.y[0,-1]-(1-sqrt(.5))**.25)<1e-8
    T=2*sol.t[-1]
    mat=np.zeros((4,len(modes),len(k)))
    mat[0]=1.
    mat[3]=1.
    def rhs(t,y):
        u,w=y[:2]
        A=y[2:].reshape(mat.shape)
        F=np.empty_like(A)
        F[:2]=A[2:]
        F[2:]=-(k*k+curvature(u)[:,None])*A[:2]
        return np.r_[bg(t,(u,w)),F.ravel()]
    z=solve_ivp(rhs,[0,T],np.r_[x,0,mat.ravel()],method='DOP853',rtol=tol,atol=.01*tol)
    assert z.success and np.max(abs(z.y[:2,-1]-[x,0]))<2e-8
    a,b,c,d=z.y[2:,-1].reshape(mat.shape)
    assert np.max(abs(a*d-b*c-1))<3e-8
    assert np.max(abs((a+d)[:2,0]-2))<5e-8
    g=np.arccosh(np.maximum(1,abs(a+d)/2))/T
    return T,g,a+d
coarse=solve(2e-10)
T,g,tr=solve(1e-12)
print('period',round(T,9))
print('mode k_peak growth trace trace_at_zero bins_growth_above_.001')
for name,g1,g2,t in zip(modes,coarse[1],g,tr):
    j=np.argmax(g2)
    assert abs(max(g2)-max(g1))<1e-5
    print(name,k[j],*[round(x,8) for x in [g2[j],t[j],t[0]]],(g2>.001).sum())
print('k',*modes)
for j,p in enumerate(k):
    print('%.3f'%p,*['%.7f'%(v if v>.000001 else 0) for v in g[:,j]])
