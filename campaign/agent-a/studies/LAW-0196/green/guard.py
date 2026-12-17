"""SMT guards over exact reals. Spectral endpoints use LAW-0195 units."""
from pathlib import Path
from z3 import And,Not,Reals,SolverFor,unsat

def prove(name,hyps,claim):
    s=SolverFor('QF_NRA')
    s.add(*hyps,Not(claim))
    assert s.check()==unsat,name
    print(name,'UNSAT')

L,r,b,w,u,q,D,z,x,y = Reals('L r b w u q D z x y')
def p(t): return L*L-6*t*(L-t)
def f(t): return t*(L-t)*(L-2*t)
prove('primitive and zero mean',[],And(f(0)==0,f(L)==0,
      f(r+b)-f(r)==b*p(r)+3*b*b*(2*r-L)+2*b*b*b))
prove('source and regular curvature',[],And(p(r)==p(L-r),
      2*p(0)-p(b)-p(L-b)==12*b*(L-b),
      p(r+b)+p(r-b)-2*p(r)==12*b*b))
prove('weighted image sign',[w>=0],And(w*(p(0)-p(r)-6*L*r)==-6*w*r*r,-6*w*r*r<=0))
prove('decay root',[u>0,D>0,D*D==u*(u+4),q*(2+u+D)==2],
      And(0<q,q<1,(2+u)*q==1+q*q,q*D==1-q*q))
# z=q^(L-1), x=q^r, y=q^(L-r).
prove('massive 1D neighbor recurrence and seam',[(2+u)*q==1+q*q,q*D==1-q*q,q>0],
      And((2+u)*q*(x+y)==(1+q*q)*(x+y),
          (2+u)*(1+q*z)-2*(q+z)==D*(1-q*z)))
prove('tube minus circle nonzero-mode work',[0<x,x<1,0<y,y<1],
      And((1-x)*(1-x*y)-(1+x*y-x-y)==y*(1-x)**2,y*(1-x)**2>0,1-x*y>0))
# Rationalized moving target <= rest deficit / sqrt(2).
t,e,T,E=Reals('t e T E')
prove('single energy lower bound',[t>0,t<=2,T>0,T*T==t*t+4,x*x==2,x>0],T>=x*t)
prove('target rationalization',[T*T==t*t+4,E*E==e*e+4],(T-E)*(T+E)==(t-e)*(t+e))
prove('kinematic upper bound',[t>e,e>0,T+E>=x*(t+e),x>0,
      (T-E)*(T+E)==(t-e)*(t+e)],And(T>E,x*(T-E)<=t-e))
base=Path('anchors.txt')
source=Path('../../LAW-0195/pole/big.txt')
if source.exists(): assert source.read_bytes()==base.read_bytes()
def records(path): return [list(map(int,row.split())) for row in Path(path).read_text().splitlines()]
rows=records(base)
assert [row[:2] for row in rows]==[[l,p] for l in [384,512] for p in [0,2]]
shifts=records('shifts.txt')
g,h,d0,d2=Reals('g h d0 d2')
for i,lr in enumerate([384,512]):
    start,moving=rows[2*i:2*i+2]
    values=[v for l,j,v in shifts if l==lr]
    assert len(values)==lr//2+1
    low,high=min(values)-1,max(values)+1
    for model,lower,upper,cut in [
        ('full',low,high,[1039,1030][i]),
        ('shape',low-values[0]-1,0,[1022,1017][i])]:
        premises=[g>=10*(start[2]-start[5]),g<=10*(start[3]-start[4]),
            h>=10*(moving[2]-moving[5]),d0>=lower,d0<=upper,d2>=lower,d2<=upper]
        prove(f'{lr} {model} score > {cut}/1000',premises,
            And(g+d0>0,h+d2>0,g+d0<10**9,2*(1000*(h+d2))**2>(cut*(g+d0))**2))
    # Exploratory rival. A neutral constant changes no work differences.
    # Positive C raises the neutral energy and reduces both gaps.
    C,rest,motion=Reals('C rest motion')
    critical=[64000,38000][i]
    premises=[rest>0,motion>0,rest<=10*(start[3]-start[4])-C,
              motion>=10*(moving[2]-moving[5])+low-values[0]-1-C,C<=critical]
    prove(f'{lr} common penalty <= {critical} ticks fails 1 percent',premises,
          2*(100*motion)**2>(101*rest)**2)
