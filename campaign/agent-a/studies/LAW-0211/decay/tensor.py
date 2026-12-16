from sympy import Matrix as M, eye, zeros, I, Rational as R, trace
from itertools import permutations,product
from math import prod
S=[M([[0,1],[1,0]]),M([[0,-I],[I,0]]),M([[1,0],[0,-1]])]
g=[eye(2).row_join(zeros(2)).col_join(zeros(2).row_join(-eye(2)))]
g+=[zeros(2).row_join(s).col_join((-s).row_join(zeros(2))) for s in S]
def slash(q):return q[0]*g[0]-sum((q[i]*g[i] for i in (1,2,3)),zeros(4))
p=M([1,0,0,0])
def panel(a,b,c):
    h=R(2,a+b+c)
    K=[h*M(v) for v in [[a,a,0,0],[b,0,b,0],[c,-a,-b,0]]]
    assert sum(K,zeros(4,1))==2*p
    assert all(slash(k)**2==zeros(4) for k in K)
    E=[[M([0,0,0,1]),M([0,k[2],-k[1],0])/k[0]] for k in K]
    x=[k[0] for k in K]
    def tree(V,local):
        B=zeros(2)
        for i,j,k in permutations(range(3)):
            A=slash(V[k])*(eye(4)+slash(K[k]-p))*slash(V[j])*(eye(4)+slash(p-K[i]))*slash(V[i])
            B-=A[2:,:2]*(x[j]/4 if local else 1/(4*x[i]*x[k]))
        return B.applyfunc(lambda x:x.expand())
    W=0
    for V in product(*E):
        A=tree(V,False)
        assert trace(A)==0
        for i in range(3):
            U=list(V);U[i]=K[i]
            assert tree(U,False)==zeros(2)
        # arbitrary gauge shifts with a nonzero time component
        U=[v+(i+1)*K[i] for i,v in enumerate(V)]
        T=[x[i]*u-u[0]*K[i] for i,u in enumerate(U)]
        assert tree(T,True)==prod(x)**2*A
        W+=sum(abs((trace(s*A)/2).expand())**2 for s in S)
    D=sum((1-u)**2*u**2 for u in x)/prod(x)**2
    print(tuple(x),W,D,W/D)
    return W/D
assert panel(3,4,5)==panel(5,12,13)==panel(8,15,17)==8
