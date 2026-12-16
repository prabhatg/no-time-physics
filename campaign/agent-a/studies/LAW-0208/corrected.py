from measure import *
def resolved(L,spec,n):
 if L.f==1:return measure(L,spec,n)
 pts,atoms=spec
 fine=[(a,b) for a,b in pts if a!=1e-12]
 end=pts[0][1]
 t,p=measure(L,(fine,atoms),n)
 x,w=roots_legendre(n)
 X=np.linspace(0,np.sqrt(np.log(end/float(a0))),25)
 r=(X[1:]+X[:-1])[:,None]/2+np.diff(X)[:,None]*x/2
 s=float(a0)*np.exp(r*r);v=np.sqrt(-np.expm1(-r*r))
 ds=s*r*w*np.diff(X)[:,None]
 u,j=realimag(L,s.ravel())
 # Only Im changes appreciably at the light threshold. Real inverse
 # correction O(s log(s/a)) in the region of this replacement.
 j=j*v.ravel()
 return np.r_[t,s.ravel()],np.r_[p,ds.ravel()*j/(u*u+(np.pi*j)**2)]
def test():
 for j in (2,4):
  for f in ('.5','.1','.01','0'):
   L=Line(j,f);spec=setup(L)
   for k in (12,24,48):
    t,p=resolved(L,spec,k)
    def D(Q):return float(L.C)+(p/(t+Q)).sum()
    a=max(abs(D(Q)/float(L.D(Q))-1) for Q in (0,.25,1,4,16))
    b=abs(p.sum()/float(L.mass)-1)
    c=abs((p/t**2).sum()/float(1/L.h**2+1/A(16))-1)
    print(j,f,k,'%.4g %.4g %.6g'%(a,b,c))
    if k==48:
     assert max(a,b,c)<.01
     coef=float(12*L.co*16*L.soft**2)
     for R in [10,100,1000,1e4,1e6,1e12,1e18,1e23,1e24]:
      val=R**4*(np.exp(-R*np.sqrt(t))*p).sum()
      print("tail","%.0e"%R,'%.8g %.8g'%(val,val/coef))
if __name__=='__main__':test()
