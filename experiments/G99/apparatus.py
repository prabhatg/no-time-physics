from fractions import Fraction as F
MARKERS={"P":(16,8),"Q":(20,8),"R":(20,12),"S":(24,8),"Z":(16,0)}
PAIRS=("PQ","PR","PZ","QS","RZ")
def station(name):
    return (F(0),F(1),F(1,6)) if name=="A" else (F(3,5),F(5,4),F(1,4))
def completed_ticks(name,t):
    beta,gamma,rest_arm=station(name)
    separation=rest_arm/gamma
    hits=0; base=F(0)
    while True:
        upper=base+separation/(1-beta)
        returned=upper+separation/(1+beta)
        if returned>t:return hits,base==t
        hits+=1;base=returned
def raw(name,t,x):
    beta,_,_=station(name)
    # The positive/negative-slope null ray through the marker intersects base x=beta*T.
    hits=[(F(t)-F(x))/(1-beta),(F(t)+F(x))/(1+beta)]
    ticks=[completed_ticks(name,h) for h in hits]
    assert all(aligned for _,aligned in ticks)
    return tuple(n for n,_ in ticks)
