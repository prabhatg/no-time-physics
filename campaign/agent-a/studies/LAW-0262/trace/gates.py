from flint import arb as A,ctx
import z3 as z
x,y,r,p,s,g,b,d,u,v,w=z.Reals("x y r p s g b d u v w")
def test(name,ans,*args):
    q=z.SolverFor('QF_NRA')
    q.add(*args)
    assert q.check()==ans
    print(name,ans)
test('EinsteinShift',z.sat,x+y==0,x>0,b>0,4*b*x>1)
test('matterShift',z.unsat,x+y==0,x>0,b>0,4*b*(x+y)>1)
test('force',z.sat,x==1,y==1,d==0,g>0,v==2*g*x,w==0,v!=w)
test('thermo',z.unsat,r>0,g>0,r*x==g*y,x<0,y>0)
test('smallAngle',z.unsat,p>0,x>0,y>p*x,y+x*s==0,s>=-p)
test('stationary',z.unsat,x>0,y>0,x*s+y*b==0,x*b-y*s>0,b*b+s*s==1,s>=0)
test('sameClock',z.sat,r==1000,v==2,w==1,u==r*v,y==r*w,u!=y)
test('resonance',z.unsat,u>=.12,u<=.65,2*u*u>=1)
test('stabilize',z.sat,g>0,x>0,y>g*x,v==g-y/x,v<0)
test('adiabatic',z.unsat,r>=0,p>=0,r*p==0,r>0,p>0)
def out(k,*args):print(k,*[i.str(12) for i in args])
for ctx.prec in [150,240]:
    M=A("2.435e18")
    f=(M*A(".938272")).sqrt();e=f/(A(6).sqrt()*M)
    chi=A('.0755')**4
    out('epsilon omega/h min w',e,(A('.00032795')/(2*e)).sqrt(),2*e)
    for n in [1,2]:
        for screen in ['1e-10','3.6e-11']:
            # Exact cold torque at -theta_max for J>0 or +theta_max for J<0
            d=A(screen)
            J=n*chi*d.tan()/(4*e)
            l=4*e*d.sin()
            out('n'+str(n)+' theta Jgate+ Jgate- fourthRootMeV',d,J*l.exp(),J*(-l).exp(),1000*J.sqrt().sqrt())
            assert J*(-l).exp()>J*A('.999999999999999999')
        for val in ('2.5e-47','.003375','1e8'):
            v=A(val)
            out('source'+str(n)+' J Y/X',v,4*e*v/(n*chi))
    for temp in ['.155','2.91','160','2500']:
        t=A(temp)
        X=chi/(1+(t/A('.15'))**8)
        out('T chi effectiveJgateSmallAngle',t,X,X*A('1e-10')/(4*e))
    # Independent checks over prescribed EOS boxes.
    assert (A('.00032')/(2*e)).sqrt()>790
    out('chi^.5 f divided by .44eV',chi.sqrt()*f/(A('.44e-9')))
