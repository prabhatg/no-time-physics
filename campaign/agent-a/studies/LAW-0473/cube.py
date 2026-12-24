L=(4,2,1)
edges=[(u,u+i) for i in L for u in range(8) if u&i==0]
