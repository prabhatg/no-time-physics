"""Independent charged-rank audit on corrected LAW-0147 0111. Run with audit on PYTHONPATH.

Shares Base('0111'), bundle solver and products for End only. Uses alternate
last-vertex Cech homotopy, direct module action and unreduced block transfer.
No charged primitives, charged mass code or archived traces are imported.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
import sympy as s
from variation import Base
from ambient import basis, char, add, include
from obstruction import mul

import sys
if __debug__ is False:
    raise RuntimeError("enable assertions")
first_vertex = sys.argv[1:] == ['first']
assert first_vertex or len(sys.argv)==1
print("contraction", "first" if first_vertex else "last")
base=Base('0111')
M=base.M
def linear(terms):
    v={}
    for a,b in terms:add(v,b,a)
    return v
def combo(*pairs):
    return linear((x,base.A[i]) for i,x in pairs)
a=combo((16,1),(21,3),(24,1))
b=combo((2,1),(4,1))
h=combo((7,Q(5,2)),(17,1))
def anticomm(y): return linear([(1,mul(a,y)),(1,mul(y,a))])
z=base.solve(mul(a,a))
w=base.solve(anticomm(z))
ab=base.solve(anticomm(b))
ah=base.solve(anticomm(h))
add(ab,base.A[23])
print("End terms",list(map(len,[a,b,h,z,w,ab,ah])),flush=True)

# Change the contraction to the last available vertex on each factor.
@cache
def line(x,m):
    full=15
    neg=sum(1<<i for i,c in enumerate(x) if c<0)
    free=full^neg
    if not free: return None, (15,) if m==15 else ()
    vertex=(free&-free) if first_vertex else 1<<(free.bit_length()-1)
    hh=None
    if (m&vertex) and m!=vertex:
        hh=(m^vertex,(-1)**((m&(vertex-1)).bit_count()))
    return hh, (1,2,4,8) if not neg and m==vertex else ()
def contract(v):
    out=defaultdict(int)
    proj={}
    for (i,j,k,x,m,n),c in v.items():
        xh,xp=line(x[:4],m)
        if xh:
            r,e=xh
            out[i,j,k,x,r,n]+=e*c
        if xp:
            yh,yp=line(x[4:],n)
            if yp:proj[i,j,k,x]=c
            if yh:
                r,e=yh
                for q in xp:out[i,j,k,x,q,r]+=e*(-1)**(m.bit_count()-1)*c
    return {k:v for k,v in out.items() if v},proj

# Each A has total degree 1. The right factor lives in the module.
def index(A):
    out=defaultdict(list)
    for (i,j,k,x,m,n),c in A.items():
        out[i,m.bit_length(),n.bit_length()].append((j,k,x,m,n,c))
    return out
def action(A,v):
    out=defaultdict(int)
    for (_,i,l,y,r,t),val in v.items():
        for j,k,x,m,n,c in A[i,(r&-r).bit_length(),(t&-t).bit_length()]:
            if k&l:continue
            # Exterior swaps and total tensor signs
            inv=sum(1 for bit in (1,2,4) for flag in (1,2,4) if k&bit and l&flag and bit<flag)
            left_internal=1-(m.bit_count()-1)-(n.bit_count()-1)
            sign=(-1)**((inv+(n.bit_count()-1)*(r.bit_count()-1)+left_internal*(r.bit_count()+t.bit_count()-2+l.bit_count())) % 2)
            out[-1,j,k|l,tuple(u+q for u,q in zip(x,y)),m|r,n|t]+=sign*val*c
    return {k:v for k,v in out.items() if v}

# d includes internal differential. For source R at degree n use
# v_n = -H (R + delta v_n), and project R + delta v_n.
def transfer(R):
    col={}
    lift={}
    for i in range(8):
        hv,pv=contract(R)
        add(col,pv,(-1)**i)
        if not hv:return col,lift
        add(lift,hv,(-1)**(i+1))
        R=M.delta(hv)
    raise AssertionError('Cech length')
U=basis(False)
B=U[1];C=U[2]
def matrix(cols,rows):
    return s.Matrix([[col.get(u,0) for col in cols] for u in rows])
def origin(q):
    u=include(q)
    c,v=transfer(M.delta(u))
    add(v,u)
    return c,v
D0,lifts=zip(*(origin(q) for q in B))
D0=matrix(D0,C)
dprev=matrix([origin(q)[0] for q in U[0]],B)
assert not any(D0*dprev)
piv=list(D0.rref()[1])
kill=list(dprev.T.rref()[1])
keep=[i for i in range(len(B)) if i not in kill]
assert set(piv)<=set(keep) and len(piv)==8 and len(keep)==31
assert all(not any(D0[:,i]) for i in keep if i not in piv)
print('origin',D0.shape,D0.rank(),'previous rank',dprev.rank(),'kept',keep,flush=True)
idx={n:index(x) for n,x in [('a',a),('z',z),('b',b),('h',h),('w',w),('ab',ab),('ah',ah)]}
D=[{}, {},{}]
for j in keep:
    v=lifts[j]
    first,v1=transfer(action(idx['a'],v))
    D[0][j]=first
    v2=[]
    D[1][j]=[]
    for n in ('z','b','h'):
        R=action(idx[n],v)
        if n=='z':R=linear([(1,action(idx['a'],v1)),(-1,R)])
        c,u=transfer(R)
        D[1][j].append(c)
        v2.append(u)
    D[2][j]=[]
    if first_vertex or j not in piv:
        for i,(n,k) in enumerate([('z','w'),('b','ab'),('h','ah')]):
            R=linear([(1,action(idx['a'],v2[i])),(-1 if i==0 else 1,action(idx[n],v1)),
                      (1 if i==0 else -1,action(idx[k],v))])
            D[2][j].append(transfer(R)[0])
    else:D[2][j]=[{}, {}, {}]
    # Pivot inputs have zero constant coefficient in any lifted kernel element.
    # Their third-order tails therefore do not affect orders through three.
    # The control run also computes those tails.
from sympy.polys.matrices import DomainMatrix
theta=s.real_root(2,3)
K=s.QQ.algebraic_field(theta)
def DM(m):
    return DomainMatrix.from_Matrix(m).convert_to(K).to_dense()
def sub(m,i,j):
    return m.extract(i,j)
def krylov(mats):
    n=len(mats)
    d,e=mats[0].shape
    block=s.zeros(n*d,n*e)
    for i in range(n):
        for j in range(i+1):block[i*d:(i+1)*d,j*e:(j+1)*e]=mats[i-j]
    return DM(block).rank()
def eliminate(seq,rs,cs):
    lead=seq[0]
    jj=list(lead.rref()[1]);ii=list(lead.transpose().rref()[1])
    ir=[i for i in range(len(rs)) if i not in ii]
    jr=[j for j in range(len(cs)) if j not in jj]
    remR=[rs[i] for i in ir]
    remC=[cs[j] for j in jr]
    if not jj:return seq[1:],rs,cs,0
    pivot=sub(lead,ii,jj)
    print('pivot rows', [rs[i] for i in ii],'cols',[cs[j] for j in jj],
          'minor',K.to_sympy(pivot.det()))
    inv=pivot.inv()
    mix=[]
    red=[]
    for n,d in enumerate(seq):
        # Eliminate the unit pivot block by a power-series Schur complement.
        z=sub(d,ii,jr)
        for k in range(1,n+1):
            z=z-sub(seq[k],ii,jj)*mix[n-k]
        mix.append(inv*z)
        w=sub(d,ir,jr)
        for k in range(n+1):
            w=w-sub(seq[k],ir,jj)*mix[n-k]
        red.append(w)
    assert not red[0].rank()
    return red[1:],remR,remC,len(ii)
D1=matrix([D[0][j] for j in keep],C)
for ys in [(0,0),(3*theta/2,-3*theta**2/2)]:
    print('amplitudes',ys)
    blocks=[D0[:,keep],D1]
    for degree in [1,2]:
        part=s.zeros(len(C),len(keep))
        for d,y in enumerate((1,*ys)):
            part+=y*matrix([D[degree][j][d] for j in keep],C)
        blocks.append(part)
    assert all(char(C[i])==char(B[keep[j]]) for m in blocks for i,j in m.todok())
    for sector in (0,2,1):
        rs=[i for i,c in enumerate(C) if char(c)==sector]
        cs=[j for j in keep if char(B[j])==sector]
        data=[m.extract(rs,[keep.index(j) for j in cs]) for m in blocks]
        A=list(map(DM,data));added=[]
        print('sector',sector)
        for degree in range(4):
            if degree:
                print('leading block',degree,sorted(A[0].to_Matrix().todok().items()))
            A,rs,cs,n=eliminate(A,rs,cs)
            added.append(n)
        ranks=[krylov(data[:k]) for k in range(1,5)]
        assert ranks==[sum((k-i)*added[i] for i in range(k)) for k in range(1,5)]
        print('Toeplitz ranks',ranks,'pivots by degree',added,'through three',sum(added[1:]))
