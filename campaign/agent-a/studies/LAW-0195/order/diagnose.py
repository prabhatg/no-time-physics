from model import cases,retarded,la,np
import sys,csv
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('d n row error shift bareReadout normalizedLift minEigOnClasses maxRoute'.split())
for d,n,label,w in cases():
    B,G,K,W,C,T,J,F,k,R=retarded(d,n,w)
    _,rep=np.unique(R.astype(int)-R.T,axis=0,return_index=True)
    rep=rep[(R.any(0)|R.any(1))[rep]]
    a=1.*(R&(k==0))
    D=(a@a)>=2
    routes=D.any(0)[:,None]&D.any(1)&R
    val=la.eigvalsh(F[np.ix_(rep,rep)],subset_by_index=[0,0])[0]
    err=max(la.norm(F-F.conj().T),la.norm(2*F.imag-J+J.T),la.norm(J[~R]),la.norm(C.sum(0)))
    shift=la.norm(J-T)
    v=T.sum(0)
    lift=v@W.real@v/n
    raw=la.norm(v)
    route=abs(J*routes).max()
    assert err<1e-9 and val>1e-10 and raw>1e-7 and lift>1e-13 and shift>1e-12
    assert route>1e-6 if routes.any() else route==0
    out.writerow([d,n,label,*[format(x,'.10g') for x in [err,shift,raw,lift,val,route]]])
