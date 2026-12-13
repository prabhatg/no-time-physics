"""Solver audit with stand-alone replay. Exact integer, real and LRA domains."""
from action import *
from pathlib import Path
import z3 as z
tests=[];answers=[];witness=[]
def ask(label,terms,logic='QF_NRA',want='unsat'):
    s=z.SolverFor(logic);s.set(timeout=15000);s.add(*terms)
    tests.append('; '+label+'\n(reset)\n(set-logic '+logic+')\n'+s.sexpr()+'\n(check-sat)\n')
    result=s.check();print(label,result,flush=True)
    if result==z.unknown:print(s.reason_unknown())
    assert str(result)==want
    answers.append(want)
    if result==z.sat:
        m=s.model()
        assert all(z.is_true(m.eval(t,model_completion=True)) for t in terms)
        print(sorted((str(k),str(m[k])) for k in m))
        return m

def shells_check():
    j,k,l,h=z.Ints('j k l h')
    for m,n in [(4,3),(17,11),(80,63)]:
        for p,q in [(1,1),(2,1),(3,2),(5,3),(201,100)]:
            cond=[j>=0,k>=0,l>=0,h>=0,j<=m,k<=n,l<=m,h<=n,
                 q*j+p*k==q*l+p*h,(j+k-l-h)%2==1]
            can=(p+q)%2 and p<=m and q<=n
            r=ask(f'shell_{m}_{n}_{p}_{q}',cond,'QF_LIA','sat' if can else 'unsat')
            if can:
                a,b,c,d=[r[t].as_long() for t in (j,k,l,h)]
                assert q*a+p*b==q*c+p*d and (a+b+c+d)%2
                B,total,sig=shells(m,n,F(p,q));s=q*a+p*b
                assert B<1 and abs(sig[s])<total[s]
                witness.append(dict(kind='collision',case=f'{m}_{n}_{p}_{q}',values=f'{a} {b} {c} {d}',
                    consequence='shell signed/total',result=f'{sig[s]}/{total[s]}'))

def support_check():
    words=list(product([1,-1],repeat=4))
    w=z.Reals(' '.join('p'+str(j) for j in range(16)))
    h=sum(int(np.prod(t))*x for x,t in zip(w,words))
    base=[x>=0 for x in w]+[sum(w)==1]+[8*(w[j]+w[j^b])==1 for b in (1,2,4,8) for j in range(16) if not j&b]
    for side in (1,-1):
        ask('parity_exclude'+str(side),base+[side*h>1],'QF_LRA')
        M=ask('support'+str(side),base+[h==side],'QF_LRA','sat')
        weights=[F(str(M.eval(x))) for x in w]
        gain=sum(float(u)*event(4,1,model='honest' if np.prod(t)==1 else 'misroute')[5] for t,u in zip(words,weights))
        close(gain,side*V)
        witness.append(dict(kind='support',case=side,values=' '.join(map(str,weights)),
                       consequence='gain_even_parity',result=gain))

def interventions():
    # Unobserved control branches of an arbitrary phase-sign table.
    f=z.Ints('pp pm mp mm')
    base=[z.Or(w==1,w==-1) for w in f]+[f[0]==1,f[3]==1]
    m=ask('passive_steering',base+[f[1]+f[2]==-2],'QF_LIA','sat')
    v=[m[t].as_long() for t in f];assert v==[1,-1,-1,1]
    gain=event(4,1,'reverse','steer')[5];close(gain,V)
    witness.append(dict(kind='steer',case='reverse',values=str(v),consequence='gain_even_parity',result=gain))
    ask('intervention_excludes',base+[f[1]+f[2]==2,z.Or(*[w!=1 for w in f])],'QF_LIA')
    i,j,k,s=z.Ints('i j k s')
    ask('illegal_before_arm',[i==0,j==1,k==1,i+j+k==3],'QF_LIA')
    ask('gate_energy',[s>=-1,s<=1,(1+s)+(1-s)!=2],'QF_LIA')
    ask('gate_range',[z.Or(s==1,s==-1),z.Or(1+s<0,1+s>2)],'QF_LIA')
    ask('charge_and_deposit',[i-j+j+1-k+k+1+s+1-s!=i+3],'QF_LIA')

