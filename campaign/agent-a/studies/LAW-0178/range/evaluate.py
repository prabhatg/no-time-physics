"""Independent coordinate benchmark and record preparation. No imports from reader."""
import json, random, subprocess, sys
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory


def specimen(a,b,c,s=0):
    A,B,C=2*a,2*b,2*c
    centers=[p for p in product(range(A),range(B),range(C))
             if len({x%2 for x in p})==2]
    ids={p:i for i,p in enumerate(centers)}
    adj=[[] for p in centers]
    for j,p in enumerate(centers):
        for axis in range(3):
            for sign in [-1,1]:
                q=list(p)
                q[axis]+=sign
                x,y,z=q
                k,z=divmod(z,C)
                x-=2*s*k
                y-=2*s*k
                h,y=divmod(y,B)
                x=(x-2*s*h)%A
                if (x,y,z) in ids:
                    adj[j].append(ids[x,y,z])
    return adj,centers,ids


def anonymous(adj,pairs,seed):
    rng=random.Random(seed)
    keys=list(range(len(adj)))
    rng.shuffle(keys)
    view=[None]*len(adj)
    for u,row in enumerate(adj):
        ns=[keys[t] for t in row]
        rng.shuffle(ns)
        view[keys[u]]=ns
    payload=[view,[(keys[u],keys[v]) for u,v in pairs]]
    with TemporaryDirectory() as tmp:
        Path(tmp,'reader.py').write_bytes(Path('reader.py').read_bytes())
        run=subprocess.run([sys.executable,'-I','-S','reader.py'],cwd=tmp,
                           input=json.dumps(payload),capture_output=True,text=True,
                           check=True,timeout=45)
    return json.loads(run.stdout)


def truth(p,q,s):
    x,y,z=[u-v for u,v in zip(p,q)]
    return min((x+12*i+2*s*(j+k))**2+(y+16*j+2*s*k)**2+(z+20*k)**2
               for i,j,k in product(range(-4,5),repeat=3))


def hops(graph,u):
    dist={u:0}
    queue=[u]
    for v in queue:
        for w in graph[v]:
            if w not in dist:
                dist[w]=dist[v]+1
                queue.append(w)
    return dist


errors=0
for s in [0,2]:
    adj,centers,ids=specimen(6,8,10,s)
    rng=random.Random(17800+s)
    first=ids[1,0,0]
    pairs=[(first,ids[q]) for q in [(1,0,0),(1,1,0),(0,1,0),(1,0,19)]]
    pairs += [tuple(rng.choices(range(len(adj)),k=2)) for _ in range(128)]
    exact=[truth(centers[u],centers[v],s) for u,v in pairs]
    paths=hops(adj,first)
    rect=[truth(centers[u],centers[v],0) for u,v in pairs[:4]]
    print('s',s,'named path lengths',[paths[v] for u,v in pairs[:4]],
          'rectangular squared',rect,'true squared',exact[:4])
    print('endpoints and predicted targets before scoring')
    print([(centers[u],centers[v],d) for (u,v),d in zip(pairs,exact)])
    for seed in (17801,17802):
        ans=anonymous(adj,pairs,seed)
        print('reader',seed,ans)
        errors+=sum(x!=y for x,y in zip(ans,exact)) if isinstance(ans,list) and len(ans)==len(exact) else len(exact)
    assert paths[pairs[2][1]]**2!=exact[2] and (s==0 or rect[3]!=exact[3])
adj=specimen(6,8,5)[0]
double=[row.copy() for row in adj]+[[w+len(adj) for w in t] for t in adj]
u=adj[0].pop()
adj[u].remove(0)
for data,reason in [(double,'disconnected'),(adj,'flags'),(specimen(3,8,10)[0],'turns')]:
    got=anonymous(data,[(0,0)],17801)
    print('challenge',reason,got)
    assert got==reason
print('errors including missing / 528',errors)
assert errors==0
