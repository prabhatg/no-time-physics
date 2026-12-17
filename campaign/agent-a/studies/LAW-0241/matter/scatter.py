"""Retrospective screening and separable-potential nullspace. MeV and fm."""
from flint import arb as R,ctx
import csv
import z3 as z
ctx.prec=256
pi=R.pi()
mn,mp,hc,L=map(R,['939.56542194','938.27208943','197.32698046','140'])
mu=mn*mp/(mn+mp)
def row(name,*args):
    print(name,*[x.str(11,radius=False) for x in args])
def mom(T,rel=False):
    # p in MeV
    return mp*(2*mn*T+T*T).sqrt()/((mn+mp)**2+2*mp*T).sqrt() if rel else mp*(2*mn*T).sqrt()/(mp+mn)
def lengths(s,f):
    x=((100*s/pi-f*f)/12).sqrt()
    return f/2+x,f/2-3*x
def H(k,a,i):
    x=k*hc/L
    if i==0:return -1/a+2*k*x.atanh()/pi
    if i==1:
        u=x*pi.sqrt()/2
        return -(u*u).exp()/a + k*u.erfi()
    v=x*pi/4
    return -(1+v*v)**2/a + k*v*(3+v*v)/2
def total(k,h,b,r,P=R(0)):
    return pi/100*(3/(h*h+k*k)+1/((-1/b+r*k*k/2+P*k**4)**2+k*k))
with open('records.csv') as fp:
    table=[list(map(R,r)) for r in list(csv.reader(fp))[1:]]
for label,s,ds,f,df in [('Houk','20.436','.023','-3.756','.009'),('Dilg','20.491','.014','-3.7384','.002')]:
    a,b=lengths(R(s),R(f))
    if label=='Houk':a0,b0=a,b
    row(label+' central triplet and singlet',a,b)
    for i,name in enumerate(['sharp','Gaussian','Yamaguchi']):
        targets=[]
        for T,obs,err in table:
            k=mom(T)/hc
            h=H(k,a,i)
            v=total(k,h,b,R('2.7'))
            # k cot δ <0 on the 0<δ<π branch
            assert h<0
            angle=180*(1+(k/h).atan()/pi)
            tt=3*pi/(100*(h*h+k*k))
            r=2*((pi/(100*(obs-tt))-k*k).sqrt()+1/b)/(k*k)
            targets.append((k*k,r))
            row(name+' T k aH phase sigma sigma/sigma0 standardized offset r_exact',T,k,a*h,angle,v,v/R(s),(v-obs)/err,r)
            assert (total(k,h,b,r)-obs).contains(0)
            # Test fixed sharp example, then lower envelope over all nuisance windows
            if i==0:assert abs(total(k,h,b,R(3))-obs)<2*err
            # Direct endpoint extrema. a_t increases with f and sigma. a_s decreases with sigma, increases with f.
            # H_t<0 increases as a_t grows. H_s>0 decreases as |a_s| grows.
            # Minimize triplet at smallest a_t and singlet at smallest |a_s|.
            sm=R(s)-2*R(ds)
            amin=lengths(sm,R(f)-2*R(df))[0]
            bmax=lengths(sm,R(f)+2*R(df))[1]
            aBox,bBox=lengths(R(s,2*R(ds)),R(f,2*R(df)))
            assert aBox>0 and bBox<0 and H(k,aBox,i)<0
            assert (R(f,2*R(df))**2*4<100*sm/pi) # ample derivative margin for triplet sign
            for rel in [False,True]:
                kr=mom(T,rel)/hc
                assert H(kr,aBox,i)<0 and -1/bBox+kr**2-kr**4>0
                floor=total(kr,H(kr,amin,i),bmax,R('3.5'),R(1))
                row('min rel='+str(rel)+' sigma leftover above allowance',floor,floor-obs*R('1.005')-2*err)
        (u,r1),(v2,r2)=targets
        P=(r2-r1)/(2*(v2-u));r=r1-2*P*u
        row('two-point singlet r P',r,P)
        for T,obs,err in table:
            k=mom(T)/hc
            assert (total(k,H(k,a,i),b,r,P)-obs).contains(0)

# Perturb the form factor² on four bands. Analytic signed minors keep calibration exact.
bins=[(R(a),R(b)) for a,b in [(2,18),(25,32),(40,76),(80,140)]]
def pv(t,a,b):
    assert t<a or t>b
    return abs(((t+b)*(t-a))/((t-b)*(t+a))).log()/(2*t)
def cofs(m):
    out=[]
    for j in range(4):
        a,b,c=[i for i in range(4) if i!=j]
        val=sum(m[0][i]*(m[1][k]*m[2][l]-m[1][l]*m[2][k]) for i,k,l in [(a,b,c),(b,c,a),(c,a,b)])
        out.append((-1)**j*val)
    return out
