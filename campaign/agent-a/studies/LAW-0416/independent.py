"""Independent five-error test for an even/odd site pair and a 2+1 Gram.

Inputs use LAW-0414 data.py. Verify decimal boxes by outward arithmetic,
then forget their correlations. No root finder, random samples or fits.
"""
from itertools import product
from flint import arb as a, acb, ctx
from data import raw, err

ctx.prec = 140
domains = [
    ('.000334', '.000506'), ('.22295', '.23117'), ('.04325', '.04774'),
    ('.003569', '.004470'), ('1.0239', '1.2541')
]

def inputs():
    w = (a('513974356.2636227').log()/a(10).log()-7)/2
    def measured(i, exp):
        def center(table):
            return (1-w)*a(str(table[i,0])) + w*a(str(table[i,1]))
        return (center(raw)+a(0,5)*center(err))*a(10)**exp
    d,s,b = [measured(i,n) for i,n in [(1,-5),(2,-4),(4,-2)]]
    assert 0 < d < s < b
    # Round to a larger box. Both r and ell increase as b decreases.
    # r increases as d decreases and s increases. ell increases with d.
    def r(d,s,b): return (s*s-d*d)/(b*b-d*d)
    def ell(d,b): return d*d/(b*b-d*d)
    assert a(domains[0][0]) < r(d.upper(),s.lower(),b.upper())
    assert a(domains[0][1]) > r(d.lower(),s.upper(),b.lower())
    assert a('8e-7') < ell(d.lower(),b.upper())
    assert a('1.4e-6') > ell(d.upper(),b.lower())
    for i,exp in enumerate([0,-2,-3,0], start=6):
        l,h = domains[i-5]
        assert a(l) < measured(i,exp) < a(h)
    print('Five-error charged box contained in independent normalized box')

def series(l,h,n):
    start = a(l)
    step = (a(h)-start)/n
    return [start+step*(i+a('.5')+a(0,'.5')) for i in range(n)]

def cert(N,caps):
    box = [series(l,h,n) for n,(l,h) in zip(N,domains)]
    # Divide H by y_b^2 - y_d^2. H = L I + r V_s V_s^* + V_b V_b^*.
    L = a('.0000011') + a(0,'.0000003')
    upper = [0.,0.,0.]
    counts = 0
    for r,X,Y,Z,F in product(*box):
        counts += 1
        x,y,z = X.sin(),Y.sin(),Z.sin()
        c,d,w = X.cos(),Y.cos(),Z.cos()
        s,t = F.sin(),F.cos()
        rho = 1-r*x*x
        g = acb(t,-s)
        U = w*(rho*y*z*g+r*x*c*d)
        V = w*(rho*d*z*g-r*x*c*y)
        W = acb(y*d*(w*w-r*(c*c-x*x*z*z))-r*x*c*z*(d*d-y*y)*t,r*x*c*z*s)
        edges = [U,W,V.conjugate()]
        assert (U*W*V.conjugate()).real > 0
        Q = [[c*c*w*w,x*x*w*w,z*z],
             [(x*d+c*y*z*t)**2+(c*y*z*s)**2,(c*d-x*y*z*t)**2+(x*y*z*s)**2,y*y*w*w],
             [(x*y-c*d*z*t)**2+(c*d*z*s)**2,(c*y+x*d*z*t)**2+(x*d*z*s)**2,d*d*w*w]]
        if counts == 1:
            # Recheck formulae with unexpanded rotation entries.
            T = [[acb(c*w),acb(x*w),z*g],
                 [-x*d-c*y*z*g.conjugate(),c*d-x*y*z*g.conjugate(),acb(y*w)],
                 [x*y-c*d*z*g.conjugate(),-c*y-x*d*z*g.conjugate(),acb(d*w)]]
            for i,row in enumerate(T):
                for j,item in enumerate(row):
                    assert (abs(item)**2-Q[i][j]).contains(0)
                nxt = T[(i+1)%3]
                direct = r*row[1]*nxt[1].conjugate()+row[2]*nxt[2].conjugate()
                assert (direct-edges[i]).contains(0)
        I = x*c*y*d*z*w*w*s*r*(1-r)
        assert I > 0
        for k,(a1,a2,a3) in enumerate(Q):
            h = L+r*a2+a3
            # e=Hkk (H^-1)kk-1. Positive terms avoid interval cancellation.
            edet = (a1*a2*r*r*(1+L)+a1*a3*(r+L)+a2*a3*(1-r)**2*L).lower()
            assert edet > 10*L.upper()*(1+L.upper())*(r.upper()+L.upper())
            # e>10 implies p>.98 via e=3p²/[16(1-p)].
            # |A|^2 increases in u >= .98 h/3.02 since Re(U W V*)>0.
            u = h*a('.98')/a('3.02')
            A = edges[k]*edges[(k+2)%3]+u*edges[(k+1)%3].conjugate()
            assert abs(A).lower() > 0
            # 3/[2(1-p/4)] <= 2, and equality of the area test needs R=1.
            R = 2*I.upper()**2*h.upper()/(edet*abs(A).lower()**2)
            assert R < a(caps[k]) < 1
            upper[k] = max(upper[k],float(R.upper()))
    print('boxes', counts, 'max upper estimates by isolated row 1,2,3', ' '.join('%.6f'%v for v in upper))
    print('certified strict caps', ' '.join(caps))

if __name__ == '__main__':
    inputs()
    cert([12,3,4,10,6],['.951','.204','.314'])
    cert([16,4,5,12,8],['.894','.194','.299'])
