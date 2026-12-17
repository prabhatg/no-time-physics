from flint import arb as A,ctx
import z3 as z
def check(name,r,*args):
    s=z.Solver()
    s.add(*args)
    assert s.check()==r
    print(name,r)
t,p,d,k,Y,a,b,v,f,g,q,c,h,x,m,u,r=z.Reals('t p d k Y a b v f g q c h x m u r')
check('sign-degeneracy',z.sat,a==1,b==-1,p==0,a*p==b*p,k>0,Y>0,k*Y*a*b<0)
check('vacuum-calibration',z.unsat,p==0,t==0,k>0,a==1,b==-1,
      z.Or(a*p*k!=b*p*k,a*t*k!=b*t*k,a*p*p*k!=b*p*p*k))
check('aligned',z.unsat,Y>0,k>0,d==k*p*p/2,2*t+d+Y==0,p!=0,k*p*(t+d)==0,d!=Y)
check('reversed',z.unsat,Y>0,k>0,d==-k*p*p/2,2*t+d+Y==0,p!=0,k*p*(t+d)==0)
check('exchange',z.sat,Y==1,a==1,b==-1,c==0,h==-1,c-a/2==h-b/2)
check('screened',z.sat,Y>0,k>0,m>0,m>k*Y/2)
check('det-positive',z.unsat,x>=0,g>0, q>0, (2+x)*(g+q)-g<=0)
check('response',z.unsat,g>0,q>0,(q+g)*r==q,z.Or(r<=0,r>=1))
check('derivative-counterexample',z.sat,g>0,q==g,(q+g)*r==q,(q+g)*u==q+g,r!=u)
check('blind-at-vacuum',z.unsat,q>0,g==0,(q+g)*r==q,r!=1)
check("exchange-potential",z.unsat,(t+d)**2+t**2+2*Y*(t+c*d)!=((t+d)-d)**2+(t+d)**2+2*Y*((t+d)+(c-1)*d))
check("exchange-spin",z.sat,t+d==0,d>0,t!=0)
check("kinetic",z.unsat,t>0,d>0,(t+d)**2==t**2)
for bits in (128,192):
    ctx.prec=bits
    def show(tag,*args):print(bits,tag,*(a.str(10) for a in args))
    M=A('2.435e18')
    f=(M*A('.938272')).sqrt()
    eps=f/(M*A(6).sqrt())
    v=A('1180484.28888')
    k=A('.005')*A('56.5')
    C=A(299792458)
    hc=A('6.62607015e-34')*C/(2*A.pi()*A('1.602176634e-10'))
    rho=5500*C**2/A('1.602176634e-10')*hc**3
    Y=eps*rho
    mu2=k*Y/(2*v**2)
    mu=mu2.sqrt()
    L=hc/mu
    R=A(6371000)
    show('hc,rho,Y,mu_GeV,curvature_scale_GeV4',hc,rho,Y,mu,v**2*mu2)
    show('length_m,critical_R_m,size,efold_s,Dirichlet_size',L,A.pi()*L/2,R/L,L/C,R/(2*A.pi()*L))
    show('critical_density_for_1m_kg_m3',5500*(A.pi()*L/2)**2)
    for U in (A('.0755'), A('.0755','.0005')):
        chi=U**4
        y=Y/chi
        P=(2*y/k).sqrt()
        H=2*chi/f**2
        G=k*Y/v**2
        # Dimensionless eigenvalues of [[1,sqrt(r)], [sqrt(r),2r]]
        r=G/H
        high=(1+2*r+(1+4*r**2).sqrt())/2
        low=r/high
        weight=r/((1-low)**2+r)
        show('chi,y,phi,heavy_lambda_m,light_lambda_m,strength,kinetic_extra',chi,y,P,hc/H.sqrt(),hc/(H*low).sqrt(),weight/3,r)
        show('light_strength_ends', (weight/3).lower(),(weight/3).upper())
        show('response_k=mu,k=sqrt(2)mu,k=mheavy',mu2/(mu2+2*G),G/(G+2*G),H/(H+2*G))
        show('cavity_angle,nEDM_preprint_e_cm,gap',y/2,y/2*A('5e-16'),A('1.8e-26')/(y/2*A('5e-16')))
        show('nEDM_stress_e_cm,gap_floor',y/2*A('5e-16','1.2e-16'),(A('1.8e-26')/(y/2*A('5e-16','1.2e-16'))).lower())
        show('nEDM_sumrules_e_cm',y/2*A('2.4e-16'))
        assert R/L>790 and A.pi()*L/2>A(12560) and A.pi()*L/2<A(12562)
        assert G>0
        assert (2*A.pi()*L/R)**2<A('.5')
        lam=hc/H.sqrt()
        assert R/(2*lam)>A('1e9')
        assert lam<A('.000038')
        assert A('1.389e-17')<weight/3<A('1.467e-17')
        assert A('1.8e-26')/(y/2*A('5e-16','1.2e-16'))>A('3e11')
        assert A('8.49e-28')>v**2*mu2
        cavity=A(1)
        show('cavity_radius_m,interior_deficit_bound,theta_screen_radii',cavity,cavity**2/(2*L**2),cavity/lam)
        assert cavity**2/(2*L**2)<A('8e-9') and cavity/lam>A(25000)
        assert 2*G/(H+2*G)<A('1e-16')
        show('parent_pole_transfer_deficit',2*G/(H+2*G))
        w=f**2*mu2/chi
        show('relative_source_exchange_defect_k=mu',4*w/5)
        assert 4*w/5<A('4e-17')
