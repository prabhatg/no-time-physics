from direct import *
from scipy.linalg import svdvals
def cases():
    return [(100000,k) for k in [.08520903759455617,.04,.2,1]]+[(50,pole(50)),(1000,1),(1000,3),(1000000,100)]
def weight(t,scale):
    B,H,Ht,y,n,rho=bg(t,scale)
    F=H/y
    return np.diag(np.r_[1/y,F,np.ones(2),F])
def physical(t,scale):
    B,H,Ht,y,n,rho=bg(t,scale)
    return np.vstack([I[4:6],-I[:2]/y[:,None],H/y[:,None]*I[6:]+I[:2]/(2*y[:,None])])
def directsolve(scale,k,tol):
    def fun(t,x):return (geometry(t,scale,k)@x.reshape(8,8)).ravel()
    s=solve_ivp(fun,(-span,span),I.ravel(),rtol=tol,atol=tol*.001,method="DOP853",dense_output=True)
    assert s.success
    return lambda t:s.sol(t).reshape(8,8)
def err(x,y):
    return np.max(abs(x-y)/(1+abs(y)))
def report(title,*xs):
    print(title,*[f'{x:.8g}' for x in xs])
def score(scale,k):
    report('scale k',scale,k)
    hard=k>20
    tol=1.e-8 if hard else 1.e-10
    sol=run(scale,k,tol=tol)
    back=run(scale,k,span,-span,tol)
    S=sol(span)
    initial=init(scale,k)
    alt=directsolve(scale,k,tol/10)
    lo=directsolve(scale,k,tol*100)
    T0=change(-span,scale,k)
    report('init and direct initial mismatch',np.max(abs(initial)),err(T0@initial,I[:,4:6]))
    defects=[0.,0.,0.,0.,0.,0.]
    gain=[]
    signal=[]
    times=np.linspace(-span,span,81)
    def read(t):return flow(t,scale,k,True)[1]@sol(t)
    for t in times:
        a=sol(t)
        A,o,Z,g,_,C=flow(t,scale,k,True)
        fresh=physical(t,scale)@alt(t)
        gain.append(svdvals(weight(t,scale)@alt(t)@np.linalg.inv(weight(-span,scale)))[0])
        signal.append((o@a@initial)[:,0])
        defects=np.maximum(defects,[err(o@a@initial,fresh[:,4:6]),err(fresh,physical(t,scale)@lo(t)),err(o@a,fresh@T0),np.max(abs(a.T@J@a-J)),np.max(abs(A.T@J+J@A)),np.max(abs(Z@a@initial[:,0]))])
    report('min momentum left center right',*[kine(t,scale,k) for t in (-span,0,span)])
    report('peak gain, endpoint gain, reverse absolute defect',max(gain),gain[-1],np.max(abs(back(-span)@S-I)))
    report('max errors init response / step / full obs / symplectic / generator / max auxiliary+velocity',*defects)
    report('peak absolute response',*np.max(abs(np.array(signal)),axis=0))
    report('center ΔLR RicLR WeylLR',*signal[40])
    report('end ΔLR RicLR WeylLR',*signal[-1])
    report('end hidden seed',*(read(span)@initial[:,1]))
    report('end unit canonical impulse',*read(span)[:,6])
    report('secant growth per hub e-fold, gain / absolute density / directional Ricci second half',np.log(gain[-1])/(2*span),np.log(abs(signal[-1][0]))/(2*span),np.log(abs(signal[-1][2]/signal[40][2]))/span)
    if not hard:assert max(defects[:5])<1.e-5
    return np.c_[times,signal,gain]
if __name__=='__main__':
    lines=[]
    for scale,k in cases():
        for row in score(scale,k):
            lines.append(','.join(f'{x:.8g}' for x in [scale,k,*row]))
    import sys
    with open(sys.argv[1] if len(sys.argv)>1 else 'traces.csv','w') as f:f.write('scale,k,N,DeltaL,DeltaR,RicL,RicR,WeylL,WeylR,gain\n'+'\n'.join(lines)+'\n')
