import z3 as z
from fractions import Fraction
from csv import DictReader
def check(label,*xs,expect=z.unsat):
 s=z.SolverFor('QF_NRA');s.add(*xs);t=s.check();assert t==expect
 print(label,t)
a,b,c,d,e,f,g,h,j,k,l,m,n,p,q,r,s,t,u,v,w,x,y=z.Reals('a b c d e f g h j k l m n p q r s t u v w x y')
# Two opposite time orderings on either emitter
check('TOPT',w>0,w*w>d*d,(1/(w-d)+1/(w+d))/(2*w)!=1/(w*w-d*d))
check('squared frequency',h>e,e>0,1/(h-e)+1/(h+e)!=2*h/(h*h-e*e))
check('positive Schur',a>0,d>0,a*d>b*b,a<=b*b/d)
check('rank one',a>0,c>0,c*a>2*b*b,a-2*b*b/c<=0)
check('free energy',a>0,b>0,e>0,d>0,p>=0,h>0,h*h==a*a+p*p,
      f*h==a*d,e*e==b*b+p*p,a>b,2*h*f/(h*h-e*e)!=2*a*d/(a*a-b*b))
check('proper stress',x>0,y>x,p>0,q>p,y*y-x*x==q*q-p*p,(y*y-x*x)/(q*q-p*p)!=1)
check('counterexample velocity alone',e>0,f>0,h>e,h>f,
       100*e>99*f,100*e<101*f,100*(h-e)>101*(h-f),expect=z.sat)
check('photon partner',r>0,s>0,d>0,w>0,64*s*d==2*r,w<1+8*d*4/(s+4),w>=1+8*(2*r/(64*s))*4/(s+4))
ss=list(DictReader(open('scores.csv')));bb=list(DictReader(open('boost.csv')))
assert len(ss)==176 and len(bb)==110
for R in ss+bb:
 for x,y,flag in [('Slo','Shi','gapPass'),('vlo','vhi','speedPass')]:
  l,r=map(int,[R[x],R[y]]);assert 0<l<=r
  if R[flag]=='1':assert l>990000000 and r<1010000000
  else:assert r<990000000 or l>1010000000
for x in (ss,bb):
 for mode in sorted(set(r['mode'] for r in x)):
  rows=[r for r in x if r['mode']==mode]
  print(mode,len(rows),sum(int(r['gapPass']) for r in rows),sum(int(r['speedPass']) for r in rows))
for r in bb:
 if r['mode']=='both' and r['k']=='128':
  assert r['gapPass']==r['speedPass']=='1'
 if r['mode']=='lab' and r['R']=='2' and r['P']=='2' and r['k']!='128':
  u=next(q for q in ss if all(r[k]==q[k] for k in ['n','N','k','R']) and q['mode']=='retarded' and Fraction(q['m'])*100==int(r['m']))
  assert int(r['Slo'])<=int(u['Slo'])<=int(u['Shi'])<=int(r['Shi'])
print('both masses, three momenta and wider cutoff pass after both changes at 1/128')
a,b,c,d,e,f,g,h,j,k,l,m,n,p,q,r,s,t,u,v,w,x,y=z.Reals('a b c d e f g h j k l m n p q r s t u v w x y')
# In a basis with longitudinal direction (a,b) the spin matrix
# element j can be split into a longitudinal charge and arbitrary transverse part.
check('longitudinal',a*a+b*b>0,(a*a+b*b)*x==q*a+(a*a+b*b)*b*t,
 (a*a+b*b)*y==q*b-(a*a+b*b)*a*t,a*x+b*y!=q)
check('transverse free',a*a+b*b>0,(a*a+b*b)*x==q*a+(a*a+b*b)*b*t,
 (a*a+b*b)*y==q*b-(a*a+b*b)*a*t,a*x+b*y==q,x*b-y*a!=0,expect=z.sat)
check('contact dressing matters',p>0,q>0,r>0,s>0,p==q,r!=s,p*r*r!=q*s*s,expect=z.sat)
check('Born commutator',a!=b,x*(a-b)==d,x*a-x*b!=d)
check('Coulomb singularity',a>0,b>0,c>=a*b*b,d*b>=1,e>0,e<=a,c*d*d<e)
check('transfer edge',x>=0,y>=0,w>=0,t>=0,t*10<=9,u*100>=97*w,x+y>=b-t*w,x+y+u<b)
