"""Discriminate a local early deposit from the eventual routed outcome."""
import numpy as np
from scipy.sparse import diags
from run import X,PTS,assembly,evolving,init,save

def main():
    np.random.seed(860018)
    L=14
    H,_=assembly(L,0.)
    v=init(L,np.pi/2)
    rows=[];results={}
    for V in (0.,8.):
        diag=np.repeat(V*(X==140),PTS*(L+1))
        altered=(H+diags(diag,format="csr")).tocsr()
        u=evolving(altered,v,90.)
        w=evolving(altered,u,140.)
        for gate,state in [(90.,u),(230.,w)]:
            p=abs(state.reshape(len(X),PTS,L+1))**2
            assert abs(p.sum()-1)<1e-9
            assert abs(np.vdot(state,altered@state)-np.vdot(v,altered@v))<1e-8
            deposit=p[:,:,1:].sum()
            back=p[X<=-25,:,1:].sum()
            fwd=p[X>=176,:,1:].sum()
            results[V,gate]=(deposit,back,fwd)
            rows.append((V,gate,deposit,back,fwd))
    a,b=results[0.,90.][0],results[8.,90.][0]
    passed=[("early indistinguishability",abs(b-a),1e-5,abs(b-a)<1e-5),
            ("early commit",min(a,b),.1,min(a,b)>.1)]
    later=results[8.,230.][1]
    passed.append(("late wrong-port commit",later,.02,later>.02))
    save("separation","barrier gate commit reflected_commit transmitted_commit",rows)
    save("separation_checks","test value threshold passed",passed)

if __name__=="__main__":
    main()
