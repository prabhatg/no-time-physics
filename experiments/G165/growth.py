"""Finite local graph substitution with lineage names used only as stable IDs."""
from collections import defaultdict, deque
from dataclasses import dataclass
import hashlib
import random

START = "source"
END = "sink"

@dataclass(frozen=True)
class Token:
    source: str
    sink: str
    name: str
    stage: str
    budget: int

def grow(depth, branches=2, segments=2, *, root=None, marker=None, seed=101):
    """Terminal edges are (lineage, source, sink). A marker applies to root branch 0, bond 0."""
    rng=random.Random(seed)
    frontier=[Token(START,END,'r','root' if root else 'regular',depth)]
    leaves=[]
    while frontier:
        i=rng.randrange(len(frontier))
        frontier[i],frontier[-1]=frontier[-1],frontier[i]
        bond=frontier.pop()
        if bond.stage=='root':
            lengths=root
            budget=bond.budget
        elif bond.stage=='marker':
            lengths=marker
            budget=bond.budget
        elif bond.budget:
            lengths=(segments,)*branches
            budget=bond.budget-1
        else:
            leaves.append((bond.name,bond.source,bond.sink))
            continue
        for branch,length in enumerate(lengths):
            identity=f'{bond.name}/{branch}'
            vertices=[bond.source]+[f'{identity}v{j}' for j in range(1,length)]+[bond.sink]
            for segment,(u,v) in enumerate(zip(vertices,vertices[1:])):
                stage='marker' if bond.stage=='root' and marker and (branch,segment)==(0,0) else 'regular'
                frontier.append(Token(u,v,f'{identity}.{segment}',stage,budget))
    return Graph(sorted(leaves))

class Graph:
    def __init__(self, edges):
        self.edges=edges
        forward=defaultdict(list)
        back=defaultdict(list)
        for name,u,v in edges:
            forward[u].append((name,v))
            back[v].append(u)
        self.vertices=sorted(set(forward)|set(back))
        self.forward={v:[child for _,child in forward[v]] for v in self.vertices}
        self.back={v:back[v] for v in self.vertices}
        indegree={v:len(self.back[v]) for v in self.vertices}
        ready=deque(v for v in self.vertices if not indegree[v])
        self.order=[]
        self.depth={v:0 for v in self.vertices}
        while ready:
            u=ready.popleft()
            self.order.append(u)
            for v in self.forward[u]:
                self.depth[v]=max(self.depth[v],self.depth[u]+1)
                indegree[v]-=1
                if indegree[v]==0:
                    ready.append(v)
        if len(self.order)!=len(self.vertices):
            raise ValueError('Production generated a cycle')

    def digest(self):
        h=hashlib.sha256()
        for edge in self.edges:
            h.update(('\t'.join(edge)+'\n').encode())
        return h.hexdigest()

    def outer_path(self, branch):
        head=next(v for name,u,v in self.edges if u==START and name.startswith(f'r/{branch}.'))
        path=[START,head]
        while path[-1]!=END:
            path.append(self.forward[path[-1]][0])
        return path

def reach(graph, start):
    todo=deque([start])
    dist={start:0}
    while todo:
        u=todo.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v]=dist[u]+1
                todo.append(v)
    return dist
