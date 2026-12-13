"""Stationary nearest-neighbor twisted ring. Both traveling directions retained."""
import ring,report,recurrence
from ring import np,pi,fraction,mask,bits,comb,h,times,kernel
import multiprocessing
from pathlib import Path
def product(z,V,L,need=False):
    s=(z[None,:]-V[:,None])/L
    angle=np.arcsin(s)
    t=fraction[:,None]*L*angle
    co=np.cos(t);si=np.sin(t)/np.sqrt(1-s*s)
    # transfer matrix per even segment acts on (psi_j,psi_(j-1))
    a,b,c,d=1.,0.,0.,1.
    layers=[]
    for k in range(4):
        r=co[k]-s[k]*si[k];other=co[k]+s[k]*si[k]
        w=1j*si[k]
        a,b,c,d=r*a+w*c,r*b+w*d,w*a+other*c,w*b+other*d
        if need:layers.append((a,b,c,d))
    if need:return layers,angle
    return (a+d).real/2
def waves(L,E,M,p):
    V=(E-E[0])*ring.T/h
    # trace = 0 enforces the twist i. Both signs of group velocity occur.
    center=fraction@(L*np.arcsin(-V/L))
    target=(np.arange(-2*M,2*M)+np.rint(center/pi)+.5)*pi
    z=(target-center)/(fraction@(1/np.sqrt(1-(V/L)**2)))
    if L<=1024:z=L*np.sin(z/L)
    for j in range(10):
        val=product(z,V,L)
        if abs(val).max()<1e-9:break
        deriv=(product(z+.0005,V,L)-product(z-.0005,V,L))/.001
        z-=val/deriv
    assert max(abs(val))<1e-8 and min(np.diff(z))>2.8 and np.max(abs(z))<L/2
    layers,al=product(z,V,L,True)
    a,b,c,d=layers[-1]
    X=np.where(abs(b)>abs(c),b,1j-d)
    Y=np.where(abs(b)>abs(c),1j-a,c)
    assert np.max(abs(a*X+b*Y-1j*X)+abs(c*X+d*Y-1j*Y))<1e-7
    left=np.vstack([X,*[a*X+b*Y for a,b,c,d in layers[:-1]]])
    prev=np.vstack([Y,*[c*X+d*Y for a,b,c,d in layers[:-1]]])
    # psi_j=forward exp(i*j*al)+backward exp(i*j*(pi-al))
    forward=(prev+np.exp(1j*al)*left)/(2*np.cos(al))
    back=left-forward
    F=fraction[:,None]
    norm=(F*(abs(forward)**2+abs(back)**2)+
          2*(forward*back.conj()*kernel((2*al-pi)*L,F,L)*np.exp(-1j*(al-pi/2))).real).sum(axis=0)
    w=np.hstack([al,pi-al])*L
    B=np.hstack([forward,back])*np.exp(-.5j*w/L)/np.tile(np.sqrt(norm),2)
    f=fraction[0]
    coef=np.array([(-1.)**r*comb(p,r+p//2) for r in range(-p//2,p//2+1)])
    coef/=np.sqrt(f*comb(2*p,p))
    c=np.sum((B[0].conj()*(coef@kernel(2*pi*np.arange(-p//2,p//2+1)[:,None]/f-w[0],f,L))).reshape(2,-1),axis=0)
    phase=np.exp(-1j*times[:,None]*(z+E[0]*ring.T/h))
    D=np.tile(phase*c,(1,2))
    return w,B,D,phase@(abs(c)**2),z,c
def block(args):
    L,k,M,p=args
    recurrence.fix(recurrence.design(.75))
    E=ring.mass(.02,10,.75,k)
    sp=[waves(L,E[i^mask],M,p) for i in bits]
    w,B,D,A,z,c=[np.stack(x) for x in zip(*sp)]
    G=np.zeros((4,4,4),complex);P=np.zeros((4,3,4))
    for r,F in enumerate(fraction):
        U=D*B[:,r,None,:]
        for i in range(4):
            for j in range(i+1):
                K=kernel(w[i,r,:,None]-w[j,r],F,L)
                if i==j:
                    P[i,:,r]=np.sum((U[i]@K)*U[i].conj(),axis=1).real
                    G[r,i,i]=P[i,2,r]
                else:
                    G[r,i,j]=U[i,-1]@K@U[j,-1].conj()
                    G[r,j,i]=G[r,i,j].conj()
    prob=abs(c)**2
    r=1-prob.sum(axis=1)
    assert abs(P.sum(axis=2)-1+r[:,None]).max()<1e-7 and abs(r).max()<1e-7,(L,k,r)
    mom=np.stack([np.sum(prob*z**a,axis=1) for a in [1,2]],axis=1)
    return E,G,P,A[:,-1],r,mom,z,c
def run():
    recurrence.fix(recurrence.design(.75))
    f,w=ring.sheet('local','name L N power active C negativity first middle end packet original ground common avg common_avg partial full phase Xre Xim Yre Yim purity tag max_deficit energy sigma floor_shift sigma_motion')
    g,v=ring.sheet('local_state','name L N power active '+' '.join('rho'+str(i)+t for i in range(16) for t in ['re','im']))
    a,put=ring.sheet('local_sectors','L k xy first middle final packet_re packet_im deficit mean_sc second_sc')
    b,write=ring.sheet('local_modes','L xy mode z c_re c_im')
    def result(row):
        row[-2]=row[1]*h/ring.T
        w(row)
    Path('temp').mkdir(exist_ok=True)
    with multiprocessing.Pool(5) as pool:
        for exponent in [21,22,24,26]:
            L=2**exponent
            name='local'+str(exponent)
            cfg=(name,L,.02,10,.75,1,'flip',33,24,16)
            data=pool.map(block,[(L,k,24,16) for k in range(-16,18)])
            for k,(_,G,P,A,r,mom,z,c) in enumerate(data,-16):
                for i in bits:
                    put([L,k,i,P[i,0,1],P[i,1,2],P[i,2,0],A[i].real,A[i].imag,r[i],*mom[i]])
                    if k==0:
                        for j in range(z.shape[1]):write([L,i,j,z[i,j],c[i,j].real,c[i,j].imag])
            np.savez('temp/'+name+'.npz',**{a:np.array(t) for a,t in zip('EGPArm',zip(*data))})
            report.evaluate(cfg,result,v)
            f.flush()
            print(name,flush=True)
    for file in (a,b,f,g):file.close()
if __name__=='__main__':run()
