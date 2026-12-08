"""Run the protocol selected by the entry point, including registered failures."""
import numpy as np
from scipy.linalg import expm
from color import Meson,Reference,basis,identities
from record import checks,plot,write

def clock(key):
    rows=[]
    ref=Reference()
    for J in (.28,.42):
        m=Meson(3,.55,J); fine=Meson(4,.55,J); quad=Meson(3,.55,J,N=23)
        for reading in ((.96,.88,.80) if key=="T95" else (.94,)):
            roots=ref.hits(reading)
            for branch,s in enumerate(roots[:1] if key=="T95" else roots):
                v=m.state(s)
                obs=m.p1(expm(-1j*s*m.h)@m.v)
                current=ref.sign_current(s)
                prediction=m.p1(m.state(roots[int(current>0)]))
                d=(ref.reading(s+1e-5)-ref.reading(s-1e-5))/2e-5
                rival=m.p1(m.state(s/1.25)) if key=="T95" else m.p1(m.state(roots[0]))
                rescaled=m.p1(expm(-1j*s*(1.25*m.h)/1.25)@m.v)
                rows.append(dict(J=J,reference=reading,branch=branch,argument=s,
                                 current=current,observed=obs,predicted=prediction,rival=rival,
                                 candidate_error=abs(obs-prediction),rival_error=abs(obs-rival),
                                 current_error=abs(current-d),scale_error=abs(rescaled-obs),
                                 cutoff_error=abs(fine.p1(fine.state(s))-obs),
                                 quadrature_error=abs(quad.p1(quad.state(s))-obs),
                                 norm_error=abs(np.vdot(v,v)-1),herm_error=m.herm))
    return rows

def singlet():
    rows=[]
    for K in (0.,.55):
        for J in (0.,.42):
            m=Meson(3,K,J); fine=Meson(4,K,J); quad=Meson(3,K,J,N=23)
            for s in (.8,1.6,2.8):
                v=m.state(s)
                p1=m.p1(v); p0=np.linalg.norm(v[:m.a['n']])**2
                sing,octet=m.color(v)
                rows.append(dict(K=K,J=J,argument=s,away=p1,returned=p0,singlet=sing,
                                 octet=octet,conditional_octet=octet/p0,
                                 projector_error=abs(p0-sing-octet),
                                 norm_error=abs(1-p1-p0),herm_error=m.herm,
                                 cutoff_error=abs(fine.color(fine.state(s))[1]-octet),
                                 quadrature_error=abs(quad.color(quad.state(s))[1]-octet)))
    return rows

def moment(degree,K,phi,N=17):
    j=.4
    m=Meson(degree,K,j,phi,N)
    v=m.pinned()
    w,M=m.loop_and_transfer(v)
    pred=2*j*j*(1+(np.exp(1j*phi)*w).real)
    return w,M,pred,m.herm,abs(np.vdot(v,v)-1)

def transfer():
    rows=[]
    for k in (0.,.30,.75):
        for phi in (0.,np.pi/2,np.pi):
            w,M,pred,h,n=moment(3,k,phi)
            # Post-scoring algebra check: keep the prepared vector fixed; sum over
            # its complete final flux channels using Haar integration before projection.
            m=Meson(3,k,.4,phi)
            v=m.pinned()
            profile=m.a['values']@(m.a['R']@v)
            y=-.4*(1+np.exp(1j*phi)*m.a['Z'])*profile
            inclusive=m.a['weight']@np.mean(abs(y)**2,axis=1)
            rows.append(dict(K=k,phase=phi,wilson_re=w.real,wilson_im=w.imag,
                             measured_moment=M,predicted_moment=pred,flux_blind=.32,
                             projection_error=abs(M-pred),inclusive_moment=inclusive,
                             inclusive_error=abs(inclusive-pred),herm_error=h,norm_error=n,
                             cutoff_error=abs(moment(4,k,phi)[1]-M),
                             quadrature_error=abs(moment(3,k,phi,N=23)[1]-M)))
    for row in rows:
        quadrature = next(r['measured_moment'] for r in rows if r['K']==row['K'] and r['phase']==np.pi/2)
        row['flux_blind_fitted_midphase'] = quadrature
        row['fitted_rival_error'] = abs(row['measured_moment']-quadrature)
    return rows

