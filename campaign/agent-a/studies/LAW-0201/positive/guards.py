from z3 import *
def test(label,*expr,expect=unsat):
 q=SolverFor('QF_NRA');q.add(*expr)
 v=q.check()
 assert v==expect
 print(label,v)
r,u,t,b,m,j,k,d,g,e,p,n,z,x,y,a=Reals('r u t b m j k d g e p n z x y a')
test('tensor contact', m>b,b>0,j==m-b,d>0,p>0,n>0,e>0,g>0,d*n*m==2*p*p,e*n*b==8*p*p,g*n*j==3*p,3*d*e!=2*p*g*(e-4*d))
test('strict bound',m>b,b>0,d>0,p>0,n>0,e>0,d*n*m==2*p*p,e*n*b==8*p*p,4*d>=e)
test('trace matrix',m>0,0<r,r<1,t==r*m,b==(a+1)*m-t,j==(a+1)**2*m-(2*a+1)*t,m*j<=b*b)
test('positive subtracted trace',z>0,k>0,r>0,1/(z*k)-1/(z*(k+z*r))<=0)
test('tensor gap',z>0,k>0,b>=k,m>0,u>0,(b-k)+m*u/(u+z)<=0)
test('same spectrum',m>0,u>1,t>u,(u-1)*t==(t-1)*u)
test('independent coefficient',k>0,b>k,b!=k,expect=sat)
test('spectral root',a>0,b>0,z>0,(a/(a+z)+b/(b+z))<=0)
test('infinite-frequency cutoff',a>0,b>0,b<a,d>0,(a-b)*d<=0)
