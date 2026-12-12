"""Kinetic emission in a flat universe. Scalar modes in conformal Newtonian gauge."""
import numpy as np, csv
from mechanics import A0,s,a as R,m0,writer
from concurrent.futures import ProcessPoolExecutor
def solve(q,alpha,k,mode,N,L,steps,initial=.017586596206280933):
    h=q/(A0*s(R,m0))
    mass=np.sqrt(1-2*h)
    if mode=='fluid':L=1
    dust=mode=='dust'
    x=h*np.exp(np.linspace(0,np.log(100),N+1))
    # A homogeneous occupation per node, two moments (weight and shift)
    # per angular order, plus the photon intensity hierarchy.
    if dust:
        x=np.array([1.])
        mass=1-h
    size=10+L+1+(len(x)*(1+2*(L+1)) if not dust else 3)
    y=np.zeros(size)
    t=1+initial
    ad=-(2*t+2*k*k/3)/(initial+4/3)
    j=2*k*np.sqrt(t)/(3*(initial+4/3))
    y[:10]=[1,initial,1,0,ad*initial,j*initial,ad*4/3,j*4/3,ad,j]
    l=np.arange(1,L)
    left,right=l/(2*l+1),(l+1)/(2*l+1)
    def parts(y):
        return y[:10],y[10:11+L],y[11+L:].reshape(-1,len(x))
    def dynamics(loga,y,read=False):
        a=np.exp(loga)
        (phi,X,B,P,dX,jX,dB,jB,cold,speed),F,Y=parts(y)
        if dust:
            rho,drho,jd=Y[:,0]
            shear=press=0.
        else:
            G=Y[0];A,H=Y[1:].reshape(2,L+1,-1)
            E=np.sqrt(x*x+(mass*a)**2)
            v=x/E
            rho=E@G
            press=(x*v)@G/3
            drho=E@A[0]+v@H[0]
            jd=x@A[1]+H[1].sum()
            shear=0. if L==1 else (x*v)@A[2]+(2*v-v**3)@H[2]
        r2=X+B+P+rho
        r=np.sqrt(r2);W=k*a/r;rate=a*a/(1024*r)
        mom=jX+jB+F[1]+jd
        psi=phi if L==1 else phi-3*(F[2]+shear)/(k*a)**2
        dp=1.5*mom/(k*a*r)-psi
        if read:
            con=((k*a)**2*phi+1.5*(dX+dB+F[0]+drho)+4.5*r*mom/(k*a))/r2
            return [a,phi,psi,cold,X,B,P,rho,press,con,min(X,B,P,min(Y[0])),r2,X+rho-3*press]
        z=np.empty_like(y)
        U,J,Z=parts(z)
        emit=rate*(dX+X*psi);absorb=alpha*rate*(F[0]+P*psi)
        U[:]=[dp,X*(1-rate),alpha*rate*P,rate*(h*X-alpha*P),
             dX+3*X*dp-W*jX-emit,X*psi*W-rate*jX,
             4*B*dp-W*jB+absorb,W*(dB+4*B*psi)/3+alpha*rate*F[1],
             -W*speed+3*dp,W*psi-speed]
        J[0]=4*dp*P-W*F[1]+h*emit-absorb
        J[1]=W*(F[0]+4*psi*P-(0 if L==1 else 2*F[2]))/3+rate*(h*jX-alpha*F[1])
        if L>1:
            J[2:L]=W*(left[1:]*F[1:L-1]-right[1:]*F[3:])-alpha*rate*F[2:L]
            J[L]=W*left[-1]*0+W*L/(2*L+1)*F[L-1]-alpha*rate*F[L]
        if dust:
            Z[:,0]=[rho+rate*X*(1-h),drho+3*rho*dp-W*jd+(1-h)*emit,
                     rho*W*psi+rate*(1-h)*jX]
        else:
            i=min(N-1,int(loga*N/np.log(100)))
            frac=np.clip((a*(1-h)-E[i])/(E[i+1]-E[i]),0.,1.)
            inj=Z[0];inj.fill(0.)
            inj[i:i+2]=[1-frac,frac]
            inj*=rate/a
            DA,DH=Z[1:].reshape(2,L+1,-1)
            # Weak representation A delta - H delta'. Multiplication by v
            # contributes both v*A and v' * H to the delta coefficient.
            def stream(incoming,out):
                out[0]=-incoming[1]
                if L>1:
                    out[1:L]=left[:,None]*incoming[:L-1]-right[:,None]*incoming[2:]
                out[L]=L/(2*L+1)*incoming[L-1]
            stream(W*(v*A+((1-v*v)/E)*H),DA)
            stream((W*v)*H,DH)
            DA[0]+=3*dp*G+inj*(dX+X*psi)
            DH[0]+=x*dp*G
            push=W*psi*G
            boost=push+inj*jX
            DA[1]+=((2*E/x)*boost+v*push)/3
            DH[1]+=E*boost/3
            inj*=X
        return z
    dt=np.log(100)/steps;out=[]
    for i in range(steps+1):
        t=i*dt
        out.append(dynamics(t,y,True))
        if i==steps:break
        d1=dynamics(t,y)
        d2=dynamics(t+dt/2,y+dt*d1/2)
        d3=dynamics(t+dt/2,y+dt*d2/2)
        d4=dynamics(t+dt,y+dt*d3)
        y+=dt/6*(d1+2*d2+2*d3+d4)
    data=np.array(out)
    from scipy.integrate import simpson
    work=abs(simpson(data[:,-1],dx=dt)-(data[-1,-2]-data[0,-2]))/data[-1,-2]
    return data,work,size
def case(p):
    lo=solve(*p,48,32,384)[0]
    hi,work,size=solve(*p,96,56,768)
    row=[*p,size,max(abs(hi[:,1]-hi[:,2])),hi[-1,3],hi[-1,-2],max(abs(hi[:,9])),
         max(abs(lo[:,3]-hi[::2,3])/np.maximum(1,abs(hi[::2,3]))),min(hi[:,10]),work]
    return row,hi[::12,:]
if __name__=='__main__':
    control=solve(.05,0,.02,'fluid',48,32,768,0.)[0]
    z=control[:,0]*.02/np.sqrt(3)
    print('no source potential',max(abs(control[:,1]-3*(np.sin(z)-z*np.cos(z))/z**3)),flush=True)
    jobs=[(q,alpha,k,mode) for q in [.05,.1,.15,.30] for alpha in [0,1] for k in [.02,.08,.2] for mode in ['kinetic','fluid','dust']]
    with ProcessPoolExecutor(4) as pool,open('transfer.csv','w') as file,open('sky.csv','w') as fp:
        out=writer(file,'q alpha k kind dimension slip tracer energy constraint refine minimum work')
        hist=writer(fp,'q alpha k kind a phi psi cold parent bath beam daughter pressure constraint minimum energy work_rate')
        for row,points in pool.map(case,jobs):
            print(*row,flush=True)
            out.writerow(row)
            for t in points:hist.writerow([*row[:4],*t])
