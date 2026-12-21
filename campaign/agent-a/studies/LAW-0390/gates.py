"""Real polynomial gates. Counterexamples are existential in the stated class."""
import z3 as z
def test(label,truth,*a):
    s=z.SolverFor('QF_NRA')
    s.add(*a)
    r=s.check()
    print(label,r)
    assert r==truth
x,y,c,t,E,F,b,g,u,v,w,m=z.Reals('x y c t E F b g u v w m')
N,Y=z.unsat,z.sat
test('passive rotation',N,c*c+t*t==1,(c*x-t*y)**2+(t*x+c*y)**2>x*x+y*y)
test('optical',N,c*c+t*t==1,2*(1-c)!=t*t+(1-c)**2)
test('positive probability',N,c*c+t*t==1,z.Or(t*t>1,t*t<0))
test('bounded generator',N,g>=0,g<=1,u>=0,u<=1,v>=0,v<=1,w>=0,w<=1,g*g*(1+2*u/3+v/9)*w>z.Q(16,9))
test('copy',Y,E==1,b==4,b*E>E)
test('loss budget',N,E>=0,x>=0,x<=E,y>=0,y<=x,F==E-x+y,F>E)
test('wrong-way absorber',N,m>0,x>0,y>=0,x*x-y*y>0,(m+x)**2-y*y==m*m)
test('same mass nonzero null kick',N,m>0,x>0,(m+x)**2-x*x==m*m)
test('finite resource diffusion forever',N,m>0,g>0,t>0,t*3*g>m*E,3*g*t<=E*m)
test('blocking',N,0<x,x<1,x*x==x)
test('profile reversal',Y,x==2,y==3,u==1,v==1,x>u,y>v,x-y<u-v)
test('lens decreasing interior',N,x>=0,x<y,y<=2,12*(y-x)<=y**3-x**3)
test('nonunique b',Y,b==3,g>0,b*g*g==1,g!=z.RealVal('1/2'))
