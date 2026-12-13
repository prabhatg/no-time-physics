"""Energy-only clock comparison and a balanced but unobserved loss at the latch."""
from apparatus import Body,specimen
from observer import Q,I
from experiment import table,compressed
from math import sqrt
a,e,k,delta=map(Q,('.025','.017','.023','.02'))
def binof(x):
    n=int(x*100000)
    return I(Q(5*n-1,500000),Q(5*n+6,500000))
def predict(x,y,tag):
    r=e*(a+e)*x/(a*y*(x+y))
    V=2*e/(r-e/y)
    D=r.sqrt()
    M=V*D
    E=V*(1+r)/2
    beat=(1+r)/2*(2*M+delta)/((E*E+2*M*delta+delta*delta).sqrt()+E)
    J=(1+k/e)*r-k/y
    return dict(r=r,D=D,beat=beat,F=tag*J,mem=4*tag*J/(1+J)-4*k/((1+r)*(1+J)))
def instance(data,j,loss):
    b=Body(data)
    L=Q(0)
    for _ in range(j):L,_=b.bounce(L,a)
    T,x=b.bounce(L,a)
    U,y=b.bounce(T,e)
    stamp=b.t
    E0,p0=b.en,b.p
    V=E0-p0
    b.en-=loss;b.p-=loss
    assert b.en+y+loss==E0+y and b.p-y+loss==p0-y
    ret=b.hit(U)
    A=float(U-T)
    lab=float(b.t-stamp)
    r=float((ret-U)/(U-T))
    E,P,d=float(b.en),float(b.p),float(b.d)
    m=sqrt(E**2-P**2)
    assert m>d
    proper=lab*sqrt(1-(P/E)**2)
    hb=1.e-6
    beat=(sqrt(P*P+(m+float(delta))**2)-E)*lab/hb/(A*float(delta)/hb)
    # Absorption followed by a comoving daughter. Obtain photons by differences.
    et,pt=E+float(k),P+float(k)
    frac=d/sqrt(et**2-pt**2)
    Ed,Pd=et*frac,pt*frac
    F=.5*((et-Ed)+(pt-Pd))
    B=.5*((et-Ed)-(pt-Pd))
    mem=Pd*Pd/Ed+F+B-P*P/E-float(k)
    values=dict(r=r,D=proper/A,beat=beat,F=F,mem=mem)
    cont=predict(I(x),I(y),I(B))
    digital=predict(binof(x),binof(y),binof(B))
    test=dict(x=float(x),y=float(y),B=B,V=float(V),loss=float(loss),**values)
    for key,value in values.items():
        l,h=digital[key].endpoints()
        test[key+'Lo']=l;test[key+'Hi']=h
        test[key+'Pred']=sum(cont[key].endpoints())/2
        if not loss:assert l<=value<=h and abs(test[key+'Pred']-value)<1e-9
    assert abs(r-test['rPred']+float(2*loss/V))<1e-12
    return test
def run():
    result=[]
    for i,pair in enumerate(specimen(1184052)):
        if i>=64:break
        for s,data in enumerate(pair):
            for loss in [Q(0),Q('.003')]:
                v=instance(data,i%5,loss)
                if loss:assert all(v[key]==result[-1][key] for key in ('x','y'))
                result.append(dict(case=i,side=s,**v))
    compressed('two',result)
    table('twoExamples',result[:4])
    for bad in [False,True]:
        rs=[v for v in result if bool(v['loss'])==bad]
        print('hidden photon',bad,len(rs))
        for key in ['r','D','beat','F','mem']:
            count=sum(not (v[key+'Lo']<=v[key]<=v[key+'Hi']) for v in rs)
            print(key,'outside',count,'max center residual',max(abs(v[key]-v[key+'Pred']) for v in rs),'max width',max(v[key+'Hi']-v[key+'Lo'] for v in rs))
if __name__=='__main__':run()
