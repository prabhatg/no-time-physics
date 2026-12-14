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
a,b,c,l,q,h,i,j,k,m,n,t,u,v,w,x,y,r,p,d=z.Ints('a b c l q h i j k m n t u v w x y r p d')
ask('diagonal center',z.And(a%3==b%3,b%3==c%3),(a-b)%3==0,(b-c)%3==0)
ask('all central',((a+b+c)%3==0)==z.And((a-b)%3==(b-c)%3,(b-c)%3==(c-a)%3))
ask('triple charged',z.And((a+b+c)%3!=0,(a-b)%3==1,(c-a)%3==2),a==1,b==0,c==0)
ask('one of each',z.Distinct((a-b)%3,(b-c)%3,(c-a)%3),(a+b+c)%3!=0)
case('no breaking',a==1,b==1,c==1,(a+b+c)%3==0)
ask('picard',z.And(x==6,y==4),x+2*y==14,x-y==2)
ask('regular',z.And(i==3,j==3,k==3),i+j+k==9,i==j,j==k)
ask('Wilson index',x-y==3,x==9-l,y==6-l)
ask('zero gauge anomaly',3*(x-y)-3*(u-v)==0,x-y==3,u-v==3)
ask('mixed reps',x==5,x+1==2*2+1+1)
ask('fixed term no lift',n>=23,k>=2,r+k==32,n>=53-r)
ask('Euler',x==10,x==4*4-6)
ask('diagonal deformation',x==20,x+10==30)
ask('poly',r==6,r==14-8)
ask('rank via characters',z.And(i==10,j==10),i+2*j==30,i-j==0)
ask('End count',r==48,r==2*30+2*4-20)
ask('invariant residual',r==16,r==2*(10-4+2))
ask('no twenty with these maps',h!=20,h==24-r,r==8)
case('loss of surjectivity changes upper count',h==24+8-2*r,r==6,h==20)
ask('incidence pivots',z.And(x==0,y==0,u==0),x+y==0,y+u==0,u+x==0)
A,B,C,D=z.Reals('A B C D')
ask('weighted block',z.And(A==0,B==0,C==0),A+B==0,B+C==0,C+A==0)
ask('rank two',z.Or(A*C!=0,A*D!=0,B*C!=0,B*D!=0),z.Or(A!=0,B!=0),z.Or(C!=0,D!=0))
ask('rank defect',z.Or(z.And(A==0,B==0),z.And(C==0,D==0)),A*C==0,A*D==0,B*C==0,B*D==0)
case('one side',A==1,B==0,C==0,D==0)
case('two sides',A==1,B==0,C==0,D==1,A*D!=0)
ask('Gram',z.And(A==0,B==0),-8*A+4*B==0,4*A-8*B==0)
case('off slice zero',A==Q(1,20),B==-Q(1,40),A+2*B==0)
case('one sided fails',A==Q(1,20),B==0,-16*(A+2*B)!=0)
# l,q,h are ranks. pL,pQ,pQc are residual pairs
bounds=[l>=0,q>=0,h>=0,l<=6,q<=4,h<=4]
local=bounds+[l<=2,q==0,h==0]
PL,PQ,PH=6-l,4-q,4-h
BC,BL,BR=3*(PQ+PH),3*(PL+PQ),3*(PL+PH)
ask('full rank needed',z.And(l==6,q==4,h==4),*bounds,PL+PQ+PH==0)
ask('even coarse bound fails',PL+PQ+PH>=6,*bounds,l<=4,q<=2,h<=2)
ask('residual copies',PL+PQ+PH>=12,*local)
ask('light matter',z.And(9-l>=7,7-q==7,7-h==7),*local)
ask('exact massless count',9*((9-l)+PL+(7-q)+PQ+(7-h)+PH)==9*(37-2*l),*local)
ask('gauge slopes',z.And(BC==24,BL==30-3*l,BR==30-3*l),*local)
ask('diagnostic',BL+BR-BC==6*PL)
ask('Q diagnostic',BL+BC-BR==6*PQ)
ask('Qc diagnostic',BR+BC-BL==6*PH)
ask('common change',z.And(PL==PQ,PQ==PH),BC==BL,BL==BR)
ask('local unification',l==2,*local,BC==BL,BL==BR)
ask('full ranks have zero coefficients',z.And(l==6,q==4,h==4),BC==0,BL==0,BR==0)
ask('minimal distinguishable',BC>0,*local)
ask('pole bound',12*B<A,2*A-24*B>0)
for i0 in range(5):
    case('equal running '+str(i0),*bounds,BC==BL,BL==BR,BC==6*i0)
case('local null',*local,l==0)
case('asymmetric',*bounds,l==3,q==2,h==1,BL!=BR)
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
