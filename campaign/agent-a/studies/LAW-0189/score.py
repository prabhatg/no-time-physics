"""Process every stream separately. Unresolved jackknife replicates stay unresolved."""
import numpy as np,sys,csv
from pathlib import Path
from collections import Counter
path=Path(sys.argv[1])
np.seterr(invalid='ignore',divide='ignore')
def line(L,r,mode,half=False):
    s=np.sin(np.pi/L/(2 if half else 1))**2
    B=(1-2*s/3)**r
    E=np.arccosh(1+2*(.01+1.5*(1-B)+(.5*r*s if mode==2 else 0))/B)
    T=32 if mode==1 else 16
    t=np.arange(9)
    return (np.exp(-E*t)+np.exp(-E*(T-t)))/(.5*B*np.sinh(E)*(1-np.exp(-T*E)))
def cal(L,y):
    theory=[]
    for m in range(3):
        z=line(L,0,m)
        row=[z*z,z]
        for i in (1,2):
            g=line(L,i,m)
            row.extend([g*g,g,z*g])
        for i in (1,2):
            g=line(L,i,m,True)*(m!=2)
            row.extend([g*g,g])
        theory.extend(np.array(row).T.flatten())
    err=np.max(abs(theory-y[2:326])/(1e-12+abs(np.array(theory))))
    assert err<2e-5 and np.max(abs(y[326:]))==0,err
    return err
def means(x,B):
    q=x.reshape(-1,B,x.shape[1]).mean(axis=1)
    return np.vstack([q.mean(axis=0),(q.sum(axis=0)-q)/(len(q)-1)])
def se(v):
    a=v[1:]
    return np.sqrt((len(a)-1)*np.mean((a-a.mean())**2))
def slope(a,b):
    return np.where((a>b)&(b>0),np.log(a/b),np.nan)
def tau(x):
    v=x-x.mean()
    z=np.correlate(v,v,'full')[len(v)-1:]
    if z[0]==0:return np.nan
    s=.5
    for i in range(1,len(v)//2):
        if z[i]<=0:break
        s+=z[i]/z[0]
    return s
rows=[]
matched={}
controls=[]
def read(x,L,b,h,m,r,t,B):
    a=means(x,B)
    w=a[:,2:326].reshape(len(a),3,9,12)[:,m]
    ph=a[:,326:].reshape(len(a),4,9,2)
    k=2*np.pi/L*np.sqrt(r)
    e=slope(w[:,t],w[:,t+1])
    j=2+3*(r-1)
    p,d,o=e[:,j:j+3].T
    p0,d0=e[:,0:2].T
    def speed(y,mom,rest):return np.sqrt((y*y-rest*rest))/mom
    P=speed(p,2*k,p0)
    D=speed(d,k,d0)
    O=speed(o,k,p0)
    dK=p-2*d
    dR=p0-2*d0
    data=dict(Ep=p,Ep0=p0,Ed=d,Ed0=d0,oddE=o,vP=P,vD=D,vO=O,PD=P/D,deltaK=dK,delta0=dR,
        epsK=np.log(w[:,t,j]/w[:,t,j+1]**2),eps0=np.log(w[:,t,0]/w[:,t,1]**2))
    assert np.allclose(4*k*k*(P**2-D**2),4*(d*dK-d0*dR)+dK*dK-dR*dR,equal_nan=True) if np.isfinite(P+D).all() else True
    if m!=2:
        u=8+2*(r-1)
        H=speed(e[:,u],k,p0)
        F=speed(e[:,u+1],k/2,d0)
        data.update(vH=H,vF=F,HF=H/F,HO=H/O)
    # Off-diagonal products of distinct 8,4 or 16-record blocks, recomputed on deletion.
    blocks=x[:,2:326].reshape(-1,B,3,9,12).mean(axis=1)[:,m]
    nb=len(blocks)
    summed=np.concatenate([blocks.sum(axis=0)[None],blocks.sum(axis=0)[None]-blocks])
    power=np.concatenate([np.square(blocks).sum(axis=0)[None],np.square(blocks).sum(axis=0)[None]-blocks**2])
    size=np.r_[nb,np.repeat(nb-1,nb)][:,None,None]
    replica=(summed**2-power)/(size*(size-1))
    er=slope(replica[:,t],replica[:,t+1])
    data['vReplica']=speed(er[:,j+1],2*k,er[:,1])
    data['excess']=P-data['vReplica']
    data['driftReplica']=p-er[:,j+1]
    data['rawK']=w[:,t,j]-w[:,t,j+1]**2
    data['raw0']=w[:,t,0]-w[:,t,1]**2
    data['bendP']=slope(w[:,2,j],w[:,3,j])-slope(w[:,3,j],w[:,4,j])
    gates=['PD']
    for n in (1,2):
        g=ph[:,r-1+2*(n-1)]
        free=4*np.arcsinh(np.sqrt(r)*np.sin(np.pi*n/(2*L)))/(n*k)
        data['free'+str(n)]=np.full(len(a),free)
        for c,pol in enumerate('AB'):
            name=pol+str(n)
            f=g[:,:,c]
            y=slope(f[:,2*t],f[:,2*t+2])/(n*k)
            early=2*np.arccosh((f[:,0]+f[:,2])/(2*f[:,1]))/(n*k)
            data[name]=y
            data['early'+name]=early
            data['De'+name]=D/early
            for prefix,v in [('P',P),('D',D)]:
                data[prefix+name]=v/y
                gates.append(prefix+name)
    row=dict(beta=b,L=L,start=h,mode=m,ray=r,t=t,block=B)
    for key,v in data.items():row.update({key:v[0],key+'_se':se(v)})
    for q,keys in [('pair',['PD']),('all',gates),('early',['DeA1','DeB1'])]:
        z=np.array([abs(row[key]-1)+2*row[key+'_se'] for key in keys])
        row[q+'_defined']=int(np.isfinite(z).all())
        row[q+'_pass']=int((z<.01).all())
    if B==8:
        ident=(b,L,h,r,t)
        if m==0:matched[ident]=data
        if m==2:
            ctrl=dict(beta=b,L=L,start=h,ray=r,t=t)
            for key in ('vP','vD','PD','DeA1'):
                v=data[key]-matched[ident][key]
                ctrl[key],ctrl[key+'_se']=v[0],se(v)
            controls.append(ctrl)
    rows.append(row)
print("stream N P meanS acceptedFlux harmonic spacetimeFluxRange tau(P,S,P0,D0) relax_max calibration rephase")
for dat in sorted(path.glob('*.dat')):
    b,L,h=map(int,dat.stem.split('-'))
    y=np.loadtxt(dat)
    err=cal(L,y[0])
    x=y[1:]
    assert len(x)==(64 if L==8 else 96) and x.shape[1]==398 and np.isfinite(x).all()
    assert np.all(x[:,0]==np.arange(len(x)))
    g=float(dat.with_suffix('.check').read_text().split()[1])
    assert g<1e-7
    obs=np.loadtxt(dat.with_suffix('.obs'))
    assert np.all(obs[:,0]==4*x[:,0])
    print(dat.stem,len(x),'%.6f %.6f'%tuple(obs[:,2:4].mean(axis=0)),*(np.count_nonzero(obs[:,j]) for j in (5,6)),
         '%.3f'%np.max(np.ptp(obs[:,[10,12,13]],axis=0)),*('%.2f'%tau(v) for v in (obs[:,2],obs[:,3],x[:,26],x[:,27])),
         '%.3g %.3g %.3g'%(x[:,1].max(),err,g))
    for m in range(3):
        for r in (1,2):
            for t in (2,3):
                for B in (4,8,16):read(x,L,b,h,m,r,t,B)
assert len(rows)==432
with open('scores.csv','w') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0])
    writer.writeheader()
    for z in rows:writer.writerow({a:('%.9g'%v if isinstance(v,float) else v) for a,v in z.items()})
