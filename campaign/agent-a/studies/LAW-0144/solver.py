"""Exact real and integer consistency checks, explicit attacks and replay."""
import z3 as z
from collections import Counter
from fractions import Fraction
import csv
Q=z.Q
x,y,u,v,r,w,d,a,b,c,e,g,t,h,j,k,m,n,s,p=z.Reals('x y u v r w d a b c e g t h j k m n s p')
sq=lambda x:x*x
statuses=[];queries=[];models={}
def ask(name,goal,*hyp,want='unsat'):
    S=z.Solver();S.set(timeout=15000)
    S.add(*hyp,goal if want=='sat' else z.Not(goal))
    queries.append('; '+name+'\n'+S.sexpr()+'(check-sat)\n(reset)\n')
    result=str(S.check());statuses.append(result)
    print(name,result,flush=True)
    assert result==want,name
    if want=='sat':
        M=S.model();models[name]=M
        print(' '.join(sorted(str(i)+'='+str(M[i]) for i in M)))
def case(name,*conditions):ask(name,z.BoolVal(True),*conditions,want='sat')
# Characters, adjunction and anomaly
ask('surface traces',r==3,2+x==3,3*r==7+2*x)
ask('Hodge pairs',z.And(x==6,y==9),3*x==2*(7+2),6*(x-y)==-18)
ask('adjunction',x+y-(x+y+2*w)==-2*w)
ask('Noether',d*x+e*x==12*x,d+e==12)
ask('index product',144*n==m*x*y,m>0,m*n==a*b,m*x==12*a,m*y==12*b)
ask('degree equality',4*n==x,m>0,m*n==a*b,m*x==12*a,b==3)
ask('full covector',c==4*k,m>0,m*c==12*(x+y),m*k==3*(x+y))
ask('aligned',3*c==4*g,c==4*k,g==3*k)
ask('net',n==3,m==3,m*n==9)
ask('source balance',(2*v-c)+(2*h-c)+2*w==0,v+h+w==c)
ask('standard wall',x==6,2*x==2*v-c,v==c,c==12)
case('brane location',v==0,h==6,c==12,w==6,v+h+w==c,2*p==1,v-c/2+(1-p)*w!=6)
case('other degrees',m==1,n==81,x==108,4*n!=x)
case('zero index',v==12,c==12,h==0,w==0,v+h+w==c,n==0)
ask('Gram',u*u-3*v*v-3*w*w==-8,u==4,v==-2,w==-2)
ask('split c2',c==12*d,2*c== -(x+y+u),x==-8*d,y==-8*d,u==-8*d)
ask('line RR',j==0,12*j==2*x+y,x==0,y==0)
ask('hidden remains trivial',h==0,c==v,c==v+h+w,w==0)
for j0,(s0,rank) in enumerate([(132,110),(126,105),(120,100),(114,95),(108,90)]):
    ask('quintic '+str(j0),n==rank,6*n==5*s0)
case('identical class distinct spectra',c==50,6*u==5*126,6*v==5*108,u!=v)
# Linear thresholds, derivative of rational norm and inversion
ask('orbifold parity',x==0,x==-x)
ask('split readout',d*(x+y)==x-y,x==s+t,y==s-t,d*s==t)
ask('G derivative',3*j==g,3*j==-3*h-g,3*h==-2*g)
ask('radial norm',n+3*u==0,3*u==-n)
ask('inverse product',x*(-y)+y*x==0)
ask('shape shift',x*(v-1)-x*v==-x)
D=r*r+r+1
P=8*r**6+26*r**5+49*r**4+56*r**3+49*r**2+26*r+8
dP=48*r**5+130*r**4+196*r**3+168*r*r+98*r+26
U=r*r-2*r-2;V=2*r*r+2*r-1
ask('differentiate norm',dP*D-3*P*(2*r+1)==-(r*r-1)*U*V)
ask('dual factor',U==(r-1)**2-3)
ask('positive factor',V>0,r>=1)
ask('negative slope',r*(r-1)**2*(r+1)**2*U*V<0,r>1,U<0)
ask('positive slope',r*(r-1)**2*(r+1)**2*U*V>0,r>1,U>0)
ask('coincident',z.Or(r==1,U==0),r>=1,r*(r-1)**2*(r+1)**2*U*V==0)
ask('threshold independent ratio',-(r-1)*(r+1)**3*(2*r*r+r+2)<0,r>1)
ask('r=2 norm',343*x==4248,r==2,2*x*D**3==3*P)
ask('r=2 slope',16807*x==-297,r==2,4*x*D**5==3*r*(r*r-1)**2*U*V)
ask('r=3 slope',371293*x==3312,r==3,4*x*D**5==3*r*(r*r-1)**2*U*V)
case('stationary away from alignment',U==0,r>1,(r-1)*(r+1)>0)
case('different threshold',r==2,d==Q(1,100),x==0,x!= -Q(162,455)*d)
case('gauge silent',j==0,y==6,x==6,j*(x+y)==x-y)
# Old response controls
ask('signed Chern alternative',z.And(a==24,b==60),2*a+b==108,8*a-5*b==-108)
ask('interior mimic',r==2,r>0,r*(r-2)*(4*r+5)==0)
ask('wrong cubic fails integral RR',6*z.Int('lineIndex')!=19)
ask('scale freedom',(k*a*r*r+2*k*(a-b)*r-k*b)*(a*r+b)==(a*r*r+2*(a-b)*r-b)*(k*a*r+k*b))
ask('closed channel',x*x+w*w!=m*m,x>=0,m>=0,w>=0,w>m)
case('signal inaccessible',w==0,t==1,m==2,w*w!=t*t-m*m)
case('massless but common coupling',x==y,x==1,m==0,x-y==0)
case('scale indistinguishable',k==3,a==12,b==12,k*a==36,k*b==36)
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
