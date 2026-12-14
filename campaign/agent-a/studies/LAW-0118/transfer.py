"""Cross-sector transfer using independent clock contacts and a Cartesian stress sum."""
from apparatus import specimen,Body
from math import sqrt,asinh,cosh,sinh,log
from fractions import Fraction as Q
from experiment import table
def test(data,j,e,k,eta):
    target=Body(data)
    t=Q(0)
    for _ in range(j):t,_=target.bounce(t,Q(1,40))
    arm=t
    t,y=target.bounce(arm,e)
    A=float(t-arm)
    tick0=target.t
    ret=target.hit(t)
    C=float(ret-t)
    lab=float(target.t-tick0)
    E,p,M,d,k,e,y=map(float,[target.en,target.p,target.M,target.d,k,e,y])
    D=lab*M/E
    # Alternative rapidity boost, no construction from F/B or the predicted memory.
    total=sqrt((E+k)**2-(p+k)**2)
    h=asinh((p+k)/total)
    w=log(eta)
    Ed=d*cosh(h+w);Pd=d*sinh(h+w)
    # The null ray energies follow from the two Cartesian conservation components.
    F=((E+k-Ed)+(p+k-Pd))/2
    B=((E+k-Ed)-(p+k-Pd))/2
    assert min(F,B)>0
    memory=F+B+Pd*Pd/Ed-p*p/E-k
    # Predictions use only the hub clock intervals, pilot energy, trigger energy and tag.
    r=C/A
    J=(1+k/e)*r-k/y
    V=2*e/(r-e/y)
    Fhat=B*J
    Phat=(V-2*B)*(J-1)/2
    Lhat=4*B*J/(1+J)-4*k/((1+r)*(1+J))
    # Non-affine time label q(t)=log(1+t), with physical lapse exp(q).
    def relabel(x):return log(1+float(x))
    from math import exp
    u,v,z=[relabel(x) for x in (arm,t,ret)]
    naive=(z-v)/(v-u)
    corrected=(exp(z)-exp(v))/(exp(v)-exp(u))
    # Phase offset in radians divided by the ideal rest phase for the first hub interval.
    # Equal lab momentum branches. Stable rationalization for small one-sided splittings.
    def beat(dM):
        deltaEnergy=dM*(2*M+dM)/(sqrt(p*p+(M+dM)**2)+E)
        hbar=1.e-6
        return (lab*deltaEnergy/hbar)/(A*dM/hbar)
    return dict(A=A,C=C,proper=D,r=r,y=y,B=B,J=J,F=F,Fhat=Fhat,p=Pd,phat=Phat,
            memory=memory,memoryHat=Lhat,clockError=D/A-sqrt(r),smallGap=beat(1e-6)-sqrt(r),
            largeGap=beat(.02)-sqrt(r),naive=naive,corrected=corrected,
            conservation=max(abs(Ed+F+B-E-k),abs(Pd+F-B-p-k)))
def run():
    out=[]
    for i,pair in enumerate(specimen(1183051)):
        if i==64:break
        for side,data in enumerate(pair):
            for e,k in [(25,10),(17,23),(40,5)]:
                for eta in (1.,1.02,50/51):
                    row=test(data,i%7,Q(e,1000),Q(k,1000),eta)
                    out.append(dict(case=i,side=side,j=i%7,e=e/1000,k=k/1000,eta=eta,**row))
    import json,gzip
    open('transfer.json.gz','wb').write(gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0))
    sample=[]
    for group in [True,False]:
        rs=[r for r in out if (r['eta']==1)==group]
        print('symmetric',group,len(rs))
        for a,b in [('F','Fhat'),('p','phat'),('memory','memoryHat'),('r','corrected'),('r','naive')]:
            err=[abs(r[a]-r[b]) for r in rs]
            print(a,b,'max',max(err),'above 1e-4',sum(v>1e-4 for v in err))
            if group and b!='naive':assert max(err)<1e-9
            if not group and a=='F':assert sum(v>1e-4 for v in err)>.90*len(err)
        for k in ('clockError','conservation','smallGap','largeGap'):
            print(k,min(r[k] for r in rs),max(r[k] for r in rs))
        assert max(abs(r['clockError'])+r['conservation'] for r in rs)<1e-9
        assert min(r['largeGap'] for r in rs)>0
        sample.extend(rs[:6])
    table('examples',sample)
if __name__=='__main__':run()
