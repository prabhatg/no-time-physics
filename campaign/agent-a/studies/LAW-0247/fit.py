"""Exploratory likelihood and mass scan. Width g is in units of u*m."""
from tanh import *
def pure(m):
    R=Response(model,m)
    y=R.evolve(np.array([[R.i[2]],[R.i[3]]]),False,.04)
    return R.energy(y,R.f)[0]
def main():
    root=brentq(lambda x:pure(x)-1,5.2,5.6,xtol=1.e-9)
    for h in [.01,.005]:
        p=(np.log(pure(root+h))-np.log(pure(root-h)))/(2*h)
        out('pure m step slope Fisher sigma range THz',root,h,p,(p/.01)**2,.01/abs(p),197.3269804/root,root/4.135667696)
    grid=np.array([[u,2,g,m] for u in (.1,.15) for g in (.3,1.,4.) for m in np.linspace(3,7,81)])
    a=integrate(grid,step=.3)
    slices=[]
    for sub in np.split(a,6):
        p=sub[:,-1]-1
        idx=np.flatnonzero(p[:-1]*p[1:]<0)
        out('u width rate coarse min max #crossings',*sub[0,:3],min(p)+1,max(p)+1,len(idx))
        for i in idx:slices.append(sub[i])
    b=np.array(slices)
    close=np.array([[u,w,g,ml+x] for u,w,g,ml in b[:,:4] for x in np.linspace(0,.05,21)])
    c=integrate(close,step=.25)
    fitted=[]
    for sub in np.split(c,len(b)):
        p=sub[:,-1]-1
        i=np.flatnonzero(p[:-1]*p[1:]<0)[0]
        m=sub[i,3]-.0025*p[i]/(p[i+1]-p[i])
        fitted.append([*sub[i,:3],m])
    for row in integrate(np.array(fitted),step=.22):
        out('fit u width rate mass range peak C',*row[:4],197.3269804/row[3],row[4],row[-1])
        assert abs(row[-1]-1)<.001
    # Gaussian compression of an external late abundance constraint, at fixed m.
    # Additional grids stress-test model dependence.
    grid=np.array([[u,w,.3,mfit] for u in np.linspace(.10,.20,21) for w in np.linspace(.5,3,51)])
    rows=integrate(grid)
    score=-.5*((rows[:,-1]-1)/.01)**2
    ok=rows[:,4]>170
    for i in range(0,21,5):
        r=rows[i*51:i*51+51]
        p=score[i*51:i*51+51]
        j=p.argmax()
        out('slice u w C logL',r[j,0],r[j,1],r[j,-1],p[j])
    j=np.argmax(np.where(ok,score,-np.inf))
    out('profile best u w Tmax source170 C logL counts n n1 n10',*rows[j,:2],*rows[j,4:6],rows[j,-1],score[j],ok.sum(),sum(ok&(score>=-.5)),sum(ok&(score>=-50)))
    # Alternate join and refined solution on the selected point.
    for w in [.12,.24]:
        x=integrate(rows[[j],:4],n=1024,width=w,step=.2)[0]
        out('join C',w,x[-1])
if __name__=='__main__':main()
