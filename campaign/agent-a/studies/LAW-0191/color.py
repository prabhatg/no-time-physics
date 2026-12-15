from bound import calculate,prob,sums,box
for d in [10,20,40,80]:
    for n in [1,2,4,8]:
        r=calculate(d,d//2,3*n)[-1]
        assert n>4 or r<1
        print("d",d,"N",n,"upper per million",(10**6*r).__ceil__(),"exclude",r<1)
    prob.cache_clear();sums.cache_clear();box.cache_clear()
