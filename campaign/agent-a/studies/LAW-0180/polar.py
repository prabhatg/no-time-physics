"""Clifford trace derivative in the thermodynamic limit, independent of eigensolvers."""
import numpy as np
from numpy.polynomial.legendre import leggauss
def solve(m,n,r,finite=False):
    a,b=leggauss(n)
    xmax=np.pi/(2-r)
    tmax=np.arcsinh(xmax/m)
    t=(a+1)*tmax/2
    k=m*np.sinh(t)
    weight=m*np.cosh(t)*b*tmax/(2*xmax)
    sy,sz=np.sin(k)[:,None],np.sin(k)[None,:]
    cy,cz=np.cos(k)[:,None],np.cos(k)[None,:]
    wt=weight[:,None]*weight[None,:]*(1 if r else .25)
    out=np.zeros(5)
    for sx,cx,dx in zip(np.sin(k),np.cos(k),weight):
        mass=m+r*(3-cx-cy-cz)
        E2=sx*sx+sy*sy+sz*sz+mass*mass
        E=np.sqrt(E2)
        v2=cx*cx+r*sx*sx
        p=sx*(cx+r*mass)
        dia=2*(sx*sx-r*mass*cx)/E
        A=2*(v2-p*p/E2)
        D=sy*(cy+r*mass)
        F=cy*cy+(r-1)*sy*sy+r*mass*cy
        Y=cy*cy+r*sy*sy
        l2=(D/E2)**2
        M=(F/E2-l2)/2
        A2=(v2*(F-2*Y)-2*(p*r*sx*cy-r*sx*sx*sy*sy))/E2-(2*M-l2)*(A-v2)
        terms=[dia-A/E,A/(4*E**3),(M*A-A2)/(4*E)]
        if finite:
            for q in (.25*m,.125*m):
                h=q/2
                yp,ym=np.sin(k[:,None]+h),np.sin(k[:,None]-h)
                bp,bm=[m+r*(3-cx-cz-np.cos(k[:,None]+u)) for u in (h,-h)]
                ep,em=[np.sqrt(sx*sx+y*y+sz*sz+B*B) for B,y in [(bp,yp),(bm,ym)]]
                dot=sx*sx+yp*ym+sz*sz+bp*bm
                Aq=v2+(v2*dot-2*sx*sx*(cx+r*bp)*(cx+r*bm))/(ep*em)
                terms.append((A/E-2*Aq/(ep+em))/(4*np.sin(h)**2))
        for j,g in enumerate(terms):out[j]+=dx*(wt*g).sum()
    return out
if __name__=='__main__':
    for r in (1,0):
        old=None
        for m in (1.6,.8,.4,.2,.1,.05,.01,.001,.0001,1e-6,1e-8):
            n=64 if m>=1e-4 else 104
            finite=m>=.001
            prior=solve(m,n-16,r)
            row=solve(m,n,r,finite)
            err=max(abs(row[:3]-prior[:3]))
            w,I,K,f,g=row
            c=np.sqrt(K/I)
            print('Wilson' if r else 'staggered',m,n,'K0 %.2g I %.11g K %.11g c %.11g D %.8g ring %.9g grid %.2g'%(w,I,K,c,K-I,np.sqrt((K+.125)/(I+.5)),err))
            if finite:print(' q=.25m .125m extrap %.11g %.11g %.11g'%(f,g,(4*g-f)/3))
            if old is not None:
                print(' per Dirac slopes %.9f %.9f'%tuple((row[1:3]-old[1:3])/(np.log(pm/m)*(2-r))))
            old=row
            pm=m
            assert err<1e-9 and abs(w)<1e-10 and I>0 and K>0
            assert (K-I)*(2*r-1)>0
            if finite:assert abs((4*g-f)/3-K)<1.0e-6
        assert max(abs((solve(1e-8,104,r)[1:3]-solve(1e-6,104,r)[1:3])/np.log(100)/(2-r)-1/(6*np.pi**2)))<2e-7
