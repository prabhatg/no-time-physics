from masks import read
seq=read('masks.csv')
def table(group):
    print(len(group),*[sum(q[k] for q in group) for k in ['local','corrected','certified']])
assert len(seq)==154
for t,a in [(1,1),(0,1),(1,0),(0,0)]:
    print(t,a,end=' ')
    table([q for q in seq if q['truth']==t and q['agree']==a])
print('all',end=' ');table(seq)
print('unresolved',end=' ');table([q for q in seq if q['truth']*q['agree']==0])
