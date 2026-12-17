import numpy as np
from scipy.special import exp1
from scipy.optimize import brentq
from math import log,exp,pi,sqrt
from z3 import Reals, SolverFor, sat,unsat
x,y,u,v,z,n,a,b,r=Reals("x y u v z n a b r")
def test(label,assumptions,expect=unsat):
    s=SolverFor("QF_NRA")
    s.add(*assumptions)
    assert s.check()==expect
    print(label,expect)
test('unit Hessian',[r*r-4*r+1==0,2*r!=(1-r)**2])
test('double Hessian',[r*r-10*r+1==0,8*r!=(1-r)**2])
test('full-cycle sign',[x>=-1,x<=1,2-x<1])
test('magnetic corner',[x>0,y>0,3*x>4*y,1-3*x/(2*y)>=-1])
test('isotropic determinant fails',[n>0,x==8*n,y==2*n,3*x<=4*y])
test('feasible matched',[n==16,x==n,y==n,3*x<4*y],sat)
test('contact guard',[x>0,y>0,x<=1,y<=1,x+y-2*x*y<0])
test('joint Gauss',[x==a+b,y==x+u+v,y!=(a+u)+(b+v)])
test('branch work',[x>0, n>0,n*x==2,a*n==1,2*a!=x])
test('port norm',[z>=-1,z<=1,x*2==1+z,y*2==1-z,x+y!=1])
test('impulse mixture',[n>0,a>0,n*x==a*a,x<=0])
test('fixed SNR',[n>1,n*x==1,x>=1])
test('scaled charge',[n==64,z==8,z*z==n],sat)
test('sheet rival',[r==1/64,1-6/8-8*r>0],sat)
test('no universal count',[n>0,4*3*n<=99, n>=12*3*.99])
print('heat Jensen %.8f %.8f'%(exp1(-log(.99)),exp(-brentq(lambda s: exp1(s)-1,.001,1))))
for Q,r0 in [(1,2-sqrt(3)),(2,5-2*sqrt(6))]:
    assert abs(2*r0*Q**2/(1-r0)**2-1)<1e-12
    print('Q',Q,'pi action %.9f'%log(1+2*r0*(1-(-1)**Q)/(1-r0)**2))
# Blind clock re-use. A new shutter at the end monitors port 0. It is costly even for n=0.
import subprocess,sys,tempfile,shutil,json
rng=np.random.default_rng(178390)
for N in [1,2,4,16,64]:
    eta=(1+exp(-2.1244201311/N))/2
    cases=[]
    for delay in range(9):
        for _ in range(48):
            k=rng.binomial(65536,16.**(-delay))
            cases.append([delay,k,int(rng.binomial(k,eta))])
    rng.shuffle(cases)
    with tempfile.TemporaryDirectory() as d:
        shutil.copy('duration.py',d)
        txt=''.join(json.dumps([click,65536])+'\n' for _,_,click in cases)
        out=list(map(int,subprocess.check_output([sys.executable,'-I','duration.py'],input=txt,text=True,cwd=d).splitlines()))
    mat=np.zeros((9,9),int)
    assert len(out)==len(cases)
    with open('shutter%d.tsv'%N,'w') as f:
        print('delay kept observed estimate',file=f)
        for (delay,k,click),val in zip(cases,out):
            mat[delay,val]+=1
            print(delay,k,click,val,file=f)
    print('N',N,'eta %.9f'%eta,'correct',np.trace(mat),'of',len(out))
    print(mat)
