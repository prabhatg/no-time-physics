from gauge import *
from scipy.optimize import brentq
f=(2.435e18*.938272)**.5
G=1555850
def solve(tag,i,opts={}):
    def go(m):
        return run(tag,[m if j==i else 60000 for j in range(len(tag))],**opts)
    a,b=go(30000),go(1e14)
    if a[1]*b[1]>=0 or not a[0]*b[0]:return None
    root=exp(brentq(lambda t:go(exp(t))[1],log(30000),log(1e14)))
    r=go(root)
    assert abs(r[1])<1.e-5
    return root,*r
def show(txt,*cols):
    print(txt,*['%.10g'%x for x in cols])
if __name__=='__main__':
    for tag in ('DQL','DDQL','DUQQ','DDQQE','DDUQQL'):
        for i in range(1,len(tag)):
            if i>1 and tag[i]==tag[i-1]:continue
            def point(m):
                return run(tag,[m if j==i else 60000 for j in range(len(tag))])
            show(tag+' move '+tag[i]+' Ggap fgap',point(G)[1],point(f)[1])
            ans=solve(tag,i)
            if ans:show('root M12 gap x w',*ans)
