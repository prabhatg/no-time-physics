from rates import *
def panels():
    R,m0,m1,truth,pk=benchmark()
    m,g,r,c,*_=inputs()
    for j in range(7,11):
        q=A(2)**j
        R[j]=shear(5,m,g,q),1/current(q,r)-q*c
    return R,m0,truth,pk
if __name__=='__main__':
    R,m0,truth,pk=panels()
    for E in [[-4,-2,0,2,4,5,6,7,8],[0,1,2,3,4,5,6,7,8],[-4,-2,0,2,4,5,6,7,8,9,10]]:
        print(E)
        X,D=map(list,zip(*(R[i] for i in E)))
        Q=[A(2)**i for i in E]
        G,H=stieltjes(Q,X,D,m0)
        try:g=lower(Q,G)
        except AssertionError:
            print("inconclusive interval determinant")
            continue
        pr('lower',dot(g,G)+P/2)
        for s in [2,10,20,28,32,36,38,39,39.49,40,41.02,52,60,80,100,110]:
            s=A(s)
            H=stieltjes(Q,X,D,s)[1]
            try:
                f=lower(Q,H)
                pr('s ceiling',s,P/2+9*s**2/(8*pi**2)-dot(f,H))
            except AssertionError:print('inconclusive or negative complement',float(s))
