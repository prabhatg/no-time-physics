"""Counterfactual checks with a sharper, monotone interval map."""
from observer import *
from apparatus import specimen,Body,calorimeter,terminal
from experiment import table
import random
spread=I(Q(50,51),Q(51,50))
def tight(a,clean,eta):
    h,w=(I(min(v),max(v)) for v in zip(*a.poly))
    C=(1+a.j-(a.n if clean else 0))*E
    assert C>=0 and Q('1.002')*eta.h*w.h<2
    def f(H,W,d,g):
        z=I((H+2*C*W)*(H+2*(C+K)*W)/H).sqrt()
        return (H/W+2*(C+K)-d*g*z)/2
    u=I(f(h.l,w.h,Q('1.002'),eta.h).l,f(h.h,w.l,1,eta.l).h)
    old=a.predict(clean,eta)['F']
    return u.meet(old.l,old.h)

def run(i,data,noise,policy):
    eta=spread if policy=='robust' else I(1)
    arms=[Arm(),Arm()]
    bodies=[Body(d) for d in data]
    t=Q(0);steps=[];sign=0
    for j in range(12):
        if policy in ('full','early'):s=j%2
        elif min(a.j for a in arms)<2:s=int(arms[1].j<arms[0].j)
        else:s=int(width[1]>width[0])
        t,y=bodies[s].bounce(t,E)
        code=None if i%3==0 and j==0 else (calorimeter(y)*100000+noise[j])//1
        arms[s].add(code)
        steps.append(('R' if s==0 else 'L')+str(code))
        intervals=[[tight(a,c,eta) for c in (False,True)] for a in arms]
        width=[sum(x.width() for x in arr) for arr in intervals]
        p,q=[x-y for x,y in zip(*intervals)]
        sign=1 if min(p.l,q.l)>guard else -1 if max(p.h,q.h)<-guard else 0
        if sign and policy!='full':break
    values=[]
    for clean in (False,True):
        bds=[]
        for a,d in zip(arms,data):
            f=[]
            for bias in (1.,50/51,1.02):
                body=Body(d);start=Q(0)
                for _ in range(0 if clean else a.n):start,_=body.bounce(start,E)
                f.append(terminal(body,start,bias)['F'])
            bds.append(f)
        x,y=bds
        values.append([x[0]-y[0],x[2]-y[1],x[1]-y[2]])
    for obs,box0 in zip(values,[p,q]):
        for test in obs[:3 if policy=='robust' else 1]:
            assert float(box0.l)-1e-12<=test<=float(box0.h)+1e-12
            assert not sign or sign*test>float(guard)-1e-12
    flip=int(bool(sign) and any(sign*x<0 for arr in values for x in arr))
    return dict(case=i,policy=policy,sign=sign,n=j+1,spent=.09+.05*(j+1),lo=float(p.l),hi=float(p.h),
                lo0=float(q.l),hi0=float(q.h),P=values[0][0],P0=values[1][0],Pmin=values[0][1],Pmax=values[0][2],
                P0min=values[1][1],P0max=values[1][2],flip=flip,record=' '.join(steps))
if __name__=='__main__':
    rng=random.Random(1182050)
    out=[]
    for i,d in enumerate(specimen()):
        noise=[Q(rng.randint(-200,200),1000) for _ in range(12)]
        for pol in ('full','early','adaptive','robust'):out.append(run(i,d,noise,pol))
    table('refined',out)
    for pol in ('full','early','adaptive','robust'):
        data=[r for r in out if r['policy']==pol]
        print(pol,'certified',sum(bool(r['sign']) for r in data),'queries',sum(r['n'] for r in data)/128,
              'close',sum(bool(r['sign']) for r in data[96:]),'rival reversals',sum(r['flip'] for r in data))
