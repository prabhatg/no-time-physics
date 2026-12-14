from obstruction import *
for f in [(1,1,1,0),(0,1,1,1)]:
    M=Model(f)
    E,dec=compute(M,True)
    L={}
    for i,u in enumerate(z for z in E[1] if char(z)==0):
        if i<12:continue
        v={}
        for z,c in E[1][u].items():add(v,M.transfer(z,True),c)
        if not mul(v,v):L[i]=v
    print(f,'strict',list(L))
    for i,j in combinations_with_replacement(L,2):
        if i==j:continue
        z=mul(L[i],L[j]);add(z,mul(L[j],L[i]))
        if not z:print('compatible',i,j)
