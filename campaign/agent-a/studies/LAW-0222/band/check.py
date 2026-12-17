from rows import P,rows,B
from flint import arb as A,ctx
import z3 as z
ctx.prec=280
def show(*xs):
    print(*[x.str(12) if isinstance(x,A) else x for x in xs])
def moments(n):
    M=[P/(k+1) for k in range(n+1)]
    for a,U,y,H,j,h in rows:
        assert h==0 and 0<a<U<1
        C=2*H
        D=2*(H-y)
        for k in range(n+1):
            M[k]+=j*(U**(k+1)*y**3-3*a*D/2)/(k+1)
            D=(U**(k+1)*y-a*C/2)/(k+1)
            C=D+a*C
    return [p/B for p in M]
M=moments(3)
assert M[0].contains(1)
D=(P+sum(r[4] for r in rows))/B
C=144*A(2).zeta()**2/A.const_catalan()*(A(19)/4)**1.5
show('D budget',D,C)
assert C<4404
W=M[2]/M[1]**2-1
Z=M[3]/M[1]**2-M[2]**2/M[1]**3
show('M',*M)
show('W Z',W,Z)
assert Z>0
for r in [1,10,100,1000]:
    Q=A(1)/r**2
    L=(P*(1+1/Q).log()+sum(j*((1+a/Q)*((Q+U)/(Q+a)).log()-(a/Q)*(U/a).log()) for a,U,y,H,j,h in rows))/B
    lo=W-Z*r**2/2
    x=r*(Z/W).sqrt()
    tangent=W*(1+x)*(-x).exp()
    show("tangent",r,tangent)
    if r<=10:assert tangent>A(".01")
    hi=3*Q*(L/(1-Q*L)-1/M[1]) if Q*L<1 else W
    show('r, lower (or zero), upper (or W)',r,lo,hi)
    if r==1:assert lo>A('.01')
    if r>=100:assert hi<A('.01')
c=A(4404)
def power(n):return (A('.99')*n)**2/(64*c)
assert power(536)<1<power(537)
def T(x):return (-x).exp()*(1+x+x*x/2+x**3/6)
for m in [43,57,84,202]:
    n=2*m
    show('length n power gain exposures',m,n,power(n),A('.99')*2**n/(8*c),A('.95')*4**n/c)
    ell=A(2)**(-n-14)
    upper=400*4**m*ell/4+T(A(200).sqrt())
    lower=400/(400+ell)-T(A(20))
    show('resolution, uniform time error cap, held-out error floor',n+13,upper,lower)
    assert upper<A('.01') and lower>A('.99')
h=z.Bools('h0 h1 h2 h3')
q=z.Solver()
q.add(z.Or(h[0],h[2]),z.Or(h[1],h[3]))
def word(i,s):return z.And(*[h[i+j]==(b=='H') for j,b in enumerate(s)])
words=[]
q.push()
while q.check()==z.sat:
    a=q.model()
    w=''.join('H' if z.is_true(a.eval(x,model_completion=True)) else 'L' for x in h)
    words.append(w)
    q.add(z.Not(word(0,w)))
assert q.check()==z.unsat and len(words)==9
q.pop()
show('admissible',*sorted(words))
q.add(z.Not(word(0,'HLLH')),z.Not(word(0,'HHHH')))
def reject(label,condition):
    q.push();q.add(z.Not(condition));v=q.check();q.pop()
    show(label,v)
    assert v==z.unsat
reject('mixed p threshold',z.Or(*[word(i,w) for i in [0,1] for w in ['HHL','LHH']]))
for i in range(4):
    options=[h[i]!=h[j] for j in range(4) if abs(j-i)==1]
    options+=[word(j,'HHH') for j in (0,1) if j<=i<=j+2]
    if i==0:options.extend([word(0,'LLH'),word(0,'HHL')])
    if i==3:options.extend([word(1,'HLL'),word(1,'LHH')])
    reject('root '+str(i),z.Or(*options))
sharp=C*A(25)/64*(A(3).zeta()/A(2).zeta())**2
show('sharp budget and n cap',sharp,8*sharp.sqrt()/A('.99'))
for m in [43,57,84,202]:
    n=2*m
    show('sharper length power gain exposures',m,power(n)*c/sharp,A('.99')*2**n/(8*sharp),A('.95')*4**n/sharp)
assert 244<8*sharp.sqrt()/A('.99')<245
assert power(168)*c/sharp<1<power(404)*c/sharp
r=A(2).sqrt()
alpha=A(3)/4*(A(16)/3+2*4*(2*r-1)/9/(1-1/(2*r))+A(1)/3)
final=C*alpha/32*(A(3).zeta()/(A(2).zeta()*A(4).zeta()))**2
show('final cap coefficient, budget, n ceiling',alpha,final,8*final.sqrt()/A('.99'))
assert 158<8*final.sqrt()/A('.99')<159
assert power(114)*c/final<1<power(168)*c/final
for m in [43,57,84,202]:
    n=2*m
    show('final length power gain exposures',m,power(n)*c/final,A('.99')*2**n/(8*final),A('.95')*4**n/final)
