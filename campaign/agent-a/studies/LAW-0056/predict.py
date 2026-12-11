"""Backward reward moments with an absorbing boundary. No path histograms."""
import csv
from functools import lru_cache

@lru_cache(None)
def predict(kind,m,cap,pden):
    # delivered mass, unnormalised first and second moment, mean reactions on all issues
    states=[(x,h) for x in range(-m,m+1) for h in (-1,1)]
    old={(x,h):(float(abs(x)==m),0.,0.,0.) for x,h in states}
    for _ in range(cap):
        nxt=old.copy()
        for x,h in states:
            if abs(x)==m: continue
            t=u=v=0.
            fuel=1.
            for g in [-1,1]:
                if kind=='A':
                    p,first,square=.5,1,5
                else:
                    p=1/pden if g!=h else 1-1/pden
                    first=(8 if pden==2 else 24)*int(g!=h)
                    square=first*first
                a,b,c,d=old[x+g,g]
                t+=p*a
                u+=p*(b+first*a)
                v+=p*(c+2*first*b+square*a)
                fuel+=p*d
            nxt[x,h]=t,u,v,fuel
        old=nxt
    a,b,c,d=old[0,1]  # symmetry of the two initial headings at the centre
    return a,b/a,c/a-(b/a)**2,d

def table():
    for row in csv.DictReader(open('cases.csv')):
        L,S,k,ca,cb,p=map(int,list(row.values())[1:])
        pa,a,va,fa=predict('A',L,ca,2)
        pb,b,vb,fb=predict('B',L//2,cb,p)
        a*=k
        b*=k
        H=k*(va+vb)
        m=L//2
        yield dict(route=row['route'],idealA=k*L*L,idealB=k*(L*L if p==2 else 2*m*(m+2)),
                   linear=4*S*k,square=S*S*k,pa=pa**k,pb=pb**k,both=(pa*pb)**k,
                   A=a,B=b,fuelA=fa*k,fuelB=fb*k,varA=va*k,varB=vb*k,
                   C=H+(a-b)**2,H=H,D=(a-b)**2,common=(a-b-2)**2-4,split=(a-b-2)**2)
if __name__=='__main__':
    data=list(table())
    with open('forecast.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=data[0],lineterminator='\n')
        w.writeheader()
        w.writerows(data)
