from full import *
from scipy.integrate import simpson
from multiprocessing import Pool

cases=[(s,k,n) for s in ['grow','reverse'] for k,n in [(32,128),(32,256),(16,128),(48,128)]]
cases+=[(s,32,256) for s in ['slice','b','x','tiny','rest']]
def job(case):
    name,K,nt=case
    return case,run(name,K,nt,24,64)
def line(*args):
    print(*[('%.8g'%x if abs(x)>1e-12 else '0') if isinstance(x,float) else x for x in args])
if __name__=='__main__':
    line('period,p_b/b,p_x/x',period,*ratios)
    # Gradient check independent of the orbit. Compute derivatives on both sides
    # of the force using three controlled perturbations.
    ran=np.random.default_rng(274)
    z=ran.normal(size=(6,320))*.3;d=ran.normal(size=z.shape)
    grad=gradval(z,True)
    for eps in [1.e-4,1.e-5,1.e-6]:
        D=(sum(gradval(z+eps*d))-sum(gradval(z-eps*d)))/(2*eps)
        err=np.max(abs(D-(grad*d).sum(axis=0)))
        line('gradient max discrepancy',eps,err)
        assert err<2e-5
    assert np.max(abs(run('vac',32,128,1,64)[:,1]))<1.e-25
    with Pool(3) as pool:data=dict(pool.map(job,cases))
    print('case K steps relative_energy absolute_charges UV_max normal_peak X_peak')
    logs=[]
    for j,key in enumerate(cases):
        A=data[key]
        assert len(A)==1537
        drift=np.max(abs(A[:,1]/A[0,1]-1));charge=np.max(abs(A[:,7:10]))
        assert charge<1e-9 and np.max(abs(A[:,2:6].sum(axis=1)-1))<1e-12
        line(*key,drift,charge,A[:,6].max(),A[:,3].max(),A[:,4].max())
        assert drift<1e-5
        if key[0]=='slice': assert np.max(abs(A[:,3:5]))<1e-26
        for a in A[::64]:
            logs.append(' '.join([str(j),str(int(a[0]))]+['%.8g'%v if abs(v)>1e-12 else '0' for v in a[[1,2,3,4,5,10,11,12,13,14]]]))
    with open('epochs.dat','w') as f:
        print('# case_id_zero_based T energy parallel_ua normal_bp X joint pressure rate_bp rate_X b2 x0',file=f)
        print(*logs,sep='\n',file=f)
    g=data['grow',32,256];r=data['reverse',32,256]
    assert np.max(abs(g[0,1:11]-r[0,1:11]))<1e-12
    print('grow/reverse at T=8, grow sum T=12')
    gain=g[8*64,3:5]/r[8*64,3:5]
    f=g[12*64,3:5].sum()
    line(*gain,f)
    assert min(gain)>100 and f>.01
    for name in ['grow','reverse']:
        ref=data[name,32,128]
        print(name,'max abs difference across snapshots for normal and X')
        for k,n in [(16,128),(48,128),(32,256)]:
            diff=np.max(abs(ref[:,3:5]-data[name,k,n][:,3:5]),axis=0)
            line(k,n,*diff)
            assert diff.max()<.01
        A=data[name,32,256]
        print('period normal X mean_pressure_previous_period delay_extra_minmax_within_quarter')
        for t in (4,8,12,16,20,24):
            z=64*t
            delay=A[z-16:z+17,3:5].sum(axis=1)
            line(t,*A[z,3:5],simpson(A[z-64:z+1,10],dx=1/64),delay.min(),delay.max())
        print('work_to_12: stride net_normal net_X residual_normal residual_X')
        for d in (1,2,4):
            b=A[:12*64+1:d]
            w=simpson(b[:,11:13]*b[:,1,None],axis=0,dx=period*d/64)/b[0,1]
            measured=b[-1,3:5]*b[-1,1]/b[0,1]-b[0,3:5]
            line(d,*w,*(w-measured))
            if d==1:assert abs(w-measured).max()<5e-4
