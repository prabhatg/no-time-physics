from z3 import Real,Reals,Solver,And,sat,unsat
def test(name,expected,*xs):
    g=Solver()
    g.set(timeout=20000)
    g.add(*xs)
    result=g.check()
    print(name,result)
    assert result==expected
    if result==sat:
        m=g.model()
        assert all(str(m.eval(x))=='True' for x in xs)
        print(' '.join(str(k)+'='+str(m[k]) for k in sorted(m,key=str)))
a,b,c,j,k,r,B,L,z,t=Reals('a b c j k r B L z t')
g=And(a>b,c>a)
test('reverse barrier lower',unsat,g,c-b<=c-a)
test('work not accounted',unsat,g,a+j==b+k,k-j!=a-b)
test('equal heat different rest',unsat,g,a+j==b+j)
test('equal rest different slopes',sat,a==b,a==2312,j==1.047,k==1.022,j!=k)
test('parity sign as even record',unsat,b==-a,a*a!=b*b)
test('quartic reversal',unsat,k>0,2*t<k*j*j,t-k*j*j/2>=0)
test('saddle factor',unsat,b>0,r==4*b*a*a,16*b*(r*a*a/2-b*a**4)!=r*r)
test('fixed charge',unsat,a*j-b*k==c*(a*a+b*b),a*(j-c*a)-b*(k+c*b)!=0)
test('parity independent charge',unsat,(a-2)-2*(b-1)!=a-2*b)
# B intervals are explicit sensitivity windows, not proven PDE bounds.
age=And(L>=95.35,L<=95.37,z>=-27.64,z<=27.64)
ref=And(r>48.55,r<48.57)
def survives(B):return r*r*B>L+z
for q,lo,hi in [(3000,80,84),(10000,6.6,7.)]:
    test(str(q)+' fast at reference',unsat,age,ref,lo<=B,B<=hi,r*r*B<=L+z)
    test(str(q)+' long for r>=4.4',unsat,age,r>=4.4,lo<=B,B<=hi,r*r*B<=L+z)
test('14400 marginal prefactor',sat,r==48.56,B==.05175,L==95.36,z==27.63,r*r*B<=L+z)
test('14500 long at reference',unsat,age,ref,B<=.026,survives(B))
test('scale separates charges',sat,r==3,L==95.36,z==0,survives(82),r*r*6.77<L+z)
test('same stationary physics faster channel',sat,age,ref,r==48.56,L==95.36,z==0,B==.02,r*r*B<=L+z)
test('thermal erasure at one GeV',unsat,L>=95.35,t>=1,c<=.096,k<=924,k>0,c*k>=L*t)
test('null cut',unsat,a<=.1,b<=.3,b>=0,2.828*(.35-a)<=2.3264*b)
test('blind power',unsat,a>=.89,b<=.3,b>=0,2.828*(a-.35)<=2.3264*b)