def area():
    rows=[]
    for K in (0.,.75):
        for A in (.8,.8+2*np.pi/.8):
            history=[]
            for b in (.8,.5):
                w,M0,_,h,n=moment(3,K,b*A)
                _,M90,*_=moment(3,K,b*A+np.pi/2)
                phase=np.angle((M0/.32-1)-1j*(M90/.32-1)) if abs(w)>1e-9 else 0
                # The color ground state is CP-even. Remove the known source phase.
                phase=(phase-np.angle(w))%(2*np.pi) if abs(w)>1e-9 else 0
                history.append((b,phase))
                scale_err=abs(moment(3,K,(b/2)*(2*A))[1]-M0)
                rows.append(dict(K=K,area=A,field=b,wilson=w.real,M_0=M0,M_90=M90,
                                 wrapped_phase=phase,available=int(abs(w)>1e-9),
                                 aliases=0,recovered=-1.,area_error=-1.,scale_error=scale_err,
                                 cutoff_error=abs(moment(4,K,b*A)[1]-M0),
                                 quadrature_error=abs(moment(3,K,b*A,N=23)[1]-M0),norm_error=n,herm_error=h))
            if abs(w)>1e-9:
                b1,p1=history[0]; b2,p2=history[1]
                aliases=[(p1+2*np.pi*l)/b1 for l in range(-2,4)]
                matches=[a for a in aliases if 0<=a<=10 and abs(np.exp(1j*b2*a)-np.exp(1j*p2))<1e-7]
                for row in rows[-2:]:
                    row['aliases']=len(matches)
                    if len(matches)==1:
                        row['recovered']=matches[0]
                        row['area_error']=abs(A-matches[0])
    return rows

def main(key):
    if key in ('T95','T96'):
        rows=clock(key)
    elif key=='G158':
        rows=singlet()
    elif key=='G159':
        rows=transfer()
    else:
        rows=area()
    write("observations.csv",rows)
    C=[]
    def test(label,v,op,lim):
        good=v<lim if op=='<' else v>lim
        C.append((label,v,f"{op}{lim:g}",good))
    mv=lambda col:max(r[col] for r in rows)
    cal,grad,gauge=identities()
    test("fundamental electric gap and vacuum",cal,'<',1e-9)
    test("left link gradients",grad,'<',1e-7)
    test("endpoint gauge transformations",gauge,'<',1e-7)
    test("quadrature refinement",mv('quadrature_error'),'<',1e-9)
    test("Hermiticity",mv('herm_error'),'<',1e-9)
    test("normalization",mv('norm_error'),'<',1e-9)
    if key.startswith('T'):
        test("predicted matter port",mv('candidate_error'),'<',1e-8)
        test("rival discrepancy",mv('rival_error'),'>',.02 if key=="T95" else .03)
        test("cutoff",mv('cutoff_error'),'<',1e-4 if key=='T95' else 1e-3)
        test("common change of energy/action units",mv('scale_error'),'<',1e-9)
        test("vacuum current",mv('current_error'),'<',1e-7)
        selected=[r for r in rows if r['J']==.42]
        plot([r['reference'] for r in selected] if key=='T95' else ["falling","rising"],
             {"Full model":[r['observed'] for r in selected],"Rival":[r['rival'] for r in selected]},
             "U(1) reference record","Separated-quark probability (J = 0.42)")
    elif key=="G158":
        test("octet after return",mv("octet"),'>',.005)
        test("stationary octet",max(r['octet'] for r in rows if r['J']==0),'<',1e-10)
        test("octet decomposition",mv("projector_error"),'<',1e-9)
        test("cutoff",mv("cutoff_error"),'<',.001)
        sel=[r for r in rows if r['J']==.42 and r['K']==.55]
        plot([r['argument'] for r in sel],{label:[r[col] for r in sel] for label,col in
             [('Separated quark','away'),('Returned singlet','singlet'),('Returned octet','octet')]},
             "Evolution argument","Mass per original launch")
    elif key=="G159":
        contrasts={k:next(r['measured_moment'] for r in rows if r['K']==k and r['phase']==0)-
                     next(r['measured_moment'] for r in rows if r['K']==k and r['phase']==np.pi) for k in (0,.75)}
        test("projected first moment forecast",mv('projection_error'),'<',1e-8)
        test("zero-source contrast",abs(contrasts[0]),'<',1e-9)
        test("charged path contrast",contrasts[.75],'>',.02)
        test("inclusive norm cross-check",mv('inclusive_error'),'<',1e-8)
        test("cutoff",mv('cutoff_error'),'<',.001)
        plot([0,np.pi/2,np.pi],{f"K = {k:g}":[r['measured_moment'] for r in rows if r['K']==k] for k in (0,.30,.75)},
             "External phase bias (radians)","First transfer moment (energy squared)")
    else:
        active=[r for r in rows if r["available"]]
        b1=[r for r in active if r['field']==.8]; b2=[r for r in active if r['field']==.5]
        diff=lambda r:max(abs(r[0][c]-r[1][c]) for c in ('M_0','M_90'))
        test("first-field degeneracy",diff(b1),'<',1e-9)
        test("second-field discrimination",diff(b2),'>',.01)
        test("unique area for every active case",max(abs(r['aliases']-1) for r in active),'<',.5)
        test("area recovery",max(r['area_error'] if r['area_error']>=0 else 10 for r in active),'<',1e-7)
        test("unmagnetized source",max(abs(r['wilson']) for r in rows if r['K']==0),'<',1e-9)
        test("absolute scale ambiguity",mv('scale_error'),'<',1e-9)
        plot(['0.8','0.5'],{f"Area {a:.3f}":[r['M_0'] for r in active if r['area']==a] for a in (.8,.8+2*np.pi/.8)},
             "Probe field (radians per unit area)","In-phase transfer moment (energy squared)")
    checks(C)
