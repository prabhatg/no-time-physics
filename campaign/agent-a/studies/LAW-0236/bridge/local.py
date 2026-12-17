from flint import arb as A,ctx
import z3 as z
ctx.prec=180
p=A('.0086543123993')
c=p/(1-2*p)
def test(label,*cond,want=z.unsat):
    s=z.SolverFor('QF_NRA');s.add(*cond)
    out=s.check()
    print(label,out)
    assert out==want
a,b,k=z.Reals('a b k')
test('visible inverse',a<b,k>=0,3*a+k*a**3>=3*b+k*b**3)
test('hidden inverse',0<a,a<b,k>=0,a**3+k*(a-1)**3>=b**3+k*(b-1)**3)
test('outside nonnegative coefficient',a<b,k==-3,a<1,b<1,3*a+k*a**3==3*b+k*b**3,want=z.sat)
test('Jacobian nonzero',a>0,b>0,k>=0,(1+k*(a-1)**2)*(b**2+k*(b-1)**2)<=0)
def root(fun,target,low,high):
    # Enclose the inverse for the entire target ball by bracketing its endpoints.
    def side(t,index):
        l,h=A(low),A(high)
        assert fun(l)<t and fun(h)>t
        for _ in range(128):
            x=(l+h)/2
            if fun(x)<t:l=x
            elif fun(x)>t:h=x
            else:break
        assert fun(l)<t and fun(h)>t
        return [l,h][index]
    out=side(target.lower(),0).union(side(target.upper(),1))
    return out
def invert(F,D,k):
    f=lambda y:y**3-1+k*(y-1)*(y-1)*(y-1)
    g=lambda t:3*t+k*t**3
    z=root(g,D-F,'-.31','.21')
    u=1/(1-z)
    x=F*u*u
    v=root(f,x/c-f(u),'.95','4.21')
    assert u>A('.5') and u<A('2.5') and v>u and v>1 and v<7
    R=x/v**2+g(1-1/v)
    chi=R/D*(v/u)**4
    assert F>0 and D>0 and R>0 and chi>1
    # Differentiate with respect to visible ln(a), using conserved chi.
    # Fdot= -4D-alpha*udot, x=F*u^2.
    # (2Fu-alpha*u^2-l) udot - r vdot = 4D*u^2.
    # Differentiate x/v^2 +g(1-1/v) - chi D u^4 / v^4=0.
    alpha=3*(1+k*z*z)/u**2
    beta=3*(1+k*(1-1/v)**2)/v**2
    l,r=[3*c*(y*y+k*(y-1)*(y-1)) for y in [u,v]]
    A1,B1,C1=2*F*u-alpha*u*u-l,-r,4*D*u*u
    A2,B2,C2=l/v**2-4*R/u,r/v**2-2*x/v**3+beta+4*R/v,-4*R
    det=A1*B2-A2*B1
    assert not det.contains(0)
    du,dv=(C1*B2-C2*B1)/det,(A1*C2-A2*C1)/det
    dx=l*du+r*dv
    hub=1-du/u
    right=hub+dv/v
    assert hub>0 and right>0
    L=4+(-4*D-alpha*du)/F
    H=4+(dx/x-2*dv/v)/right
    for y,n,C in [(u,u/hub,L),(v,v*right/hub,H)]:
        tt,gg=1/n-1,1/y-1
        assert (C*x/y**2-3*(tt+3*gg)-k*(gg*gg*gg+3*tt*gg**2)).contains(0)
    return [u,v,R,chi,L,H]
for v in ['1.003','1.2','2']:
    F=c*(A(v)**3-1)
    D=F
    print('v0',v,'F=D',F.str(12))
    for error in ['0','.0001','.01']:
        box=F*(1+A(0,A(error)))
        states=[]
        for k in [0,4]:
            res=invert(box,box,k)
            if not k:
                assert res[0].contains(1) and res[1].contains(A(v))
            states.append(res)
            print('error k u v R chi C_L C_R',error,k,*[a.str(10) for a in res])
        delta=states[0][-2]-states[1][-2]
        print('C0-C4',delta.str(10))
        if v=='1.2' and error=='0':assert not delta.contains(0)
def refine(v,level0,level4):
    F=c*(A(v)**3-1)
    for k,level in [(0,A(level0)),(4,A(level4))]:
        todo=[(A('.99'),A('1.01'),A('.99'),A('1.01'),0)]
        n=0
        while todo:
            a,b,d,e,depth=todo.pop()
            y=invert(F*a.union(b),F*d.union(e),k)[-2]
            n+=1
            if y>level if k==0 else y<level:continue
            assert depth<20
            if depth%2==0:
                m=((a+b)/2).mid()
                todo.extend([(a,m,d,e,depth+1),(m,b,d,e,depth+1)])
            else:
                m=((d+e)/2).mid()
                todo.extend([(a,b,d,m,depth+1),(a,b,m,e,depth+1)])
        print('1% certified v,k,level,boxes',v,k,level.str(4),n)
refine('1.2','.8','.77')
refine('2','1.1','.95')
F=c*(A('1.003')**3-1)
L=invert(F,F,0)[-2]
box=F*(1+A(0,A('.0001')))
invert(box,box,4)
B=F*A('1.0001')
lo=invert(F,F,4)[-2]
hi=invert(B,B,4)[-2]
assert lo<L and L<hi
print('dilute .01% exact alias by continuity',lo.str(10),L.str(10),hi.str(10))
