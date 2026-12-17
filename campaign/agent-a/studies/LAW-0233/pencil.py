# normalized lapse coordinate h_i = F_i alpha_i, lagrangian per p y^3
def pencil(lib,Y,N,X,rp):
 Q=lib(4,4);W=lib(4,4)
 A=[];B=[]
 for i,(y,n) in enumerate(zip(Y,N)):
    j=i+2
    w=n/y
    d=(1/n-1/y)/2
    h=3*n*(X+2*y*(y-1))/X
    D=3*(2*X*n + 4*n*y**2 - 3*n*y - y**2)/(4*n*y**2)
    Q[i,i]=y**3*h
    Q[i,j]=Q[j,i]=y**3*3/2
    Q[j,j]=D*y**3
    W[i,i]=-2*y**3*(1+w)
    W[i,j]=W[j,i]=y**3*(n/y**2+2*(1+w)*d)
    W[j,j]=y**3*(-n*d/y**2-2*(1+w)*d**2)
    A.append(y**3)
    B.append(-y**3*d)
 a=A+B; b=[0,0]+[y*y for y in Y]
 for i in range(4):
    for j in range(4):
        Q[i,j]+=rp*(-3*a[i]*a[j]+3*(a[i]*b[j]+b[i]*a[j])/2)
 return Q,W
