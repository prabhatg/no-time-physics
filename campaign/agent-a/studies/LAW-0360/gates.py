"""Exact rational/algebraic reduction checks. SAT is existence under stated constraints."""
from z3 import *
results=[]
def check(label,want,*forms):
    s=Solver()
    s.add(*forms)
    got=s.check()
    print(label,got)
    assert got==want
    results.append(got)
p=[Q(i,100) for i in (50,25,1,24)]
k=sum(x*x for x in p)
a,b,d=Reals('a b d')
h=[a,-a,b,-b]
one=sum(i*j for i,j in zip(p,h))
loss=sum(i*i*j for i,j in zip(p,h))
box=[1991<=1000*a,1000*a<=1992,866<=1000*b,1000*b<=868]
check('one-positive',unsat,*box,one<=0)
check('double-negative',unsat,*box,one-loss>=0)
check('three-positive',unsat,*box,d>=3,d*one<=loss)
check('repeat-bound',unsat,*box,d>=0,d<=Q(997,100000),-(1-d)*Q(30174,1000000)+a*d+Q(1,100)>=0)
x,y,z,w=Reals('x y z w')
splits=[x>0,y>0,2*x*(p[0]-x)==Q(1,40),2*y*(p[1]-y)==Q(1,40),x<p[0]/2,y<p[1]/2]
u=2*x*(p[0]-x)
v=2*y*(p[1]-y)
check('equal-rate-opposite-stress',sat,*box,*splits,1-k+u==1-k+v,one-loss+a*u>0,one-loss-a*v<0)
check('split-signs-forced',unsat,*box,*splits,Or(one-loss+a*u<=0,one-loss-a*v>=0))
# Passive analyzer and rank-four analyzer share a lossless identity calibration on singles.
# First test exact amplitudes on the 4 by 4 element basis. Second test the group inequality.
I=Int
K=[[I('K%d%d'%(i,j)) for j in range(4)] for i in range(4)]
single=[[I('s%d%d'%(i,j)) for j in range(4)] for i in range(4)]
cal=[single[i][j]==int(i==j) for i in range(4) for j in range(4)]
U=[K[i][j]==single[3-i][j]*(1 if i in (0,3) else -1) for i in range(4) for j in range(4)]
P=[K[i][j]==single[3-i][j]*(1 if i in (0,3) else 0) for i in range(4) for j in range(4)]
def norm(i): return Sum([K[i][j]**2 for j in range(4)])
check('same-singles-rank-four',sat,*cal,*U,Sum([norm(i) for i in range(4)])==4)
check('same-singles-rank-two',sat,*cal,*P,Sum([norm(i) for i in range(4)])==2)
M,R,C,F,D=Reals('M R C F D')
bound=[F==16*M,2*D<=F,F<=D+12*(R+C),R>=0,C>=0]
check('passive-excludes-target',unsat,*bound,M==Q(1,4),R==0,C==0)
check('mixture-bound',unsat,*bound,2*M>3*(R+C))
check('scaled-coherent-fake',sat,x==Q(16,100),x/4==Q(4,100))
check('two-plane-same-lower',sat,x==Q(1,2),y==Q(2,3),z==Q(1,6),2*x*x==y*y+2*z*z,y*z*z>0)
# Triangle P-L x, P-M y, L-M z. Include hidden weights w, a, b respectively.
t=x+y+w
s=x+z+a
r=y+z+b
check('flux',unsat,w==0,a==0,b==0,t+r-s!=2*y)
check('fourth-correction',unsat,t+r-s-w-b+a!=2*y)
def permutation(m):
    return [t==1,s==1,r==1,w+a+b==1,y==m]+[And(q>=0,q<=1) for q in [x,y,z,w,a,b]]
for m in [0,1]: check('fourth-all-returns-zero-'+str(m),sat,*permutation(m))
check('known-echo',unsat,x>=0,y>=0,d>0,d*w==x*x,d*w==y*y,x!=y)
check('unknown-rank-echo',sat,x==Q(1,4),y==Q(1,2),w==x*x,4*w==y*y)
check('diamond-additive',unsat,t>0,8*t+t-2*t==0)
g,o,l=Reals('g o l')
check('jump-disk',unsat,l>0,a*a+b*b<=1,g==l*(1-a),o==l*b,g*g+o*o>2*l*g)
check('jump-floor',unsat,l>0,2*l*g>=g*g+o*o,2*l*w>=w*w+o*o,l*(g+w)<o*o)
check('common-ticks-null',sat,l==1,a==0,b==1,x==1,2*(1-x)*l*(1-a)==0)
check('local-heat-zero',unsat,x*x+2*y*y+3*z*z==0,Or(x!=0,y!=0,z!=0))
check('shared-mark-identity',unsat,d>0,4*x*d==-13,148*y*d==215,215*x+481*y!=0)
check('independent-mark-null',sat,d==10,x==0,y==0)
check('count',unsat,I('n')==3+2+9+4+1+1+1+1,I('n')!=22)
print('totals',results.count(unsat),'unsat',results.count(sat),'sat')
