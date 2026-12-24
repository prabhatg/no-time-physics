import itertools, math
# B's own count: 3-party binary deterministic processes w_i(x_j,x_k); valid iff unique fixed point for all local maps f_i: a_i -> x_i
maps=[lambda a:0,lambda a:1,lambda a:a,lambda a:1-a]
funcs=list(itertools.product((0,1),repeat=4))  # truth table over (xj,xk)
def w(t,xj,xk): return t[2*xj+xk]
valid=0
for t0,t1,t2 in itertools.product(funcs,repeat=3):
    ok=True
    for f0,f1,f2 in itertools.product(maps,repeat=3):
        n=0
        for x in itertools.product((0,1),repeat=3):
            a0=w(t0,x[1],x[2]); a1=w(t1,x[2],x[0]); a2=w(t2,x[0],x[1])
            if (f0(a0),f1(a1),f2(a2))==x: n+=1
        if n!=1: ok=False; break
    valid+=ok
print("valid one-use deterministic 3-party binary processes:",valid,"of",16**3)
N=math.ceil((18.518868*10)**2); print("smallest N with 2/3+18.518868/(3 sqrt N) <= 0.7:",N, " check N-1:",2/3+18.518868/(3*math.sqrt(N-1))>0.7)
print("64/91 =",64/91," 7/10 vs 2/3")
