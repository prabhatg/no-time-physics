from scalar import *
def principal(F):
    x,u,v,n,l,R=bg(-m.log(F)/4,m.dps)[4][:6]
    d=x-R/2
    y=[u,v]
    w=[n/u,l/v]
    K=m.zeros(2);G=m.zeros(2)
    for i in range(2):
        a=1/(y[i]*w[i])
        b=1/y[i]
        K[i,i]=y[i]**2/w[i]*(3+2*b*d)
        G[i,i]=y[i]**2*w[i]*(3-(4*b*x-2*a*d)/3)
        for j in range(2):
            f=p/r*y[i]**2*y[j]**2
            K[i,j]+=3*f
            G[i,j]+=f*(2*w[i]+2*w[j]-1)
    return K,G
def speeds(F):
    K,G=principal(F)
    return sorted(m.eig(K**-1*G,left=False,right=False))
