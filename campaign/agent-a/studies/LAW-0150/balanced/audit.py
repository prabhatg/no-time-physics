"""Normalize shape derivatives and restore the order-five coefficient."""
from fractions import Fraction as Q
ops='X0 X1 Y0 Y1 b00 b01 b10 b22 b33'.split()
def value(txt):
    x,y,z=map(int,txt.split(','))
    assert y==z==0
    return Q(x,5*36**5*55)
rho={}
assert 'Both orders checked' in open('shape.log').read()
for line in open('shape.log'):
    parts=line.split()
    if parts[0] not in ops or parts[1]=='possible':continue
    op,_,rev,_,n,_,size,_,bare,_,r=parts
    if int(n)<4:
        assert not value(r)
    else:
        assert (op,rev) not in rho
        rho[op,rev]=(value(r),value(bare))
shift={}
for line in open('shift.log'):
    op,_,rev,_,r=line.split()
    assert (op,rev) not in shift
    shift[op,rev]=value(r)
q=-rho['b00','0'][0]/shift['b00','0']
assert q==-Q(116,15)
print('third parameter q',q)
for op in ops:
    row,l=rho[op,'0']
    r2,r=rho[op,'1']
    assert row==r2
    delta=shift[op,'0']
    assert delta==shift[op,'1']
    assert delta==(Q(24,11) if op=='b00' else 0)
    print(op,'bare',l,r,'corrected',row,'slope',delta,'adjusted',row+q*delta)
    assert row+q*delta==0
print('joint survivor through bundle six, reciprocal shape five')
