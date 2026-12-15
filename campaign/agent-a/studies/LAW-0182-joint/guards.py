from fractions import Fraction as F
from pathlib import Path
from z3 import *
import sys,numpy as np
n=[0,0]
def check(label,form,result=unsat):
    t=Solver()
    t.add(*form)
    status=t.check()
    assert status==result,(label,status)
    if status==sat:
        model=t.model()
        assert all(is_true(model.eval(c,model_completion=True)) for c in form)
    print(label,status)
    n[int(status==sat)]+=1
def q(f):
    a=F(str(f))
    return Q(a.numerator,a.denominator)
a,b,c,d,x,y,w,z=Reals('a b c d x y w z')
check('low projection decreases',[x>=1,x<=y,3*y<=5,(3*x-5)**2<(3*y-5)**2])
check('Chebyshev increasing',[x>=1,x<=y,16*x**5-20*x**3+5*x>16*y**5-20*y**3+5*y])
check('uniform change of clock rates',[a>0,b>0,c>0,a/(a+b)!=a*c/(a*c+b*c)])
check('orientation shear',[a==1,b==1,4*c*c==1,a*b>c*c,a+b+2*c!=a+b-2*c],sat)
check('rank one spectral positivity',[w>=0,w*(a*a*x*x+2*a*b*x*y+b*b*y*y)<0])
check('stride convexity',[a>=0,b>=0,(a+b)*(a*x*x+b*y*y)<(a*x+b*y)**2])
check('endpoint identity',[c*c+d*d==1,d*(b-(c*b-d*a))!=(1-c)*(a+c*a+d*b)])
check('odd observable null',[x==-x,x!=0])
check('odd dressing can move',[x==-y,x!=0],sat)
check('wall shift',[a+c-b-c!=a-b])
check('curvature ambiguity',[a>0,b>0,c==0,a+b*c==a,a+b!=a],sat)
check('erased port sum',[x>=-1,x<=1,(1+x)/4+(1-x)/4!=Q(1,2)])
check('thermal twist parity',[(a+b*x+c*x*x)+(a-b*x+c*x*x)-2*a!=2*c*x*x])
check('color response',[z>0,a>0,a<1,z==1+a*a*z,(z-1)/z!=a*a])
check('negative Grassmann channel',[b>1,2*b*w== -1,w>=0])
root=Path(sys.argv[1])
M=np.loadtxt(root/'moments')
R=np.vstack([np.loadtxt(root/(t+'.fields')) for t in ['2601','2611']])
W=np.exp(R[:,2]-max(R[:,2])); W/=sum(W)
def err(X,n):
    a=X*W[:,None]
    u=(a.sum(0)-a.reshape(-1,n,X.shape[1]).sum(1))/(1-W.reshape(-1,n,1).sum(1))
    return np.sqrt(len(u)-1)*u.std(0)
p=np.array([[1,0,0],[0,1,0],[0,0,1],[-.82,1,0],[.82**2,-1.64,1]])
for L in Path('matrix.log').read_text().split('shell ')[1:]:
    rows=L.splitlines()
    j=int(rows[0][0])
    data=(M[:,21*j:21*(j+1)].reshape(-1,7,3)@p.T).reshape(-1,35)
    avg=W@data;sd=np.minimum(err(data,16),err(data,32))
    poles=[row.split()[4:] for row in rows[2:]]
    terms=[];w0=F(0);threshold=F(poles[0][0])
    for E,a0,b0,w1 in poles:
        u=F(format(np.exp(-float(E)),'.14g'))
        h,k,v=map(F,[a0,b0,w1])
        assert 0<u<1 and v>0 and F(E)>=threshold
        if F(E)==threshold:w0+=v*h*h
        s=k-F(41,50)*h
        terms.append([v*(u**t+u**(12-t))/(1+u**12)*r for t in range(7) for r in [h*h,h*k,k*k,h*s,s*s]])
    pred=list(map(sum,zip(*terms)))
    # rationalized transfer factors and conservative lower fraction .09999 after printing
    tests=[q(w0)>=q('.09999')*q(pred[0])]
    for k,num in enumerate(pred):
        tests += [q(num)>=q(avg[k])-3*q(sd[k]),q(num)<=q(avg[k])+3*q(sd[k])]
    check('matrix '+rows[0][:12].strip(),[Not(And(tests))])
for name,A in [('L',R[:,23:29]),('R',R[:,41:47]),('average',(R[:,23:29]+R[:,41:47])/2)]:
    P=A[:,3]/2-10*A[:,4]/3+59*A[:,5]/18
    for k in [16,32]:
        lo=(W@A)[0]-3*err(A,k)[0]
        hi=W@P+3*err(P[:,None],k)[0]
        # conservative cosh(.55) <1.156, cosh(2.75)<7.854
        check('axial bin '+name+str(k),[x>=q('.001'),x*q(lo)*(Q(5,3)-q('1.156'))**2<=q(hi)*q('7.854')])
for h,ceiling in [('0.55','1.156'),('2.75','7.854')]:
    v=F(h)
    total=term=F(1)
    for i in range(1,11):
        term*=v*v/((2*i)*(2*i-1))
        total+=term
    rho=v*v/21/22
    assert total+term*rho/(1-rho)<F(ceiling)
print('UNSAT SAT',*n)
