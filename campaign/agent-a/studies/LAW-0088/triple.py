import numpy as np,itertools,json
from evaluate import arms,fringe,X,Y,pulse
def kron(*ops):
    from functools import reduce
    return reduce(np.kron,ops)
def density(a,rate,visibility):
    v=pulse(np.diag([0,rate]),a)@np.ones(2)/np.sqrt(2)
    rho=np.outer(v,v.conj())
    return visibility*rho+(1-visibility)*np.eye(2)/2
def read(rho):
    # Eight physical settings on three separately prepared witnesses.
    out=[]
    for setting in itertools.product([X,Y],repeat=3):
        p=(1+np.trace(rho@kron(*setting)).real)/2
        assert -1e-12<=p<=1+1e-12
        out.append(float(p))
    return out,.36+.64*sum((2*p-1)*1j**i.bit_count() for i,p in enumerate(out))
def run():
    rows=[]
    for r in range(1,5):
        twins=[]
        for flip in (0,1):
            angles=[np.pi*(r/45+flip+2*k/9) for k in range(9)]
            def state(indices,eta=1):
                return sum(kron(*(density(a,h,eta) for h in indices)) for a in angles)/9
            pair=[state(ij) for ij in itertools.product((2,3),repeat=2)]
            target=fringe(sum(arms(0,1,'memory','A_a',wait=9*a) for a in angles)/9)
            assert abs(target-(.36+.64*(-1)**flip*np.exp(-1j*np.pi*r/5)))<1e-10
            single=state([3])
            raw,est=read(state([3]*3))
            _,bad=read(kron(single,single,single))
            assert abs(est-target)<1e-10 and abs(abs(bad-target)-.64)<1e-10
            row=dict(r=r,flip=flip,F=[target.real,target.imag],even=raw,error=abs(est-target),scrambled=abs(bad-target))
            if r==2:
                raw2,d=read(state([3]*3,.9))
                row.update(noisy=raw2,bias=abs(d-target))
                assert abs(abs(d-target)-.64*(1-.9**3))<1e-10
            rows.append(row)
            twins.append((target,pair))
        distances=[np.linalg.norm(a-b,ord='nuc')/2 for a,b in zip(twins[0][1],twins[1][1])]
        split=abs(twins[0][0]-twins[1][0])
        assert max(distances)<1e-10 and abs(split-1.28)<1e-10
        for row in rows[-2:]:row.update(distances=distances,split=split)
    return json.dumps(rows,default=float,indent=1)
if __name__=='__main__':print(run())
