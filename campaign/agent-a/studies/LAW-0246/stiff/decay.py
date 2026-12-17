from pulse import *

response=Response(model,mfit)
yR,vR=evolve(response,initial(response)[:,:1],1,1e4)[:,0]
rR=fluid(np.log(1e4/T0),1)[0]*response.unit*1e16

def solve(width,gamma,forward=None,step=.001):
    def densities(n):
        total=(2+gamma)*n
        return np.exp(-4*n)*np.array([np.exp(-total),-np.expm1(-total)*gamma/(2+gamma)])
    start=rR/sum(densities(width))
    def ode(n,state):
        K,R=start*densities(n)
        y,v,_=state
        h=hub(K+R,y,v)
        return (v/h,(-y-2*K)/h-3*v,6*K+4*R)
    a,b,z=(width,0,[yR,vR,0]) if forward is None else (0,width,[forward,0,0])
    result=solve_ivp(ode,(a,b),z,method='DOP853',rtol=1e-12,atol=1e-15,max_step=step)
    assert result.success
    y,v,work=result.y[:,-1]
    assert abs(sum(densities(a))*start-sum(densities(b))*start-work)<rR*1e-10
    assert all(min(densities(t))>=0 for t in result.t)
    return y,v,densities(width)[0]*start/rR

def fit(step):
    return brentq(lambda l:solve(l,24/l,step=step)[1],.001,.10,xtol=1e-15)
width=fit(.001)
ref=fit(.00025)
gamma=24/width
assert abs(width-ref)<1e-11
y0,v0,left=solve(width,gamma)
show('width refined gamma rest_Y residual',width,ref,gamma,y0,left)
for l,g in [(1.,1.),(.999,1.),(1.001,1.),(1.,.999),(1.,1.001)]:
    y,v,_=solve(l*width,g*gamma,y0)
    w=evolve(response,np.array([[y],[v]]),1,1e4,True,.01)
    w[0]-=response.i[1]
    ratio=response.energy(response.evolve(w,False,.04),response.f)[0]
    show('width_ratio rate_ratio abundance_ratio',l,g,ratio)
    if l==g==1:assert abs(ratio-1)<.001
