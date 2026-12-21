"""Five direct force readings. All scores use Arb, radii in mm."""
from flint import arb as R,ctx
ctx.prec=320
def fmt(x):
    return R(x).str(10)
def show(key,*args):
    print(key,*[fmt(a) for a in args])
regular=list(map(R,['2.6','3.4','4.2','5.0','5.8']))
def K(r,m):
    return [(1+m*x)*(-m*x).exp() for x in r]
def D(r,y):
    h=[(b*b-a*a)/2 for a,b in zip(r,r[1:])]
    l=[(b-a)/c for a,b,c in zip(y,y[1:],h)]
    return [b-a for a,b in zip(l,l[1:])]
def kernel(r,m):
    if m.is_zero():return D(r,[x**3/3 for x in r])
    return D(r,K(r,m))
def uv(r,m):
    a,b,c=kernel(r,m)
    return b/a,c/a
def root(r,x):
    lo,hi=R(0),R(64)
    if not uv(r,lo)[0]>x or not uv(r,hi)[0]<x:return None
    for _ in range(118):
        mid=(lo+hi)/2
        t=uv(r,mid)[0]
        if t>x:lo=mid
        elif t<x:hi=mid
        else:
            # A dyadic root can coincide with midpoint.
            lo2,hi2=mid-R('1e-33'),mid+R('1e-33')
            assert uv(r,lo2)[0]>x and uv(r,hi2)[0]<x
            return lo2,hi2
    return lo,hi
def band(r,ds):
    a,b,c=ds
    if not (a>0 and b>0):return 'weak',None
    u=b/a
    l=root(r,u.upper())
    h=root(r,u.lower())
    if l is None or h is None:
        if u>uv(r,R(0))[0]:return 'outside',None
        return 'wide',None
    lo,hi=l[0],h[1]
    vmin,vmax=uv(r,hi)[1],uv(r,lo)[1]
    pred=(vmin.union(vmax))*a
    return ('high' if c>pred else 'low' if c<pred else 'overlap'),(lo.union(hi),pred,c-pred)
def ytable(r,terms,artifact=0):
    cols=[K(r,m) for m,a in terms]
    return [1+R('.002')*x*x+sum(a*cols[j][i] for j,(m,a) in enumerate(terms))+R(artifact)/x**2
            for i,x in enumerate(r)]
def scores():
    for n,r in enumerate([regular,[3*x for x in regular],list(map(R,['2.5','2.7','4','5','6']))]):
        # Dilation is a length unit change, offset scales in the new convention.
        k=3 if n==1 else 1
        m=R('.7')/k
        base=kernel(r,m)[0]*R('.01')
        def mix(t,x='.35',z='1.4'):
            return [(j,base*a/kernel(r,j)[0]) for j,a in
                [(R(x)/k,R(t)),(R(z)/k,1-R(t))]]
        print('geometry',n,'mu0 ratios')
        show('limit',*uv(r,R(0)))
        for name,parts in [('pure',[(m,R('.01'))]),('half',mix('.5')),('ten',mix('.9')),
            ('signed',mix('1.1')),('near',mix('.5','.69','.71')),('pickup',[(m,R('.01'))]),('zero',[])]:
            y=ytable(r,parts,R('.0001')*k**2 if name=='pickup' else 0)
            y=[v-R('.002')*x**2*(1-R(1)/k**2) for v,x in zip(y,r)]
            show(name+' Y',*y)
            ds=D(r,y)
            stat,res=band(r,ds)
            errors=[]
            for e in ['1e-9','1e-6','1e-2']:
                errors.append(band(r,D(r,[x+R(0,e) for x in y]))[0])
            print(name,stat,*errors)
            if name=='zero':
                assert stat=='weak'
                continue
            assert res is not None
            pole,pred,ex=res
            last=(r[4]**2-r[3]**2)/2
            miss=ex*last
            # Blind reconstruction of Y4 given only Y0...Y3 and D2 prediction.
            seen=(y[3]-y[2])*2/(r[3]**2-r[2]**2)
            held=y[3]+last*(pred+seen)
            assert (held+miss).overlaps(y[4])
            show(name+' mu*unit u v D0 ratio_excess Y4pred Y4miss',pole*k,ds[1]/ds[0],ds[2]/ds[0],ds[0],ex/ds[0],held,miss)
            if name=='pure':
                assert stat=='overlap' and abs(miss)<R('1e-9') and abs(pole-m)<R('1e-9')
            if name in ('half','ten','near'):assert stat=='high'
            if name=='signed':assert stat=='low'
        # one mass and arbitrary multiplicity. Failure if the residue is not rank one.
        for label,x,z in [('pure',1,0),('degenerate',1,1),('silent',0,0)]:
            v=[1,-2,3];w=[2,1,-1]
            def gram(i,j):return x*v[i]*v[j]+z*w[i]*w[j]
            if gram(0,0)==0:print(label,'no pivot');continue
            est=R(gram(0,1))*gram(0,2)/gram(0,0)
            show(label+' 23 predicted true error in units of D0',est,gram(1,2),est-gram(1,2))
            assert (abs(est-gram(1,2))<R('1e-9'))==(label=='pure')
if __name__=='__main__':scores()
