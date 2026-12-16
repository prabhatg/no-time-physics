from sympy import Matrix, eye, zeros, diag, Rational as R, I, trace, simplify
from z3 import Real, Solver, unsat, sat, Q

G=diag(1,-1,-1,-1)
Id=eye(4)
sigma=[Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]]),diag(1,-1)]
g=[diag(1,1,-1,-1)]+[zeros(2).row_join(s).col_join((-s).row_join(zeros(2))) for s in sigma]
idx=range(4)
def slash(k):
    return sum((g[i]*G[i,i]*k[i] for i in idx),zeros(4))
def sq(k):
    return (k.T*G*k)[0]
def ward(T,k,l):
    return list((G*k).T*T)+list(T*(G*l))
def normsq(vec):
    return sum(v.conjugate()*v for v in vec).expand()
def sample():
    p=Matrix([R(5,4),0,0,R(3,4)])
    f=Matrix([p[0],0,0,-p[3]])
    k=Matrix([R(1,3),R(3,4),0,-R(3,4)])
    l=f-p-k
    assert sq(p)==sq(f)==1
    u=eye(2).col_join(sigma[2]/3)
    bar=eye(2).row_join(sigma[2]/3)
    assert (slash(p)-Id)*u==zeros(4,2) and bar*(slash(f)-Id)==zeros(2,4)
    def line(a,b,neg):
        r=p+a
        e=R(5,4)
        assert sq(r)==r[0]**2-e**2+1
        s=0
        D=zeros(4)
        for sign in (1,-1) if neg else (1,):
            w=sign/(2*e*(r[0]-sign*e))
            s+=w
            D+=w*(slash(r)+Id+(sign*e-r[0])*g[0])
        if neg:
            assert s==1/(sq(r)-1) and (slash(r)-Id)*D==Id
        return [s*(2*p+a)*(2*r+b).T]+[Matrix(4,4,lambda i,j:(bar*g[j]*D*g[i]*u)[h,d]) for h in range(2) for d in range(2)]
    def product(a,b,h):
        # Lowered photon propagator numerators on both exchanged lines.
        def prop(q):
            return G+h*(G*q)*(G*q).T/sq(q)
        return trace(a.T*prop(k)*b*prop(l))
    for name,neg,cross,sea in [('full',1,1,1),('positive only',0,1,1),('one order',1,0,1),('no seagull',1,1,0)]:
        A,B=line(k,l,neg),line(l,k,neg)
        T=[a+cross*b.T for a,b in zip(A,B)]
        v=ward(T[0]-2*sea*G,k,l)
        w=sum([ward(d,k,l) for d in T[1:]],[])
        print(name,'scalar',normsq(v),'spinor',normsq(w))
        assert (normsq(v)==0)==(name=='full')
        assert (normsq(w)==0)==(name in ['full','no seagull'])
        # Can a constant scalar seagull repair every component?
        c=Real("c")
        S=Solver()
        S.add([Q(int(a.p),int(a.q))==c*Q(int(b.p),int(b.q)) for a,b in zip(ward(T[0],k,l),ward(G,k,l))])
        result=S.check()
        print('scalar seagull repair',result)
        assert result==(sat if neg and cross else unsat)
        if result==sat:
            S.add(c!=2)
            assert S.check()==unsat
        T[0]-=2*sea*G
        # Particle B in the CM takes the reversed transfers. The reversed
        # line tensor B is A's conjugate with external spin labels swapped.
        diff=[product(z,z.conjugate(),-1)-product(z,z.conjugate(),0) for z in T]
        print('Landau minus Feynman, scalar and spin diagonal 00',diff[0],diff[1])
        assert (diff[0]==0)==(name=='full')
        assert (normsq(diff[1:])==0)==(name in ['full','no seagull'])
    X=(k.T*G*l)[0]*G-l*k.T
    assert normsq(ward(X,k,l))==0
    print('virtual t, k^2, l^2',sq(f-p),sq(k),sq(l))
if __name__=='__main__':
    sample()
