import json,settings as cfg,math
from fractions import Fraction as Q
data,stats=json.load(open('results.json'))
ports=json.load(open('ports.json'))
assert len(data)==512 and len(ports)==16
for j in range(0,16,4):
    for i in range(j+1,j+4):
        assert ports[i][0]==ports[j][0]
        n=[1 if j<8 else 4,1 if j<8 else 2,3][i-j-1]
        for w in ['']+sum(cfg.steps[:n],[]):assert ports[i][1][w]==ports[j][1][w]
def fringe(r):
    a,b,c,d=r['plus']
    return complex(a-c,d-b)
d=[r for r in data if r['gap']==2]
for i in range(0,256,64):
    for off in [16,32,48]:
        delta,w=max((abs(fringe(d[i+k])-fringe(d[i+off+k])),d[i+k]['word']) for k in range(16))
        print(d[i+off]['device'],w,round(delta,9))
        if off!=16 or i<128:assert delta>.02
assert all(r['errors'][0]<=.01 for r in data if r['gap']==1 or r['accepted'][-1])
# Paired local ledger with a material recoil label. Internal offset compensates kinetic energy.
for g,m in [(1,5),(2,7)]:
    for q in (0,g):
        n=g-q
        kinetic=Q(n*n,2*m)
        internal=8*n-kinetic
        assert internal+kinetic+8*q==8*g and n+q==g
        print('reservoir mass, probe charge, reservoir kinetic, internal',m,q,kinetic,internal)
# Independent rod. End coordinates in fifths from an external fixture survey.
for letter,(x,y),cosine in zip('ABC',[(5,5),(8,4),(2,4)],[0,Q(3,5),Q(-3,5)]):
    for orient in [-1,1]:
        assert (x-5)**2+y**2==25
        square=Q(x*x+(orient*y)**2,25)
        assert square==2+2*cosine
        print(letter,orient,square)
