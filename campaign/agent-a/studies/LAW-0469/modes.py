from cool import *
def check(q,T,k,h=.1):
    r,u,z,w,_=state(q,k,h,32)
    st=(u,z,w)
    for t in np.linspace(0,T,1+max(1,round(T/.1))):
        st,E=step(q,r,st,temp(t))
    u,z,w=st
    m,d,l=temp(T)
    a,b=(u/r)**2,(z/r)**2
    vals=[]
    for ell in [0,1,2]:
        D=lap(len(r),h)+sp.diags(ell*(ell+1)/r**2)
        H=sp.bmat([[D+sp.diags(m-6*d*a+7.5*a*a-b-w*w),sp.diags(-2*u*z/r**2)],
              [sp.diags(-2*u*z/r**2),D+sp.diags(l-a+b)]],format='csc').toarray()
        if ell==0:H[:len(u),:len(u)]+=np.outer(u,u)*4*w*w/(u@u)
        vals.extend(eigh(H,subset_by_index=[0,int(ell==0)],eigvals_only=True))
    out(q,T,k,'l0 pair l1 l2',*vals)
    assert (vals[0]<0)==(k=='C') and min(vals[1:])>0
if __name__=='__main__':
    for q,T in [(3000,3.18),(10000,1.19),(12375,.74),(12375,4.),(14000,.37)]:
        for k in 'ACB':check(q,T,k)
