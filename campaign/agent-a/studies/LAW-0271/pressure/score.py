import numpy as np
from math import log,exp,sqrt
def out(key,*xs):print(key,*['%.9g'%v for v in xs])
A={}
rows={}
for line in open('moments.dat'):
    if line.startswith('#'):continue
    tag,s,*x=line.split()
    t=int(s)
    dt,E,K,D,V,R,M,u,v,H,work,dn=map(float,x)
    a=(-2*K+2*D+4*V)/E
    b=(4*(1-M)-32*((v-u)/160+3*H))/E
    assert abs(K+D+V-E)<1e-10
    if dt==.25:
        A[tag,t]=a
        rows[tag,t]=(R/E,b,work/4,dn)
    else:
        rows[tag,t]+= (a,b)
print('tag t trace virial radial_share delta_s e_folds trace_half virial_half')
for (tag,t),(R,b,work,dn,coarse,dv) in rows.items():
    out(tag,t,A[tag,t],b,R,work,dn,coarse,dv)
out('max_virial_discrepancy_fine_half',*[max(abs(A[k]-q[j]) for k,q in rows.items()) for j in [1,5]])
out('max_trace_sampling_change',max(abs(A[k]-q[4]) for k,q in rows.items()))
print('handoff include0 J initialR measured free minFixedR minTotal residual')
shells={q[0]:list(map(float,q[1:])) for q in [line.split() for line in open('shells.dat') if not line.startswith('#')]}
for key,t in rows:
    if key=='late':continue
    name=key+str(t)
    e,r,m,p,z=shells[name]
    assert abs(e-1)<1e-8
    for include in [1,0]:
        omit=z*(1-include)
        g=(r-omit)/e
        j=(m-omit)/e
        a=A[key,t]
        f=(p-omit)/e
        out(name,include,j,g,a,f,j*j/g,j*j,f-a)
x0,x1=720,1680
y0,y1=[A['fine',x-80] for x in (x0,x1)]
b=log(y1/y0)/log(x1/x0)
def rate(x):return y1*(x/x1)**b
out('calibration',y0,y1,b)
print('restart start measured power absErrPower absErrFlat')
errors=[]
for t in range(2400,4800,160):
    a=A['late',t];f=rate(t+80)
    errors.append([abs(a-f),abs(a-y1)])
    out('late',t,a,f,*errors[-1])
for stat in (np.mean,np.max):
    out(stat.__name__,*stat(errors,axis=0))
out('passedWithin.01',*np.sum(np.array(errors)<=.01,axis=0))
out('restart_work_dN',*[sum(row[j] for k,row in rows.items() if k[0]=='late') for j in (2,3)])
