"""Independent challenges: rank four, mixed orientation, sensors and losses."""
from guide import *
import numpy as np
import sympy as s
# Rank-4 counterterm vanishes to order >=4 at any lower rank.
t,c=s.symbols('t c')
z=s.Matrix(s.symbols('z0:4'))
xi=s.Matrix([-c,1,0,0])
r=s.sqrt(2)/2
U=s.diag(s.Rational(1,2),r,r,r)+t*xi*z.T
g=s.diag(-1,1,1,1)
# det lemma for rank-one perturbation, evaluate constant + first two coefficients
D=s.expand(-(g+2*U*U.T).det(method='berkowitz'))
D0,D1,D2=[D.coeff(t,i) for i in range(3)]
corr=s.expand(s.Rational(64,9)*U.det()**4).coeff(t,2)
quadratic=-D2/(4*s.sqrt(D0))+D1**2/(16*D0**s.Rational(3,2))+corr
block=(s.hessian(quadratic,list(z))/2).applyfunc(s.factor)
print('rank four',block)
assert s.factor(block.det()-(4*c**2-1)**3*(25*c**2-4)/384)==0
with open('polarization.csv','w') as out:
    wr=writer(out,lineterminator='\n')
    wr.writerow(['channels','F2','packet','dot','det_root','energy','pressure','momentum','max_error'])
    for n in [2,4,8,64,512,4096]:
        ix=np.arange(n);e=np.eye(1,n)[0];b=np.roll(e,1)
        for tag,f2,g in [('scalar',e,e),('second',b,b),('cross',b,e),('mixed',(3*e+4*b)/5,(4*e-3*b)/5),
                         ('collective',np.ones(n)/np.sqrt(n),(-1.)**ix/np.sqrt(n))]:
            for pulse,f in enumerate([e,f2],1):
                f=f/np.sqrt(8)
                for sg in [1,-1]:
                    y=sg*g/np.sqrt(8)
                    # invert incoming map. Compute stress directly from transformed derivatives.
                    mat=np.linalg.inv(np.array([[1,2*(y@y)],[2*(f@f),1]]))
                    a,h=(np.stack([f,y],axis=1)@mat).T
                    v=a+h;w=a-h
                    X=(v@v-w@w)/2;Y=(v@v)*(w@w)-(v@w)**2
                    root=np.sqrt(1-4*X-4*Y)
                    pi=(v+2*((w@w)*v-(v@w)*w))/root
                    Lw=(-w+2*((v@v)*w-(v@w)*v))/root
                    E=pi@v-(1-root)/2;T=-Lw@w+(1-root)/2;M=-pi@w
                    err=max(abs(E-1/3),abs(T-1/5),abs(M),abs(Lw@v-M))
                    assert err<1e-9
                    wr.writerow([n,tag,pulse,round(f@y,12),root,E,T,M,err])
print('120 polarization profiles')
with open('tracking.csv','w') as out:
    wr=writer(out,lineterminator='\n')
    wr.writerow(['high','dF','gap','decision_latest','reach28','free28','tap28','tracking_slack','F1_control_slack','late_intervention_lead'])
    for H,d,h in product(bits,bits,range(1,4)):
        df,dg=offsets(d);F,G=geometry(H,d,h)
        latest=df+4+h+2
        reach=latest+4
        t0=dg+28;tap=time_at(28,dg,F,G,False)+1
        assert reach<t0
        # A co-launched G setting can reach x=4 long before F1
        fslack=28+df-(dg+4)
        assert fslack>0
        # Remove 3/4 energy after the common first pair for a high launch
        lead=dg-df+R(3,2)-R(9,4)
        assert lead<0
        wr.writerow([H,d,h,latest,reach,t0,tap,t0-reach,fslack,lead])
print('side-channel attacks and tail suppression')
# Additive delay vs overlap. Two independently resolved same-direction packets can
# also overlap. Coherence creates a cross term in energy and delays.
with open('composition.csv','w') as out:
    wr=writer(out,lineterminator='\n')
    wr.writerow(['angle_cosine','width','actual_energy','actual_delay','pred_if_independent','error'])
    for u in [R(-1),R(-3,5),R(0),R(3,5),R(1)]:
        for width in [2,4]:
            a=width*(1+u)/4
            wr.writerow([u,width,a,2*a,R(width,2),2*a-R(width,2)])
# permuting labels at nonoverlap does not change delay. Evaluate late tag reversal.
with open('swap.csv','w') as out:
    wr=writer(out,lineterminator='\n')
    wr.writerow(['high','gap','dF','trial','G_delay','original_F1_delay','order_lead_for_original_F1'])
    for H,d,h in product(bits,bits,range(1,4)):
        F,G=geometry(H,d,h);df,dg=offsets(d)
        for tag,P,idx in [('baseline',F,0),('swap',[(32+df,2+6*H),(34+df+6*H+h,4)],1)]:
            t=time_at(32,dg,P,G,False)
            u=time_at(0,P[idx][0],P,G,True)
            assert t-32-dg==R(3,2)*(1+H) and u-P[idx][0]==R(9,4)
            wr.writerow([H,h,d,tag,t-32-dg,u-P[idx][0],t-u])
print('permutation and coherent overlap checks')
# Two material-response controls, unit reference delay times and ideal Fourier phase.
# Calorimeters absorb the pulse. Gains relate input energy to pointer increments.
with open('instruments.csv','w') as out:
    wr=writer(out,lineterminator='\n')
    wr.writerow(['high','dF','gap','material','trigger_F','trigger_G','lead','phaseG_over_pi','phaseF_over_pi','joint_action','area'])
    for H,d,h in product(bits,bits,range(1,4)):
        z=R(9,4);r=R(3,2)*(1+H)
        df,dg=offsets(d)
        # one channel with gain 1 and a second with gain 3/4.
        for name,gain,level in [('reference',R(1),R(1,8)),('compensated',R(3,4),R(3,32)),('raw',R(3,4),R(1,8)),('saturating',R(1,2),R(1,8))]:
            a=R(8,7);b=level/gain*R(64,7)
            lead=dg-df+r-z+b-a
            if name in ['reference','compensated','raw']:assert (lead>0)==bool(H)
            joint=R(9,8)*r
            assert joint==z*R(3,4)*(1+H)
            wr.writerow([H,d,h,name,a,b,lead,r/2,z/2,joint,2*joint])
print('held material gain and phase bookkeeping')
