"""Exact lower witnesses and upper certificates, independently checked against integer equations."""
from math import lcm
from pathlib import Path
# All primal and dual vectors are checked against rebuilt integer matrices.
from search import *
from contam import blend,power

def certify(name,A,b,res,opt):
    # Minimize -score over Ap=b, p>=0. The input objective is integral.
    fn=Path(name+'.cert')
    c=np.r_[np.zeros(1024),-score().ravel()].astype(int) if A.shape[1]==1056 else np.r_[np.zeros(A.shape[1]-1),-1].astype(int)
    if not fn.exists():
        lines=[]
        for vec in (res.x,res.eqlin.marginals):
            qs=[F(float(t)).limit_denominator(10**6) for t in vec]
            h=lcm(*(v.denominator for v in qs))
            lines.append(' '.join([str(h)]+[str(i)+'='+str(int(h*t)) for i,t in enumerate(qs) if t]))
        fn.write_text('\n'.join(lines)+'\n')
    def decode(line,n):
        h,*words=line.split()
        v=[0]*n
        for word in words:
            i,a=map(int,word.split('='))
            assert 0<=i<n and not v[i]
            v[i]=a
        return int(h),v
    line1,line2=fn.read_text().splitlines()
    h,x=decode(line1,A.shape[1])
    g,y=decode(line2,A.shape[0])
    assert h>0 and g>0 and min(x)>=0
    B=A.tocsr()
    z=[0]*len(x)
    for i,t in enumerate(b):
        total=0
        for j in range(B.indptr[i],B.indptr[i+1]):
            col=B.indices[j]
            coeff=int(B.data[j])
            assert coeff==B.data[j]
            total+=x[col]*coeff
            z[col]+=y[i]*coeff
        assert total==h*int(t),(name,i,total,h*int(t))
    assert all(a<=g*int(d) for a,d in zip(z,c)),name
    assert -F(sum(a*int(d) for a,d in zip(x,c)),h)==-F(sum(a*int(d) for a,d in zip(y,b)),g)==opt
    assert abs(-res.fun-float(opt))<1e-7
    print(name,'rows',len(b),'cols',len(x),'exact',opt,'denominators',h,g)
    return h,x

if __name__=='__main__':
    for own in (False,True):
        for kind in ['local','term','strong']:
            if kind=='strong' and not own:continue
            opt={'local':F(81,37) if own else F(192,91),'term':F(21,10),'strong':F(2)}[kind]
            name=kind+str(int(own))
            certify(name,*problem(kind,own),solve(kind,own,score()),opt)
    certify('prior',*problem('prior',True),solve('prior',True,score()),F(2))
    for kind in ['local','term','strong']:
        # Upper in the larger class, lower in the smaller. Check both if convenient.
        A,b,r,V=blend(kind,True)
        h,x=certify('mix'+kind,A,b,r,F(5,8) if kind=='strong' else F(2,3))
        print('cyclic diagonal',*[str(F(x[q(u,label(u))],h)) for u in U])
    A,b,r,V=power(True)
    h,x=certify('power',A,b,r,F(2,5))
    from audit import adaptive,static
    for name,C in [('adaptive',adaptive()),('static',static())]:
        A,b,r,V=power(True,C)
        h,x=certify(name,A,b,r,F(1,3))
        print(name,'processes',len(C))
    # Upper bound from strong1, attainment in restricted class by a separate primal.
    A,b=problem('strong',False)
    fn=Path('strong0.primal')
    if not fn.exists():
        qs=[F(float(t)).limit_denominator(1000) for t in solve('strong',False,score()).x]
        h=lcm(*(t.denominator for t in qs))
        fn.write_text(' '.join(map(str,[h]+[int(h*t) for t in qs]))+'\n')
    h,*p=map(int,fn.read_text().split())
    assert 0<h<10000 and len(p)==1056 and 0<=min(p)<=max(p)<=h
    assert np.array_equal(A@p,h*b) and score().ravel()@p[1024:]==2*h
    print('strong0 restricted exact attainment 2')
