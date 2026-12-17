"""First-hit constraints. Inputs and thresholds in GeV, natural units."""
from flint import arb as A,ctx
from z3 import Reals, Solver, sat, unsat
def q(name, *given, rival=False):
    s=Solver()
    s.set(timeout=12000)
    s.add(*given)
    r=s.check()
    print(name, r)
    assert r == (sat if rival else unsat)
    if r == sat: print(s.model())
e,b,j,u,p,h,w,v,t,d,y,k,l,c,x,r=Reals('e b j u p h w v t d y k l c x r')
q('single field work',e**2+b**2<=2*w,e*b>w)
q('early cut',w>0,10**10*y<=w,t*10000<=w,(w-y-t)*10000<=9998*w)
q('response memory',d>=0,v>=0,(1+v*d)*r>=d,j>=0,(1+v*d)*r*j<d*j)
q('screening',k>=0,l<=p,k*l>h,j<=h,j>=k*p)
q('zero charge',k==0,k*p<=j,j==0,p==1,rival=True)
q('ohmic bound',c>=0,c<=1,x>=0,r*(1+x)*(1+c*c*x)==(1-c*c)*x,(1+c)*r>1-c)
q('ohmic witness',2*c==1,x==2,r*(1+x)*(1+c*c*x)==(1-c*c)*x,3*r==1,rival=True)
q('large mixing',c>=0,c<=1,(1+c)*r<=1-c,10*r>=9,19*c>1)
q('silent charge',e==3,b==4,u==-4,p==3,e*u+b*p==0,rival=True)
def f(x):
    return x.str(9,radius=False)
for bits in (128,192):
    ctx.prec=bits
    pi=A.pi()
    M=A('2.435e18')
    H=1500**2/(A(3).sqrt()*M)
    rho=pi**2*A('106.75')*170**4/30
    Bmax=(2*rho).sqrt()
    cut=A('.9998')
    print('precision',bits,'H0 rho Bmax',H,rho,Bmax)
    print('f/M q N eta damping mcritGeV logR 0,1,10,100,1000GeV (X = first hit excluded)')
    totals=dict()
    for ff in ['.01','.02','.04','.1']:
        mu=A(2).sqrt()*1500**2/(M*A(ff))
        K=mu/H
        for charge in ['.3','.01','.0001']:
            qx=A(charge)
            for N in (1,100,10**6):
                delta=A('.0001')/(N*mu)
                for eta,tag,nu in [(1,'6H',6*H),(A('.001'),'1e6H',10**6*H),(A('.001'),'TeV',A(1000))]:
                    beta=eta*qx**3/(2*pi**2)
                    r0=beta*delta/(1+nu*delta)*cut*rho/(mu*(N+K)*Bmax)
                    g=pi*Bmax*K/(qx*cut*rho)
                    score=r0.log()
                    assert score>0 or score<0
                    mcrit=(score/g).sqrt() if score>0 else A(0)
                    flags=''
                    for mass in (0,1,10,100,1000):
                        test=score-g*mass**2
                        assert test>0 or test<0
                        flags+='X' if test>0 else '.'
                    print(ff,charge,N,eta if eta==1 else '.001',tag,f(mcrit),f(score),flags)
                    totals[tag]=totals.get(tag,0)+flags.count('X')
    print('excluded of 180 per stress',totals)
    print('mixing and upper heat fraction')
    for eps in ('0','.001','.1','.5','.9','.99','.9999'):
        C=(1-A(eps)**2).sqrt()
        print(eps,(1-C)/(1+C))
    dilution=(A('10.75')/A('106.75'))**(A(4)/3)
    conv=4*A('106.75')/7*dilution
    print('N_eff for X alone, X and psi, X heated by psi annihilation',
          8*dilution/7,22*dilution/7,8*dilution/7*A('2.75')**(A(4)/3))
    goal=conv/(conv+A('.2'))
    eps_min=(1-((1-goal)/(1+goal))**2).sqrt()
    print('DeltaN per hidden/SM ratio, required visible fraction for .2, min eps',conv,goal,eps_min)
    assert eps_min>A('.999')
