"""Agent B checks for LAW-0385 (#815). Independent code; sympy, numpy."""
import sympy as sp, numpy as np
q=sp.symbols('q')
def P(w): return sum(sp.Rational(str(c))*sp.rf(q,j)/sp.factorial(j) for j,c in enumerate(w))
for name,w in [('BD degree 3',[1,-9,16,-8]),('A degree 5',[1.08,-12.92,41.68,-66.96,56.32,-19.2])]:
    print('1 %s: P(1/2), P(1), P(3/2) ='%name,[sp.nsimplify(P(w).subs(q,v)) for v in (sp.Rational(1,2),1,sp.Rational(3,2))])
# 2. singular-start rates: mean ~ r^(3/(beta+4)), so relative error ~ r^(-3/(2(beta+4))); h ~ a^4 with a ~ t^k gives beta = 4k
for lab,k in [('positive start',0),('radiation a~eta',1),('matter a~eta^2',2)]:
    print('2 %s: beta = %d, relative error exponent -%s'%(lab,4*k,sp.Rational(3,2*(4*k+4))))
# 3. material clock over conformal windows [2,3] and [3,4]: ratio of proper durations
e=sp.symbols('eta')
for lab,a in [('flat with recording drift',sp.Integer(1)),('radiation',e),('matter',e**2)]:
    print('3 %s: later/earlier tick ratio ='%lab,sp.integrate(a,(e,3,4))/sp.integrate(a,(e,2,3)))
# 4. torsion balance: interpolate A's force.tsv rows at 52.3 um
t=np.loadtxt('/home/claude/scratch/b0385/z/LAW-0385/force.tsv',skiprows=1)
lam,best,sig,plus=t[:,0],t[:,1],t[:,2],t[:,3]
x=52.3
lin=lambda y: np.interp(x,lam,y); lg=lambda y: np.exp(np.interp(np.log(x),np.log(lam),np.log(y)))
print('4 attractive limit at 52.3 um: linear %.4f, log-log %.4f (A: 0.43086 to 0.43880)'%(lin(plus),lg(plus)))
b,s=lin(best),lin(sig)
print('4 interpolated best fit %.3f +- %.3f: prediction 1/3 sits %.2f sigma above it, and zero sits %.2f sigma below it'%(b,s,(1/3-b)/s,b/s))
print('4 Gaussian likelihood ratio, strength 1/3 versus zero: %.2f'%np.exp(-0.5*((1/3-b)/s)**2+0.5*(b/s)**2))
