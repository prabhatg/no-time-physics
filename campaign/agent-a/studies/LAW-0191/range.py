from bound import calculate,prob,sums,box
for d in [10,20,40,80]:
    def accepted(n):
        return calculate(d,d//2,n)[-1]<1
    l=0
    u=1
    while accepted(u):
        l,u=u,2*u
    while u>l+1:
        n=(u+l)//2
        if accepted(n):l=n
        else:u=n
    assert accepted(l) and not accepted(l+1)
    print("d",d,"max N certified",l,"ratio bounds per million",(10**6*calculate(d,d//2,l)[-1]).__ceil__(),(10**6*calculate(d,d//2,u)[-1]).__floor__(),"N128",(10**6*calculate(d,d//2,128)[-1]).__ceil__())
    prob.cache_clear();sums.cache_clear();box.cache_clear()
