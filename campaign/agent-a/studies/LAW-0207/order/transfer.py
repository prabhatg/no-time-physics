from trials import *
# Ratio test in survival counts: for each interior M count sum
# stationary success probabilities from pm^(sqrt(2)/.9) up to pm^(sqrt(2)/1.1).
def cdf(n,p):
    y=(1-p)**n
    l=[A(0)]
    for i in range(n+1):
        l.append(l[-1]+y)
        y=y*(n-i)*p/((i+1)*(1-p))
    assert l[-1].contains(1) and l[-1].rad()<A('1e-20')
    return l
def clock_exact(k,j,S,M):
    q=cdf(k,S);p=cdf(j,M)
    a=A(2).sqrt()/A('.9');b=A(2).sqrt()/A('1.1')
    y=A(0)
    for i in range(1,j):
        x=A(i)/j
        lo=int((k*x**a).ceil().unique_fmpz())
        hi=int((k*x**b).floor().unique_fmpz())
        y+=(p[i+1]-p[i])*(q[hi+1]-q[lo])
    return y
def test(tag,G):
    m=A(tag)/100
    z=5*L
    x=G*T
    S=(-x).exp();M=(-x/A(2).sqrt()).exp()
    p=1-(-x*dil(m,5)).exp()
    err=[1-p+p*w for w in bounds(vis(z),vis(z*11/10),vis(z*9/10))]
    for w in ['fixed','poisson']:
        old=[q for q in rows('original.csv') if q['mode']==w and q['r']]
        probs=[]
        for q in old:
            P=A(1)
            for count,d in [(q['S'],1),(q['M'],1/A(2).sqrt()),(q['E'],dil(m,5))]:
                P*=1-(-G*A('.96')*count*d).exp()
            probs.append(P)
        print(tag,w,'mean short joint upper 1e-15',int((sum(probs)*10**15/len(old)).ceil().unique_fmpz()))
    a=[q for q in rows('ladder.csv') if q['b']==64]
    clocks=[];rulers=[];both=[]
    for q in a:
        prob=clock_exact(q['S'],q['M'],S,M)
        k=q['Aonly']+q['Bonly']+q['AB']
        arm=1-sum(w**k for w in err)
        clocks.append(prob);rulers.append(arm);both.append(prob*arm)
    def floor(x):return int((x*10**9).lower().floor().unique_fmpz())
    print(tag,'b64 mean lower T L joint ticks',*[floor(sum(seq)/32) for seq in (clocks,rulers,both)])
if __name__=='__main__':
    for t,g in cases:test(t,g)
