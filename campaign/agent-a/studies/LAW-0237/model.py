"""Hub-frame functions with a,b hub to leaf time, radius eigenvalues."""
import numpy as np
from scipy.linalg import eigvalsh
p=.0086543123993
c=p/(1-2*p)
def U(d,A,B):return d*(3+d*(3*A+B*d))
def J(d,A,B):return 1+d*(2*A+B*d)
def V(t,d,A,B):return U(d,A,B)+(t-d)*J(d,A,B)
def functions(A,B,y,n,rho,P):
    d,t=1/y-1,1/n-1
    h,k=1-A,1-2*A+B
    X=c*sum(U(y-1,h,k))
    D=(X-3*c*sum(V(n-1,y-1,h,k)))/2
    Xi=rho+U(d,A,B)
    Di=(Xi+3*P-3*V(t,d,A,B))/2
    j=J(d,A,B)
    w=j+(t-d)*(A+B*d)
    E=2*(w*(Xi-X/y**2)-j*(Di-D/(n*y)))
    return E,j,w,X,D
def symbol(A,B,y,n,rho,P):
    args=[A,B,y,n,rho,P]
    e,j,w,X,D=functions(*args)
    def der(i):
        def fun(a):return functions(*args[:i],args[i]+1.e-22j*a,*args[i+1:])[0].imag/1.e-22
        return -np.diag(n*y**3)@np.column_stack([fun(a) for a in np.eye(2)])
    K=der(3)
    G=der(2)/3
    for m in [K,G]:assert abs(m[0,1]-m[1,0])<1e-6*(1+abs(m[0,1])),m
    return j,w,K,G
def background(A,B,y):
    y=np.array(y)
    h,k=1-A,1-2*A+B
    X=c*sum(U(y-1,h,k))
    d=1/y-1
    rho=X/y**2-U(d,A,B)
    j=J(d,A,B)
    # n Di = D/y with each Xi=X/y²
    def f(n):
        D=(X-3*c*sum(V(n-1,y-1,h,k)))/2
        return (n*(X/y**2+rho-3*U(d,A,B))-3*(1-n/y)*j)/2-D/y
    base=f(np.zeros(2))
    n=np.linalg.solve(np.column_stack([f(v)-base for v in np.eye(2)]),-base)
    return X,rho,n
def lim(A,B,a,theta=1):
    t=a-1
    coef=[-theta*B,2*((1-theta)*A+B*t),2-theta+2*A*t]
    for d in np.roots(coef):
        if np.isreal(d) and d>-1 and A+B*d>0 and (1-theta)*A+B*(t-theta*d)>0 and J(d,A,B)>0:
            return d.real
