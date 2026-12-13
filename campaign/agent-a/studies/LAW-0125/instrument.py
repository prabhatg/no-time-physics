"""Check sign calibration before combining independent words into a task."""
from bounds import *
import numpy as np
from collections import defaultdict

def trial(phase,policy,steer=False,misroute=False):
    amp=defaultdict(complex)
    for j,t,a,b in product(range(4),(0,1),(1,-1),(1,-1)):
        qa=j+1-t;qb=3-j+t
        sig={'copy':a,'constant':1,'negative':-1,'reverse':-a}[policy]
        z=phase*(a*sig if steer else 1)
        s=b*sig*(-1 if misroute else 1)
        out=(min(qa,3),qa==4,min(qb,3),qb==4,a,sig,b,s)
        amp[out]+=np.sin((j+1)*np.pi/5)*a**(1-t)*(z*b)**t/(2*np.sqrt(5))
    r=np.zeros(5)
    for out,w in amp.items():
        a,sig,b,s=out[4:]
        assert sum(out[:4])==4
        r+=abs(w)**2*np.array([1,b,a*b,sig*b,s])
    check(r[0],1)
    return r

def data():
    cal=[];led=[];charge=[];field=[]
    for axis,phase in product((1,-1j),(1,1j,-1,-1j)):
        r=trial(phase*axis,'copy')
        check(r[2],float(V)*(phase*axis).real)
        cal.append(dict(axis=axis,phase=phase,AB=r[2]))
    table('phase',cal)
    tests=[]
    for sig,b in product((1,-1),repeat=2):
        for m in range(1,8):
            q=m+sig*b
            assert 0<=q<=8 and q-sig*b==m and q+8-q==8
            tests.append(dict(sigma=sig,B=b,initial=m,final=q,reverse=q-sig*b))
    table('local',tests)
    for model,pol in product(('ordinary','steer','misroute'),('copy','constant','random','reverse')):
        policies=['constant','negative'] if pol=='random' else [pol]
        mean=sum(np.prod([(1+.6*a*b)/2 for a,b in zip(tags,tags[1:])])/2*
             trial(np.prod(tags),mode,model=='steer',model=='misroute')/len(policies)
             for tags in product((1,-1),repeat=4) for mode in policies)
        for err in (0,1):
            if err and (model!='ordinary' or pol!='copy'):continue
            p=(1+mean[4]*(.9 if err else 1))/2
            T=float(tail(4,p))
            for d in (0,3,19,67):
                scale=.9 if err else 1.;L=22+d
                # Endpoint launched, n-site path. Each interior 1/(n+1), each end 3/(2n+2).
                arrival=scale*T
                motor=arrival/2;flight=arrival*(d+1)/(2*L+1)
                stopped=scale*(1-T)*1.5/22
                paid=arrival/(2*L+1)
                other=scale-motor-flight-stopped-paid
                check(other,arrival*20.5/(2*L+1)+scale*(1-T)*20.5/22)
                led.append(dict(model=model,policy=pol,d=d,noisy=err,cleanMeanB=mean[1],
                   cleanAB=mean[2],cleanSelectorB=mean[3],positiveDeposit=p,eligibility=T,
                   failed=1-scale,unsettled=other,blockedAtEnd=stopped,atEmitter=paid,inFlight=flight,
                   spinning=motor,observedPositive=motor*(.8*.95 if err else 1),
                   observedNegative=motor*(.8*.05 if err else 0),unread=motor*(.2 if err else 0)))
    table('ledger',led)
    # Load, stake and receiver energy on the settled part of the path.
    for kind in ('single','even_only','companion','dark4','reverse4'):
        for k in range(5):
            load=2*k;stake=8-load
            enabled=load>4 and kind!='even_only'
            extra=int(kind=='companion' and enabled)
            sent=int(enabled)
            held=sent*int(kind=='dark4' and k==4)
            motor=sent-held
            sign=motor*(-1 if kind=='reverse4' and k==4 else 1)
            saved=load-sent-extra
            assert saved+stake+extra+held+motor==8
            if sent:assert saved>=4 and saved+extra+1==load
            if kind in ('even_only','companion'):assert saved%2==0
            charge.append(dict(kind=kind,K=k,load=saved,stake=stake,aux=extra,carrier=held,
                   rotor=motor,signedRotor=sign))
    table('charge',charge)
    for ratio,orientation,specific in product((1,2,3),(-1,1),(1,-1)):
        # Counter-rotating rings. Equal specific charge, fixed inertias by changing masses.
        spin=orientation*(1-ratio**-3)
        field.append(dict(radiusRatio=ratio,handedness=orientation,chargeSign=specific,
             normalizedB=specific*spin,normalizedFrame=spin))
    table('field',field)
    attacks=[]
    for label,p in [('copy',float(P)),('blind',.5)]:
        p3=binom(4,3,p);p4=p**4
        attacks.append(dict(policy=label,ideal=(p3+p4)/2,evenOnly=0,companion=(p3+p4)/2,
            dark4=p3/2,dark3=p4/2,reversed4Signed=(p3-p4)/2,wrongFeed=(p3+p4)/2))
    table('attacks',attacks)
    print('active policy tests',len(led),'manual phase settings',len(cal))
    print(led[1]);print(led[5]);print(attacks)
if __name__=='__main__':data()
