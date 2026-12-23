from z3 import *
counts={'sat':0,'unsat':0}
def check(label,*constraints,want=unsat):
    s=Solver();s.set(timeout=15000)
    s.add(*constraints)
    result=s.check()
    print(label,result)
    assert result==want
    counts[str(result)]+=1
i,j,L,k,x,y=Ints("i j L k x y")
for n in [5,7,11,19,31]:
    # Full bounded list of units, arbitrary index i.
    check('unit conjugacy '+str(n), Or(*[Or((a*(i+1))%n!=(a*i+a)%n,(pow(a,-1,n)*a*i)%n!=i%n) for a in range(1,n)]))
    check('two involutions '+str(n),(L-((-i)%n))%n!=(i+L)%n)
check('nonunit collision',i>=0,i<12,j>=0,j<12,i!=j,(4*i)%12==(4*j)%12,want=sat)
check('charge compensation',Or((x+k)+(i-k)!=x+i,(y-k)+(j+k)!=y+j))
check('balanced motion',k>0,x>=k,y>=k,x-k+k==x,y+k-k==y,want=sat)
sender,receiver= Bools('sender receiver')
check('fresh bit mark exchange',sender!=receiver,Not(receiver),sender,want=sat)
# Check both possibilities of an honest carrier encoding with basis (n,mark).
def swap(z):
    a,b,c,d=z
    return (a,d,c,b)
p=(x,i,y,j)
u=swap(p)
check('mark transmission',Or(u[0]!=x,u[2]!=y,u[3]!=i,*[a!=b for a,b in zip(swap(u),p)]))
a,b,c,d,s,v,r,t=Reals('a b c d s v r t')
check('no range bound',a>=0,b>=0,d==a*b+1,d<=a*b)
check('finite budget direct route',a>0,b>0,d>a*b,want=sat)
check('spectral domination', (b*c-a*d)**2 != b*b*c*c + a*a*d*d-2*a*b*c*d)
check('variance form',s*s*v*v<=4*r*(1-v*v),v*v*(4*r+s*s)>4*r)
check('half visibility cost',r>=0,s>0,v>=1/2,(s*s+4*r)*v*v<=4*r,12*r<s*s)
check('exchange', (1+v*v)/4-(1-v*v)/4!=v*v/2)
check('charge simplex',a>=0,b>=0,c>=0,a+b+c==s,a*a+b*b+c*c>s*s)
check('three modes isotropy',a+b+c==s,3*(a*a+b*b+c*c)<s*s)
check('triangle addition',2*(a+b+c)+4*t*(a+b+c)!=(2+4*t)*a+(2+4*t)*b+(2+4*t)*c)
check('two point PCA',a>0,b>0,(a+b)*(1/a+1/b)<4)
check('three equal shifts',a+b+c==1,a>=b,a>=c,a<1/3)
check('zero visibility with parity',2*i==2*j+1)
print('UNSAT',counts['unsat'],'SAT',counts['sat'])
