import math,json
def predictions(n,s,x):
    a=[math.sqrt(math.comb(n-1,j))*math.cos(x)**(n-1-j)*(s*math.sin(x))**j for j in range(n)]
    return [n,s,x,[v*v for v in a],a,[v*(7/8)**j for j,v in enumerate(a)]]
if __name__=='__main__':
    print(json.dumps([predictions(n,s,t) for n in [6,8] for s in [1,-1] for t in [0,math.pi/6,math.pi/4,math.pi/2,math.pi]]))
