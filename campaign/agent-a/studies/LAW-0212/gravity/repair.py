import six as s
from six import A,pr,signal,B
initial=s.adj
orig=s.wave
high=s.new[3]
for w in [A('.5'),A(1)]:
    s.adj=s.add(initial,s.mult(-w,s.record(high)))
    def wave(Q,x,y,z):return orig(Q,x,y,z)+Q*w*signal(high,Q)/B
    s.wave=wave
    print('discard',w)
    l=A('.25');h=A('.5')
    assert s.solve6(l)[0]>0>s.solve6(h)[0]
    for i in range(40):
        m=(l+h)/2
        v=s.solve6(m)[0]
        if v>0:l=m
        elif v<0:h=m
        else:
            print('inconclusive midpoint',i)
            break
    print('admissible',s.solve6(l.union(h),True)[1])
    assert s.solve6(l)[0]>0>s.solve6(h)[0]
    pr('lower x, upper x, positive lower endpoint, negative upper endpoint',l,h,s.solve6(l)[0].lower(),s.solve6(h)[0].upper())
