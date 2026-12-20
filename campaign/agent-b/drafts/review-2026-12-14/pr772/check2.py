exec(open('check.py').read().split('m,lam=4,8')[0])
w,cs=wcs(mp.mpf(8),4,mp.mpf(-4)/3); print("   m=4 lam=8 s=-4/3 (pilot tracks four-volume): w=%s cs2=%s (A: 1.219, 0.909)"%(mp.nstr(w,4),mp.nstr(cs,4)))
print("4. m=1 at the claimed boundary s=-1: worst values over lam")
worst=[]
for L in [mp.mpf(x)/20 for x in range(1,40)]+list(range(2,60))+[80,120,200]:
    w,cs=wcs(mp.mpf(L),1,mp.mpf(-1)); worst.append((cs,w,L))
mx=max(worst); print("   max cs2 = %s at lam=%s (w=%s)"%(mp.nstr(mx[0],12),mx[2],mp.nstr(mx[1],6)))
mw=max(worst,key=lambda t:t[1]); print("   max w = %s at lam=%s"%(mp.nstr(mw[1],12),mw[2]))
