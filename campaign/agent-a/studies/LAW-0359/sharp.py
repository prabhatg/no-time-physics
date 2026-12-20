"""Optimize an endpoint + single interior direction and export primal and dual candidates."""
from source import C,ml,mh,V,m
import numpy as np
from scipy.optimize import root, minimize
a,b=3/5,15/17
B=C(0);A=2*C(-4)-B
N=b*B-A
U=(B+((a+b)*B-A)/(a*b))/2
L=(B+B@np.linalg.solve(A,B))/2
W=U-L
R=np.linalg.cholesky(W)
Q=np.linalg.inv(N)
H=2*b*R.T@Q@R
p=R[0]
y=(m*m-4)/(m*m+4)
def g(y):return np.sqrt(1-y*y)/4
def gc(y):return (g(a)*(b-y)+g(b)*(y-a))/(b-a)
delta=V[0]**2@(g(y)-gc(y))
tau=np.sqrt((4-(mh+ml)**2)*(4-(mh-ml)**2))/2/np.sqrt(1-ml**2)
def rho(t):
    if np.real(t)>.6: return rho(.6)+(t-.6)*5
    y=1/(1/a-t)
    return (1+(b-a)**-2*(np.sqrt(1-a*a)-np.sqrt(1-b*b))**2)*a*b*y/(8*(g(y)+gc(y)))
def cost(v):
    s=v@H@v
    return rho(s)*(p@v)**2
def grad(v):
    s=v@H@v
    return rho(s)*(p@v)*p+rho(s+1e-16j).imag/1e-16*(p@v)**2*(H@v)
def branch(r):return tau*r*r/(1+tau*r*r)
def slope(v):
    q=R@v
    return (U[0,2]-q[0]*q[2])/(U[0,1]-q[0]*q[1])
def J(r,sg):
    w=sg*(r*R[1]-R[2])
    return (np.outer(p,w)+np.outer(w,p))/2
out=[]
for sg in [-1,1]:
    r=U[0,2]/U[0,1]
    v=np.linalg.eigh(J(r,sg))[1][:,-1]
    for i in range(4):
        j=J(r,sg)
        sol=minimize(lambda v:-v@j@v*1000,v,jac=lambda v:-2000*j@v,method='SLSQP',
        constraints=[dict(type='eq',fun=lambda v:v@v-1,jac=lambda v:2*v),
                     dict(type='eq',fun=lambda v:cost(v)/delta-1,jac=lambda v:2*grad(v)/delta)],
                     options={'ftol':1e-13,'maxiter':500})
        v=sol.x;r=slope(v)
    def eq(x):
        v=x[:6];la,mu=x[-2:]
        return np.r_[(J(slope(v),sg)@v-la*grad(v)-mu*v)*1000,v@v-1,cost(v)/delta-1]
    z=root(eq,np.r_[v,np.linalg.lstsq(np.array([grad(v),v]).T,J(r,sg)@v,rcond=None)[0]])
    assert np.max(abs(eq(z.x)))<1e-9
    v=z.x[:6];q=R@v
    t=v@H@v
    yi=1/(1/a-t)
    print('sign, ratio, B, lambda, mu, t, mass, defect',sg,*['%.11g'%j for j in [slope(v),branch(slope(v)),*z.x[-2:],t,2*np.sqrt((1+yi)/(1-yi)),delta]])
    out.append(' '.join('%.16g'%j for j in [sg,*q,*z.x[-2:],slope(v)]))
    # endpoint + one interior atom
    Jm=np.outer(q,q)*2*a*b*yi/((yi-a)*(b-yi))
    Ma=(N-(b-yi)*Jm)/(b-a);Mb=B-Ma-Jm
    assert min(np.linalg.eigvalsh(X)[0] for X in [Ma,Mb])>-1e-10
    assert abs((Ma*g(a)+Mb*g(b)+Jm*g(yi))[0,0]-V[0]**2@g(y))<1e-10
    assert np.max(abs(Ma*a+Mb*b+Jm*yi-A))<1e-10
open('dual.dat','w').write('\n'.join(out)+'\n')
