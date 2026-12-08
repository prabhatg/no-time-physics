from itertools import product
from collections import Counter
import numpy as np
from ladder import EDGES, Ladder
from record import checks, plot, write

def shortest_paths():
    """Enumerate vertex-simple graph paths; group equal final strings."""
    out={x:[] for x in range(6)}
    def walk(visited,string):
        x=visited[-1]
        out[x].append((len(visited)-1,tuple(string)))
        for i,(u,v) in enumerate(EDGES):
            if x in (u,v):
                y=v if x==u else u
                if y not in visited:
                    s=list(string)
                    s[i]+=1 if x==u else -1
                    walk(visited+[y],s)
    walk([0],[0]*7)
    return out

def moments(model):
    psi=model.launch()
    a,b=[],[]
    for n in range(5):
        a.append(np.bincount(model.vertex,weights=abs(psi)**2,minlength=6))
        zero=np.all(model.flux==0,axis=1)
        b.append(np.bincount(model.vertex,weights=abs(psi)**2*zero,minlength=6))
        psi=model.H@psi
    return np.array(a),np.array(b)

paths=shortest_paths()
rows=[]
for k,j in product((0.,.8),(0.,.4)):
    S,Svac=moments(Ladder(3,k,j))
    Sf,_=moments(Ladder(5,k,j))
    for x in range(6):
        expected_d=min(d for d,string in paths[x])
        count=Counter(string for d,string in paths[x] if d==expected_d)
        answer=expected_d if j>0 or x==0 else -1
        signal=np.flatnonzero(S[:,x]>1e-12)
        first=signal[0] if len(signal) else -1
        analytic=j**(2*expected_d)*sum(c*c for c in count.values())
        upto=answer+1 if answer>=0 else len(S)
        rows.append(dict(K=k,J=j,vertex=x,graph_distance=expected_d,expected_first=answer,
                         observed_first=first,first_weight=S[first,x] if first>=0 else 0,
                         path_weight=analytic,cutoff_error=max(abs(S[:upto,x]-Sf[:upto,x])),
                         max_before=max(S[:answer,x],default=0.) if answer>=0 else max(S[:,x]),
                         zero_field_rival_max=max(Svac[:,x]),span_square=np.hypot(x%3,x//3),
                         span_stretched=np.hypot(2*(x%3),.5*(x//3)),
                         **{f"moment_{n}":S[n,x] for n in range(len(S))}))
write("observations.csv",rows)
d=max(abs(r["observed_first"]-r["expected_first"]) for r in rows)
z=max(r["max_before"] for r in rows)
w=min(r["first_weight"] for r in rows if r["expected_first"]>=0)
a=max(abs(r["path_weight"]-r["first_weight"]) for r in rows)
c=max(r["cutoff_error"] for r in rows)
rv=max(r["zero_field_rival_max"] for r in rows if r["vertex"]!=0)
stretch=max(abs(r["span_square"]-r["span_stretched"]) for r in rows)
checks([("all first moments",d,"==0",d==0),("below support",z,"<1e-12",z<1e-12),
        ("at first support",w,">1e-8",w>1e-8),("path count",a,"<1e-12",a<1e-12),
        ("cutoff",c,"<1e-12",c<1e-12),("vacuum rival",rv,"==0",rv==0),
        ("two embeddings differ",stretch,">0",stretch>0)])
last=rows[-6:]
plot([r["vertex"] for r in last],{"First transfer order":[r["observed_first"] for r in last],
     "Span in square layout":[r["span_square"] for r in last],
     "Span in stretched layout":[r["span_stretched"] for r in last]},
     "Matter port, counted from source 0","Moment order or externally assigned length")
