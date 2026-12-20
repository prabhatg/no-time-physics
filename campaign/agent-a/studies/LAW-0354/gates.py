"""Exact countermodels and exclusions. Positive-frequency probes, no numerical cutoffs."""
from z3 import *
count=[0,0]
def run(name,want,*rules):
    o=Solver();o.add(*rules);z=o.check()
    assert z==want,(name,z)
    count[int(z==sat)]+=1
    print(str(z).upper(),name)
a,b,c,d,t,u,v,w,x,y=Reals('a b c d t u v w x y')
# Fully symmetric within each stress pair. Ward identity for the four momentum basis vectors.
T=[[[[Real(f'N{min(i,j)}{max(i,j)}_{min(k,l)}{max(k,l)}') for l in range(4)] for k in range(4)] for j in range(4)] for i in range(4)]
terms=[(i,j,k,l,T[i][j][k][l]) for i in range(4) for j in range(4) for k in range(4) for l in range(4)]
nz=Or([p!=0 for *_,p in terms])
for m in [1,3,4]:
    run(f'constant tensor transverse on {m} basis directions',sat if m<4 else unsat,
        nz,*[p==0 for i,j,k,l,p in terms if i<m or k<m])
run('constant metric noise timelike',unsat,a!=0,t>0,t*a==0)
run('zero momentum offset source',sat,a>0,t==0,t*a==0)
run('varying vacuum plus exchange',sat,d!=0,d+t==0)
run('conserved pure vacuum varies',unsat,d!=0,d==3*(a+b),b== -a)
run('opposite shift variance invariance',unsat,d!=0,2*d*a+d*d==0,-2*d*a+d*d==0)
run('covariance ignores constant',unsat,(v+2*d*a+d*d)-(a+d)**2!=v-a*a)
run('negative spin contribution after boost',unsat,a>=0,b>=0,(2*a+b)*u**2<0)
run('nonzero homogeneous energy spectrum',unsat,u==0,(2*a+b)*u**2>0)
run('null saturation',sat,v>0,64*w==v)
run('white variance in vacuum cone',unsat,v>0,64*w<=v,16*w==v)
run('white cross correlation',unsat,c*25==16,c*125<=64)
run('preferred gradient matches isotropic',sat,a>0,16*w==a,25*c==16)
run('preferred gradient matches temporal',unsat,v>0,25*w==4*v,2*w==v)
run('white fraction exceeds 1/16',unsat,v>=0,w>=0,v+w==1,16*v>1,v/16+u==RealVal(1)/256,u>=0)
run('pressure removed by adding constant',unsat,v!=0,v*v/2+x==0,v*v/2-x==0)
run('positive polynomial threshold',unsat,u>0,u<=1,15-35*u*u+21*u**4<=0)
run('second threshold lower channel',unsat,u>0,u<=1,5-4*u*u<=0)
run('gain can erase low-bin difference',sat,a>0,9*a==10)
run('one gain also matches high-bin',unsat,9*a==10,a==1)
run('rescaled correlated background',sat,a==4,b==1,c==2,d==3,a+b==c+d)
j=Int('j')
run('tail ratio above one',unsat,j>=3,3*(4*j*j-2*j+1)<=13*(2*j-1))
run('odd bracket fails',unsat,a>1,x>=b,x-c>=a*(x-b),(a-1)*(x-b)>b-c)
run('even bracket fails',unsat,a>1,x<=b,c-x>=a*(b-x),(a-1)*(b-x)>c-b)
run('unknown heavy unmatched spectrum',sat,t>1,d>t,a==b,c!=0)
run('same constant spectrum opposite vacuum',sat,x==y,a!=b)
run('positive mobile holonomy stable at zero',unsat,a>0,-a>=0)
run('opposite charge two local minimum',sat,a>0,b>0,a>b,4*b>a)
run('no visible matter portal with exact charge one',unsat,a!=0,a*1==0)
run('stellar propagation at meV threshold',unsat,a>5*10**8,a<=2)
print("totals",count[0],"UNSAT",count[1],"SAT")
