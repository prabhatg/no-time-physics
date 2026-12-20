import z3 as z
print(z.get_version_string())
count=[0,0]
def test(label,possible,*terms):
    S=z.SolverFor('QF_NRA')
    S.set(timeout=12000)
    S.add(*terms)
    a=S.check()
    print(label,a)
    if a==z.sat:
        print(' ',sorted((str(v),str(S.model()[v])) for v in S.model()))
    assert a==(z.sat if possible else z.unsat)
    count[int(possible)]+=1

e,a,b,x,y,t,m,g,L,h,k,r,s,v,u=z.Reals("e a b x y t m g L h k r s v u")
eq=[e>0,32*e<1,a*(1-e)==1,b*(1-32*e)==1]
test('log sample',1,*eq,e==z.Q(1,1000))
test('positive dust shift',0,*eq,4*a-b>=3)
test('massive positivity',0,*eq,4*a-b-3>=4*(a-1))
test('fixed TT repaired',1,*eq,e==z.Q(1,1000),y>=0,4*a-b+3*y-3==4*(a-1))
test('scalar spectral excess',0,a>=1,x>=0,4*a-b-3==4*(a-1)+3*x,b>1)
test('pure massive beam parallel',0,t>0,x==1,(1+t)*(1-x)**2!=0)
test('two spectra ordered',0,x>0,x!=1,(3*x+1)*(x+3)*(x+1)*y==x*(x-1)**2,y<=0)
test('instantaneous shape invisible',1,x==1,y==x*(x-1)**2,y==0,t==4,t*(t-1)**2>0)
test('speed twin',1,k==1,s==1,v==z.Q(1,4),u==1,a*(k+s)==v,b*(k+s)==u,a!=b)
test('same static unequal speed',1,k==1,s==1,v==z.Q(1,4),u==1,a*(k+s)==1,b*(k+s)==1,a==b,v!=u)
test('angular bound',0,g>=0,m>=0,h*h<=g*m,L==g+2*m-3*h,L*L!=0,g==0,m==0)
test('positive tail',0,t>=0,4*t**4+148*t**3+1995*t*t+11508*t+23622<=0)
test('lens polynomial',0,(1-x)**4*(1+4*x+x*x)!=1-9*x*x+16*x**3-9*x**4+x**6)
test('zero layer',0,t>0,a==0,t*a!=0)
test('divergent curvature inverse',1,x==100,t==x*x+2,t-x*x==2,2*t>10000)
test('Born closed unstable',1,x==4,v*(1+x)==1-x,v<0)
test('closed product at rest',0,a*b==1,a==1,b!=1)
test('charge balanced',0,x+y==t,a==x-s,b==y+s,a+b!=t)
test('binding split',1,x==1,y==2,a-x==b-y,a!=b)
test('failure of self sourcing',0,x>0,a+x==0,a==0)
test('thermal axis',0,0<x,x<1,(2+x*x)*3<=(2+x)**2)
test('lag and length',1,x>0,y>0,x<1,y<1,x!=y,1-x*x==1-y*y-t*t,t==z.Q(1,5))
print('unsat sat',*count)
