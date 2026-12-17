from math import asinh
import numpy as np
a=8*asinh(.05)
def grid(k):
    l=np.arange(-k,k+1)
    x,y=np.meshgrid(l,l,indexing='ij')
    x=x.ravel();y=y.ravel()
    t=np.arange(4096)*(2*np.pi/4096)
    b=np.fft.fft(np.sqrt((np.cosh(a)-1)/(np.cosh(a)-np.cos(t)))).real/len(t)
    f=b[l[:,None]-l[None,:]]
    B=np.kron(f,f)
    outer=2*(abs(x)+abs(y))+abs(x-y)
    def H(i,j,eps):
        cost=outer+(1+eps)*abs(x+i)+(1-eps)*abs(y+j)
        w,V=np.linalg.eigh((B*np.exp(-a*cost))@B)
        assert w.min()>0
        return -np.log(w),V
    state=H(0,0,0)[1][:,-1]
    def E(i,j,e):
        h,U=H(i,j,e)
        return 2*(abs(state@U)**2)@h
    for eps in (.01,.001):
        change=[]
        for i,j in ((0,0),(1,0),(0,1),(1,1)):
            change.append(E(i,j,eps)-E(i,j,-eps))
        print('K',k,'eps',eps,'max null below 1e-9',max(abs(change[0]),abs(change[3]),abs(change[1]+change[2]))<1.e-9,
              'paired difference %.10f slope %.9f'%(change[1]-change[0],(change[1]-change[0])/(2*eps)))
        assert abs(change[1]-change[0])>.1*eps
for k in (5,7,9):grid(k)
