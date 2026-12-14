from sixprep import *
# Work to first order in xi around xi=0 with every other kernel slot 0.
q=dict.fromkeys(h,0)
q[h[4]]=-xi*w[2]/54
def red(e):return s.expand(e.subs(xi,0)+xi*e.diff(xi).subs(xi,0))
y=f.xreplace(q).applyfunc(red)
assert not any((K.T*y).applyfunc(s.expand))
bn=b.xreplace(q)
cn=(L*y).applyfunc(s.expand)
assert not any((J*cn-y).applyfunc(s.expand))
dump(bn,u,'nilb.txt');dump(cn,u,'nilc.txt')
nz('b',bn);nz('c',cn)
