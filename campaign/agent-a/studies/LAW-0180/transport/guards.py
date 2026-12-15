import z3 as z
u,v,w,x,y,r,s,t=z.Reals('u v w x y r s t')
def test(name,*eq,result=z.unsat):
    a=z.SolverFor('QF_NRA')
    a.add(*eq)
    print(name,a.check())
    assert a.check()==result
test('total charge',u+v==0,w==u+x,y==v-x,w+y!=0)
test('uniform current harmonic',x==y,x-y!=0)
test('loss with elastic channel',x>0,x<1,4*y==x,2*y>=1/2)
test('orthogonal cost',x==u+v+w,y==u+v+r,w==r,x!=y)
test('unitarity lower',x>=r,r>=0,y>=x-r,y*y<(x-r)*(x-r))
test('unitarity upper',x>=0,r>=0,y>=0,y<=x+r,y*y>(x+r)*(x+r))
test('inverse evolution norm',x*y==1,x*y*w!=w)
test('delay total suppression',x<=z.RealVal('0.20025'),y>=z.RealVal('0.22984'),x>=y)
test('detector separation',x<=z.RealVal('.017955'),y>=z.RealVal('.018144'),x>=y)
test('energy bound',u+v==0,v>=-x,u>x)
test('finite transfer',u>0,v>0,u+v==1,u==z.RealVal('.053'),result=z.sat)
test('equal work, altered residue',u==1,v==1,r==2,s==3,u==v,u*s!=v*r,result=z.sat)
