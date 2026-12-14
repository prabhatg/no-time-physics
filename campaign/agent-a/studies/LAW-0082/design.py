from itertools import permutations
import math,cmath
def design():
    for f in range(2):
        for x,y in permutations(range(3),2):
            for mode in ('quiet','gauge','binary','sixth','uniform'):
                yield f,x,y,mode
    yield 0,0,1,'stop+'
    yield 0,0,1,'stop-'
def env(f,x,mode):
    n=4+x
    weights=[1+((j*2+x+f)%4)/6 for j in range(n+1)]
    if mode.startswith('stop'):
        weights=[int(j in ((1,3) if not x else (0,2))) for j in range(n+1)]
    return [v/math.sqrt(sum(w*w for w in weights)) for v in weights]
def phases(f,x,mode):
    base=[.27,-.53,1.14][x]+f*[.43,.15,-.29][x]
    if mode=='gauge':base+=.73
    offsets=[(0,1)]
    if mode=='binary' and x==0:offsets=[(0,.75),(math.pi,.25)]
    if mode=='sixth' and x==0:offsets=[(math.pi/3,.5),(-math.pi/3,.5)]
    if mode=='uniform':offsets=[(j*2*math.pi/5,.2) for j in range(5)]
    if mode=='stop-' and x==0:base+=math.pi/2
    return [(base+a,p) for a,p in offsets]
def probability(f,x,mode,g,n):
    if n<g or (mode.startswith('stop') and x==0 and g==1 and n==3):return 0.
    return [.22,.39,.54,.68,.79][(n*(x+1)+g+2*f+x)%5]
