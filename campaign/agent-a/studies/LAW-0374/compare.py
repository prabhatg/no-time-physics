import re,sys,math,pathlib
a,b=[pathlib.Path(p).read_text() for p in sys.argv[1:]]
if a==b: print('exact',sys.argv[1]);quit()
pat=r'(?<![\w.])[+-]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][+-]?\d+)?'
def split(s):
    return re.sub(pat,'@',s),re.findall(pat,s)
l,x=split(a);m,y=split(b)
assert l==m and len(x)==len(y)
for i,j in zip(x,y):
    if i==j:continue
    assert not i.lstrip('+-').isdigit(),(i,j)
    assert math.isclose(float(i),float(j),abs_tol=1e-14,rel_tol=1e-9),(i,j)
print('within floating tolerance',sys.argv[1])
