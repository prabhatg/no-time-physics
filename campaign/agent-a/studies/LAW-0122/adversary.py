"""Exact checks on the hypotheses used in the analytic arguments."""
import z3 as z
from pathlib import Path
from fractions import Fraction
from calibration import *
Q=z.Q
queries=[];answers=[]
def test(name,*terms,sat=False,logic='QF_NRA'):
    s=z.SolverFor(logic);s.set(timeout=10000)
    s.add(*terms)
    queries.append('; '+name+'\n(reset)\n(set-logic '+logic+')\n'+s.sexpr()+'\n(check-sat)\n')
    result=s.check()
    print(name,result,flush=True);answers.append(str(result))
    if result==z.sat:
        model=s.model()
        print('witness',sorted((str(k),str(model[k])) for k in model))
        assert all(z.is_true(model.eval(t,model_completion=True)) for t in terms)
    assert str(result)==('sat' if sat else 'unsat')
    if sat:return model
def val(m,x):return float(Fraction(str(m.eval(x))))
def run():
    x=np.array(list(product([-1,1],repeat=4)));par=x.prod(axis=1)
    p=z.Reals(' '.join('p'+str(i) for i in range(16)))
    def ev(f):return sum(int(v)*u for v,u in zip(f,p))
    base=[sum(p)==1,*[r>=0 for r in p]]
    moment=ev(par)
    rows=[]
    def lp(name,conditions,target=None):
        m=test(name,*base,*conditions,sat=target is not None,logic='QF_LRA')
        if target is not None:
            w=np.array([val(m,r) for r in p]);check(w.sum(),1);check(w@par,float(target))
            C=sensor(x,w,1)[0];check(C,V*float(target))
            rows.append(dict(test=name,parity=float(target),agreement=(1+C)/2,weights=' '.join(map(str,w))))
    pair=[ev(t)==0 for t in x.T]+[5*ev(t)==3 for t in (x[:,:-1]*x[:,1:]).T]
    lp('pair_floor',pair+[moment<Q(1,5)])
    lp('pair_min',pair+[moment==Q(1,5)],.2)
    lp('pair_max',pair+[moment==1],1)
    lp('pair_not_markov',pair+[moment==Q(9,25),ev(x[:,0]*x[:,2])!=Q(9,25)],.36)
    for name,r,lo,hi in [('fair',0,-125,125),('biased',3,37,77)]:
        # The 32 marginal entries across all four triples.
        exact=[Fraction(1,16)*np.prod([1+Fraction(r,5)*int(y[i]*y[i+1]) for i in range(3)]) for y in x]
        proper=[p[i]+p[i^j]==str(exact[i]+exact[i^j]) for i in range(16) for j in (1,2,4,8) if not i&j]
        for side,t,cond in [('lower',lo,125*moment<lo),('upper',hi,125*moment>hi)]:
            lp(name+side+'Exclusion',proper+[cond])
            lp(name+side+'Witness',proper+[125*moment==t],t/125)
    write('witnesses',rows)
    a,b,c,d,e,f,g,h,s,v,w,y,t,r,k,u=z.Reals('a b c d e f g h s v w y t r k u')
    test('bond_bound',a>=0,b>=0,c>=0,d>=0,a+b+c+d==1,r==a+b-c-d,
         t==a-b+c-d,a-b-c+d<r+t-1)
    test('independent_bonds',a+b+c+d==1,a*d==b*c,r==a+b-c-d,t==a-b+c-d,a-b-c+d!=r*t)
    test('fair_transition',a+b==1,c+d==1,a+c==1,r==a-b,r!=d-c)
    test('eigen_visibility',4*v*v-2*v-1==0,v>0,z.Or(1000*v<809,1000*v>810))
    test('uniform_accuracy',4*v*v-2*v-1==0,v>0,5*t>=1,2*s==1+v*t,1000*s<580)
    test('markov_accuracy',4*v*v-2*v-1==0,v>0,50*s==25+9*v,z.Or(10000*s<6456,10000*s>6457))
    test('selection',a>=0,b>=0,a+b>0,t*(a+b)==a-b,t>1)
    test('unbiased_iff',a+b>0,t*(a+b)==a-b,t==0,a!=b)
    test('secret_phase',a+b>0,t*(a+b)==a-b,u*(a+b)==b-a,u!=-t)
    test('log_cost_proxy',k>=0,2*k>=t*t,4*v*v-2*v-1==0,v>0,
        2*s==v*t,2*s*s>v*v*k)
    test('ledger',a>=0,b>=0,c>=0,d>=0,a+b+c+d==1,2*a==(a+b)*(1+t),a-b!=(1-c-d)*t)
    test('common_hazard',g>0,s==g*(a+b),a==b,2*g*a!=s)
    test('dephase_preserves_rate',s==a+d,a==b,c==d,b+c!=s)
    test('dark_coherence',a==b,b==c,a+b-2*c!=0)
    test('leak_mixture',873*a==76,b==r*a,873*b!=76*r)
    test('detuning_bound',t>0,s>=0,2*s*t<a,b>=a-2*s*t,b<=0)
    test('stored_energy',k*w+(r-k)*w!=r*w)
    test('sharp_stationary',e==0,a==e*e,b>=0,b<=a,b!=0)
    test('ring_energy',a==-b,a*a!=b*b)
    test('ring_cancellation',a==-b,a*c+b*c!=0)
    test('counter_rotation',a==-b,8*s==8*a+b,8*s!=7*a)
    test('spin_reversal',a==-b,t==a*c+b*d,u==b*c+a*d,u-t!= -2*t)
    test('magnetic_ratio',a==-b,u==a*c+b*d,s==a*r*c+b*r*d,s!=r*u)
    test('length_rescaling',r>0,w>0,t==r*r*r*w,s*r*r*r==1,s*t!=w)
    Path('queries.smt2').write_text(''.join(queries))
    Path('expected.log').write_text(''.join(s+'\n' for s in answers))
if __name__=='__main__':run()
