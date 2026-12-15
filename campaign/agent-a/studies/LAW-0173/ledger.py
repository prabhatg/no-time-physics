from flint import arb,ctx
ctx.prec=190
p=arb.pi()
j=4*p
k=96*p*p
hard=(32*p*p).sqrt()
arrival=hard*p.sqrt()/2
print("J and weight required")
for name,v in [('heat',j),('sharp',hard),('arrival',arrival)]:
    print(name,v.str(16), (k/v).str(16))
print("name W, signed count, induced M²ℓ² heat/sharp/arrival, area entropy ℓ² heat")
weights={}
def score(name,s,w,v,conformal=False):
    # Real scalar, Weyl, vector. Scalar minimal unless indicated.
    t=s*(not conformal)+w-4*v
    weights[name]=t
    print(name,t,s-2*w+2*v,*[(t*i/k).str(13) for i in (j,hard,arrival,2*p*j)])
def susy(name,C,V,conf=False):score(name,2*C,C+V,V,conf)
score('real',1,0,0)
score('SM',4,45,12)
score('SMc',4,45,12,True)
score('SMN',4,48,12)
score('SMNc',4,48,12,True)
susy('MSSM',49,12)
susy('MSSMc',49,12,True)
susy('visible',52,13)
susy('hidden',112,133)
susy('hiddenHiggsed',7,28)
susy('charged+seven',52+7,13+28)
susy('chargedUV',52+112,13+133)
susy('plusST',52+112+3,13+133)
susy('plusSTand21',52+112+3+21,13+133)
susy('plusSTand21c',52+112+3+21,13+133,True)
for w in [1,4,49,52,53,54,75,76,111,126]:
    print("W",w,"sharp cap",(w*hard/k).str(12),"heat required cutoff multiple",(k/(w*j)).sqrt().str(12),"overcount",(k/(w*j))**2)
for w in (1,4):
    print("required common xi for W0",w,((w-24*p)/24).str(13))
print("SM predicted G/Gtarget",24*p,"entropy per molecule if assigned locally",5/(6*arb(3).sqrt()))
print("SM vacuum excess", arb(62)/4*arb('2.435e27')**4/arb('2.5e-11'))
# E1(x)=-Ei(-x). Threshold fixed by root bracket using Arb sign tests.
def F(x):return (-x).exp()+x*(-x).ei()
def root(t):
    lo,hi=arb(0),arb(16)
    for _ in range(100):
        m=(lo+hi)/2
        if F(m)>t:lo=m
        else:
            assert F(m)<t
            hi=m
    assert F(lo)>t>F(hi)
    return (lo.union(hi)*j).sqrt()
for title,w0,dw in [('splitMSSM',1,110),('24neutral',54,72)]:
    t=(24*p-w0)/dw
    m=root(t)
    print(title,"fraction",t.str(12),"mass times l",m.str(12))
    x=m*m/j
    # g flat volume moment fraction 2 E3(x)
    print(title,"vacuum shift in l units", (arb(62 if title=="splitMSSM" else 0)/4*(1-((-x).exp()-x*F(x)))).str(12))
print("finite alternative", (6*(3*arb(3).log()-4*arb(2).log())/k).str(16), (k/(6*(3*arb(3).log()-4*arb(2).log()))).sqrt().str(15))
print("profile mixing for W=111", (24*p/111).str(14))
assert hard*53<k and hard*54>k and 52*hard<k*99/100
