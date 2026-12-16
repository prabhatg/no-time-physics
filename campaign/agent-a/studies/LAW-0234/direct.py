"""Independent field equations using density and shear instead of momenta."""
from flow import *
def geometry(t,scale,k,extra=False):
    B,H,Ht,y,n,rho=bg(t,scale)
    q=k/B
    a=y*B
    F=H/y
    R=rho/p
    d,U,D,S=I.reshape(4,2,8)
    Y=y*y
    w=n/y
    J0=6*y-3+2*y*R
    K=np.diag(Y*J0)+3*c*np.outer(Y,Y)
    # Work with one mode per row
    d,U,D,S=d.T,U.T,D.T,S.T
    l=(R*D-d/y)/(6*F)-S/3
    rhs=3*l+S+F*d-2*R*U-2*q*q/y*l-c/(2*H*y)*(d@y**3)[:,None]
    X=np.linalg.solve(K,(2*y**3*rhs).T).T
    V=3*F*X+d
    L=l-X/(2*y)
    A=((1/n-1/y)*X/2+2*R*U/3-L)/F
    a0=c/H*(L@y**3)
    b0=-3*H*a0-c/(2*H)*(V@y**3)
    b=b0[:,None]-2*(1+w)*q*q*L
    ft=-2*R/3+(1/n-1/y)/2
    u=D/4+A
    dd=n*(S-(k/a)**2*X)+b
    ds=-3*F*S-(k/a)**2*A-d/y
    dr=4*(ft*U+F*u)-(4/3)*(S+(k/a)**2*U)
    M=np.hstack([dd,n*u,n*dr,n*ds]).T/H
    if extra:return M,X.T,A.T,b.T
    return M
def change(t,scale,k):
    B,H,Ht,y,n,rho=bg(t,scale)
    A,o,Z,g,*_=flow(t,scale,k,True)
    return np.vstack([I[:4],o[:2],g+((k/(B*y))**2)[:,None]*Z[4:6]])
if __name__=='__main__':
 for scale,k in [(100000,.085209),(50,.032157),(1000,1),(1000,3),(1000000,100)]:
    t=0
    A,O,Z,g,*_=flow(t,scale,k,True)
    L=change(t,scale,k)
    M,X,a,b=geometry(t,scale,k,True)
    print(scale,k,'conditions',np.linalg.cond(L),np.linalg.cond(M))
    for U,V in zip([X,a,b],[Z[4:6],Z[6:8],Z[8:10]]):
        print('relative',np.linalg.norm(U@L-V)/np.linalg.norm(V))
    h=1.e-4
    def f(t):return change(t,scale,k)
    slope=(f(t-2*h)-8*f(t-h)+8*f(t+h)-f(t+2*h))/(12*h)
    print('dynamics',np.max(abs(slope+L@A-M@L),axis=1)/np.max(abs(M@L),axis=1))
