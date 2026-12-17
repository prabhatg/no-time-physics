from z3 import *
def test(name,expr,result=unsat):
    s=SolverFor("QF_NRA")
    s.add(*expr)
    out=s.check()
    print(name,out)
    assert out==result
a,b,d,x,y,q,k,u,v,t,c,l,w,h=Reals('a b d x y q k u v t c l w h')
test('positive minor',[a>0,a*d>b*b,Or(x!=0,y!=0),a*x*x+2*b*x*y+d*y*y<=0])
test('all momentum directions',[a>0,b>0,d>0,a+b*q*q+d*q**4<=0])
test('endpoint signs insufficient',[a==1,b==-3,d==1,q>0,a+b*q*q+d*q**4<0],sat)
test('C inverse rank correction',[h*(4+3*c*t)==3*c,4*h+3*c*t*h!=3*c])
test('S0 cancellation',[k==3+2*d,(4*l*l-(2*l-3)*(k+2*l))!=9+2*d*(3-2*l)])
test('Schur in a direction',[a>0,a*(b*x*x+2*d*x*y+a*y*y)!=(d*x+a*y)**2-(d*d-a*b)*x*x])
test('shift of auxiliary',[2*w*t==1-w,w>0,w+2*(1+w)*t-(1+w)/w!=-1])
test('fluid Schur remainder',[v>0,u>0,4*v*c==u,4*v*(k+c-u/(4*v))!=4*v*k])
test('Einstein normalization at y=1',[x>0,y==1,x*y*y==a+3*y**3*(1-y),x!=a])
test('two clocks and two lengths same counts',[a==1,b==3,c==2,d==7,t==2,
     u*t**4==1,u*(t*a)*(t*b)**3==a*b**3,u*(t*c)*(t*d)**3==c*d**3,t*b!=b,t*a!=a],sat)
test('fixed density breaks uniform dilation',[t>0,t**4==1,t!=1])
