"""Generate standalone queries. Replay every SAT probability table in the amplitude scorer."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import z3 as z
from records import score,check,probabilities,save

queries=[];statuses=[];witnesses=[]
def query(name,terms,sat=False,logic='QF_NRA'):
    s=z.SolverFor(logic);s.set(timeout=15000);s.add(*terms)
    queries.append('; '+name+'\n(reset)\n(set-logic '+logic+')\n'+s.sexpr()+'\n(check-sat)\n')
    r=s.check();statuses.append(str(r))
    print(name,r,flush=True)
    if r==z.unknown:print(s.reason_unknown())
    assert r==(z.sat if sat else z.unsat)
    if sat:
        m=s.model()
        assert all(z.is_true(m.eval(t,model_completion=True)) for t in terms)
        return m
def rat(x):return z.RealVal(str(x))
def dist(name,rho,proper,limit):
    tags=list(product([1,-1],repeat=4))
    words=[(t,d) for t in tags for d in (1,-1)]
    p=z.Reals(' '.join('p'+str(i) for i in range(32)))
    q=[(1+rho*a*b)*(1+rho*b*c)*(1+rho*c*d)/F(16) for a,b,c,d in tags]
    base=[r>=0 for r in p]+[p[2*i]+p[2*i+1]==rat(t) for i,t in enumerate(q)]
    base += [sum(p[::2])==rat('1/2')]
    H=sum(a*b*c*e*d*r for ((a,b,c,e),d),r in zip(words,p))
    if proper:
        # Sum out each tag, for each remaining assignment and each d.
        base += [2*(p[i]+p[i^bit])==rat(q[i//2]+q[(i^bit)//2])
                 for i in range(32) for bit in [2,4,8,16] if not i&bit]
    for side in (1,-1):
        n=name+str(side)
        query(n+' beyond',base+[side*H>rat(limit)],logic='QF_LRA')
        m=query(n+' attained',base+[side*H==rat(limit)],True,'QF_LRA')
        weights=[F(str(m.eval(r))) for r in p]
        src=[]
        for i,t in enumerate(tags):
            pp,pm=weights[2*i:2*i+2]
            assert pp+pm==q[i] and min(pp,pm)>=0
            src.append((t,float(q[i]),t[0]*t[1]*t[2]*t[3],float((pp-pm)/q[i]),0))
        for shift in range(3):
            w=score(n,src,probabilities(4,shift=shift))
            check(w['h'],float(side*limit))
            witnesses.append(dict(shift=shift,weights=' '.join(map(str,weights)),**w))
    if proper:
        query(name+' non-parity difference',base+[
            z.Or(*[32*r!=16*rat(q[i//2])+a*b*c*e*d*H
                for i,(((a,b,c,e),d),r) in enumerate(zip(words,p))])],logic='QF_LRA')
dist('uniform',F(0),True,F(1))
dist('markovProper',F(3,5),True,F(8,125))
dist('markovOnly',F(3,5),False,F(16,25))
save('witnesses',witnesses)
a,b,c,d,e,f,g,h,u,v,x,y,r,m,t,j,k,l,w,n=z.Reals('a b c d e f g h u v x y r m t j k l w n')
def no(name,*ts):query(name,list(ts))
no('variance disk',u==x*x+h*h,v<=u,u*u<=v,u>1)
no('pure excludes hidden',x==1,x*x+h*h<=1,h!=0)
no('qubit joint determinant',x*x+h*h<=1,(1+h)*(1-h)<x*x)
no('two involutions cross terms',a+b==0,x*x*c+h*h+x*h*a+h*x*b>x*x+h*h,c<=1)
no('proper data ambiguity suppressed by readability',x>=rat('24/25'),x*x+h*h<=1,25*25*h*h>49)
no('parity conditioned norm',a>=0,b>=0,a+b==1,a-b==m,
   c*c+h*h<=4*a*a,d*d+h*h<=4*b*b,2*x==c+d,x*x+h*h>1)
no('biased accessible bound',m>=0,m<=1,4*a*a<=(1+m)*(1+m)-h*h,
   4*b*b<=(1-m)*(1-m)-h*h,x==a+b,a>=0,b>=0,x*x+h*h>1)
no('sector selection identity',a+b==c+d,a+b+c+d==1,m==a+c-b-d,h==a-b-c+d,
   (t+j)*r==t-j,t+j>0,2*(t*(a-b)+j*(c-d))!=(t+j)*(m+r*h))
no('flip separates',r!=0,h!=0,m+r*h==m-r*h)
no('echo',t==j,t>0,r*(t+j)==t-j,r!=0)
no('last-only rival',r>0,r<1,h!=0,r*h==h)
bounds=[4*v*v==1+2*v,v>0,10000*r>=4647,10000*r<=4648]
no('agreement interval',*bounds,2*a==1+v*r*h,h*h<=1,z.Or(10000*a<3119,10000*a>6881))
no('robust clean Markov',*bounds,25*m==9,25*h>=-16,2*a==1+v*(m+r*h),1000*a<525)
no('shift defeats Markov',4*v*v==1+2*v,v>0,100*r>=95,25*m==9,25*h==-16,2*a==1+v*(m+r*h),10*a>=4)
no('robust full proper Markov',25*m==9,125*h>=-8,125*h<=8,r*r<=1,125*(m+r*h)<37)
no('battery and store', (n-k)*w+k*w+(1-a)+(1-b)+a+b!=n*w+2)
no('signed rings',a==-b,8*a+b!=7*a)
no('error attenuation',u==(1-e)*(1-e)+e*e,y==2*e*(1-e),u-y!=(1-2*e)*(1-2*e))
no('port conservation',a+b+c==1,a+b!=1-c)
no('two exchanges after issue impossible for four',k==1+a-b,a>=0,b>=0,a+b<=2,k==4)
no('three nested cuts',a==b+c,b==u,c==v,v==w,w==t,a!=u+t)
no('no monotone inverse',u>v,w>=u,w==v)
no('ledger',a+b+c+d==1,d==u+v+w,1-u!=a+b+c+v+w)
Path('queries.smt2').write_text(''.join(queries))
Path('expected.log').write_text('\n'.join(statuses)+'\n')
print('queries',len(statuses),'witnesses',statuses.count('sat'))
