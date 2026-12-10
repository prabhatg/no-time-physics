"""Forward sum over attempts. Multiplicities count words, not probabilities."""
from collections import Counter
import csv,json
from pathlib import Path
from motor import contact,energy,CASES
def sweep(name,rule):
    p,qa,qb=rule
    layer=Counter({(0,0,0,0):1})
    stats=Counter()
    with open('classes/'+name+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('leftA leftB refusedA refusedB teethA teethB heat energy multiplicity'.split())
        for depth in range(43):
            nxt=Counter()
            for (s,t,a,b),m in sorted(layer.items()):
                e=energy(p,a%4,b%6)
                heat=s*qa+t*qb-e
                assert heat>=0 and s+t==depth
                w.writerow([17-s,25-t,s-a,t-b,a,b,heat,e,m])
                stats['classes']+=1
                stats['words']+=m
                stats['with_refusal']+=m*int(a<s or b<t)
                stats['max_gap_twelfths']=max(stats['max_gap_twelfths'],abs(3*a-2*b))
                stats['outside_quarter']+=m*(abs(3*a-2*b)>3)
                stats['both_exhausted']+=m*(depth==42)
                if a%4==b%6==0:
                    stats['returns']+=m
                    stats['unequal']+=m*(3*a!=2*b)
                    if min(a,b)>0:
                        stats['positive_returns']+=m
                        stats['positive_unequal']+=m*(3*a!=2*b)
                for k,available in enumerate((s<17,t<25)):
                    if available:
                        phase,ok,waste=contact(rule,a%4,b%6,k)
                        new=(s+(k==0),t+(k==1),a+(ok and k==0),b+(ok and k==1))
                        assert waste>=0 and heat+waste+energy(p,*phase)==new[0]*qa+new[1]*qb
                        assert (new[2]%4,new[3]%6)==phase
                        nxt[new]+=m
            layer=nxt
        assert not layer
    print(name,dict(stats))
    return dict(stats)
if __name__=='__main__':
    Path('classes').mkdir(exist_ok=True)
    result={n:sweep(n,r) for n,r in CASES.items()}
    open('totals.json','w').write(json.dumps(result,indent=2,sort_keys=True)+'\n')
