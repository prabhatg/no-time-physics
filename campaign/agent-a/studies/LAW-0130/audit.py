"""Exact history enumeration and two independent order evaluators."""
from observer import forecast,first
from itertools import product
from fractions import Fraction as F
from collections import Counter
import csv
ports=['A','B']
bits=[0,1]
cases={}
def opposite(p):return 'B' if p=='A' else 'A'
def arrival(short,d,r=1,xa=0,xb=0,pump=0,delay=0):
    # independent segment network, rational durations in evaluator only
    def legs(p):
        lengths=[5,5] if p==short else [6,6]
        if (p==short)==(d==0):lengths.insert(0,1)
        return sum(F(t,r if p=='B' else 1) for t in lengths)
    a,b=legs('A'),legs('B')+pump
    A=a+xa;B=b+xb+delay
    gap=F(1+2*d)
    if short=='B':
        expected=12+d-F(11-d,r)+xa-xb-delay-pump
    else:expected=F(12+d,r)-(11-d)+xb+delay+pump-xa
    assert expected==(A-B if short=='B' else B-A)
    return a,b,A,B
def add(test,port,d,label,arr):
    cases.setdefault(test,[]).append((port,d,label,*arr))
for short,d in product(ports,bits):
    for name,w in [('vacuum',{}),('slow',dict(r=F(4,5))),('fast',dict(r=F(5,4))),('pump',dict(pump=2)),('B-lag',dict(delay=2)),('tie',dict(delay=1)),('long-lag',dict(delay=4)),('common',dict(xa=27,xb=27))]:
        add(name,short,d,'-',arrival(short,d,**w))
    for x in bits:
        for name,y in [('common-bit',x),('opposite',1-x),('even',x^d),('odd',1^x^d)]:
            add(name,short,d,str(x)+str(y),arrival(short,d,xa=2*x,xb=2*y))
    # Enumerate same paths in opposite orientation and both extremes of the guard
    for r,sgn in product([F(959,1000),F(104,100)],[1,-1]):
        add('guard',short,d,str(r)+'@'+str(sgn),arrival(short,d,r=r,delay=sgn*F(2,5)))
    for orientation in [0,1]:
        a,b,A,B=arrival(short,d)
        add('reverse',short if not orientation else opposite(short),d,str(orientation),(a,b,A,B) if not orientation else (b,a,B,A))
for row in csv.DictReader(open('collision.csv')):
    if row['test']!='reciprocal':continue
    port='A' if F(row['F_energy'])==1 else 'B'
    l=F(row['left_exit']);r=F(row['right_exit'])
    for lag in [0,2]:
        name='two-'+row['k']+('-hidden' if lag else '')
        add(name,port,int(row['dF']),'-',(l,r,l+lag,r))
for parity in ['even','odd']:
    hidden=[(int(code[0]),int(code[1]),d) for _,d,code,*_ in cases[parity]]
    for i,j in [(0,1),(1,2),(0,2)]:
        assert Counter((b[i],b[j]) for b in hidden)==Counter({p:2 for p in product(bits,repeat=2)})
def winner(a,b):return 'tie' if a==b else ('A' if a<b else 'B')
def decide(A,B):
    if A==B:return 'tie'
    # Latch after causal transduction. Sorting uses hidden evaluator only.
    t=None
    for _,p in sorted([(A,'A'),(B,'B')]):t=first(t,p)
    return t
launch=F(95,100);keep=report=F(98,100);survive=F(9,10)
with open('orders.csv','w') as out,open('scores.csv','w') as tab:
    wr=csv.writer(out,lineterminator='\n');tw=csv.writer(tab,lineterminator='\n')
    wr.writerow(['case','port','detour_bit','hidden','front_A','front_B','response_A','response_B','forecast','first_front','first_click','last_click','response_margin'])
    cats=['no_launch','zero','single','revoked','unreported','tie','win','error']
    tw.writerow(['case','n','front_correct','first_correct','ties','first_wrong','last_correct','always_A_correct','min_margin','single_agree','any_click_success',*cats])
    for name,rows in cases.items():
        n=len(rows);cs=Counter();ledger=Counter();gaps=[]
        for port,d,code,a,b,A,B in rows:
            pred=forecast(port);front=winner(a,b);res=decide(A,B);last=winner(-A,-B)
            assert res==winner(A,B)
            margin=(B-A if pred=='A' else A-B);gaps.append(margin)
            wr.writerow([name,port,d,code,a,b,A,B,pred,front,res,last,margin])
            for i,h in [('front',front==pred),('first',res==pred),('tie',res=='tie'),('wrong',res not in [pred,'tie']),('last',last==pred),('null',res=='A')]:
                cs[i]+=h
            for flags in product(bits,repeat=5):
                start,ca,cb,safe,sent=flags
                w=F(1,n)
                for prob,flag in zip([launch,survive,survive,keep,report],flags):
                    w*=prob if flag else 1-prob
                if not start:cat='no_launch'
                elif not (ca or cb):cat='zero'
                elif ca!=cb:
                    cat='single'
                    if safe and sent and ('A' if ca else 'B')==pred:cs['single_agree']+=w
                elif not safe:cat='revoked'
                elif not sent:cat='unreported'
                elif res=='tie':cat='tie'
                elif res==pred:cat='win'
                else:cat='error'
                ledger[cat]+=w
        assert sum(ledger.values())==1
        assert ledger['win']==F(cs['first'],n)*launch*survive**2*keep*report
        scores=[F(cs[t],n) for t in ['front','first','tie','wrong','last','null']]
        if name in ['vacuum','even','common-bit','guard','reverse','two-2']:assert scores[1]==1
        if name in ['slow','B-lag','pump','odd','opposite']:assert scores[1]==F(3,4)
        tw.writerow([name,n,*scores,min(gaps),cs['single_agree'],cs['single_agree']+ledger['win'],*[ledger[c] for c in cats]])
        print(name,n,'first',scores[1],'tie',scores[2],'min',min(gaps),'verified',float(ledger['win']))
print('histories',sum(map(len,cases.values()))*32)
