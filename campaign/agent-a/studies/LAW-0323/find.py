from search import *
def signature(C):
    return hist(C),paths(C),tuple(sorted(zip(C.sum(0),C.sum(1))))
def matrices(C,t=1/12):
    K=.5*np.linalg.solve(np.eye(len(C))+t*C,C)
    I=np.eye(len(C))
    return K,np.linalg.det(I+K-K.T),np.linalg.det(I+K@K.T)
def screen():
    first={}
    for n in range(3,9):
        bins={}
        for p in permutations(range(n)):
            c=adj(p);path=paths(c)
            K,d,b=matrices(c)
            con=(np.linalg.matrix_power(c+c.T+np.eye(n),n)>0).all()
            for label,ok in [('any',1),('connected',con),('deep',con and n>=4 and path[2]),('height2',con and not path[1])]:
                if not ok or label in first:continue
                q,g,j=bins.setdefault((signature(c),label),(p,d,b))
                if abs(d-g)>1e-8:
                    first[label]=n
                    print(label,q,p,'d and local',*(round(x,9) for x in [g,d,j,b]),'chains',*path)
        print(n,sorted(first))
        if len(first)==4:break
if __name__=='__main__':screen()
