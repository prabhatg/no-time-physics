from hot import *
def prepare(m):
    R=Response(model,m)
    goal=initial(R)[:,0:1]
    T=1e4
    Y,V=evolve(R,goal,1,T)[:,0]
    r=fluid(np.log(T/T0),1)[0]*R.unit*T**4
    # stiff component converts to plasma with no surface source
    def rhs(l,u):
        y,v=u
        b=r*np.exp(6*l)
        h=hub(b,y,v)
        return [-v/h,3*v+(2*b+y)/h]
    def forward(n,y):
        z=solve_ivp(rhs,(n,0),[y,0],method='DOP853',atol=1e-16,rtol=2e-12).y[:,-1]
        w=evolve(R,z.reshape(2,1),1,T,True,.01)
        w[0]-=R.i[1]
        return R.energy(R.evolve(w,False,.04),R.f)[0]
    sol=solve_ivp(rhs,(0,.01),[Y,V],method='DOP853',atol=1e-16,rtol=2e-12,dense_output=True)
    n=brentq(lambda x:sol.sol(x)[1],0,.01,xtol=1.e-15)
    y,v=sol.sol(n)
    result=forward(n,y)
    out('mass Y_R V_R r_R width rest_Y rest_V score',m,Y,V,r,n,y,v,result)
    assert abs(result-1)<.001
    for f in [.999,1.001]:
        out('width factor and score',f,forward(f*n,y))
if __name__=='__main__':
    for m in [mfit,20.]:prepare(m)
