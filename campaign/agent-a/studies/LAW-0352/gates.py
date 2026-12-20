from z3 import *
s,w,v=Ints('s w v')
x,a,b,c,d,e,f,g,h,j,k,l,m,n,p,q,r,t,u,y,z=Reals('x a b c d e f g h j k l m n p q r t u y z')
tot=[0,0]
def check(name,expected,*args):
    S=Solver();S.set(timeout=6000);S.add(*args)
    res=S.check();print(name,res)
    assert res==expected
    if res==sat:
        M=S.model();assert all(is_true(M.eval(q,model_completion=True)) for q in args)
        print(' ',sorted((str(z),str(M[z])) for z in M.decls()))
    tot[int(res==sat)]+=1
domain=[s>=0,w>=0,v>=0]
for nr,minimum in [(0,53),(3,57)]:
    tag='rh'+str(nr)
    test=domain+[1+nr+s+w-4*v-4>0]
    bal=test+[s-2*w+2*v==62+2*nr]
    check(tag+'-too-few',unsat,*test,s==0,w+v<4-nr)
    check(tag+'-one-family',sat,*test,s==0,w==4-nr,v==0)
    check(tag+'-tied-scalar',sat,*test,s==4-nr,w==0,v==0)
    check(tag+'-no-scalar',unsat,*bal,s==0)
    check(tag+'-balanced-min',unsat,*bal,s+w+v<minimum)
    check(tag+'-balanced-witness',sat,*bal,s+w+v==minimum)
    check(tag+'-sign',unsat,x>=0,6*x<=1,*test,1+nr+s+w-4*v-24*x<=0)
check('sharp-near-miss',unsat,0<=a,a<=1,x>=0,(4-24*x)*a>=4.18879*.99)
check('positive-coupling-target',sat,x>=0,6*x<=1,5-24*x==4.18879)
check('signed-vacuum-tied',unsat,a*a<=2*b,b>0,c>0,c<=4*a,d==(-68)*b,9*(-d)<2*c*c*9.5625)
check('mass-pair',unsat,a!=b,u+v==0,a*u+b*v==0,u!=0)
check('bare-terms',sat,c==4,d==-34,e+c==5,d+f==0)
check('endpoint-polynomial',unsat,r>=1,r<=2,11*r*r-28*r+11==0)
check('root-survives',sat,r>2,11*r*r-28*r+11==0)
check('scalar-shell',unsat,k*k==w*w,3*x*(k*k-w*w)!=0)
check('spatial-term',sat,k==w,w==1,x==1,-2*w*w+2*x*k*k==0)
check('equal-L-unequal-T',sat,l+2*m==1,p+2*q==1,m==.25,q==.4,l>0,p>0)
check('sound-and-lambda',unsat,l+2*m==1,p+2*q==1,m!=q,l==p)
check('non-gaussian-gate',sat,h==1,x==2,k==.15,h*h+20*k==x*x)
check('corrected-gate',unsat,h>=0,x>=0,h*h+20*k==x*x+20*k,x!=h)
check('two-cycle',unsat,m>0,n>m,2*m*a==n*n-m*m,2*n*b==n*n-m*m,2*a*b!=(n-m)*(a+b))
check('co-rescale',sat,x==2,r==1,t==1,x*r*(t/x)==r*t)
check('wrong-moment-control',sat,a==0.1,b==0.01,c==4,d==(-68)*b,9*(-d)<2*c*c*9.5625)
print('totals',tot[0],'UNSAT',tot[1],'SAT')
