"""Entropy sharing inferred from weighted transition slopes.
The grid is an exploratory discriminator search, not inference from data."""
import numpy as np
from response import cell,state,spectrum,prob,predict
from displaced import direct

def read(c,b):
    S,U,a,r,diag,off,v,d=state(c,b)
    K=-r-diag-off+b*d*d/v
    E=spectrum(c,1.)
    p=prob(E,b)
    def gap(L):
        e=spectrum(c,L)
        return np.sqrt(np.sum(p[:,None]*p*(e[:,None]-e)**2)/2)
    assert abs(gap(1)**2-v)<1e-8
    h=.001
    y=np.log(gap(np.exp(h))/gap(np.exp(-h)))/(2*h)
    return K,v,d/v,y
def grid():
    out=[]
    for n in [4,6]:
        for b in [.25,.5,1.,2.]:
            X,Y=[[read(cell(j,n,m/4),b) for m in range(9)] for j in range(2)]
            for i,(k,v,z,y) in enumerate(X):
                for j,(l,w,t,x) in enumerate(Y):
                    f=b*v*w/(v+w)
                    loss=f*(z-t)**2; est=f*(y-x)**2
                    out.append([n,b,i/4,j/4,k,l,v,w,z,t,loss,est,k+l-loss])
    a=np.array(out)
    np.savetxt('contact.dat',a,fmt='%.15g')
    flip=a[(a[:,4]+a[:,5]>0)&(a[:,-1]<0)]
    good=flip[np.minimum(flip[:,4],flip[:,5])>0]
    print('max gap error',max(abs(a[:,10]-a[:,11])),'flips',len(flip),'both',len(good),'total',len(a))
    pick=good if len(good) else flip
    if len(pick):
        margins=np.minimum(pick[:,4]+pick[:,5],-pick[:,-1])
        winner=pick[margins.argmax()]
        print('largest minimum margin n beta m1 m2 K1 K2 v w slopes loss estimated K',*winner)
        n,b,m,r=winner[:4]
        cells=[cell(0,int(n),m),cell(1,int(n),r)]
        S,D,la,kt,k,ks,kp,J,e=predict(cells,b)
        z=direct(cells,S,D,la,.01)
        assert abs(z[0]-winner[-1])<1e-5
        print('displaced K J and predicted',*z,k,J,'D vacuum',D,la)
    print('largest loss',*a[a[:,10].argmax()])
if __name__=='__main__':grid()
