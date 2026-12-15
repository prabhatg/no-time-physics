"""Exact bisection across previous rest brackets, free two-line controls only."""
from check import F,bubble,line,root,box,csv,sys
source='prior.csv'
rows=[r for r in csv.DictReader(open(source)) if r['rule']=='live' and r['P']=='0']
assert len(rows)==16 and {(int(r['W']),int(r['L']),int(r['invH'])) for r in rows}=={
    (w,l,i) for w in (8,16) for l in (16,32,48,64) for i in (2,4)}
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('W L invH kind rootLo1e10 rootHi1e10 gapLo1e7 gapHi1e7 spreadLo1e7 spreadHi1e7 gapPass spreadPass'.split())
def verdict(x,y):
    if x>9900000 and y<10100000:return 1
    if y<9900000 or x>10100000:return 0
    return '?'
for r in rows:
    W,L,i=map(int,(r['W'],r['L'],r['invH']))
    a,b=F(r['pairLo']),F(r['pairHi'])
    w=line(W,L)
    u=L//W
    T=min(x+w[2*u-j] for j,x in enumerate(w))
    assert 0<a<=b<2 and T==2*w[u]
    cl,ch=root((w[2*u]**2-1)/4)
    for k in 'abc':
        m=10**10
        def solve(e):
            goal=bubble(w,k,e,0)
            x,y=0,int(T*m)-1
            def f(j):return bubble(w,k,F(j,m),u)
            while y>x+1:
                z=(x+y)//2
                if f(z)<goal:x=z
                else:y=z
            assert f(x)<goal<=f(y)
            return x,y
        x,y=solve(a)[0],solve(b)[1]
        l,h=F(x,m),F(y,m)
        assert b<l<h<T
        lower=(T-h)/(root(F(8))[1]-root(a*a+4)[0])
        upper=(T-l)/(root(F(8))[0]-root(b*b+4)[1])
        gl,gh=(lower*10**7)//1,-((-upper*10**7)//1)
        assert 0<gl<=gh and gh-gl<500
        vl,vh=root((l*l-b*b)/4)[0],root((h*h-a*a)/4)[1]
        sl,sh=box(max(cl,vl)/min(ch,vh),max(ch,vh)/min(cl,vl))
        out.writerow([W,L,i,k,x,y,gl,gh,sl-10**7,sh-10**7,verdict(gl,gh),verdict(sl,sh)])