def stat(key,a):
    y=np.array([z[key] for z in a]);e=np.array([z[key+'_se'] for z in a])
    return '%s median %.5f err %.5f finite %d'%(key,np.nanmedian(y),np.nanmedian(e),np.isfinite(y+e).sum())
def count(a):
    return [sum(z[q+'_'+w] for z in a) for q in ('pair','all','early') for w in ('defined','pass')]
for m in (0,1,2):
    print('mode',m)
    for B in (4,8,16):
        a=[z for z in rows if z['mode']==m and z['block']==B]
        print('block',B,'defined,pass for PD/full/early',count(a))
    a=[z for z in rows if z['mode']==m and z['block']==8]
    for k in 'Ep0 Ed0 deltaK delta0 vP vD PD vO vH HF A1 B1 A2 B2 earlyA1 earlyB1 DeA1'.split():
        if k in a[0]:print(stat(k,a))
    for L in (4,6,8):
        w=[z for z in a if z['L']==L]
        print(L,count(w),*(stat(k,w) for k in ('vP','vD','PD','earlyA1')))
    print('extra',*(stat(k,a) for k in ('excess','driftReplica','rawK','raw0','bendP')))
    print('negative bend by 2 se',sum(z['bendP'] < -2*z['bendP_se'] for z in a if z['t']==2))
    for key in ('delta0','deltaK','PD','DeA1','excess','driftReplica'):
        print('nominal exclusions',key,sum(abs(z[key]-(1 if key in ('PD','DeA1') else 0))>2*z[key+'_se'] for z in a))
print('matched tilted minus nominal, paired jackknife')

assert len(controls)==48
with open('control.csv','w') as f:
    writer=csv.DictWriter(f,fieldnames=controls[0])
    writer.writeheader()
    for z in controls:writer.writerow({a:('%.9g'%v if isinstance(v,float) else v) for a,v in z.items()})
for key in ('vP','vD','PD','DeA1'):
    print(stat(key,controls),'positive by 2 se',sum(z[key]>2*z[key+'_se'] for z in controls))
