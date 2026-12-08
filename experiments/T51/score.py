from util import *
import numpy as np
from fractions import Fraction
def propagate(size,o,target,case,steps):
    a=np.diag(np.sqrt(np.arange(1,size)),1)
    X=(a+a.T)/math.sqrt(2*o);P=-1j*math.sqrt(o/2)*(a-a.T);x2=X@X;p2=P@P
    psi=np.zeros(size,complex);psi[0]=1.;prev=o;work=0.
    def evolve(freq,dt):
        nonlocal prev,work,psi
        work+=.5*(freq**2-prev**2)*np.vdot(psi,x2@psi).real
        prev=freq
        ham=(p2+freq**2*x2)/2
        energy,states=np.linalg.eigh(ham)
        psi=states@(np.exp(-1j*energy*dt)*(states.conj().T@psi))
    ramp=case['ramp']
    for phase in ('down','hold','up'):
        if phase=='hold':
            evolve(target,case['quarter']*.25*2*math.pi/target)
        elif ramp:
            bounds=np.linspace(o,target,steps+1) if phase=='down' else np.linspace(target,o,steps+1)
            for left,right in zip(bounds[:-1],bounds[1:]):evolve((left+right)/2,ramp/steps)
    evolve(o,0.)
    prob=np.abs(psi)**2; n=float(np.dot(np.arange(size),prob))
    return dict(number=n,vacuum=float(prob[0]),x_noise=float(2*o*np.vdot(psi,x2@psi).real),p_noise=float(2*np.vdot(psi,p2@psi).real/o),work=float(work)),prob
def run(out):
    cfg=casefile(); f=rows(ROOT/'forecast.csv'); o=float(rows(ROOT/'T50_lines.csv')[0]['omega'])
    cal=rows(ROOT/'G113_wire.csv')[0];K=float(cal['received_gap'])/float(cal['emitted_gap'])
    results=[]; counts=[];tests=[]
    for c in cfg['cases']:
        previous=None
        for size in cfg['basis']:
            values,prob=propagate(size,o,o/(K**c['hops']),c,cfg['slices'])
            counts.extend(dict(case=c['name'],basis=size,n=i,prob=float(p)) for i,p in enumerate(prob))
            tests.extend([(f"{c['name']} {size} odd mass",prob[1::2].sum(),'<=',1e-10),(f"{c['name']} {size} norm",abs(prob.sum()-1),'<=',1e-10),(f"{c['name']} {size} cutoff",prob[-2:].sum(),'<=',1e-8)])
            if previous:
                tests.extend([(f"{c['name']} convergence {k}",abs(v-previous[k]),'<=',1e-6) for k,v in values.items()])
            previous=values
        results.append(dict(case=c['name'],**values));tests.append((c['name']+' drive work closure',abs(values['work']-o*values['number']),'<=',1e-7))
    tests+=comparisons(f,results,['case'],['number','vacuum','x_noise','p_noise','work'],2e-7)
    lookup={r['case']:r['number'] for r in results}
    tests.extend([(q+' expected null',lookup[q],'<=',1e-8) for q in ('fixed','instant_echo','half')])
    tests.extend([('positive quench',lookup['quarter'],'>=',.4),('slower ramp suppression',lookup['slower'],'<=',.05)])
    save(out,'observations.csv',results);save(out,'number_counts.csv',counts);check(out,tests)
    plot(out,'Driven mode after returning to its original frequency','Mean detector quanta per preparation',[(r['case'],r['number']) for r in results])
if __name__=='__main__':run(sys.argv[1])
