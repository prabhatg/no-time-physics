"""Allocate drive energy, earn marks, disconnect, move reserves, read."""
import csv,itertools
with open('observations.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('mode j b u0 v0 z0 missing A B C work heat load U V Z u v z'.split())
    for m,j in itertools.product(['bare','inside','split','outside','bias'],[-1200,-40,0,40,1200]):
        u,v,z=10000,8000,8000
        work,h,l=720000,60000,10000
        dials=[240000,240200,240000]
        for k in range(3):
            dials[k]+=j
            if m!='bias':
                work+=j
                h-=j
                u-=j
                l+=j
        refill=10000-u
        if m=='inside' or m=='split':
            sent=refill if m=='inside' else refill//2
            v-=sent
            u+=sent
        if m=='outside':
            z-=refill
            u+=refill
        assert min(u,v,z,h,l)>=0 and work+h+l+u+v+z+5==816005
        for b in (-3,0,3):
            for p,q,r,miss in itertools.product((-3,3),(-3,3),(-3,3),(0,1)):
                w.writerow([m,j,b,p,q,r,miss,*dials,work,h,l,u,v,z,u+b+p,v+b+q,'' if miss else z+b+r])
