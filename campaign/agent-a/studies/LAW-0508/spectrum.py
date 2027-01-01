"""Retrospective projections with fixed source loss. Units eV, c=1."""
from record import np,me,mp,Q,alpha,lam,p0,G,pi,sqrt,hypot,roots_legendre,brentq,norm
a0=(1-lam**2)/(1+3*lam**2)
sa=8*lam/(1+3*lam**2)**2*hypot(.00045,.00033)
crit=norm.isf(.025/48)
print('PERKEO a %.9f SE %.9f critical %.7f'%(a0,sa,crit))
def nodes(n,lo,hi):
    x,w=roots_legendre(n)
    return lo+(hi-lo)*((x+1)/2),w/2*(hi-lo)
def fermi(b):
    z=2*pi*alpha/b
    return z/(-np.expm1(-z))
def fit(R,Y,axis):
    # R and Y each have two columns independent of a and multiplying a.
    def projected(a):
        data=Y[...,0]+a*Y[...,1]
        def score(t):
            pred=R[...,0]+t*R[...,1]
            scale=data.sum(axis,keepdims=True)/pred.sum(axis,keepdims=True)
            return ((data/pred-scale)*R[...,1]).sum()
        return brentq(score,-.6,.6,xtol=1e-14)
    est=projected(a0)
    return est,(projected(a0+sa)-projected(a0-sa))/2
def test(label,res,target,err):
    for name,(t,u) in [('ordinary',(a0,sa)),('veto',res)]:
        s=hypot(err,u)
        z=(target-t)/s
        print(label,name,'a %.9f shift %.9f se %.9f z %.6f logL %.6f adj %.5g goal %.8f'%(t,t-a0,s,z,-.5*z*z,min(1,48*norm.sf(abs(z))),abs(t-a0)/(crit+norm.ppf(.9))))
def spect(n,barriers,r,coul=True,angular=True):
    out=[]
    delta=Q+me
    end=sqrt(delta**2-me**2)
    for U in barriers:
        low=sqrt(2*mp*U)
        cut=min(end,low/sqrt(1-r))
        vals=np.zeros((2,2))
        for bot,top in [(low,cut),(cut,end)]:
            if bot>=top:continue
            k,w=nodes(n,bot,top)
            # At fixed recoil k, integrate E from the two collinear endpoints.
            en=lambda t:(t+me*me/t)/2
            E,W=nodes(n,en(delta-k[:,None]),en(delta+k[:,None]))
            p2=E*E-me*me
            q=delta-E
            H=W*E*q
            if coul:H*=fermi(np.sqrt(p2)/E)
            bu=(k[:,None]**2-p2-q*q)/(2*q*E)
            R=(w*k)[:,None]*np.stack([H.sum(1),(H*bu).sum(1)],1)
            u=np.sqrt(np.clip(1-(1-(low/k)**2)/r,0,1)) if r else k*0
            x=k/p0
            loss=(G(x)-G(x*u))/x if angular else (1-u)*G(x)/x
            vals[0]+=(R*(1-u)[:,None]).sum(0)
            vals[1]+=(R*(1-u-loss)[:,None]).sum(0)
        out.append(vals)
    R,Y=np.array(out).transpose(1,0,2)
    return fit(R,Y,0)
grid=np.arange(50,701,50)
toy=np.arange(50,401,25)
for n in [32,64,128]:
    asp=spect(n,grid,.2)
    print('pitch n',n,'a %.9f'%asp[0])
test('aSPECT',asp,-.10402,.00082)
for desc,b,r,c,ang in [('B-step',toy,0,False,True),('B-pitch',toy,.2,True,True),
          ('average-first',grid,.2,True,False),('step',grid,0,True,True),
          ('narrow',np.arange(50,601,50),.2,True,True),('wide',np.arange(50,726,25),.2,True,True)]:
    print(desc,'%.9f'%spect(96,b,r,c,ang)[0])
