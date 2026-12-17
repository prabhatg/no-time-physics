from release import *
model=Model(.02,Plasma())
ref=release(model,Hstar,.4)
print('eps kick mDt ratio400 ratio800 ratio1200 Thi gUV B^1/4 min_cs2 max_cs2')
for eps,kick in [(0,0),(-8e-6,0),(8e-6,0),(-5e-5,0),(5e-5,0),(0,-1e-8),(0,1e-8)]:
    ans=release(model,Hstar,.4,eps=eps,kick=kick)
    fine=release(model,Hstar,.4,eps=eps,kick=kick,tol=1e-11,nu=1601)
    assert max(abs(ans[5:8]-fine[5:8])/(1e-6+1e-4*abs(fine[5:8])))<1
    assert max(abs(ans[9:12]/ref[9:12]-1))<1e-9
    print(vals(eps,kick,*ans[[2,5,6,7,9,11,10,16,17]]))
