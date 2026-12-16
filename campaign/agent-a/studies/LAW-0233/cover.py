from cert import *
def point(d):return calc(A(d),rat)
def cut(idx):
    l,h=0.,6.
    for i in range(23):
        u=(l+h)/2
        if point(u)[0][idx]>0:l=u
        else:h=u
    assert point(h)[0][idx]<0
    print('edge',idx,l,h)
    for j in (l,h): print('load H C_L C_R w_L w_R',*[str(a) for a in point(j)[1]])
    return l,h
for rat,lo,high in [(parent,.69572,"1.139"),(A(5)/27,.28513,".499")]:
 print('ratio',rat)
 a,b=cut(3)
 c1,d=cut(1)
 print('peak witness',lo,*point(lo)[1],'upper',high)
 todo=[(0,b,True),(0,c1,False)]
 count=0
 while todo:
    l,h,full=todo.pop()
    count+=1
    x=A((l+h)/2,(h-l)/2)
    out=calc(x,rat)
    if out:
        minors,Y=out
        if not full and all(e>0 for e in minors[:2]):continue
        if full and Y[2]<A(high) and all(e>0 for i,e in enumerate(minors) if i!=3 or h<=a) and (h<=a or l>=a):continue
    if h-l<1e-13 or count>400000:raise ValueError((l,h,count,out))
    mid=a if full and l<a<h else (l+h)/2
    todo.extend([(mid,h,full),(l,mid,full)])
 print('covered',count)
