from flint import arb as A,ctx
import math
ctx.prec=192
def pr(label,*vals):print(label,*[x.str(13) for x in vals])
for R in [1,3,6]:
    # off-diagonal bound, plus internal kinetic edge for neighbors.
    a=6*A(12).sqrt()+(A(3)/2 if R==1 else 0)
    b=12*A(12).sqrt()+(3 if R==1 else 0)
    pr('R '+str(R)+' screened lower / upper',-b,a)
    for E in [1,16,256,1024]:
        for B in [0,1]:
            d=R*E-192*B
            print('E B R pure lower disjoint 50percent',E,B,R,d,int(d>a),int(2*(d-a)>=R*E))
            if E==1024 and B==1 and R==6:assert 2*(d-a)>R*E
for E in [1024,2**18]:
    B=1
    eps=(32*A(12).sqrt()+16+3*B)/(3*E)
    h=1/A(18).sqrt()
    amp=h*(1-eps).sqrt()-eps.sqrt()
    assert amp>0
    err=4*(1+h)*eps.sqrt()
    bound=amp**2-err**2
    pr('E '+str(E)+' eps amp err weight',eps,amp,err,bound)
    if E==2**18:
        assert bound>A('.01')
        # Stieltjes difference on the excitation window. h(x)=2x/((x²+1)(x²+2)).
        pr('lower scaled response difference',bound*6/(26*27))
N=2**4096*27**192
print('ad dimension digits',len(str(N*N)))
for n in [1000,10000,100000]:
    m=13*n+5
    phi=12*(1/A(m)).atan()
    k=phi.sin();w=1-phi.cos()
    pop=(w/k)**2
    pr('n '+str(n)+' k W visible weight',k,w,1-6*pop)
    assert k>0 and 3*k<A('.01') and 100*w<k and 1-6*pop>A('.9994')
    L=108*(m*m+1)**6
    j=len(str(10**9*L))
    expo=8*j*N*N
    print('mixed weight lower = 10^(-exponent), j, exponent prefix and digits',j,str(expo)[:15],len(str(expo)))
