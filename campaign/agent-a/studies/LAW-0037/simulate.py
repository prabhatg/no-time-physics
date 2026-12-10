import csv,json
import numpy as np
from model import A,B,train,held,local,private,binary,joint
from readout import compare,residual,mixed,norm,tol

rng=np.random.default_rng(370111)
def fmt(x):
    return format(x,'.11g') if abs(x)>1e-14 else '0'
def writer(out,columns):
    w=csv.writer(out,lineterminator='\n')
    w.writerow(columns.split())
    return w
def run(w,rho):
    return [compare(w[l],w[r],rho) for l,r in train+held]+[compare(*residual(w),rho)]

with open('trials.csv','w') as f:
    rec=writer(f,'trial case alpha beta D1 D2 D3 D4 D5 D6 D7 D8 err6 err7 err8 bound6 bound7 bound8 pure_max_dark')
    for trial in range(64):
        alpha,beta=rng.uniform(-np.pi,np.pi,2)
        a=private(rng,A,2,alpha,beta)
        b=private(rng,B,3,alpha,beta)
        psi=rng.normal(size=6)+1j*rng.normal(size=6)
        pure=np.outer(psi,psi.conj())/np.vdot(psi,psi).real
        for case in range(2):
            w=local(a[case],b[case])
            d=[z[0] for z in run(w,np.eye(6)/6)]
            pm=max(z[0] for z in run(w,pure))
            err=[norm(w[l]-w[r]) for l,r in held]+[norm(np.subtract(*residual(w)))]
            eps=2*np.sqrt(6*np.array(d[:5]))
            bounds=[eps[0]+eps[k] for k in (4,2,1)]
            assert all(e<=bnd+tol for e,bnd in zip(err,bounds))
            if not case:
                assert max(d+err+[pm])<tol
            rec.writerow([trial,case,*map(fmt,[alpha,beta,*d,*err,*bounds,pm])])

with open('controls.csv','w') as f:
    rec=writer(f,'law preparation link dark work sin_L_minus_R')
    w=local(binary(A),binary(B))
    for prep,rho in [('00',[1,0,0,0]),('01',[0,1,0,0]),('10',[0,0,1,0]),('11',[0,0,0,1]),
                     ('matched',[.5,0,0,.5]),('independent',[.25]*4)]:
        for k,y in enumerate(run(w,np.diag(rho)),1):
            rec.writerow(['binary',prep,k,*map(fmt,y)])
    for extra in [0,4]:
        w=joint(extra)
        rho=np.eye(1)
        for k,y in enumerate(run(w,rho)+[compare(*mixed(w),rho)],1):
            rec.writerow(['joint',extra,k,*map(fmt,y)])
print('128 unitary cases, full-rank and coherent inputs, 66 control rows')
