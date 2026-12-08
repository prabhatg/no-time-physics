"""Directed local graph substitutions on private bond lineages. No embedding."""
from collections import defaultdict, deque
import hashlib

SOURCE='S'
H='exit-H'
B='exit-B'
A='arm-H/1'
C='arm-B/3'

class Graph:
    def __init__(self,edges):
        self.edges=tuple(sorted(edges))
        self.out=defaultdict(list)
        self.back=defaultdict(list)
        for u,v in self.edges:
            self.out[u].append(v)
            self.back[v].append(u)
        self.nodes=sorted(set(self.out)|set(self.back))
        for u in self.nodes:
            self.out[u].sort()
            self.back[u].sort()
        indegree={u:len(self.back[u]) for u in self.nodes}
        q=deque(u for u in self.nodes if not indegree[u])
        self.order=[]
        while q:
            u=q.popleft()
            self.order.append(u)
            for v in self.out[u]:
                indegree[v]-=1
                if not indegree[v]:
                    q.append(v)
        if len(self.order)!=len(self.nodes):
            raise ValueError('Cycle in local growth')
        self.terminal=[u for u in self.nodes if not self.out[u]]

    def lengths(self,start=SOURCE):
        """Exact pair of path-length distributions by anonymized reachability."""
        hist={u:defaultdict(float) for u in self.nodes}
        hist[start][0]=1
        for u in self.order:
            for v in self.out[u]:
                for k,w in hist[u].items():
                    hist[v][k+1]+=w/len(self.out[u])
        return {u:dict(hist[u]) for u in self.terminal}

def specimen(seed,depth,orientation='B-H'):
    def refine(u,v,name,budget):
        if not budget:
            return [(u,v)]
        bits=hashlib.sha256(f'{seed}|{name}'.encode()).digest()
        children=[]
        points=[]
        for j in (0,1):
            length=2+(bits[j]&1)
            strand=[u]+[f'{name}:{j}v{i}' for i in range(1,length)]+[v]
            points.append(strand[1])
            for i,(left,right) in enumerate(zip(strand,strand[1:])):
                children+=refine(left,right,f'{name}/{j}.{i}',budget-1)
        if bits[2]&1:
            p,q=points if bits[3]&1 else points[::-1]
            children+=refine(p,q,f'{name}/bridge',budget-1)
        return children
    edges=[]
    for name,end in [('H',H),('B',B)]:
        ray=[SOURCE]+[f'arm-{name}/{j}' for j in (1,2,3)]+[end]
        for i,(u,v) in enumerate(zip(ray,ray[1:])):
            edges.extend(refine(u,v,f'{name}-{i}',depth))
    cross=refine(A,C,'cross',depth)
    edges+=cross if orientation=='H-B' else [(v,u) for u,v in cross]
    return Graph(edges)

def calibration():
    return Graph([(SOURCE,H)])

def schedule():
    yield 'calibration',0,0,calibration()
    for seed in (17,41,73):
        for d in (1,2):
            yield 'held',seed,d,specimen(seed,d)

def stem(g,first,second):
    """Preserve optional birth markers, canonicalize final vertices by causal rank."""
    original=[('root',f'first-{i}') for i in range(1,first)]
    path=[SOURCE]
    marks=[]
    for i in range(first):
        path += [f'child-{i}-{j}' for j in range(1,second)]
        if i<first-1:
            path.append(original[i][1])
            marks.append(original[i][1])
    path.append('tail-S')
    ids={u:(u if j in (0,len(path)-1) else f'stem-{j}') for j,u in enumerate(path)}
    new=[(ids[a],ids[b]) for a,b in zip(path,path[1:])]
    new.extend(('tail-S' if u==SOURCE else u,v) for u,v in g.edges)
    return Graph(new),[ids[u] for u in marks],min(path.index(u) for u in marks)
