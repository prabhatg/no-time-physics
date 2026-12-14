"""Product preparations, full generator action, reserved currents and partition test."""
import numpy as np,csv
from apparatus import setup,product,build
from shells import writer,a,b,D,I,M,S,rate
def weights(q):
    m=.95-q
    return np.array([rate(a,m),rate(a,m),rate(I,m),rate(b,m),1])/rate(a,m)
def state(rng):
    y=np.array([1.])
    for i in range(11):
        v=rng.normal(size=2)+1j*rng.normal(size=2)
        v/=np.linalg.norm(v)
        if i<7:v=np.array([v[0],v[1]/np.sqrt(2),0,0,v[1]/np.sqrt(2)])
        y=np.kron(y,v)
    return y.reshape(-1,16)
def fit(x):return np.r_[1.,np.linalg.lstsq(x[:,1:],-x[:,0],rcond=None)[0]]
def solve():
    _,mk,*_=setup(2,1)
    cells=[mk(r)[0] for r in np.eye(5)]
    ds,O,terms=build(2,1,tilt=0)
    F=[sum(w*product(ds[:-4],O,B[0][1]) for name,w,x,B,kind in terms if x==k and kind in ('field','matter')) for k in [1,3]]
    batches=[]
    for seed in [1061,1062]:
        rng=np.random.default_rng(seed)
        rows=[]
        for rep in range(20):
            y=state(rng)
            B=np.stack([h(y).ravel() for h in cells])
            # rows of G multiply the coefficients of H, columns select the measured term
            G=-2*(B.conj()@B.T).imag
            G2=G.copy()
            for x,h in zip([1,3],F):
                v=-2*(B.conj()@(h@y).ravel()).imag
                G2[:,x]-=.5*v
                G2[:,x-1]+=.25*v;G2[:,x+1]+=.25*v
            rows.append(np.stack([G,G2]))
            if not rep and seed==1061:
                w=weights(.2)
                H=mk(w)[0]
                h=1e-5
                z=H(y)
                def read(u):return np.array([np.vdot(u,f(u)).real for f in cells])
                # Two Taylor steps, symmetric readout, not used to fit.
                y0=y-.5*h*h*H(z)
                print('central derivative error',max(abs((read(y0-1j*h*z)-read(y0+1j*h*z))/(2*h)-w@G)),flush=True)
        batches.append(np.array(rows))
    rng=np.random.default_rng(1063)
    with open('currents.csv','w') as file,open('recovery.csv','w') as tab:
        log=writer(file,'q changed seed_index prep h0 h1 h2 h3 h4')
        out=writer(tab,'q changed minsv condition maxerr held median p95 w0 w1 w2 w3 w4')
        for q in [0,.45,.2]:
            w=weights(q)
            for k in [0,1]:
                A,B=[w@bch[:,k,:,:] for bch in batches]
                for j,R in enumerate([A,B]):
                    for idx,row in enumerate(R):log.writerow([q,k,j,idx,*row])
                sv=np.linalg.svd(A[:,1:],compute_uv=False)
                u=fit(A)
                errors=[np.max(abs(fit(r)-w)) for r in A+rng.normal(size=(4000,*A.shape))*1e-5]
                row=[q,k,sv[-1],sv[0]/sv[-1],max(abs(u-w)),max(abs(B@u)),*np.quantile(errors,[.5,.95]),*u]
                print(*row,flush=True);out.writerow(row)
if __name__=='__main__':solve()
