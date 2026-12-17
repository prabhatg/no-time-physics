import numpy as np
from scipy.ndimage import gaussian_filter,maximum_filter
from scipy.fft import fftn
def measure(snaps,L,raw,start,dt,name):
    n=snaps.shape[-1];d=L/n
    q=2*np.pi*np.fft.fftfreq(n,d)
    u=np.array(np.meshgrid(q,q,q,indexing='ij'))
    k=np.sqrt((u*u).sum(axis=0))
    # Transverse polarization basis for each nonzero comoving Fourier vector.
    idx=(k>0)&(k*d<2.5)
    k=k[idx];v=u[:,idx]/k
    a=np.roll(v,1,axis=0)-v.mean(axis=0)
    a[:]=0
    j=np.argmin(abs(v),axis=0);a[j,np.arange(len(j))]=1
    a-=np.sum(a*v,axis=0)*v;a/=np.linalg.norm(a,axis=0)
    b=np.cross(a.T,v.T).T
    coef=[]
    for i in range(3):
        for r in range(i,3):
            coef.append(np.array([a[i]*a[r]-b[i]*b[r],a[i]*b[r]+a[r]*b[i]])*((1 if i==r else 2)/np.sqrt(2)))
    coeff=np.array(coef)
    mode=np.zeros((3,2,len(k)),complex)
    step=dt
    blocks=[];acc=np.zeros((n,n,n));count=0
    for j,(x,y,p,r) in enumerate(snaps):
        t=start+dt*j
        U=(1-(x*x+y*y)**2)**2+16*(p*p+r*r)
        grad=[]
        for i in range(3):
            fx=np.roll(x,-1,axis=i);fy=np.roll(y,-1,axis=i)
            G=(fx-x)**2+(fy-y)**2
            U+=8*(G+np.roll(G,1,axis=i))/d**2
            grad.append(((fx-np.roll(x,1,axis=i))/(2*d),(fy-np.roll(y,1,axis=i))/(2*d)))
        acc+=U;count+=1
        if count==round(10/dt):
            blocks.append(gaussian_filter(acc/count,.75/d,mode='wrap'))
            acc*=0;count=0
        if t<start+20:continue
        stress=[]
        for i,(gx,gy) in enumerate(grad):
            for hx,hy in grad[i:]:
                stress.append(fftn(gx*hx+gy*hy,norm='forward')[idx])
        pol=np.einsum('abk,ak->bk',coeff,np.array(stress))
        phase=step*np.exp(1j*k*t)
        edge=min(t-start-20,(len(snaps)-j-1)*dt)
        def taper(z):return np.sin(.5*np.pi*min(1,edge/z))**2
        win=np.array([taper(20),taper(40),.5 if edge==0 else 1.])
        mode+=win[:,None,None]*phase*pol
    power=16*.938272/2.435e18*np.sum(abs(mode)**2,axis=1)
    edges=np.exp(np.arange(-8,6)*.25)
    rows=[]
    for lo,hi in zip(edges,edges[1:]):
        mask=(lo<=k)&(k<hi)
        if hi*d>2.5:continue
        rows.append([lo,hi,mask.sum(),*power[:,mask].sum(axis=1)])
    np.savetxt(name+'.gw',rows,fmt='%.7g',header='lo hi count taper20 taper40 abrupt')
    blocks=np.array(blocks)
    rows=[]
    for j,b in enumerate(blocks):
        mid=start+10*j+5
        level=b/b.mean()
        cells=(maximum_filter(level,size=2*round(2/d)+1,mode='wrap')==level)&(level>=3)
        entry=[mid,cells.sum(),level.max()]
        for cutoff in (2,3,5):
            m=level>=cutoff
            keep=m.copy()
            if j>=2:
                for older in blocks[j-2:j]:keep&=(older>=cutoff*older.mean())
            else:keep[:]=False
            entry.extend([np.mean(m),np.mean(m*level),np.mean(keep*level)])
        rows.append(entry)
    np.savetxt(name+'.masks',rows,fmt='%.7g',header='time peaks3 max volume2 energy2 persist2 volume3 energy3 persist3 volume5 energy5 persist5')
    np.savetxt(name+'.slice',blocks[-1].mean(axis=0),fmt='%.6g')