def corn(n,nt,scale=1.,lo=100,hi=380,binwidth=10):
    # Disk e transverse, disk of sum e+nu transverse, opposing longitudinal solutions.
    Ecut,Pcut=np.array([.0275,.040])*299792458*.0363/2*scale
    x,w=nodes(n,0,1)
    e=Ecut*np.sqrt(x[:,None,None])
    h=Pcut*np.sqrt(x[None,:,None])
    eh=e*h*np.cos(pi*x[None,None,:])
    nu2=e**2+h**2-2*eh
    wt=w[:,None,None]*w[None,:,None]*w[None,None,:]
    # Common factors of cut sizes cancel. nT nodes per bin.
    out=[]
    for bottom in range(lo,hi,binwidth):
        vals=np.zeros((2,2,2))
        for T,dT in zip(*nodes(nt,bottom*1000,(bottom+binwidth)*1000)):
            E=T+me
            p=sqrt(T*(2*me+T))
            q=Q-T
            ez=np.sqrt(p*p-e*e)
            nz=np.sqrt(q*q-nu2)
            H=dT*wt*E*q*fermi(p/E)/(ez*nz)
            for j,sgn in enumerate((1,-1)):
                k=ez+sgn*nz
                b=(eh-e*e+sgn*ez*nz)/(E*q)
                L=(1+(k/p0)**2)**-4
                for l,M in enumerate([H,H*(1-L)]):
                    vals[l,j]+=[M.sum(),(M*b).sum()]
        out.append(vals)
    R,Y=np.array(out).transpose(1,0,2,3)
    x=R[...,0]+a0*R[...,1]
    y=Y[...,0]+a0*Y[...,1]
    frac=1-y/x
    if n==24 and nt==12:
        for i,row in enumerate(frac):
            print('band',lo+binwidth*i,'parallel %.7g opposite %.7g'%tuple(row))
    if n==24 and nt==12:
        t=np.arange(lo,hi,binwidth)
        for sigma in [15,30,50]:
            # Gaussian bin migration conditional on true energy in the window.
            q=(t[:,None]-t[None,:])/sigma
            M=norm.cdf(q+.5*binwidth/sigma)-norm.cdf(q-.5*binwidth/sigma)
            u=M@x
            v=M@y
            print("migration",sigma,"a %.9f peak %.7f"%(fit(np.einsum('ij,jkl->ikl',M,R),np.einsum('ij,jkl->ikl',M,Y),1)[0],(1-v[:,1]/u[:,1]).max()))
    return fit(R,Y,1),1-y.sum()/x.sum(),frac[:,1].max()
for n,nt in [(12,8),(18,10),(24,12),(32,16)]:
    ac,l,peak=corn(n,nt)
    print('disk',n,nt,'a %.9f loss %.8f peak %.8f'%(ac[0],l,peak))
test('aCORN',ac,-.10782,hypot(.00124,.00133))
for scale in [.0001,.6,.9,1.05]:
    print('radius',scale,'a %.9f'%corn(16,12,scale)[0][0])
for lo,hi in [(100,190),(190,280),(280,380)]:
    print('region',lo,hi,'a %.9f'%corn(18,10,1,lo,hi)[0][0])
for T,s,cap in [(887.7,2.3,.290),(888.1,2.,.5)]:
    low=T-cap
    print('residual',T,'minimum %.7g se %.7g z %.6f'%(1-877.8/low,hypot(.3/low,s*877.8/low**2),(low-877.8)/hypot(.3,s)))

    for loss in [0,.0053583419215]:
        z=(low-877.8/(1-loss))/hypot(s,.3/(1-loss))
        print('adjusted residual z %.7g p24 %.6g'%(z,min(1,48*norm.sf(abs(z)))))
    print('common invisible after shift z %.7g'%((877.2-low)/hypot(s,hypot(1.7,4.))))
