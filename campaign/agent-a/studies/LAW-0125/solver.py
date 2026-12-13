"""Z3 exclusions and explicit rivals, then replay concrete decisions."""
import z3 as z
from pathlib import Path
from bounds import *
tests=[];statuses=[];ws=[]
def ask(label,terms,logic='QF_NRA',sat=False):
    s=z.SolverFor(logic);s.set(timeout=20000);s.add(*terms)
    tests.append('; '+label+'\n(reset)\n(set-logic '+logic+')\n'+s.sexpr()+'\n(check-sat)\n')
    ans=s.check()
    if ans==z.unknown:print(s.reason_unknown())
    print(label,ans,flush=True)
    assert str(ans)==('sat' if sat else 'unsat')
    statuses.append(str(ans))
    if sat:
        m=s.model()
        assert all(z.is_true(m.eval(t,model_completion=True)) for t in terms)
        print(sorted((str(k),str(m[k])) for k in m))
        return m

def motors():
    k,l,m,c,u,t,h,s=z.Ints('k load motor carrier auxiliary stake threshold signed')
    def no(label,*terms):ask(label,list(terms),'QF_LIA')
    base=[0<=k,k<=4,t==8-2*k,m>=0,m<=1,u>=0,c>=0,l>=0,l+t+c+u+m==8]
    no('one_token_odd',*base,c==0,u==0,m==1,l%2==0)
    no('floor_guard',*base,m==1,l>=4,k<=2)
    no('no_positive_from_tie',*base,k==2,m==1,l>=4)
    no('false_trigger',*base,k>=3,m==1,u+c==0,l!=2*k-1)
    no('two_token_floor',*base,k>=3,m==1,u==1,c==0,z.Or(l<4,l%2!=0))
    no('inverse_guard',*base,c==1,u+m==0,k>=3,z.And(l!=5,l!=7))
    no('rotor_pair',m==1,s==-m,s+m!=0)
    no('no_crossing',s<=24,t>=25,t<=s+1,z.Or(s!=24,t!=25))
    no('short_path',s>=25,t>=s,t<25)
    for j in (3,4):
        x=ask('even_auxiliary_'+str(j),base+[k==j,m==1,u==1,c==0,l>=4],'QF_LIA',True)
        load=x[l].as_long();assert load+2==2*j
        ws.append(dict(test='even_auxiliary',inputs=j,outputs=load,effect='motor and auxiliary excited'))
    # Same original charge and rotor, substitute feed from the stake.
    alt=ask('wrong_battery',[k==3,l==2*k,t==8-2*k-1,t>=0,l+t+1==8],'QF_LIA',True)
    assert alt[l].as_long()==6 and alt[t].as_long()==1
    ws.append(dict(test='wrong_battery',inputs=3,outputs='6 1',effect='unchanged load, stake pays'))
    # Hidden polarization at emission. Same sign, charge and zero-polarization calibration.
    for j in (3,4):
        a=ask('hidden_block_'+str(j),[k==j,h==z.If(k==j,1,0),m==1-h,m==0],'QF_LIA',True)
        assert a[h].as_long()==1
        accepted=binom(4,7-j,P)/2
        ws.append(dict(test='hidden_block',inputs=j,outputs=float(accepted),effect='remaining dephased occupancy'))
    for n in (2,4,6,8,10,12,64,1024):
        h=n//2;S,_,_=sharp(n,P)
        minor=k*(k-h) if S[0]==0 else (S[1]-h)*(S[2]-h)-(k-S[1])*(k-S[2])
        scale=n*h if S[0]==0 else (S[1]-h)*(S[2]-h)
        ask('pointwise_'+str(n),[0<=k,k<=n,minor>z.If(k>h,scale,0)],'QF_NIA')

def stats():
    p,v,x,y,a,b,c,d,e,g,q,f,h,t,w=z.Reals('p v x y a b c d e g q f h t w')
    calibration=[v>0,4*v*v==2*v+1,50*p==25+9*v]
    def no(name,*terms):ask(name,list(terms))
    no('threshold_margin',*calibration,10*(4*p*p*p-3*p*p*p*p-z.Q(5,16))<=2)
    no('variance_small',*calibration,12*(2*p-1)*(2*p-1)<=4*p*(1-p))
    for n in (6,8,10):
        H=z.Q(2**n-comb(n,n//2),2**(n+1))
        no('cantelli_'+str(n),*calibration,n*(2*p-1)*(2*p-1)*(1-H)<=4*p*(1-p)*H)
    # Arbitrary success count law. First and second factorial moments only.
    weights=[a,b,c,d,e]
    ask('four_lower',[a>=0,b>=0,c>=0,d>=0,e>=0,a+b+c+d+e==1,x==b+2*c+3*d+4*e,y==2*c+6*d+12*e,8*(d+e)<y-x],'QF_LRA')
    no('four_loses',*calibration,2*(12*p*p-4*p)>=5)
    witness=ask('pair_rival',[*calibration,8*e==12*p*p-4*p,2*c==4*p-4*e,a==1-c-e,a>=0,c>=0,e>=0]+[b==0,d==0,16*e<5],sat=True)
    vals=[float(witness[t].approx(35).as_fraction()) if z.is_algebraic_value(witness[t]) else float(witness[t].as_fraction()) for t in weights]
    check(sum(vals),1);check(vals[4],float(sharp(4,P)[2]))
    # Assign positions uniformly. With independent fair targets B every
    # single and pair comparison table is the ordinary product table.
    words=list(product((0,1),repeat=4))
    def prob(s):return vals[sum(s)]/comb(4,sum(s))
    for i,j in ((i,j) for i in range(4) for j in range(i)):
        for u,r in product((0,1),repeat=2):
            check(sum(prob(s) for s in words if s[i]==u and s[j]==r),
                 float(P**(u+r)*(1-P)**(2-u-r)))
    ws.append(dict(test='pair_rival',inputs='success counts',outputs=' '.join(map(str,vals)),effect='qualifies below 5/16'))
    no('product_noise_floor',g>0,g*g==5,16*(4315+583*g)<=5*12800)
    no('half_mirror',a==b,c==a+b,2*a!=c)
    no('endpoint_recurrence',a!=0,b==c,d==e,a*x==f*b-g*d,a*y==f*c-g*e,x!=y)
    no('current_balance',w==x-y,w==0,x!=y)
    no('finite_window',8*a>=3,4*a<=1+3*b,6*b<1)
    no('window_constant',q>=0,q<=z.Q(22,7),t>=1,64*q*q*t>6*121*(t+1))
    no('common_envelope',x>0,a>b,x*a<=x*b)
    no('orientation_attack',a==1,b==-1,a*a!=b*b)
    no('spin_cancel',a==-b,8*a+b!=7*a)
    no('opposite_switch',a*a==1,b*b==1,a*b*a!=b)
    no('mean_square',p>=0,p<=1,p*(1-p)>z.Q(1,4))
    no('ordered_weight',x>=0,x<=1,y>=0,y<=1,x*y>x)
    no('deposition',a+b+c+d==1,1-d!=a+b+c)
motors();stats()
table('witnesses',ws)
Path('queries.smt2').write_text(''.join(tests))
Path('expected.log').write_text('\n'.join(statuses)+'\n')
print('total',len(statuses),'sat',len(ws),'unsat',statuses.count('unsat'))
