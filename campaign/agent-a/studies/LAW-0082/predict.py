"""Analytical registration and calibration-only cell inversion."""
from design import design,env,phases,probability
import cmath,math,json
def calibration(f,x,mode):
    return {g:[probability(f,x,mode,g,n) for n in range(5+x)] for g in [1,2]}
def gain(X,Y,g,n,m):
    return 4*math.sqrt(X[g][n]*(1-X[g][n-g])*Y[g][m+g]*(1-Y[g][m+g]))
def cells(X,Y):
    for n in range(2,len(X[1])):
        for m in range(len(Y[1])-2):
            for k in range(2):
                for l in range(2):
                    yield (n-2,m+2-k-l,k,l),gain(X,Y,2,n,m),gain(X,Y,1,n,m)*gain(X,Y,1,n-1,m+1-k)
def infer(X,Y,H):
    numer=denom=radius=0.
    pred=0j
    for pos,w,u in cells(X,Y):
        if w and u<.01:return None,None,None
        pred+=H[pos]*w/u
        radius+=1e-7*abs(w/u)
        numer+=w
        denom+=u
    return pred,H.sum()*numer/denom,radius
def forecast(z):
    f,x,y,mode=z
    X,Y=[calibration(f,r,mode) for r in [x,y]]
    A,B=[env(f,r,mode) for r in [x,y]]
    def moment(r,g):
        return sum(p*cmath.exp(1j*a*g) for a,p in phases(f,r,mode))
    def rho(n,m,g):
        return A[n]*A[n-g]*B[m]*B[m+g]*moment(x,g)*moment(y,g).conjugate()
    def direct(g):
        return sum(gain(X,Y,g,n,m)*rho(n,m,g) for n in range(g,len(A)) for m in range(len(B)-g))
    H=sum(u*rho(a+2,b-2+k+l,2)/4 for (a,b,k,l),w,u in cells(X,Y))
    return dict(F1=direct(1),F2=direct(2),H=H,reset=direct(1)**2,rival=-direct(2))
if __name__=='__main__':
    print(json.dumps([dict(case=z,pred=forecast(z)) for z in design()],
          default=lambda x:[x.real,x.imag],indent=1))
