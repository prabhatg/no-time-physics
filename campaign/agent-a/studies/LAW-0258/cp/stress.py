from flint import arb as A,ctx
import z3 as z
x,y,c,b,p,n,u,v,s,g,w,m,f=z.Reals('x y c b p n u v s g w m f')
def test(tag,r,*args):
    t=z.Solver()
    t.add(*args)
    assert t.check()==r
    print(tag,r)
    if r==z.sat:print(t.model())
test('ordinary_CP',z.unsat,b==-b,b*b*6==1)
test('vacuum',z.unsat,x+y==0,c==4*b*(x+y),c!=0)
test('misaligned',z.unsat,x-y==.00000001,x+y==0,x<=.0000000001)
test('odd',z.sat,x>0,y==0,2*x+y+c==0,c!=0)
test('spin',z.unsat,g*m==-b*c*c*s,w*f==-n*c*s,c*w*f*b!=n*m*g)
test('isoscalar',z.unsat,p<=-.44,n>=-.05,p+u==n+u)
test('silent',z.sat,p==-.47,n==-.02,p+.88*u-.39*v==0,n+.88*v-.39*u==0)
test('magnetic',z.sat,p==-.47,n==-.02,p+u==(-1.46)*(n+u),u!=0)
test('clock',z.unsat,x>0,y>0,(x+y)**2==(x-y)**2)
test('unseen_density',z.sat,m>0,x>0,y>0,m-x<0,m-x+y>0)
test('aligned',z.unsat,x>0,x==y,v==21*(x-y)+105*(x-y)**2+105*(x-y)**3,v!=0)
test('counterterm',z.sat,x>0,y==0,21*x+105*x*x+105*x*x*x+c==0)
for k in (128,192):
    ctx.prec=k
    def show(name,*values):
        print(k,name,*(v.str(12) for v in values))
    M=A('2.435e18');P=A('.938272');F=(M*P).sqrt()
    B=1/A(6).sqrt();eps=B*F/M
    light=A(299792458);hc=A('1.97326980459e-16')
    G=A('6.67430e-11','1.5e-15')
    v=A('1180484.28888');mI=A('10.7819495619');G0=A(1500)
    def variance(l):
        return (l*l-mI*mI*(1+(l/mI)**2).log())/(16*A.pi()**2*v**2)
    def shifted(d):return A('.005')*(21*d+105*d**2+105*d**3)/2
    for d in [mI**2/(16*A.pi()**2*v**2),variance(G0)]:
        show('d,theta,-2bare,relative_alignment_1e-11',d,shifted(d),A('.005')*21*d/2,A('1e-11')/shifted(d))
    assert shifted(variance(G0))>A('1e-10')
    assert shifted(mI**2/(16*A.pi()**2*v**2))<A('1e-11')
    for thresh in [A('1e-10'),A('1e-11')]:
        a,b=A(110),A(1550)
        for _ in range(48):
            l=(a+b)/2
            if shifted(variance(l))>thresh:b=l
            else:a=l
        assert shifted(variance(a))<thresh<shifted(variance(b))
        show('cutoff GeV at screen',thresh,a,b)
    for R in [A('.0755'),A('.0755','.0005')]:
        chi=R**4;q=(2*chi).sqrt();mass=q/F
        L=hc/mass
        show('χ4root,f,eps,m_meV,L_um',R,F,eps,mass*10**12,L*10**6)
        show('one_sector_meV,gap,period_ps',mass*10**12/A(2).sqrt(),16*A(2).sqrt()/(mass*10**12),L*2*A.pi()/light*10**12)
        d=A('52e-6');t=A('100e-6')
        g=A(2)*A.pi()*G*19300*L/3*(-d/L).exp()*(1-(-t/L).exp())
        kappa=M/(B*F)
        p=A('-.47','.03'); n=A('-.02','.03')
        show('a,gap_shift_1pct_m,kappa,ratioP,ratioN,diff,diff_times_length_m',g,-L*A('.99').log(),kappa,p*kappa,n*kappa,(p-n)*kappa,(p-n)*M*hc/(B*q))
        show('central Ωp,Ωn,Ωdiff,transfer_m',*(v.mid() for v in [g*A('-.47')*kappa/light,g*A('-.02')*kappa/light,g*A('-.45')*kappa/light,A('-.45')*M*hc/(B*q)]))
        def ends(ball):return (ball.lower(),ball.upper())
        show('OmegaP and transfer_m endpoints',*ends(g*p*kappa/light),*ends((p-n)*M*hc/(B*q)))
        show('OmegaP,OmegaN,OmegaDiff',g*p*kappa/light,g*n*kappa/light,g*(p-n)*kappa/light)
        show("1000s delta_v/c,proton phase,ideal SQL spin number",1000*g/light,1000*g*A("-.47")*kappa/light,1/(1000*g*A("-.47")*kappa/light)**2)
        assert -A('1e-9') < g*p*kappa/light < -A('1e-11')
        gs=P*B/M;gp=p*P/F;gn=n*A('.939565')/F
        bound=A('8.3e-28')
        largest=gs*A('.05')*A('.939565')/F*L**2
        show('gs,gp,gn,UCN_upper_m2,gap',gs,gp,gn,largest,bound/largest)
        for maxangle in [A('1e-10'),A('1e-11')]:
            show('angle,J_GeV4,odd_GeV4',maxangle,chi*maxangle/(2*eps),2*chi*maxangle)
        # Two-sector phase mismatch with a Jordan constant chosen to cancel the true minimum
        gap=A('1e-8')/2
        show('pole_fractional_shift_visible_vacuum',1-(-eps*gap.sin()).exp()**2*gap.cos().sqrt())
        zq=A('.48');r=zq/(1+zq)**2
        D=r*A('.050')
        show('D,ncrit_fm-3,relative_charge_per_1e-10',D,2*chi/D/(hc*10**15)**3,D*A('1e-10')/(P*eps))
        rho=A('.4')*(hc*100)**3
        ang=(rho/chi).sqrt()
        show('theta_halo,common,clock_2w,clock_w_1e-10',ang,eps*ang,D/P*ang**2/8,D/P*ang*A('1e-10')/2)
        # KSVZ derivative coupling UV shifts at the central values
        show('silent_u,v',A('.49')/A('.98')+A('.45')/A('2.54'),A('.49')/A('.98')-A('.45')/A('2.54'))
