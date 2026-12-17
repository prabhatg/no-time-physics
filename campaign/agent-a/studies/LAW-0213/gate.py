from solve import *
c=A('.0652038379215','1e-13')
d=A('.15678529349682','1e-13')
b=B-P
def photonU(q):return P*q*(1+1/q).log()
def photonK(h):return 4*P*h*(4*(1+h)/(1+4*h)).log()
def K(t,h):return 12*h*h/((t+h)*(t+4*h))
def one(t,q):return q/(t+q)
tgt=B/101
def gate(s):
    m=(s-P/2)/b
    q=(c/A('1.01'))**2*s.sqrt()
    h=(d/A('.99'))**2*s.sqrt()
    lo=photonU(q)+b*one(m,q)
    if lo>tgt:return 0
    # compare rational tangent remainders on all t >= 0
    a=(m+q)**2/(m+h)**2;e=(m+q)**2/(m+4*h)**2;M=A('10.5')
    C=4*h/q
    z=M-C*(a-e)
    y=5*h*M-C*(a*(4*h+q)-e*(h+q))
    x=4*h*h*M-C*q*(4*a-e)*h
    assert z>0 and x>0 and (y>0 or 4*x*z>y*y),(s,z,y,x)
    hi=photonK(h)+b*K(m,h)+M*(tgt-lo)
    assert hi<B/20,(s,hi/B)
    return hi.upper()/B
def main():
    print('closed cells, lower rho of first possible, upper rho of last possible, upper paired')
    assert photonU((c/A('1.01'))**2*A(16).sqrt())>tgt
    for n in [1000,4000]:
        ans=[]
        for i in range(n//6,16*n):
            s=A(i).union(i+1)/n
            v=gate(s)
            if v:ans.append((i,v))
        pr(str(16*n-n//6),A(ans[0][0])/n,A(ans[-1][0]+1)/n,max(x for i,x in ans))
    assert photonK((MP/2)**2)>B/20
    pr('photon only paired reading at .5 MP, MP',photonK((MP/2)**2)/B,photonK(MP**2)/B)
if __name__=='__main__':main()
