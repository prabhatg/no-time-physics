from z3 import *
from sympy import symbols,Matrix,eye
a,b,c,d,n,h,x,y,u,v,l,r=Reals('a b c d n h x y u v l r')
def no(msg,*args):
    s=SolverFor('QF_NRA');s.add(*args);assert s.check()==unsat
    print(msg,'unsat')
no('zero to one variance',0<=x,x<=1,x*x<=y,y<=x,4*(y-x*x)>1)
no('sin factors',x>=0,x<=1.31,y>=0,y<=1.31,a>=x-x**3/6,b>=y-y**3/6,a*b<x*y*(1-x*x/6)*(1-y*y/6))
no('cos factors',x>=0,x<=1.31,y>=0,y<=1.31,a>=1-x*x/2,b>=1-y*y/2,a*b<1-(x*x+y*y)/2)
no('thermal',n>=0,a>=0,a<=1,b>=0,b<=1,n*a+(n+1)*b>1+2*n)
no('atanh upper',x>=0,x<=y,y<1,x/(1-x*x)>x/(1-y*y))
no('ratio obstruction',l>0,r>0,5*l>11*r,x>0,x<=.5,a>=l*x,b<=r*x,5*a<=11*b)
no('ratio accuracy',x>=.99755,x<=1.00245,y>=.99755,y<=1.00245,Or(x<.9*y,x>1.1*y))
no('ratio spread',a>=.99755,a<=1.00245,b>=.99755,b<=1.00245,c>=.99755,c<=1.00245,d>=.99755,d<=1.00245,a*b>1.01*c*d)
no('coherent drift',a>=.99755,a<=1.00245,b>=.99755,b<=1.00245,1.15*a<=1.1*b)
no('reference',x>0,y>0,x*y==r,x*y*a!=r*a)
from sympy import I,diag,simplify
G=Matrix([[0,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,0]])
P=G*G
U=eye(4)-P-I*G;H=diag(0,1,1,2)
assert U.H*U==eye(4) and H*U==U*H
p,v=symbols('p v')
out=U*diag((1-p)*(1-v),(1-p)*v,p*(1-v),p*v)*U.H
assert simplify(out[2,2]+out[3,3]-v)==0
print('swap energy, unitarity and marginal exact')
