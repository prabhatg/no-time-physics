"""Agent B: improve the dual certificate. Both multipliers (w on the soft-charge constraint, w*g on the stress budget)
are free, so maximize the bound over (w,g). Golden-section in g at fixed w, then a check in w."""
from dual_b import bound, kc, mp
def best_g(w,lo,hi,n=10):
    gr=(mp.sqrt(5)-1)/2; a,b=mp.mpf(lo),mp.mpf(hi)
    c=b-gr*(b-a); d=a+gr*(b-a); fc=bound(w,c); fd=bound(w,d)
    for _ in range(n):
        if fc>fd: b,d,fd=d,c,fc; c=b-gr*(b-a); fc=bound(w,c)
        else: a,c,fc=c,d,fd; d=a+gr*(b-a); fd=bound(w,d)
    return (c,fc) if fc>fd else (d,fd)
if __name__=="__main__":

 for w in [8]:
  g,r=best_g(mp.mpf(w),"15.3","16.0")
  print(f"w={w}: best g={mp.nstr(g,8)}, rho >= {mp.nstr(r,10)}, causal >= {mp.nstr(kc(r),9)} M_P, ratio to .118 = {mp.nstr(kc(r)/mp.mpf('.118'),7)}",flush=True)
