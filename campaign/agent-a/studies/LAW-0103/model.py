"""Integer Pauli coefficients. Bit zero is the least significant factor."""
def make(n=20,cut=False):
    x=[43+7*i%19 for i in range(n)]
    z=[11+5*i%13 for i in range(n)]
    edges=[(i+r,(i+1)%4+r,w) for i in range(4) for r,w in [(0,-36),(4,-23)]]
    edges.extend((i,i+4,29) for i in range(4))
    edges.extend((i,i+1,-38) for i in range(10,14))
    edges.extend([(8,0,41),(9,3,31),(4,10,32),(7,14,27),(15,4,35),(16,7,39),
                  (17,1,33),(17,5,26),(18,2,34),(18,6,28),(19,17,22),(19,18,25)])
    return x,z,[(i,j,w) for i,j,w in edges if max(i,j)<n and not (cut and min(i,j)<4 and (4<=max(i,j)<8 or max(i,j) in [17,18]))]
if __name__=='__main__':
    for n,cut in [(20,False),(20,True),(9,False)]:
        x,z,e=make(n,cut)
        with open(f'graph{n}_{int(cut)}.txt','w') as f:
            print(n,len(e),file=f)
            print(*x,file=f)
            print(*z,file=f)
            for a in e:print(*a,file=f)
