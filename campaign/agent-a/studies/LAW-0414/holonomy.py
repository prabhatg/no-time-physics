"""Arb enclosure for ordered flags of T. See loop.md for proof."""
import itertools
from flint import arb as R,acb as C,ctx
from data import raw,err
ctx.prec=112
scale=(R('513974356.2636227').log()/R(10).log()-7)/2
def params(i):
    def mix(A):return (R(str(A[i,0]))*(1-scale)+R(str(A[i,1]))*scale)
    return mix(raw),mix(err)
par=[params(i) for i in [0,3,5,6,7,8,9]]
def matrix(width):
    u,c,t,A,B,G,F=[(m+e*w)*R(10)**k for (m,e),w,k in zip(par,width,[-6,-3,0,0,-2,-3,0])]
    a,b,g=A.sin(),B.sin(),G.sin()
    x,y,k=A.cos(),B.cos(),G.cos()
    w=C(F.cos(),F.sin())
    V=[[C(x*k),C(a*k),g*w.conjugate()],[-a*y-x*b*g*w,x*y-a*b*g*w,C(b*k)],
       [a*b-x*y*g*w,-x*b-a*y*g*w,C(y*k)]]
    P=u/c*(1-(c/t)**2)/(1-(u/t)**2)
    Q=c/t*(1-(u/c)**2)/(1-(u/t)**2)
    beta=V[1][1].arg()
    assert u>0 and u/c<.01 and c/t<.01 and P>0 and Q>0 and abs(beta)<.0001
    assert all(abs(V[i][i])>.9 for i in range(3))
    h=R(0,.001)
    for _ in range(4):
        h=abs(V[1][1])*(beta+(P*h/(x*k)).asin()+(Q*h/(y*k)).asin()).sin()
    angle=[-(P*h/(x*k)).asin(),(P*h/(x*k)).asin()+(Q*h/(y*k)).asin(),-(Q*h/(y*k)).asin()]
    U=[u,c,t]
    T=[[U[i]*C(ang.cos(),-ang.sin())*V[j][i].conjugate() for j in range(3)] for i,ang in enumerate(angle)]
    return T,U,[[C(ang.cos(),-ang.sin())*V[j][i].conjugate() for j in range(3)] for i,ang in enumerate(angle)]
def dagger(T):return [[t.conjugate() for t in row] for row in zip(*T)]
def inner(x,y):return sum(a.conjugate()*b for a,b in zip(x,y))
def phase(T,x,z,v,w,sign):
    y=[(z[i-2]*x[i-1]-x[i-2]*z[i-1]).conjugate() for i in range(3)]
    k=inner(x,[sum(a*b for a,b in zip(row,z)) for row in T])
    return sign*inner(x,v)*inner(v,y)*inner(w,z)*inner(y,w)*k.conjugate()
orders=list(itertools.permutations(range(3)))
def evaluate(width):
    T,U,S=matrix(width)
    L=[]
    for i in range(3):
        j,k=sorted(set(range(3))-{i})
        # D is the complementary minor divided by max(Ui,Uj) max(Ui,Uk)
        def both(r):
            E=U[i]/U[j] if i<j else R(1)
            F=U[i]/U[k] if i<k else R(1)
            G=U[j]/U[i] if j<i else R(1)
            H=U[k]/U[i] if k<i else R(1)
            D=(G*H*S[i][i].conjugate()-r*(G*F*S[j][j]+H*E*S[k][k])+r*r*E*F)
            assert abs(D.real)>0
            v=[C(1)]*3;w=[C(1)]*3
            for a,b,c,d in [(j,G,H,F),(k,H,G,E)]:
                v[a]=b*(c*S[i][a].conjugate()+d*r*S[a][i])/D
                w[a]=(E if a==j else F)*(c*S[a][i].conjugate()+d*r*S[i][a]).conjugate()/D.conjugate()
            return v,w,D
        r=R(1,.12)
        for step in range(4):
            v,w,D=both(r)
            a=sum(x*y for x,y in zip(v,S[i]))
            if step==0:
                assert a.real>R('.881') and a.real<R('1.119'),(a,i)
                assert abs(D.imag*a.imag)<abs(D.real)*R('.001')
            r=r.intersection(a.real)
        L.append(both(r))
    return [phase(T,L[i][0],L[k][1],L[j][0],L[j][1],(j-i)*(j-k)) for i,j,k in orders]
def passed(w):
    return w.real>0 or (w.imag**2-3*w.real**2).abs_lower()>0
def certify(k,ball=False):
    start=[R(0,k)]*7
    from collections import Counter
    stack=[(start,0)];tot=0;counts=Counter()
    while stack:
        cell,depth=stack.pop()
        if ball and sum(a.abs_lower()**2 for a in cell)>R(k)**2:continue
        phases=evaluate(cell)
        bad=[i for i,r in enumerate(phases) if not passed(r)]
        if not bad:
            counts[depth]+=1
            continue
        if depth>=40: raise AssertionError((cell,bad))
        weights=[1,32,10,16,42,23,26] if 1 in bad else [1,15,9,5,16,23,30]
        i=max(range(7),key=lambda j:float(cell[j].rad())*weights[j])
        x=cell[i]
        for sign in [-1,1]:
            sub=cell.copy()
            sub[i]=x.mid()+(sign+R(0,1))*x.rad()/2
            stack.append((sub,depth+1))
        tot+=1
    print('certified no root','ball' if ball else 'box',k,'cells',tot+1,'max depth',max(counts),flush=True)
if __name__=='__main__':
    signs=[-1,-1,1,-1,1,1,1]
    for s in [0,2,3,4,5]:
        print('joint ray',s,round(float(evaluate([R(x*s) for x in signs])[1].arg().mid()),9))
    certify(3)
    certify(5.25,True)
