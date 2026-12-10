"""Local contact table. No tooth totals, remote records, scheduler or path coordinates."""
def energy(period,i,j):
    if period==0:
        return 0
    label=(3*i-2*j)%period
    return min(label,period-label)**2

def contact(rule,i,j,side):
    period,qa,qb=rule
    offered=(qa,qb)[side]
    after=((i+1)%4,j) if side==0 else (i,(j+1)%6)
    cost=energy(period,*after)-energy(period,i,j)
    if cost>offered:
        return (i,j),False,offered
    return after,True,offered-cost

CASES={'nominal':(12,14,11),'hotA':(12,15,11),'hotB':(12,14,16),
       'alias':(6,14,11),'apart':(0,14,11)}
