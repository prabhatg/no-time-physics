from refine import polished
from scalar import *
from pathlib import Path
def evaluate(args,N,ds,controls=False):
    R,raw=table(*args)
    rad=reduce(R,raw)
    K=regular(*args)
    w=Cheb([.5,.5])
    t,a=polished(N)
    X=2*t*t-1;T=t[:,None]
    weight=a[:,None]*a*(1-T)*T**3
    z=g*T**4*(1-t*t)**2
    area=4*pi*t*t
    shear=np.stack([(B+4*w*B.deriv())(X) for B in K])
    pol=np.array([[A(X) for A,_,_ in row] for row in rad])
    d0=np.array([[d for _,d,_ in row] for row in rad])
    vs=[[1,-9,16,-8],list(map(float,opt(192,True)[0]))]
    mu,gw=GL(16)
    rows=[]
    for rho in ds:
        mask,U=evalWeights(rho*z,vs)
        W,D,E=U.transpose(1,0,2)
        scale=-4*rho**1.5/np.sqrt(6)
        wt=weight[mask]*scale
        for q in range(9):
            h=(t*q)**2/32-1
            A=(W*24*ch.chebval(h,shear).T[mask])@wt
            out=[]
            for i in range(2):
                obs=ch.chebval(h,pol[i]).T[mask]
                der=np.broadcast_to(ch.chebval(h,d0[i])[:,None],z.shape)[mask]
                out.append(24*(W*obs+D*der)@wt)
            out=np.array(out)
            if controls and q in (0,1,4,8):
                # Raw cone displacement plus unintegrated derivatives, at small D.
                direct=[]
                for i in range(2):
                    V,U2=[ch.chebgrid2d(X,h,P).T for P in raw[i]]
                    U2=U2*(1-t*t)**2
                    direct.append((D[0].reshape(z.shape)*V/(z/T**4)+.5*E[0].reshape(z.shape)*U2/(z/T**4)**2).ravel()@(wt*np.broadcast_to(area,z.shape).ravel())+
                                  scale*vs[0][0]*np.sum(weight*R((t*q)**2)[i][:,None]))
                err=abs(np.array(direct)-out[:,0]).max()
                print('direct',rho,q,'%.6g'%err)
                assert err<1e-5
            if not q:
                zero=out
                hom=np.array([W+3*D+E,-2*W-4*D-E])@(wt*np.broadcast_to(area,z.shape)[mask])
                err=abs(zero-hom).max()
                print('homogeneous',rho,'%.7g'%err,flush=True)
                if controls:assert err<1e-5
                continue
            y=(q*T*t)[:,:,None]**2*mu**2/4
            F=form(y,y+(q*T)[:,:,None]**2*(1-t*t)[:,None]/4)
            C=np.cos(np.sqrt(y))
            xx,yy,zz=[(area*((p-1)@gw))[mask] for p in (C*C,C*F,F*F)]
            B=((16*W*xx+16*D*yy+4*E*zz)@wt)/(1.5*q*q)
            A/=(-q*q/2)
            N,M=(out-zero)*2/q**2
            k=np.array([0.75*B-2*M+N,0.75*B-N,0.75*B+N+2*M])
            for i,L in enumerate([4,192]):
                rows.append([rho,L,q,A[i],B[i],*k[:,i]])
    return np.array(rows)
if __name__=='__main__':
    evaluate((22,20,16),96,[16,256],True)
    for j,(params,n) in enumerate([((22,20,16),680),((26,25,19),792)]):
        print('resolution',params,n,flush=True)
        X=evaluate(params,n,[65536,262144])
        np.savetxt('matrix%d.dat'%n,X,fmt='%.12g')
        if j:print('drift by column',np.max(abs(X-Y),axis=0))
        Y=X
