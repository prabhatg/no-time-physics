from collections import deque
from motor import contact,CASES
import csv
def graph(rule):
    states={(0,0):0}
    queue=deque(states)
    conflict=False
    dead=0
    while queue:
        src=queue.popleft()
        advances=0
        for k,inc in enumerate([3,-2]):
            dst,ok,_=contact(rule,*src,k)
            if not ok: continue
            advances+=1
            d=states[src]+inc
            if dst not in states:
                states[dst]=d
                queue.append(dst)
            elif states[dst]!=d:
                conflict=True
        dead+=not advances
    return states,dead,conflict

def shortest(rule,positive):
    # Search unwrapped tooth counts. A word is needed only for the first witness.
    q=deque([(0,0,'')])
    seen={(0,0)}
    while q:
        a,b,path=q.popleft()
        if a%4==b%6==0 and 3*a!=2*b and (not positive or min(a,b)>0):
            return path
        if len(path)>=64: continue
        for k in (0,1):
            dst=(a+(k==0),b+(k==1))
            if dst in seen:continue
            if contact(rule,a%4,b%6,k)[1]:
                seen.add(dst)
                q.append((*dst,path+'AB'[k]))
    raise AssertionError('no witness within search limit')

if __name__=='__main__':
    with open('grid.csv','w') as f,open('potentials.csv','w') as g:
        w=csv.writer(f,lineterminator='\n')
        z=csv.writer(g,lineterminator='\n')
        w.writerow('period QA QB states dead bounded max_gap_twelfths shortest positive'.split())
        z.writerow('QA QB i j potential'.split())
        misses=[]
        protected=0
        for rule in [(12,a,b) for a in range(9,29) for b in range(4,22)]+[CASES['alias'],CASES['apart']]:
            pot,dead,conflict=graph(rule)
            p,a,b=rule
            if (not conflict)!=(p==12 and a<=14 and b<=15):
                misses.append((p,a,b))
            if conflict:
                row=[*rule,len(pot),dead,0,'',shortest(rule,False),shortest(rule,True)]
            else:
                protected+=1
                row=[*rule,len(pot),dead,1,max(map(abs,pot.values())),'','']
                for pair,value in sorted(pot.items()):
                    z.writerow([a,b,*pair,value])
            w.writerow(row)
            if rule in CASES.values(): print(row)
        print('protected',protected,'prediction misses',len(misses),misses[:12])
