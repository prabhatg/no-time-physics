"""Exact polynomial checks over the reals."""
import z3 as z
s,u=z.sat,z.unsat
def gate(label,expect,*rules):
    t=z.SolverFor('QF_NRA')
    t.add(*rules)
    result=t.check()
    assert result==expect
    print(label,result)
    if result==s:print('witness',sorted(str(k)+'='+str(t.model()[k]) for k in t.model()))
x,y,v,q,f,b,m,r,c,e,p,w=z.Reals('x y v q f b m r c e p w')
gate('negative survival or gain',u,f>=0,b>=0,b<=1,z.Or((1-b)*f<0,(1-b)*f>f))
gate('anti damping',s,f==1,b==-1,(1-b)*f>f)
gate('spacelike energy flux',u,f>=0,v*v<=1,(f*v)**2>f*f)
gate('unfunded one-way kick',u,m>0,q>0,x*x==q*(2*m+q),x*x<=q*q)
gate('negative return',u,m>0,q>0,x>=0,x*x==q*(2*m+q),x<q)
gate('pair projection loss',u,x>=0,y>=0,r>=0,r+(x-y)/2>=0,r+(y-x)/2>=0,
     (r+(x-y)/2)-(r+(y-x)/2)!=x-y)
gate('small ripple negativity',u,x>=1/2,x<=3/2,y>=1/2,y<=3/2,r>=1/2,r+(x-y)/2<0)
gate('pressure cannot mimic vacuum',u,f>0,p>=0,p==-f)
gate('same pole changed weight',s,16*c==15,4*e==5,c+e/4==1+1/4,3*c*(1+w)==4,3*w!=1)
gate('bound state root',u,c>=1,(c-1)*r==2*c,r*r<1)
for edge in [-1,1]:
    # z=5/4+edge, tail inverse at its first site = -2 edge
    A=z.Q(16,15)-z.Q(5,4)-edge
    B=z.Q(6,5)-z.Q(5,4)-edge+2*edge*z.Q(1,4)
    gate('wrong edge sign '+str(edge),u,x*x+y*y>0,edge*(A*x*x+B*y*y-z.Q(4,5)*x*y)>=0)
gate('thermal fraction out of bounds',u,x>=1,y>=0,y<=1,f>=0,f<=1,
     w*x==f*(1-y)*(x-1),z.Or(w>1,w<0))
gate('unlimited rate at zero transfer',s,f==0,q==10**10,f*q<=1)
