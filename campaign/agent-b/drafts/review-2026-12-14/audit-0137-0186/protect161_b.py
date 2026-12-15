"""Agent B independent check of the LAW-0161 protected-branch argument.
Single grading variable q stands for the positive-degree exponential variables.
1. If W=(X-chi)^2 H with H(0)=u/2, integrating out X gives zero critical value to all orders.
2. Generic recursion: zero critical value at degree 2n forces 2u A_2n = B_n^2,
   so a B_n not divisible by u makes A_2n singular at u=0.
3. Controls: W=uX^2/2+q C X gives -q^2 C^2/(2u); W=(uX-q)^2/2 has zero value but X=q/u.
4. Squared-minor table check (factor.py data): sums and the 9w(t^2-1) law.
"""
import sympy as sp
q,u,X,t,w=sp.symbols('q u X t w')
N=7
def crit_value(W,order=N):
    # solve dW/dX=0 for X as series in q starting at O(q), return W at the solution
    Xs=0
    for k in range(1,order+1):
        a=sp.Symbol('a%d'%k)
        trial=Xs+a*q**k
        eq=sp.expand(sp.diff(W,X).subs(X,trial))
        c=sp.expand(eq).coeff(q,k)
        sol=sp.solve(c,a)
        Xs=Xs+sp.simplify(sol[0])*q**k
    val=sp.series(sp.simplify(W.subs(X,Xs)),q,0,order+1).removeO()
    return sp.simplify(val),Xs
# 1. factorized form with random coefficients
import random
random.seed(1)
def rp(): return sum(random.randint(-3,3)*u**j for j in range(3))
chi=sum(rp()*q**k for k in range(1,5))
H=u/2+rp()*q+random.randint(1,3)*(X-chi)+rp()*q**2
W=sp.expand((X-chi)**2*H)
v,Xs=crit_value(W,6)
print('1. factorized W: critical value through q^6 =',v)
print('   critical X - chi through q^4 =',sp.simplify(sp.series(Xs-chi,q,0,5).removeO()))
# 2. recursion identity with symbolic lowest-degree data
A2,B1,c3=sp.symbols('A2 B1 c3')
W2=A2*q**2+B1*q*X+u*X**2/2+c3*X**3
v2,_=crit_value(W2,3)
print('2. degree-2 critical value =',sp.factor(sp.expand(v2).coeff(q,2)),' -> zero iff 2u*A2 = B1^2')
b0,b1=sp.symbols('b0 b1')
print('   with B1=b0+b1*u, required A2 =',sp.apart(sp.expand((b0+b1*u)**2/(2*u)),u),' regular iff b0=0')
# 3. controls
C=sp.Symbol('C')
v3,_=crit_value(u*X**2/2+q*C*X,4)
print('3a. W=uX^2/2+qCX critical value =',v3)
W4=(u*X-q)**2/2
sol=sp.solve(sp.diff(W4,X),X)
print('3b. W=(uX-q)^2/2: critical X =',sol,' value',sp.simplify(W4.subs(X,sol[0])))
# 4. factor table: minors of v1=(1,0), v2=(0,1), v3=(1,t)
def det(a,b): return a[0]*b[1]-a[1]*b[0]
v=[(1,0),(0,1),(1,t)]
m=[det(v[0],v[1])**2,det(v[0],v[2])**2,det(v[1],v[2])**2]
rows={'012':(3,3+3*w,3+3*w),'013':(-3,3*w,-3*w),'023':(-3-3*w,-3*w,-3),'123':(-9-9*w,9*w,9)}
for k,c in rows.items():
    D=sp.expand(sum(ci*mi for ci,mi in zip(c,m)))
    D1=sp.rem(sp.Poly(D.subs(t,1),w),sp.Poly(w**2+w+1,w)).as_expr()
    print('4.',k,'D(t)=',sp.factor(D),' at t=1:',D1)
