from functools import lru_cache
import numpy as np
from scipy.linalg import expm,eigvalsh
from color import Reference,identities
from ring import Ring,pinned,static_H,lines,krylov_lines,string_rival
from record import checks,plot,write

def spectral():
    rows=[]
    for L in (3,4,5,6):
        m=Ring(3,L,.55,.42,0)
        e,w=m.spectrum()
        (a,u),(b,v)=lines(e,w)
        ((ak,_),(bk,_))=krylov_lines(m.h,m.v)
        ef,wf=Ring(4,L,.55,.42,0).spectrum()
        ((af,_),(bf,_))=lines(ef,wf)
        ((ar,_),(br,_))=string_rival(L,.42)
        h1=m.h@m.v
        rows.append(dict(L=L,lower_energy=a,lower_weight=u,upper_energy=b,upper_weight=v,
                         gap=b-a,other_weight=1-u-v,static_string_rival_gap=br-ar,
                         rival_error=abs((br-ar)-(b-a)),krylov_error=max(abs(a-ak),abs(b-bk)),
                         cutoff_error=abs((b-a)-(bf-af)),sum_rule_error=max(abs(sum(w)-1),
                         abs(np.dot(e,w)-np.vdot(m.v,h1)),abs(np.dot(e**2,w)-np.vdot(h1,h1)))))
    return rows

def relational():
    rows=[]
    ref=Reference()
    hits=[(.96,0),(.84,0),(.94,1)]
    for L in (4,5):
        m=Ring(3,L,.55,.42,0)
        e,w=m.spectrum()
        e4,w4=Ring(4,L,.55,.42,0).spectrum()
        ((a,_),(b,_))=lines(e,w)
        gap=b-a
        survival=lambda en,wt,s:abs(np.dot(wt,np.exp(-1j*en*s)))**2
        t0=ref.hits(.96)[0]
        amplitude=(1-survival(e,w,t0))/(1-np.cos(gap*t0))
        for pop,branch in hits:
            s=ref.hits(pop)[branch]
            P=survival(e,w,s)
            obs=abs(np.vdot(m.v,expm(-1j*m.h*s)@m.v))**2
            rival=1-amplitude*(1-np.cos(gap*s))
            rows.append(dict(L=L,reference=pop,branch=branch,argument=s,current=ref.sign_current(s),
                             bright_gap=gap,amplitude=amplitude,survival=obs,predicted=P,
                             rival=rival,rival_error=abs(P-rival),candidate_error=abs(P-obs),
                             cutoff_error=abs(P-survival(e4,w4,s)),offset_error=abs(P-survival(e+.83,w,s))))
    return rows

def potential():
    rows=[]
    for L in (4,6):
        for K in (0,.35,.8):
            e0=pinned(3,L,K)[0]; e4=pinned(4,L,K)[0]
            for x in range(L):
                e=eigvalsh(static_H(3,L,K,x))[0]
                e_ref=eigvalsh(static_H(3,L,K,(-x)%L))[0]
                fine=eigvalsh(static_H(4,L,K,x))[0]
                d=min(x,L-x)
                rows.append(dict(L=L,K=K,x=x,d=d,energy=e,vacuum_energy=e0,potential=e-e0,
                                 string_rival=.5*d,signed_shift=e-e0-.5*d,
                                 reflection_error=abs(e-e_ref),cutoff_error=abs((e-e0)-(fine-e4))))
    return rows

