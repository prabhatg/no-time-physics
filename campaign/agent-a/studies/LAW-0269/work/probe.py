from launch import *
from scipy.fft import fftn
root=Path(os.environ['TMPDIR'])/'wt269'
def polar(u,d):
    x,y,p,q=u
    r=np.hypot(x,y);z=(x+1j*y)/r
    v=(x*p+y*q)/r;w=(x*q-y*p)/r
    D=np.zeros_like(x);J=w*w/r;B=D.copy()
    for j in range(3):
        R=np.roll(r,1,j)
        a=(1-(z*np.roll(z,1,j).conj()).real)/d**2
        J-=a*R+np.roll(a*r,-1,j)
        D+=((r-R)/d)**2
        B+=2*a*r*R
    K=16*np.mean(v*v);D=16*D.mean();V=np.mean((1-r**4)**2)
    A=16*np.mean(w*w);B*=16
    E=K+D+V
    total=E+A+B.mean()
    return r,z,v,w,J,np.array([E,total,32*np.mean(v*J),K,D,V,A,B.mean(),np.mean(r*w),np.mean((r-x)*(r**6-r**2)),np.mean(1-r**8+2*r*(r**6-r**2)-11*(1-r**4)**2/65),r.min(),r.max(),np.mean(r>1.5),np.mean(r<.1),np.max(np.abs(w/r))])
def trial(u,d,n,L,mul,sign,tag):
    r,z,v,w,J,a=polar(u,d)
    v=[v,-v,np.copysign(abs(v),J),-np.copysign(abs(v),J)][sign]
    p=z*(v+1j*w)
    data=np.array([*u[:2],p.real,p.imag])
    a=polar(data,d)[-1]
    f=root/(tag+'.restart')
    data.tofile(f)
    raw=subprocess.check_output(['./fields',str(n),str(L),str(mul),'20',str(f),'1','0'])
    raw=np.loadtxt(raw.splitlines()).T
    y=np.memmap(f,mode='r',dtype='float64').reshape(-1,4,n,n,n)
    rows=[]
    for j,U in enumerate(y):
        if j<=mul or j in (4*mul,20*mul):
            lna=raw[-1,j//(mul//4)] if j%(mul//4)==0 else 6.33547642e-11*np.sqrt(a[1])*j/mul
            rows.append(polar(U,d*np.exp(lna))[-1])
    rows=np.array(rows)
    Er,Et,W,K,D=rows.T[:5]
    h=6.33547642e-11*np.sqrt(Et)
    pred=np.trapezoid((W-h*(6*K+2*D))[:mul+1],dx=1/mul)
    dif=(Er-Er[0])/Et[0]
    charge=np.max(abs(rows[:,8]-a[8]))
    f.unlink()
    return np.array([sign,Et[0],Er[0],a[8],W[0]/Et[0],*dif[[mul//4,mul,-2,-1]],pred/Et[0],dif[mul]-pred/Et[0],charge,max(abs(Et/Et[0]-1))])
def study(name):
    n,L,mul,seed,kind,end,start,dt=cases[name]
    t=np.loadtxt(root/(name+'.raw')).T
    snaps=np.memmap(root/name,mode='r',dtype='float64').reshape(-1,4,n,n,n)
    test=np.array([trial(snaps[0],L/n,n,L,mul,i,name) for i in range(4)])
    assert np.ptp(test[:,1])<1e-10 and np.ptp(test[:,2])<1e-10
    assert np.ptp(test[:,3])<1e-12 and abs(test[0,4]+test[1,4])<1e-10
    np.savetxt(name+'.test',test,fmt='%.9g',header='sign total radial charge initialPower delta025 delta1 delta4 delta20 predicted1 residual1 maxChargeChange maxEnergyChange')
    if name!='fall':assert max(abs(test[:,10]))<.001
    rows=[];pump=[]
    freq=2*np.pi*np.fft.fftfreq(n);x,y,z=np.ix_(freq,freq,freq)
    lap=(4*n*n/L**2)*(np.sin(x/2)**2+np.sin(y/2)**2+np.sin(z/2)**2)
    sel=lap<=1.;omega=np.sqrt(1+lap[sel])
    modes=[]
    prev={}
    for j,u in enumerate(snaps):
        idx=4*start+j*2
        r,b,v,w,J,a=polar(u,L/n*np.exp(t[-1,idx]))
        assert abs(t[1:4,idx].sum()-a[1])<1e-9
        assert abs(t[4:6,idx].sum()-a[6]-a[7])<1e-9
        rows.append(a)
        modes.append(fftn(J,norm='forward')[sel])
        rates=[]
        for stride in [1,2,4]:
            if j%stride:continue
            if j:
                r0,b0=prev[stride]
                q=np.angle(b*b0.conj());delta=np.log(r/r0)
                vals=[np.max(abs(q))]
                for beta in [14/3,5]:
                    c=.06/(2*np.pi)
                    vals.append(np.max(np.hypot(q,beta*delta)/(1-beta*c*np.log(np.maximum(r,r0)))))
                pump.append([j,stride,*vals])
            prev[stride]=r,b
    rows=np.array(rows);pump=np.array(pump)
    np.savetxt(name+'.series',np.c_[np.arange(start,end+.1,4),rows[::8]],fmt='%.7g',header='s radial total power Kr Dr V Kt Dt charge bend gap min max overCap belowPoint1 peakThetaPrime')
    tt=dt*np.arange(len(snaps))
    F=np.array(modes)*np.exp(1j*tt[:,None]*omega)
    def responses(width):
        k=int(width/dt)
        blocks=np.array([np.trapezoid(F[i:i+k+1],dx=dt,axis=0) for i in range(0,len(F)-1,k)])
        return 16*np.sum(abs(blocks)**2)/rows[0,1]
    def say(k,*x):print(k,*['%.8g'%a for a in x])
    with open(name+'.log','w') as out,contextlib.redirect_stdout(out):
        for i in [1,2,4]:
            b=pump[pump[:,1]==i,2:]
            costs=.06/(2*np.pi)*b.sum(axis=0)
            say('pump_spacing_logG_angle_sterile_hybrid',dt*i,*costs)
        say('radius_min_max_fracOver_fracBelow',rows[:,11].min(),rows[:,12].max(),rows[:,13].mean(),rows[:,14].mean())
        say('bend_gap',*rows[:,9:11].mean(axis=0))
        say('radial_delta_net_abs_work_over_E',(rows[-1,0]-rows[0,0])/rows[0,1],np.trapezoid(rows[:,2],dx=dt)/rows[0,1],np.trapezoid(abs(rows[:,2]),dx=dt)/rows[0,1])
        say('response_5_20_40_160',*[responses(i) for i in (5,20,40,160)])
        say('test_error',max(abs(test[:,10])))
import contextlib
if __name__=='__main__':
    for x in sys.argv[1:]:study(x)
