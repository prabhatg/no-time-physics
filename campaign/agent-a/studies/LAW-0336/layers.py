import sympy as S
import numpy as np
from improve import rule,form,regular,Cheb,ch,pi,c,sqrt
def opt(K,extra=False):
    rows=[]
    for p in [S.Rational(1,2),S.Integer(1),S.Rational(3,2),S.Integer(2)]+([S.Rational(5,2)] if extra else []):
        a,b=[S.Integer(1)],[S.Integer(0)]
        for i in range(1,K):
            b.append((a[-1]+b[-1]*(p+i-1))/i)
            a.append(a[-1]*(p+i-1)/i)
        if p==1:bulk=S.Matrix([b])
        rows.append(a)
        if 1<p<=2:rows.append(b)
    A=S.Matrix(rows)
    target=S.Matrix([0,0,0,-S.Rational(2,3),0,0]+([0] if extra else []))
    mult=(A*A.T).inv()*target
    v=A.T*mult
    assert A*v==target and (v.T*v)[0]==(mult.T*target)[0]
    return v,3*(bulk*v)[0],v.dot(v)
def extend(v):
    return [(4+2*i)*x-2*i*(v[i-1] if i else 0) for i,x in enumerate(v+[0])]
def config():
    o=[1,-9,16,-8]
    ext=extend(o)
    dbl=extend(ext)
    assert list(opt(6)[0])==dbl
    print('double',dbl)
    out=[o,ext]
    with open('layers.rat','w') as h:
        for k in (6,12,24,48,96):
            v,s,cost=opt(k)
            print(k,'element %.9g cost %.10g'%(s,cost),'below',bool(cost<402))
            h.write(str(k)+' '+str(s)+' '+' '.join(map(str,v))+'\n')
            out.append(list(map(float,v)))
    return out
def evalWeights(z,vs):
    # e^-z times z^n/n! by positive recurrence. Skip points with z>700.
    i=z<=700
    x=z[i]
    p=np.exp(-x)
    weights=np.zeros((len(vs),3,len(x)))
    allv=np.zeros((len(vs),len(vs[-1])+2))
    for j,v in enumerate(vs):allv[j,:len(v)]=v
    for start in range(0,len(x),8192):
        sl=slice(start,start+8192)
        X=x[sl]
        P=np.empty((allv.shape[1]-2,len(X)))
        P[0]=p[sl]
        for n in range(1,len(P)):P[n]=P[n-1]*X/n
        weights[:,0,sl]=allv[:,:-2]@P
        weights[:,1,sl]=(np.diff(allv)[:,:-1]@P)*X
        weights[:,2,sl]=(np.diff(allv,n=2)@P)*(X*X)
    return i,weights
def grid(N,vs,rho=65536,qs=(1,2,4,8)):
    K=regular(22,19,17)
    w=Cheb([.5,.5])
    t,a=rule(N)
    T=t[:,None];v=t[None,:];r=T*v
    R=np.stack([(B+4*w*B.deriv())(2*t*t-1) for B in K])
    B0=(T*T-r*r)[:,:,None]
    mu,g=rule(16)
    rz=(r[:,:,None]*mu)**2
    mask,U=evalWeights(c*rho*(T*T-r*r)**2,vs)
    measure=-4*rho**1.5/sqrt(6)*(T**3*(1-T)*a[:,None]*a)[mask]
    W,D,E=U.transpose(1,0,2)
    ans=[]
    for q in qs:
        tt=24*ch.chebval((q*t)**2/32-1,R).T[mask]
        y=rz*q*q/4
        C=np.cos(np.sqrt(y));f=form(y,y+q*q*B0/4)
        x,b,d=[(v*v*4*pi*np.sum(i*g,axis=2))[mask] for i in (16*(C*C-1),16*(C*f-1),4*(f*f-1))]
        A=(W*tt)@measure/(-q*q/2)
        B=(W*x+D*b+E*d)@measure/(1.5*q*q)
        ans.append(np.c_[A,B])
    return np.array(ans).transpose(1,0,2)
if __name__=='__main__':
    v=config()
    X=grid(320,v);Y=grid(512,v)
    print('max grid change',abs(X-Y).max())
    for m,y in zip(v,Y):
        print('layers',len(m),'max error split pass',abs(y-1).max(),abs(y[:,0]-y[:,1]).max(),max(abs(y-1).max(),abs(y[:,0]-y[:,1]).max())<.05)
    np.savetxt('layers.dat',np.array([[len(s),q,*pair] for s,z in zip(v,Y) for q,pair in zip([1,2,4,8],z)]),fmt='%.11g')