def geodesics():
    rows=[]
    J=.4
    for L in (3,4,5,6):
        for K in (0,.75):
            for phi in (0.,np.pi/2,np.pi):
                m=Ring(3,L,K,J,phi); f=Ring(4,L,K,J,phi)
                p=m.powers(L//2); pf=f.powers(L//2)
                for x in range(1,L):
                    d=min(x,L-x)
                    target=m.port(x)
                    S=np.linalg.norm(p[d][target])**2/J**(2*d)
                    C=np.linalg.norm(pf[d][f.port(x)])**2/J**(2*d)
                    pred=2*(1+(np.exp(1j*phi)*m.wilson).real) if 2*d==L else 1.
                    rows.append(dict(L=L,K=K,x=x,d=d,phase=phi,wilson=m.wilson.real,
                                     measured=S,predicted=pred,detector_error=S-pred,
                                     cutoff_error=abs(C-S),
                                     earlier=max(np.linalg.norm(p[a][target])**2 for a in range(d))))
    return rows

def winding():
    rows=[];summary=[];J=.4
    for L in (3,4,5,6):
        x=L//2; y=L-x
        for K in (0.,.75):
            M={(degree,phi):Ring(degree,L,K,J,phi) for degree in (3,4) for phi in (0,np.pi)}
            p={key:[v[m.port(x)] for v in m.powers(L)] for key,m in M.items()}
            wilson=M[3,0].wilson.real
            per_order=[]
            best_first=0.;cutoff=0.
            for n in range(L+1):
                contrasts=[]
                for a in range(n//2+1):
                    b=n-a
                    def mixed(k,phi):
                        return np.vdot(p[k,phi][a],p[k,phi][b])/J**n
                    pos,neg=mixed(3,0),mixed(3,np.pi)
                    contrast=pos-neg
                    fine=mixed(4,0)-mixed(4,np.pi)
                    # For odd L one orientation reaches the port one hop later.
                    # At first winding the direct and reverse strings interfere.
                    pred=(4 if x==y else 2)*(-1)**L*wilson if (a,b)==(x,y) else 0.
                    rows.append(dict(L=L,K=K,x=x,order=n,a=a,b=b,open_re=pos.real,open_im=pos.imag,
                                     pi_re=neg.real,pi_im=neg.imag,contrast=contrast.real,
                                     contrast_im=contrast.imag,path_prediction=pred,
                                     prediction_error=abs(contrast-pred),cutoff_error=abs(fine-contrast)))
                    contrasts.append(abs(contrast))
                    if n==L:
                        cutoff=max(cutoff,abs(fine-contrast))
                per_order.append(max(contrasts))
            hit=next((n for n,s in enumerate(per_order) if s>1e-6),-1)
            summary.append(dict(L=L,K=K,inferred_hops=hit,earlier=max(per_order[:-1]),
                                signal=per_order[-1],cutoff=cutoff,metric_1=L,metric_2=2*L))
    write("reconstruction.csv",summary)
    return rows,summary

def main(key):
    C=[]
    def test(label,x,limit,low=True):
        C.append((label,x,("<" if low else ">")+str(limit), x<limit if low else x>limit))
    if key=='T105':
        rows=spectral()
        mv=lambda c:max(r[c] for r in rows)
        test("bright spectral lines via Krylov",mv('krylov_error'),1e-7)
        test("static-string rival discrepancy",mv('rival_error'),.05,False)
        test("spectral moment sum rules",mv('sum_rule_error'),1e-9)
        test("degree refinement",mv('cutoff_error'),.002)
        plot([r['L'] for r in rows],{'SU(3) meson gap':[r['gap'] for r in rows],
             'Static-string rival':[r['static_string_rival_gap'] for r in rows]},'Ring size (links)','Bright energy gap')
    elif key=='T106':
        rows=relational();mv=lambda c:max(r[c] for r in rows)
        test("one-gap rival",mv('rival_error'),.03,False)
        test("full line spectrum",mv('candidate_error'),1e-8)
        test("degree refinement",mv('cutoff_error'),.002)
        test("energy offset",mv('offset_error'),1e-9)
        s=[r for r in rows if r['L']==5]
        plot(['0.96 falling','0.84 falling','0.94 rising'],{'Measured':[r['survival'] for r in s],
             'One gap':[r['rival'] for r in s]},'Abelian clock reading','Complete return probability')
    elif key=='G168':
        rows=potential()
        test("bare shortest string",max(abs(r['signed_shift']) for r in rows if r['K']==0),1e-9)
        test("antipodal binding shift",min(r['signed_shift'] for r in rows if r['K']==.8 and 2*r['d']==r['L']),-.02)
        test("reflection symmetry",max(r['reflection_error'] for r in rows),.001)
        test("degree refinement",max(r['cutoff_error'] for r in rows),.001)
        s=[r for r in rows if r['L']==6]
        plot(list(range(6)),{f"K = {k:g}":[r['potential'] for r in s if r['K']==k] for k in (0,.35,.8)},
             'Pinned quark vertex on six-link ring','Static energy relative to vacuum')
    elif key=='G169':
        rows=geodesics()
        delta={}
        for r in rows:
            k=(r['L'],r['K'],r['x'])
            if r['phase']==0:delta[k]=r['measured']
            if r['phase']==np.pi:delta[k]-=r['measured']
        test("inclusive forecast",max(abs(r['detector_error']) for r in rows),.001)
        test("antipodal phase contrast",min(v for (L,K,x),v in delta.items() if 2*x==L and K==.75),.1,False)
        test("single-route and dark controls",max(abs(v) for (L,K,x),v in delta.items() if 2*x!=L or K==0),1e-9)
        test("degree refinement",max(r['cutoff_error'] for r in rows),.002)
        test("below first moment",max(r['earlier'] for r in rows),1e-12)
        plot([1,2,3,4,5],{'Six-link ring':[delta[6,.75,x] for x in (1,2,3,4,5)]},
             'Detector vertex (source 0)','Flux contrast in normalized first moment')
    else:
        rows,summary=winding();s=[r for r in summary if r['K']>0]
        test("hop circumference",max(abs(r['inferred_hops']-r['L']) for r in s),.5)
        test("first winding signal",min(r['signal'] for r in s),.1,False)
        test("lower winding orders",max(r['earlier'] for r in s),1e-8)
        test("dark through first winding",max(max(r['earlier'],r['signal']) for r in summary if r['K']==0),1e-8)
        test("degree refinement",max(r['cutoff'] for r in s),.002)
        test("minimal path algebra",max(r['prediction_error'] for r in rows),1e-8)
        plot([r['L'] for r in s],{'First winding signal':[r['signal'] for r in s]},
             'Ring size (links)','Flux contrast at first winding order')
    cal,grad,gauge=identities()
    test("one-link calibration",cal,1e-9)
    test("electric link gradients",grad,1e-7)
    test("endpoint SU(3) gauge covariance",gauge,1e-7)
    write("observations.csv",rows)
    checks(C)