W=[[b-a for a,b in bins]]+[[pv(mom(T),a,b) for a,b in bins] for T,_,_ in table]
C=cofs(W)
J=max(range(4),key=lambda j:float(abs(C[j])))
assert abs(C[J])>0 and all(abs(C[J])>abs(C[j]) for j in range(4) if j!=J)
C=[c*R('.9')/abs(C[J]) for c in C]
assert all(abs(c)<1 for c in C)
for r in W:assert sum(c*u for c,u in zip(C,r)).contains(0)
row('perturbation coefficients',*C)
def pole(e):
    def f(y):
        return 2*y/pi*((L/y).atan()+e*sum(c*((b/y).atan()-(a/y).atan()) for c,(a,b) in zip(C,bins)))-hc/a0
    x,y=R(1),R(500)
    assert f(x)<0 and f(y)>0
    for _ in range(128):
        m=(x+y)/2
        if f(m)>0:y=m
        else:
            assert f(m)<0
            x=m
    return x.union(y)**2/(2*mu)
t=mom(R(4))
print('p at 4 MeV',t.str(10,radius=False))
for e in [-1,0,1]:
    Bind=pole(e)
    ht=H(t/hc,a0,0)
    # Principal value when t inside a band: split PV analytically
    d=0
    run=R(1)
    for c,(a,b) in zip(C,bins):
        d+=c*abs(((t+b)*(t-a))/((t-b)*(t+a))).log()/(2*t)
        if a<t and t<b:run+=e*c
    ht=(ht+2*t*t*e*d/(pi*hc))/run
    row('e='+str(e)+' B Bscaled 4MeV aH sigma',Bind,2*mu*Bind*(a0/hc)**2,ht*a0,total(t/hc,ht,b0,R(3)))
# Confirm all strict screens and the wide-corner witness explicitly.
for s,ds,f,df in [('20.436','.023','-3.756','.009'),('20.491','.014','-3.7384','.002')]:
    a,b=lengths(R(s),R(f))
    sm=R(s)-2*R(ds)
    amin=lengths(sm,R(f)-2*R(df))[0]
    bmax=lengths(sm,R(f)+2*R(df))[1]
    assert R(f,2*R(df))**2*4<100*sm/pi
    T,o,err=table[1]
    for rel in [False,True]:
        k=mom(T,rel)/hc
        for i in [1,2]:
            assert total(k,H(k,a,i),b,R('3.5'))>o+2*err
            if i==2 or s=='20.491':
                assert total(k,H(k,amin,i),bmax,R('3.5'),R(1))>o*(1+R('.005'))+2*err
        if s=='20.436':
            A,B=lengths(sm,R(f)-2*R(df))
            for T0,o0,e0 in table:
                p=mom(T0,rel)/hc
                obs=total(p,H(p,A,1),B,R('3.5'),R(1))
                assert abs(obs-o0)<o0*R('.005')+2*e0
                row('Houk widened Gaussian',T0,obs)
# Polynomial control in fm units
z1,z2=[(mom(T)/hc)**2 for T,_,_ in table]
for c in [-1,0,1]:
    # strictly increasing on [0,.27]
    u=R('.27');w=u*hc/L
    slope=1-2*(w.atan()+w/(1+w*w))/pi-2*u*((u*u+z1)*(u*u+z2)+u*u*(2*u*u+z1+z2))
    assert slope>R('.5')
    def res(y):
        return y*(1-2*(y*hc/L).atan()/pi)-1/a0-c*y*y*(y*y+z1)*(y*y+z2)
    x,y=R(0),u
    assert res(x)<0 and res(y)>0
    for _ in range(125):
        v=(x+y)/2
        if res(v)>0:y=v
        else:
            assert res(v)<0
            x=v
    row('coefficient='+str(c)+' derivative floor and B',slope,(hc*x.union(y))**2/(2*mu))

# Real algebra independent of Arb
def check(name,*cs,sat=False):
    solver=z.SolverFor('QF_NRA')
    solver.add(*cs)
    out=solver.check()
    assert out==(z.sat if sat else z.unsat)
    print(name,out)
    if sat:
        model=solver.model()
        assert all(z.is_true(model.eval(e,model_completion=True)) for e in cs)
u,v,x,y,p,q,z0,g,r=z.Reals('u v x y p q z0 g r')
check('triplet screen',0>x,x>y,u>0,v>0,g>0,p>0,u*(x*x+g)==p,v*(y*y+g)==p,u<=v)
check('no singlet compensation',u>=z.Q(2577,1000),v>=0,u+v<=z.Q(2556,1000))
check('shape samples blind',u>0,v>0,u<v,x!=0,y==u,x*y*(y-u)*(y-v)!=0)
check('pole moves',u>0,v>0,y>0,x>0,x*(-y)*(-y-u)*(-y-v)>=0)
check('extraneous scale',u>0,x>0,p>0,v==u*x,y==p*x,u*y!=v*p)
check('complementary singlet',x==2,y==1,u==1,v==2,x+u==y+v,sat=True)
# LAW-0240 review: contact slope versus two-parameter effective range
for label,a,r in [('B',R('5.419'),R('1.753')),('sharp',a0,4*hc/(pi*L))]:
    g=(1-(1-2*r/a).sqrt())/r
    g2=(1+(1-2*r/a).sqrt())/r
    assert 1-r*g>0 and 1-r*g2<0
    row(label+' a r zero-range B ERE B second root fm^-1', a,r,hc**2/(2*mu*a**2),(g*hc)**2/(2*mu),g2)
for g in [R(1),R('1.1')]:
    row('one loop nf=3 g Lambda/mu',g,(-8*pi*pi/(9*g*g)).exp())
# Check finite-momentum holdout split
assert pole(-1)>R('4.45') and pole(0)<R('2.23') and pole(1)<R('1.19')
