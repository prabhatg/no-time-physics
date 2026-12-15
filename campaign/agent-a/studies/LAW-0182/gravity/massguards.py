from z3 import *
print('Z3',get_version_string())
def verify(label,*constraints,witness=None):
    solver=Solver()
    solver.set(timeout=5000)
    solver.add(*constraints)
    ans=solver.check()
    print(label,ans)
    if witness:
        assert ans==sat
        m=solver.model()
        print([(str(x),str(m.eval(x))) for x in witness])
        assert all(is_true(m.eval(c)) for c in constraints)
    else:
        assert ans==unsat
a,b,t,g,u,v=Reals('a b t g u v')
verify('mass-ratio',b>a,a>1,t>=-1,t<=1,Or((b-t)*(a+1)<(b+1)*(a-t),(b-t)*(a-1)>(b-1)*(a-t)))
verify('pairing-gain',t>0,t<1,(1+t**3)*(1-t)>=(1+t)*(1-t**3))
verify('upper-count-24-complex',g>3,u<=48,v<=2,u+v-4>=24*g*Q(99,100))
verify('normalization',a>=1,b>a,t>0,u==t*(a+1),v==t*(b+1),v-u!=t*(b-a))
verify('common-shift',a==1,b==2,t==5,g==b-a,g==(b+t)-(a+t),u==4*t,u>0,witness=[a,b,t,g,u])
verify('lapse',a==1,b==Q(9,10),g==0,t==1,u==g*(a-b),v==t*(a-b),u!=v,witness=[a,b,u,v])
verify('lapse-flat',a==b,u==g*(a-b),v==t*(a-b),u!=v)
verify('rescaled-lapse',a>0,b>0,t>0,(t*a)*b!=(t*b)*a)
verify('counterterm',a==Q(-2667,100000),a-48*b==1,witness=[a,b])
