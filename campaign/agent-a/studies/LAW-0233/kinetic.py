from principal import *
def blocks(F,q):
    B,H,_,ls,sol=bg(-m.log(F)/4,m.dps)
    K,_=principal(F)
    y=m.matrix([a for a,n,E in ls])
    w=[n/a for a,n,E in ls]
    L=[E/(B*a)**4/p/(H/a)**2 for a,n,E in ls]
    A=m.diag([v*(2*l-3) for v,l in zip(w,L)])-3*p/r*y*y.T
    T=m.diag([2*(1+v)/a for v,a in zip(w,y)])
    b=m.diag([a*l for a,l in zip(y,L)])
    C=K/4+m.diag([a*a*l/(2*v) for a,l,v in zip(y,L,w)])
    D=m.zeros(4);R=m.zeros(4);P=m.zeros(4)
    D[:2,:2]=A-q*q*T
    D[2:,2:]=C
    D[:2,2:]=D[2:,:2]=b-q*q*m.eye(2)
    R[:2,:2]=m.diag(list(y))
    for i,(a,n,E) in enumerate(ls):
        P[i+2,i+2]=2*a**3*E/(B*a)**4/(p*n)
        t=-n*P[i+2,i+2]/(H/a)
        R[i+2,i]=t/a**2
        R[i+2,i+2]=t/(2*n)
    scale=m.diag([(B*q)**2]*2+[1]*2)
    return D,R,P,scale,p*B**3

def kinetic(F,q):
    D,R,P,scale,weight=blocks(F,q)
    return weight*scale*(P-R*D**-1*R.T)*scale