def algebra():
    a,b,c,d,e,h,k,m,n,p,q,r,s,t,u,v,w,x,y=z.Reals('a b c d e h k m n p q r s t u v w x y')
    def no(name,*terms):ask(name,list(terms))
    no('rank_one_gap',k!=0,a!=0,b!=0,w+k*a*b==w-k*a*b)
    no('square_merge',m>=0,n>=0,(m*a+n*b)*(m*a+n*b)>(m+n)*(m*a*a+n*b*b))
    no('signed_loss',a>0,b>0,(a-b)*(a-b)>=(a+b)*(a+b))
    no('factorized_score',p+q==1,p-q==c,p*x-q*x!=c*x)
    no('score_shift',p+q==1,p-q==c,2*(p*x-q*y)!=x-y+c*(x+y))
    no('mirror_pool',(p*x-q*y)+(p*y-q*x)!=(p-q)*(x+y))
    no('fair_cancel',p+q==1,p-q==c,x+y>0,t*(x+y)==p*x-q*y+p*y-q*x,t!=c)
    no('postselection',x>=0,y>=0,x+y>0,p>0,q>0,p+q==1,x!=y,
       p*x-q*y==(p-q)*(p*x+q*y))
    no('phase_shift_identity',a*b!=0,a*a==1,b*b==1,(a*b)*a!=b)
    no('sign_noise',(1-2*e)*(1-2*e)!=(1-e)*(1-e)+e*e-2*e*(1-e))
    no('clock_norm',p*p+q*q==1,(p*p-q*q)*(p*p-q*q)+4*p*p*q*q!=1)
    no('chiral_edge',a==-b,a*a==1,a*b*h!=-h)
    no('equal_gaps',d!=0,h+d==h-d)
    no('force_readout',m>=0,t>=0,t<=m,q>0,q*t>q*m)
    vis=[4*v*v==1+2*v,v>0,25*c==9*v]
    no('load_threshold',*vis,100*c<=28)
    no('agreement_enclosure',*vis,2*r==1+c,z.Or(10000*r<6456,10000*r>6457))
    no('fourth_phase_rival',*vis,2*a==1+v,2*b==1-v,10*(a-b)<=8)
    no('offset_reversal',*vis,10000*x>=1744,10000*x<=1745,2*y==1,
         p==1+c,q==1-c,s*(p*x+q*y)==p*x-q*y,100*s>=-22)
    no('action_pool_positive',*vis,x+y>0,(1+c)*(x+y)<=(1-c)*(x+y))
    no('variance',t>=0,t<=1,x==2*t-1,x*x>1)
    no('field_exchange',b==-a,8*a+b!=7*a)
    no('spin_transfer',a+b==0,a-1+b+1!=0)
def battery():
    import itertools
    x=z.Reals('x0 x1 x2 x3 x4')
    u,v,p=z.Reals('passive visibility success')
    M=sum(i*t for i,t in enumerate(x));Q=sum(i*(i-1)*t for i,t in enumerate(x))
    probs=[sum(x)==1]+[t>=0 for t in x]
    perms=[u<=sum(a*t for a,t in zip(r,x)) for r in itertools.permutations(range(5))]
    ask('all_120_permutations',probs+perms+[3*u>22-13*M+3*Q],'QF_LRA')
    vis=[v>0,4*v*v==1+2*v,50*p==25+9*v]
    ask('one_copy_loses',vis+[3*p>=2])
    ask('two_moment_floor',vis+[1000*(76*p-34-36*p*p)<=60])
    # Sharp algebraic extremizer. The rational enclosure below contains
    # the unique positive-visibility solution; compare against the CSV.
    unique=vis+probs+[M==4*p,Q==12*p*p,x[0]==0,x[2]==x[3]]
    ask('ordering',unique+[z.Or(x[2]<x[4],x[4]<x[1],x[1]<0)])
    ask('nonnegative_extremum',vis+[M==4*p,Q==12*p*p,x[0]==0,x[2]==x[3],sum(x)==1,
          z.Or(*[a<0 for a in x])])
    ask('sharp_certificate',unique+[u==3*x[1]+x[2]+2*x[4],3*u!=22-13*M+3*Q])
shells_check();support_check();interventions();algebra();battery()
table('witnesses',witness)
Path('queries.smt2').write_text(''.join(tests))
Path('expected.log').write_text('\n'.join(answers)+'\n')
print('total',len(tests),'sat',len(witness),'unsat',answers.count('unsat'))
