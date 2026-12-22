"""Agent B replay of LAW-0417 (#887). Own code on A's charged table (adata.py, unchanged) and A's NuFIT score grid."""
import sys, math, itertools as it, numpy as np
sys.path.insert(0,sys.argv[1]); from adata import interp
mu,sd=interp(513974356.2636227)
idx=dict(d=1,s=2,b=4,e=10,m=11,t=12)
def sq(k,n=0): return (mu[idx[k]]+n*sd[idx[k]])**2
print("== 1. Muon share bound f >= (1-s/m)(B-m)/(t-m), squared Yukawas, heavy mass -> infinity")
f=lambda s,B,m,t:(1-s/m)*(B-m)/(t-m)
print(" central %.4f (A: exact central minimum .65435, a little above this simpler bound)"%f(sq('s'),sq('b'),sq('m'),sq('t')))
worst=min(f(sq('s',a),sq('b',b),sq('m',c),sq('t',d)) for a,b,c,d in it.product((-5,5),repeat=4))
print(" min over 5-error corners %.4f (A: > .5744 with finite heavy mass and the full box)"%worst)
print(" circular coupling (b b^T = 0): any real axis carries at most 1/2 -> excluded at this scale")
print("== 2. Interlacing gate: smallest Y value r must satisfy d <= r, but r is the electron here")
print(" y_e/y_d = %.3f (below 1, so the electron value fails r >= d)"%(mu[idx['e']]/mu[idx['d']]))
print("== 3. NuFIT 7.0 scores carried in A's grid.txt (not re-extracted: raw NuFIT files not downloaded here)")
for line in open(sys.argv[2]).read().splitlines()[1:]:
    p=line.split()
    if p[0].startswith('70'): print(" %-8s min %-9s d(90deg) %-9s d(270deg) %s"%(p[0],p[1],p[6],p[7]))
print(" nominal 2-parameter 95% cut 5.991; 270deg NO sits at 6.008 (no SK atm) and 5.072 (with SK atm)")
