from collision import *
from passage import calibration,rates,eventual,coeffs

def run():
    raw=[];rows=[];core=[];maxerr=0.;matches=0
    for L,R,t,chi in product([2,4,6],[0.,1/3,1.],[.36,.84,1.],[0.,.6,1.]):
        rho=gibbs(R)
        controls=[]
        for phi in [0.,pi]:
            u,v,h,h2=rates(R,t,chi,phi)
            observed=direct(L,t,chi,phi,rho,32)
            controls.append(observed)
            hit,phase,flows=calibration(L,R,t,chi,phi,32)
            probe=gram(blocks(L,t,chi,phi,1,1),rho)[0,1].real
            recovered=coeffs(L,u*chi,v*chi,probe,32)
            check(probe,h2)
            prior=0
            for i,d in enumerate(observed,1):
                key=dict(L=L,R=R,t=t,chi=chi,dark=int(phi>0))
                raw.append(dict(**key,**d))
                maxerr=max(maxerr,check([d['success'],d['revoked'],d['pending'],d['cellEnergy']],flows[i-1]),
                    check(d['success'],hit[i]),check(d['coherence'],phase[i]),check(d['coherence'],recovered[i]))
                assert abs(d['coherence'])<=chi**L*d['success']+1e-10
                check(d['hitNow'],d['success']-prior)
                prior=d['success']
                if i not in [1,L,2*L+3,32]:continue
                for lam in [.5,.8]:
                    V=2*sqrt(lam*(1-lam))*cos(pi/5)
                    contrast=scored(d,lam)
                    check(contrast,V*phase[i])
                    check(contrast,scored(d,lam,1.7))
                    P=d['success']
                    corr=contrast/P if P>1e-14 else None
                    if corr is not None:
                        assert abs(corr)<=V*chi**L+1e-10
                        if chi in (0.,1.):check(corr,V*chi)
                    rows.append(dict(**key,N=i,lam=lam,hit=P,correct=(P+contrast)/2,
                        wrong=(P-contrast)/2,accuracy=(1+corr)/2 if corr is not None else 'undefined',
                        noStart=d['noStart'],revoked=d['revoked'],pending=d['pending'],
                        cellEnergy=d['cellEnergy'],probe=probe/h if h>1e-12 else 'undefined'))
                    if (L,R,t,chi,i,lam)==(4,1/3,.36,.6,32,.5):core.append(rows[-1])
        for j in range(L):
            for k in range(max(j-1,0),j+2):
                for a,b in zip(blocks(L,t,chi,0.,j,k),blocks(L,t,chi,pi,j,k)):
                    check(a@rho@a.conj().T,b@rho@b.conj().T)
                    matches+=1
        for a,b in zip(*controls):
            for k in a:
                if k not in ('coherence','imag'):check(a[k],b[k])
    write('paths',raw,True);write('cases',rows,True);write('example',core)
    print('records',len(rows),'primary',len(rows)//2,'history rows',len(raw),
          'identical branch outputs',matches,'max abs error',maxerr)
    print(*core,sep='\n')
if __name__=='__main__':run()
