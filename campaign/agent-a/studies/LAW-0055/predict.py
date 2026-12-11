"""Port forecasts from the character of an ordered contact word."""
import csv,itertools,math

def words(d):
    return sorted(set(map(''.join,itertools.permutations('X'*d+'Z'*d))))

def phase(w):
    d=len(w)//2
    return sum(w[:k].count('X') for k,c in enumerate(w) if c=='Z')%d/d

def cases():
    for a,b in itertools.product(words(2),words(3)):
        for v in (1,.6,0):
            yield 'private',1,1,v,a,b
    controls=list(itertools.product(['XXZZ','XZXZ'],['XXXZZZ','XZXXZZ']))+[('ZXXZ','ZXXZXZ')]
    for m,n,c,v,(a,b) in itertools.product(['joint','reverse','diagonal','independent'],[1,3,7],[1,-1,0],[1,.6,0],controls):
        yield m,n,c,v,a,b

def ports(m,n,c,v,a,b,x,y):
    g=1 if m=='private' else n/(n+1)
    g2=g*g if m=='independent' else g
    u,t=math.tau*phase(a)-x*math.pi/2,math.tau*phase(b)-y*math.pi/2
    A,B,J=.9*g,.8*g,.72*g2
    if m=='private':
        l,r=math.cos(u),v*math.cos(t)
        z=l*r
    else:
        l=r=0
        z=c*v*{'joint':1,'reverse':-1}.get(m,0)*math.cos(u-t)
    result=[J*(1+i*l+j*r+i*j*z)/4 for i,j in itertools.product([1,-1],repeat=2)]
    return result+[(A-J)*(1+i*l)/2 for i in [1,-1]]+[(B-J)*(1+j*r)/2 for j in [1,-1]]+[1-A-B+J]

def emit():
    with open('forecast.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('id mode N c v A B axisA axisB phaseA phaseB pp pm mp mm pL mL Lp Lm LL'.split())
        for k,args in enumerate(cases()):
            for x,y in itertools.product(range(2),repeat=2):
                w.writerow([k,*args,x,y,phase(args[-2]),phase(args[-1]),*[round(p,14) for p in ports(*args,x,y)]])
if __name__=='__main__':
    emit()
