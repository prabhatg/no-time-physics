import json, numpy as np
def load(name):
    return {tuple(c):np.array(v) for c,v in json.load(open(name+'.json'))}
F,T,D=map(load,['locked','timed17','timed18'])
V={c:r[2] for c,r in D.items()}
if __name__=='__main__':
    assert len(F)==96 and D.keys()==T.keys()==F.keys()
    def audit(name,A):
        a=np.abs(np.array(A))
        print(name,'worst',a.max(),'row failures',sum(a.max(axis=1)>.01),'of',len(a),'per column max',a.max(axis=0))
    np.set_printoptions(precision=8,suppress=True,linewidth=180)
    for k,L in enumerate([.5,.125,.03125]):
        audit('L='+str(L),[D[c][k]-F[c] for c in F])
        delta=np.array([abs(D[c][k]-T[c][k]) for c in F])
        print('grid max',delta.max(),'rows > .002',(delta.max(axis=1)>.002).sum())
    def rival(c): return (*c[:4],1,*c[5:])
    def twin(c): return ('B',*c[1:])
    C=[c for c in V if c[4]==-1]
    primary=[c for c in C if c[-1]==1]
    audit('same orientation rival on untagged',[V[c]-F[rival(c)] for c in primary])
    for label,tests,match in [('sign',[c for c in C if c[0]!="bare" and c[-1]==1],rival),('A/B',[c for c in V if c[0]=='A'],twin)]:
        u=max(tests,key=lambda c:abs(V[c][4]-V[match(c)][4]))
        print(label,u,V[u],V[match(u)],'gap',abs(V[u][4]-V[match(u)][4]))
    print('full table examples')
    for c in V:
        if c[2]==0 and c[3]==1 and (c[1] in (-18,0,18)) and (c[5]==0 or c[4]==-1):
            print(c,V[c])
    def no_tag(c):return (*c[:-1],1)
    print('tag release change',max(abs(sum(V[c][:4])-sum(V[no_tag(c)][:4])) for c in V))
    print('perfect bare tag contrast',max(abs(V[c][4]) for c in V if c[-1]==0 and c[0]=='bare'))
    for label in ('bare','A','B'):
        c=(label,-18,0,1,-1,0,1)
        print('retained',label,'perfect tag, partial, none',*[V[(*c[:-1],e)][4] for e in (0,.6,1)])
        for r in (0,.04):
            w=V[(*c[:5],r,1)]
            p=np.r_[w[7:12]]
            p=p[p>1e-12]
            print(label,r,'classical receipt entropy',-p@np.log(p),'released',sum(w[:4]),'signed J',w[5:7])
