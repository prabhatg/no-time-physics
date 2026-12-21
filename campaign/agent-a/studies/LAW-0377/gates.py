"""Exact scopes for census and joint observations, including surviving alternatives."""
from z3 import *
counts={'sat':0,'unsat':0}
def test(name,expected,*terms):
    z=SolverFor('QF_NRA')
    z.set(timeout=12000)
    z.add(*terms)
    result=z.check()
    print(name,result)
    assert result==expected
    counts[str(result)]+=1
p,n,g,L,c,H,xi,A,b,r,s,t,u,v,x,y,d,w,m=Reals('p n g L c H xi A b r s t u v x y d w m')
# p encloses pi, L is squared spacing in G units, H net extra signed count.
base=[p>Q(314159,100000),p<Q(314160,100000),0<=n,n<=3,c==1+n-24*xi+H,c==12*p*L,L>0,A*L==8*p*s,s>0]
visible=[*base,xi==0,H==0]
window=[A>=Q(1,100),A<=Q(2,100)]
test('minimal sign and magnitude',unsat,*visible,Or(c<1,c>4))
test('conformal attractive',unsat,*base,xi==Q(1,6),H==0)
test('visible unit original band',unsat,*visible,*window,s==1)
test('visible free marks',sat,*visible,*window,s==Q(1,50000),n==0)
test('count phase floor vs original',unsat,*visible,*window,s>=Q(49,100))
test('tenfold relaxation',unsat,*visible,s==1,A<=Q(1,5))
test('Planck unit original',unsat,*window,L==1,s==1,A*L==8*p*s,p>=3)
test('free measure matches',sat,*base,*window,H==50000,n==0,xi==0,s==1)
test('hidden 47000 insufficient',unsat,*base,*window,H<=47000,xi>=0,s==1)
test('hidden 95000 too many at minimal xi',unsat,*base,*window,H>=95000,xi==0,s==1)
test('arbitrary xi permits tuned model',sat,*base,*window,xi==-2100,H==0,s==1)
test('no suppression if same density marks double',unsat,L>0,A*L==8*p*s,b*L==16*p*s,b!=2*A)
# 0331 sensitivity is model-specific. A here is alpha, b is the critical fraction.
test('one older conditional screen',unsat,*visible,s==1,b<=Q(10979,100000),b>=Q(92,100)*A)
test('older screen with tunable coefficient',sat,*base,*window,s==1,xi==0,n==0,H==50000,b==Q(93,100)*A,b<=Q(7031,100000))
test('entropy proxy vs signed count',unsat,*base,xi==0,H>=0,p*L>=118+2*n+H)
test('free universal soft coupling',sat,g>0,w>0,g!=w,x+y==0,x!=0,g*x+g*y==0,w*x+w*y==0)
test('nonuniversal momentum exchange',unsat,x+y==0,x!=0,g!=w,g*x+w*y==0)
test('decoupling allows split',sat,x+y==0,g!=w,g*x+w*y==0)
test('joint shape changed',sat,c>1,t>0,t<1,2*c*t==1+t*t,c==Q(5,4))
test('single range two translations',unsat,2*c*t==1+t*t,2*c*u==1+u*u,t>0,t<1,u>0,u<1,t!=u)
test('inverted displacement',unsat,x>0,y>x,x*x<=d*(2*y-d),v>=0,v*v==y*y-x*x,d<y-v)
test('strict determinant two ranges',unsat,w>0,v>0,x!=y,(w*x+v*y)**2>=(w+v)*(w*x*x+v*y*y))
test('signed counterexample',sat,w==2,v==-1,x==2,y==3,(w*x+v*y)**2>(w+v)*(w*x*x+v*y*y))
test('contact changes new target',sat,w!=0,d==0,v==d+w,d!=v)
test('Poisson number phase bound',unsat,n>=1,r>=1-c*c,4*n*(1-c*c)>=c*c,s*s==n*r,5*s*s<1)
test('clock alone',sat,g>0,x>0,u==Q(26,25)*g,y==x,u!=g)
test('length alone',sat,g>0,x>0,u==g,y==Q(21,20)*x,y!=x)
test('both changes from pitch',sat,g>0,x>0,u>0,y>0,u*u==Q(21,20)*g*g,y*y==Q(21,20)*x*x,u!=g,y!=x)
test('external one-percent pitch check',unsat,u>0,u*u==Q(21,20),u<=Q(101,100))
test('metric copy',sat,x>0,y>0,d>0,x**4*d==16,y**4*d==81,d==1)
print('totals',counts['unsat'],'unsat',counts['sat'],'sat')
